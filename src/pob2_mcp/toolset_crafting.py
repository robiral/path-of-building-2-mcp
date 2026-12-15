"""Craft and verify normal PoB affixes without changing the active build."""

from typing import Annotated

from pydantic import Field

from .app import run_text, server
from .toolset_budget import Label
from .toolset_pools import ExistingAffix as Affix, ItemLevel, Rarity

Variant = Annotated[int, Field(strict=True, ge=1)]


def _choices(affixes: list[Affix] | None) -> list[dict] | None:
    return [choice.model_dump() for choice in affixes] if affixes is not None else None


@server.tool()
async def craft_item(
    base: Label, item_level: ItemLevel, affixes: list[Affix], rarity: Rarity = "rare", variant: Variant | None = None
) -> str:
    """Craft assembly-ready raw PoB text from get_mod_pool IDs and rolls (0=min, 1=max).
    Use a 1-based variant from get_implicits when required. No special sources or acquisition guarantees.
    """
    return await run_text(
        "craft_item", base=base, item_level=item_level, rarity=rarity, affixes=_choices(affixes), variant=variant
    )


@server.tool()
async def validate_item(
    raw: Annotated[str, Field(max_length=32768)] | None = None,
    base: Label | None = None,
    item_level: ItemLevel | None = None,
    affixes: list[Affix] | None = None,
    rarity: Rarity | None = None,
    variant: Variant | None = None,
) -> str:
    """Check either craft_item raw text or a base, item_level and affixes (default rare).
    Returns valid, invalid or unknown. Pasted text without reliable affix evidence cannot prove legality.
    """
    return await run_text(
        "validate_item", raw=raw, base=base, item_level=item_level, rarity=rarity, affixes=_choices(affixes),
        variant=variant,
    )
