"""Regression coverage for state evidence in live synergy discovery."""

import pytest

from pob2_mcp.synergy.graph import enrich_skill_inspect, query_synergies


@pytest.mark.engine
def test_stance_evidence(engine):
    def call(method, **kwargs):
        if method == "catalog_loadout":
            return {"skills": [{"enabled": True, "gems": [{"name": name, "enabled": True}]}
                               for name in ("Sword Slash", "Blood Hunt", "Perforate")]}
        return engine.call(method, **kwargs)

    def mechanics(name):
        return enrich_skill_inspect(call("skill_inspect", skill=name, includeLevelCurve=False))["mechanics"]

    engine.call("build_new", className="Duelist", level=65)
    result = query_synergies(call, skill="Perforate")
    chains = {row["skill"]: row for row in result["producerConsumerChains"]}
    assert "Sword Slash" not in chains
    assert not {"Rending Dash", "Sandblast", "Parry", "Seismic Cry"} & chains.keys()
    blade = chains["Bloodied Blade"]
    assert blade["direction"] == "producer_for_query"
    assert blade["sharedStates"] == ["blood_stance", "ready_stance"]
    assert blade["source"] == "suggested"
    assert chains["Blood Hunt"]["source"] == "socketed"
    assert all(row["activation"] == "unknown" for row in chains.values())
    perf = result["queryMechanics"]
    assert perf["candidateFields"] == ["produces", "consumes", "triggers"]
    assert set(perf["productionEvidence"]) == {"bleed"}
    assert set(perf["useEvidence"]) == {"blood_stance", "ready_stance", "sand_stance"}
    for name, state in (("Sandblast", "sand_stance"), ("Rending Dash", "bleed"), ("Berserk", "rage"),
                        ("Galvanic Rounds", "shock"), ("Rending Dash", "pin"), ("Combat Frenzy", "electrocute")):
        assert state not in mechanics(name)["productionEvidence"]
    frenzy = mechanics("Combat Frenzy")
    assert set(frenzy["useEvidence"]) == {"pin", "freeze", "electrocute"}
    assert "frenzy_charge" in frenzy["productionEvidence"]
    assert "electrocute" in mechanics("Electrocuting Arrow")["productionEvidence"]
    assert "pin" in mechanics("Pin")["supportEvidence"]
    assert not mechanics("Pin")["productionEvidence"]
