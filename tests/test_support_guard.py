"""Support trap guard filtering, explicit-override warnings, and QoL tagging."""

from __future__ import annotations

import json
from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec
from pob2_mcp.toolset_generate import _schedule

pytestmark = pytest.mark.engine


def _equip_item(engine, slot: str, raw: str) -> None:
    root = ET.fromstring(engine.call("build_export")["xml"])
    item_id = str(len(root.findall("Items/Item")) + 1)
    ET.SubElement(root.find("Items"), "Item", id=item_id).text = raw
    root.find(f"Items/ItemSet/Slot[@name='{slot}']").set("itemId", item_id)
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _candidates_and_traps(engine, skill: str, level: int = 90, max_tier: int = 5, slots: int = 5) -> dict:
    code = f"""
        local cands, traps = POBMCP.supportCandidates(
            {{ skill = {json.dumps(skill)}, supports = {{}} }},
            {{ level = {level}, maxTier = {max_tier}, slots = {slots} }}
        )
        local names = {{}}
        for _, row in ipairs(cands) do table.insert(names, row.gem.name) end
        return require("dkjson").encode({{ candidates = names, excludedTraps = traps }})
    """
    return json.loads(lua_exec(engine, code))


def test_excludes_flask_and_broken_flag_traps(engine):
    """Automatic support selection filters consumable/lockout traps and empty-baseFlags mismatches."""
    engine.call("build_new", className="Warrior", level=90)

    perforate = _candidates_and_traps(engine, "Perforate")
    perf_cands = set(perforate["candidates"])
    perf_traps = {row["name"]: row["reason"] for row in perforate["excludedTraps"]}
    for trap_name in (
        "Concoct I",
        "Concoct II",
        "Ambrosia I",
        "Ambrosia II",
        "Rageforged I",
        "Rageforged II",
        "Hourglass",
        "Heavy Swing",
        "Concentrated Area",
    ):
        assert trap_name not in perf_cands, f"{trap_name} should be excluded for Perforate"
        assert trap_name in perf_traps and perf_traps[trap_name], f"{trap_name} missing from excludedTraps"
    assert "ModFlag.Melee" in perf_traps["Heavy Swing"]
    assert "ModFlag.Area" in perf_traps["Concentrated Area"]

    spark = _candidates_and_traps(engine, "Spark")
    spark_cands = set(spark["candidates"])
    spark_traps = {row["name"]: row["reason"] for row in spark["excludedTraps"]}
    for trap_name in ("Concoct I", "Concoct II", "Ambrosia I", "Ambrosia II", "Extraction", "Rageforged I", "Rageforged II", "Hourglass"):
        assert trap_name not in spark_cands, f"{trap_name} should be excluded for Spark"
        assert trap_name in spark_traps and spark_traps[trap_name]

    earthquake = _candidates_and_traps(engine, "Earthquake")
    eq_cands = set(earthquake["candidates"])
    eq_traps = {row["name"]: row["reason"] for row in earthquake["excludedTraps"]}
    assert "Concentrated Area" in eq_cands and "Concentrated Area" not in eq_traps
    assert "Heavy Swing" in eq_cands and "Heavy Swing" not in eq_traps
    for trap_name in ("Concoct I", "Concoct II", "Ambrosia I", "Ambrosia II", "Rageforged I", "Rageforged II", "Hourglass"):
        assert trap_name not in eq_cands
        assert trap_name in eq_traps


def test_gems_supports_surfaces_trap_and_qol_metadata(engine):
    """gems_supports annotates QoL clear tags and active-skill-aware trap reasons."""
    engine.call("build_new", className="Warrior", level=90)

    perf_map = {row["name"]: row for row in engine.call("gems_supports", skill="Perforate", stage=7, limit=300)["supports"]}
    assert perf_map["Ancestral Crescendo"]["qol"] == "ancestral_clear"
    assert perf_map["Ancestral Call I"]["qol"] == "ancestral_clear"
    assert perf_map["Ancestral Call II"]["qol"] == "ancestral_clear"
    assert "trap" not in perf_map["Ancestral Crescendo"]
    assert "ModFlag.Melee" in perf_map["Heavy Swing"]["trap"]
    assert "ModFlag.Area" in perf_map["Concentrated Area"]["trap"]
    assert "Life Flask" in perf_map["Concoct II"]["trap"]
    assert "Mana Flask" in perf_map["Ambrosia II"]["trap"]
    assert "Rage" in perf_map["Rageforged II"]["trap"]
    assert "cooldown" in perf_map["Hourglass"]["trap"].lower()

    eq_map = {row["name"]: row for row in engine.call("gems_supports", skill="Earthquake", stage=7, limit=300)["supports"]}
    assert "trap" not in eq_map["Concentrated Area"]
    assert "trap" not in eq_map["Heavy Swing"]
    assert eq_map["Magnified Area I"]["qol"] == "aoe_coverage"

    spark_map = {row["name"]: row for row in engine.call("gems_supports", skill="Spark", stage=7, limit=300)["supports"]}
    assert spark_map["Multishot I"]["qol"] == "projectiles"
    assert spark_map["Fork"]["qol"] == "projectiles"
    assert spark_map["Chain I"]["qol"] == "projectiles"
    assert spark_map["Pierce I"]["qol"] == "projectiles"
    assert "Life" in spark_map["Extraction"]["trap"]


def test_explicit_trapped_support_equips_with_warning(engine):
    """Explicit user-requested trapped supports remain legal and emit a non-blocking warning."""
    engine.call("build_new", className="Sorceress", level=65)
    clean = engine.call("gems_apply", skill="Spark", supports=["Rapid Casting I"], stage=6)
    assert clean["groups"][0]["supports"] == ["Rapid Casting I"]
    assert not any("Hourglass" in w or "Extraction" in w for w in clean["warnings"])

    warned = engine.call("gems_apply", skill="Spark", supports=["Extraction", "Hourglass"], stage=6)
    assert warned["groups"][0]["supports"] == ["Extraction", "Hourglass"]
    assert any("Extraction" in w for w in warned["warnings"])
    assert any("Hourglass" in w for w in warned["warnings"])

    engine.call("build_new", className="Duelist", level=65)
    _equip_item(engine, "Weapon 1", "Rarity: NORMAL\nShortsword")
    _equip_item(engine, "Ring 1", "Rarity: RARE\nDuelist Band\nIron Ring\n--------\n+60 to Strength\n+60 to Dexterity")
    perf_warn = engine.call("gems_apply", skill="Perforate", supports=["Heavy Swing"], stage=6)
    assert perf_warn["groups"][0]["supports"] == ["Heavy Swing"]
    assert any("Heavy Swing" in w and "ModFlag.Melee" in w for w in perf_warn["warnings"])


def test_support_search_reports_traps_and_qol(engine):
    """support_search exposes excludedTraps and qolSupports while preserving valid exchanges."""
    args = _schedule(12, None, None)[0]
    result = engine.call("generate_stage", **args, ascendancy="Titan", skill="Earthquake", deferOptimization=True)
    assert not result["failures"]
    search = result["supportSearch"]
    excluded = {row["name"]: row["reason"] for row in search["excludedTraps"]}
    qol = {row["name"]: row["tag"] for row in search["qolSupports"]}
    assert "Hourglass" in excluded and excluded["Hourglass"]
    assert "Concentrated Area" not in excluded
    assert "Concentrated Area" in result["gems"]["groups"][0]["supports"]
    assert qol.get("Magnified Area I") == "aoe_coverage"
