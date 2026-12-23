"""Build lifecycle tools: new, load, export, character, undo and snapshots."""

from __future__ import annotations

import asyncio
import re
from pathlib import Path

from pydantic import FiniteFloat, StrictBool, StrictInt, StrictStr

from . import codes, desktop
from .app import engines, run, run_text, server, to_text, user_error
from .engine import PobEngine
from .planner_io import read_planner


@server.tool()
async def pob_versions() -> str:
    """Compare PoB2 engine and desktop client versions before comparing damage. These are not game versions."""
    if engines._engine or engines._error:
        engine = engines.get()
        await asyncio.to_thread(engine.wait_ready)
        selection = engine.selection
    else:
        selection = desktop.select(inspect_only=True)
    return to_text(selection.report())


@server.tool()
async def list_classes() -> str:
    """List PoE2 classes and their ascendancies."""
    return await run_text("build_list_classes")


@server.tool()
async def new_build(class_name: str | None = None, ascendancy: str | None = None, level: int = 1, name: str | None = None) -> str:
    """Start an empty build with the given class, ascendancy and level."""
    return await run_text("build_new", className=class_name, ascendancy=ascendancy, level=level, name=name)


def _planner_level(title: str) -> tuple[int, str]:
    match = re.search(r"\bl(?:evel|vl)\.?\s*(\d{1,3})\b|^(\d{1,3})\s+update\b", title, re.I)
    if match and 1 <= (level := int(match[1] or match[2])) <= 100:
        return level, f"Level {level} inferred from the guide title."
    act = re.match(r"act\s*(5/?6|[1-6])\b", title, re.I)
    if act:
        level = (15, 30, 45, 55, 60, 65)[int(act[1][-1]) - 1]
        return level, f"Level {level} estimated from the campaign act."
    return 90, "No level supplied or recognized. Assumed level 90."


async def _convert_planner(build: dict, level: int, main_skill: str | None) -> tuple[dict, dict]:
    engine = PobEngine(engines.get().pob_root)
    try:
        report = await engine.acall("planner_import", build=build, level=level, mainSkill=main_skill)
        before = await engine.acall("build_info")
        saved = await engine.acall("build_export")
        report["code"] = codes.encode(saved["xml"])
        saved["xml"] = codes.decode(report["code"])
        after = await engine.acall("build_load_xml", **saved)
        fields = ("className", "ascendancy", "level", "passivePoints", "mainSkill", "mainSocketGroup")
        if any(before.get(key) != after.get(key) for key in fields):
            raise ValueError("Planner build changed during share code reload")
        return report, saved
    finally:
        engine.shutdown()


async def _load_planner(
    source: str, variant: str | None = None, level: int | None = None,
    main_skill: str | None = None, name: str | None = None,
) -> str:
    try:
        source = source.strip()
        if codes.looks_like_url(source):
            raise ValueError("Expected local BuildPlanner JSON, .build or ZIP path")
        inline = source.lstrip("\ufeff \r\n\t").startswith("{")
        path = source if inline else str(engines.get().resolve_path(source))
        parsed = await asyncio.to_thread(read_planner, path, variant)
        if "build" not in parsed:
            return to_text(parsed)
        build = parsed["build"]
        selected = variant or next(iter(parsed["variants"]), None)
        title = build.get("name") or ("" if inline else Path(selected or source).stem)
        assumption = None
        if level is None:
            level, assumption = _planner_level(title.strip())
        elif not 1 <= level <= 100:
            raise ValueError("Level must be between 1 and 100")
        report, saved = await _convert_planner(build, level, main_skill)
    except Exception as exc:
        raise user_error(exc) from exc
    if assumption:
        report["assumptions"].append(assumption)
    if name is not None:
        saved["name"] = name
    report["variant"] = selected
    report["info"] = await run("build_load_xml", **saved)
    return to_text(report)


@server.tool()
async def import_planner(
    source: str, variant: str | None = None, level: StrictInt | None = None, main_skill: str | None = None
) -> str:
    """Replace the active build from BuildPlanner JSON, .build or ZIP. Multiple entries list exact variant names
    until one is selected. Specify level (1–100) and an enabled main skill name or game ID to override defaults.
    Review assumptions, warnings and losses before using the returned PoB2 code.
    """
    return await _load_planner(source, variant, level, main_skill)


@server.tool()
async def load_build(source: str, name: str | None = None) -> str:
    """Load a PoB2 code, XML, .xml path or BuildPlanner JSON/.build. Use import_planner for ZIP selection."""
    if source.lstrip("\ufeff \r\n\t").startswith("{") or source.rstrip().lower().endswith(".build"):
        return await _load_planner(source, name=name)
    try:
        text = source.strip()
        if codes.looks_like_xml(text):
            xml = text
        elif codes.looks_like_url(text):
            raise ValueError("Build-site URLs are not supported yet; paste the share code instead")
        elif text.lower().endswith(".xml"):
            xml = Path(engines.get().resolve_path(text)).read_text(encoding="utf-8")
        else:
            xml = codes.decode(text)
    except Exception as exc:  # noqa: BLE001 - reported to the model
        raise user_error(exc) from exc
    return await run_text("build_load_xml", xml=xml, name=name)


@server.tool()
async def export_build() -> str:
    """Return the current build as a PoB2 share code."""
    result = await run("build_export")
    return to_text({"name": result["name"], "code": codes.encode(result["xml"])})


@server.tool()
async def build_info() -> str:
    """Summary of the current build: class, level, points, main skill, sidebar stats and warnings."""
    return await run_text("build_info")


@server.tool()
async def set_character(
    class_name: str | None = None,
    ascendancy: str | None = None,
    level: int | None = None,
    reset_tree: bool = False,
    level_auto_mode: bool | None = None,
) -> str:
    """Change class, ascendancy, level or automatic level scaling."""
    return await run_text(
        "build_set_character",
        className=class_name,
        ascendancy=ascendancy,
        level=level,
        resetTree=reset_tree,
        levelAutoMode=level_auto_mode,
    )


@server.tool()
async def get_config() -> str:
    """Inspect the active config set, supported and PoB-shown options (with shown true or false),
    enemy and resistance penalty choices."""
    return await run_text("config_get")


@server.tool()
async def set_config(changes: dict[str, StrictBool | FiniteFloat | StrictStr | None]) -> str:
    """Patch only named get_config options (including every PoB-shown control in every section).
    Null clears a combat input or restores a list default. Hidden allow-listed options remain
    accepted and are named in notShown."""
    return await run_text("config_set", changes=changes)


@server.tool()
async def item_slots() -> str:
    """List active equipment slots with selected item IDs and raw item text, including empty slots."""
    return await run_text("equipment_slots")


@server.tool()
async def skill_stats(group: int | None = None, stats: list[str] | None = None) -> str:
    """Read native player stats for an enabled inspect_loadout group index without changing selection."""
    return await run_text("skill_stats", group=group, stats=stats)


@server.tool()
async def set_main_skill(group: int) -> str:
    """Select an enabled socket group by inspect_loadout index without replacing its gems."""
    return await run_text("skill_select", group=group)


@server.tool()
async def undo(steps: int = 1) -> str:
    """Revert the last mutating change(s)."""
    return await run_text("build_undo", steps=steps)


@server.tool()
async def snapshot(name: str | None = None) -> str:
    """Save the current build under a name for later comparison."""
    return await run_text("build_snapshot", name=name)


@server.tool()
async def compare_snapshot(name: str, limit: int = 80) -> str:
    """Stat differences between a snapshot and the current build."""
    return await run_text("build_compare", name=name, limit=limit)
