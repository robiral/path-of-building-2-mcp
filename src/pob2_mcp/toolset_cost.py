"""Conditional costs of ordered normal-affix draws with independent restarts."""

from __future__ import annotations

import json
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction
from typing import Annotated, Literal

from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, ConfigDict, Field, model_validator

from .app import server, to_text
from .toolset_budget import Amount, Label, Purchase, check_budget
from .toolset_market import lookup_price
from .toolset_pools import ExistingAffix, ItemLevel, Rarity, full_pool


class Material(Purchase):
    """Dated purchase or exact lookup_price request with category and quantity."""

    category: Label | None = None


class Draw(BaseModel):
    """One added affix, accepting an exact modifier or any tier in one group."""

    model_config = ConfigDict(extra="forbid")
    operation: Literal["add_affix"]
    target_id: Label | None = None
    target_group: Label | None = None
    materials: list[Material] = Field(min_length=1, max_length=20)

    @model_validator(mode="after")
    def _one_target(self):
        if (self.target_id is None) == (self.target_group is None):
            raise ValueError("Supply exactly one target_id or target_group")
        return self


async def _price(material, league):
    if not material.category:
        return material
    try:
        market = json.loads(await lookup_price(material.name, material.category, league))
    except ToolError:
        market = {"quotes": []}
    if len(market["quotes"]) != 1:
        return Purchase(name=material.name, quantity=material.quantity)
    return Purchase.model_validate({**market["quotes"][0]["purchase"], "quantity": material.quantity})


async def _basket(items, league, currency, cap):
    purchases = [await _price(item, league) if isinstance(item, Material) else item for item in items]
    result = json.loads(await check_budget("capped" if cap is not None else "unlimited",
                                           purchases, league, currency, cap))
    result["purchases"] = [item.model_dump(mode="json") for item in purchases]
    return result


def _weights(mods, source, scenario):
    if source == "scenario":
        return [scenario.get(mod["id"]) for mod in mods]
    key = "poe2dbWeight" if source == "poe2db" else "weight"
    return [mod.get(key) for mod in mods]


def _draw(pool, step, source, scenario, report):
    mods = pool["mods"]
    if not mods:
        return "No eligible affixes"
    if pool.get("source", "normal") != "normal" or pool.get("total", len(mods)) != len(mods):
        return "Unsupported or incomplete pool"
    if source == "native" and pool.get("nativeWeightUsable") is False:
        return "Native weights encode eligibility only"
    ids = {mod["id"] for mod in mods}
    if len(ids) != len(mods) or any(mod["kind"] not in ("prefix", "suffix") for mod in mods):
        return "Ambiguous or unsupported pool"
    if source == "scenario" and report["index"] == 1 and scenario.keys() - ids:
        return "Scenario contains IDs outside the initial pool"
    key, value = ("id", step.target_id) if step.target_id else ("group", step.target_group)
    targets = [mod for mod in mods if mod[key] == value]
    if not targets:
        return "Target is ineligible"
    if len({mod["kind"] for mod in targets}) != 1:
        return "Target group spans different affix kinds"
    weights = _weights(mods, source, scenario)
    missing = [mod["id"] for mod, w in zip(mods, weights)
               if type(w) not in (int, float) or not 1e-18 <= w <= 10**18]
    report.update(eligible=len(mods), targetIds=[mod["id"] for mod in targets], missingWeights=missing)
    if source == "poe2db" and pool.get("coverage", {}).get("complete") is False:
        return "Incomplete PoE2DB coverage"
    if missing:
        return "Incomplete or invalid weights on the selected scale"
    values = {mod["id"]: Fraction(str(w)) for mod, w in zip(mods, weights)}
    total = sum(values.values())
    hit = sum(values[key] for key in report["targetIds"])
    report.update(targetWeight=float(hit), totalWeight=float(total), probability=float(hit / total))
    return hit / total


def _number(value):
    return Decimal(value.numerator) / Decimal(value.denominator)


def _money(value):
    with localcontext() as context:
        context.prec = len(str(value.numerator)) + 40
        return format(_number(value), "f")


def _attempts(chance, confidence):
    target = Fraction(str(confidence))
    if chance >= target:
        return 1
    miss = 1 - chance
    with localcontext() as context:
        context.prec = 2 * len(str(chance.denominator)) + 40
        trials = _number(1 - target).ln() / _number(miss).ln()
        count = int(trials.to_integral_value(rounding=ROUND_CEILING))
    if count <= target.denominator.bit_length() and miss ** (count - 1) == 1 - target:
        return count - 1
    return count


