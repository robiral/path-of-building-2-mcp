"""Read-only planning for new routes and scoped upgrades."""

import asyncio
from typing import Literal

from mcp.server.mcpserver.exceptions import ToolError

from . import knowledge
from .app import engines, run, server, to_text
from .engine import PobError
from .synergy.consistency import analyze_build_mechanics
from .synergy.graph import query_synergies
from .toolset_budget import Amount

_ROTATION_COVERAGE = {
    "complete": False,
    "nextTool": "rotation_report",
    "reasons": [
        "No encounter timeline yet. Confirm duration, active group IDs, weapon sets and action and hit timings.",
        "Check resource costs, available mana and recovery. Include swaps and downtime.",
        "Use non-overlapping config windows for joint uptime of buffs and enemy states. Ask for missing timings.",
    ],
}

_FOCUS = {
    "minion": "Check Spirit per summon, revival time and command availability. Compare minion damage and survival.",
    "grenade": "Time the fuse against moving targets. Compare the delay and reload cycle with the boss damage window.",
    "slam": "Compare immediate hits with delayed damage. Count only aftershocks that land before enemies move.",
    "bow": "Check accuracy and attack cost. Compare pack coverage with hits on a single moving boss.",
    "spell": "Compare cast time and mana per second. Separate hit damage from sustained debuff uptime.",
    "attack": "Check weapon requirements and accuracy. Compare damage per hit with sustainable attack speed.",
    "projectile": "Measure pack coverage separately from single-target hits. Verify overlap before counting it.",
    "chaos": "Separate chaos hits from damage over time. Check duration and refresh timing on mobile targets.",
    "fire": "Separate fire hits from ignite. Verify ailment chance and uptime before counting sustained damage.",
    "lightning": "Compare lightning hit damage and shock uptime separately against the same enemy.",
    "cold": "Compare cold hit damage and freeze buildup separately against the same enemy.",
    "physical": "Check conversion before scaling physical damage. Separate hits from bleed.",
    "melee": "Check reach and recovery after each swing. Compare time in range with time spent dodging.",
    "poison": "Check poison chance and stack limits. Compare ramp time with the actual boss damage window.",
    "bleed": "Check bleed chance and the physical hit that inflicts it. Compare duration with time between hits.",
}


async def _class_for(ascendancy):
    for hero in (await run("build_list_classes"))["classes"]:
        for name in hero["ascendancies"]:
            if name.casefold() == ascendancy.casefold():
                return hero["name"], name
    return None, None


async def _skills(archetype):
    matches = await run("catalog_skills", query=archetype, limit=5)
    terms = archetype.casefold().replace("-", " ").split()
    tags = [key for key in _FOCUS if key in terms or key + "s" in terms]
    exact = next((s for s in matches["skills"] if s["name"].casefold() == archetype.casefold()), None)
    if exact:
        tags.extend(exact["tags"])
        if exact["weaponRequirements"] == "Bow":
            tags.append("bow")
    starter_tag = next((key for key in _FOCUS if key in tags), None)
    if starter_tag == "bow":
        starter_tag = "attack"
    if starter_tag and not matches["skills"]:
        matches = await run("catalog_skills", tag=starter_tag, limit=5)
    focus = [text for key, text in _FOCUS.items() if key in tags]
    if not exact:
        focus.insert(0, "Treat search results as candidates. Confirm the damage part and all requested tags before choosing.")
    if not focus:
        focus.append("Check the selected skill's timing, equipment and costs before adding supports.")
    return matches, focus, starter_tag, exact, set(tags)


def _gear(weapon, tags):
    if "minion" in tags:
        return "Check sceptre Spirit and minion levels against reservation and command costs"
    if weapon or "attack" in tags:
        return f"Compare {weapon or 'compatible weapon'} bases for usable damage and speed, then check accuracy on rings"
    if "spell" in tags:
        return "Compare wand spell levels and cast speed against mana sustain on rings"
    return "Check the skill source and required equipment before replacing the main hand"


async def _starters(weapon, shared):
    starters = (await run("catalog_skills", maxTier=1, limit=100))["skills"]
    if weapon:
        candidates = [s for s in starters if s["weaponRequirements"] == weapon]
    else:
        candidates = [s for s in starters if shared.intersection(s["tags"])]

    def affinity(skill):
        overlap = shared.intersection(skill["tags"])
        return len(overlap & {"minion", "spell", "attack", "grenade", "slam"}), len(overlap)

    return sorted(candidates, key=affinity, reverse=True)[:2]


