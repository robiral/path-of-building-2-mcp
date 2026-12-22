"""Verify Huntress combat options, maintained Wind Dancer, defaultState parity, and showAverage audit."""

from __future__ import annotations

from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec

pytestmark = pytest.mark.engine

_PREDATORY_INSTINCT_NODE = 55796
_WILD_PROTECTOR_NODE = 62743
_COMPANION_PRESENCE_DMG_NODE = 52440
_SPEAR_RAW = "Rarity: NORMAL\nHardwood Spear\n"
_LIGHTNING_SPEAR_RAW = "Rarity: RARE\nTest Spear\nHardwood Spear\nAdds 400 to 800 Lightning Damage\n"
_HUNTRESS_OPTIONS = {
    "multiplierNearbyAlly": "count",
    "companionInPresence": "check",
    "TotalCompanionLife": "countAllowZero",
    "summonCompanionEnableBuffs": "check",
    "summonCompanionEnableCurses": "check",
    "conditionEnemyHasOpenWeakness": "check",
    "conditionOpenWeaknessEnemyPresence": "check",
    "parryActive": "check",
    "conditionParriedRecently": "check",
    "conditionUsingCharm": "check",
    "conditionGainedFrenzyChargeRecently": "check",
    "windDancerStacks": "countAllowZero",
}


def _setup_build(
    engine,
    class_name: str,
    skill_groups: list[tuple[list[str], bool]],
    *,
    ascendancy: str | None = None,
    nodes: list[int] | None = None,
    weapon_raw: str | None = None,
) -> None:
    kwargs = {"className": class_name, "level": 90}
    if ascendancy:
        kwargs["ascendancy"] = ascendancy
    engine.call("build_new", **kwargs)
    if nodes:
        engine.call("passives_apply", nodes=nodes, level=90, points=89, ascendancyPoints=8)
    root = ET.fromstring(engine.call("build_export")["xml"])
    if weapon_raw:
        ET.SubElement(root.find("Items"), "Item", id="1").text = weapon_raw
        slot_el = root.find("Items/ItemSet/Slot[@name='Weapon 1']")
        if slot_el is not None:
            slot_el.set("itemId", "1")
        else:
            ET.SubElement(root.find("Items/ItemSet"), "Slot", name="Weapon 1", itemId="1")
    skill_set = root.find("Skills/SkillSet")
    main_idx = len(skill_set.findall("Skill")) + 1
    for gem_ids, include_full in skill_groups:
        group = ET.SubElement(skill_set, "Skill", enabled="true", includeInFullDPS=str(include_full).lower())
        for sid in gem_ids:
            ET.SubElement(group, "Gem", skillId=sid, enabled="true", level="10", quality="0")
    root.find("Build").set("mainSocketGroup", str(main_idx))
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _option_current(engine, var: str):
    rows = {row["var"]: row.get("current") for row in engine.call("combat_options", query=var)["options"]}
    assert var in rows
    return rows[var]


def _companion_gaps(engine) -> list[dict]:
    return [
        g
        for g in engine.call("damage_audit")["engineGaps"]
        if g["code"] == "defence_or_companion_caveat" and g["detail"].get("kind") == "companion"
    ]


