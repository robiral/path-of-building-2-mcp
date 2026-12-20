"""Live stdio MCP end-to-end tests for mechanic audits, Meta 5-socket cap, bare skills and editImpact."""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path
from typing import Any

import pytest
from conftest import requires_pob
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from pob2_mcp import paths
from pob2_mcp.synergy.spirit_slots import analyze_spirit_and_slots

pytestmark = pytest.mark.engine

_DUAL_SWORDS = [
    {"slot": "Weapon 1", "raw": "Rarity: NORMAL\nShortsword"},
    {"slot": "Weapon 2", "raw": "Rarity: NORMAL\nShortsword"},
    {"slot": "Ring 1", "raw": "Rarity: RARE\nOmni Band\nIron Ring\n--------\n+200 to all Attributes"},
    {"slot": "Amulet", "raw": "Rarity: RARE\nSpirit Charm\nSolar Amulet\n--------\n+120 to Spirit"},
]
_KNIGHT_NODES = [23537, 43370, 55483, 49326, 60831, 52684, 56910, 52006]
_SAND_BLIND_NODES = {43370, 55483, 49326, 60831, 52684}


def _check_knight_findings(audit: dict[str, Any], bare_list: list[dict[str, Any]]) -> None:
    by_node = {row["nodeId"]: row for row in audit["orphanedPassives"]}
    assert 56910 in by_node
    assert "block" in by_node[56910]["missingMechanics"]
    assert by_node[56910]["severity"] == "medium"
    assert not (_SAND_BLIND_NODES & set(by_node))

    by_sup = {(row["skill"], row["support"]): row for row in audit["orphanedSupports"]}
    assert ("Perforate", "Armour Demolisher II") in by_sup
    assert by_sup[("Perforate", "Armour Demolisher II")]["missingMechanic"] == "armour_break"

    bare_map = {row["skill"]: row for row in bare_list}
    assert "Sword Slash" in bare_map
    assert bare_map["Sword Slash"]["source"] == "Default Attack"
    assert len(bare_map["Sword Slash"]["suggestedSupports"]) >= 1


async def _drive_orphan_scenario(sandbox: Path) -> None:
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "pob2_mcp", "serve"],
        cwd=sandbox,
        env={
            "PYTHONPATH": str(paths.PACKAGE_DIR.parent),
            "POB_PATH": str(paths.find_pob_root()),
            "POB2_MCP_HOME": str(sandbox / "home"),
            "POB_BUILDS_DIR": str(sandbox / "builds"),
            "APPDATA": str(sandbox / "appdata"),
        },
    )

    async def rpc(session: ClientSession, tool: str, args: dict[str, Any] | None = None) -> dict[str, Any]:
        res = await session.call_tool(tool, args or {})
        assert not res.is_error, f"{tool} failed: {res.content}"
        return json.loads(res.content[0].text)

    async def rpc_error(session: ClientSession, tool: str, args: dict[str, Any]) -> str:
        res = await session.call_tool(tool, args)
        assert res.is_error, f"Expected error from {tool}, got: {res.content}"
        return "\n".join(part.text for part in res.content if getattr(part, "text", None))

    async with stdio_client(server_params) as (reader, writer), ClientSession(reader, writer) as session:
        init = await session.initialize()
        for token in ("audit_mechanics", "socketedSkills", "editImpact", "bareGrantedSkills"):
            assert token in (init.instructions or "")

        tool_names = {t.name for t in (await session.list_tools()).tools}
        assert "audit_mechanics" in tool_names

        await rpc(session, "new_build", {"class_name": "Duelist", "ascendancy": "Knight", "level": 90})
        empty_mech = await rpc(session, "audit_mechanics")
        assert empty_mech["ok"] is True and empty_mech["hasCriticalIssues"] is False
        assert empty_mech["metaSocketAudit"]["ok"] is True
        built = await rpc(
            session,
            "assemble_build",
            {
                "passives": {"nodes": _KNIGHT_NODES, "points": 89, "ascendancyPoints": 8},
                "equipment": {"items": _DUAL_SWORDS},
                "gems": {
                    "skill": "Perforate",
                    "supports": ["Armour Demolisher II"],
                    "addGroups": [
                        {"skill": "Sandblast"},
                        {"skill": "Sand Scour", "supports": ["Eroding Sands"]},
                        {"skill": "Bloodied Blade"},
                    ],
                },
            },
        )
        assert "editImpact" in built and "mechanicAudit" in built

        squire_ok = await rpc(
            session,
            "assemble_build",
            {
                "gems": {
                    "addGroups": [
                        {
                            "skill": "Summon Squire",
                            "socketedSkills": ["Perforate"],
                            "supports": ["Romira's Requital", "Open Wound II", "Uruk's Smelting"],
                        }
                    ]
                }
            },
        )
        squire_group = squire_ok["gems"]["groups"][0]
        assert squire_group["skill"] == "Summon Squire"
        assert squire_group["socketedSkills"] == ["Perforate"]
        assert squire_group["supports"] == ["Romira's Requital", "Open Wound II", "Uruk's Smelting"]
        assert squire_ok["mechanicAudit"]["metaSocketAudit"]["ok"] is True

        over_cap_err = await rpc_error(
            session,
            "assemble_build",
            {
                "gems": {
                    "addGroups": [
                        {
                            "skill": "Summon Squire",
                            "socketedSkills": ["Perforate"],
                            "supports": [
                                "Romira's Requital",
                                "Open Wound II",
                                "Uruk's Smelting",
                                "Rapid Attacks I",
                                "Rage I",
                            ],
                        }
                    ]
                }
            },
        )
        assert "exceeds 5 shared sockets" in over_cap_err

        mech = await rpc(session, "audit_mechanics")
        assert mech["metaSocketAudit"]["ok"] is True
        assert mech["hasCriticalIssues"] is False
        _check_knight_findings(mech, mech["bareGrantedSkills"])

        spirit = await rpc(session, "audit_spirit_and_slots", {"enemy_level": 82})
        assert spirit["ok"] is True
        assert spirit["metaSocketAudit"]["ok"] is True
        _check_knight_findings(spirit["mechanicConsistency"], spirit["bareGrantedSkills"])

        dmg = await rpc(session, "damage_audit")
        _check_knight_findings(dmg["mechanicAudit"], dmg["mechanicAudit"]["bareGrantedSkills"])

        combat = await rpc(session, "combat_report", {"enemy": "boss"})
        _check_knight_findings(combat["mechanicAudit"], combat["mechanicAudit"]["bareGrantedSkills"])

        advice = await rpc(
            session,
            "build_advice",
            {"intent": "improve", "goal": "boss damage", "scope": "everything"},
        )
        assert advice["status"] == "ready"
        assert any(step["tool"] == "audit_mechanics" for step in advice["next_calls"])
        _check_knight_findings(
            advice["evidence"]["mechanicAudit"],
            advice["evidence"]["mechanicAudit"]["bareGrantedSkills"],
        )

        before_export = await rpc(session, "export_build")
        replace_gems = {"skill": "Perforate", "groups": [{"skill": "Bloodied Blade"}]}
        sim = await rpc(
            session,
            "what_if",
            {
                "operations": [{"tool": "assemble_build", "args": {"gems": replace_gems}}],
                "keep": False,
            },
        )
        assert sim["kept"] is False
        sim_impact = sim["editImpact"]
        assert sim_impact["hasRegressions"] is True
        assert {"blind", "sand_stance"} <= set(sim_impact["lostProducers"])
        assert _SAND_BLIND_NODES <= {p["nodeId"] for p in sim_impact["newlyOrphanedPassives"]}
        assert sim["mechanicAudit"]["orphanedPassives"]
        assert await rpc(session, "export_build") == before_export

        applied = await rpc(session, "assemble_build", {"gems": replace_gems})
        live_impact = applied["editImpact"]
        assert live_impact["hasRegressions"] is True
        assert {"blind", "sand_stance"} <= set(live_impact["lostProducers"])
        assert _SAND_BLIND_NODES <= {p["nodeId"] for p in live_impact["newlyOrphanedPassives"]}
        assert _SAND_BLIND_NODES <= {p["nodeId"] for p in applied["mechanicAudit"]["orphanedPassives"]}


