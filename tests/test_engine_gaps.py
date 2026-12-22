"""Verify dynamic PoB2 v0.26.0 engine gap detection in damage_audit."""

from xml.etree import ElementTree as ET

import pytest
from test_parity_a import _compare

pytestmark = pytest.mark.engine

_CHAMPION_OF_THEOPOLIS = 23537
_SPIRIT_OF_DARESSO = 46565
_LEAD_THE_CRUSADE = 52121
_ESTEEMED_MENTOR = 52006
_DISTILLED_POWER = 4544
_CADIGANS_FORGE = 15622


def _build_fixture(engine, class_name, gems, weapon_raw, ascendancy=None, level=80, custom_mods=None):
    params = {"className": class_name, "level": level}
    if ascendancy:
        params["ascendancy"] = ascendancy
    engine.call("build_new", **params)
    root = ET.fromstring(engine.call("build_export")["xml"])
    items = root.find("Items")
    item_el = ET.SubElement(items, "Item", id="1")
    item_el.text = weapon_raw
    iset = items.find("ItemSet")
    for slot in iset.findall("Slot"):
        if slot.get("name") == "Weapon 1":
            slot.set("itemId", "1")
            break
    else:
        ET.SubElement(iset, "Slot", name="Weapon 1", itemId="1")
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true", includeInFullDPS="true")
    for skill_id, quality in gems:
        ET.SubElement(group, "Gem", skillId=skill_id, enabled="true", level="10", quality=str(quality))
    if custom_mods:
        config = root.find("Config/ConfigSet")
        ET.SubElement(config, "CustomModifierBlock", enabled="true", title="TestMods").text = custom_mods
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _state(engine):
    return engine.call("build_export"), engine.call("config_get"), engine.call("build_info")


def test_perforate_and_unparsed_passives(engine):
    _build_fixture(
        engine,
        "Duelist",
        [
            ("PerforatePlayer", 20),
            ("SupportMeleePhysicalDamagePlayer", 0),
            ("SupportConcentratedAreaPlayer", 0),
            ("SupportCrescendoPlayerThree", 0),
            ("SupportHaemocrystalsPlayer", 0),
            ("SupportAmbushPlayer", 0),
        ],
        "Rarity: NORMAL\nShortsword\n",
        ascendancy="Knight",
    )
    stats = ["CombinedDPS", "FullDPS", "AverageDamage", "TotalDPS", "Speed"]
    expected = engine.call("calc_stats", stats=stats)["values"]
    before = _state(engine)
    report = engine.call("damage_audit")
    assert _state(engine) == before
    _compare(report["configured"]["native"], expected)

    gaps = report["engineGaps"]
    empty_gaps = [g for g in gaps if g["code"] == "empty_base_flags"]
    assert len(empty_gaps) == 1
    empty_gap = empty_gaps[0]
    assert empty_gap["subject"] == "Perforate"
    assert empty_gap["severity"] == "high"
    assert {"Melee", "Area"}.issubset(set(empty_gap["detail"]["missingFlags"]))
    broken = {row["name"]: row["missingFlags"] for row in empty_gap["detail"]["affectedSupports"]}
    assert "Heavy Swing" in broken and "Melee" in broken["Heavy Swing"]
    assert "Concentrated Area" in broken and "Area" in broken["Concentrated Area"]

    final_gaps = [g for g in gaps if g["code"] == "missing_final_strike"]
    assert len(final_gaps) == 1
    assert final_gaps[0]["subject"] == "Perforate"
    assert "Ancestral Crescendo" in final_gaps[0]["detail"]["affectedSupports"]

    unmapped = {(g["subject"], g["detail"]["source"]): g["detail"]["stats"] for g in gaps if g["code"] == "unmapped_skill_stat"}
    assert "non_skill_base_all_damage_%_to_gain_as_physical_if_used_from_readied" in unmapped[("Perforate", "quality")]
    assert "trigger_haemocrystals_on_hit_vs_bleeding_enemy" in unmapped[("Haemocrystals", "support")]
    assert "apply_X_stacks_of_critical_weakness_on_hit_vs_enemies_on_full_life" in unmapped[("Find Weakness", "support")]
    for keys in unmapped.values():
        assert all("display_" not in key and not key.endswith("_display") for key in keys)

    _build_fixture(
        engine,
        "Warrior",
        [
            ("EarthquakePlayer", 0),
            ("SupportMeleePhysicalDamagePlayer", 0),
            ("SupportConcentratedAreaPlayer", 0),
        ],
        "Rarity: NORMAL\nWooden Club\n",
    )
    clean_gaps = engine.call("damage_audit")["engineGaps"]
    assert clean_gaps == []

    _build_fixture(
        engine,
        "Monk",
        [("TempestFlurryPlayer", 0), ("SupportCrescendoPlayerThree", 0)],
        "Rarity: NORMAL\nWrapped Quarterstaff\n",
    )
    flurry_gaps = engine.call("damage_audit")["engineGaps"]
    assert not any(g["code"] == "missing_final_strike" for g in flurry_gaps)


