"""Engine tests for skill_inspect, synergy_audit, blind-spot detection, and catalog enrichments."""

from xml.etree import ElementTree as ET

import pytest

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


def _reload(engine, root):
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _level_map(inspect_result):
    return {row["level"]: row for row in inspect_result["levelCurve"]}


def test_perforate_and_blindspots(engine):
    engine.call("build_new", className="Duelist", ascendancy="Knight", level=80)
    perforate = engine.call("skill_inspect", skill="Perforate")
    assert perforate["name"] == "Perforate"
    assert perforate["support"] is False and perforate["isLineage"] is False
    assert len(perforate["statSets"]) == 4
    assert [ss["label"] for ss in perforate["statSets"]] == ["Strikes", "Drill", "Blood Waves", "Sand Disks"]
    assert all(ss["emptyBaseFlags"] is True for ss in perforate["statSets"])
    assert perforate["blindSpots"]["emptyBaseFlags"] is True
    assert perforate["blindSpots"]["multiStatSet"] is True
    assert "blood_slash_nova" in perforate["blindSpots"]["unmappedSkillStats"]

    bloodied = engine.call("skill_inspect", skill="Bloodied Blade")
    assert bloodied["blindSpots"]["emptyBaseFlags"] is True
    assert any(ss["emptyBaseFlags"] for ss in bloodied["statSets"])

    catalog_perf = engine.call("catalog_skills", query="Perforate")["skills"][0]
    assert catalog_perf["statSetCount"] == 4
    assert catalog_perf["hasEmptyBaseFlags"] is True
    assert "Blood Waves" in catalog_perf["statSetLabels"]

    root = ET.fromstring(engine.call("build_export")["xml"])
    item = ET.SubElement(root.find("Items"), "Item", id="1")
    item.text = (
        "Rarity: RARE\nBlind Spot Band\nIron Ring\n--------\n"
        "+25 to maximum Life\nGain 100% Quantum Wobble on Tuesdays"
    )
    root.find("Items/ItemSet/Slot[@name='Ring 1']").set("itemId", "1")
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
    ET.SubElement(group, "Gem", skillId="PerforatePlayer", level="18", quality="0", enabled="true")
    _reload(engine, root)

    asc = engine.call("catalog_nodes", ascendancy="Knight")["nodes"]
    unparsed_target = next(n for n in asc if n["name"] == "Oathsworn")
    tree_el = root.find("Tree/Spec")
    existing = [n for n in (tree_el.get("nodes") or "").split(",") if n]
    for candidate in asc:
        if candidate["id"] not in {int(x) for x in existing}:
            existing.append(str(candidate["id"]))
    tree_el.set("nodes", ",".join(existing))
    _reload(engine, root)

    before_xml = engine.call("build_export")["xml"]
    before_depth = engine.call("build_info")["historyDepth"]
    spots = engine.call("audit_blind_spots")
    assert engine.call("build_export")["xml"] == before_xml
    assert engine.call("build_info")["historyDepth"] == before_depth
    assert any(row["skill"] == "Perforate" for row in spots["emptyBaseFlagSkills"])
    assert any(row["skill"] == "Perforate" and "blood_slash_nova" in row["stats"] for row in spots["unmappedSkillStats"])
    assert any(row["skill"] == "Perforate" and len(row["labels"]) == 4 for row in spots["multiStatSetSkills"])
    assert any(
        row["slot"] == "Ring 1" and any("Quantum Wobble" in ln for ln in row["lines"])
        for row in spots["unmappedItemMods"]
    )
    assert any(row["id"] == unparsed_target["id"] and row["name"] == "Oathsworn" for row in spots["unmappedPassives"])


