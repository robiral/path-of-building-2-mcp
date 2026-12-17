"""Conditional odds, repeat costs and market integration for crafting."""

import asyncio
import json
from datetime import datetime, timezone
from decimal import Decimal

import pytest
from pydantic import ValidationError

from pob2_mcp import app, market, toolset_cost as cost

LEAGUE = "Standard"
CURRENCY = "Exalted Orb"


def _material(price):
    return cost.Material(name="Orb", quantity=1, unit_price=price, league=LEAGUE, currency=CURRENCY,
                         observed_at=datetime.now(timezone.utc).isoformat(), source="fixture")


def _step(price, **target):
    return cost.Draw(operation="add_affix", materials=[_material(price)], **target)


def _estimate(steps, **options):
    args = dict(base="Iron Ring", item_level=80, rarity="rare", league=LEAGUE, currency=CURRENCY,
                restart_materials=[])
    return json.loads(asyncio.run(cost.estimate_crafting_cost(steps=steps, **{**args, **options})))


@pytest.fixture
def pool(monkeypatch):
    mods = [dict(id="a", group="life", kind="prefix", weight=2),
            dict(id="b", group="res", kind="suffix", weight=1),
            dict(id="c", group="res", kind="suffix", weight=2),
            dict(id="d", group="other", kind="suffix", weight=3)]

    async def full_pool(base, item_level, rarity, affixes, poe2db):
        blocked = {row["group"] for row in mods if any(item["id"] == row["id"] for item in affixes)}
        return dict(mods=[row for row in mods if row["group"] not in blocked])

    monkeypatch.setattr(cost, "full_pool", full_pool)
    return mods


def test_restart(pool):
    steps = [_step(2, target_id="a"), _step(5, target_group="res")]
    result = _estimate(steps, restart_materials=[_material(3)], prior_purchases=[_material(7)], cap=113,
                       confidence=0.75)
    first, second = result["steps"]
    assert (first["totalWeight"], first["probability"], first["basket"]["expectedUses"]) == (8, 0.25, 8)
    assert (second["totalWeight"], second["probability"], second["basket"]["expectedUses"]) == (6, 0.5, 2)
    assert result["probability"] == 0.125 and result["expectedAttempts"] == 8
    assert Decimal(result["expectedCost"]) == 7 + 8 * 2 + 2 * 5 + 7 * 3
    assert result["confidenceAttempts"] == 11
    assert Decimal(result["confidenceCostBound"]) == 7 + 11 * 7 + 10 * 3
    assert result["budget"] == "over_budget"


def test_exact_confidence(pool):
    pool[0]["weight"] = 6
    result = _estimate([_step(1, target_id="a")], confidence=0.999969482421875, cap=15)
    assert result["confidenceAttempts"] == 15 and result["budget"] == "within_budget"
    above = _estimate([_step(1, target_id="a")], confidence=0.999969482421876, cap=15)
    assert above["confidenceAttempts"] == 16 and above["budget"] == "over_budget"
    pool[0]["weight"], pool[3]["weight"] = 1, 6
    exact = _estimate([_step(1, target_id="a")], confidence=0.19, cap=2)
    assert exact["confidenceAttempts"] == 2 and exact["budget"] == "within_budget"


def test_incomplete(pool):
    steps = [_step(1, target_id="a")]
    pool[0]["poe2dbWeight"] = 20
    result = _estimate(steps, weight_source="poe2db")
    assert result["probability"] is None and result["steps"][0]["missingWeights"] == ["b", "c", "d"]
    for mod in pool:
        mod["poe2dbWeight"] = 20
    assert _estimate(steps, weight_source="poe2db")["probability"] == 0.25
    assert "exact target_id" in _estimate([_step(2, target_group="res"), *steps])["reason"]
    pool[2].pop("weight")
    assert _estimate(steps)["probability"] is None
    assert _estimate(steps, weight_source="scenario", scenario_weights={"a": 2})["probability"] is None
    with pytest.raises(ValidationError):
        _step(1, target_id="a", target_group="res")


def test_lookup(pool, monkeypatch):
    quotes = [{"name": "Divine Orb", "primaryValue": 2.5}]
    calls = []

    def download(url, previous):
        calls.append(url)
        if url.endswith("leagues"):
            return [{"id": LEAGUE}], {}
        core = dict(primary="ex", items=[dict(id="ex", name=CURRENCY)])
        return dict(core=core, lines=quotes), {"Cache-Control": "no-store"}

    monkeypatch.setattr(market, "_cache", {})
    monkeypatch.setattr(market, "_retry_at", 0)
    monkeypatch.setattr(market, "_download", download)
    material = cost.Material(name="Divine Orb", quantity=3, category="Currency")
    steps = [cost.Draw(operation="add_affix", target_id="a", materials=[material])]
    result = _estimate(steps, confidence=0.5, cap=Decimal("22.5"))
    assert calls[-1].endswith("league=Standard&type=Currency")
    assert Decimal(result["expectedCost"]) == 30 and result["confidenceAttempts"] == 3
    assert result["budget"] == "within_budget"
    assert _estimate(steps, currency="Other")["expectedCost"] is None
    quotes.append(dict(quotes[0], variant="Other"))
    assert _estimate(steps)["budget"] == "unknown"


@pytest.mark.engine
def test_scenario(engine, monkeypatch):
    from conftest import lua_exec
    from pob2_mcp.toolset_pools import full_pool

    monkeypatch.setattr(app.engines, "get", lambda: engine)
    lua_exec(engine, """
        if not POBMCP.handlers.get_mod_pool then
            for name, handler in pairs(dofile(POBMCP_API_DIR .. "/pools.lua")) do
                POBMCP.handlers[name] = handler
            end
        end
    """)
    before = engine.call("build_export")
    history = engine.call("build_info")["historyDepth"]
    mods = asyncio.run(full_pool("Iron Ring", 80, "rare", []))["mods"]
    current = [cost.ExistingAffix(id=mods[0]["id"])]
    eligible = asyncio.run(full_pool("Iron Ring", 80, "rare", [current[0].model_dump()]))
    weights = {mod["id"]: 1 for mod in eligible["mods"]}
    target = eligible["mods"][0]["id"]
    weights[target] = 3
    steps = [_step(1, target_id=target)]
    result = _estimate(steps, affixes=current, weight_source="scenario", scenario_weights=weights)
    assert len(weights) > 20 and result["weightSource"] == "scenario"
    assert result["probability"] == pytest.approx(3 / (len(weights) + 2))
    assert result["expectedAttempts"] == pytest.approx((len(weights) + 2) / 3)
    if not eligible["nativeWeightUsable"]:
        assert _estimate(steps, affixes=current)["probability"] is None
    assert engine.call("build_export") == before
    assert engine.call("build_info")["historyDepth"] == history
