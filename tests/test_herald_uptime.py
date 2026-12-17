"""Exercise native persistent Herald reservations independently of on-kill damage."""

import pytest

from conftest import lua_exec

pytestmark = pytest.mark.engine


@pytest.mark.parametrize("herald", ["Herald of Blood", "Herald of Ice"])
def test_herald_reservation(engine, herald):
    engine.call("build_new", className="Sorceress", level=90)
    ring = "Rarity: RARE\nLearned Band\nIron Ring\n--------\n+200 to all Attributes"
    engine.call("equipment_apply", items=[
        dict(slot="Weapon 1", raw="Rarity: NORMAL\nCrude Bow"), dict(slot="Ring 1", raw=ring)
    ])
    group = dict(skill=herald, supports=["Clarity II", "Vitality II"])
    engine.call("gems_apply", skill="Spark", groups=[group])
    reserved, mana, life = lua_exec(engine, """
        local o = POBMCP.util.output()
        return o.SpiritReserved, o.ManaRegenRecovery, o.LifeRegenRecovery
    """)
    state = engine.call("combat_report")["states"][0]
    assert state["sustain"]["spiritReserved"] == reserved > 0
    assert state["native"]["ManaRegenRecovery"] == mana
    assert state["native"]["LifeRegenRecovery"] == life > 0
    source = next(row for row in state["sources"] if row["name"] == herald)
    assert source["modeledUptime"] == 1 and not source["excluded"]
    assert [row["name"] for row in state["components"]] == ["Spark"]

    lua_exec(engine, "POBMCP.util.build().skillsTab.socketGroupList[2].enabled = false")
    disabled = engine.call("combat_report")["states"][0]
    assert disabled["sustain"]["spiritReserved"] == 0
    assert disabled["native"]["ManaRegenRecovery"] < mana
    assert disabled["native"]["LifeRegenRecovery"] < life
    assert all(row["name"] != herald for row in disabled["sources"])

    engine.call("gems_apply", skill="Spark", groups=[dict(group, includeInFullDPS=True)])
    included = engine.call("combat_report")
    assert not included["sustainKnown"] and included["sustainedDPS"] == 0

    engine.call("gems_apply", skill="Spark", groups=[group])
    lua_exec(engine, 'dofile(POBMCP_API_DIR .. "/reservations.lua").applySpirit({stage=1, level=1})')
    report = engine.call("combat_report")
    assert report["states"][0]["sustain"]["spiritUnreserved"] < 0
    source = next(row for row in report["states"][0]["sources"] if row["name"] == herald)
    assert "modeledUptime" not in source and source["reason"] == "Insufficient Spirit"
    assert report["sustainedDPS"] == 0
