"""Calculation insight tools: stats, PoB breakdowns, Calcs tab, modifier sources, mod parsing and what-if."""

from __future__ import annotations

import re
from typing import Annotated, Any

from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

from .app import run, run_text, server, to_text
from .synergy.consistency import analyze_build_mechanics, diff_mechanic_consistency

Actor = Annotated[str, Field(description="'player' or 'minion'")]

WHAT_IF_TOOLS = {
    "set_character": "build_set_character",
    "set_config": "config_set",
    "assemble_build": "assembly_apply",
}


def _camel(name: str) -> str:
    return re.sub(r"_([a-z])", lambda m: m.group(1).upper(), name)


@server.tool()
async def get_stats(
    stats: Annotated[list[str] | None, Field(description="Exact calc output keys, e.g. ['Life', 'TotalDPS', 'Spirit', 'FireResist', 'MainHand.Accuracy']")] = None,
    query: Annotated[str | None, Field(description="List every output key containing these words, e.g. 'ignite', 'block', 'spirit'")] = None,
    actor: Actor = "player",
    limit: Annotated[int, Field(ge=1, le=1000)] = 150,
) -> str:
    """Native MAIN values with enemy and condition inputs. SkillDPS lists per-skill DPS and counts.
    With no arguments returns PoB's formatted sidebar plus warnings."""
    return await run_text("calc_stats", stats=stats, query=query, actor=actor, limit=limit)


@server.tool()
async def explain_stat(
    stat: Annotated[str, Field(description="Output key or sidebar label: 'Life', 'TotalDPS', 'CritChance', 'Armour', 'FireResist', 'EnergyShield', 'Spirit', 'Speed', 'TotalEHP'...")],
    actor: Actor = "player",
    mod_names: Annotated[list[str] | None, Field(description="Extra modifier names to tabulate alongside the breakdown")] = None,
    max_rows: Annotated[int, Field(ge=1, le=500)] = 80,
) -> str:
    """PoB's own step-by-step calculation for a stat (the hover breakdown): formula lines plus tables of every contributing modifier and its source.
    'check.by' distinguishes matching displayed totals from recomputed components and modifier formulas."""
    return await run_text("calc_breakdown", stat=stat, actor=actor, modNames=mod_names, maxRows=max_rows)


@server.tool()
async def calc_sections(
    section: Annotated[str | None, Field(description="Calcs tab section id or subsection label, e.g. 'HitDamage', 'Speed', 'Crit', 'Life', 'Resist', 'Armour', 'DamageAvoidance', 'EleAilments'")] = None,
    row: Annotated[str | None, Field(description="Row label to find (e.g. 'Total Increased', 'Crit Chance'); searches all sections when section is omitted")] = None,
    column: Annotated[str | int | None, Field(description="Column header (e.g. 'Lightning') or 1-based index; with row, returns that cell's full breakdown")] = None,
    breakdown: Annotated[bool, Field(description="With row: return the breakdown of the row's first visible cell")] = False,
    actor: Actor = "player",
    detail: Annotated[bool, Field(description="Include each cell's breakdown keys and modifier names")] = False,
    include_hidden: Annotated[bool, Field(description="Also list sections PoB hides for this skill")] = False,
    max_rows: Annotated[int, Field(ge=1, le=500)] = 80,
) -> str:
    """PoB's complete Calcs tab: every section/row/value it shows and the hover breakdown of any cell.
    Uses the CALCS environment, which can differ from MAIN. A cell check covers the first numeric output."""
    return await run_text(
        "calc_sections", section=section, row=row, column=column, breakdown=breakdown or None, actor=actor,
        detail=detail or None, includeHidden=include_hidden or None, maxRows=max_rows,
    )


@server.tool()
async def mod_sources(
    mod_name: Annotated[list[str], Field(description="Internal modifier names, e.g. ['Damage'], ['Life'], ['CritChance'], ['Spirit'], ['Speed']")],
    mod_type: Annotated[str | None, Field(description="BASE, INC, MORE, FLAG, OVERRIDE (default all)")] = None,
    actor: Actor = "player",
    enemy: Annotated[bool, Field(description="Inspect modifiers applied to the enemy (curses, exposure, etc.)")] = False,
    use_skill_config: Annotated[bool, Field(description="Evaluate with the main skill's flags so conditional mods resolve")] = True,
    max_rows: Annotated[int, Field(ge=1, le=500)] = 120,
) -> str:
    """Every modifier to the named stat(s) with value, type, conditions and source, plus BASE/INC/MORE totals."""
    return await run_text(
        "calc_mod_sources", modName=mod_name, modType=mod_type, actor=actor, enemy=enemy or None,
        useSkillConfig=use_skill_config, maxRows=max_rows,
    )


@server.tool()
async def parse_mod(text: Annotated[str, Field(description="One or more modifier lines (item or passive wording)")]) -> str:
    """How PoB's parser understands each line: internal mods (name/type/value/flags/conditions) and any unsupported part."""
    return await run_text("calc_parse_mod", text=text)


@server.tool()
async def what_if(
    operations: Annotated[
        list[dict[str, Any]],
        Field(description="Ordered list of {'tool': 'set_character'|'set_config'|'assemble_build', 'args': {...}}, e.g. [{'tool':'set_config','args':{'changes':{'conditionEnemyShocked':true}}}]"),
    ],
    keep: Annotated[bool, Field(description="Keep the changes instead of reverting")] = False,
    limit: Annotated[int, Field(ge=1, le=300)] = 60,
) -> str:
    """Apply several changes, report stat and mechanic impact diffs plus resulting sidebar, then revert (unless keep=true)."""
    converted = []
    for i, op in enumerate(operations, 1):
        tool = op.get("tool") or op.get("method")
        method = WHAT_IF_TOOLS.get(str(tool))
        if not method:
            raise ToolError(f"Operation {i}: '{tool}' is not allowed. Allowed: {', '.join(sorted(WHAT_IF_TOOLS))}")
        args = {_camel(k): v for k, v in (op.get("args") or {}).items() if v is not None}
        converted.append({"method": method, "args": args})
    raw = await run(
        "calc_what_if",
        operations=converted,
        keep=keep or None,
        limit=limit,
        includeMechanicDiff=True,
    )
    snap = raw.pop("mechanicSnapshot", None)
    if isinstance(snap, dict) and snap.get("before") and snap.get("after"):
        raw["editImpact"] = diff_mechanic_consistency(snap["before"], snap["after"])
        raw["mechanicAudit"] = analyze_build_mechanics(snap["after"])
    return to_text(raw)
