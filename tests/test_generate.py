"""Exercise generated share codes against independent PoB calculations."""

import asyncio
import json
from datetime import datetime, timezone

import pytest

from pob2_mcp import app, codes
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

