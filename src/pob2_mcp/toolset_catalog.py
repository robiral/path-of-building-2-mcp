"""Read-only discovery of PoB skills, ascendancy mechanics and current equipment."""

from typing import Annotated

from pydantic import Field

from .app import run_text, server


@server.tool()
async def search_skills(
    query: str = "",
    tag: str | None = None,
    max_tier: Annotated[int | None, Field(ge=1)] = None,
    gem_level: Annotated[int | None, Field(ge=1)] = None,
    limit: Annotated[int, Field(ge=1, le=100)] = 20,
) -> str:
    """Find active skills by literal name fragment and exact tag, ignoring case.
    A tier cap excludes untiered entries. Gem level defaults to tier or 1.
    Times are seconds. Null means unknown or inapplicable. Verify acquisition separately.
    """
    return await run_text("catalog_skills", query=query, tag=tag, maxTier=max_tier, gemLevel=gem_level, limit=limit)


@server.tool()
async def ascendancy_nodes(ascendancy: str) -> str:
    """List passive IDs, names and stat text for an exact ascendancy name from list_classes."""
    return await run_text("catalog_nodes", ascendancy=ascendancy)


@server.tool()
async def inspect_loadout() -> str:
    """Inspect equipped items and mods, allocated passives including starts, and active build socket groups."""
    return await run_text("catalog_loadout")
