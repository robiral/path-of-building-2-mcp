"""Perforate Drill comparisons through the pinned engine and public MCP server."""

import asyncio
import json
import sys
from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from test_engine_gaps import _build_fixture, _state

from pob2_mcp import paths
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_SUPPORTS = ("SupportMeleePhysicalDamagePlayer", "SupportConcentratedAreaPlayer", "SupportCrescendoPlayerThree")
_MODS = "Adds 100 to 200 Physical Damage to Attacks\n+500 to Armour"


def _fixture(engine, quality=20, supports=(), mods=_MODS):
    gems = [("PerforatePlayer", quality), *((support, 0) for support in supports)]
    _build_fixture(engine, "Duelist", gems, "Rarity: NORMAL\nShortsword\n", ascendancy="Knight", custom_mods=mods)


def test_stdio_selection(engine, tmp_path):
    _fixture(engine)
    engine.call("equipment_apply", items=[dict(slot="Weapon 1 Swap", raw="Rarity: NORMAL\nBastard Sword")])
    root = ET.fromstring(engine.call("build_export")["xml"])
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
    ET.SubElement(group, "Gem", skillId="SparkPlayer", level="1", quality="0", enabled="true")
    root.find("Build").set("mainSocketGroup", str(len(root.findall("Skills/SkillSet/Skill"))))
    env = dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
               APPDATA=str(tmp_path / "app"), POB2_MCP_HOME=str(tmp_path / "home"), POB_BUILDS_DIR=str(tmp_path / "builds"))
    params = StdioServerParameters(command=sys.executable, args=["-m", "pob2_mcp", "serve"], env=env, cwd=tmp_path)
    asyncio.run(_exercise(params, ET.tostring(root, encoding="unicode")))


async def _exercise(params, xml):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        tool = next(t for t in (await session.list_tools()).tools if t.name == "bleed_report")
        assert tool.annotations.read_only_hint
        loaded = await session.call_tool("load_build", {"source": xml})
        assert not loaded.is_error, loaded.content[0].text
        for invalid in ({"group": 2}, {"weapon_set": True}, {"applications": [1.5]}, {"cycle_seconds": 10}):
            assert (await session.call_tool(tool.name, invalid)).is_error
        reply = await session.call_tool(tool.name, {"group": 1, "weapon_set": 2, "applications": [4]})
        assert not reply.is_error, reply.content
        report = json.loads(reply.content[0].text)
        assert report["configured"]["skill"] == "Spark"
        row = report["automatic"]
        assert (row["group"], row["weaponSet"], row["part"]) == (1, 2, "Drill")
        assert row["twoHanded"] and row["AreaOfEffectMod"] == 2
        assert report["probes"][0]["result"]["BleedStackPotential"] == 4


def test_supports_and_quality(engine):
    _fixture(engine, quality=0)
    base = engine.call("bleed_report", readied=True)["single"]
    _fixture(engine)
    plain = engine.call("bleed_report", readied=False)["single"]
    ready = engine.call("bleed_report", readied=True)["single"]
    assert base["BleedDPS"] == plain["BleedDPS"] < ready["BleedDPS"]
    _fixture(engine, supports=_SUPPORTS)
    report = engine.call("bleed_report", readied=False)
    row = report["single"]
    assert row["melee"] and row["area"] and not row["finalStrike"]
    assert row["BleedMagnitudeEffect"] == report["nativeDrill"]["BleedMagnitudeEffect"] == 5
    assert row["BleedDPS"] > plain["BleedDPS"]
    assert row["AreaOfEffectMod"] < plain["AreaOfEffectMod"]
    assert "Ancestral Crescendo" in row["supports"]
    root = ET.fromstring(engine.call("build_export")["xml"])
    gems = root.findall("Skills/SkillSet/Skill/Gem")
    gems[-1].set("enabled", "false")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    assert engine.call("bleed_report")["single"]["BleedDPS"] == row["BleedDPS"]
    for gem in gems[1:]:
        gem.set("enabled", "false")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    assert engine.call("bleed_report")["single"]["BleedDPS"] == plain["BleedDPS"]


def test_champion(engine):
    _fixture(engine)
    with pytest.raises(PobError, match="Champion"):
        engine.call("bleed_report", bloodStanceWithin8s=True)
    engine.call("passives_apply", nodes=[23537], level=80, points=79, ascendancyPoints=6)
    base = engine.call("bleed_report", readied=True)["single"]
    bonus = engine.call("bleed_report", readied=True, bloodStanceWithin8s=True)["single"]
    assert bonus["Armour"] > base["Armour"]
    assert bonus["BleedDuration"] == pytest.approx(base["BleedDuration"] / 1.1)
    assert bonus["BleedDPS"] == pytest.approx(base["BleedDPS"] * 1.1)
    with pytest.raises(PobError, match="Master"):
        engine.call("bleed_report", masterOfTheArena=True)
    engine.call("passives_apply", nodes=[43370, 55483], level=80, points=79, ascendancyPoints=6)
    with pytest.raises(PobError, match="Master"):
        engine.call("bleed_report", masterOfTheArena=True, bloodStanceWithin8s=True)
    off = engine.call("bleed_report")["single"]
    master = engine.call("bleed_report", masterOfTheArena=True)["single"]
    assert master["Speed"] > off["Speed"] and master["Armour"] > off["Armour"]
    assert master["BleedDuration"] == pytest.approx(off["BleedDuration"] / 1.15)
    assert master["BleedDPS"] == pytest.approx(off["BleedDPS"] * 1.15)
    _fixture(engine, mods=_MODS + "\nBleeding you inflict deals Damage 10% faster")
    engine.call("passives_apply", nodes=[23537], level=80, points=79, ascendancyPoints=6)
    with pytest.raises(PobError, match="duplicate"):
        engine.call("bleed_report", bloodStanceWithin8s=True)
    for modifier in ("10% increased Armour", "15% increased Evasion Rating"):
        _fixture(engine, mods=_MODS + "\n" + modifier)
        engine.call("passives_apply", nodes=[23537], level=80, points=79, ascendancyPoints=6)
        active = engine.call("bleed_report", bloodStanceWithin8s=True)["single"]
        assert active["BleedDuration"] == pytest.approx(bonus["BleedDuration"])
    _fixture(engine, mods=_MODS + "\n30% increased Armour and Evasion Rating")
    engine.call("passives_apply", nodes=[23537, 43370, 55483], level=80, points=79, ascendancyPoints=6)
    with pytest.raises(PobError, match="duplicate"):
        engine.call("bleed_report", masterOfTheArena=True)


