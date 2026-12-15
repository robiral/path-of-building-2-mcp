"""Real-engine gem selection and persistence."""

from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def gems(engine):
    lua_exec(engine, """
        for method, handler in pairs(dofile(POBMCP_API_DIR .. "/gems.lua")) do
            POBMCP.handlers[method] = handler
        end
    """)
    return engine.call


def equip(gems, slot, raw):
    root = ET.fromstring(gems("build_export")["xml"])
    item_id = str(len(root.findall("Items/Item")) + 1)
    ET.SubElement(root.find("Items"), "Item", id=item_id).text = raw
    root.find(f"Items/ItemSet/Slot[@name='{slot}']").set("itemId", item_id)
    gems("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def test_attack(gems):
    gems("build_new", className="Ranger", level=12)
    with pytest.raises(PobError, match="[Ww]eapon|Bow"):
        gems("gems_apply", skill="Lightning Arrow")
    equip(gems, "Weapon 1", "Rarity: NORMAL\nCrude Bow")
    base = gems("gems_apply", skill="Lightning Arrow")
    auto = gems("gems_apply", skill="Lightning Arrow", stage=1, auto=True)
    assert auto["groups"][0]["includeInFullDPS"]
    assert 0 < base["combinedDPS"] < auto["combinedDPS"]
    assert 1 <= len(auto["groups"][0]["supports"]) <= 2
    assert auto["groups"][0]["requirements"]["Dex"] <= 15


def test_late_spell(gems):
    gems("build_new", className="Sorceress", level=12)
    with pytest.raises(PobError, match="tier 11"):
        gems("gems_apply", skill="Comet")
    start = gems("gems_apply", skill="Comet", auto=True)
    assert start["groups"][0]["variantId"] == "Spark" and start["warnings"]
    assert start["groups"][0]["includeInFullDPS"] and start["combinedDPS"] > 0
    gems("build_set_character", level=65)
    equip(gems, "Ring 1", "Rarity: RARE\nLearned Band\nIron Ring\n--------\n+100 to Intelligence")
    end = gems("gems_apply", skill="Comet", auto=True)
    assert end["skill"] == "Comet" and end["groups"][0]["gemLevel"] >= 11
    assert end["combinedDPS"] > start["combinedDPS"]
    assert end["groups"][0]["includeInFullDPS"]
    reserved = gems("gems_apply", skill="Comet", groups=[dict(skill="Arctic Armour")])
    assert not reserved["groups"][1]["includeInFullDPS"]
    assert 0 <= reserved["spiritUnreserved"] < end["spiritUnreserved"]


def test_supports(gems):
    gems("build_new", className="Sorceress", level=12)
    found = gems("gems_supports", skill="Spark", query="Rapid")
    assert [gem["name"] for gem in found["supports"]] == ["Rapid Casting I"]
    for names in [["Rapid Attacks I"], ["Rapid Casting II"], ["Rapid Casting I"] * 2]:
        with pytest.raises(PobError, match="support"):
            gems("gems_apply", skill="Spark", supports=names)
    group = gems("gems_apply", skill="Spark", supports=["Rapid Casting I"])["groups"][0]
    assert group["includeInFullDPS"] and group["supports"] == ["Rapid Casting I"]


def test_persistence(gems):
    gems("build_new", className="Sorceress", level=12)
    gems("gems_apply", skill="Spark", supports=["Rapid Casting I"], count=2,
         groups=[dict(skill="Flame Wall", includeInFullDPS=False)])
    gems("build_load_xml", xml=gems("build_export")["xml"])
    main, second = gems("catalog_loadout")["skills"][:2]
    assert main["main"] and main["enabled"] and second["enabled"]
    assert [gem["variantId"] for gem in main["gems"]] == ["Spark", "RapidCastingSupport"]
    assert second["gems"][0]["name"] == "Flame Wall"
    root = ET.fromstring(gems("build_export")["xml"])
    first, other = root.findall("Skills/SkillSet/Skill")[:2]
    assert first.get("includeInFullDPS") == "true" and first.get("groupCount") == "2"
    assert other.get("includeInFullDPS") == "false"
