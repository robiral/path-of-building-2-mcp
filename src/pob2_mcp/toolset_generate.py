"""Construct linked PoB2 loadouts and check each share code in an isolated engine."""

import json
import math
from typing import Annotated, Literal

from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, ConfigDict, Field, FiniteFloat

from . import codes
from .app import engines, server, to_text
from .engine import PobEngine, PobError
from .toolset_assembly import Floor
from .toolset_budget import Amount, Label, Purchase, check_budget
from .toolset_market import lookup_price

_VALID_BUDGETS = {"league_start", "within_budget", "unlimited"}
_LEVELS = (12, 25, 38, 50, 60, 65, 90)
_TRIALS = (0, 0, 2, 4, 4, 6, 8)


class Upgrade(BaseModel):
    """Optional replacement at one stage. Supply a dated purchase or request an exact-name market estimate."""

    model_config = ConfigDict(extra="forbid")
    stage: int = Field(ge=1, le=7)
    slot: Label
    raw: Label
    purchase: Purchase
    category: Label | None = None


async def _quote(offer, league):
    if not offer.category:
        return offer.purchase
    try:
        market = json.loads(await lookup_price(offer.purchase.name, offer.category, league))
    except ToolError:
        return None
    if len(market["quotes"]) != 1:
        return None
    return Purchase.model_validate(market["quotes"][0]["purchase"])


async def _try_item(engine, args, stage, offer, purchase):
    saved = await engine.acall("build_export")
    try:
        change = await engine.acall("generate_upgrade", **args, item=dict(slot=offer.slot, raw=offer.raw))
    except PobError as error:
        reason = str(error)
    else:
        item = change.pop("item")
        name = item["name"].casefold()
        if purchase.name.casefold() not in {name, name.removesuffix(", " + item["base"].casefold())}:
            reason = "price_name_mismatch"
        elif offer.category and item["rarity"] != "UNIQUE":
            reason = "manual_quote_required"
        elif change["failures"]:
            reason = ", ".join(change["failures"])
        elif change["combat"]["sustainedDPS"] <= stage["combat"]["sustainedDPS"] and not stage["failures"]:
            reason = "no_sustained_gain"
        else:
            items = stage["equipment"]["items"]
            optimization = stage.get("optimization")
            if optimization and optimization["slot"] == item["slot"]:
                optimization["replacedByOffer"] = True
            items[:] = [row for row in items if row["slot"] != item["slot"]] + [item]
            stage.update(change)
            return "accepted"
    await engine.acall("build_load_xml", **saved)
    return reason


class Basket:
    def __init__(self, mode, league, currency, cap, prior):
        self.options = dict(mode=mode, league=league, currency=currency, cap=cap)
        self.purchases = list(prior or [])
        self.decisions = []

    async def check(self, *extra):
        return json.loads(await check_budget(purchases=[*self.purchases, *extra], **self.options))

    async def consider(self, engine, args, stage, offer):
        decision = dict(stage=offer.stage, slot=offer.slot, name=offer.purchase.name, reason="league_start")
        self.decisions.append(decision)
        if self.options["mode"] == "league_start":
            return
        purchase = await _quote(offer, self.options["league"])
        if purchase is None:
            decision.update(reason="unknown")
            return
        budget = await self.check(purchase)
        decision.update(budget=budget, reason=budget["status"])
        if budget["status"] not in ("within_budget", "unlimited"):
            return
        decision["reason"] = await _try_item(engine, args, stage, offer, purchase)
        if decision["reason"] == "accepted":
            self.purchases.append(purchase)


async def _verify(engine, args, stage):
    export = await engine.acall("build_export")
    code = codes.encode(export["xml"])
    await engine.acall("build_load_xml", xml=codes.decode(code), name=export["name"])
    restored = await engine.acall("generate_measure", **args)
    combat = restored["combat"]
    loadout = await engine.acall("catalog_loadout")
    expected = {item["slot"]: item["name"] for item in stage["equipment"]["items"]}
    equipped = {item["slot"]: item["name"] for item in loadout["items"]}
    if expected != equipped:
        stage["failures"].append("Equipped items changed on reload")
    nodes = {n["id"] for n in loadout["passives"]}
    if any(n["id"] not in nodes for n in stage["passives"]["nodes"]):
        stage["failures"].append("Passives changed on reload")
    group = stage["gems"]["groups"][0]
    skill = args["skill"]
    if args["stage"] == 7 and skill.casefold() != group["skill"].casefold() and skill != group.get("variantId"):
        stage["failures"].append("Requested skill unavailable at Endgame")
    main = next((g for g in loadout["skills"] if g["main"]), None)
    if not main or [g["name"] for g in main["gems"] if g["enabled"]] != [group["skill"], *group["supports"]]:
        stage["failures"].append("Skill group changed on reload")
    sets = await engine.acall("loadout_list")
    penalties = {s["name"]: s.get("resistancePenalty") for s in sets["loadouts"]}
    if penalties.get(args["name"]) != args["penalty"] or len(penalties) != args["stage"]:
        stage["failures"].append("Linked sets or penalty changed on reload")
    if any(stage[key] != restored[key] for key in ("level", "skill", "active", "points", "stats", "ascendancy")):
        stage["failures"].append("Build changed on reload")
    if not math.isclose(combat["sustainedDPS"], stage["combat"]["sustainedDPS"], abs_tol=0.01):
        stage["failures"].append("Sustained DPS changed on reload")
    if restored["active"] != args["name"] or restored["level"] != args["level"]:
        stage["failures"].append("Wrong loadout or level")
    stage["failures"] = sorted(set(stage["failures"] + restored["failures"]))
    sustain = combat["states"][0]["sustain"]
    pace = "unverified" if sustain.get("unknown") else "continuous" if sustain["sustainable"] else "paced"
    stage.update(verified=not stage["failures"], combat=combat, pace=pace)
    if stage["verified"]:
        stage["code"] = code


