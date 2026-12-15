"""Compare MCP calculation results against fresh native PoB environments."""

import json
from operator import itemgetter
from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


def load_skill(engine, *skills):
    engine.call("build_new", className="Sorceress", level=60)
    root = ET.fromstring(engine.call("build_export")["xml"])
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true",
                          includeInFullDPS="true", mainActiveSkill=str(len(skills)))
    for skill in skills:
        ET.SubElement(group, "Gem", skillId=skill, level="10", quality="0", enabled="true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def native(engine):
    return json.loads(lua_exec(engine, """
        local b = POBMCP.util.build()
        local env = b.calcsTab.calcs.buildOutput(b, "MAIN")
        local function stats(o)
            local values = {}
            for key in ("Life EnergyShield Armour Evasion FireResist PhysicalDamageReduction TotalEHP "
                .. "PhysicalMaximumHitTaken FireMaximumHitTaken LifeRegenRecovery ManaRegenRecovery "
                .. "ManaLeechGainRate ManaCost ManaPerSecondCost AverageDamage TotalDPS TotalDot "
                .. "TotalDotDPS CombinedAvg CombinedDPS FullDPS LifeHasCost"):gmatch("%S+") do
                values[key] = o[key]
            end
            return values
        end
        return require("dkjson").encode({
            player = stats(env.player.output), minion = env.minion and stats(env.minion.output),
            skills = env.player.output.SkillDPS, enemy = b.configTab.input.enemyIsBoss,
            penalty = b.configTab.input.resistancePenalty
        })
    """))


def approx(value):
    return pytest.approx(value, abs=1e-6, rel=1e-6)


def test_damage(engine):
    for skills in [("SparkPlayer",), ("FlameWallPlayer",), ("SummonSkeletalArsonistsPlayer",),
                   ("MetaCastOnCritPlayer", "SparkPlayer")]:
        load_skill(engine, *skills)
        expected = native(engine)
        assert expected["player"]["FullDPS"] > 0
        if len(skills) > 1:
            assert "trigger" in expected["skills"][0]
        if skills[0] == "FlameWallPlayer":
            assert expected["player"]["TotalDotDPS"] > 0
        rows = engine.call("calc_stats", stats=["SkillDPS"])["values"]["SkillDPS"]
        assert len(rows) == len(expected["skills"])
        for row, ref in zip(sorted(rows, key=itemgetter("name")), sorted(expected["skills"], key=itemgetter("name"))):
            assert row == {**ref, "dps": approx(ref["dps"])}
        actor = "minion" if skills[0].startswith("Summon") else "player"
        stats = expected[actor]
        assert engine.call("calc_stats", stats=list(stats), actor=actor)["values"] == approx(stats)
        for key in ("CombinedDPS", "CombinedAvg", "TotalDotDPS", "FullDPS"):
            owner = "player" if key == "FullDPS" else actor
            result = engine.call("calc_breakdown", stat=key, actor=owner)
            assert result["actor"] == owner
            assert result["value"] == approx(expected[owner][key])
            assert result["check"]["matches"] and result["check"]["calculated"] == approx(result["value"])


@pytest.mark.parametrize("offset", [1000, -1000])
def test_full_dot_cap(engine, offset):
    load_skill(engine, "SparkPlayer")
    cap = lua_exec(engine, "return data.misc.DotDpsCap")
    dot = cap + offset
    subtotal = 300 * 2 + 200 + min(dot, cap)
    expected = subtotal * 1.1
    lua_exec(engine, f"""
        local out = POBMCP.util.output()
        out.SkillDPS = {{
            {{ name = "Spark", dps = 300, count = 2 }},
            {{ name = "Best Ignite DPS", dps = 2000, count = 1, source = "Spark" }},
            {{ name = "Full Impale DPS", dps = 200, count = 1 }},
            {{ name = "Full Decay DPS", dps = 500, count = 1 }},
            {{ name = "Full DoT DPS", dps = {dot - 2500}, count = 1 }},
            {{ name = "Full Culling DPS", dps = {subtotal / 10}, count = 1 }}
        }}
        out.FullDPS = {expected}
    """)
    try:
        result = engine.call("calc_breakdown", stat="FullDPS")
        assert result["check"]["calculated"] == pytest.approx(expected, abs=1e-6)
        assert result["check"]["matches"]
        assert ("DoT capped" in str(result["sections"])) == (offset > 0)
    finally:
        lua_exec(engine, "POBMCP.util.recalc()")


def test_defence_recovery(engine):
    load_skill(engine, "SparkPlayer")
    engine.call("combat_apply", enemy="boss", config={"conditionEnemyShocked": True, "conditionShockEffect": 20})
    ref = native(engine)
    stats = ref["player"]
    assert stats["ManaPerSecondCost"] > stats["ManaRegenRecovery"] > 0
    assert stats["TotalEHP"] > 0 and stats["FireMaximumHitTaken"] > 0
    result = engine.call("calc_stats", stats=list(stats))
    assert result["values"] == approx(stats)
    assert result["values"]["LifeHasCost"] is False
    assert result["context"]["enemyIsBoss"] == ref["enemy"] == "Boss"
    assert result["context"]["resistancePenalty"] == ref["penalty"]
    assert result["context"]["conditionShockEffect"] == 20 and result["context"]["mode"] == "MAIN"
    for key in ("Life", "TotalEHP", "ManaRegenRecovery", "ManaLeechGainRate"):
        result = engine.call("calc_breakdown", stat=key)
        assert result["value"] == approx(stats[key])
        assert result["check"]["matches"] and result["sections"] and result["context"]["enemyIsBoss"] == "Boss"
    assert "ManaLeechRateTotal" in str(result["sections"])
    cell = engine.call("calc_sections", row="Total", section="Life", breakdown=True)
    assert cell["check"]["matches"] and cell["actor"] == "player"
    assert cell["context"]["enemyIsBoss"] == "Boss" and cell["context"]["mode"] == "CALCS"


def test_verification(engine):
    load_skill(engine, "FlameWallPlayer")
    assert lua_exec(engine, """
        local probe = { value = 10000, sections = {{ lines = {"= 9999.0"} }} }
        POBMCP.util.verifyBreakdown(probe)
        return probe.check.matches
    """) is False
    ref = native(engine)["player"]
    lua_exec(engine, "POBMCP.util.output().CombinedDPS = 12345")
    try:
        result = engine.call("calc_breakdown", stat="CombinedDPS")
        assert result["value"] == 12345 and result["check"]["matches"] is False
        assert result["check"]["calculated"] == approx(ref["CombinedDPS"])
    finally:
        lua_exec(engine, "POBMCP.util.recalc()")
    assert engine.call("calc_breakdown", stat="CombinedDPS")["check"]["matches"]


def test_what_if_isolation(engine):
    load_skill(engine, "SparkPlayer")
    before = engine.call("build_export")
    depth = engine.call("build_info")["historyDepth"]
    op = {"method": "build_set_character", "args": {"level": 90}}
    with pytest.raises(PobError):
        engine.call("calc_what_if", operations=[op], limit="bad")
    assert engine.call("build_export") == before
    with pytest.raises(PobError, match="Operation 2"):
        engine.call("calc_what_if", operations=[op, {"method": "build_new"}], keep=True)
    assert engine.call("build_export") == before
    assert engine.call("build_info")["historyDepth"] == depth
    assert engine.call("calc_what_if", operations=[op])["statChanges"]
    assert engine.call("build_export") == before
    assert engine.call("calc_what_if", operations=[op], keep=True)["kept"]
    assert engine.call("build_info")["level"] == 90
    engine.call("build_undo")
    assert engine.call("build_export") == before