def test_curves_caps_minions_and_lineage(engine):
    engine.call("build_new", className="Ranger", ascendancy="Deadeye", level=90)

    frenzy = engine.call("skill_inspect", skill="Combat Frenzy")
    f_levels = _level_map(frenzy)
    assert f_levels[10]["reqDex"] < f_levels[12]["reqDex"] < f_levels[20]["reqDex"]
    assert f_levels[10]["reqDex"] == 65 and f_levels[20]["reqDex"] == 157
    assert f_levels[10]["spiritReservationFlat"] == 30
    assert any(q["stat"] == "chance_to_gain_1_more_charge_%" and q["at20"] == 10 for q in frenzy["qualityStats"])
    no_curve = engine.call("skill_inspect", skill="Combat Frenzy", includeLevelCurve=False)
    assert no_curve["levelCurve"] == []

    ele_weak = engine.call("skill_inspect", skill="Elemental Weakness", gemLevel=17)
    ew_levels = _level_map(ele_weak)
    assert ew_levels[17]["targetLevelCap"] == 78
    assert ew_levels[18]["targetLevelCap"] == 0

    frost_bomb = engine.call("skill_inspect", skill="Frost Bomb", gemLevel=17)
    fb_levels = _level_map(frost_bomb)
    assert fb_levels[17]["targetLevelCap"] == 78
    assert fb_levels[18]["targetLevelCap"] == 100

    storm = engine.call("skill_inspect", skill="Thunderstorm", gemLevel=17)
    st_levels = _level_map(storm)
    assert st_levels[17]["targetLevelCap"] == 78
    assert st_levels[18]["targetLevelCap"] == 0

    reaver = engine.call("skill_inspect", skill="Skeletal Reaver")
    r_levels = _level_map(reaver)
    assert r_levels[1]["spiritReservationFlat"] == 90
    assert r_levels[20]["spiritReservationFlat"] < 40

    sniper_a = engine.call("skill_inspect", skill="Skeletal Sniper")
    sniper_b = engine.call("skill_inspect", skill="Skeletal Sniper")
    assert sniper_a == sniper_b
    assert sniper_a["tier"] == 1 and sniper_a["variantId"] == "SkeletalSniper"
    sn_levels = _level_map(sniper_a)
    assert sn_levels[1]["spiritReservationFlat"] == 90
    assert sn_levels[20]["spiritReservationFlat"] < sn_levels[1]["spiritReservationFlat"]

    uruk = engine.call("skill_inspect", skill="Uruk's Smelting")
    assert uruk["support"] is True and uruk["isLineage"] is True and uruk["tier"] == 0
    assert uruk["blindSpots"]["emptyBaseFlags"] is False

    squire = engine.call("skill_inspect", skill="Summon Squire")
    assert squire["grantedEffectId"] == "SquireCompanionPlayer"
    sigil = engine.call("skill_inspect", skill="Sigil of Power")
    assert sigil["grantedEffectId"] == "SigilOfPowerPlayer"

    with pytest.raises(PobError, match="Unknown skill"):
        engine.call("skill_inspect", skill="Nonexistent Skill XYZ")


