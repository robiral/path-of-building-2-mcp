"""Build lifecycle tools: new, load, export, character, undo and snapshots."""

from __future__ import annotations

from pathlib import Path

from . import codes
from .app import engines, run, run_text, server, to_text, user_error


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
