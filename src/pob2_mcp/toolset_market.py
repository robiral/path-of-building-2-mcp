"""League discovery and indicative market prices for budget checks."""

import asyncio
import math
from urllib.parse import quote

from mcp.server.mcpserver.exceptions import ToolError
from pydantic import ValidationError

from . import market
from .app import server, to_text
from .net import NetError
from .toolset_budget import Label, Purchase


async def _discover():
    try:
        return await asyncio.to_thread(market.leagues)
    except NetError as error:
        raise ToolError(str(error)) from error


@server.tool()
async def economy_leagues() -> str:
    """Get the current PoE2 challenge league ID and available league IDs and names from poe.ninja."""
    return to_text(await _discover())


def _metadata(data):
    core = data.get("core")
    if not isinstance(core, dict):
        return None, {}
    names = {}
    for group in (core, data):
        items = group.get("items")
        if isinstance(items, list):
            for item in items:
                if isinstance(item, dict) and isinstance(item.get("name"), str) and isinstance(item.get("id"), str):
                    names[item["id"]] = item["name"]
    primary = core.get("primary")
    return names.get(primary) if isinstance(primary, str) else None, names


def _quotes(snapshot, name, league):
    data = snapshot.data
    if not isinstance(data, dict) or not isinstance(data.get("lines"), list):
        return []
    currency, names = _metadata(data)
    if not currency or not currency.strip():
        return []
    quotes = []
    for line in data["lines"]:
        if not isinstance(line, dict):
            continue
        label = line.get("name") or names.get(str(line.get("id")))
        if not isinstance(label, str) or label.casefold() != name.casefold():
            continue
        price = line.get("primaryValue")
        if type(price) not in (int, float) or not 0 < price < math.inf:
            continue
        try:
            purchase = Purchase(name=label, quantity=1, unit_price=price, league=league, currency=currency,
                                source=snapshot.source, observed_at=snapshot.observed_at)
        except ValidationError:
            continue
        fields = ("variant", "baseType", "corrupted", "listingCount", "volumePrimaryValue", "maxVolumeCurrency")
        quotes.append({**{key: line[key] for key in fields if key in line}, "purchase": purchase.model_dump(mode="json")})
    return quotes


@server.tool()
async def lookup_price(name: Label, category: Label, league: Label | None = None) -> str:
    """Look up an exact PoE2 name in a poe.ninja category such as UniqueWeapons, UniqueArmours or Currency.
    Defaults to the current challenge league. Each quote includes a check_budget purchase for one unit.
    Observation time records retrieval or revalidation. Estimates can lag trades. Verify rolls and supply manually.
    """
    discovery = await _discover()
    if league is None:
        league = discovery["current"]
    if league not in {row["id"] for row in discovery["leagues"]}:
        raise ToolError("Unknown PoE2 league ID. Choose an ID from economy_leagues.")
    result = dict(status="manual", league=league, quotes=[], filters=dict(name=name, category=category),
                  trade_url="https://www.pathofexile.com/trade2/search/poe2/" + quote(league, safe=""))
    if category not in market.STASH | market.EXCHANGE:
        return to_text({**result, "reason": "Check base, modifiers, rolls and price on trade."})
    try:
        snapshot = await asyncio.to_thread(market.overview, league, category)
    except NetError as error:
        return to_text({**result, "reason": str(error)})
    quotes = _quotes(snapshot, name, league)
    result.update(source=snapshot.source, observed_at=snapshot.observed_at, quotes=quotes)
    if quotes:
        result.update(status="estimated", currency=quotes[0]["purchase"]["currency"])
    else:
        result.update(reason="No matching price with a known currency. Check trade manually.")
    return to_text(result)
