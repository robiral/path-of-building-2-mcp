"""Build lifecycle tools: new, load, export, character, undo and snapshots."""

from __future__ import annotations

import os
import re
from pathlib import Path
from xml.etree import ElementTree as ET

from pydantic import FiniteFloat, StrictBool, StrictStr

from . import codes, paths
from .app import engines, run, run_text, server, to_text, user_error


def _manifest_version(directory: Path) -> str | None:
    try:
        root = ET.parse(directory / "manifest.xml").getroot()
    except (OSError, ET.ParseError, LookupError, ValueError):
        return None
    version = root.find("Version")
    if root.tag != "PoBVersion" or version is None:
        return None
    number = version.get("number", "")
    return number if re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", number) else None


@server.tool()
async def pob_versions() -> str:
    """Compare PoB2 engine and desktop client versions before comparing damage. These are not game versions."""
    source = paths.find_pob_root()
    engine = None
    if source:
        engine = _manifest_version(source) or _manifest_version(source / "src")
    appdata = Path(os.environ.get("APPDATA", ""))
    client = None
    if appdata.is_absolute() and not appdata.drive.startswith("\\\\"):
        client = _manifest_version(appdata / "Path of Building Community (PoE2)")
    if not engine or not client:
        status = "unknown"
        guidance = "Verify the engine manifest and desktop PoB2 version manually before comparing damage."
    elif engine != client:
        status = "mismatch"
        guidance = "Identical codes can show different damage. Use the same PoB2 version on both sides and reimport the code."
    else:
        status = "match"
        guidance = "Compare the same build code, selected skill and combat configuration."
    return to_text({
        "engineVersion": engine,
        "clientVersion": client,
        "testedPobRef": paths.POB_TESTED_REF,
        "status": status,
        "guidance": guidance,
    })


@server.tool()
async def list_classes() -> str:
    """List PoE2 classes and their ascendancies."""
    return await run_text("build_list_classes")


@server.tool()
async def new_build(class_name: str | None = None, ascendancy: str | None = None, level: int = 1, name: str | None = None) -> str:
    """Start an empty build with the given class, ascendancy and level."""
    return await run_text("build_new", className=class_name, ascendancy=ascendancy, level=level, name=name)


@server.tool()
async def load_build(source: str, name: str | None = None) -> str:
    """Load a build from a PoB2 share code, raw XML or a saved .xml path."""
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
    class_name: str | None = None, ascendancy: str | None = None, level: int | None = None, reset_tree: bool = False
) -> str:
    """Change class, ascendancy or level."""
    return await run_text("build_set_character", className=class_name, ascendancy=ascendancy, level=level, resetTree=reset_tree)


@server.tool()
async def get_config() -> str:
    """Inspect the active config set, supported combat options, enemy and resistance penalty choices."""
    return await run_text("config_get")


@server.tool()
async def set_config(changes: dict[str, StrictBool | FiniteFloat | StrictStr | None]) -> str:
    """Patch only named get_config options. Null clears a combat input or restores a list default."""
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
