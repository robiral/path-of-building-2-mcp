"""Verify native gear selection, conditional slots and persisted utility effects."""

import pytest
from conftest import lua_exec

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


def utilities(engine, **options):
    lua_exec(engine, "POBMCP.handlers.test_utility_slots = POBMCP.utilitySlots")
    try:
        return engine.call("test_utility_slots", **options)
    finally:
        lua_exec(engine, "POBMCP.handlers.test_utility_slots = nil")


def by_slot(rows):
    return {row["slot"]: row for row in rows}


def reload_items(engine):
    loadout = engine.call("catalog_loadout")
    engine.call("build_load_xml", **engine.call("build_export"))
    assert engine.call("catalog_loadout") == loadout
    return by_slot(loadout["items"])


def test_level_one(engine):
    call = engine.call
    call("build_new", className="Sorceress", level=1)
    core = by_slot(call("equipment_apply", auto=True, skill="Spark", stage=1)["items"])
    assert len(core) == 10 and core["Weapon 1"]["base"] == "Withered Wand"
    assert core["Weapon 2"]["base"] == "Twig Focus"
    for item in core.values():
        assert item["seedAffixes"] and all(mod["roll"] == 0.5 for mod in item["seedAffixes"])
        call("get_mod_pool", base=item["baseId"], item_level=1, affixes=item["seedAffixes"])
    before = call("build_export")
    plan = utilities(engine, stage=1)
    assert not plan["items"] and call("build_export") == before
    assert {row["base"] for row in plan["recommendations"]} == {"Lesser Life Flask", "Lesser Mana Flask"}
    skips = by_slot(plan["skips"])
    assert {"Charm 1", "Ring 3", "Arm 1", "Leg 2", "Prospero's Coin 1", "Jewel"} <= skips.keys()
    assert all(row["reason"] for row in skips.values())
    assert len(reload_items(engine)) == 10


def test_active_pair(engine):
    call = engine.call
    call("build_new", className="Ranger", level=1)
    bow = by_slot(call("equipment_apply", auto=True, skill="Lightning Arrow", stage=1)["items"])
    assert bow["Weapon 2"]["type"] == "Quiver"
    lua_exec(engine, "POBMCP.util.build().itemsTab.activeItemSet.weaponSet = 2")
    call("equipment_apply", auto=True, skill="Lightning Arrow", stage=1)
    gear = by_slot(call("equipment_apply", auto=True, skill="Ice Strike", stage=1)["items"])
    assert "Quarterstaff" in gear["Weapon 1 Swap"]["base"] and "Weapon 2 Swap" not in gear
    assert "Weapon 2 Swap" in by_slot(utilities(engine)["skips"])
    with pytest.raises(PobError, match="Incompatible offhand"):
        call("equipment_apply", items=[dict(slot="Weapon 2 Swap", raw=bow["Weapon 2"]["raw"])])
    saved = reload_items(engine)
    assert "Weapon 2" in saved and "Weapon 2 Swap" not in saved


def test_recovery_and_socket(engine):
    call = engine.call
    call("build_new", className="Sorceress", level=90)
    call("equipment_apply", auto=True, skill="Spark", stage=7)
    call("gems_apply", skill="Spark")
    prior = call("catalog_loadout")
    call("loadout_create", name="Endgame")
    call("passives_apply", nodes=[28544])
    plan = utilities(engine, includeUtilities=True)
    rows = by_slot(plan["recommendations"])
    assert rows["Flask 1"]["base"] == "Ultimate Life Flask"
    assert rows["Flask 2"]["base"] == "Ultimate Mana Flask"
    assert all(rows[name]["recovery"] > 0 and rows[name]["candidates"] == 9 for name in ("Flask 1", "Flask 2"))
    assert "Immune to Freeze" in rows["Charm 1"]["protection"]
    assert rows["Charm 2"]["base"] == "Staunching Charm"
    assert "Charm 3" in by_slot(plan["skips"])
    assert rows["Jewel 28544"]["affixes"]
    assert rows.keys() == by_slot(plan["items"]).keys()
    saved = reload_items(engine)
    assert call("build_info")["mainSkill"] == "Spark"
    for name, row in rows.items():
        assert set(row["affixes"]) <= set(saved[name]["mods"])
    assert lua_exec(engine, """
        local env = POBMCP.util.env()
        return not next(env.flasks) and not next(env.charms)
    """)
    call("loadout_select", name="Default")
    assert call("catalog_loadout") == prior


@pytest.mark.parametrize("character,node,slots", [
    ("Ritualist", 34785, {"Ring 3"}),
    ("Assassin", 1053, {"Prospero's Coin 1", "Prospero's Coin 2"}),
])
def test_class_unlock(engine, character, node, slots):
    call = engine.call
    call("build_new", className=character, level=90)
    assert slots <= by_slot(utilities(engine)["skips"]).keys()
    call("passives_apply", nodes=[node], stage=7)
    plan = utilities(engine, includeUtilities=True)
    assert slots <= by_slot(plan["items"]).keys()
    assert slots <= reload_items(engine).keys()
