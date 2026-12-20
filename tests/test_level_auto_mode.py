"""Verify characterLevelAutoMode recalculation, XML persistence and weapon-set switching."""

from __future__ import annotations

import asyncio
import json
from xml.etree import ElementTree as ET

import pytest

from pob2_mcp import app
from pob2_mcp.engine import PobError
from pob2_mcp.toolset_build import set_character

pytestmark = pytest.mark.engine


def _call(tool, **args):
    return json.loads(asyncio.run(tool(**args)))


def _life(engine):
    return engine.call("calc_stats", stats=["Life"])["values"]["Life"]


def _dps(engine):
    return engine.call("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"]


def test_level_auto_mode_persists_and_scales(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    call = engine.call

    call("build_new", className="Ranger", ascendancy="Deadeye", level=1)
    ref_l1_life = _life(engine)

    call("build_new", className="Ranger", ascendancy="Deadeye", level=50)
    l50_life = _life(engine)
    assert call("build_info")["level"] == 50
    assert call("build_info")["levelAutoMode"] is False
    assert l50_life > ref_l1_life + 500

    res = _call(set_character, level_auto_mode=True)
    assert "levelAutoMode" in res["changed"]
    info = call("build_info")
    assert info["levelAutoMode"] is True
    assert info["level"] == 1
    assert _life(engine) == ref_l1_life
    assert any(line.startswith("Total Life:") for line in res["statChanges"])

    _call(set_character, level=50)
    assert call("build_info")["level"] == 50
    assert call("build_info")["levelAutoMode"] is False
    manual_xml = call("build_export")["xml"]
    assert ET.fromstring(manual_xml).find("Build").get("characterLevelAutoMode") == "false"

    with pytest.raises(PobError, match="boolean"):
        call("build_set_character", levelAutoMode="yes")

    call("build_new", className="Ranger", ascendancy="Deadeye", level=40)
    call("loadout_create", name="Act 2")
    call("passives_apply", auto=True, skill="Lightning Arrow", points=32, ascendancyPoints=0)
    assert call("build_info")["passivePoints"]["used"] == 32

    root = ET.fromstring(call("build_export")["xml"])
    items = root.find("Items")
    bow = ET.SubElement(items, "Item", id="1")
    bow.text = "Rarity: RARE\nWind Piercer\nCrude Bow\n--------\n+40 to maximum Life"
    swap_bow = ET.SubElement(items, "Item", id="2")
    swap_bow.text = "Rarity: RARE\nStorm Piercer\nWarmonger Bow\n--------\n+90 to maximum Life\nAdds 20 to 35 Physical Damage"
    act2_items = root.find("Items/ItemSet[@title='Act 2']")
    act2_items.find("Slot[@name='Weapon 1']").set("itemId", "1")
    act2_items.find("Slot[@name='Weapon 1 Swap']").set("itemId", "2")
    act2_skills = root.find("Skills/SkillSet[@title='Act 2']")
    group = ET.SubElement(act2_skills, "Skill", enabled="true")
    ET.SubElement(group, "Gem", skillId="LightningArrowPlayer", level="2", quality="0", enabled="true")
    call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))

    _call(set_character, level_auto_mode=True)
    assert call("build_info")["level"] == 28
    exported_xml = call("build_export")["xml"]
    assert ET.fromstring(exported_xml).find("Build").get("characterLevelAutoMode") == "true"

    reloaded = call("build_load_xml", xml=exported_xml)
    assert reloaded["levelAutoMode"] is True
    assert reloaded["level"] == 28
    l28_life = _life(engine)
    l28_dps = _dps(engine)
    assert l28_life > ref_l1_life + 300
    assert l28_dps > 0

    low = call("loadout_select", name="Default")
    assert low["active"] == "Default"
    assert low["sharedLevel"] == 1
    assert call("build_info")["level"] == 1
    assert _life(engine) == ref_l1_life

    high = call("loadout_select", name="Act 2")
    assert high["active"] == "Act 2"
    assert high["sharedLevel"] == 28
    assert high["activeWeaponSet"] == 1
    assert call("build_info")["level"] == 28
    assert _life(engine) == l28_life
    assert _dps(engine) == l28_dps
    assert not any("Warmonger Bow" in w for w in call("build_info")["warnings"])

    ws2 = call("loadout_select", name="Act 2", weaponSet=2)
    assert ws2["activeWeaponSet"] == 2
    assert call("equipment_slots")["weaponSet"] == 2
    assert _life(engine) >= l28_life + 50
    assert _dps(engine) > l28_dps * 5
    assert any("Warmonger Bow" in w for w in call("build_info")["warnings"])

    ws1 = call("loadout_select", name="Act 2", weaponSet=1)
    assert ws1["activeWeaponSet"] == 1
    assert call("equipment_slots")["weaponSet"] == 1
    assert _life(engine) == l28_life
    assert _dps(engine) == l28_dps
    assert not any("Warmonger Bow" in w for w in call("build_info")["warnings"])

    saved = call("build_export")
    for bad in (0, 3, 1.5, "2"):
        with pytest.raises(PobError, match="weaponSet"):
            call("loadout_select", name="Act 2", weaponSet=bad)
        with pytest.raises(PobError, match="weaponSet"):
            call("loadout_weapon_set", weaponSet=bad)
    assert call("build_export") == saved

    assert call("loadout_weapon_set", weaponSet=2)["activeWeaponSet"] == 2
    assert call("equipment_slots")["weaponSet"] == 2
    call("build_undo")
    assert call("loadout_list")["activeWeaponSet"] == 1
