"""Read-only finish gates: what still keeps the active build from being presented as done."""

from typing import Annotated

from mcp_types import ToolAnnotations
from pydantic import Field, StrictBool, StringConstraints

from .app import run_text, server
from .toolset_assembly import PassiveFloors

Option = Annotated[str, StringConstraints(min_length=1, max_length=64, pattern=r"^[A-Za-z][A-Za-z0-9_]*$")]
Reason = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=240)]
# INVARIANT: the engine trials at most 80 unset options, so more exclusions could never match a measured row.
Excluded = Annotated[dict[Option, Reason], Field(max_length=80)]
BlockerId = Annotated[str, StringConstraints(min_length=3, max_length=160, pattern=r"^[a-z_]+:.+$")]
Acknowledge = Annotated[dict[BlockerId, Reason], Field(max_length=80)]
GroupIndex = Annotated[int, Field(strict=True, ge=1, le=1000)]
# INVARIANT: these bounds equal the limits the passives_rebalance and supports_rank engine handlers enforce.
Points = Annotated[int, Field(strict=True, ge=1, le=24)]
Trials = Annotated[int, Field(strict=True, ge=1, le=240)]
WeaponSet = Annotated[int, Field(strict=True, ge=1, le=3)]
Rows = Annotated[int, Field(strict=True, ge=1, le=40)]
Keep = Annotated[list[Annotated[int, Field(strict=True, ge=1)]], Field(max_length=64)]


@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
async def build_readiness(
    tree_reviewed: StrictBool = False,
    excluded: Excluded | None = None,
    acknowledge: Acknowledge | None = None,
) -> str:
    """Report what keeps the active build from being presented as finished. Call it before
    presenting any build, stage or DPS figure. complete is false while a high or medium blocker
    remains. Each blockers row has code, severity, subject, summary, detail and nextTool.
    blockerIds holds the id of each blockers row, index for index.
    Codes: unspent_passive_points (high, assemble_build), unspent_weapon_set_points (medium,
    assemble_build), empty_equipment_slot (high, assemble_build), unmet_requirement (high,
    assemble_build), negative_spirit (high, assemble_build), main_skill_not_top_damage
    (nextTool set_main_skill), open_support_sockets
    (supports_rank; medium below level 90, where the socket limit is an estimate, or when the
    group shows no damage), underleveled_gem (assemble_build), unset_relevant_condition
    (set_config), config_not_shown (medium, set_config), unmodelled_mechanic (medium,
    damage_audit), weak_support (medium, supports_rank), profitable_passive_swaps (medium,
    passives_rebalance) and passive_search_incomplete (medium, passives_rebalance).
    For an open socket detail.room gives free supports per colour and free Spirit, detail.fits
    counts compatible candidates that fit within that room (detail.limitReason explains attributes,
    spirit, no_damage_figure or estimated when applicable), detail.candidates holds up to three
    supports_rank rows for that group, strongest first, detail.untested counts the candidates
    that ranking left unmeasured and detail.candidatesReason says why when none could be ranked.
    For an underleveled_gem in non-quick mode, detail.usable reports whether raising to
    attainable avoids widening any attribute gap; when true, detail carries apply (for
    assemble_build), groupDelta, mainDelta, costDelta ({mana, spirit}) and raises. When false,
    detail.unmet lists the attributes whose requirement gap would widen.
    profitable_passive_swaps means a probe using passives_rebalance's default trial budget found
    equal-cost exchanges worth more than 1% while holding the build's current defences as floors.
    Its detail is that proposal. When the probe ends incomplete with no proposal,
    passive_search_incomplete is raised. passiveProbe reports ran with before, after, tested and
    complete, or ran false with the reason (tree_reviewed, or failed with the error).
    displayState is the figure PoB shows for the saved file. sockets and gems list each
    checked group and gem. configCoverage is the config_coverage result behind the condition
    blockers.
    Resolve each blocker, or acknowledge it by passing acknowledge={id: reason} with its id
    from blockerIds. underleveled_gem, unset_relevant_condition, unspent_weapon_set_points,
    config_not_shown, unmodelled_mechanic, weak_support and profitable_passive_swaps may always
    be acknowledged. empty_equipment_slot may be acknowledged
    only for Weapon 1 and Weapon 2. open_support_sockets may be acknowledged when detail.fits
    is 0, when the group shows no damage figure, or when its ranking left detail.untested 0 and
    no detail.candidates row has a positive groupDelta or mainDelta. unspent_passive_points, unmet_requirement,
    negative_spirit, passive_search_incomplete and main_skill_not_top_damage must be resolved.
    An acknowledged blocker moves from blockers to acknowledged as id, code, severity, subject,
    summary and reason. It stops counting toward complete and must still be named in the answer
    with its reason.
    Enable an unset condition with set_config only when the build has a source for it and its
    uptime is reported or measured. Otherwise acknowledge it or pass excluded={option: reason}.
    Either way an option whose trial raises the metric by 1% or more moves from blockers to
    acknowledged as var, label, reason, trial and deltaPercent.
    The call fails for an id that matches no current blocker, for a blocker that may not be
    acknowledged and for an excluded name that is not a config option. Ids describe the current
    blockers, so read them from the latest build_readiness result.
    tree_reviewed=true skips the probe, so no profitable_passive_swaps blocker is raised. Set
    it only after running passives_rebalance and applying or reporting its proposal.
    The build is unchanged.
    """
    return await run_text(
        "build_readiness",
        tree_reviewed=tree_reviewed or None,
        excluded=excluded or None,
        acknowledge=acknowledge or None,
    )


