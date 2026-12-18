"""End-to-end stdio MCP tests for skill inspection, multi-ascendancy synergies, enabler preservation and generation."""

from __future__ import annotations

import asyncio
import json
import sys

import pytest
from conftest import requires_pob
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from pob2_mcp import paths

pytestmark = pytest.mark.engine

_SWORD = "Rarity: NORMAL\nShortsword"
_OMNI_RING = "Rarity: RARE\nOmni Band\nIron Ring\n--------\n+200 to all Attributes"
_SPIRIT_AMULET = "Rarity: RARE\nSpirit Charm\nSolar Amulet\n--------\n+100 to Spirit"

_MULTI_ASCENDANCY_CASES = (
    ("Knight", "Perforate", ("Combat Frenzy", "Pin", "Haemocrystals")),
    ("Witchhunter", "Gas Grenade", ("Explosive Shot",)),
    ("Tactician", "Siege Cascade", ("Pin", "A Solid Plan")),
    ("Stormweaver", "Spark", ("Orb of Storms", "Flame Wall")),
    ("Invoker", "Ice Strike", ("Tempest Bell", "Resonance")),
    ("Ritualist", "Rake", ("Blood Hunt",)),
    ("Amazon", "Lightning Spear", ("Sniper's Mark", "Storm Lance")),
    ("Titan", "Hammer of the Gods", ("Infernal Cry", "Seismic Cry")),
    ("Lich", "Essence Drain", ("Contagion", "Dark Effigy")),
)


async def _run_stdio(tmp_path, body):
    env = {
        "APPDATA": str(tmp_path / "mcp-appdata"),
        "POB2_MCP_HOME": str(tmp_path / "mcp-home"),
        "POB_BUILDS_DIR": str(tmp_path / "mcp-builds"),
        "POB_PATH": str(paths.find_pob_root()),
        "PYTHONPATH": str(paths.PACKAGE_DIR.parent),
    }
    cfg = StdioServerParameters(
        command=sys.executable, args=["-m", "pob2_mcp", "serve"], cwd=tmp_path, env=env
    )
    async with stdio_client(cfg) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as client:
            await client.initialize()

            async def invoke(tool_name: str, **kwargs):
                reply = await client.call_tool(tool_name, kwargs)
                assert not reply.is_error, reply.content
                return json.loads(reply.content[0].text)

            await body(invoke)


@requires_pob
def test_inspect_and_multi_ascendancy_synergies_stdio(tmp_path):
    async def exercise(invoke):
        perf = await invoke("inspect_skill", skill="Perforate")
        assert perf["blindSpots"]["emptyBaseFlags"] is True
        assert len(perf["statSets"]) > 1
        assert "bleed" in perf["mechanics"]["produces"]

        frenzy = await invoke("inspect_skill", skill="Combat Frenzy")
        assert frenzy["mechanics"]["role"] == "aura_buff"
        assert "frenzy_charge" in frenzy["mechanics"]["produces"]
        assert any(row.get("spiritReservationFlat") == 30 for row in frenzy["levelCurve"])

        ew = await invoke("inspect_skill", skill="Elemental Weakness")
        ew_by_lvl = {row["level"]: row for row in ew["levelCurve"]}
        assert 0 < ew_by_lvl[10]["targetLevelCap"] < 79
        assert ew_by_lvl[18]["targetLevelCap"] == 0

        reaver = await invoke("inspect_skill", skill="Skeletal Reaver")
        reaver_by_lvl = {row["level"]: row for row in reaver["levelCurve"]}
        assert reaver_by_lvl[20]["spiritReservationFlat"] < reaver_by_lvl[1]["spiritReservationFlat"]

        gas = await invoke("inspect_skill", skill="Gas Grenade")
        assert len(gas["statSets"]) == 3
        assert {"gas_cloud", "poison"} <= set(gas["mechanics"]["produces"])

        bell = await invoke("inspect_skill", skill="Tempest Bell")
        assert bell["blindSpots"]["multiStatSet"] is True
        assert len(bell["statSets"]) > 1
        assert "bell" in bell["mechanics"]["produces"]

        for ascendancy, skill, tokens in _MULTI_ASCENDANCY_CASES:
            syn = await invoke(
                "find_synergies", skill=skill, ascendancy=ascendancy, include_active_build=False
            )
            assert syn["packages"], f"No packages for {ascendancy}/{skill}"
            blob = json.dumps(syn)
            for token in tokens:
                assert token in blob, f"Missing {token!r} for {ascendancy}/{skill}"

    asyncio.run(_run_stdio(tmp_path, exercise))