async def _trials(ascendancy, terms):
    nodes = (await run("catalog_nodes", ascendancy=ascendancy))["nodes"]
    notables = [n for n in nodes if n["type"] == "Notable" and n["stats"]]

    def relevance(node):
        text = " ".join(node["stats"]).lower()
        return sum(term in text for term in terms)

    return sorted(notables, key=relevance, reverse=True)[:2]


async def _route(ascendancy, archetype, exact, tags, mode, focus):
    weapon = exact["weaponRequirements"] if exact else ("Bow" if "bow" in tags else None)
    shared = tags - {"grants_active_skill", "repeatable", "strength", "intelligence", "dexterity"}
    options = await _starters(weapon, shared)
    starter = " or ".join(s["name"] for s in options) or "an available basic skill"
    fallback = next((s["name"] for s in options if s != exact), "your current working setup")
    trials = await _trials(ascendancy, shared | {resource.lower() for resource in (exact and exact["costs"] or {})})
    choices = " or ".join(n["name"] for n in trials) or "available nodes"
    gate = f"Confirm the exact {archetype} variant and acquisition"
    if exact:
        gate = (f"{archetype} (tier {exact['tier'] or 'unknown'}, gem level {exact['gemLevel']}, "
                f"required level {exact['levelRequirement'] or 'unknown'}). Verify access and attributes")
        if exact["castTime"]:
            gate += f" and a safe window for the base {exact['castTime']}s cast"
        if exact["costs"]:
            gate += ". Check base costs of " + ", ".join(f"{v} {k}" for k, v in exact["costs"].items())
    budget = {
        "league_start": "Use drops and vendors. Keep trade dependencies optional.",
        "capped": "Require check_budget within_budget including prior purchases and all switch costs.",
        "unlimited": "Verify supply and exact rolls before switching.",
    }[mode]
    actions = [
        f"Try {starter} if obtainable. Check boots for movement speed and replace weak flasks.",
        f"{_gear(weapon, tags)}. Repair the lowest elemental resistance on a ring.",
        f"With earned {ascendancy} points, compare {choices}. Check paths and actual uptime before allocating.",
        f"Rehearse {archetype} on a desktop copy. {focus[0]} Drop the last support if sustain fails.",
        f"Time {archetype} against {fallback} on the same boss if available. Keep the safer setup if recovery stalls.",
        "Check body armour and belt for Life or appropriate defences. Cover the next penalty before spending on damage.",
        f"Reach displayed elemental caps and test large hits. Rank one slot at a time for {archetype} with defensive floors.",
    ]
    stages = [{"stage": f"Act {i + 1}" if i < 6 else "Endgame", "resistance_penalty": -10 * i, "action": action}
              for i, action in enumerate(actions)]
    backup = fallback if exact in options else starter
    return dict(stages=stages, starters=options, trial_candidates=trials, budget_gate=budget,
                switch=f"{gate}. Test equipment, costs and survival at every stage. Until ready keep {backup}.")


def _steps(current, goal, scope, focus):
    if current:
        start = [
            f"Target {goal}. Stay within the agreed scope ({scope}). Keep all other choices fixed and ask before expanding scope.",
            "Record defence floors and main skill. Compare sustained boss DPS after floors pass. Report burst separately.",
            "Reject a swap that breaks requirements, defences or the budget. Keep the original setup as fallback.",
        ]
    else:
        start = [
            "Act 1: pick a tier 1 skill you can actually obtain and equip. Use a basic attack or available gem until then.",
            "Acts 2-3: switch only with the required weapon, attributes and sustainable costs. Keep the old setup ready.",
            "Acts 4-6: check actual trial points and connecting passives. Repair resistances at each penalty change.",
            "Endgame: check caps, recovery and survival against large hits before comparing damage per point or purchase.",
        ]
    return [*start, *focus, "Compare pack and boss times with identical settings. Record movement and resource stalls."]


