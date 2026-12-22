"""Verify multi-statSet support guards, empty_base_flags accuracy, and main-skill tree gaps."""

from __future__ import annotations

import json
from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec

pytestmark = pytest.mark.engine

_VIVID_STAMPEDE_NODE = 41401
_DEMONIC_POSSESSION_NODE = 25239
_SPEAR_RAW = "Rarity: NORMAL\nHardwood Spear\n"
_SWORD_RAW = "Rarity: NORMAL\nShortsword\n"


def _load_skill_fixture(engine, class_name: str, skill_ids: list[str], weapon_raw: str) -> None:
    engine.call("build_new", className=class_name, level=90)
    root = ET.fromstring(engine.call("build_export")["xml"])
    items = root.find("Items")
    ET.SubElement(items, "Item", id="1").text = weapon_raw
    slot_el = root.find("Items/ItemSet/Slot[@name='Weapon 1']")
    if slot_el is not None:
        slot_el.set("itemId", "1")
    else:
        ET.SubElement(root.find("Items/ItemSet"), "Slot", name="Weapon 1", itemId="1")
    skill_group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true", includeInFullDPS="true")
    for sid in skill_ids:
        ET.SubElement(skill_group, "Gem", skillId=sid, enabled="true", level="10", quality="0")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _support_candidates(engine, skill_name: str) -> tuple[set[str], dict[str, str]]:
    script = f"""
        local cands, traps = POBMCP.supportCandidates(
            {{ skill = {json.dumps(skill_name)}, supports = {{}} }},
            {{ level = 90, maxTier = 5, slots = 5 }}
        )
        local names = {{}}
        for _, row in ipairs(cands) do names[#names + 1] = row.gem.name end
        return require("dkjson").encode({{ candidates = names, traps = traps }})
    """
    payload = json.loads(lua_exec(engine, script))
    return set(payload["candidates"]), {row["name"]: row["reason"] for row in payload["traps"]}


def _support_row(engine, skill_name: str, support_name: str) -> dict:
    rows = engine.call("gems_supports", skill=skill_name, query=support_name, stage=7)["supports"]
    matches = {row["name"]: row for row in rows}
    assert support_name in matches, f"{support_name} missing from gems_supports({skill_name})"
    return matches[support_name]


def _select_tree_main_skill(engine, node_id: int) -> str:
    raw = lua_exec(
        engine,
        f"""
        local b = POBMCP.util.build()
        local target = "Tree:{node_id}"
        for idx, sg in ipairs(b.skillsTab.socketGroupList) do
            if sg.source == target then
                sg.enabled = true
                b.mainSocketGroup = idx
                break
            end
        end
        b.buildFlag = true
        POBMCP.util.recalc()
        local ms = POBMCP.util.env().player.mainSkill
        return ms and ms.activeEffect and ms.activeEffect.grantedEffect and ms.activeEffect.grantedEffect.name or ""
        """,
    )
    return raw.decode() if isinstance(raw, bytes) else str(raw)


def test_multi_statset_support_guard_area_and_melee(engine):
    """Multi-statSet and multi-effect skills only trap flags genuinely absent from damaging statSets."""
    engine.call("build_new", className="Huntress", level=90)

    clean_area_skills = (
        "Elemental Sundering",
        "Herald of Ice",
        "Herald of Blood",
        "Wind Dancer",
        "Bloodhound's Mark",
        "Toxic Domain",
    )
    for skill_name in clean_area_skills:
        row = _support_row(engine, skill_name, "Concentrated Area")
        assert row.get("trap") is None, f"False Concentrated Area trap on {skill_name}: {row.get('trap')}"
        cands, traps = _support_candidates(engine, skill_name)
        assert "Concentrated Area" in cands, f"Concentrated Area missing from candidates for {skill_name}"
        assert "Concentrated Area" not in traps, f"Concentrated Area trapped for {skill_name}: {traps.get('Concentrated Area')}"

    trapped_area_skills = ("Herald of Thunder", "Herald of Ash", "Cyclone", "Perforate")
    for skill_name in trapped_area_skills:
        row = _support_row(engine, skill_name, "Concentrated Area")
        assert row.get("trap") and "ModFlag.Area" in row["trap"], f"Expected ModFlag.Area trap on {skill_name}"
        cands, traps = _support_candidates(engine, skill_name)
        assert "Concentrated Area" not in cands
        assert "Concentrated Area" in traps and "ModFlag.Area" in traps["Concentrated Area"]

    hs_row = _support_row(engine, "Elemental Sundering", "Heavy Swing")
    assert hs_row.get("trap") and "ModFlag.Melee" in hs_row["trap"]
    assert "Area" not in hs_row["trap"]
    es_cands, es_traps = _support_candidates(engine, "Elemental Sundering")
    assert "Heavy Swing" not in es_cands
    assert "Heavy Swing" in es_traps and "ModFlag.Melee" in es_traps["Heavy Swing"]
    assert "Area" not in es_traps["Heavy Swing"]


