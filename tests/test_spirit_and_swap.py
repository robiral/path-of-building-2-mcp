"""Real-engine tests for Spirit/slot/Lineage auditing, utility gem levels, and weapon swaps."""

from xml.etree import ElementTree as ET

import pytest

from pob2_mcp.synergy.spirit_slots import analyze_spirit_and_slots
from pob2_mcp.synergy.weapon_swap import analyze_weapon_swap

pytestmark = pytest.mark.engine

OMNI_RING = "Rarity: RARE\nOmni Band\nIron Ring\n--------\n+200 to all Attributes"
STR_DEX_RING = "Rarity: RARE\nBrawn Band\nIron Ring\n--------\n+175 to Strength\n+150 to Dexterity"
STR_TIGHT_RING = "Rarity: RARE\nTight Band\nIron Ring\n--------\n+160 to Strength\n+60 to Dexterity"
DEX_CLUB = "Rarity: RARE\nDex Club\nWooden Club\n--------\n+90 to Dexterity"
PLAIN_CLUB = "Rarity: NORMAL\nWooden Club"
SCEPTRE_100 = "Rarity: NORMAL\nRattling Sceptre\n--------\nSpirit: 100"
WAND = "Rarity: NORMAL\nWithered Wand"
SWORD = "Rarity: NORMAL\nShortsword"
CHARM_BELT_3 = "Rarity: RARE\nTriple Belt\nRawhide Belt\n--------\nHas 3 Charm Slots\n+40 to maximum Life"


def _equip_xml_item(engine, slot_name: str, raw: str, item_id: str = "99") -> None:
    root = ET.fromstring(engine.call("build_export")["xml"])
    item = ET.SubElement(root.find("Items"), "Item", id=item_id)
    item.text = raw
    root.find(f"Items/ItemSet/Slot[@name='{slot_name}']").set("itemId", item_id)
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def test_curse_level18_and_minion_max(engine):
    engine.call("build_new", className="Witch", ascendancy="Lich", level=90)
    engine.call("equipment_apply", items=[dict(slot="Ring 1", raw=OMNI_RING)])
    engine.call("gems_apply", skill="Spark", gemLevel=18)
    engine.call("gems_apply", addGroups=[
        dict(skill="Elemental Weakness", gemLevel=10, quality=0, label="curse"),
        dict(skill="Frost Bomb", gemLevel=10, quality=0, label="exposure"),
    ])

    report = analyze_spirit_and_slots(engine.call("audit_spirit_slots"), enemy_level=82)
    cap_recs = {r["gem"]: r for r in report["gemLevelRecommendations"] if r["rule"] == "endgame_cap_floor_l18"}
    assert set(cap_recs) == {"Elemental Weakness", "Frost Bomb"}
    for name in ("Elemental Weakness", "Frost Bomb"):
        rec = cap_recs[name]
        assert rec["severity"] == "critical"
        assert rec["currentCap"] == 52 and rec["enemyLevel"] == 82
        assert rec["recommendedLevel"] == 18 and rec["recommendedQuality"] == 20
    assert report["ok"] is False

    engine.call("gems_apply", addGroups=[
        dict(skill="Elemental Weakness", gemLevel=18, quality=20, label="curse"),
        dict(skill="Frost Bomb", gemLevel=18, quality=20, label="exposure"),
    ])
    fixed = analyze_spirit_and_slots(engine.call("audit_spirit_slots"), enemy_level=82)
    assert not [r for r in fixed["gemLevelRecommendations"] if r["rule"] == "endgame_cap_floor_l18"]
    assert fixed["ok"] is True

    engine.call("build_new", className="Witch", ascendancy="Abyssal Lich", level=85)
    engine.call("equipment_apply", items=[dict(slot="Ring 1", raw=OMNI_RING), dict(slot="Weapon 1", raw=SCEPTRE_100)])
    engine.call("gems_apply", skill="Skeletal Reaver", gemLevel=5, quality=0)

    raw_minion = engine.call("audit_spirit_slots")
    minion_report = analyze_spirit_and_slots(raw_minion, enemy_level=82)
    m_rec = next(r for r in minion_report["gemLevelRecommendations"] if r["rule"] == "minion_max_level_spirit")
    assert m_rec["gem"] == "Skeletal Reaver" and m_rec["severity"] == "high"
    assert m_rec["currentLevel"] == 5 and m_rec["recommendedLevel"] == 18
    assert m_rec["currentSpirit"] == 37 and m_rec["maxLevelSpirit"] == 30 and m_rec["spiritSavings"] == 7
    assert m_rec["l1Spirit"] == 90 and m_rec["l20Spirit"] == 30 and m_rec["l1ToL20ReductionPct"] >= 60.0

    at_90 = analyze_spirit_and_slots(raw_minion, target_level=90, enemy_level=82)
    m_rec_90 = next(r for r in at_90["gemLevelRecommendations"] if r["rule"] == "minion_max_level_spirit")
    assert m_rec_90["recommendedLevel"] == 20 and m_rec_90["maxLevelSpirit"] == 30


