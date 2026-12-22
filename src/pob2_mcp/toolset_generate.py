"""Construct linked PoB2 loadouts and check each share code in an isolated engine."""

import json
import math
from typing import Annotated, Literal

from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, ConfigDict, Field, FiniteFloat

from . import codes
from .app import engines, server, to_text
from .engine import PobEngine, PobError
from .synergy.build_package import apply_synergy_package, attach_stage_intelligence, build_synergy_plan
from .toolset_assembly import Edit, Floor, Level, Limit, Stage
from .toolset_budget import Amount, Label, Purchase, check_budget
from .toolset_market import lookup_price

_VALID_BUDGETS = {"league_start", "within_budget", "unlimited"}
_LEVELS = (12, 25, 38, 50, 60, 65, 90)
_TRIALS = (0, 0, 2, 4, 4, 6, 8)
_NAMES = (*(f"Act {i}" for i in range(1, 7)), "Endgame")
_QUEST_PASSIVES = ((1, 10, 2), (1, 12, 2), (2, 25, 2), (2, 28, 2), (3, 34, 2), (3, 44, 2),
                   (4, 51, 2), (4, 51, 2), (5, 61, 2), (5, 62, 2), (5, 64, 2), (6, 62, 2))
_ENDGAME_TIERS = (
    (7, "Early Maps", 75, 75, 4, {"FireResist": 75, "ColdResist": 75, "LightningResist": 75, "ChaosResist": 0}),
    (8, "Mid Maps", 82, 79, 5, {"FireResist": 75, "ColdResist": 75, "LightningResist": 75, "ChaosResist": 35}),
    (9, "T15 Pinnacle", 90, 82, 6, {"FireResist": 75, "ColdResist": 75, "LightningResist": 75, "ChaosResist": 75}),
    (10, "Chase", 95, 84, 6, {"FireResist": 75, "ColdResist": 75, "LightningResist": 75, "ChaosResist": 75}),
)


class Progression(Edit):
    """Override earned budgets and defensive floors for one stage (Endgame is 7; tiers 7-10 when enabled)."""

    stage: Stage
    points: int | None = Field(default=None, ge=0, le=123)
    ascendancy_points: int | None = Field(default=None, ge=0, le=8)
    incursion_limbs: bool = Field(
        default=False, strict=True, description="Confirm Incursion limb availability for this stage only."
    )
    floors: dict[Floor, FiniteFloat] | None = None


def _quest_points(stage, level):
    return sum(points for act, area_level, points in _QUEST_PASSIVES if act <= stage and level >= area_level)


def _plan_entries(target, endgame_tiers):
    if not endgame_tiers:
        entries = []
        for index, name in enumerate(_NAMES, 1):
            level = target if index == 7 else min(target, _LEVELS[index - 1])
            entries.append((index, name, level, None, None, None))
            if level == target:
                break
        return entries
    entries = []
    for index in range(1, 7):
        level = min(target, _LEVELS[index - 1])
        entries.append((index, f"Act {index}", level, level, 4 if index >= 4 else 3, None))
        if level == target:
            return entries
    tiers = []
    for tier in _ENDGAME_TIERS:
        if tier[0] == 10 and target < 95:
            continue
        tiers.append(tier)
        if target <= tier[2]:
            break
    for pos, (index, name, tier_level, ilvl, affixes, tier_floors) in enumerate(tiers):
        level = target if pos == len(tiers) - 1 else tier_level
        entries.append((index, name, level, min(level, ilvl), affixes, tier_floors))
    return entries


