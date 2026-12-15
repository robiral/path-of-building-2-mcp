"""Basket checks through the MCP tool registry with a fixed observation window."""

import asyncio
import json
from datetime import datetime, timezone

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp import toolset_budget
from pob2_mcp.app import server

NOW = datetime(2026, 12, 14, 12, tzinfo=timezone.utc)
MARKET = {"league": "Standard", "currency": "Exalted Orb"}
QUOTE = {
    **MARKET, "name": "Boots", "quantity": 1, "unit_price": "0.10",
    "source": "Manual trade listing 123", "observed_at": "2026-12-13T12:00:00Z",
}


@pytest.fixture(autouse=True)
def fixed_clock(monkeypatch):
    monkeypatch.setattr(toolset_budget, "_now", lambda: NOW)


def _check(purchases, mode="capped", cap="0.30"):
    args = dict(MARKET, mode=mode, purchases=purchases, cap=cap)
    result = asyncio.run(server.call_tool("check_budget", args))
    return json.loads(result.content[0].text)


def test_cap():
    basket = [QUOTE, dict(QUOTE, name="Ring", quantity=2, unit_price=0.1, observed_at=NOW.isoformat())]
    exact = _check(basket)
    assert exact["status"] == "within_budget"
    assert exact["known_subtotal"] == "0.30"
    assert exact["unknowns"] == []
    assert _check(basket, cap="0.29")["status"] == "over_budget"
    assert _check([dict(QUOTE, unit_price=0)], cap=0)["status"] == "within_budget"
    for mode, warning in [("league_start", "self-found fallback"), ("unlimited", "availability")]:
        assert warning in _check(basket, mode, None)["caveat"]
    for field, bad in [
        ("quantity", 0), ("quantity", True), ("quantity", 1.5), ("unit_price", False),
        ("unit_price", -1), ("unit_price", "NaN"), ("unit_price", "1_0"), ("unit_price", "Infinity"),
    ]:
        with pytest.raises(ToolError):
            _check([dict(QUOTE, **{field: bad})])
    for cap in (None, -1, True, "NaN", "1 orb"):
        with pytest.raises(ToolError):
            _check(basket, cap=cap)


def test_stale():
    for evidence in [
        {"observed_at": "2026-12-13T11:59:59Z"}, {"observed_at": "2026-12-14T12:00:01Z"},
        {"observed_at": "2026-12-14T10:00:00"}, {"observed_at": "yesterday"}, {"observed_at": None},
        {"source": " "}, {"currency": "Divine Orb"}, {"league": "Hardcore"}, {"unit_price": None}, {},
    ]:
        item = dict(QUOTE, name="Ring", **evidence) if evidence else {"name": "Ring", "quantity": 2}
        result = _check([QUOTE, item])
        assert result["status"] == "unknown"
        assert result["known_subtotal"] == "0.10"
        assert [entry["name"] for entry in result["unknowns"]] == ["Ring"]
