"""Verify caster engine-gap detectors and redundant Elemental Penetration guards."""

from __future__ import annotations

from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec

pytestmark = pytest.mark.engine

_PHASED_FORM = 28153
_CRYSTALLINE_PHYLACTERY = 17788
_INFERNAL_COVENANT = 18158
_DEMONIC_POSSESSION = 25239
_PYROMANTIC_PACT = 34419
_STEWARD_OF_KULEMAK = 2516
_HEAT_OF_THE_FORGE = 22541
_SUPPORT_STRAPS = 49340


def _gaps(engine, code: str | None = None) -> list[dict]:
    rows = engine.call("damage_audit")["engineGaps"]
    return [row for row in rows if code is None or row["code"] == code]


def _equip_item(engine, slot: str, raw: str) -> None:
    root = ET.fromstring(engine.call("build_export")["xml"])
    item_id = str(len(root.findall("Items/Item")) + 1)
    ET.SubElement(root.find("Items"), "Item", id=item_id).text = raw
    slot_el = root.find(f"Items/ItemSet/Slot[@name='{slot}']")
    if slot_el is not None:
        slot_el.set("itemId", item_id)
    else:
        ET.SubElement(root.find("Items/ItemSet"), "Slot", name=slot, itemId=item_id)
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _add_custom_mods(engine, mods: str) -> None:
    root = ET.fromstring(engine.call("build_export")["xml"])
    cfg = root.find("Config/ConfigSet")
    ET.SubElement(cfg, "CustomModifierBlock", enabled="true", title="PenTest").text = mods
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _alloc_nodes_lua(engine, node_ids: list[int]) -> None:
    ids = ",".join(str(nid) for nid in node_ids)
    lua_exec(
        engine,
        f"""
        local b = POBMCP.util.build()
        for _, id in ipairs({{{ids}}}) do
            local node = b.spec.nodes[id]
            if node then b.spec:AllocNode(node) end
        end
        b.spec:AddUndoState()
        b.buildFlag = true
        POBMCP.util.recalc()
        """,
    )


def _support_row(engine, skill: str, query: str) -> dict:
    rows = engine.call("gems_supports", skill=skill, query=query, stage=7)["supports"]
    by_name = {row["name"]: row for row in rows}
    assert query in by_name
    return by_name[query]