def _schedule(target_level, progression, floors, endgame_tiers=False, include_quest_points=False, quest=_quest_points):
    target = target_level or _LEVELS[-1]
    overrides = {row.stage: row for row in progression or []}
    if len(overrides) != len(progression or []):
        raise ToolError("Supply only one override per stage.")
    route = []
    for index, name, level, ilvl, affixes, tier_floors in _plan_entries(target, endgame_tiers):
        earned = max((t for threshold, t in zip(_LEVELS, _TRIALS) if level >= threshold), default=0)
        row = overrides.pop(index, Progression(stage=index))
        max_points = level - 1 + (quest(index, level) if include_quest_points else 0)
        points = max_points if row.points is None else row.points
        trials = earned if row.ascendancy_points is None else row.ascendancy_points
        if points > max_points or trials > earned:
            raise ToolError(f"{name} allows at most {max_points} passive and {earned} ascendancy points.")
        checks = dict(Life=10 * level, FireResist=0, ColdResist=0, LightningResist=0)
        if tier_floors:
            checks.update(tier_floors)
        checks.update(floors or {})
        checks.update(row.floors or {})
        entry = dict(stage=index, name=name, level=level, penalty=max(-60, 10 - 10 * index),
                     points=points, ascendancyPoints=trials, floors=checks, incursionLimbs=row.incursion_limbs)
        if endgame_tiers:
            entry.update(itemLevel=ilvl, maxAffixes=affixes, includeQuestPoints=include_quest_points)
        elif include_quest_points:
            entry["includeQuestPoints"] = True
        route.append(entry)
    if overrides:
        raise ToolError("Progression overrides must be within the requested route.")
    if endgame_tiers:
        for idx, entry in enumerate(route, 1):
            entry["expectedPenalties"] = {r["name"]: r["penalty"] for r in route[:idx]}
            entry["isEndgame"] = idx == len(route) and entry["stage"] >= 7
    return route


async def _quest_schedule(engine, target_level, progression, floors, endgame_tiers):
    levels = {row[0]: row[2] for row in _plan_entries(target_level or _LEVELS[-1], endgame_tiers)}
    try:
        earned = await engine.acall("quest_budget", levels=levels)
    except KeyError:  # WHY: only an engine stub lacks the handler and raises this; PobEngine raises PobError.
        return _schedule(target_level, progression, floors, endgame_tiers, True)
    return _schedule(target_level, progression, floors, endgame_tiers, True, lambda stage, _level: earned[str(stage)])


class Upgrade(BaseModel):
    """Optional replacement at one stage. Supply a dated purchase or request an exact-name market estimate."""

    model_config = ConfigDict(extra="forbid")
    stage: int = Field(ge=1, le=10)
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
            return offer.slot


async def _offers(engine, args, stage, basket, offers):
    locked = []
    for offer in offers:
        slot = await basket.consider(engine, args, stage, offer)
        if slot and slot not in locked:
            locked.append(slot)
    purchases = {item["slot"]: item for item in stage["equipment"]["items"] if item["slot"] in locked}
    stage.update(await engine.acall("generate_finish", **args, lockedSlots=locked))
    final = {item["slot"]: item for item in stage["equipment"]["items"]}
    for slot, item in purchases.items():
        if any(final.get(slot, {}).get(key) != item.get(key) for key in ("name", "affixes")):
            stage["failures"].append(f"Accepted offer changed in {slot}")
    for result in [stage.get("optimization"), *stage.get("optimizations", [])]:
        if result and result["slot"] in locked:
            result["replacedByOffer"] = True


def _gear(loadout):
    return {item["slot"]: (item["name"], item.get("mods")) for item in loadout["items"]}


def _groups_match(skills, stage):
    main = next((group for group in skills if group["main"]), None)
    if not main or not main.get("enabled", True):
        return False
    primary = stage["gems"]["groups"][0]
    if [g["name"] for g in main["gems"] if g["enabled"]] != [primary["skill"], *primary["supports"]]:
        return False
    secondary = [group for group in skills if not group["main"] and not group.get("source") and group["enabled"]]
    for buff in stage.get("reservationSearch", {}).get("selected", []):
        names = [buff["name"], *buff["supports"]]
        if not any([g["name"] for g in group["gems"] if g["enabled"]] == names
                   and group["gems"][0]["level"] == buff["gemLevel"] for group in secondary):
            return False
    for syn in stage.get("synergyPackage", {}).get("applied", []):
        names = [syn["skill"], *syn["supports"]]
        if not any([g["name"] for g in group["gems"] if g["enabled"]] == names
                   and group["gems"][0]["level"] == syn["gemLevel"] for group in secondary):
            return False
    return True