def test_duelist_low_level_utility_20q(engine):
    engine.call("build_new", className="Duelist", ascendancy="Knight", level=90)
    engine.call("equipment_apply", items=[dict(slot="Ring 1", raw=STR_DEX_RING), dict(slot="Weapon 1", raw=SWORD)])
    engine.call("gems_apply", skill="Perforate", gemLevel=10)
    engine.call("gems_apply", addGroups=[
        dict(skill="Berserk", gemLevel=20, quality=0, label="rage"),
        dict(skill="Combat Frenzy", gemLevel=20, quality=0, label="frenzy"),
    ])

    report = analyze_spirit_and_slots(engine.call("audit_spirit_slots"))
    cf_rec = next(r for r in report["gemLevelRecommendations"] if r["gem"] == "Combat Frenzy")
    assert cf_rec["rule"] == "low_level_utility_20q" and cf_rec["severity"] == "medium"
    assert cf_rec["recommendedLevel"] == 12 and cf_rec["recommendedQuality"] == 20
    assert cf_rec["attrSavings"]["Dex"] == 75 and "10%" in cf_rec["reason"]

    _equip_xml_item(engine, "Ring 1", STR_TIGHT_RING, item_id="97")
    deficit_report = analyze_spirit_and_slots(engine.call("audit_spirit_slots"))
    cf_def = next(r for r in deficit_report["gemLevelRecommendations"] if r["gem"] == "Combat Frenzy")
    assert cf_def["rule"] == "low_level_utility_20q" and cf_def["severity"] == "high"
    assert cf_def["recommendedLevel"] == 10 and cf_def["recommendedQuality"] == 20
    assert cf_def["attrSavings"]["Dex"] == 92

    engine.call("gems_apply", addGroups=[
        dict(skill="Combat Frenzy", gemLevel=10, quality=20, label="frenzy"),
    ])
    cleaned = analyze_spirit_and_slots(engine.call("audit_spirit_slots"))
    assert not [r for r in cleaned["gemLevelRecommendations"] if r["gem"] == "Combat Frenzy"]


def test_lineage_slot_cap_and_ascendancy_spirit_notes(engine):
    engine.call("build_new", className="Sorceress", ascendancy="Stormweaver", level=85)
    engine.call("equipment_apply", items=[dict(slot="Ring 1", raw=OMNI_RING)])
    engine.call("gems_apply", skill="Spark", supports=["Uruk's Smelting"])
    engine.call("gems_apply", addGroups=[
        dict(skill="Orb of Storms", supports=["Uruk's Smelting"], label="orb"),
    ])
    _equip_xml_item(engine, "Weapon 1", "Rarity: NORMAL\nChiming Staff\n--------\nGrants Skill: Level 10 Sigil of Power")

    report = analyze_spirit_and_slots(engine.call("audit_spirit_slots"))
    assert report["lineage"]["hasDuplicates"] is True
    assert report["lineage"]["duplicates"] == ["Uruk's Smelting"]
    assert any(w["rule"] == "duplicate_lineage_support" and w["severity"] == "critical" for w in report["warnings"])
    assert report["slots"]["used"] == 2 and report["slots"]["max"] == 9 and report["slots"]["remaining"] == 7
    assert report["slots"]["overCap"] is False
    assert any(row["skill"] == "Sigil of Power" for row in report["slots"]["excludedFromCap"])
    assert "Act 1 +30" in report["spirit"]["campaignSpiritNote"]

    engine.call("build_new", className="Druid", ascendancy="Shaman", level=80)
    engine.call("gems_apply", skill="Spark")
    _equip_xml_item(engine, "Belt", CHARM_BELT_3, item_id="98")
    shaman = analyze_spirit_and_slots(engine.call("audit_spirit_slots"))
    sacred = next(m for m in shaman["spirit"]["ascendancyModifiers"] if m["notable"] == "Sacred Flow")
    assert sacred["charmLimitCap"] == 3 and sacred["maxSpiritBonus"] == 120 and sacred["spiritBonus"] == 120

    engine.call("build_new", className="Mercenary", ascendancy="Tactician", level=80)
    engine.call("gems_apply", skill="Spark")
    tactician = analyze_spirit_and_slots(engine.call("audit_spirit_slots"))
    assert any(m["notable"] == "A Solid Plan" and "50%" in m["effect"] for m in tactician["spirit"]["ascendancyModifiers"])

    engine.call("build_new", className="Warrior", ascendancy="Smith of Kitava", level=80)
    engine.call("gems_apply", skill="Spark")
    smith = analyze_spirit_and_slots(engine.call("audit_spirit_slots"))
    assert any(m["notable"] == "Tribute to Utula" and "+30%" in m["effect"] for m in smith["spirit"]["ascendancyModifiers"])