def test_huntress_combat_options_predatory_ally_and_wind_dancer(engine):
    """Huntress/Companion combat options work end-to-end and Wind Dancer stays maintained."""
    options = {row["var"]: row["type"] for row in engine.call("combat_options")["options"]}
    for var, expected_type in _HUNTRESS_OPTIONS.items():
        assert options.get(var) == expected_type, f"Missing or mistyped option {var}"

    _setup_build(
        engine, "Huntress", [(["LightningSpearPlayer"], True)],
        ascendancy="Amazon", nodes=[_PREDATORY_INSTINCT_NODE], weapon_raw=_LIGHTNING_SPEAR_RAW,
    )
    states = [
        {"name": "OpenWeakness", "weight": 0.5, "config": {"conditionEnemyHasOpenWeakness": True}, "reason": "Open Weakness"},
        {"name": "Baseline", "weight": 0.5, "config": {"conditionEnemyHasOpenWeakness": False}, "reason": "No Open Weakness"},
    ]
    weak, base = engine.call("combat_report", states=states)["states"]
    assert base["dps"] > 0 and weak["dps"] == pytest.approx(base["dps"] * 1.25, rel=1e-3)

    _setup_build(
        engine, "Huntress", [(["LightningSpearPlayer"], True)],
        ascendancy="Spirit Walker", nodes=[_WILD_PROTECTOR_NODE], weapon_raw=_SPEAR_RAW,
    )
    baseline_gaps = _companion_gaps(engine)
    assert len(baseline_gaps) == 1
    assert baseline_gaps[0]["detail"]["missingNearbyAlly"] is True
    assert "Wild Protector" in baseline_gaps[0]["detail"]["companionSkills"]

    engine.call("combat_apply", enemy="boss", config={"multiplierNearbyAlly": 1})
    assert _companion_gaps(engine) == []

    _setup_build(engine, "Huntress", [(["RakePlayer"], True), (["WindDancerPlayer"], False)], weapon_raw=_SPEAR_RAW)
    sources = {src["name"]: src for src in engine.call("combat_report")["states"][0]["sources"]}
    wd = sources["Wind Dancer"]
    assert wd["modeledUptime"] == 1
    assert wd["excluded"] is False and wd.get("reason") is None
    assert "Wind Dancer" in wd["buffs"]


def test_combat_apply_preserves_default_state_round_trip(engine):
    """combat_apply restores defaultState=true on omitted keys and preserves explicit false across XML round-trip."""
    _setup_build(
        engine, "Huntress", [(["LightningSpearPlayer"], True)],
        ascendancy="Spirit Walker", nodes=[_WILD_PROTECTOR_NODE, _COMPANION_PRESENCE_DMG_NODE],
        weapon_raw=_LIGHTNING_SPEAR_RAW,
    )
    flag_lua = "return not not POBMCP.util.env().player.modDB:Flag(nil, 'Condition:CompanionInPresence')"

    engine.call("combat_apply", enemy="boss", config={})
    before_dps = engine.call("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"]
    assert before_dps > 0
    assert _option_current(engine, "companionInPresence") is True
    assert _option_current(engine, "summonCompanionEnableBuffs") is True
    assert _option_current(engine, "summonCompanionEnableCurses") is True
    assert lua_exec(engine, flag_lua) is True

    engine.call("build_load_xml", xml=engine.call("build_export")["xml"])
    after_dps = engine.call("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"]
    assert _option_current(engine, "companionInPresence") is True
    assert lua_exec(engine, flag_lua) is True
    assert after_dps == pytest.approx(before_dps)

    engine.call("combat_apply", enemy="boss", config={"companionInPresence": False})
    off_dps = engine.call("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"]
    assert _option_current(engine, "companionInPresence") is False
    assert lua_exec(engine, flag_lua) is False and off_dps < before_dps

    engine.call("build_load_xml", xml=engine.call("build_export")["xml"])
    reloaded_off_dps = engine.call("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"]
    assert _option_current(engine, "companionInPresence") is False
    assert reloaded_off_dps == pytest.approx(off_dps)


def test_damage_audit_show_average_fallback(engine):
    """Non-channeled showAverage Rake falls back to TotalDPS+TotalDotDPS while channeled Flameblast stays unavailable."""
    _setup_build(engine, "Huntress", [(["RakePlayer"], False)], weapon_raw=_SPEAR_RAW)
    rake_cfg = engine.call("damage_audit")["configured"]
    expected_rake_dps = rake_cfg["native"]["TotalDPS"] + (rake_cfg["native"].get("TotalDotDPS") or 0)
    assert rake_cfg["averageMode"] is True and rake_cfg["metric"] == "TotalDPS"
    assert expected_rake_dps > 0 and rake_cfg["dps"] == pytest.approx(expected_rake_dps)
    assert "No DPS rate available. Average hit excluded." not in rake_cfg["reasons"]

    _setup_build(engine, "Sorceress", [(["FlameblastPlayer"], False)])
    fb_cfg = engine.call("damage_audit")["configured"]
    assert fb_cfg["averageMode"] is True and fb_cfg["metric"] == "unavailable"
    assert fb_cfg.get("dps") is None
    assert "No DPS rate available. Average hit excluded." in fb_cfg["reasons"]
