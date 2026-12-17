"""Check that switching trees preserves keystone-dependent equipment."""

from xml.etree import ElementTree as ET

import pytest

pytestmark = pytest.mark.engine


def test_giants_blood_transition(engine):
    call = engine.call
    call("build_new", className="Warrior", level=75)
    call("loadout_create", name="Dual")
    target = call("passives_search", query="Giant's Blood")["nodes"][0]
    call("passives_apply", nodes=[target["id"]], points=74)
    call("loadout_select", name="Default")
    root = ET.fromstring(call("build_export")["xml"])
    dual = root.find("Items/ItemSet[@title='Dual']")
    for item_id in ("1", "2"):
        item = ET.SubElement(root.find("Items"), "Item", id=item_id)
        item.text = f"Rarity: RARE\nBlade {item_id}\nCorroded Longsword\n--------\n+10 to Strength"
        dual.find(f"Slot[@name='Weapon {item_id}']").set("itemId", item_id)
    call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))

    def check(active):
        assert call("loadout_list")["active"] == active
        xml = call("build_export")["xml"]
        sets = ET.fromstring(xml).findall("Items/ItemSet")
        assert [s.find("Slot[@name='Weapon 2']").get("itemId") for s in sets] == ["0", "2"]
        assert len(call("catalog_loadout")["items"]) == (2 if active == "Dual" else 0)
        return xml

    check("Default")
    call("loadout_select", name="Dual")
    call("build_load_xml", xml=check("Dual"))
    check("Dual")
    call("loadout_select", name="Default")
    check("Default")
    call("build_undo")
    check("Dual")
    call("loadout_select", name="Default")
    call("build_load_xml", xml=check("Default"))
    call("loadout_select", name="Dual")
    check("Dual")

    root.find("Tree/Spec[@title='Dual']").set("nodes", root.find("Tree/Spec").get("nodes"))
    call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    call("loadout_select", name="Dual")
    assert len(call("catalog_loadout")["items"]) == 1
