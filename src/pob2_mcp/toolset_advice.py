"""Read-only planning for new routes and scoped upgrades."""

from typing import Literal

from . import knowledge
from .app import run, server, to_text
from .toolset_budget import Amount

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
    return matches, focus, starter_tag


def _steps(current, goal, scope, focus):
    if current:
        start = [
            f"Target {goal}. Stay within the agreed scope ({scope}). Keep all other choices fixed and ask before expanding scope.",
            "Record current warnings, resistances and main skill. Compare one candidate in a desktop PoB copy.",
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
    such as 'quiver only'. Capped plans need a total cap, currency and league.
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
        if not league:
            questions.append("Which league should prices come from?")
    elif cap is not None:
        questions.append("Use capped mode with this cap, or omit the cap?")
    if questions:
        return to_text({"status": "clarify", "questions": questions, "current": current})

    skills, focus, starter_tag = await _skills(archetype or "")
    evidence = {"skills": skills}
    calls = []
    if current:
        evidence["loadout"] = await run("catalog_loadout")
        calls.append({"tool": "get_stats", "args": {"stats": ["Life", "FireResist", "ColdResist", "LightningResist", "TotalDPS"]}})
    else:
        calls.append({"tool": "search_skills", "args": {"max_tier": 1, "tag": starter_tag}})
    if ascendancy and ascendancy != "None":
        calls.append({"tool": "ascendancy_nodes", "args": {"ascendancy": ascendancy}})
    guides = {topic: knowledge.read(topic) for topic in ("combat", "economy")}
    if not current and ascendancy == "Deadeye" and archetype.casefold() == "lightning arrow":
        guides["progression"] = knowledge.read("progression")
        calls.append({"tool": "search_skills", "args": {"query": "Lightning Rod", "max_tier": 1}})
    return to_text({
        "status": "ready", "intent": intent, "className": class_name, "ascendancy": ascendancy,
        "archetype": archetype, "goal": goal, "scope": scope, "current": current,
        "budget": {"mode": budget_mode, "cap": str(cap) if cap is not None else None,
                   "league": league or None, "currency": currency or None},
        "evidence": evidence, "steps": _steps(current, goal, scope, focus), "next_calls": calls,
        "guides": guides,
        "proposal": "Give a change within scope, supporting stat or node text, expected gain, trade-offs, "
                    "requirements, complete cost via check_budget, fallback and a verification step. "
                    "Use only matching guide examples. Ask before making changes.",
    })
