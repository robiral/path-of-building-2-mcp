"""Offline economy contract checks."""

import asyncio
import io
import json
from urllib.error import HTTPError

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp import market
from pob2_mcp.toolset_budget import Purchase, check_budget
from pob2_mcp.toolset_market import economy_leagues, lookup_price


def _call(tool, **kwargs):
    return json.loads(asyncio.run(tool(**kwargs)))


def test_market(monkeypatch):
    calls = []
    clock = [100]
    league = "New & Now"
    core = {"primary": "exalted", "items": [{"id": "exalted", "name": "Exalted Orb"}]}
    item = {"name": "Runeseeker's Call", "listingCount": 8, "primaryValue": 2.5}
    stash = {"core": core, "lines": [dict(item, variant="A"), dict(item, variant="B", primaryValue=4),
                                     dict(item, primaryValue=0), dict(item, name="Other")]}
    exchange = {"core": core, "items": [{"id": "divine", "name": "Divine Orb"}],
                "lines": [{"id": "divine", "primaryValue": 120, "volumePrimaryValue": 500}]}
    responses = [[{"id": league}, {"id": "Standard"}], stash, exchange, 304, 429]

    def open_mock(request, timeout):
        assert timeout == 10 and "github.com/robiral/path-of-building-2-mcp" in request.get_header("User-agent")
        calls.append(request.full_url)
        data = responses.pop(0)
        if isinstance(data, int):
            if data == 304:
                assert request.get_header("If-none-match") == '"v1"'
            raise HTTPError(request.full_url, data, "", {"Retry-After": "120"}, io.BytesIO())
        response = io.BytesIO(json.dumps(data).encode())
        response.headers = {"ETag": '"v1"', "Cache-Control": "public, max-age=300"}
        return response

    monkeypatch.setattr(market, "_cache", {})
    monkeypatch.setattr(market, "_retry_at", 0)
    monkeypatch.setattr(market._opener, "open", open_mock)
    monkeypatch.setattr(market, "time", type("Clock", (), {"monotonic": lambda: clock[0]}))
    current = _call(economy_leagues)
    assert current["current"] == league and current["source"] == market.ROOT + "leagues"
    assert current["observed_at"] and len(current["leagues"]) == 2
    result = _call(lookup_price, name="runeseeker's call", category="UniqueWeapons")
    assert calls[1] == market.ROOT + "stash/current/item/overview?league=New+%26+Now&type=UniqueWeapons"
    assert result["league"] == league and result["status"] == "estimated"
    assert [row["variant"] for row in result["quotes"]] == ["A", "B"]
    assert result["quotes"][0]["listingCount"] == 8
    purchase = Purchase(**result["quotes"][0]["purchase"])
    assert purchase.unit_price == 2.5 and purchase.source == calls[1] and purchase.name == item["name"]
    assert _call(check_budget, purchases=[purchase], mode="capped", league=league, currency="Exalted Orb",
                 cap=2.5)["status"] == "within_budget"
    unknown = _call(lookup_price, name="Missing", category="UniqueWeapons")
    assert unknown["quotes"] == [] and unknown["status"] == "manual"
    manual = _call(lookup_price, name="Custom bow", category="Rare")
    assert manual["trade_url"] == "https://www.pathofexile.com/trade2/search/poe2/New%20%26%20Now"
    assert manual["filters"]["name"] == "Custom bow" and not manual["quotes"]
    with pytest.raises(ToolError, match="Unknown"):
        _call(lookup_price, name="Divine Orb", category="Currency", league="wrong")
    currency = _call(lookup_price, name="Divine Orb", category="Currency", league="Standard")
    assert calls[2] == market.ROOT + "exchange/current/overview?league=Standard&type=Currency"
    assert currency["quotes"][0]["volumePrimaryValue"] == 500
    assert currency["quotes"][0]["purchase"]["unit_price"] == "120"
    clock[0] += 301
    assert _call(economy_leagues)["current"] == league
    limited = _call(lookup_price, name="Divine Orb", category="Currency")
    assert not limited["quotes"] and "429" in limited["reason"]
    clock[0] += 90
    assert "backoff" in _call(lookup_price, name="Other", category="Runes")["reason"]
    assert len(calls) == 5
