"""Compare combat windows and generation gates with native PoB outputs."""

import json
from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec

pytestmark = pytest.mark.engine


def _fixture(engine, *groups, include=True):
    engine.call("build_new", className="Witch", level=80)
    root = ET.fromstring(engine.call("build_export")["xml"])
    for names in groups:
        group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true", includeInFullDPS=str(include).lower())
        for skill in names.split():
            ET.SubElement(group, "Gem", skillId=skill, enabled="true", level="10", quality="0")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    return json.loads(lua_exec(engine, """
        local b = POBMCP.util.build()
        b.configTab.input.enemyIsBoss = "Boss"
        b.configTab:BuildModList()
        POBMCP.util.recalc()
        local full = b.calcsTab.calcs.calcFullDPS(b, "CALCULATOR", {})
        local out = b.calcsTab.mainOutput
        table.sort(full.skills, function(a, b) return a.dps * a.count > b.dps * b.count end)
        local ref = { FullDPS = full.combinedDPS, SkillDPS = full.skills, FullDotDPS = full.TotalDotDPS }
        for k in ("AverageDamage CombinedDPS TotalDPS TotalDotDPS TotalDot ManaCost ManaPerSecondCost ManaRegenRecovery "
            .. "Life EnergyShield FireResist ColdResist LightningResist ChaosResist Armour Evasion PhysicalDamageReduction "
            .. "PhysicalMaximumHitTaken FireMaximumHitTaken SpiritReserved SpiritUnreserved LifeRegenRecovery EnergyShieldRegenRecovery"):gmatch("%S+") do
            ref[k] = out[k]
        end
        if out.Minion then ref.Minion = { CombinedDPS = out.Minion.CombinedDPS } end
        return require("dkjson").encode(ref)
    """))


def _compare(actual, expected):
    if isinstance(expected, dict):
        for key, value in expected.items():
            _compare(actual[key], value)
    elif isinstance(expected, list):
        assert len(actual) == len(expected)
        for row, ref in zip(actual, expected):
            _compare(row, ref)
    elif isinstance(expected, float):
        assert actual == pytest.approx(expected, rel=1e-6, abs=1e-6)
    else:
        assert actual == expected


def test_spark_boss(engine):
    ref = _fixture(engine, "SparkPlayer")
    report = engine.call("combat_report", floors={"Life": ref["Life"], "Armour": 1})
    row = report["states"][0]
    assert report["enemy"] == "boss" and report["floorFailures"] == ["Armour below floor 1 or unknown"]
    _compare(row["native"], ref)
    fraction = ref["ManaRegenRecovery"] / ref["ManaPerSecondCost"]
    mana = row["sustain"]["resources"]["Mana"]
    assert mana["cost"] == ref["ManaCost"]
    assert mana["perSecond"] == pytest.approx(ref["ManaPerSecondCost"])
    assert mana["netRegen"] == pytest.approx(ref["ManaRegenRecovery"])
    assert 0 < fraction < 1 and row["overlapUnknown"]
    assert report["burstDPS"] == pytest.approx(ref["FullDPS"])
    assert report["sustainedDPS"] == pytest.approx(ref["FullDPS"] * fraction)
    measured = engine.call("generate_measure", floors={"Armour": 1}, points=79, ascendancyPoints=8)
    assert report["floorFailures"][0] in measured["failures"]


def test_flame_wall(engine):
    ref = _fixture(engine, "FlameWallPlayer")
    report = engine.call("combat_report")
    row = report["states"][0]
    _compare(row["native"], ref)
    assert row["duration"] > row["cycle"] and row["dotWeight"] == 1
    assert 0 < ref["TotalDot"] < ref["FullDotDPS"]
    assert report["sustainedDPS"] == pytest.approx(ref["TotalDot"] + row["weight"] * (ref["FullDPS"] - ref["TotalDot"]))
    window = dict(name="Wall", weight=0.25, config={}, reason="One quarter of the phase")
    assert engine.call("combat_report", states=[window])["sustainedDPS"] == pytest.approx(ref["FullDPS"] / 4)


def test_minion(engine):
    ref = _fixture(engine, "SummonSkeletalArsonistsPlayer")
    report = engine.call("combat_report")
    row = report["states"][0]
    assert ref["Minion"]["CombinedDPS"] > 0 and ref["SpiritReserved"] == 42
    _compare(row["native"], ref)
    assert report["burstDPS"] > 0 and row["sustain"]["unknown"] and not report["sustainKnown"]


def test_trigger(engine):
    ref = _fixture(engine, "MetaCastOnCritPlayer SparkPlayer")
    report = engine.call("combat_report")
    row = report["states"][0]
    assert ref["SkillDPS"][0]["name"] == "Spark" and ref["FullDPS"] > 0 == ref["ManaCost"]
    assert row["sustain"].get("unknown") and not row["sustain"]["sustainable"]
    assert "Trigger rate and costs unknown." in row["warnings"]
    assert any(s["name"] == "Spark" and s["triggered"] for s in row["sources"])
    _compare(row["native"], ref)
    assert "Resource sustain unknown" in engine.call("generate_measure", floors={}, points=79, ascendancyPoints=8)["failures"]


def test_multiple_groups(engine):
    ref = _fixture(engine, "SparkPlayer", "FlameWallPlayer")
    report = engine.call("combat_report")
    row = report["states"][0]
    _compare(row["native"], ref)
    assert ref["FullDPS"] > ref["CombinedDPS"] and not report["sustainKnown"]
    assert report["sustainedDPS"] == 0 < report["burstDPS"]


def test_average_mode(engine):
    ref = _fixture(engine, "FlameblastPlayer", include=False)
    report = engine.call("combat_report")
    row = report["states"][0]
    assert ref["CombinedDPS"] == ref["AverageDamage"] > 0 and ref["FullDPS"] == 0
    assert row["averageMode"] and row["metric"] == "unavailable"
    assert report["burstDPS"] == report["sustainedDPS"] == 0
    assert not report["sustainKnown"]
    full = _fixture(engine, "FlameblastPlayer")
    measured = engine.call("combat_report")["states"][0]
    assert full["FullDPS"] > 0 and measured["metric"] == "FullDPS"
    _compare(measured["native"], full)