@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
async def config_coverage(group: GroupIndex | None = None) -> str:
    """List the config options PoB shows for the active build as set and unset rows with var,
    label, type, section and current. Each unset option is trialled alone on a copy of the
    build, up to 80 trials. trial is the best value tried and deltaPercent the change of metric
    from metricBefore to metricAfter. unset is sorted by deltaPercent. A row with trial null
    carries the reason it was not measured (calculation settings without an apply handler report
    calculation setting, not trialled). tested counts trials and skipped counts unmeasured
    rows. group selects an enabled inspect_loadout socket group instead of the main skill.
    Enemy stat overrides and quest rewards are omitted. The build is unchanged.
    """
    return await run_text("config_coverage", group=group)


@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
async def passives_rebalance(
    points: Points = 12,
    floors: PassiveFloors | None = None,
    weapon_set: WeaponSet | None = None,
    max_trials: Trials = 120,
    keep: Keep | None = None,
) -> str:
    """Propose equal-cost passive exchanges: allocated points that would add more damage
    elsewhere on the tree. Each trial is a PoB calculation of the active build with nodes
    removed and added. metric names the main skill's configured damage figure, before is its
    value now and after its value with the proposal. remove and add list the node IDs,
    pointsMoved counts the points exchanged (at most points) and swaps describes each exchange.
    floors maps a stat to the lowest value the proposal may leave it at, as in
    passives_compare. A stat already under its floor may not fall further. The result's floors
    gives floor, before and after per stat. lowered lists the defences, Mana and Spirit the
    proposal reduces: hold the ones that matter with floors. An exchange that raises an unmet
    attribute requirement or overspends Spirit is rejected; when Spirit is already negative,
    exchanges that do not lower it further are still proposed with a warning. When a chosen
    removal breaks a floor, requirement or Spirit, up to 8 disjoint removal alternatives are
    tried before rejecting the addition. Keystones, jewel sockets, ascendancy passives, nodes
    with unparsed modifier lines and allocated IDs passed in keep are never removed; unparsed
    and kept nodes are listed in protected with the reason. weapon_set searches the passives
    of that weapon set instead of the shared ones and warns when the main skill is not used on
    that set. tested counts the trials and rejected lists up to 20 refused candidates with the
    reason. complete false means a trial, step or retry cap stopped the search before every
    candidate was measured (for example, tested 116 with removals left unmeasured): raise
    max_trials or report the search as partial.
    The search is greedy. It takes the best measured gain per point first and pays for it with
    the removals that cost the least damage while keeping the tree connected. An empty add
    means no gain was found, which does not prove the tree is optimal.
    The build is unchanged. To apply, pass apply as passives to assemble_build, then run this
    tool again.
    """
    return await run_text(
        "passives_rebalance",
        points=points,
        floors=floors,
        weapon_set=weapon_set,
        max_trials=max_trials,
        keep=keep or None,
    )


@server.tool(annotations=ToolAnnotations(readOnlyHint=True))
async def supports_rank(group: GroupIndex, limit: Rows = 10, replace: StrictBool = False) -> str:
    """Rank the supports that fit the first open support socket of a socket group by measured
    damage. group is an enabled player skill group from inspect_loadout. Each candidate is
    socketed on a copy of the build beside the supports already there. When replace is true
    and the group has no open socket, each socketed support is replaced in turn (including
    same-family higher tiers) and each row carries replaces ({support, variantId}). rows is sorted by
    groupDelta, the change of the group's own figure (metric.group), then by mainDelta, the
    change of the main skill's figure (metric.main). Each row has support, groupDelta,
    mainDelta, groupValue, mainValue, requirements (level, spirit, Str, Dex, Int), warnings and
    apply. before holds both current figures. sockets holds used, limit and open, with
    estimated true below level 90.
    screened counts the compatible candidates ordered by one single-skill calculation each,
    tested the full trials behind the rows (at most 40) and untested the candidates left once
    limit rows were measured. skipped lists the supports ruled out with the reason, such as a
    family already socketed, an unmet attribute requirement or missing Spirit. Lineage
    supports are never candidates.
    A row whose groupDelta and mainDelta are zero or less adds no damage: leave the socket open
    and report that. It fails for an unknown group, a group with no open socket (unless
    replace is true), a group with open sockets when replace is true and a skill
    that cannot be supported. The build is unchanged. To apply a row, pass its apply as gems
    to assemble_build.
    """
    return await run_text("supports_rank", group=group, limit=limit, replace=replace or None)