def test_weapon_swap_attribute_brick(engine):
    engine.call("build_new", className="Warrior", ascendancy="Titan", level=60)
    engine.call("equipment_apply", items=[
        dict(slot="Weapon 1", raw=DEX_CLUB),
        dict(slot="Weapon 1 Swap", raw=PLAIN_CLUB),
    ])
    engine.call("gems_apply", skill="Combat Frenzy", gemLevel=10, quality=20, weaponSets=[1, 2])

    broken = analyze_weapon_swap(engine.call("calc_weapon_sets"), engine.call("catalog_loadout"))
    assert broken["allSetsZeroWarnings"] is False
    assert broken["sets"][0]["zeroWarnings"] is True
    assert broken["sets"][1]["zeroWarnings"] is False
    assert broken["sets"][1]["attrDeficits"]["Dex"] > 0
    trap = next(t for t in broken["attributeBrickTraps"] if t["set"] == 2)
    assert trap["crossSetBrick"] is True and trap["deficits"]["Dex"] == broken["sets"][1]["attrDeficits"]["Dex"]
    assert trap["attrDropsFromSet1"]["Dex"] == 90

    engine.call("equipment_apply", items=[dict(slot="Weapon 1 Swap", raw=DEX_CLUB)])
    clean = analyze_weapon_swap(engine.call("calc_weapon_sets"), engine.call("catalog_loadout"))
    assert clean["allSetsZeroWarnings"] is True
    assert clean["attributeBrickTraps"] == []


def test_weapon_swap_spirit_drop_and_role_plans(engine):
    engine.call("build_new", className="Witch", ascendancy="Infernalist", level=85)
    engine.call("equipment_apply", items=[dict(slot="Ring 1", raw=OMNI_RING)])
    engine.call("equipment_apply", items=[
        dict(slot="Weapon 1", raw=SCEPTRE_100),
        dict(slot="Weapon 1 Swap", raw=WAND),
    ])
    engine.call("gems_apply", skill="Spark", weaponSets=[1, 2])
    engine.call("gems_apply", addGroups=[
        dict(skill="Combat Frenzy", gemLevel=10, quality=20, weaponSets=[1, 2]),
        dict(skill="Arctic Armour", gemLevel=10, quality=20, weaponSets=[1, 2]),
        dict(skill="Ghost Dance", gemLevel=10, quality=20, weaponSets=[1, 2]),
        dict(skill="Blink", gemLevel=10, quality=20, weaponSets=[1, 2]),
    ])

    raw_sets = engine.call("calc_weapon_sets")
    loadout = engine.call("catalog_loadout")
    res = analyze_weapon_swap(
        raw_sets, loadout,
        synergy_hint={"activeContext": {"ascendancy": "Infernalist"}, "weaponSetHints": ["Lock persistent buffs to Set 1"]},
    )
    assert res["allSetsZeroWarnings"] is False
    s_trap = next(t for t in res["spiritDropTraps"] if t["set"] == 2)
    assert s_trap["spiritDropFromSet1"] == 100 and s_trap["overBudget"] is True
    assert s_trap["wouldDespawnSet1Reservations"] is True and s_trap["severity"] == "critical"
    assert res["passiveBudget"]["budget"] == 24
    assert res["rolePlan"]["profile"] == "caster_sigil_curse"
    assert "Lock persistent buffs to Set 1" in res["rolePlan"]["synergyHints"]

    maa = analyze_weapon_swap(
        {"weaponSetCount": 3, "activeWeaponSet": 1, "wsPassiveBudget": 30, "wsPassiveShared": 4, "sets": [
            {"set": i, "Str": 150, "Dex": 120, "Int": 60, "attrDeficits": {"Str": 0, "Dex": 0, "Int": 0},
             "Spirit": 100, "SpiritReserved": 60, "SpiritUnreserved": 40, "wsPassiveCount": 10}
            for i in (1, 2, 3)
        ]},
        synergy_hint={"activeContext": {"ascendancy": "Master at Arms"}},
    )
    assert maa["allSetsZeroWarnings"] is True and maa["passiveBudget"]["budget"] == 30
    assert maa["rolePlan"]["profile"] == "master_at_arms_triple" and len(maa["rolePlan"]["sets"]) == 3

    wh = analyze_weapon_swap(
        {"weaponSetCount": 2, "activeWeaponSet": 1, "wsPassiveBudget": 100, "wsPassiveShared": 20, "sets": [
            {"set": i, "Str": 120, "Dex": 150, "Int": 50, "attrDeficits": {"Str": 0, "Dex": 0, "Int": 0},
             "Spirit": 100, "SpiritReserved": 30, "SpiritUnreserved": 70, "wsPassiveCount": 40}
            for i in (1, 2)
        ]},
        archetype="Witchhunter Grenade Detonator",
    )
    assert wh["allSetsZeroWarnings"] is True and wh["passiveBudget"]["budget"] == 100
    assert wh["rolePlan"]["profile"] == "witchhunter_dual_tree" and "100" in wh["passiveBudget"]["note"]
