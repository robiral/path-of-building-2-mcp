"""Native build edits and read-only queries against pinned PoB2."""

import asyncio
import json
from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec

from pob2_mcp import app
from pob2_mcp.engine import PobError
from pob2_mcp.server import server

pytestmark = pytest.mark.engine


@pytest.fixture
def spells(engine):
    engine.call("build_new", name="Spells", className="Sorceress", level=12)
    root = ET.fromstring(engine.call("build_export")["xml"])
    for name in ("SparkPlayer", "FlameWallPlayer"):
        group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true", includeInFullDPS="true")
        ET.SubElement(group, "Gem", skillId=name, level="1", quality="0", enabled="true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"), name="Spells")
    return engine.call


@pytest.fixture
def isolated_history(engine):
    restore = lua_exec(engine, """
        local U = POBMCP.util
        local saved = U.history
        U.history = {}
        return function() U.history = saved end
    """)
    try:
        yield engine.call
    finally:
        engine._executor.submit(restore).result()


@pytest.mark.usefixtures("isolated_history")
def test_character_rollback(engine):
    call = engine.call
    call("build_new", className="Deadeye", level=38, name="Original")
    before = call("build_export")
    info = call("build_info")
    for method, args, message in [
        ("build_set_character", dict(className="Witch", ascendancy="Deadeye"), "Unknown ascendancy"),
        ("build_new", dict(className="Unknown"), "Unknown class"),
        ("build_load_xml", dict(xml="<PathOfBuilding2>"), "error|corrupt"),
    ]:
        with pytest.raises(PobError, match=message):
            call(method, **args)
        assert call("build_export") == before
        assert call("build_info") == info
    info = call("build_load_xml", **before)
    before = call("build_export")
    call("build_set_character", level=45, ascendancy="Pathfinder")
    native = lua_exec(engine, "local b = __mainObject__.main.modes.BUILD; return b.characterLevel, b.spec.curAscendClassName")
    assert native == (45, b"Pathfinder")
    call("build_new", name="Temporary")
    assert call("build_undo", steps=2)["info"] == info
    assert call("build_export") == before


def test_character_rollback_at_capacity(engine, isolated_history):
    call = isolated_history
    call("build_new", className="Deadeye", level=38, name="Original")
    call("build_load_xml", **call("build_export"))
    lua_exec(engine, 'for i = 1, 40 do POBMCP.util.checkpoint("entry " .. i) end')
    info = call("build_info")
    assert info["historyDepth"] == 40
    before = call("build_export")
    call("build_set_character", level=45, ascendancy="Pathfinder")
    call("build_new", name="Temporary")
    assert call("build_info")["historyDepth"] == 40
    result = call("build_undo", steps=2)
    assert result["remaining"] == 38
    assert result["info"] == dict(info, historyDepth=38)
    assert call("build_export") == before
    assert call("build_undo", steps=38)["undone"] == "entry 3"


