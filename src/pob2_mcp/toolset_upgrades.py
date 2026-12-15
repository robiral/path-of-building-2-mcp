"""Compare single-slot item replacements on the active build."""

import json
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, FiniteFloat

from .app import run, server, to_text
from .toolset_budget import Amount, Label, Purchase, check_budget


class Candidate(BaseModel):
    """Raw PoB item text and the supplied cost of acquiring that item."""

    model_config = ConfigDict(extra="forbid")
    raw: str
    purchase: Purchase


def _assess(row, baseline, floors):
    if "reason" in row:
        return row["reason"]
    values = row["values"]
    missing = [key for key in values if values[key] is None or baseline[key] is None]
    if missing:
        row["missing"] = missing
        return "missing_stats"
    row["deltas"] = {key: value - baseline[key] for key, value in values.items()}
    if row["budget"]["status"] not in ("within_budget", "unlimited"):
        return row["budget"]["status"]
    if any(values[key] < minimum for key, minimum in floors.items()):
        return "below_floor"
    return None


def _dominates(a, b, stats):
    return all(a[key] >= b[key] for key in stats) and any(a[key] > b[key] for key in stats)


@server.tool()
async def rank_upgrades(
    slot: Label,
    candidates: Annotated[list[Candidate], Field(min_length=1, max_length=100)],
    league: Label,
    currency: Label,
    cap: Amount | None = None,
    prior_purchases: list[Purchase] | None = None,
    damage_stat: Label = "TotalDPS",
    defence_stat: Label = "Life",
    floors: dict[Label, FiniteFloat] | None = None,
) -> str:
    """Compare raw PoB items independently in one active equipment slot without equipping.
    Use higher-is-better PoB output keys and absolute minimum floors. Each budget includes
    prior purchases. Choices maximize damage and defence among supplied feasible items.
    Check requirements, price and availability separately. Recalculate after each change.
    """
    floors = floors or {}
    objectives = (damage_stat, defence_stat)
    stats = list(dict.fromkeys((*objectives, *floors)))
    result = await run("upgrades_compare", slot=slot, items=[item.raw for item in candidates], stats=stats)
    baseline = result["baseline"]
    eligible, excluded = [], []
    for index, (candidate, row) in enumerate(zip(candidates, result["candidates"], strict=True)):
        basket = [*(prior_purchases or []), candidate.purchase]
        budget = await check_budget("capped" if cap is not None else "unlimited", basket, league, currency, cap)
        row.update(index=index, name=candidate.purchase.name, budget=json.loads(budget))
        reason = _assess(row, baseline, floors)
        if reason:
            row["reason"] = reason
            excluded.append(row)
        else:
            eligible.append(row)

    choices = []
    for row in eligible:
        values = row["values"]
        if all(baseline[k] >= v for k, v in floors.items()) and all(baseline[k] >= values[k] for k in objectives):
            row["reason"] = "no_improvement"
        elif any(_dominates(other["values"], values, objectives) for other in eligible):
            row["reason"] = "dominated"
        else:
            choices.append(row)
            continue
        excluded.append(row)
    return to_text({
        "slot": slot, "damage_stat": damage_stat, "defence_stat": defence_stat, "baseline": baseline,
        "choices": choices, "excluded": excluded,
        "scope": "Independent replacements among supplied items only. Do not add their deltas.",
    })
