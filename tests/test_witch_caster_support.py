"""Verify Witch ascendancy routing, free-allocate passives, and multi-effect/minion supports."""

from __future__ import annotations

import json
from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

SANGUIMANCY = 8415
SUNDER_THE_FLESH = 26383
UMBRAL_WELL = 26085


def _equip_item(engine, slot: str, raw: str) -> None:
    root = ET.fromstring(engine.call("build_export")["xml"])
    item_id = str(len(root.findall("Items/Item")) + 1)
    ET.SubElement(root.find("Items"), "Item", id=item_id).text = raw
    root.find(f"Items/ItemSet/Slot[@name='{slot}']").set("itemId", item_id)
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _candidate_names(engine, skill: str, level: int = 90, max_tier: int = 5, slots: int = 5) -> list[str]:
    raw = lua_exec(
        engine,
        f"""
        local cands = POBMCP.supportCandidates(
            {{ skill = {json.dumps(skill)}, supports = {{}} }},
            {{ level = {level}, maxTier = {max_tier}, slots = {slots} }}
        )
        local names = {{}}
        for _, row in ipairs(cands) do
            table.insert(names, row.gem.name)
        end
        return require("dkjson").encode(names)
        """,
    )
    return json.loads(raw.decode() if isinstance(raw, bytes) else raw)


def test_blood_mage_and_abyssal_lich_passives(engine):
    """Blood Mage free-allocate routing and Abyssal Lich replace-ascendancy routing."""
    engine.call("build_new", className="Blood Mage", level=38)
    sanguimancy = engine.call("passives_search", ascendancy=True, query="Sanguimancy")["nodes"]
    assert len(sanguimancy) == 1
    assert sanguimancy[0]["id"] == SANGUIMANCY
    assert sanguimancy[0]["cost"] == 0
    assert sanguimancy[0]["path"] == [SANGUIMANCY]

    sunder = engine.call("passives_search", ascendancy=True, query="Sunder the Flesh")["nodes"]
    assert len(sunder) == 1
    assert sunder[0]["id"] == SUNDER_THE_FLESH
    assert sunder[0]["cost"] == 2
    assert len(sunder[0]["path"]) == 3 and sunder[0]["path"][0] == SANGUIMANCY

    step1 = engine.call("passives_apply", nodes=[SANGUIMANCY], stage=3, level=38, ascendancyPoints=2)
    assert step1["ascendancyUsed"] == 0
    assert SANGUIMANCY in {row["id"] for row in step1["nodes"]}

    step2 = engine.call("passives_apply", nodes=[SUNDER_THE_FLESH], stage=3, level=38, ascendancyPoints=2)
    assert step2["ascendancyUsed"] == 2
    assert {SANGUIMANCY, SUNDER_THE_FLESH} <= {row["id"] for row in step2["nodes"]}

    engine.call("build_new", className="Blood Mage", level=38)
    direct = engine.call("passives_apply", nodes=[SUNDER_THE_FLESH], stage=3, level=38, ascendancyPoints=2)
    assert direct["ascendancyUsed"] == 2
    assert {SANGUIMANCY, SUNDER_THE_FLESH} <= {row["id"] for row in direct["nodes"]}

    _equip_item(
        engine,
        "Amulet",
        "Rarity: RARE\nAnointed Charm\nAmber Amulet\n--------\nAllocates Beef",
    )
    beef_id = int(
        lua_exec(engine, 'return POBMCP.util.build().spec.tree.notableMap["beef"].id')
    )
    with pytest.raises(PobError, match="Cannot refund"):
        engine.call("passives_apply", refund=[beef_id], stage=3, level=38, ascendancyPoints=2)

    engine.call("build_new", className="Blood Mage", level=38)
    engine.call("gems_apply", skill="Spark", stage=3)
    _equip_item(
        engine,
        "Ring 1",
        "Rarity: RARE\nBlood Band\nIron Ring\n--------\nRegenerate 60 Life per second",
    )
    auto_bm = engine.call("passives_apply", auto=True, skill="Spark", stage=3, level=38, ascendancyPoints=2)
    assert auto_bm["ascendancyUsed"] == 2
    auto_bm_ids = {row["id"] for row in auto_bm["nodes"]}
    assert SANGUIMANCY in auto_bm_ids
    assert any(row.get("ascendancy") and row["id"] != SANGUIMANCY for row in auto_bm["nodes"])

    engine.call("build_new", className="Abyssal Lich", level=38)
    umbral = engine.call("passives_search", ascendancy=True, query="Umbral Well")["nodes"]
    assert len(umbral) == 1
    assert umbral[0]["id"] == UMBRAL_WELL
    assert umbral[0]["name"] == "Umbral Well"
    assert umbral[0]["cost"] == 2

    applied_al = engine.call("passives_apply", nodes=[UMBRAL_WELL], stage=3, level=38, ascendancyPoints=2)
    assert applied_al["ascendancyUsed"] == 2
    assert UMBRAL_WELL in {row["id"] for row in applied_al["nodes"]}

    engine.call("build_new", className="Abyssal Lich", level=38)
    engine.call("gems_apply", skill="Spark", stage=3)
    auto_al = engine.call("passives_apply", auto=True, skill="Spark", stage=3, level=38, ascendancyPoints=2)
    assert auto_al["ascendancyUsed"] == 2
    assert any(row.get("ascendancy") for row in auto_al["nodes"])


