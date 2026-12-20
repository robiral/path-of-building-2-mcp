"""Engine tests for cross-skill synergy mechanics, 27-ascendancy rules, and live graph queries."""

from __future__ import annotations

import json

import pytest

from pob2_mcp.synergy.graph import enrich_skill_inspect, match_curated_packages, query_synergies
from pob2_mcp.synergy.mechanics import classify_skill_mechanics

pytestmark = pytest.mark.engine


def _blob(payload: dict) -> str:
    return json.dumps(payload, ensure_ascii=False)


def test_multi_ascendancy_synergies(engine):
    classes = engine.call("build_list_classes")["classes"]
    ascendancies = [asc for cls in classes for asc in cls["ascendancies"]]
    assert len(ascendancies) == 27

    all_validated: dict[str, dict] = {}
    for asc in ascendancies:
        curated = match_curated_packages(ascendancy=asc)
        assert len(curated) >= 1, f"No curated package matched ascendancy {asc}"
        live = query_synergies(engine.call, ascendancy=asc, include_active_build=False)
        assert len(live["packages"]) >= 1
        for package in live["packages"]:
            for gem_name, status in package["catalogValidation"].items():
                all_validated[gem_name] = status
                assert status["verified"] is True, f"Unverified gem '{gem_name}' in {package['id']}"

    expected_keys = {
        "query", "activeContext", "packages", "producerConsumerChains",
        "protectedEnablers", "recommendedSpiritStack", "companionAndUniqueKits",
        "weaponSetHints", "antiSynergies", "blindSpots",
    }

    knight = query_synergies(engine.call, skill="Perforate", ascendancy="Knight", include_active_build=False)
    assert expected_keys <= set(knight)
    knight_text = _blob(knight)
    for token in (
        "Combat Frenzy", "Pin", "Charge Profusion II", "Haemocrystals",
        "Ancestral Crescendo", "Shattering Parry", "Berserk", "Summon Squire",
    ):
        assert token in knight_text, f"Missing '{token}' in Duelist Knight Perforate synergies"
    assert any(p["support"] == "Pin" for p in knight["protectedEnablers"])
    assert any(p["support"] == "Haemocrystals" for p in knight["protectedEnablers"])

    archetypes = [
        ("Master at Arms", "Perforate", ("Manifold Master", "Forge of the Molten One", "Blood of the Arena")),
        ("Witchhunter", "Gas Grenade", ("Explosive Shot", "Oil Grenade")),
        ("Tactician", "Siege Cascade", ("Pin", "A Solid Plan")),
        ("Stormweaver", "Spark", ("Orb of Storms", "Flame Wall", "Frost Bomb")),
        ("Invoker", "Ice Strike", ("Tempest Bell", "Combat Frenzy", "Resonance", "Charged Staff")),
        ("Ritualist", "Rake", ("Blood Hunt", "Blood Boil")),
        ("Amazon", "Lightning Spear", ("Storm Lance", "Sniper's Mark")),
        ("Lich", "Essence Drain", ("Contagion", "Dark Effigy")),
        ("Assassin", "Ethereal Knives", ("Blade of Night", "Eclipse")),
        ("Infiltrator", "Whirling Blades", ("Maligaro's Extraction", "Freezing Trap")),
        ("Oracle", "Align Fate", ("Thunderstorm", "Entangle")),
        ("Shaman", "Apocalypse", ("Sacred Flow", "Volcano")),
    ]
    for asc, skill, tokens in archetypes:
        result = query_synergies(engine.call, skill=skill, ascendancy=asc, include_active_build=False)
        assert len(result["packages"]) >= 1, f"No packages for {asc}/{skill}"
        text = _blob(result)
        for token in tokens:
            assert token in text, f"Missing '{token}' for {asc}/{skill}"

    engine.call("build_new", className="Ranger", ascendancy="Deadeye", level=65)
    titan = query_synergies(engine.call, skill="Hammer of the Gods", ascendancy="Titan", include_active_build=True)
    titan_text = _blob(titan)
    assert "Infernal Cry" in titan_text and "Seismic Cry" in titan_text
    assert "Deadeye" not in titan_text
    assert titan["activeContext"] == {"matchesRequestedAscendancy": False}

    for gem_name, expect_lineage in (
        ("Pin", False),
        ("Charge Profusion II", False),
        ("Brink I", False),
        ("Galvanic Rounds", False),
        ("Shockburst Shards", False),
        ("Cast on Elemental Ailment", False),
        ("Uruk's Smelting", True),
    ):
        assert gem_name in all_validated, f"{gem_name} missing from validated catalog"
        assert all_validated[gem_name]["verified"] is True
        assert all_validated[gem_name]["isLineage"] is expect_lineage


