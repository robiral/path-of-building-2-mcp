"""Evaluate a required purchase basket from caller-supplied price evidence."""

from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from decimal import Decimal, localcontext
from typing import Annotated, Literal

from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, StringConstraints

from .app import server, to_text


def _validate_amount(value: object) -> object:
    if isinstance(value, bool) or isinstance(value, str) and not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value):
        raise ValueError("Use a nonnegative number or plain decimal string")
    return value


Amount = Annotated[Decimal, Field(ge=0, max_digits=40, decimal_places=18), BeforeValidator(_validate_amount)]
Label = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class Purchase(BaseModel):
    """One required purchase. Omit unavailable price or evidence fields to report an unknown."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    name: Label
    quantity: int = Field(strict=True, gt=0, le=10**12)
    unit_price: Amount | None = None
    league: str | None = None
    currency: str | None = None
    source: str | None = None
    observed_at: str | None = Field(default=None, description="ISO 8601 UTC timestamp, e.g. 2026-12-14T12:00:00Z")


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _unknown_reason(item: Purchase, league: str, currency: str, now: datetime) -> str | None:
    if item.unit_price is None:
        return "Missing unit price"
    if item.league != league or item.currency != currency:
        return "Missing or different league or currency"
    if not item.source:
        return "Missing source"
    stamp = item.observed_at or ""
    try:
        observed = datetime.fromisoformat(stamp.removesuffix("Z") + "+00:00" if stamp.endswith("Z") else stamp)
    except ValueError:
        return "Missing or invalid observation time"
    if observed.utcoffset() != timedelta(0):
        return "Observation must be in UTC"
    if not timedelta(0) <= now - observed <= timedelta(hours=24):
        return "Observation outside the past 24 hours"
    return None


@server.tool()
async def check_budget(
    mode: Literal["league_start", "capped", "unlimited"],
    purchases: Annotated[list[Purchase], Field(description="All required purchases, including repeat costs")],
    league: Label,
    currency: Label,
    cap: Amount | None = None,
) -> str:
    """Sum quantities at supplied unit prices in one league and currency. Use decimal strings for exact amounts.
    Only sourced UTC observations from the past 24 hours count. Capped mode requires a cap.
    Prices and availability are not independently verified. No market requests are made."""
    if (mode == "capped") != (cap is not None):
        raise ToolError("Capped mode requires a cap. Omit it for league_start and unlimited.")
    now = _now()
    unknowns = []
    subtotal = Decimal(0)
    with localcontext() as context:
        context.prec = 80
        for item in purchases:
            reason = _unknown_reason(item, league, currency, now)
            if reason:
                unknowns.append({"name": item.name, "reason": reason})
            else:
                assert item.unit_price is not None
                subtotal += item.quantity * item.unit_price

    status = mode
    caveat = "Confirm listing availability and price before buying."
    if cap is not None:
        status = "within_budget" if subtotal <= cap else "over_budget"
    elif mode == "league_start":
        caveat = "Keep a self-found fallback for every required purchase. Starter progress must not depend on trade."
    else:
        caveat = "Unlimited spending does not guarantee availability. Check that each item exists and is for sale."
    if unknowns and status != "over_budget":
        status = "unknown"
    return to_text({
        "mode": mode, "status": status, "league": league, "currency": currency,
        "cap": str(cap) if cap is not None else None, "known_subtotal": format(subtotal, "f"),
        "unknowns": unknowns, "caveat": caveat,
    })