@requires_pob
def test_enabler_preservation_and_generate(tmp_path):
    async def exercise(invoke):
        await invoke("new_build", class_name="Duelist", ascendancy="Knight", level=90)
        await invoke(
            "assemble_build",
            equipment={
                "items": [
                    {"slot": "Weapon 1", "raw": _SWORD},
                    {"slot": "Weapon 1 Swap", "raw": _SWORD},
                    {"slot": "Ring 1", "raw": _OMNI_RING},
                    {"slot": "Amulet", "raw": _SPIRIT_AMULET},
                ]
            },
            gems={
                "skill": "Perforate",
                "supports": ["Ancestral Crescendo"],
                "addGroups": [
                    {"skill": "Rending Dash", "supports": ["Pin"], "weaponSets": [1], "label": "pin_dash"},
                    {
                        "skill": "Combat Frenzy",
                        "gemLevel": 10,
                        "quality": 20,
                        "supports": ["Charge Profusion II"],
                        "weaponSets": [1, 2],
                        "label": "frenzy",
                    },
                    {"skill": "Berserk", "weaponSets": [1, 2], "label": "rage"},
                    {"skill": "Sandblast", "supports": ["Haemocrystals"], "weaponSets": [1, 2], "label": "crystals"},
                ],
            },
        )

        audit = await invoke("audit_spirit_and_slots", enemy_level=82)
        assert audit["ok"] is True
        assert audit["spirit"]["unreserved"] >= 0
        assert audit["slots"]["used"] == 5 and audit["slots"]["overCap"] is False

        swap = await invoke("suggest_weapon_swap")
        assert len(swap["sets"]) == 2 and swap["allSetsZeroWarnings"] is True

        dmg = await invoke("damage_audit")
        assert dmg["blindSpots"] is not None
        assert any(row["skill"] == "Perforate" for row in dmg["blindSpots"]["emptyBaseFlagSkills"])
        enabler_names = {row["skill"] for row in dmg["enablerGroups"]}
        assert {"Rending Dash", "Combat Frenzy", "Berserk", "Sandblast"} <= enabler_names

        combat = await invoke("combat_report", enemy="boss")
        assert combat["blindSpots"] is not None
        assert any(row["skill"] == "Perforate" for row in combat["blindSpots"]["emptyBaseFlagSkills"])
        assert {"Rending Dash", "Combat Frenzy", "Berserk", "Sandblast"} <= {
            row["skill"] for row in combat["enablerGroups"]
        }

        await invoke(
            "assemble_build",
            gems={"skill": "Perforate", "supports": ["Rapid Attacks I"], "preserveSecondary": True},
        )
        loadout = await invoke("inspect_loadout")
        ordinary = [g for g in loadout["skills"] if g["enabled"] and not g.get("source")]
        by_active = {g["gems"][0]["name"]: g for g in ordinary if g["gems"]}
        assert [gem["name"] for gem in by_active["Perforate"]["gems"]] == ["Perforate", "Rapid Attacks I"]
        assert [gem["name"] for gem in by_active["Rending Dash"]["gems"]] == ["Rending Dash", "Pin"]
        cf_gems = by_active["Combat Frenzy"]["gems"]
        assert [gem["name"] for gem in cf_gems] == ["Combat Frenzy", "Charge Profusion II"]
        assert cf_gems[0]["level"] == 10 and cf_gems[0]["quality"] == 20
        assert "Berserk" in by_active
        assert [gem["name"] for gem in by_active["Sandblast"]["gems"]] == ["Sandblast", "Haemocrystals"]

        gen = await invoke(
            "generate_build",
            ascendancy="Stormweaver",
            skill="Spark",
            include_synergies=True,
            target_level=38,
            trial_limit=1,
        )
        assert gen["status"] == "complete", gen["failures"]
        assert gen["synergyPlan"]["packages"]
        final = gen["stages"][-1]
        assert final["verified"] is True
        assert final["blindSpots"] is not None
        assert final["spiritAudit"] is not None
        assert final["spiritAudit"]["spirit"]["unreserved"] >= 0
        assert final["spiritAudit"]["slots"]["overCap"] is False
        assert final["spiritAudit"]["ok"] is True
        assert final["spiritAudit"]["enemyLevel"] == 38
        applied = final["synergyPackage"]["applied"]
        assert applied, final["synergyPackage"]
        assert final["synergyPackage"]["preservedEnablers"] == [row["skill"] for row in applied]

        await invoke("load_build", source=final["code"])
        reloaded = await invoke("inspect_loadout")
        secondary = [
            g for g in reloaded["skills"] if not g["main"] and g["enabled"] and not g.get("source")
        ]
        for row in applied:
            expected_names = [row["skill"], *row["supports"]]
            assert any(
                [gem["name"] for gem in grp["gems"] if gem["enabled"]] == expected_names
                and grp["gems"][0]["level"] == row["gemLevel"]
                and grp["includeInFullDPS"] is False
                for grp in secondary
            ), f"Applied synergy group {row} missing after reload"

    asyncio.run(_run_stdio(tmp_path, exercise))