def test_caster_gaps_and_penetration_floor(engine):
    """Engine gap detector catches caster passive/tree gaps and redundant Elemental Penetration."""
    engine.call("build_new", className="Sorceress", ascendancy="Chronomancer", level=90)
    engine.call("gems_apply", skill="Spark", stage=7)
    engine.call("passives_apply", nodes=[_PHASED_FORM], level=90, points=89, ascendancyPoints=8)
    chrono_caveats = {
        g["detail"]["kind"]: g for g in _gaps(engine, "defence_or_companion_caveat")
    }
    assert "phased_form_recoil" in chrono_caveats
    assert chrono_caveats["phased_form_recoil"]["severity"] == "medium"
    assert chrono_caveats["phased_form_recoil"]["detail"]["nodeId"] == _PHASED_FORM

    engine.call("build_new", className="Witch", ascendancy="Lich", level=90)
    engine.call("gems_apply", skill="Essence Drain", stage=7)
    engine.call("passives_apply", nodes=[_CRYSTALLINE_PHYLACTERY], level=90, points=89, ascendancyPoints=8)
    lich_caveats = {
        g["detail"]["kind"]: g for g in _gaps(engine, "defence_or_companion_caveat")
    }
    assert "phylactery_jewel_effect" in lich_caveats
    assert lich_caveats["phylactery_jewel_effect"]["severity"] == "medium"
    assert lich_caveats["phylactery_jewel_effect"]["detail"]["socketedJewelEffect"] == 0

    engine.call("build_new", className="Witch", ascendancy="Infernalist", level=90)
    engine.call("gems_apply", skill="Fireball", stage=7)
    engine.call(
        "passives_apply",
        nodes=[_DEMONIC_POSSESSION, _PYROMANTIC_PACT, _INFERNAL_COVENANT],
        level=90,
        points=89,
        ascendancyPoints=8,
    )
    inf_tree = [
        g for g in _gaps(engine, "unmapped_skill_stat") if g["detail"].get("source") == "tree_skill"
    ]
    inf_subjects = [g["subject"] for g in inf_tree]
    assert "Pyromantic Pact" in inf_subjects
    assert any(s.startswith("Covenant of ") for s in inf_subjects)
    assert "Demon Form" not in inf_subjects
    assert len(inf_subjects) == len(set(inf_subjects))

    engine.call("build_new", className="Witch", ascendancy="Abyssal Lich", level=90)
    engine.call("gems_apply", skill="Essence Drain", stage=7)
    _alloc_nodes_lua(engine, [_STEWARD_OF_KULEMAK, _CRYSTALLINE_PHYLACTERY])
    alich_tree = [
        g for g in _gaps(engine, "unmapped_skill_stat") if g["detail"].get("source") == "tree_skill"
    ]
    assert [g["subject"] for g in alich_tree] == ["Abyssal Apparition"]
    alich_caveats = {
        g["detail"]["kind"]: g for g in _gaps(engine, "defence_or_companion_caveat")
    }
    assert "phylactery_jewel_effect" in alich_caveats

    engine.call("build_new", className="Warrior", ascendancy="Smith of Kitava", level=90)
    _equip_item(engine, "Weapon 1", "Rarity: NORMAL\nWooden Club\n")
    engine.call("gems_apply", skill="Earthquake", stage=7)
    engine.call(
        "passives_apply",
        nodes=[_HEAT_OF_THE_FORGE, _SUPPORT_STRAPS],
        level=90,
        points=89,
        ascendancyPoints=8,
    )
    assert _gaps(engine, "unmapped_skill_stat") == []

    engine.call("build_new", className="Witch", level=90)
    engine.call("gems_apply", skill="Essence Drain", supports=["Elemental Penetration"], stage=7)
    ed_pen = _gaps(engine, "penetration_floor_caveat")
    assert len(ed_pen) == 1
    assert ed_pen[0]["severity"] == "medium"
    assert ed_pen[0]["detail"]["reason"] == "no_elemental_hit_damage"

    for skill_name in ("Spark", "Fireball"):
        engine.call("build_new", className="Sorceress", level=90)
        engine.call("gems_apply", skill=skill_name, supports=["Elemental Penetration"], stage=7)
        engine.call("config_set", changes={"enemyIsBoss": "Pinnacle"})
        assert _gaps(engine, "penetration_floor_caveat") == []
        engine.call("config_set", changes={"enemyIsBoss": "Boss"})
        assert _gaps(engine, "penetration_floor_caveat") == []
        engine.call("config_set", changes={"enemyIsBoss": "None"})
        zero_pen = _gaps(engine, "penetration_floor_caveat")
        assert len(zero_pen) == 1
        assert zero_pen[0]["detail"]["reason"] == "enemy_resist_at_or_below_pen_floor"

    _add_custom_mods(
        engine,
        "Your Hits can Penetrate Elemental Resistances down to a minimum of -20%",
    )
    assert _gaps(engine, "penetration_floor_caveat") == []

    engine.call("build_new", className="Witch", level=90)
    engine.call("gems_apply", skill="Skeletal Arsonist", supports=["Elemental Penetration"], stage=7)
    engine.call("config_set", changes={"enemyIsBoss": "Pinnacle"})
    assert _gaps(engine, "penetration_floor_caveat") == []
    engine.call("config_set", changes={"enemyIsBoss": "None"})
    assert len(_gaps(engine, "penetration_floor_caveat")) == 1


def test_elemental_penetration_non_elemental_guard(engine):
    """Support guard flags Elemental Penetration on non-elemental skills and spares elemental ones."""
    engine.call("build_new", className="Witch", level=90)
    ed_row = _support_row(engine, "Essence Drain", "Elemental Penetration")
    assert ed_row.get("trap")

    bc_row = _support_row(engine, "Bone Cage", "Elemental Penetration")
    assert bc_row.get("trap")

    applied = engine.call(
        "gems_apply",
        skill="Essence Drain",
        supports=["Elemental Penetration"],
        stage=7,
    )
    assert applied["groups"][0]["supports"] == ["Elemental Penetration"]
    assert any("Elemental Penetration" in w for w in applied["warnings"])

    for ele_skill in ("Spark", "Fireball", "Lightning Arrow"):
        row = _support_row(engine, ele_skill, "Elemental Penetration")
        assert row.get("trap") is None