@requires_pob
def test_edit_impact_and_meta_stdio_e2e(tmp_path):
    asyncio.run(_drive_orphan_scenario(tmp_path))


def test_spirit_slots_mechanic_ok_invariant():
    base_raw = {
        "className": "Duelist",
        "ascendancy": "Knight",
        "level": 90,
        "attributes": {"Str": 150, "Dex": 150, "Int": 100},
        "spirit": {"total": 100, "reserved": 30, "unreserved": 70},
        "slots": {"used": 3, "max": 9, "excludedFromCap": []},
        "groups": [],
        "allocatedNotables": [],
        "charms": {"limit": 1, "empty": 1, "equipped": 0},
        "lineageSupports": [],
        "duplicateLineage": [],
    }
    advisory_mech = {
        "ok": False,
        "hasCriticalIssues": False,
        "activeProducers": {"buildWide": ["bleed"], "byGroup": {}, "fromGearAndPassives": []},
        "orphanedPassives": [{"nodeId": 56910, "name": "Untouchable", "rule": "orphaned_mechanic_passive", "severity": "medium", "reason": "No passive block."}],
        "orphanedSupports": [{"skill": "Perforate", "support": "Armour Demolisher II", "rule": "orphaned_local_scaler", "severity": "high", "reason": "No local armour break."}],
        "orphanedSkillsAndConfig": [],
        "metaSocketAudit": {"ok": True, "totalMetaSkills": 0, "groups": [], "issues": []},
        "bareGrantedSkills": [{"skill": "Sword Slash", "source": "Default Attack", "severity": "medium", "reason": "Bare.", "suggestedSupports": []}],
    }
    advisory_out = analyze_spirit_and_slots(base_raw, mech_audit=advisory_mech)
    assert advisory_out["ok"] is True
    assert advisory_out["mechanicConsistency"]["hasCriticalIssues"] is False
    assert advisory_out["bareGrantedSkills"][0]["skill"] == "Sword Slash"

    critical_mech = {
        **advisory_mech,
        "hasCriticalIssues": True,
        "metaSocketAudit": {
            "ok": False,
            "totalMetaSkills": 1,
            "groups": [],
            "issues": [{"rule": "meta_socket_cap_exceeded", "severity": "critical", "skill": "Summon Squire", "reason": "Exceeds 5 shared sockets."}],
        },
    }
    critical_out = analyze_spirit_and_slots(base_raw, mech_audit=critical_mech)
    assert critical_out["ok"] is False
    assert any(w["rule"] == "meta_socket_cap_exceeded" and w["severity"] == "critical" for w in critical_out["warnings"])
