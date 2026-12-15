"""Connected passive allocation against the pinned PoB tree."""

from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def tree(engine):
    lua_exec(engine, """
        if not POBMCP.handlers.passives_apply then
            for name, handler in pairs(dofile(POBMCP_API_DIR .. "/passives.lua")) do
                POBMCP.handlers[name] = handler
            end
        end
    """)
    return engine.call


def test_passives(tree):
    tree("build_new", className="Deadeye", level=38)
    query = tree("passives_search", query="Attribute", ascendancy=False, limit=1)
    target = query["nodes"][0]
    assert target["cost"] == len(target["path"]) == 2
    assert target["path"][-1] == target["id"]
    before = tree("build_export")
    for options, message in [
        (dict(nodes=[target["id"]], points=1), "budget"),
        (dict(nodes=[56651, 8867], stage=3), "Disconnected"),
        (dict(nodes=[30], stage=2), "budget"),
        (dict(stage=3, ascendancyPoints=4), "ascendancyPoints"),
        (dict(points=38), "points"),
        (dict(level=12, stage=7, ascendancyPoints=8), "ascendancyPoints"),
    ]:
        with pytest.raises(PobError, match=message):
            tree("passives_apply", **options)
        assert tree("build_export") == before
    initial = tree("calc_stats", stats=["Dex"])["values"]["Dex"]
    result = tree("passives_apply", nodes=[target["id"], 30], stage=3)
    assert result["used"] == result["ascendancyUsed"] == 2
    assert result["attributes"]["Dex"]["value"] == initial + 5
    assert tree("build_info")["passivePoints"] == {"used": 2, "ascendancyUsed": 2}
    tree("build_load_xml", xml=tree("build_export")["xml"])
    nodes = {row["id"]: row for row in tree("passives_search", allocated=True)["nodes"]}
    assert nodes[target["id"]]["attribute"] == "Dexterity"
    assert nodes[30]["ascendancy"] == "Deadeye"
    assert tree("calc_stats", stats=["Dex"])["values"]["Dex"] == initial + 5
    changed = tree("passives_apply", refund=[target["path"][0]], nodes=[35234], stage=3)
    assert changed["used"] == 2
    assert {row["id"] for row in changed["nodes"] if not row.get("ascendancy")} == {56651, 35234}


@pytest.mark.parametrize(("ascendancy", "skill", "start"), [
    ("Deadeye", "Lightning Arrow", 56651),
    ("Stormweaver", "Spark", 4739),
])
def test_automatic_paths(tree, ascendancy, skill, start):
    tree("build_new", className=ascendancy, level=38)
    root = ET.fromstring(tree("build_export")["xml"])
    if ascendancy == "Deadeye":
        ET.SubElement(root.find("Items"), "Item", id="1").text = "Rarity: NORMAL\nCrude Bow"
        root.find("Items/ItemSet/Slot[@name='Weapon 1']").set("itemId", "1")
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
    ET.SubElement(group, "Gem", skillId=skill.replace(" ", "") + "Player", level="1", quality="0", enabled="true")
    tree("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    before = tree("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"]
    result = tree("passives_apply", auto=True, skill=skill, stage=3, level=38)
    assert result["used"] == 37 and result["ascendancyUsed"] == 2
    assert start in {row["id"] for row in result["nodes"]}
    assert {row["ascendancy"] for row in result["nodes"] if row.get("ascendancy")} == {ascendancy}
    tree("build_load_xml", xml=tree("build_export")["xml"])
    assert tree("build_info")["passivePoints"] == {"used": 37, "ascendancyUsed": 2}
    assert tree("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"] > before > 0
