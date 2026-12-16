"""Exercise progression contracts without a native engine."""

import asyncio
import json
from datetime import datetime, timezone
from unittest.mock import Mock

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp import app, toolset_generate
from pob2_mcp.server import server


class Simulation:
    def __init__(self):
        self.stages = []
        self.finishes = []
        self.corrupt = None
        self.measured = {}

    def measurement(self, args, damage):
        combat = dict(sustainedDPS=damage, states=[dict(sustain=dict(sustainable=True))])
        self.measured = dict(level=args["level"], active=args["name"], skill="Spark", points=dict(used=0),
                             stats=dict(Life=1200), ascendancy=args["ascendancy"], combat=combat, failures=[])
        return dict(self.measured, trials=[{}], gems=dict(groups=[dict(skill="Spark", supports=["Arcane"])]))

    async def acall(self, method, **args):
        if method == "generate_stage":
            self.stages.append(args)
            self.reloaded = False
            self.item = dict(name="Plain", base="Iron Ring", slot="Ring 1", affixes=["+1 Life"])
            return dict(self.measurement(args, 10), equipment=dict(items=[self.item]), passives=dict(nodes=[]))
        if method == "generate_upgrade":
            self.item = dict(self.item, name=args["item"]["raw"], affixes=["+2 Life"])
            return dict(self.measurement(args, 20), item=self.item)
        if method == "generate_finish":
            self.finishes.append(args)
            row = dict(slot="Ring 1", trials=[{}], accepted=False)
            return dict(self.measurement(args, 25), equipment=dict(items=[self.item]), optimizations=[row])
        if method == "build_load_xml":
            self.reloaded = True
            return
        if method == "catalog_loadout":
            mods = ["+3 Life"] if self.reloaded and self.corrupt == len(self.stages) else self.item["affixes"]
            gems = [dict(name=name, enabled=True) for name in ("Spark", "Arcane")]
            return dict(items=[dict(self.item, mods=mods)], passives=[], skills=[dict(main=True, gems=gems)])
        return {
            "build_export": dict(xml="<PathOfBuilding/>", name="Test"),
            "generate_measure": self.measured,
            "loadout_list": dict(sharedLevel=self.measured["level"], active=self.measured["active"],
                                 loadouts=[dict(name=a["name"], resistancePenalty=a["penalty"]) for a in self.stages]),
        }[method]


@pytest.fixture
def simulation(monkeypatch):
    engine = Simulation()
    engine.shutdown = Mock()
    monkeypatch.setattr(app.engines, "get", Mock())
    monkeypatch.setattr(toolset_generate, "PobEngine", Mock(return_value=engine))
    return engine


def generate(skill="Spark", **options):
    result = asyncio.run(server.call_tool("generate_build", dict(ascendancy="Stormweaver", skill=skill, **options)))
    assert not result.is_error, result.content
    return json.loads(result.content[0].text)


@pytest.mark.parametrize("level", [1, 12, 13, 37, 38, 65, 66, 89, 90, 100])
def test_target(simulation, level):
    result = generate(target_level=level)
    assert result["status"] == "complete"
    levels = [n for n in (12, 25, 38, 50, 60, 65) if n < level] + [level]
    assert [s["sharedLevel"] for s in result["stages"]] == levels
    assert [s["points"] for s in simulation.stages] == [n - 1 for n in levels]
    assert simulation.stages[-1]["ascendancyPoints"] == 2 * sum(level >= n for n in (38, 50, 65, 90))
    assert all(s["trialLimit"] == 24 and s["finalistLimit"] == 1 for s in simulation.stages)
    assert not simulation.finishes
    simulation.shutdown.assert_called_once()


def test_overrides(simulation):
    generate(target_level=45, trial_limit=100, finalist_limit=5, include_utilities=True,
             floors={"Life": 50}, progression=[dict(stage=4, points=34, ascendancy_points=0, floors={"Life": 70})])
    assert [s["floors"]["Life"] for s in simulation.stages] == [50, 50, 50, 70]
    last = simulation.stages[-1]
    assert (last["points"], last["ascendancyPoints"]) == (34, 0)
    assert (last["trialLimit"], last["finalistLimit"], last["includeUtilities"]) == (100, 5, True)


@pytest.mark.parametrize("options", [
    dict(target_level=0), dict(target_level=101), dict(trial_limit=0), dict(trial_limit=101),
    dict(finalist_limit=0), dict(finalist_limit=6), dict(progression=[dict(stage=3, points=37)]),
    dict(progression=[dict(stage=3, ascendancy_points=2)]), dict(progression=[dict(stage=4)]),
    dict(progression=[dict(stage=1), dict(stage=1)]),
])
def test_invalid(simulation, options):
    args = dict(ascendancy="Stormweaver", skill="Spark", target_level=37)
    with pytest.raises(ToolError, match="validation error|allows at most|within the requested route|only one override"):
        asyncio.run(server.call_tool("generate_build", args | options))
    assert not simulation.stages


def test_failed_reload(simulation):
    simulation.corrupt = 2
    result = generate()
    assert result["status"] == "partial"
    assert result["failures"] == ["Equipped items changed on reload"]
    first, second = result["stages"]
    assert first["code"] and "code" not in second


def test_gated_target(simulation):
    result = generate(skill="Arc", target_level=5)
    assert result["status"] == "partial"
    stage, = result["stages"]
    assert stage["skillStatus"] == "gated" and stage["switchCondition"]
    assert stage["requestedSkill"] == "Arc" and stage["skill"] == "Spark" and stage["code"]


def test_offer_budget(simulation):
    quote = dict(quantity=1, league="Standard", currency="Exalted Orb", source="fixture",
                 observed_at=datetime.now(timezone.utc).isoformat(), unit_price="3")
    offers = [dict(stage=i, slot="Ring 1", raw=name, purchase=dict(quote, name=name))
              for i, name in enumerate(("First", "Second"), 1)]
    result = generate(target_level=25, budget_mode="capped", league="Standard", currency="Exalted Orb",
                      cap="8", prior_purchases=[dict(quote, name="Prior")], upgrades=offers)
    assert result["status"] == "complete"
    assert [d["reason"] for d in result["upgrades"]] == ["accepted", "over_budget"]
    assert result["budget"]["known_subtotal"] == "6"
    assert all(s["deferOptimization"] for s in simulation.stages)
    assert [s["lockedSlots"] for s in simulation.finishes] == [["Ring 1"], []]
    first, second = result["stages"]
    assert first["equipment"]["items"][0]["name"] == "First"
    assert first["optimizations"][0]["replacedByOffer"]
    assert "trials" not in first["optimizations"][0]
    assert "replacedByOffer" not in second["optimizations"][0]
