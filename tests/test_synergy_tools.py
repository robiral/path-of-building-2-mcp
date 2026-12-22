"""MCP toolset integration tests for synergy, skill inspection, Spirit/slot, swap, assembly and what-if."""

from __future__ import annotations

import asyncio
import json

import pytest
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import ValidationError

from pob2_mcp import app
from pob2_mcp.server import TOOLSETS, server
from pob2_mcp.toolset_assembly import Gems

pytestmark = pytest.mark.engine

OMNI_RING = "Rarity: RARE\nOmni Band\nIron Ring\n--------\n+200 to all Attributes"
SWORD = "Rarity: NORMAL\nShortsword"


@pytest.fixture(autouse=True)
def bind_engine(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)


def _call(name: str, **args):
    result = asyncio.run(server.call_tool(name, args))
    assert not result.is_error, result.content
    return json.loads(result.content[0].text)


def _setup_duelist_knight():
    _call("new_build", class_name="Duelist", ascendancy="Knight", level=90)
    _call(
        "assemble_build",
        equipment={"items": [{"slot": "Weapon 1", "raw": SWORD}, {"slot": "Ring 1", "raw": OMNI_RING}]},
        gems={"skill": "Perforate", "gemLevel": 10, "quality": 20, "weaponSets": [1], "label": "main_perf"},
    )


def test_inspect_skill_and_find_synergies():
    perf = _call("inspect_skill", skill="Perforate")
    assert perf["name"] == "Perforate"
    assert "bleed" in perf["mechanics"]["produces"]
    assert perf["blindSpots"]["emptyBaseFlags"] is True
    assert len(perf["statSets"]) > 1

    ew = _call("inspect_skill", skill="Elemental Weakness")
    by_level = {row["level"]: row for row in ew["levelCurve"]}
    assert 0 < by_level[10]["targetLevelCap"] < 79
    assert by_level[18]["targetLevelCap"] == 0

    syn = _call("find_synergies", skill="Perforate", ascendancy="Knight", include_active_build=False)
    blob = json.dumps(syn)
    assert syn["packages"]
    for token in ("Combat Frenzy", "Pin", "Haemocrystals"):
        assert token in blob
    prot = {row["support"] for row in syn["protectedEnablers"]}
    assert {"Pin", "Haemocrystals"} <= prot


def test_audit_spirit_slots_weapon_swap_and_blind_spots():
    _call("new_build", class_name="Ranger", ascendancy="Deadeye", level=65)
    empty_swap = _call("suggest_weapon_swap")
    assert empty_swap["weaponSetCount"] == 2 and len(empty_swap["sets"]) == 2
    unverified_swap = _call("suggest_weapon_swap", verify_sets=False)
    assert unverified_swap["sets"] == [] and unverified_swap["rolePlan"]["sets"]

    _setup_duelist_knight()
    _call(
        "assemble_build",
        equipment={"items": [{"slot": "Weapon 1 Swap", "raw": SWORD}]},
        gems={
            "addGroups": [
                {"skill": "Elemental Weakness", "gemLevel": 10, "quality": 0, "label": "curse"},
                {"skill": "Combat Frenzy", "gemLevel": 10, "quality": 20, "weaponSets": [1, 2], "label": "frenzy"},
                {"skill": "Rending Dash", "supports": ["Pin"], "weaponSets": [1], "label": "pin_setup"},
            ]
        },
    )

    spirit_audit = _call("audit_spirit_and_slots", enemy_level=82)
    assert spirit_audit["slots"]["used"] == 4 and spirit_audit["slots"]["max"] == 9
    assert spirit_audit["lineage"]["maxPerName"] == 1 and "total" in spirit_audit["spirit"]
    curse_rec = next(
        r for r in spirit_audit["gemLevelRecommendations"] if r["gem"] == "Elemental Weakness"
    )
    assert curse_rec["rule"] == "endgame_cap_floor_l18" and curse_rec["recommendedLevel"] == 18

    swap = _call("suggest_weapon_swap")
    assert len(swap["sets"]) == 2 and swap["allSetsZeroWarnings"] is True
    assert swap["passiveBudget"]["budget"] >= 24 and swap["rolePlan"]["sets"]

    dmg = _call("damage_audit")
    assert dmg["blindSpots"] is not None
    assert any(s["skill"] == "Perforate" for s in dmg["blindSpots"]["emptyBaseFlagSkills"])
    enablers = {row["skill"] for row in dmg["enablerGroups"]}
    assert {"Combat Frenzy", "Rending Dash"} <= enablers

    combat = _call("combat_report", enemy="boss")
    assert combat["blindSpots"] is not None
    assert any(s["skill"] == "Perforate" for s in combat["blindSpots"]["emptyBaseFlagSkills"])
    assert {"Combat Frenzy", "Rending Dash"} <= {row["skill"] for row in combat["enablerGroups"]}


