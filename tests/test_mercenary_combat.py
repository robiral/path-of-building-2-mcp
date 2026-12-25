"""Verify Mercenary/Batch 6-8 combat options, Sorcery Ward, Crossbow/Totem/Rage sustain, Concoction/Glory, and CD clamp."""

from __future__ import annotations

import json
from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_OBSESSIVE_RITUALS, _FURIOUS_WELLSPRING, _CANNONS_READY = 38601, 35762, 37523
_BLOOD_MAGIC, _ELDRITCH_BATTERY = 51749, 57513
_XBOW_RAW = "Rarity: NORMAL\nMakeshift Crossbow\n"
_BOW_RAW = "Rarity: NORMAL\nCrude Bow\n"
_MACE_RAW = "Rarity: NORMAL\nWooden Club\n"
_STAFF_RAW = "Rarity: RARE\nFast Staff\nWrapped Quarterstaff\n200% increased Attack Speed\nAdds 50 to 100 Fire Damage\n"
_ARMOUR_RAW = "Rarity: RARE\nWard Plate\nExpert Steel Plate\n+500 to Armour\n+500 to Evasion Rating\n"

_NEW_OPTIONS = (
    "conditionEnemyPinned", "conditionEnemyImmobilised", "conditionEnemyElectrocuted",
    "conditionPinnedEnemyRecently", "conditionReloadedRecently", "bannerPlanted", "bannerValour",
    "conditionHaveTotem", "TotemsSummoned", "conditionSummonedTotemRecently",
    "multiplierBoltsReloadedPer6Seconds", "multiplierBoltsReloadedPer8Seconds",
    "multiplierDifferentAmmoFired", "multiplierDifferentGrenadeFired", "purpleFlameStacks",
    "multiplierCombo", "conditionGainedPowerChargeRecently", "conditionEmpowered", "monsterPower",
    "reservedNightguard", "Unbound", "conditionUnravelling", "conditionEnemyCriticalWeakness",
    "enemyCriticalWeaknessStacks", "multiplierPoisonOnEnemy", "conditionShapeshifted",
    "conditionShapeshiftToAnimal", "conditionShapeshiftToHuman", "conditionSprinting",
    "conditionUsingLifeFlask", "conditionUsingManaFlask", "conditionCastMarkRecently",
    "multiplierEnemyAffectedByGraspingVines",
)


def _setup(
    engine, class_name: str, groups: list[tuple[list[dict], bool]], *,
    ascendancy: str | None = None, nodes: list[int] | None = None,
    items: dict[str, str] | None = None, main_active: int | None = None,
) -> None:
    kwargs = {"className": class_name, "level": 90}
    if ascendancy:
        kwargs["ascendancy"] = ascendancy
    engine.call("build_new", **kwargs)
    if nodes:
        engine.call("passives_apply", nodes=nodes, level=90, points=89, ascendancyPoints=8 if ascendancy else 0)
    root = ET.fromstring(engine.call("build_export")["xml"])
    items_el, iset = root.find("Items"), root.find("Items/ItemSet")
    for idx, (slot, raw) in enumerate((items or {}).items(), start=1):
        ET.SubElement(items_el, "Item", id=str(idx)).text = raw
        slot_el = iset.find(f"Slot[@name='{slot}']")
        if slot_el is not None:
            slot_el.set("itemId", str(idx))
        else:
            ET.SubElement(iset, "Slot", name=slot, itemId=str(idx))
    sset = root.find("Skills/SkillSet")
    main_idx = len(sset.findall("Skill")) + 1
    for gems, include in groups:
        grp = ET.SubElement(sset, "Skill", enabled="true", includeInFullDPS=str(include).lower())
        if main_active is not None:
            grp.set("mainActiveSkill", str(main_active))
        for spec in gems:
            ET.SubElement(grp, "Gem", **{"enabled": "true", "level": "10", "quality": "0", **spec})
    root.find("Build").set("mainSocketGroup", str(main_idx))
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _gem(gem_id: str, skill_id: str, name: str, variant: str | None = None) -> dict:
    return {"gemId": gem_id, "skillId": skill_id, "nameSpec": name, **({"variantId": variant} if variant else {})}


