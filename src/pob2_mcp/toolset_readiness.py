"""Read-only finish gates: what still keeps the active build from being presented as done."""

from typing import Annotated

from mcp_types import ToolAnnotations
from pydantic import Field, StrictBool, StringConstraints

from .app import run_text, server

Option = Annotated[str, StringConstraints(min_length=1, max_length=64, pattern=r"^[A-Za-z][A-Za-z0-9_]*$")]
Reason = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=240)]
# INVARIANT: the engine trials at most 80 unset options, so more exclusions could never match a measured row.
Excluded = Annotated[dict[Option, Reason], Field(max_length=80)]
GroupIndex = Annotated[int, Field(strict=True, ge=1, le=1000)]


@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
async def build_readiness(tree_reviewed: StrictBool = False, excluded: Excluded | None = None) -> str:
    """Report what keeps the active build from being presented as finished. Call it before
    presenting any build, stage or DPS figure. complete is false while a high or medium blocker
    remains. Each blockers row has code, severity, subject, summary, detail and nextTool.
    Codes: main_skill_not_top_damage (nextTool set_main_skill), open_support_sockets (medium
    below level 90, where the socket limit is an estimate), underleveled_gem (assemble_build),
    unset_relevant_condition (set_config) and tree_not_reviewed (low). A nextTool this server
    does not list is not callable yet: use gems_supports for open sockets and passives_compare
    with pob://guides/path-value for the tree. displayState is the figure PoB shows for the
    saved file. sockets and gems list each checked group and gem. configCoverage is the
    config_coverage result behind the condition blockers.
    Resolve each blocker or report it with its measured cost. Enable an unset condition with
    set_config only when the build has a source for it and its uptime is reported or measured.
    Otherwise pass excluded={option: reason}. An option whose trial raises the metric by 1% or
    more then moves from blockers to acknowledged with the reason, trial and deltaPercent.
    It stops counting toward complete and must still be named in the answer.
    Set tree_reviewed=true only after comparing passive reallocations. The build is unchanged.
    """
    return await run_text("build_readiness", tree_reviewed=tree_reviewed or None, excluded=excluded or None)


@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
async def config_coverage(group: GroupIndex | None = None) -> str:
    """List the config options PoB shows for the active build as set and unset rows with var,
    label, type, section and current. Each unset option is trialled alone on a copy of the
    build, up to 80 trials. trial is the best value tried and deltaPercent the change of metric
    from metricBefore to metricAfter. unset is sorted by deltaPercent. A row with trial null
    carries the reason it was not measured. tested counts trials and skipped counts unmeasured
    rows. group selects an enabled inspect_loadout socket group instead of the main skill.
    Enemy stat overrides and quest rewards are omitted. The build is unchanged.
    """
    return await run_text("config_coverage", group=group)
