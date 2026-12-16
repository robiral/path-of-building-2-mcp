"""Verify stage-specific Incursion gear against native slot checks and exports."""

import pytest
from test_generate import generate
from test_slot_coverage import by_slot, reload_items, utilities

from pob2_mcp import codes
from pob2_mcp.toolset_generate import Progression, _schedule

pytestmark = pytest.mark.engine

ARMS = {"Arm 1", "Arm 2"}
LEGS = {"Leg 1", "Leg 2"}


def test_confirmation_is_local():
    route = _schedule(38, [Progression(stage=2, incursion_limbs=True)], None)
    assert [row["incursionLimbs"] for row in route] == [False, True, False]


def test_attack_recommendations(engine):
    call = engine.call
    call("build_new", className="Ranger", level=90)
    call("equipment_apply", auto=True, skill="Lightning Arrow", stage=7)
    call("gems_apply", skill="Lightning Arrow")
    before = call("build_export")
    skips = by_slot(utilities(engine)["skips"])
    assert all("unconfirmed" in skips[name]["reason"] for name in ARMS | LEGS)
    plan = utilities(engine, incursionLimbs=True)
    assert not plan["items"] and call("build_export") == before
    rows = by_slot(plan["recommendations"])
    assert all(rows[name]["base"] == "Combat Arm" for name in ARMS)
    assert all(rows[name]["implicit"] == "8% increased Attack Speed" for name in ARMS)
    assert all(rows[name]["candidates"] > 1 for name in ARMS | LEGS)
    utilities(engine, incursionLimbs=True, includeUtilities=True)
    saved = reload_items(engine)
    for name in ARMS | LEGS:
        assert rows[name]["implicit"] in saved[name]["mods"]


def test_spell_code(engine, monkeypatch):
    result = generate(engine, monkeypatch, ascendancy="Stormweaver", skill="Spark", target_level=12,
                      trial_limit=2, include_utilities=True, progression=[dict(stage=1, incursion_limbs=True)])
    assert result["status"] == "complete", result["failures"]
    stage, = result["stages"]
    assert stage["verified"]
    engine.call("build_load_xml", xml=codes.decode(stage["code"]))
    saved = by_slot(engine.call("catalog_loadout")["items"])
    for name in ARMS:
        assert saved[name]["name"] == "Caster Arm"
        assert "8% increased Cast Speed" in saved[name]["mods"]
    for name in LEGS:
        assert saved[name]["name"] == "Restorative Leg"
        assert "8% of Damage taken Recouped as Life" in saved[name]["mods"]
