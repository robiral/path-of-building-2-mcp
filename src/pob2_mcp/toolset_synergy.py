"""Cross-skill synergy, skill mechanics, Spirit/slot audit and weapon-swap planning tools."""

from __future__ import annotations

import asyncio
from typing import Annotated, Any

from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

from .app import engines, run, server, to_text
from .engine import PobError
from .synergy.consistency import analyze_build_mechanics
from .synergy.graph import enrich_skill_inspect, query_synergies
from .synergy.spirit_slots import analyze_spirit_and_slots
from .synergy.weapon_swap import analyze_weapon_swap
from .toolset_assembly import Level


async def _query_synergies(
    skill: str | None = None,
    ascendancy: str | None = None,
    tag: str | None = None,
    include_active_build: bool = True,
) -> dict[str, Any]:
    engine = engines.get()
    try:
        return await asyncio.to_thread(
            query_synergies,
            engine.call,
            skill=skill,
            ascendancy=ascendancy,
            tag=tag,
            include_active_build=include_active_build,
        )
    except PobError as exc:
        raise ToolError(str(exc)) from exc


@server.tool()
async def inspect_skill(
    skill: str,
    gem_level: Level | None = None,
    include_level_curve: bool = True,
) -> str:
    """Inspect stat sets, quality, level curve and blind spots. Mechanics produces, consumes and triggers are
    lexical candidates only. Check productionEvidence, useEvidence and supportEvidence for conditional effects.
    """
    raw = await run(
        "skill_inspect",
        skill=skill,
        gemLevel=gem_level,
        includeLevelCurve=include_level_curve,
    )
    return to_text(enrich_skill_inspect(raw))


@server.tool()
async def find_synergies(
    skill: str | None = None,
    ascendancy: str | None = None,
    tag: str | None = None,
    include_active_build: bool = True,
) -> str:
    """Discover combo packages, conditional chains, protected enablers and Spirit stacks.
    Chains distinguish socketed skills from suggestions. Activation and uptime remain unknown.
    """
    result = await _query_synergies(
        skill=skill,
        ascendancy=ascendancy,
        tag=tag,
        include_active_build=include_active_build,
    )
    return to_text(result)


@server.tool()
async def audit_mechanics() -> str:
    """Audit active mechanic producers, orphaned passives/supports/config, Meta 5-socket limits and bare granted skills."""
    raw = await run("audit_mechanics")
    return to_text(analyze_build_mechanics(raw))


@server.tool()
async def audit_spirit_and_slots(
    target_level: Level | None = None,
    enemy_level: Annotated[int, Field(ge=1, le=100)] = 82,
) -> str:
    """Audit Spirit budget, 9-slot cap, Lineage cap, Meta 5-socket limits, bare granted skills and utility gem rules."""
    raw = await run("audit_spirit_slots")
    raw_mech = await run("audit_mechanics")
    mech = analyze_build_mechanics(raw_mech)
    return to_text(
        analyze_spirit_and_slots(raw, target_level=target_level, enemy_level=enemy_level, mech_audit=mech)
    )


@server.tool()
async def suggest_weapon_swap(
    archetype: str | None = None,
    verify_sets: bool = True,
) -> str:
    """Plan Weapon Set 1/2/3 roles and check live weapon sets for attribute brick and Spirit drop traps."""
    loadout = await run("catalog_loadout")
    if verify_sets:
        raw_sets = await run("calc_weapon_sets")
    else:
        raw_sets = {
            "weaponSetCount": loadout.get("weaponSetCount") or 2,
            "activeWeaponSet": loadout.get("weaponSet") or 1,
            "sets": [],
        }
    hint = await _query_synergies(
        skill=archetype,
        tag=archetype,
        include_active_build=True,
    )
    return to_text(analyze_weapon_swap(raw_sets, loadout, synergy_hint=hint, archetype=archetype))