def test_programmatic_fallback_and_skill_enrichment(engine):
    assert match_curated_packages(skill="Glacial Cascade") == []
    gc = query_synergies(engine.call, skill="Glacial Cascade", include_active_build=False)
    assert gc["packages"] == []
    assert len(gc["producerConsumerChains"]) >= 3
    gc_by_skill = {row["skill"]: row for row in gc["producerConsumerChains"]}
    assert "Permafrost Bolts" in gc_by_skill
    assert gc_by_skill["Permafrost Bolts"]["direction"] == "producer_for_query"
    assert "freeze" in gc_by_skill["Permafrost Bolts"]["sharedStates"]
    assert "Frost Bomb" in gc_by_skill and "exposure" in gc_by_skill["Frost Bomb"]["sharedStates"]

    assert match_curated_packages(skill="Boneblast") == []
    bone = query_synergies(engine.call, skill="Boneblast", include_active_build=False)
    bone_by_skill = {row["skill"]: row for row in bone["producerConsumerChains"]}
    assert "Blood Hunt" in bone_by_skill and "bleed" in bone_by_skill["Blood Hunt"]["sharedStates"]
    assert "Vulnerability" in bone_by_skill and "curse" in bone_by_skill["Vulnerability"]["sharedStates"]
    assert "Despair" not in bone_by_skill

    perf_raw = engine.call("skill_inspect", skill="Perforate")
    enriched = enrich_skill_inspect(perf_raw)
    assert enriched["name"] == "Perforate"
    assert {"bleed", "sand_disk"} <= set(enriched["mechanics"]["produces"])
    assert not ({"blood_stance", "ready_stance", "sand_stance"} & set(enriched["mechanics"]["produces"]))
    assert {"blood_stance", "ready_stance", "sand_stance"} <= set(enriched["mechanics"]["consumes"])
    kinds = {note["kind"] for note in enriched["blindSpotNotes"]}
    assert kinds == {"empty_base_flags", "unmapped_skill_stats", "multi_stat_set"}

    pin_mech = classify_skill_mechanics(engine.call("skill_inspect", skill="Pin", includeLevelCurve=False))
    assert pin_mech["role"] == "support_enabler"
    assert "pin" in pin_mech["produces"]
    assert pin_mech["protectedEnabler"] is True and pin_mech["enablerReason"]

    cf_mech = classify_skill_mechanics(engine.call("skill_inspect", skill="Combat Frenzy", includeLevelCurve=False))
    assert "frenzy_charge" in cf_mech["produces"]
    assert {"pin", "freeze", "electrocute"} <= set(cf_mech["consumes"])
    assert cf_mech["protectedEnabler"] is True
    assert not ({"pin", "freeze", "electrocute"} & set(cf_mech["produces"]))


def test_active_build_context_and_strict_isolation(engine):
    engine.call("build_new", className="Duelist", ascendancy="Knight", level=80)
    active = query_synergies(engine.call, skill="Perforate", include_active_build=True)
    assert active["activeContext"]["ascendancy"] == "Knight"
    assert active["activeContext"]["matchesRequestedAscendancy"] is True
    assert active["query"]["ascendancy"] == "Knight"
    assert all(
        not p["ascendancies"] or "Knight" in p["ascendancies"]
        for p in active["packages"]
    )
    assert active["blindSpots"]["queriedSkill"]
    assert active["blindSpots"]["activeBuild"] is not None

    titan_only = match_curated_packages(skill="Earthquake", ascendancy="Titan")
    assert len(titan_only) >= 1
    assert "Deadeye" not in _blob(titan_only)
    assert all(not p["ascendancies"] or "Titan" in p["ascendancies"] for p in titan_only)
