"""Path of Building 2 MCP server: registers the tools, guide resources and prompts."""

from __future__ import annotations

from mcp.server.mcpserver.exceptions import ResourceError

from . import (
    knowledge,
    toolset_advice,
    toolset_assembly,
    toolset_budget,
    toolset_build,
    toolset_calc,
    toolset_catalog,
    toolset_cost,
    toolset_crafting,
    toolset_generate,
    toolset_loadouts,
    toolset_market,
    toolset_optimize,
    toolset_pools,
    toolset_readiness,
    toolset_rotation,
    toolset_synergy,
    toolset_upgrades,
)
from .app import engines, run_text, server

TOOLSETS = (
    toolset_build,
    toolset_calc,
    toolset_catalog,
    toolset_budget,
    toolset_advice,
    toolset_assembly,
    toolset_rotation,
    toolset_readiness,
    toolset_market,
    toolset_generate,
    toolset_loadouts,
    toolset_upgrades,
    toolset_pools,
    toolset_crafting,
    toolset_cost,
    toolset_optimize,
    toolset_synergy,
)


@server.resource("pob://guides", name="guide-index", mime_type="application/json")
def guide_index() -> list[dict[str, str]]:
    """Index of the bundled mechanics guides."""
    return knowledge.topics()


@server.resource("pob://guides/{topic}", name="guide", mime_type="text/markdown")
def guide_resource(topic: str) -> str:
    """A mechanics guide by topic (see pob://guides)."""
    text = knowledge.read(topic)
    if text is None:
        raise ResourceError(f"Unknown guide '{topic}'")
    return text


@server.resource("pob://build/summary", name="current-build", mime_type="application/json")
async def current_build() -> str:
    """The current build's summary (same as the build_info tool)."""
    return await run_text("build_info")


def main() -> None:
    """Run the server over stdio."""
    engines.start()
    server.run("stdio")


__all__ = ["server", "main", "TOOLSETS"]