async def _verify(engine, args, stage):
    before = await engine.acall("catalog_loadout")
    export = await engine.acall("build_export")
    code = codes.encode(export["xml"])
    await engine.acall("build_load_xml", xml=codes.decode(code), name=export["name"])
    restored = await engine.acall("generate_measure", **args)
    combat = restored["combat"]
    loadout = await engine.acall("catalog_loadout")
    expected = {item["slot"]: item["name"] for item in stage["equipment"]["items"]}
    equipped = {item["slot"]: item["name"] for item in loadout["items"]}
    if expected != equipped or _gear(before) != _gear(loadout):
        stage["failures"].append("Equipped items changed on reload")
    nodes = {n["id"] for n in loadout["passives"]}
    if nodes != {n["id"] for n in before["passives"]} or any(n["id"] not in nodes for n in stage["passives"]["nodes"]):
        stage["failures"].append("Passives changed on reload")
    group = stage["gems"]["groups"][0]
    skill = args["skill"]
    fallback = skill.casefold() != group["skill"].casefold() and skill != group.get("variantId")
    stage.update(requestedSkill=skill, skillStatus="gated" if fallback else "requested")
    if fallback:
        stage["switchCondition"] = "Switch when the requested gem meets level, attribute and weapon requirements."
    if args.get("isEndgame", args["stage"] == 7) and fallback:
        stage["failures"].append("Requested skill unavailable at Endgame")
    if before["skills"] != loadout["skills"] or not _groups_match(loadout["skills"], stage):
        stage["failures"].append("Skill group changed on reload")
    sets = await engine.acall("loadout_list")
    penalties = {s["name"]: s.get("resistancePenalty") for s in sets["loadouts"]}
    expected_penalties = args.get("expectedPenalties") or {
        name: -10 * i for i, name in enumerate(_NAMES[:args["stage"]])
    }
    if penalties != expected_penalties:
        stage["failures"].append("Linked sets or penalty changed on reload")
    if any(stage[key] != restored[key] for key in ("level", "skill", "active", "points", "stats", "ascendancy")):
        stage["failures"].append("Build changed on reload")
    if not math.isclose(combat["sustainedDPS"], stage["combat"]["sustainedDPS"], abs_tol=0.01):
        stage["failures"].append("Sustained DPS changed on reload")
    stage["sharedLevel"] = sets.get("sharedLevel", restored["level"])
    if (restored["active"] != args["name"] or restored["level"] != args["level"]
            or sets.get("active", restored["active"]) != args["name"] or stage["sharedLevel"] != args["level"]):
        stage["failures"].append("Wrong loadout or level")
    stage["failures"] = sorted(set(stage["failures"] + restored["failures"] + combat.get("floorFailures", [])))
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
        for key in ("raw", "requirements", "seedAffixes"):
            item.pop(key, None)
    for result in stage.get("optimizations", []):
        for key in ("trials", "raw", "baseline", "measured"):
            result.pop(key, None)
    trials = stage.pop("trials")
    stage["search"] = dict(tested=len(trials), full=trials[0], unsupported=trials[-1],
                           cheapest=min(trials, key=lambda t: t.get("manaPerSecond", math.inf)))


