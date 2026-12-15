"""Equipment selection and persistence against the pinned PoB engine."""

from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def gear(engine):
    lua_exec(engine, """
        if not POBMCP.handlers.equipment_apply then
            for name, fn in pairs(dofile(POBMCP_API_DIR .. "/equipment.lua")) do
                POBMCP.handlers[name] = fn
            end
        end
    """)
    return engine


def test_equipment(gear):
    gear.call("build_new", className="Ranger", level=12)
    life = gear.call("calc_stats", stats=["Life"])["values"]["Life"]
    ring = "Rarity: RARE\nVital Band\nIron Ring\n--------\n+25 to maximum Life"
    for slot in ("Helmet", "Ring 3", "Weapon 1 Swap", "Unknown"):
        with pytest.raises(PobError, match="slot|Invalid item"):
            gear.call("equipment_apply", items=[dict(slot=slot, raw=ring)])
    oracle = gear.call("upgrades_compare", slot="Ring 1", items=[ring], stats=["Life"])
    expected = oracle["candidates"][0]["values"]["Life"]
    assert expected > life
    gear.call("equipment_apply", items=[dict(slot="Ring 1", raw=ring)])
    assert gear.call("calc_stats", stats=["Life"])["values"]["Life"] == expected
    before = gear.call("build_export")
    found = gear.call("equipment_candidates", slot="Ring 2", query="Iron Ring")
    assert any(row["source"] == "base" and row["raw"] for row in found["candidates"])
    with pytest.raises(PobError, match="Incompatible offhand"):
        gear.call("equipment_apply", items=[
            dict(slot="Weapon 2", raw="Rarity: NORMAL\nTwig Focus"),
            dict(slot="Weapon 1", raw="Rarity: NORMAL\nCrude Bow"),
        ])
    for raw in ("Rarity: NORMAL\nComposite Bow", "Rarity: NORMAL\nWarden Bow", ring + "\n+55 to imaginary stat"):
        with pytest.raises(PobError, match="Invalid item"):
            gear.call("equipment_apply", items=[dict(slot="Ring 1" if raw.startswith(ring) else "Weapon 1", raw=raw)])
    assert gear.call("build_export") == before
    gear.call("build_new", className="Ranger", level=90)
    unique = gear.call("equipment_candidates", slot="Ring 1", query="Andvarius")["candidates"][0]
    assert unique["source"] == "unique"
    equipped = gear.call("equipment_apply", items=[dict(slot="Ring 1", raw=unique["raw"])])
    assert equipped["items"][0]["name"] == unique["name"]


@pytest.mark.parametrize("character,skill,main,off", [
    ("Ranger", "Lightning Arrow", "Bow", "Quiver"),
    ("Sorceress", "Spark", "Wand", "Focus"),
])
def test_automatic_gear(gear, character, skill, main, off):
    prior = 0
    for stage, level in enumerate([12, 25, 38, 50, 60, 65, 90], 1):
        gear.call("build_new", className=character, level=level)
        gear.call("loadout_create", name="Stage", resistancePenalty=-10 * (stage - 1))
        result = gear.call("equipment_apply", auto=True, skill=skill, stage=stage, level=level)
        items = {row["slot"]: row for row in result["items"]}
        assert len(items) == 10 and result["warnings"]
        assert items["Body Armour"]["base"] != "Golden Plate"
        assert items["Weapon 1"]["type"] == main and items["Weapon 2"]["type"] == off
        assert all(row["source"] == "hypothetical" and row["affixes"] for row in items.values())
        xml = gear.call("build_export")["xml"]
        root = ET.fromstring(xml)
        for slot in items:
            assert int(root.find(f"Items/ItemSet[@title='Stage']/Slot[@name='{slot}']").get("itemId")) > 0
        stats = ["Life", "FireResist", "ColdResist", "LightningResist"]
        values = gear.call("calc_stats", stats=stats)["values"]
        assert values["Life"] > prior and min(values[key] for key in stats[1:]) >= 0
        prior = values["Life"]
        gear.call("build_load_xml", xml=xml)
        assert gear.call("calc_stats", stats=stats)["values"] == values