def _compact(stage, allocated):
    passives = stage["passives"]
    nodes = passives.pop("nodes")
    passives["added"] = [dict(id=n["id"], name=n["name"]) for n in nodes if n["id"] not in allocated]
    allocated.update(n["id"] for n in nodes)
    for item in stage["equipment"]["items"]:
        item.pop("raw")
        item.pop("requirements")
    trials = stage.pop("trials")
    stage["search"] = dict(tested=len(trials), full=trials[0], unsupported=trials[-1],
                           cheapest=min(trials, key=lambda t: t.get("manaPerSecond", math.inf)))


async def _construct(engine, ascendancy, skill, floors, basket, upgrades):
    stages, allocated = [], set()
    for index, level in enumerate(_LEVELS, 1):
        name = "Endgame" if index == 7 else f"Act {index}"
        checks = dict(Life=10 * level, FireResist=0, ColdResist=0, LightningResist=0)
        checks.update(floors or {})
        args = dict(ascendancy=ascendancy, skill=skill, stage=index, name=name, level=level,
                    penalty=10 - 10 * index, points=level - 1, ascendancyPoints=_TRIALS[index - 1], floors=checks)
        try:
            stage = await engine.acall("generate_stage", **args)
            stage.update(name=name, floors=checks, resistancePenalty=args["penalty"])
            for offer in upgrades or []:
                if offer.stage == index:
                    await basket.consider(engine, args, stage, offer)
            await _verify(engine, args, stage)
            _compact(stage, allocated)
            stages.append(stage)
            if stage["failures"]:
                return stages, stage["failures"]
        except PobError as error:
            return stages, [f"{name}: {error}"]
    return stages, []


@server.tool()
async def generate_build(
    ascendancy: Label,
    skill: Label,
    budget_mode: Literal["league_start", "capped", "unlimited"] = "league_start",
    league: Label | None = None,
    cap: Amount | None = None,
    currency: Label | None = None,
    floors: dict[Floor, FiniteFloat] | None = None,
    upgrades: Annotated[list[Upgrade], Field(max_length=10)] | None = None,
    prior_purchases: list[Purchase] | None = None,
) -> str:
    """Generate Acts 1-6 and Endgame in isolation. Use an exact active gem name and ascendancy.
    Each code restores that stage's level. Endgame contains all linked sets. Check status and failures.
    Endgame searches Ring 2 normal affixes before trade and rechecks supports and sustained boss DPS
    against defence floors. Burst is separate. Trade needs league and currency. Optional upgrades use raw
    items with purchases from lookup_price or manual offers. Acquisition of modeled gear stays unknown.
    """
    if budget_mode != "league_start" and (not league or not currency):
        raise ToolError("Supply league and currency for trade.")
    basket = Basket(budget_mode, league or "unspecified", currency or "unspecified", cap, prior_purchases)
    budget = await basket.check()
    stages, failures = [], []
    if budget["status"] in _VALID_BUDGETS:
        engine = PobEngine(engines.get().pob_root)
        try:
            stages, failures = await _construct(engine, ascendancy, skill, floors, basket, upgrades)
        finally:
            engine.shutdown()
        budget = await basket.check()
    if budget["status"] not in _VALID_BUDGETS:
        failures = [*failures, f"Purchase budget: {budget['status']}"]
        for stage in stages:
            stage.pop("code", None)
        status = "blocked"
    else:
        status = "complete" if not failures else "partial" if any(s["verified"] for s in stages) else "blocked"
    return to_text(dict(status=status, ascendancy=ascendancy, skill=skill, stages=stages, failures=failures,
                        budget=budget, upgrades=basket.decisions,
                        purchases=[p.model_dump(mode="json") for p in basket.purchases],
                        acquisition="unknown", fallback="Use vendor or dropped bases. Recheck floors and skill gates "
                        "after each substitution. Budget covers accepted and prior purchases only."))