def test_unparsed_ascendancy_and_defence_caveats(engine):
    _build_fixture(
        engine,
        "Duelist",
        [("EarthquakePlayer", 0)],
        "Rarity: NORMAL\nWooden Club\n",
        ascendancy="Knight",
        level=90,
        custom_mods=(
            "+500 to Armour\n"
            "50% of Armour also applies to Elemental Damage\n"
            "+500 to Deflection Rating"
        ),
    )
    engine.call(
        "passives_apply",
        nodes=[
            _SPIRIT_OF_DARESSO,
            _CHAMPION_OF_THEOPOLIS,
            _LEAD_THE_CRUSADE,
            _ESTEEMED_MENTOR,
            _DISTILLED_POWER,
        ],
        level=90,
        points=89,
        ascendancyPoints=8,
    )
    before = _state(engine)
    report = engine.call("damage_audit")
    assert _state(engine) == before

    gaps = report["engineGaps"]
    passive_gaps = [g for g in gaps if g["code"] == "unparsed_passive"]
    node_ids = [g["detail"]["nodeId"] for g in passive_gaps]
    assert node_ids == sorted(node_ids)
    by_subject = {g["subject"]: g for g in passive_gaps}
    assert "Champion of Theopolis" in by_subject
    assert "Spirit of Daresso" in by_subject
    assert "Lead the Crusade" in by_subject
    assert "Distilled Power" not in by_subject
    assert "Esteemed Mentor" not in by_subject
    assert "Bannerlord" not in by_subject

    caveats = {g["detail"]["kind"]: g for g in gaps if g["code"] == "defence_or_companion_caveat"}
    assert "armour_to_elemental" in caveats
    assert set(caveats["armour_to_elemental"]["detail"]["elements"]) == {"Fire", "Cold", "Lightning"}
    assert "deflection" in caveats
    assert caveats["deflection"]["detail"]["deflectionRating"] > 0
    assert caveats["deflection"]["detail"]["excludedFromMaxHit"] is True
    assert "companion" in caveats
    assert "Summon Squire" in caveats["companion"]["detail"]["companionSkills"]
    assert caveats["companion"]["detail"]["missingNearbyAlly"] is True
    assert caveats["companion"]["detail"]["zeroCompanionLife"] is True

    _build_fixture(engine, "Shadow", [("EarthquakePlayer", 0)], "Rarity: NORMAL\nWooden Club\n", ascendancy="Infiltrator", level=90)
    engine.call("passives_apply", nodes=[_CADIGANS_FORGE], level=90, points=89, ascendancyPoints=8)
    inf_passives = {g["subject"]: g for g in engine.call("damage_audit")["engineGaps"] if g["code"] == "unparsed_passive"}
    assert "Target: Cadigan's Forge" in inf_passives
    assert any("Runic Ward" in line for line in inf_passives["Target: Cadigan's Forge"]["detail"]["unparsedLines"])
