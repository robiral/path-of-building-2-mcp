"""Manage named sets in the active Path of Building build."""

from typing import Literal

from .app import run_text, server


@server.tool()
async def list_loadouts() -> str:
    """List complete, uniquely named tree, item, skill and config sets and the active name if linked.
    Unnamed sets use Default. Brace-linked groups are excluded. Character level is shared.
    """
    return await run_text("loadout_list")


@server.tool()
async def create_loadout(
    name: str, resistance_penalty: Literal[0, -10, -20, -30, -40, -50, -60] | None = None
) -> str:
    """Copy the current four sets and activate the new name. Character level and item inventory are shared.
    Optionally set the clone's elemental resistance penalty (Act 1 is 0, Act 2 is -10, endgame is -60).
    """
    return await run_text("loadout_create", name=name, resistancePenalty=resistance_penalty)


@server.tool()
async def select_loadout(name: str) -> str:
    """Activate all four linked sets by exact name from list_loadouts. Character level stays shared."""
    return await run_text("loadout_select", name=name)
