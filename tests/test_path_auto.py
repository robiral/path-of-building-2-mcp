"""Automatic choices from measured native passive routes."""

import pytest

pytestmark = pytest.mark.engine


def caster(engine, nodes, mods, skill="Spark"):
    call = engine.call
    call("build_new", className="Sorceress", level=90)
    call("passives_apply", nodes=nodes)
    call("gems_apply", skill=skill)
    ring = "Rarity: RARE\nTest Band\nIron Ring\n--------\n" + mods
    call("equipment_apply", items=[dict(slot="Ring 1", raw=ring)])
    return call


def automatic(call, points=1, **options):
    before = call("passives_apply")
    budget = before["used"] + points
    result = call("passives_apply", auto=True, skill=call("build_info")["mainSkill"], points=budget, **options)
    assert result["used"] == budget
    return {n["id"] for n in result["nodes"]} - {n["id"] for n in before["nodes"]}


def test_auto_floors(engine):
    call = caster(engine, [57710], "400% increased Critical Hit Chance\n500% increased Spell Damage")
    call("passives_apply", nodes=[39569])
    options = call("passives_compare", nodes=[7353, 15618], goal="boss")
    damage, safe = options["rows"]
    assert damage["id"] == 7353 and damage["score"] > safe["score"] > 0
    assert damage["delta"]["EnergyShield"] < 0 == safe["delta"]["EnergyShield"]
    assert automatic(call, goal="boss") == {7353}
    call("passives_apply", refund=[7353])
    floor = options["before"]["EnergyShield"]
    assert automatic(call, goal="boss", floors={"EnergyShield": floor}) == {15618}
    assert call("combat_report")["states"][0]["native"]["EnergyShield"] >= floor


def test_auto_mixed(engine):
    mods = "900% increased Spell Damage\n100% reduced Critical Hit Chance\n200% reduced maximum Energy Shield"
    call = caster(engine, [57710, 33180], mods, "Ice Nova")
    area, damage = call("passives_compare", nodes=[60269, 4739])["rows"]
    assert area["delta"]["AreaOfEffectRadius"] > 0
    assert area["delta"]["sustainedDPS"] < 0 < damage["delta"]["sustainedDPS"]
    assert automatic(call) == {60269}
    call("passives_apply", refund=[60269])
    assert automatic(call, goal="boss") == {4739}


def test_auto_pacing(engine):
    call = caster(engine, [57710, 2254], "100% increased Cast Speed\n50% increased Spell Damage")
    call("combat_apply", enemy="mapping", config={"conditionFullMana": True})
    recovery, damage = call("passives_compare", nodes=[13769, 4739], goal="boss")["rows"]
    assert recovery["delta"]["activeDPS"] == 0 < damage["delta"]["activeDPS"]
    assert recovery["delta"]["sustainedDPS"] > damage["delta"]["sustainedDPS"] > 0
    assert automatic(call, goal="boss") == {13769}
    assert call("combat_options", query="conditionFullMana")["options"][0]["current"]


def test_auto_cost(engine):
    call = caster(engine, [57710, 59636], "100% increased Cast Speed\n20% increased Spell Damage")
    cheap, travel = call("passives_compare", nodes=[4739, 61027], goal="boss")["rows"]
    assert cheap["cost"] == 1 and travel["path"] == [22691, 61027]
    assert cheap["delta"]["sustainedDPS"] < travel["delta"]["sustainedDPS"]
    assert cheap["perPoint"]["sustainedDPS"] > travel["perPoint"]["sustainedDPS"]
    assert automatic(call, points=2, goal="boss") == {4739, 3242}
