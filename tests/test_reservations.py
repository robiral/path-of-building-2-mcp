"""Check native persistent buffs and linked skill sets."""

import pytest

from pob2_mcp.toolset_generate import _schedule

pytestmark = pytest.mark.engine


def stage(engine, index):
    args = _schedule(50, None, None)[index - 1]
    if index == 3:
        engine.call("build_new", className="Sorceress", level=38, ascendancy="Stormweaver")
        ring = "Rarity: RARE\nLearned Band\nIron Ring\n--------\n+100 to Intelligence"
        engine.call("equipment_apply", items=[dict(slot="Ring 1", raw=ring)])
    else:
        engine.call("build_set_character", level=args["level"])
    engine.call("loadout_create", name=args["name"], resistancePenalty=args["penalty"])
    args["floors"] = {}
    return engine.call("generate_finish", **args, skill="Spark", trialLimit=1, finalistLimit=1)


def test_persistent(engine):
    for index in (3, 4):
        result = stage(engine, index)
        assert not result["failures"]
        search = result["reservationSearch"]
        assert 0 < search["tested"] <= 16
        assert search["selectedDPS"] > search["baselineDPS"]
        assert result["combat"]["sustainedDPS"] == search["selectedDPS"]
        assert result["supportSearch"]["selectedDPS"] == pytest.approx(search["baselineDPS"])
        buff, = search["selected"]
        assert buff["name"] == "Arctic Armour" and buff["modeledUptime"] == 1
        assert buff["supports"] == ["Clarity I" if index == 3 else "Clarity II"]
        assert buff["spiritCost"] == (40 if index == 3 else 50) <= search["availableSpirit"] == 60
        assert result["gems"]["groups"][1]["supports"] == buff["supports"]
        engine.call("build_load_xml", **engine.call("build_export"))
        groups = engine.call("catalog_loadout")["skills"]
        secondary, = [g for g in groups if not g["main"] and not g.get("source")]
        assert secondary["enabled"]
        assert [g["name"] for g in secondary["gems"] if g["enabled"]] == [buff["name"], *buff["supports"]]
        report = engine.call("combat_report")
        assert report["sustainedDPS"] == pytest.approx(search["selectedDPS"], abs=0.01)
        assert report["states"][0]["sustain"]["spiritReserved"] == buff["spiritCost"]
    engine.call("loadout_select", name="Act 3")
    assert engine.call("catalog_loadout")["skills"][1]["gems"][1]["name"] == "Clarity I"


def test_conditional(engine):
    result = stage(engine, 3)
    excluded = {row["name"]: row["reason"] for row in result["reservationSearch"]["excluded"]}
    assert excluded.get("Elemental Conflux") == "Unproven uptime"
    assert excluded["Mana Tempest"] == "Unproven uptime"
    assert excluded["Archmage"] == "Insufficient campaign Spirit"
    engine.call("build_set_character", level=70)
    engine.call("gems_apply", skill="Spark", groups=[dict(skill="Elemental Conflux")])
    raw = "Rarity: NORMAL\nStoic Sceptre\n--------\nImplicits: 1\nGrants Skill: Level 14 Discipline"
    engine.call("equipment_apply", items=[dict(slot="Weapon 1", raw=raw)])
    state = engine.call("combat_report")["states"][0]
    sources = {s["name"]: s for s in state["sources"]}
    assert sources["Elemental Conflux"]["excluded"]
    assert sources["Discipline"]["modeledUptime"] == 1 and sources["Discipline"]["buffs"]
    assert not sources["Discipline"]["excluded"]
    assert state["sustain"]["spiritReserved"] == 0
    assert state["native"]["EnergyShield"] > 0