def test_combat_options_list_and_sorcery_ward_maintained(engine):
    """All 33 options expose cleanly, list validation works, and Sorcery Ward stays maintained."""
    rows = {r["var"]: r for r in engine.call("combat_options")["options"]}
    for var in _NEW_OPTIONS:
        assert var in rows, f"Missing combat option {var}"
    unravel = rows["conditionUnravelling"]
    assert unravel["type"] == "list" and unravel["values"] == ["Cold", "Fire", "Lightning"]
    assert {r["var"] for r in engine.call("combat_options", query="shock")["options"]} == {
        "conditionEnemyShocked", "conditionShockEffect",
    }
    assert engine.call("combat_apply", enemy="boss", config={"conditionUnravelling": "Fire"})["config"]["conditionUnravelling"] == "Fire"
    for bad in ("Chaos", 1, True):
        with pytest.raises(PobError, match="Invalid list value"):
            engine.call("combat_apply", enemy="boss", config={"conditionUnravelling": bad})

    galv = _gem("Metadata/Items/Gems/SkillGemGalvanicRounds", "GalvanicRoundsAmmoPlayer", "Galvanic Rounds")
    _setup(
        engine, "Mercenary", [([galv], True)], ascendancy="Witchhunter",
        nodes=[_OBSESSIVE_RITUALS], items={"Weapon 1": _XBOW_RAW, "Body Armour": _ARMOUR_RAW},
    )
    row_on = engine.call("combat_report")["states"][0]
    sw = {s["name"]: s for s in row_on["sources"]}["Sorcery Ward"]
    assert sw["modeledUptime"] == 1 and sw["excluded"] is False and sw.get("reason") is None
    fire_max_on = row_on["native"]["FireMaximumHitTaken"]

    lua_exec(engine, """
        for _, g in ipairs(POBMCP.util.build().skillsTab.socketGroupList) do
            if g.displayLabel == "Sorcery Ward" or (g.gemList[1] and g.gemList[1].skillId == "SorceryWardPlayer") then g.enabled = false end
        end
        POBMCP.util.recalc()
    """)
    assert fire_max_on > engine.call("combat_report")["states"][0]["native"]["FireMaximumHitTaken"]


def test_crossbow_ammo_sustain_and_cost_routing(engine):
    """Crossbow Ammo strips phantom Load DPS, recovers reload-cycle cost, and routes BM/EB costs."""
    galv = _gem("Metadata/Items/Gems/SkillGemGalvanicRounds", "GalvanicRoundsAmmoPlayer", "Galvanic Rounds")
    _setup(engine, "Mercenary", [([galv], True)], items={"Weapon 1": _XBOW_RAW})
    times = json.loads(lua_exec(
        engine,
        "local o = POBMCP.util.output(); return require('dkjson').encode({f=o.TotalFiringTime, r=o.EffectiveReloadTime})",
    ))
    rep = engine.call("combat_report")
    row = rep["states"][0]
    mana = row["sustain"]["resources"]["Mana"]
    expected_rate = 7.0 / (times["f"] + times["r"])
    assert rep["sustainKnown"] is True and rep["sustainedDPS"] > 0
    assert row["dps"] < row["native"]["FullDPS"]
    assert row["dps"] == pytest.approx(row["native"]["CombinedDPS"], rel=1e-4)
    assert all(c["name"] != "Load Galvanic Rounds" for c in row["components"])
    assert mana["cost"] == 7 and mana["perSecond"] == pytest.approx(expected_rate, rel=1e-4)
    assert rep["sustainedDPS"] == pytest.approx(row["dps"] * row["weight"], rel=1e-4)

    _setup(engine, "Mercenary", [([galv], True)], nodes=[_BLOOD_MAGIC], items={"Weapon 1": _XBOW_RAW})
    bm_res = engine.call("combat_report")["states"][0]["sustain"]["resources"]
    assert bm_res["Mana"]["cost"] == 0 and bm_res["Life"]["cost"] == 7
    assert bm_res["Life"]["perSecond"] == pytest.approx(expected_rate, rel=1e-4)

    _setup(engine, "Mercenary", [([galv], True)], nodes=[_ELDRITCH_BATTERY], items={"Weapon 1": _XBOW_RAW})
    eb_mana = engine.call("combat_report")["states"][0]["sustain"]["resources"]["Mana"]
    assert eb_mana["cost"] == 14 and eb_mana["perSecond"] == pytest.approx(14.0 / (times["f"] + times["r"]), rel=1e-4)


