"""Exercise generated share codes against independent PoB calculations."""

import asyncio
import json
from datetime import datetime, timedelta, timezone
from unittest.mock import Mock

import pytest

from pob2_mcp import app, codes, toolset_budget, toolset_generate
from pob2_mcp.server import server

pytestmark = pytest.mark.engine


def generate(engine, monkeypatch, **options):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", className="Warrior", name="Preserve", level=23)
    before = engine.call("build_export")
    history = engine.call("build_info")["historyDepth"]
    result = asyncio.run(server.call_tool("generate_build", options))
    assert not result.is_error, result.content
    assert engine.call("build_export") == before
    assert engine.call("build_info")["historyDepth"] == history
    return json.loads(result.content[0].text)


@pytest.mark.parametrize("ascendancy,skill", [("Deadeye", "Lightning Arrow"), ("Stormweaver", "Spark")])
def test_progression(engine, monkeypatch, ascendancy, skill):
    result = generate(engine, monkeypatch, ascendancy=ascendancy, skill=skill)
    assert result["status"] == "complete", result["failures"]
    assert result["acquisition"] == "unknown"
    stages = result["stages"]
    names = [f"Act {i}" for i in range(1, 7)] + ["Endgame"]
    assert [s["name"] for s in stages] == names
    levels = [12, 25, 38, 50, 60, 65, 90]
    for i, stage in enumerate(stages):
        info = engine.call("build_load_xml", xml=codes.decode(stage["code"]))
        assert info["ascendancy"] == ascendancy and info["mainSkill"] == skill
        assert info["level"] == levels[i] and stage["verified"]
        assert 0 < info["passivePoints"]["used"] <= levels[i] - 1
        assert info["passivePoints"]["ascendancyUsed"] <= [0, 0, 2, 4, 4, 6, 8][i]
        sets = engine.call("loadout_list")
        assert sets["active"] == names[i]
        assert {s["name"]: s["resistancePenalty"] for s in sets["loadouts"]} == {
            name: -10 * index for index, name in enumerate(names[:i + 1])
        }
        loadout = engine.call("catalog_loadout")
        assert len(loadout["items"]) == 10
        assert loadout["skills"][0]["enabled"]
        assert [g["name"] for g in loadout["skills"][0]["gems"][1:]] == stage["gems"]["groups"][0]["supports"]
        report = engine.call("combat_report", enemy="boss")
        assert report["sustainedDPS"] == pytest.approx(stage["combat"]["sustainedDPS"], abs=0.01)
        assert 0 < report["sustainedDPS"] <= report["burstDPS"]
        assert report["sustainedDPS"] >= stage["search"]["full"]["sustainedDPS"] - 0.01
        assert stage["search"]["unsupported"]["supports"] == []
        assert stage["stats"]["Life"] >= 10 * levels[i]
        assert all(stage["stats"][key] >= floor for key, floor in stage["floors"].items())
    end = stages[-1]
    assert end["combat"]["sustainedDPS"] > end["search"]["unsupported"]["sustainedDPS"]
    assert end["search"]["cheapest"]["manaPerSecond"] < end["search"]["full"]["manaPerSecond"]
    assert end["combat"]["sustainedDPS"] > stages[0]["combat"]["sustainedDPS"]


def test_floor(engine, monkeypatch):
    result = generate(engine, monkeypatch, ascendancy="Deadeye", skill="Lightning Arrow", floors={"EnergyShield": 9000})
    assert result["status"] == "blocked"
    assert not result["stages"][0]["verified"]
    assert "code" not in result["stages"][0]
    assert any("EnergyShield" in reason for reason in result["failures"])