async def _construct(engine, route, options, basket, upgrades, include_synergies=False, synergy_plan=None):
    stages, allocated = [], set()
    for checkpoint in route:
        args = {**options, **checkpoint}
        name = args["name"]
        offers = [offer for offer in upgrades or [] if offer.stage == args["stage"]]
        if offers:
            args["deferOptimization"] = True
        try:
            stage = await engine.acall("generate_stage", **args)
            if offers:
                await _offers(engine, args, stage, basket, offers)
            stage.update(name=name, floors=args["floors"], resistancePenalty=args["penalty"])
            primary = stage["gems"]["groups"][0]
            not_gated = (
                args["skill"].casefold() == primary["skill"].casefold()
                or args["skill"] == primary.get("variantId")
            )
            if include_synergies and not stage["failures"] and not_gated:
                await apply_synergy_package(
                    engine, args, stage, options["ascendancy"], options["skill"], args["level"], plan=synergy_plan
                )
            await _verify(engine, args, stage)
            await attach_stage_intelligence(engine, stage, options["ascendancy"], options["skill"])
            _compact(stage, allocated)
            stages.append(stage)
            if stage["failures"]:
                return stages, stage["failures"]
        except PobError as error:
            return stages, [f"{name}: {error}"]
    if stages[-1]["skillStatus"] == "gated":
        return stages, ["Requested skill unavailable at target level"]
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
    target_level: Level | None = None,
    include_utilities: bool = False,
    include_synergies: bool = False,
    progression: Annotated[list[Progression], Field(max_length=10)] | None = None,
    trial_limit: Limit = 24,
    finalist_limit: Annotated[int, Field(ge=1, le=5)] = 1,
    endgame_tiers: bool = False,
    include_quest_points: bool = False,
) -> str:
    """Generate Acts 1-6 and Endgame in isolation. Use an exact active gem name and ascendancy.
    Stop at target_level (default 90). Each code shares that level across its linked sets. Check status,
    skillStatus and failures. Progression overrides stage budgets and floors. Set include_utilities to equip
    recommended utilities, or include_synergies to socket verified combo enablers and Spirit buffs with
    rollback checks. Set endgame_tiers for Early/Mid/T15/Chase progression and include_quest_points
    for quest passive books. Trial and finalist limits apply per slot. Check sustained boss DPS separately
    from burst. Inspect supportSearch, reservationSearch, synergyPlan, blindSpots and spiritAudit for
    bounded trials, modeled uptime, Spirit/slot assumptions and exclusions. Trade needs league and currency.
    Optional upgrades use raw items with purchases from lookup_price or manual offers. Acquisition of
    modeled gear stays unknown.
    """
    if budget_mode != "league_start" and (not league or not currency):
        raise ToolError("Supply league and currency for trade.")
    route = None if include_quest_points else _schedule(target_level, progression, floors, endgame_tiers=endgame_tiers)
    options = dict(ascendancy=ascendancy, skill=skill, includeUtilities=include_utilities,
                   trialLimit=trial_limit, finalistLimit=finalist_limit, budgetMode=budget_mode)
    basket = Basket(budget_mode, league or "unspecified", currency or "unspecified", cap, prior_purchases)
    budget = await basket.check()
    stages, failures, synergy_plan = [], [], None
    if budget["status"] in _VALID_BUDGETS:
        engine = PobEngine(engines.get().pob_root)
        try:
            synergy_plan = await build_synergy_plan(ascendancy, skill, engine)
            route = route or await _quest_schedule(engine, target_level, progression, floors, endgame_tiers)
            stages, failures = await _construct(engine, route, options, basket, upgrades,
                                                include_synergies=include_synergies, synergy_plan=synergy_plan)
        finally:
            engine.shutdown()
        budget = await basket.check()
    if synergy_plan is None:
        synergy_plan = await build_synergy_plan(ascendancy, skill, None)
    if budget["status"] not in _VALID_BUDGETS:
        failures = [*failures, f"Purchase budget: {budget['status']}"]
        for stage in stages:
            stage.pop("code", None)
        status = "blocked"
    else:
        status = "complete" if not failures else "partial" if any(s["verified"] for s in stages) else "blocked"
    return to_text(dict(status=status, ascendancy=ascendancy, skill=skill, stages=stages, failures=failures,
                        synergyPlan=synergy_plan, budget=budget, upgrades=basket.decisions,
                        purchases=[p.model_dump(mode="json") for p in basket.purchases],
                        acquisition="unknown", fallback="Use vendor or dropped bases. Recheck floors and skill gates "
                        "after each substitution. Budget covers accepted and prior purchases only."))
