"""Check typed interaction edges against the pinned engine."""

import pytest

from pob2_mcp.synergy.graph import query_synergies

pytestmark = pytest.mark.engine


def _edges(engine, name, override=None):
    def call(method, **kwargs):
        if method == "skill_inspect" and kwargs["skill"] == name and override:
            return {"name": name, **override}
        return engine.call(method, **kwargs)

    result = query_synergies(call, name, include_active_build=False)
    return {row["skill"]: row for row in result["producerConsumerChains"]}


def test_detonator(engine):
    gas = _edges(engine, "Gas Grenade")
    for skill in ("Explosive Grenade", "Explosive Shot"):
        assert gas[skill]["sharedStates"] == ["gas_cloud"]
        assert gas[skill]["direction"] == "query_enables"
        assert _edges(engine, skill)["Gas Grenade"]["direction"] == "producer_for_query"
    assert "Gas Grenade" not in _edges(engine, "Fire only", {"skillTypes": ["Fire", "DetonatesAfterTime"]})
    assert "Gas Grenade" not in _edges(engine, "Support", {"support": True, "skillTypes": ["Detonator"]})


def test_bell(engine):
    bell = _edges(engine, "Tempest Bell")
    assert bell["Ice Strike"]["sharedStates"] == ["bell", "combo"]
    assert bell["Ice Strike"]["direction"] == "bidirectional"
    assert _edges(engine, "Ice Strike")["Tempest Bell"]["direction"] == "bidirectional"
    assert "Contagion" not in bell and "Flame Wall" not in bell
    assert bell["Explosive Grenade"]["sharedStates"] == ["bell"]
    probe = {"skillTypes": ["Strike"], "tags": ["melee", "strike"]}
    assert "Tempest Bell" not in _edges(engine, "Probe", probe)
    support = dict(probe, skillTypes=["Hit", "Strike"], support=True)
    assert "Tempest Bell" not in _edges(engine, "Probe", support)
    hit = _edges(engine, "Probe", {"skillTypes": ["Hit"]})
    assert hit["Tempest Bell"]["sharedStates"] == ["bell"]


def test_projectile(engine):
    wall = _edges(engine, "Flame Wall")
    assert wall["Spark"]["sharedStates"] == ["flame_wall_proj"]
    assert _edges(engine, "Spark")["Flame Wall"]["direction"] == "producer_for_query"
    assert wall["Orb of Storms"]["sharedStates"] == ["lightning_infusion"]
    assert _edges(engine, "Orb of Storms")["Flame Wall"]["sharedStates"] == ["lightning_infusion"]
    mods = {"tags": ["projectile"], "skillTypes": ["ProjectileNumber", "ProjectileSpeed"]}
    assert "Flame Wall" not in _edges(engine, "Count only", mods)