def test_gems_supports_and_assembly_extensions():
    _setup_duelist_knight()
    assert _call("gems_supports", skill="Perforate", query="Uruk")["supports"] == []
    lin = _call("gems_supports", skill="Perforate", query="Uruk", include_lineage=True)["supports"]
    assert [row["name"] for row in lin] == ["Uruk's Smelting"] and lin[0]["isLineage"] is True

    pin_rows = _call("gems_supports", skill="Rending Dash", role="pin_enabler")["supports"]
    assert any(row["name"] == "Pin" for row in pin_rows)
    assert all("pin_enabler" in row["enablerRoles"] for row in pin_rows)

    stance_names = {r["name"] for r in _call("gems_supports", skill="Perforate", role="stance_enabler")["supports"]}
    assert not ({"Close Combat I", "Elemental Penetration"} & stance_names)
    for sup_name in ("Close Combat I", "Elemental Penetration"):
        rows = [r for r in _call("gems_supports", skill="Perforate", query=sup_name)["supports"] if r["name"] == sup_name]
        assert rows and "stance_enabler" not in rows[0]["enablerRoles"]

    with pytest.raises(ValidationError):
        Gems()
    with pytest.raises(ToolError):
        _call("assemble_build", gems={})

    added = _call(
        "assemble_build",
        gems={
            "addGroups": [
                {"skill": "Combat Frenzy", "gemLevel": 10, "quality": 20, "weaponSets": [1, 2], "label": "cf"}
            ]
        },
    )
    assert added["gems"]["groups"][0]["gemLevel"] == 10 and added["gems"]["groups"][0]["quality"] == 20

    kept = _call(
        "assemble_build",
        gems={"skill": "Perforate", "supports": ["Rapid Attacks I"], "preserveSecondary": True},
    )
    assert kept["gems"]["groups"][0]["supports"] == ["Rapid Attacks I"]
    ordinary = [g["gems"][0]["name"] for g in _call("inspect_loadout")["skills"] if not g.get("source")]
    assert ordinary == ["Perforate", "Combat Frenzy"]

    trunk = next(
        n for n in _call("passives_search", ascendancy=False, limit=10)["nodes"]
        if n["type"] == "Normal" and n["cost"] == 1
    )
    _call("assemble_build", passives={"nodes": [trunk["id"]], "points": 5})
    ws_cand = next(
        n for n in _call("passives_search", allocated=False, ascendancy=False, limit=40)["nodes"]
        if n["type"] == "Normal" and n["cost"] == 1
    )
    ws_res = _call(
        "assemble_build",
        passives={"nodes": [ws_cand["id"]], "weaponSet": 1, "points": 5},
        equipment={"items": [{"slot": "Weapon 1 Swap", "raw": SWORD}], "weaponSet": 2},
    )
    modes = {n["id"]: n["allocMode"] for n in ws_res["passives"]["nodes"]}
    assert modes[ws_cand["id"]] == 1 and ws_res["equipment"]["weaponSet"] == 2


def test_what_if_set_config_null_assembly_and_guides():
    _call("new_build", class_name="Sorceress", level=60)
    _call("assemble_build", equipment={"items": [{"slot": "Ring 1", "raw": OMNI_RING}]}, gems={"skill": "Spark"})
    _call("set_config", changes={"conditionEnemyShocked": True, "conditionShockEffect": 20})
    before = _call("export_build")

    cfg_opt = lambda payload: next(
        o for o in payload["options"] if o["var"] == "conditionEnemyShocked"
    )
    assert cfg_opt(_call("get_config"))["current"] is True

    cleared = _call(
        "what_if",
        operations=[
            {"tool": "set_config", "args": {"changes": {"conditionEnemyShocked": None, "conditionShockEffect": None}}}
        ],
        keep=False,
    )
    assert cleared["kept"] is False and cleared["statChanges"]
    assert cfg_opt(cleared["operations"][0]["result"]).get("current") is None
    assert cfg_opt(_call("get_config"))["current"] is True
    assert _call("export_build") == before

    asm_sim = _call(
        "what_if",
        operations=[
            {
                "tool": "assemble_build",
                "args": {
                    "gems": {
                        "addGroups": [
                            {"skill": "Orb of Storms", "gemLevel": 5, "quality": 20, "supports": None, "label": "orb"}
                        ]
                    }
                },
            }
        ],
        keep=False,
    )
    assert asm_sim["kept"] is False and _call("export_build") == before

    with pytest.raises(ToolError, match="not allowed"):
        _call("what_if", operations=[{"tool": "build_new", "args": {"class_name": "Warrior"}}])

    index, = asyncio.run(server.read_resource("pob://guides"))
    titles = {entry["topic"]: entry["title"] for entry in json.loads(index.content)}
    assert titles["synergies"] == "PoE2 Cross-Skill Synergies & Combo Engine"
    guide, = asyncio.run(server.read_resource("pob://guides/synergies"))
    assert guide.content.startswith("# PoE2 Cross-Skill Synergies & Combo Engine\n")
    assert "deadeye" not in guide.content.casefold()
    assert "toolset_synergy" in {m.__name__.split(".")[-1] for m in TOOLSETS}
    assert "inspect_skill" in app.INSTRUCTIONS and "pob://guides/synergies" in app.INSTRUCTIONS
