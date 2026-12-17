"""Search legal crafted items against the current PoB build."""

from typing import Annotated

from pydantic import Field, FiniteFloat

from .app import run_text, server
from .toolset_assembly import Floor
from .toolset_budget import Label
from .toolset_crafting import Variant
from .toolset_pools import ExistingAffix, ItemLevel, Rarity


@server.tool()
async def optimize_item(
    slot: Label,
    base: Label,
    item_level: ItemLevel,
    rarity: Rarity = "rare",
    affixes: list[ExistingAffix] | None = None,
    variant: Variant | None = None,
    max_affixes: Annotated[int, Field(strict=True, ge=1, le=6)] | None = None,
    floors: dict[Floor, FiniteFloat] | None = None,
    max_trials: Annotated[int, Field(strict=True, ge=1, le=100)] = 60,
    finalists: Annotated[int, Field(strict=True, ge=1, le=5)] = 3,
) -> str:
    """Search one active slot for a sustained boss DPS gain without equipping the result.
    Supplied affixes are mandatory and count toward max_affixes (default native capacity).
    Added normal mods use midpoint rolls. Floors override Life 10 per level and elemental resists 0.
    The bounded greedy search rechecks finalists with combat_report, including paced recovery.
    Inspect coverage, warnings and defensive deltas. Acquisition and global optimality are unknown.
    """
    return await run_text(
        "optimize_item", slot=slot, base=base, item_level=item_level, rarity=rarity,
        affixes=[entry.model_dump() for entry in affixes or []], variant=variant,
        max_affixes=max_affixes, floors=floors, max_trials=max_trials, finalists=finalists,
    )