@server.tool()
async def build_advice(
    intent: Literal["create", "improve"],
    ascendancy: str | None = None,
    archetype: str | None = None,
    goal: str | None = None,
    scope: str | None = None,
    budget_mode: Literal["league_start", "capped", "unlimited"] = "league_start",
    cap: Amount | None = None,
    currency: str | None = None,
    league: str | None = None,
) -> str:
    """Plan without changing the build. Create needs ascendancy and damage archetype or skill.
    Improve reads the active build and needs a goal and allowed scope, including custom limits
    such as 'quiver only'. For discover_league retry with economy_leagues.current or a supplied ID.
    Ask only returned questions, wait for answers and call again before advising.
    """
    current = await run("build_info") if intent == "improve" else None
    goal, scope = (goal or "").strip(), (scope or "").strip()
    league, currency = (league or "").strip(), (currency or "").strip()
    ascendancy, archetype = (ascendancy or "").strip(), (archetype or "").strip()
    questions = []
    if current:
        class_name = current["className"]
        ascendancy = current.get("ascendancy")
        archetype = archetype or current.get("mainSkill")
        if not goal:
            questions.append("What should improve, for example boss damage, survival or clear speed?")
        if not scope or scope.casefold() == "custom":
            questions.append("What may change: gear, passives, skills, everything or a custom restriction?")
    else:
        class_name, ascendancy = await _class_for(ascendancy)
        if not ascendancy:
            questions.append("Which ascendancy from list_classes should the route use?")
        if not archetype:
            questions.append("Which damage archetype or main skill do you want?")
    if budget_mode == "capped":
        if cap is None:
            questions.append("What is the total spending cap?")
        if not currency:
            questions.append("Which currency is the cap in?")
        if not league and questions:
            questions.append("Which league should prices come from, or use the current challenge league?")
    elif cap is not None:
        questions.append("Use capped mode with this cap, or omit the cap?")
    if questions:
        return to_text({"status": "clarify", "questions": questions, "current": current})

    if budget_mode == "capped" and not league:
        return to_text({"status": "discover_league", "next_calls": [{"tool": "economy_leagues", "args": {}}],
                        "retry": "Pass current as league to build_advice. If offline ask for league and dated quotes."})
    skills, focus, starter_tag, exact, tags = await _skills(archetype or "")
    evidence = {"skills": skills}
    calls = []
    syn_skill = exact["name"] if exact else (archetype or None)
    syn_asc = ascendancy if ascendancy and ascendancy != "None" else None
    engine = engines.get()
    try:
        evidence["synergies"] = await asyncio.to_thread(
            query_synergies,
            engine.call,
            skill=syn_skill,
            ascendancy=syn_asc,
            tag=starter_tag,
            include_active_build=bool(current),
        )
    except PobError as exc:
        raise ToolError(str(exc)) from exc
    if current:
        evidence["loadout"] = await run("catalog_loadout")
        evidence["mechanicAudit"] = analyze_build_mechanics(await run("audit_mechanics"))
        calls.append({"tool": "combat_report", "args": {"enemy": "boss"}})
        calls.append({"tool": "audit_spirit_and_slots", "args": {}})
        calls.append({"tool": "audit_mechanics", "args": {}})
        calls.append({"tool": "suggest_weapon_swap", "args": {}})
    else:
        evidence["route"] = await _route(ascendancy, archetype, exact, tags, budget_mode, focus)
        calls.append({"tool": "search_skills", "args": {"max_tier": 1, "tag": starter_tag}})
    syn_args = {k: v for k, v in (("skill", syn_skill), ("ascendancy", syn_asc)) if v}
    calls.append({"tool": "find_synergies", "args": syn_args})
    if ascendancy and ascendancy != "None":
        calls.append({"tool": "ascendancy_nodes", "args": {"ascendancy": ascendancy}})
    guides = {topic: knowledge.read(topic) for topic in ("combat", "economy", "synergies")}
    if not current:
        guides["stages"] = knowledge.read("stages")
    if not current and ascendancy == "Deadeye" and archetype.casefold() == "lightning arrow":
        guides["progression"] = knowledge.read("progression")
        calls.append({"tool": "search_skills", "args": {"query": "Lightning Rod", "max_tier": 1}})
    return to_text({
        "status": "ready", "intent": intent, "className": class_name, "ascendancy": ascendancy,
        "rotationCoverage": _ROTATION_COVERAGE,
        "archetype": archetype, "goal": goal, "scope": scope, "current": current,
        "budget": {"mode": budget_mode, "cap": str(cap) if cap is not None else None,
                   "league": league or None, "currency": currency or None},
        "evidence": evidence, "steps": _steps(current, goal, scope, focus), "next_calls": calls,
        "guides": guides,
        "proposal": "Give a change within scope, supporting stat or node text, expected gain, trade-offs, "
                    "requirements, complete cost via check_budget, fallback and a verification step. "
                    "Use only matching guide examples. Ask before making changes.",
    })