def test_secondary_effect_and_minion_supports(engine):
    """Multi-effect support compatibility/application and minionSkillTypes support ranking."""
    engine.call("build_new", className="Witch", level=90)
    engine.call("equipment_apply", auto=True, skill="Dark Effigy", stage=7)

    de_supports = engine.call("gems_supports", skill="Dark Effigy", stage=7, limit=200)
    de_names = {row["name"] for row in de_supports["supports"]}
    assert {"Controlled Destruction", "Withering Touch", "Heavy Projectiles I", "Concentrated Area"} <= de_names
    assert "Chain I" not in de_names

    applied_de = engine.call(
        "gems_apply",
        skill="Dark Effigy",
        supports=["Controlled Destruction", "Withering Touch", "Heavy Projectiles I"],
        stage=7,
    )
    assert applied_de["groups"][0]["supports"] == [
        "Controlled Destruction",
        "Withering Touch",
        "Heavy Projectiles I",
    ]
    assert not any("Inactive support" in w for w in applied_de["warnings"])

    de_candidates = set(_candidate_names(engine, "Dark Effigy"))
    assert {"Controlled Destruction", "Withering Touch", "Heavy Projectiles I"} <= de_candidates
    exported_de = engine.call("build_export")["xml"]
    assert 'enableGlobal2="true"' in exported_de
    engine.call("build_load_xml", xml=exported_de)

    engine.call("build_new", className="Witch", level=90)
    engine.call("equipment_apply", auto=True, skill="Skeletal Arsonist", stage=7)

    sa_candidates = set(_candidate_names(engine, "Skeletal Arsonist"))
    assert {"Rapid Attacks I", "Elemental Armament I"} <= sa_candidates
    assert "Rapid Casting I" in set(_candidate_names(engine, "Skeletal Frost Mage"))
    assert "Rapid Attacks I" in set(_candidate_names(engine, "Skeletal Reaver"))

    applied_sa = engine.call(
        "gems_apply",
        skill="Skeletal Arsonist",
        supports=["Rapid Attacks I", "Elemental Armament I"],
        stage=7,
    )
    assert applied_sa["groups"][0]["supports"] == ["Rapid Attacks I", "Elemental Armament I"]

    for utility in ("Grim Feast", "Blink", "Convalescence"):
        res = engine.call("gems_supports", skill=utility, stage=7)
        assert res["total"] > 0

    for edge_skill in ("Skeletal Sniper", "Blasphemy", "Cast on Critical"):
        res = engine.call("gems_supports", skill=edge_skill, stage=7)
        assert res["total"] > 0
        cands = _candidate_names(engine, edge_skill)
        assert isinstance(cands, list)
