"""Check native damage attribution and isolation using the pinned PoB engine."""

from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec
from test_parity_a import _compare, _fixture

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_CONDITIONS = ("conditionKilledRecently", "conditionKilledShockedLast3Seconds", "conditionSurrounded")
_MOD = "100% increased Damage"


def _configure(engine, skill, include):
    _fixture(engine, skill, include=include)
    root = ET.fromstring(engine.call("build_export")["xml"])
    root.find("Skills/SkillSet/Skill").set("groupCount", "2")
    config = root.find("Config/ConfigSet")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    stats = ["CombinedDPS", "FullDPS", "AverageDamage"]
    clean = engine.call("calc_stats", stats=stats)["values"]
    for key in _CONDITIONS:
        ET.SubElement(config, "Input", name=key, boolean="true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    stripped = engine.call("calc_stats", stats=stats)["values"]
    ET.SubElement(config, "Input", name="customMods", string=_MOD)
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    return clean, stripped


def _state(engine):
    return engine.call("build_export"), engine.call("config_get"), engine.call("build_info")


def test_combat_report_isolates_modifier_blocks(engine):
    clean = _fixture(engine, "SparkPlayer", include=False)
    comparison = engine.call("combat_report")["comparison"]
    root = ET.fromstring(engine.call("build_export")["xml"])
    config = root.find("Config/ConfigSet")
    for enabled in ("true", "false"):
        ET.SubElement(config, "CustomModifierBlock", enabled=enabled, title=enabled).text = _MOD
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    configured = engine.call("calc_stats", stats=["CombinedDPS"])
    assert configured["values"]["CombinedDPS"] > clean["CombinedDPS"]
    before = _state(engine)
    report = engine.call("combat_report")
    assert report["burstDPS"] == pytest.approx(clean["CombinedDPS"])
    _compare(report["comparison"], comparison)
    assert _state(engine) == before
    assert engine.call("calc_stats", stats=["CombinedDPS"]) == configured
    lua_exec(engine, """
        local U = POBMCP.util
        local original = U.warnings
        U.warnings = function()
            U.warnings = original
            local tab = U.build().configTab
            assert(#tab.configSets[tab.activeConfigSetId].customModsList == 0)
            error("forced combat failure")
        end
    """)
    with pytest.raises(PobError, match="forced combat failure"):
        engine.call("combat_report", enemy="mapping")
    assert _state(engine) == before
    assert engine.call("calc_stats", stats=["CombinedDPS"]) == configured


@pytest.mark.parametrize(("skill", "include", "metric"), [
    ("SparkPlayer", False, "CombinedDPS"),
    ("SparkPlayer", True, "FullDPS"),
    ("FlameblastPlayer", False, "unavailable"),
])
def test_native_damage(engine, skill, include, metric):
    clean, stripped = _configure(engine, skill, include)
    stats = [*clean, "TotalDPS", "TotalDotDPS", "CritChance", "CritMultiplier", "HitChance",
             "Speed", "ManaCost", "ManaPerSecondCost", "ManaRegenRecovery", "SkillDPS"]
    expected = engine.call("calc_stats", stats=stats)["values"]
    before = _state(engine)
    report = engine.call("damage_audit")
    assert _state(engine) == before
    assert report["mainSkill"] == before[2]["mainSkill"]
    assert report["treeVersion"] == before[2]["treeVersion"]
    group = report["groups"][0]
    assert group["main"] and group["enabled"] and group["count"] == 2
    assert group["includeInFullDPS"] is include
    config = report["untrustedConfig"]
    assert all(config["input"][key] for key in _CONDITIONS)
    assert _MOD == (config["input"].get("customMods") or config["customModsList"][0]["text"])
    row = report["configured"]
    _compare(row["native"], expected)
    assert row["metric"] == metric
    assert row.get("dps") == expected.get(metric)
    assert row["averageMode"] is (metric == "unavailable")
    assert (expected["FullDPS"] > 0) is include
    assert expected["CombinedDPS"] > stripped["CombinedDPS"]
    for name, ref, previous in (("withoutCustomMods", stripped, expected), ("withoutConditions", clean, stripped)):
        _compare(report[name]["native"], ref)
        _compare(report[name]["delta"], {key: value - previous[key] for key, value in ref.items()})
    boss = report["boss"]
    assert boss["enemy"] == "boss"
    assert boss["states"][0]["native"]["CombinedDPS"] == pytest.approx(clean["CombinedDPS"])
    if metric == "unavailable":
        assert boss["unverified"] and boss["reasons"] and not boss["sustainKnown"]
        assert boss["sustainedDPS"] == 0


def test_restore_on_error(engine):
    _configure(engine, "SparkPlayer", False)
    before = _state(engine)
    lua_exec(engine, """
        local h = POBMCP.handlers
        h.originalCombat = h.combat_report
        h.combat_report = function()
            local input = POBMCP.util.build().configTab.input
            assert(not (input.conditionKilledRecently or input.conditionKilledShockedLast3Seconds or input.conditionSurrounded))
            error("forced boss failure")
        end
    """)
    try:
        with pytest.raises(PobError, match="forced boss failure"):
            engine.call("damage_audit")
    finally:
        lua_exec(engine, "local h = POBMCP.handlers; h.combat_report, h.originalCombat = h.originalCombat, nil")
    assert _state(engine) == before
