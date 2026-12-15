"""PoB combat windows, resource recovery and report isolation."""

from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


def test_combat(engine):
    lua_exec(engine, """
        if not POBMCP.handlers.combat_report then
            for name, handler in pairs(dofile(POBMCP_API_DIR .. "/combat.lua")) do
                POBMCP.handlers[name] = handler
            end
        end
    """)
    engine.call("build_new", className="Sorceress", level=12)
    root = ET.fromstring(engine.call("build_export")["xml"])
    for name in ("SparkPlayer", "FlameWallPlayer"):
        group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true",
                              includeInFullDPS=str(name == "SparkPlayer").lower())
        ET.SubElement(group, "Gem", skillId=name, level="5", quality="0", enabled="true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    options = engine.call("combat_options", query="shock")["options"]
    assert {o["var"]: o["type"] for o in options} == {
        "conditionEnemyShocked": "check", "conditionShockEffect": "count",
    }
    shock = dict(conditionEnemyShocked=True, conditionShockEffect=20)
    engine.call("combat_apply", enemy="boss", config=shock)
    oracle = lua_exec(engine, """
        local b = POBMCP.util.build()
        return b.calcsTab.calcs.calcFullDPS(b, "CALCULATOR", {}).combinedDPS
    """)
    before = engine.call("build_export")
    history = lua_exec(engine, "return #POBMCP.util.history")
    active = dict(name="Shock", weight=0.2, config=shock, reason="Assumed short shock")
    normal = dict(name="Baseline", weight=0.5, config={}, reason="No shock")
    report = engine.call("combat_report", states=[active, normal])
    high, low = report["states"]
    assert high["metric"] == "FullDPS" and high["components"][0]["name"] == "Spark"
    assert high["fullDPS"] == pytest.approx(oracle)
    assert report["burstDPS"] == high["dps"] > low["dps"] > 0
    assert report["sustainedDPS"] == pytest.approx(oracle * 0.2 + low["dps"] * 0.5)
    assert report["downtime"] == pytest.approx(0.3) and report["hypothetical"]
    automatic = engine.call("combat_report")
    row = automatic["states"][0]
    assert automatic["enemy"] == "boss" and not automatic["hypothetical"]
    assert row["dps"] == pytest.approx(low["dps"])
    assert any(s["name"] == "Flame Wall" and s["buffs"] and s["excluded"] for s in row["sources"])
    mana = row["sustain"]["resources"]["Mana"]
    assert 0 < mana["netRegen"] < mana["perSecond"]
    assert row["weight"] == pytest.approx(mana["netRegen"] / mana["perSecond"])
    assert row["cycle"] == pytest.approx(row["activeSeconds"] + row["idleSeconds"])
    assert row["durationCoverage"] == pytest.approx(row["duration"] / row["cycle"])
    assert automatic["sustainedDPS"] == pytest.approx(row["dps"] * row["weight"])
    comparison = automatic["comparison"]
    assert comparison["mapping"]["burstDPS"] > row["dps"] > comparison["pinnacle"]["burstDPS"]
    with pytest.raises(PobError, match="total"):
        engine.call("combat_report", states=[dict(active, weight=0.6), normal])
    for config, message in [
        ({"unsupportedToggle": True}, "Unsupported"),
        ({"conditionEnemyShocked": 1}, "boolean"),
        ({"conditionShockEffect": 20}, "requires"),
        ({"conditionMoving": True, "conditionStationary": 2}, "Incompatible"),
    ]:
        with pytest.raises(PobError, match=message):
            engine.call("combat_report", states=[dict(active, config=config)])
    lua_exec(engine, """
        local U = POBMCP.util
        local original = U.warnings
        U.warnings = function()
            U.warnings = original
            error("measurement failed")
        end
    """)
    with pytest.raises(PobError, match="measurement failed"):
        engine.call("combat_report", enemy="mapping")
    assert engine.call("build_export") == before
    assert lua_exec(engine, "return #POBMCP.util.history") == history
    assert lua_exec(engine, "return POBMCP.util.output().FullDPS") == pytest.approx(oracle)
    engine.call("build_load_xml", xml=before["xml"])
    assert lua_exec(engine, "return POBMCP.util.output().FullDPS") == pytest.approx(oracle)
    root.find("Skills/SkillSet/Skill").set("includeInFullDPS", "false")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    haste = dict(active, config={"buffOnslaught": True}, name="Onslaught", reason="Brief speed buff")
    fast, plain = engine.call("combat_report", states=[haste, normal])["states"]
    assert fast["metric"] == plain["metric"] == "CombinedDPS"
    assert fast["dps"] > plain["dps"] > 0