def _costs(result, chance, reaches, cap):
    attempts = 1 / chance
    count = _attempts(chance, result["confidence"])
    result.update(probability=float(chance), expectedAttempts=float(attempts), confidenceAttempts=count)
    expected = reserve = Fraction(0)
    unknown = False
    for basket, uses, maximum in [
        (result["prior"], Fraction(1), 1),
        (result["restart"], attempts - 1, count - 1),
        *((step["basket"], reach * attempts, count) for step, reach in zip(result["steps"], reaches)),
    ]:
        basket["expectedUses"] = float(uses)
        cost = Fraction(basket["known_subtotal"])
        expected += cost * uses
        reserve += cost * maximum
        unknown |= bool(uses and basket["unknowns"])
    if unknown:
        result.update(reason="Unverified material or prior price", budget="unknown")
        return
    result.update(expectedCost=_money(expected), confidenceCostBound=_money(reserve),
                  budget="unlimited" if cap is None else "within_budget" if reserve <= cap else "over_budget")


@server.tool()
async def estimate_crafting_cost(
    base: Label,
    item_level: ItemLevel,
    rarity: Rarity,
    steps: Annotated[list[Draw], Field(min_length=1, max_length=6)],
    league: Label,
    currency: Label,
    restart_materials: Annotated[list[Material], Field(max_length=20)],
    affixes: list[ExistingAffix] | None = None,
    weight_source: Literal["native", "poe2db", "scenario"] = "native",
    scenario_weights: dict[Label, Annotated[int, Field(strict=True, gt=0, le=10**18)]] | None = None,
    prior_purchases: list[Purchase] | None = None,
    cap: Amount | None = None,
    confidence: Annotated[float, Field(gt=0, lt=1)] = 0.95,
) -> str:
    """Estimate ordered add_affix draws from all eligible prefixes and suffixes.
    Each step requires target_id or target_group and materials paid each time reached.
    Multi-tier groups are supported on the last draw only. Earlier steps need unique outcomes.
    Supply restart_materials to restore the initial item after each miss ([] assumes free reset).
    Supply one-time costs in prior_purchases. A material category requests lookup_price.
    Choose native, opt-in poe2db, or scenario with positive integer weights for every eligible ID.
    Budget compares cap to a conservative confidence bound including prior spending.
    """
    if (weight_source == "scenario") != (scenario_weights is not None):
        raise ToolError("Supply scenario_weights exactly when weight_source is scenario")
    current = [item.model_dump() for item in affixes or []]
    result = dict(base=base, itemLevel=item_level, rarity=rarity, affixes=current.copy(),
                  league=league, currency=currency,
                  weightSource=weight_source, confidence=confidence, steps=[], probability=None,
                  expectedCost=None, budget="unknown", cap=str(cap) if cap is not None else None,
                  assumptions=[
                      "Conditional model only. Actual game odds and availability are not guaranteed.",
                      "One weighted draw over all eligible normal mods. No forced prefix or suffix.",
                      "First miss ends the attempt. Restore the initial state and repeat independently.",
                      "Confidence bound funds every step on every attempt and all intervening resets.",
                  ])
    if weight_source == "scenario":
        result["assumptions"].append("Hypothetical caller-supplied weights only.")
    chance = Fraction(1)
    reaches = []
    for index, step in enumerate(steps, 1):
        pool = await full_pool(base, item_level, rarity, current.copy(), weight_source == "poe2db")
        report = dict(index=index, **step.model_dump(exclude={"materials"}, exclude_none=True))
        if "coverage" in pool:
            report["coverage"] = pool["coverage"]
        result["steps"].append(report)
        probability = _draw(pool, step, weight_source, scenario_weights, report)
        if isinstance(probability, str):
            result.update(reason=probability)
            return to_text(result)
        if index < len(steps) and len(report["targetIds"]) > 1:
            result.update(reason="Specify an exact target_id before subsequent draws")
            return to_text(result)
        reaches.append(chance)
        chance *= probability
        current.append(dict(id=report["targetIds"][0], roll=0.5))
    result["prior"] = await _basket(prior_purchases or [], league, currency, cap)
    result["restart"] = await _basket(restart_materials, league, currency, cap)
    for report, step in zip(result["steps"], steps):
        report["basket"] = await _basket(step.materials, league, currency, cap)
    _costs(result, chance, reaches, cap)
    return to_text(result)