def test_ballista_mortar_siblings_and_trigger_control(engine):
    """Ballista/Mortar use duration upkeep in both orientations; siblings pass; triggers stay unknown."""
    art = _gem("Metadata/Items/Gems/SkillGemRipwireBallista", "ArtilleryBallistaPlayer", "Artillery Ballista", "ArtilleryBallista")
    _setup(engine, "Mercenary", [([art], True)], ascendancy="Tactician", nodes=[_CANNONS_READY], items={"Weapon 1": _XBOW_RAW})
    tot_dur = lua_exec(engine, "return POBMCP.util.output().TotemDuration")
    art_rep = engine.call("combat_report")
    art_row = art_rep["states"][0]
    art_mana = art_row["sustain"]["resources"]["Mana"]
    assert art_rep["sustainKnown"] is True and art_rep["sustainedDPS"] > 0
    assert art_mana["cost"] == 40 and art_mana["perSecond"] == pytest.approx(40.0 * 2 / tot_dur, rel=1e-3)
    assert art_mana["perSecond"] < art_row["native"]["ManaPerSecondCost"] * 0.2

    mortar = _gem("Metadata/Items/Gems/SkillGemMortarCannon", "MetaMortarCannonPlayer", "Mortar Cannon")
    grenade = _gem("Metadata/Items/Gems/SkillGemExplosiveGrenade", "ExplosiveGrenadePlayer", "Explosive Grenade")
    _setup(engine, "Mercenary", [([mortar, grenade], True)], items={"Weapon 1": _XBOW_RAW}, main_active=1)
    m_dur = lua_exec(engine, "return POBMCP.util.output().TotemDuration")
    m1 = engine.call("combat_report")
    _setup(engine, "Mercenary", [([mortar, grenade], True)], items={"Weapon 1": _XBOW_RAW}, main_active=2)
    m2 = engine.call("combat_report")
    for rep in (m1, m2):
        row = rep["states"][0]
        mana = row["sustain"]["resources"]["Mana"]
        assert rep["sustainKnown"] is True and rep["sustainedDPS"] > 0
        assert mana["cost"] == 25 and mana["perSecond"] == pytest.approx(25.0 / m_dur, rel=1e-3)
        assert mana["perSecond"] < row["native"]["ManaPerSecondCost"] * 0.2
    assert m1["sustainedDPS"] == pytest.approx(m2["sustainedDPS"], rel=1e-4)

    coc = _gem("Metadata/Items/Gems/SkillGemCastOnCriticalStrike", "MetaCastOnCritPlayer", "Cast on Critical")
    for main_active in (1, 2):
        _setup(engine, "Sorceress", [([coc, {"skillId": "SparkPlayer"}], True)], main_active=main_active)
        trig = engine.call("combat_report")
        assert trig["sustainKnown"] is False and trig["sustainedDPS"] == 0
        assert any("Trigger rate and costs unknown." in w for w in trig["states"][0]["warnings"])

    esc = _gem("Metadata/Items/Gems/SkillGemEscapeShot", "EscapeShotPlayer", "Escape Shot")
    _setup(engine, "Ranger", [([esc], True)], items={"Weapon 1": _BOW_RAW})
    esc_rep = engine.call("combat_report")
    assert esc_rep["sustainKnown"] is True and esc_rep["sustainedDPS"] > 0
    assert all("Secondary Full DPS" not in w for w in esc_rep["states"][0]["warnings"])


def test_rage_pool_concoction_glory_and_tempest_bell_clamp(engine):
    """Furious Wellspring uses MaximumRage, Concoction/Glory stay unknown, and showAverage clamps CD."""
    _setup(engine, "Druid", [([{"skillId": "SparkPlayer"}], True)], ascendancy="Shaman", nodes=[_FURIOUS_WELLSPRING])
    fw_base = engine.call("combat_report")["states"][0]["sustain"]["resources"]["Rage"]
    assert fw_base["available"] == 43 and fw_base["cost"] == 5
    fw_rep = engine.call(
        "combat_report",
        states=[{"name": "LowRage", "weight": 1.0, "config": {"multiplierRage": 3}, "reason": "Active Rage below cost"}],
    )
    fw_rage = fw_rep["states"][0]["sustain"]["resources"]["Rage"]
    assert fw_rep["sustainKnown"] is True and fw_rage["available"] == 43 and fw_rage["netRegen"] > 0
    assert fw_rage["fraction"] == pytest.approx(fw_rage["netRegen"] / fw_rage["perSecond"], rel=1e-3)

    _setup(engine, "Ranger", [([{"skillId": "AcidicConcoctionPlayer"}], True)])
    conc = engine.call("combat_report")
    assert conc["sustainKnown"] is False and conc["sustainedDPS"] == 0
    assert any("Flask charge sustain unknown." in w for w in conc["states"][0]["warnings"])

    _setup(engine, "Warrior", [([{"skillId": "HammerOfTheGodsPlayer"}], True)], items={"Weapon 1": _MACE_RAW})
    glory = engine.call("combat_report")
    assert glory["sustainKnown"] is False and glory["sustainedDPS"] == 0
    assert any("Glory generation and sustain unknown." in w for w in glory["states"][0]["warnings"])

    _setup(engine, "Monk", [([{"skillId": "TempestBellPlayer"}], False)], items={"Weapon 1": _STAFF_RAW})
    bell = json.loads(lua_exec(engine, """
        local skills = dofile(POBMCP_API_DIR .. "/combat_skills.lua")
        local sk = POBMCP.util.env().player.mainSkill
        local clamped = skills.showAverageFallback(sk, { showAverage = true }, { Speed = 4.0, Cooldown = 0.5, TotalDPS = 400, TotalDotDPS = 50 })
        local unclamped = skills.showAverageFallback(sk, { showAverage = true }, { Speed = 1.5, Cooldown = 0.5, TotalDPS = 400, TotalDotDPS = 50 })
        return require("dkjson").encode({ clamped = clamped, unclamped = unclamped })
    """))
    assert bell["clamped"]["dps"] == pytest.approx(250.0) and bell["clamped"]["dot"] == pytest.approx(50.0)
    assert bell["unclamped"]["dps"] == pytest.approx(450.0) and bell["unclamped"]["dot"] == pytest.approx(50.0)
