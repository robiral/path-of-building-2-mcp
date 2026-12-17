"""Measure bounded stage item trials against independently equipped PoB builds."""

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def stage(engine, request):
    restore = lua_exec(engine, """
        local U = POBMCP.util
        local history, build = U.history, U.build()
        U.history = {}
        return function() U.history, U.main().modes.BUILD = history, build end
    """)
    request.addfinalizer(lambda: engine._executor.submit(restore).result())
    character, skill = getattr(request, "param", ("Ranger", "Lightning Arrow"))
    engine.call("build_new", className=character, level=12)
    engine.call("loadout_create", name="Act 1", resistancePenalty=0)
    result = engine.call("assembly_apply", equipment=dict(auto=True, skill=skill, stage=1),
                         gems=dict(skill=skill, supports=[]), combat=dict(enemy="boss"))
    return {item["slot"]: item["base"] for item in result["equipment"]["items"]}


def snapshot(engine):
    return engine.call("build_export"), engine.call("build_info")["historyDepth"], engine.call("loadout_list")


@pytest.mark.parametrize("stage", [("Ranger", "Lightning Arrow"), ("Sorceress", "Spark")], indirect=True)
def test_weapon_search(engine, stage):
    slot = "Weapon 1"
    before = snapshot(engine)
    result = engine.call("optimize_item", generation=True, slot=slot, base=stage[slot], item_level=90,
                         max_trials=12, finalists=2)
    assert snapshot(engine) == before
    assert result["coverage"]["screened"] == 12
    assert result["coverage"]["measured"] == len(result["trials"]) == 2
    assert result["improved"] and result["deltas"]["sustainedDPS"] > 0
    assert "Item Level: 12\n" in result["raw"]
    assert all(mod["level"] <= 12 for mod in result["affixes"])
    engine.call("assembly_apply", equipment={"items": [dict(slot=slot, raw=result["raw"])]})
    actual = engine.call("combat_report", floors=result["floors"])
    assert not actual["floorFailures"] and actual["sustainKnown"]
    assert actual["sustainedDPS"] == pytest.approx(result["measured"]["sustainedDPS"])


def test_armour_gain(engine, stage):
    slot = "Body Armour"
    result = engine.call("optimize_item", generation=True, slot=slot, base=stage[slot], item_level=12)
    assert result["coverage"]["limit"] == 24 and result["coverage"]["measured"] == 1
    assert result["improved"] and result["deltas"]["sustainedDPS"] == 0
    assert result["defenceGain"] > 0 and result["deltas"]["Evasion"] > 0
    assert result["deltas"]["Life"] >= 0
    engine.call("assembly_apply", equipment={"items": [dict(slot=slot, raw=result["raw"])]})
    actual = engine.call("combat_report")["states"][0]["native"]
    assert actual["Evasion"] == result["measured"]["states"][0]["native"]["Evasion"]


def test_floor_and_slot_rejection(engine, stage):
    before = snapshot(engine)
    slot = "Weapon 1"
    with pytest.raises(PobError, match="Invalid base"):
        engine.call("optimize_item", generation=True, slot=slot, base=stage["Helmet"])
    result = engine.call("optimize_item", generation=True, slot=slot, base=stage[slot],
                         floors={"Life": 100000}, max_trials=4)
    assert not result["improved"] and "raw" not in result
    assert "Life below floor" in result["trials"][0]["reason"]
    assert snapshot(engine) == before


def test_screen_prioritizes_reachable_floor(engine, stage):
    slot = "Ring 1"
    life = engine.call("combat_report")["states"][0]["native"]["Life"]
    result = engine.call("optimize_item", generation=True, slot=slot, base=stage[slot],
                         max_affixes=1, max_trials=8, floors={"Life": life})
    assert result["coverage"]["measured"] == 1
    assert result["trials"][0]["affixes"][0]["group"] == "IncreasedLife"
    assert "Life below floor" not in result["trials"][0].get("reason", "")