def test_probes(engine):
    _fixture(engine)
    lua_exec(engine, """
        local tab = POBMCP.util.build().configTab
        tab.input.multiplierBleedsOnEnemy = 7
        tab:BuildModList()
        POBMCP.util.recalc()
    """)
    report = engine.call("bleed_report", applications=[1, 4])
    assert report["nativeDrill"]["BleedStackPotential"] == report["inheritedApplications"] == 7
    auto = report["automatic"]
    assert auto["HitTime"] == 0.15 and auto["BleedStacksMax"] == 1
    assert auto["BleedStackPotential"] == pytest.approx(auto["HitChance"] / 100 * auto["BleedDuration"] / 0.15)
    one, four = (p["result"] for p in report["probes"])
    assert one == report["single"]
    assert (one["BleedStackPotential"], four["BleedStackPotential"]) == (1, 4)
    assert (one["BleedRollAverage"], four["BleedRollAverage"]) == (50, 80)
    assert 0 < one["CritChance"] < 100
    assert four["derivedBleedCritPercent"] == pytest.approx(100 * (1 - (1 - one["CritChance"] / 100) ** 4))
    assert one["enemyBleeding"] == four["enemyBleeding"] == auto["enemyBleeding"]
    assert one["BleedDPS"] < four["BleedDPS"] < 4 * one["BleedDPS"]
    _fixture(engine, mods=_MODS + "\nYou can inflict Bleeding on an Enemy up to 2 times")
    with pytest.raises(PobError, match="single-stack"):
        engine.call("bleed_report")


def test_contact(engine):
    _fixture(engine, mods=_MODS + "\nBase Bleeding duration is 5 seconds")
    report = engine.call("bleed_report", hitsPerCycle=2, cycleSeconds=10, usesPerCycle=1, applications=[2])
    estimate = report["estimate"]
    duration = report["single"]["BleedDuration"]
    assert estimate["coverage"] == pytest.approx((duration + 0.15) / 10)
    assert estimate["offsets"] == [0, 0.15]
    assert estimate["manaPerCycle"] == report["single"]["ManaCost"]
    assert report["single"]["HitChance"] < 100 and "successful" in estimate["assumption"]
    expected = 0.3 * report["single"]["BleedDPS"] + (duration - 0.15) * report["probes"][0]["result"]["BleedDPS"]
    assert estimate["sustainedBleedDPS"] == pytest.approx(expected / 10)
    wrapped = engine.call("bleed_report", landedInterval=duration / 1.5)["estimate"]
    assert [r["fraction"] for r in wrapped["distribution"]] == pytest.approx([0.5, 0.5])
    assert wrapped["coverage"] == 1
    assert duration == 5 and estimate["coverage"] == pytest.approx(0.515)
    for invalid in (dict(hitsPerCycle=2, cycleSeconds=0.15), dict(landedInterval=-1),
                    dict(landedInterval=1, cycleSeconds=2), dict(applications=[101]), dict(landedInterval=0.001)):
        with pytest.raises(PobError):
            engine.call("bleed_report", **invalid)


def _snapshot(engine):
    return _state(engine), engine.call("calc_stats", stats=["FullDPS", "CombinedDPS"]), lua_exec(engine, """
        local u = POBMCP.util
        local d = data.skills.PerforatePlayer.statSets[2]
        return tostring(u.build()), tostring(u.history), #u.history, tostring(d), next(d.baseFlags),
            d.statMap["non_skill_base_all_damage_%_to_gain_as_physical_if_used_from_readied"] ~= nil
    """)


def test_isolation(engine):
    _fixture(engine, supports=_SUPPORTS)
    before = _snapshot(engine)
    report = engine.call("bleed_report", readied=True, applications=[4])
    assert report["configured"]["FullDPS"] == before[1]["values"]["FullDPS"]
    assert _snapshot(engine) == before
    lua_exec(engine, """
        local c = POBMCP.util.build().calcsTab.calcs
        c.originalPerform = c.perform
        c.perform = function(env, ...)
            if env.mode == "CALCULATOR" and env.player.mainSkill.skillData.hitTimeOverride then
                error("injected Drill failure")
            end
            return c.originalPerform(env, ...)
        end
    """)
    try:
        with pytest.raises(PobError, match="injected Drill failure"):
            engine.call("bleed_report", readied=True)
    finally:
        lua_exec(engine, "local c = POBMCP.util.build().calcsTab.calcs; c.perform, c.originalPerform = c.originalPerform, nil")
    assert _snapshot(engine) == before