def test_multi_statset_damage_audit_empty_base_flags(engine):
    """damage_audit checks damaging statSet baseFlags when SS1 is base_deal_no_damage with empty baseFlags."""
    for skill_id in ("HeraldOfIcePlayer", "HeraldOfBloodPlayer", "ToxicDomainPlayer"):
        _load_skill_fixture(engine, "Huntress", [skill_id, "SupportConcentratedAreaPlayer"], _SPEAR_RAW)
        empty_gaps = [g for g in engine.call("damage_audit")["engineGaps"] if g["code"] == "empty_base_flags"]
        assert empty_gaps == [], f"Unexpected empty_base_flags on {skill_id}: {empty_gaps}"

    _load_skill_fixture(
        engine,
        "Huntress",
        ["ElementalSunderingPlayer", "SupportConcentratedAreaPlayer", "SupportMeleePhysicalDamagePlayer"],
        _SPEAR_RAW,
    )
    es_gaps = [g for g in engine.call("damage_audit")["engineGaps"] if g["code"] == "empty_base_flags"]
    assert len(es_gaps) == 1
    es_detail = es_gaps[0]["detail"]
    assert "Area" not in es_detail["missingFlags"]
    assert "Melee" in es_detail["missingFlags"]
    es_broken = {row["name"]: row["missingFlags"] for row in es_detail["affectedSupports"]}
    assert "Concentrated Area" not in es_broken
    assert "Heavy Swing" in es_broken and "Melee" in es_broken["Heavy Swing"]

    _load_skill_fixture(engine, "Huntress", ["HeraldOfThunderPlayer", "SupportConcentratedAreaPlayer"], _SPEAR_RAW)
    hot_gaps = [g for g in engine.call("damage_audit")["engineGaps"] if g["code"] == "empty_base_flags"]
    assert len(hot_gaps) == 1
    assert "Area" in hot_gaps[0]["detail"]["missingFlags"]

    for cls, sid, weapon in (
        ("Huntress", "HeraldOfAshPlayer", _SPEAR_RAW),
        ("Duelist", "PerforatePlayer", _SWORD_RAW),
    ):
        _load_skill_fixture(engine, cls, [sid, "SupportConcentratedAreaPlayer"], weapon)
        gaps = [g for g in engine.call("damage_audit")["engineGaps"] if g["code"] == "empty_base_flags"]
        assert len(gaps) == 1 and "Area" in gaps[0]["detail"]["missingFlags"]


def test_tree_granted_main_skill_unmapped_stats(engine):
    """Tree-granted ascendancy skills report unmapped_skill_stat even when selected as mainSkill."""
    engine.call("build_new", className="Huntress", ascendancy="Spirit Walker", level=90)
    engine.call("passives_apply", nodes=[_VIVID_STAMPEDE_NODE], level=90, points=89, ascendancyPoints=8)
    assert _select_tree_main_skill(engine, _VIVID_STAMPEDE_NODE) == "Vivid Stampede"
    vs_unmapped = [
        g
        for g in engine.call("damage_audit")["engineGaps"]
        if g["code"] == "unmapped_skill_stat" and g["detail"].get("source") == "tree_skill"
    ]
    assert len(vs_unmapped) == 1
    assert vs_unmapped[0]["subject"] == "Vivid Stampede"
    assert vs_unmapped[0]["detail"]["treeSource"] == f"Tree:{_VIVID_STAMPEDE_NODE}"
    assert "vivid_stag_cascade_number_of_damaging_areas" in vs_unmapped[0]["detail"]["stats"]

    engine.call("build_new", className="Witch", ascendancy="Infernalist", level=90)
    engine.call("passives_apply", nodes=[_DEMONIC_POSSESSION_NODE], level=90, points=89, ascendancyPoints=8)
    assert _select_tree_main_skill(engine, _DEMONIC_POSSESSION_NODE) == "Demon Form"
    df_unmapped = [
        g for g in engine.call("damage_audit")["engineGaps"] if g["code"] == "unmapped_skill_stat"
    ]
    assert df_unmapped == []
