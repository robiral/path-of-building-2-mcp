"""Verify skill-specific gear trials against native boss calculations."""

import pytest


@pytest.mark.engine
def test_pair(engine):
    engine.call("build_new", className="Sorceress", ascendancy="Stormweaver", level=70)
    setup = engine.call("assembly_apply", equipment=dict(auto=True, skill="Spark", stage=6),
                        gems=dict(skill="Spark", supports=[]), combat=dict(enemy="boss"))
    weapon = next(item for item in setup["equipment"]["items"] if item["slot"] == "Weapon 1")
    options = dict(generation=True, slot=weapon["slot"], base=weapon["base"], max_affixes=4, finalists=2)
    original = engine.call("optimize_item", **options, max_trials=4)
    result = engine.call("optimize_item", **options, max_trials=24)
    assert original["coverage"]["screened"] == 4
    assert result["coverage"]["screened"] == 24
    assert result["measured"]["sustainedDPS"] > original["measured"]["sustainedDPS"]
    groups = {mod["group"] for mod in result["affixes"]}
    assert {"GlobalIncreaseSpellSkillGemLevelWeapon", "ManaRegeneration"} <= groups
    assert len(groups) == len(result["affixes"]) == 4
    engine.call("assembly_apply", equipment={"items": [dict(slot=weapon["slot"], raw=result["raw"])]})
    report = engine.call("combat_report", enemy="boss", floors=result["floors"])
    assert report["sustainKnown"] and not report["floorFailures"]
    assert report["sustainedDPS"] == pytest.approx(result["measured"]["sustainedDPS"])