def test_config_patch(spells, engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    before = spells("build_export")
    shock = dict(conditionEnemyShocked=True, conditionShockEffect=20)
    spells("config_set", changes=dict(shock, enemyIsBoss="Boss", resistancePenalty=-10))
    current = {row["var"]: row.get("current") for row in spells("config_get")["options"]}
    assert current.items() >= shock.items()
    native = lua_exec(engine, """
        local b = __mainObject__.main.modes.BUILD
        local i = b.configTab.input
        return i.enemyIsBoss, i.resistancePenalty, i.conditionShockEffect, b.calcsTab.mainOutput.CombinedDPS
    """)
    assert native[:3] == (b"Boss", -10, 20)
    saved = spells("build_export")
    for changes in ({"enemyIsBoss": "fake"}, {"unknown": None}, {"conditionShockEffect": True}):
        with pytest.raises(PobError):
            spells("config_set", changes=changes)
        assert spells("build_export") == saved
    patch = {"conditionShockEffect": None, "conditionEnemyShocked": False}
    response = asyncio.run(server.call_tool("set_config", {"changes": patch}))
    assert not response.is_error, response.content
    options = json.loads(response.content[0].text)["options"]
    assert {row["var"]: row.get("current") for row in options}.items() >= patch.items()
    cleared = lua_exec(engine, """
        local b = __mainObject__.main.modes.BUILD
        local i = b.configTab.input
        return i.enemyIsBoss, i.resistancePenalty, i.conditionShockEffect, b.calcsTab.mainOutput.CombinedDPS
    """)
    assert cleared[:3] == (b"Boss", -10, None)
    assert native[3] > cleared[3] > 0
    spells("build_undo", steps=2)
    assert spells("build_export") == before


def test_skill_stats(spells, engine):
    before = spells("build_export")
    keys = ["CombinedDPS", "AverageDamage", "TotalDotDPS", "ManaCost", "ManaRegen", "Life", "FireResist"]
    for index, name in enumerate(("Spark", "Flame Wall"), 1):
        row = spells("skill_stats", group=index, stats=keys + ["UnknownStat"])
        assert row["skill"] == name and "UnknownStat" in row["missing"]
        native = lua_exec(engine, f"""
            local b = __mainObject__.main.modes.BUILD
            local output = b.calcsTab:GetMiscCalculator()({{ mainSocketGroup = {index} }}, false)
            return output.CombinedDPS, output.AverageDamage, output.TotalDotDPS, output.ManaCost,
                output.ManaRegen, output.Life, output.FireResist
        """)
        expected = {key: value for key, value in zip(keys, native) if value is not None}
        assert row["values"] == pytest.approx(expected, rel=1e-6, abs=1e-6)
        assert expected["CombinedDPS"] > 0
    assert spells("build_export") == before
    with pytest.raises(PobError, match="socket group"):
        spells("skill_select", group=999)
    spells("skill_select", group=2)
    assert spells("build_info")["mainSkill"] == "Flame Wall"
    assert lua_exec(engine, "return __mainObject__.main.modes.BUILD.calcsTab.input.skill_number") == 2
    spells("build_undo")
    assert spells("build_export") == before


def test_scoped_gems(spells):
    spells("skill_select", group=2)
    before = spells("build_export")
    first = spells("catalog_loadout")["skills"][0]
    spells("assembly_apply", gems={"skill": "Spark", "supports": ["Rapid Casting I"]})
    groups = spells("catalog_loadout")["skills"]
    assert groups[0] == first
    assert groups[1]["main"] and groups[1]["gems"][1]["name"] == "Rapid Casting I"
    spells("build_undo")
    assert spells("build_export") == before


@pytest.mark.parametrize("supports", [[], ["Rapid Casting I"]])
def test_assembled_gems_survive_config_undo(engine, supports):
    call = engine.call
    call("build_new", name="Lead", className="Sorceress", level=60)
    secondary = {"skill": "Flame Wall", "includeInFullDPS": False}
    call("assembly_apply", gems={"skill": "Spark", "supports": supports, "groups": [secondary]})
    before = call("build_export")["xml"]
    assert len(ET.fromstring(before).findall("Skills/SkillSet/Skill/Gem")) == 2 + len(supports)
    shock = {"conditionEnemyShocked": True, "conditionShockEffect": 25}
    call("config_set", changes=dict(shock, enemyIsBoss="Boss"))
    call("config_set", changes=dict.fromkeys(shock))
    call("build_undo", steps=2)
    assert call("build_export")["xml"] == before


def test_active_slots(spells, engine):
    before = spells("build_export")
    ring = "Rarity: RARE\nVital Band\nIron Ring\n--------\n+25 to maximum Life"
    spells("assembly_apply", equipment={"items": [{"slot": "Ring 2", "raw": ring}]})
    rows = {row["slot"]: row for row in spells("equipment_slots")["slots"]}
    assert rows["Ring 1"]["item"] is None and "Ring 3" not in rows and "Weapon 1 Swap" not in rows
    native = lua_exec(engine, """
        local t = __mainObject__.main.modes.BUILD.itemsTab
        local id = t.activeItemSet["Ring 2"].selItemId
        return id, t.items[id].raw
    """)
    assert rows["Ring 2"]["itemId"] == native[0] > 0
    assert rows["Ring 2"]["item"]["raw"] == native[1].decode()
    spells("build_undo")
    assert spells("build_export") == before


def test_scoped_passives(engine):
    call = engine.call
    call("build_new", className="Deadeye", level=38)
    call("assembly_apply", passives={"nodes": [30], "stage": 3})
    before = call("build_export")
    result = call("assembly_apply", passives={"nodes": [56651]})["passives"]
    counts = lua_exec(engine, "return __mainObject__.main.modes.BUILD.spec:CountAllocNodes()")
    assert (result["used"], result["ascendancyUsed"]) == counts[:2] == (1, 2)
    with pytest.raises(PobError, match="budget"):
        call("assembly_apply", passives={"refund": [56651], "ascendancyPoints": 0})
    assert call("build_info")["passivePoints"] == {"used": 1, "ascendancyUsed": 2}
    call("build_undo")
    assert call("build_export") == before
