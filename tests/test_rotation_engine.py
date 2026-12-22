"""Rotation measurements and isolation in the pinned PoB engine."""

from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec
from test_bleed_report import _fixture, _snapshot
from test_engine_gaps import _build_fixture

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


def _knight(engine):
    _fixture(engine)
    root = ET.fromstring(engine.call("build_export")["xml"])
    config = root.find("Config")
    config.set("activeConfigSet", "2")
    active = ET.SubElement(config, "ConfigSet", id="2", title="Rage")
    ET.SubElement(active, "Input", name="enemyIsBoss", string="Boss")
    ET.SubElement(active, "CustomModifierBlock", enabled="true", title="Rage").text = (
        "Gain 1 Rage on Attack Hit\nAdds 120 to 200 Physical Damage to Attacks"
    )
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
    ET.SubElement(group, "Gem", skillId="SparkPlayer", level="10", quality="0", enabled="true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    engine.call("equipment_apply", items=[dict(slot="Weapon 1 Swap", raw="Rarity: NORMAL\nBastard Sword")])
    assert engine.call("config_get")["configSetId"] == 2


def _windows():
    return [
        dict(start=i, end=i + 1, config=dict(multiplierRage=rage, bannerPlanted=i > 0,
             companionInPresence=True, conditionReadied=True, conditionUsedSkillFromReadyStanceRecently=True,
             conditionEnemyBleeding=True))
        for i, rage in enumerate((0, 15, 30))
    ]


def test_drill_windows_and_restore(engine):
    _knight(engine)
    before = _snapshot(engine)
    actions = [dict(group=1, at=0, weapon_set=1), dict(group=1, at=0.1, weapon_set=2, drill=True)]
    report = engine.call("rotation_snapshots", plan=dict(duration=3, actions=actions, windows=_windows()))
    assert _snapshot(engine) == before
    assert any(group["name"] == "Spark" for group in report["omittedGroups"])
    rows = report["snapshots"]
    assert [(r["action"], r["window"]) for r in rows] == [(a, w) for w in (1, 2, 3) for a in (1, 2)]
    assert [r["native"]["Rage"] for r in rows[::2]] == [0, 15, 30]
    assert rows[0]["native"]["weaponSet"] == 1
    assert rows[1]["hit"] < rows[3]["hit"] < rows[5]["hit"]
    for row in rows[1::2]:
        probe = row["native"]["drill"]
        assert probe["weaponSet"] == 2 and probe["part"] == "Drill"
        assert probe["readied"] and probe["enemyBleeding"]
        assert row["hit"] == probe["AverageDamage"] > 0 and 0 < probe["HitChance"] < 100
        bleed, = row["dots"]
        assert bleed["kind"] == "bleed" and bleed["cap"] == 1
        assert bleed["dps"] == bleed["curve"][0] < bleed["curve"][3] < bleed["curve"][7]
        assert row["manaPool"] > 0 and row["manaRegen"] > 0 and row["mana"] == probe["ManaCost"]


def test_failed_window_preserves_undo(engine):
    _knight(engine)
    before = _snapshot(engine)
    history = "local h = POBMCP.util.history; return h[#h].xml, h[#h].label, #h"
    previous, label, depth = lua_exec(engine, history)
    windows = _windows()
    windows[1]["config"]["badOption"] = True
    with pytest.raises(PobError, match="badOption"):
        engine.call("rotation_snapshots", plan=dict(duration=3, actions=[dict(group=1, at=0)], windows=windows))
    assert _snapshot(engine) == before
    assert lua_exec(engine, history) == (previous, label, depth)
    result = engine.call("build_undo")
    assert result["undone"] == label.decode() and result["remaining"] == depth - 1
    assert "Bastard Sword" in before[0][0]["xml"]
    assert "Bastard Sword" not in engine.call("build_export")["xml"]


def test_elemental_contact(engine):
    _build_fixture(engine, "Witch", [("SparkPlayer", 0)], "Rarity: NORMAL\nTwig Wand\n")
    values = engine.call("skill_stats", group=1, stats=["AverageDamage", "ManaCost"])["values"]
    plan = dict(duration=1, actions=[dict(group=1, at=0)])
    row, = engine.call("rotation_snapshots", plan=plan)["snapshots"]
    assert row["hit"] == values["AverageDamage"] > 0
    assert row["mana"] == values["ManaCost"]


def test_single_poison_measurement(engine):
    _fixture(engine, mods="Adds 100 to 200 Physical Damage to Attacks\n100% chance to Poison on Hit\n"
                          "Targets can be affected by +2 of your Poisons at the same time")
    plan = dict(duration=5, actions=[dict(group=1, at=0)])
    default, = engine.call("rotation_snapshots", plan=plan)["snapshots"]
    assert default["native"]["HitChance"] < 100 == default["native"]["PoisonChancePerHit"]
    assert not default["dots"] and any("Poison omitted" in reason for reason in default["reasons"])
    plan["actions"][0]["assume_applications"] = True
    row, = engine.call("rotation_snapshots", plan=plan)["snapshots"]
    dots = {dot["kind"]: dot for dot in row["dots"]}
    assert "poison" in dots, row
    assert dots["poison"]["cap"] == 3
    assert 0 < dots["poison"]["dps"] < row["native"]["PoisonDPS"]


def test_fire_trap_uses_throw_resources(engine):
    _build_fixture(engine, "Duelist", [("FireTrapThrowPlayer", 0)], "Rarity: NORMAL\nShortsword\n")
    plan = dict(duration=1, actions=[dict(group=1, at=0)])
    row, = engine.call("rotation_snapshots", plan=plan)["snapshots"]
    assert row["hit"] == row["native"]["AverageDamage"] > 0
    assert row["cooldown"] == row["native"]["throw"]["Cooldown"] == 6
    assert row["mana"] == row["native"]["throw"]["ManaCost"] == 22
    assert 0 < row["native"]["IgniteChancePerHit"] < 100
    assert not row["dots"] and any("Ignite omitted" in reason for reason in row["reasons"])


def test_build_warnings_and_roles(engine):
    _build_fixture(engine, "Duelist", [("SparkPlayer", 0)], "Rarity: NORMAL\nShortsword\n", level=10)
    root = ET.fromstring(engine.call("build_export")["xml"])
    for name in ("WarBannerReservationPlayer", "SquireCompanionPlayer", "ArchmagePlayer"):
        group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
        ET.SubElement(group, "Gem", skillId=name, level="15", quality="0", enabled="true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    report = engine.call("rotation_snapshots", plan=dict(duration=1, actions=[dict(group=1, at=0)]))
    roles = {row["name"]: row["role"] for row in report["omittedGroups"]}
    assert roles["War Banner"] == "banner" and roles["Summon Squire"] == "companion", roles
    assert any("requirement" in reason for reason in report["reasons"])
    assert any("Spirit is negative" in reason for reason in report["reasons"])


def test_unknown_hit_and_costs(engine):
    _fixture(engine)
    lua_exec(engine, """
        local c = POBMCP.util.build().calcsTab.calcs
        c.savedRotationPerform = c.perform
        c.perform = function(env, ...)
            c.savedRotationPerform(env, ...)
            if env.mode == "CALCULATOR" then
                local out = env.player.output
                out.AverageDamage, out.ManaCost, out.Cooldown = nil, nil, nil
            end
        end
    """)
    try:
        row, = engine.call("rotation_snapshots", plan=dict(duration=1, actions=[dict(group=1, at=0)]))["snapshots"]
        assert not {"hit", "mana", "cooldown"}.intersection(row)
        assert {"No measured average hit. Hit damage omitted.", "Mana cost unknown.", "Cooldown unknown."} <= set(row["reasons"])
    finally:
        lua_exec(engine, "local c = POBMCP.util.build().calcsTab.calcs; c.perform, c.savedRotationPerform = c.savedRotationPerform, nil")