def test_audit_spirit_slots_and_lineage_caps(engine):
    engine.call("build_new", className="Witch", ascendancy="Infernalist", level=90)
    empty_audit = engine.call("audit_spirit_slots")
    assert empty_audit["slots"]["used"] == 0 and empty_audit["slots"]["max"] == 9
    assert empty_audit["groups"] == []
    empty_sets = engine.call("calc_weapon_sets")
    assert empty_sets["weaponSetCount"] == 2 and len(empty_sets["sets"]) == 2

    root = ET.fromstring(engine.call("build_export")["xml"])
    sceptre = ET.SubElement(root.find("Items"), "Item", id="1")
    sceptre.text = (
        "Rarity: NORMAL\nRattling Sceptre\n--------\n"
        "Spirit: 100\n--------\n"
        "Grants Skill: Level 10 Skeletal Warrior Minion"
    )
    root.find("Items/ItemSet/Slot[@name='Weapon 1']").set("itemId", "1")
    belt = ET.SubElement(root.find("Items"), "Item", id="2")
    belt.text = "Rarity: RARE\nCharm Belt\nRawhide Belt\n--------\nHas 2 Charm Slots\n+40 to maximum Life"
    root.find("Items/ItemSet/Slot[@name='Belt']").set("itemId", "2")

    skill_set = root.find("Skills/SkillSet")
    g1 = ET.SubElement(skill_set, "Skill", enabled="true", includeInFullDPS="true")
    ET.SubElement(g1, "Gem", skillId="CombatFrenzyPlayer", level="10", quality="20", enabled="true")
    ET.SubElement(g1, "Gem", skillId="SupportUruksSmeltingPlayer", level="1", quality="0", enabled="true")

    g2 = ET.SubElement(skill_set, "Skill", enabled="true", includeInFullDPS="false")
    ET.SubElement(g2, "Gem", skillId="SummonSkeletalReaversPlayer", level="12", quality="0", enabled="true")
    ET.SubElement(g2, "Gem", skillId="SupportUruksSmeltingPlayer", level="1", quality="0", enabled="true")

    g3 = ET.SubElement(skill_set, "Skill", enabled="true", includeInFullDPS="false")
    ET.SubElement(g3, "Gem", skillId="ElementalWeaknessPlayer", level="10", quality="0", enabled="true")
    _reload(engine, root)

    audit = engine.call("audit_spirit_slots")
    assert audit["className"] == "Witch" and audit["ascendancy"] == "Infernalist"
    assert audit["slots"]["max"] == 9
    assert audit["slots"]["used"] == 3
    assert len(audit["slots"]["excludedFromCap"]) >= 1
    assert audit["spirit"]["total"] >= 100
    assert audit["spirit"]["reserved"] >= 60
    assert audit["spirit"]["unreserved"] == audit["spirit"]["total"] - audit["spirit"]["reserved"]
    assert audit["charms"]["limit"] == 2 and audit["charms"]["empty"] == 2 and audit["charms"]["equipped"] == 0
    assert "Uruk's Smelting" in audit["duplicateLineage"]
    assert any(row["name"] == "Uruk's Smelting" and row["count"] == 2 for row in audit["lineageSupports"])

    gems_by_name = {g["name"]: g for grp in audit["groups"] for g in grp["gems"]}
    assert gems_by_name["Skeletal Reaver"]["isMinionReservation"] is True
    assert gems_by_name["Combat Frenzy"]["isMinionReservation"] is False
    assert gems_by_name["Elemental Weakness"]["targetLevelCap"] == 52
    assert len(gems_by_name["Combat Frenzy"]["levelCurve"]) >= 4

    loadout = engine.call("catalog_loadout")
    assert loadout["weaponSet"] == 1 and loadout["weaponSetCount"] == 2
    assert loadout["slotUsage"] == {"used": 3, "max": 9}
    assert all("allocMode" in node for node in loadout["passives"])
    assert all("includeInFullDPS" in grp and "weaponSets" in grp for grp in loadout["skills"])


def test_calc_weapon_sets_restores_state(engine):
    engine.call("build_new", className="Warrior", ascendancy="Titan", level=50)
    root = ET.fromstring(engine.call("build_export")["xml"])
    mace = ET.SubElement(root.find("Items"), "Item", id="1")
    mace.text = "Rarity: RARE\nMain Club\nWooden Club\n--------\n+25 to Strength\n+30 to Spirit"
    bow = ET.SubElement(root.find("Items"), "Item", id="2")
    bow.text = "Rarity: RARE\nSwap Bow\nCrude Bow\n--------\n+20 to Dexterity"
    root.find("Items/ItemSet/Slot[@name='Weapon 1']").set("itemId", "1")
    root.find("Items/ItemSet/Slot[@name='Weapon 1 Swap']").set("itemId", "2")
    grp = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true", set1="true", set2="true")
    ET.SubElement(grp, "Gem", skillId="LightningArrowPlayer", level="1", quality="0", enabled="true")
    _reload(engine, root)

    before_depth = engine.call("build_info")["historyDepth"]
    before_set = engine.call("catalog_loadout")["weaponSet"]
    result = engine.call("calc_weapon_sets")

    assert result["weaponSetCount"] == 2
    assert result["activeWeaponSet"] == before_set == 1
    assert result["wsPassiveBudget"] >= 24
    assert result["wsPassiveShared"] == 0
    assert len(result["sets"]) == 2
    set1, set2 = result["sets"]
    assert set1["set"] == 1 and "Main Club" in set1["weapons"]["mainHand"]
    assert set2["set"] == 2 and "Swap Bow" in set2["weapons"]["mainHand"]
    assert set1["Str"] > set2["Str"] and set2["Dex"] > set1["Dex"]
    assert set1["Spirit"] > set2["Spirit"]
    assert "Lightning Arrow" in set1["disabledSkills"]
    assert "Lightning Arrow" not in set2["disabledSkills"]
    assert engine.call("catalog_loadout")["weaponSet"] == before_set
    assert engine.call("build_info")["historyDepth"] == before_depth