def test_price(engine, monkeypatch):
    quote = dict(quantity=1, league="Standard", currency="Exalted Orb", source="fixture",
                 observed_at=datetime.now(timezone.utc).isoformat(), unit_price="4")

    def ring(name, slot):
        raw = f"Rarity: RARE\n{name}\nIron Ring\n--------\nAdds 5 to 10 Physical Damage to Attacks"
        return dict(stage=1, slot=slot, raw=raw, purchase=dict(quote, name=name))

    result = generate(engine, monkeypatch, ascendancy="Deadeye", skill="Lightning Arrow", budget_mode="capped",
                      league="Standard", currency="Exalted Orb", cap="5",
                      upgrades=[ring("First", "Ring 1"), ring("Second", "Ring 2")])
    assert [u["reason"] for u in result["upgrades"]] == ["accepted", "over_budget"]
    assert result["status"] == "complete", result["failures"]
    assert result["budget"]["known_subtotal"] == "4"
    assert result["upgrades"][1]["budget"]["known_subtotal"] == "8"
    engine.call("build_load_xml", xml=codes.decode(result["stages"][0]["code"]))
    assert any("First" in item["name"] for item in engine.call("catalog_loadout")["items"])


@pytest.fixture
def simulated_engine(monkeypatch):
    sets = []
    measured = {}

    async def call(method, **args):
        if method == "generate_stage":
            sets.append(dict(name=args["name"], resistancePenalty=args["penalty"]))
            combat = dict(sustainedDPS=10, states=[dict(sustain=dict(sustainable=True))])
            measured.update(level=args["level"], active=args["name"], skill="Spark", points={}, stats={},
                            ascendancy=args["ascendancy"], combat=combat, failures=[])
            return dict(measured, equipment=dict(items=[]), passives=dict(nodes=[]), trials=[{}],
                        gems=dict(groups=[dict(skill="Spark", supports=[])]))
        return {
            "build_export": dict(xml="<PathOfBuilding/>", name="Test"),
            "build_load_xml": None,
            "generate_measure": measured,
            "catalog_loadout": dict(items=[], passives=[], skills=[dict(main=True, gems=[dict(name="Spark", enabled=True)])]),
            "loadout_list": dict(loadouts=sets),
        }[method]

    factory = Mock()
    factory.return_value.acall = call
    monkeypatch.setattr(app.engines, "get", Mock())
    monkeypatch.setattr(toolset_generate, "PobEngine", factory)
    return factory


@pytest.mark.parametrize("price,status", [(None, "unknown"), ("10", "over_budget"), ("9", "within_budget")])
def test_prior_budget(simulated_engine, price, status):
    result = trade_build(price, datetime.now(timezone.utc))
    assert result["budget"]["status"] == status
    if status == "within_budget":
        assert result["status"] == "complete" and result["stages"][-1]["code"]
    else:
        simulated_engine.assert_not_called()
        assert result["status"] == "blocked" and result["failures"]
        assert result["stages"] == []


def trade_build(price, observed):
    prior = dict(name="Ring", quantity=1, league="Standard", currency="Exalted Orb", unit_price=price,
                 source="fixture", observed_at=observed.isoformat())
    options = dict(ascendancy="Stormweaver", skill="Spark", budget_mode="capped", league="Standard",
                   currency="Exalted Orb", cap="9", prior_purchases=[prior])
    return json.loads(asyncio.run(server.call_tool("generate_build", options)).content[0].text)


def test_expired_at_delivery(simulated_engine, monkeypatch):
    observed = datetime.now(timezone.utc)
    monkeypatch.setattr(toolset_budget, "_now", Mock(side_effect=[observed, observed + timedelta(hours=25)]))
    result = trade_build("9", observed)
    assert result["budget"]["status"] == "unknown"
    assert result["status"] == "blocked" and result["failures"]
    assert len(result["stages"]) == 7
    assert all("code" not in stage for stage in result["stages"])


def test_endgame_fallback(simulated_engine):
    result = json.loads(asyncio.run(toolset_generate.generate_build("Stormweaver", "Arc")))
    assert result["status"] == "partial"
    assert all(stage["verified"] and stage["code"] for stage in result["stages"][:-1])
    endgame = result["stages"][-1]
    assert not endgame["verified"] and "code" not in endgame
    assert endgame["failures"] == result["failures"] == ["Requested skill unavailable at Endgame"]
