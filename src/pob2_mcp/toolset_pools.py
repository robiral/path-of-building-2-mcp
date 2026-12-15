"""Browse local PoB item bases, modifier pools and implicit variants."""

from typing import Annotated, Literal

from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

from .app import run, run_text, server, to_text
from .toolset_assembly import Edit, Limit
from .toolset_budget import Label

Source = Literal["normal", "breach", "corruption", "desecration", "essence", "rune"]
Rarity = Literal["magic", "rare"]
ItemLevel = Annotated[int, Field(strict=True, ge=1, le=100)]


class ExistingAffix(Edit):
    id: Label
    roll: float = Field(default=0.5, strict=True, ge=0, le=1, allow_inf_nan=False)


async def full_pool(
    base: str, item_level: int, rarity: Rarity, affixes: list[dict], poe2db: bool = False
) -> dict:
    """Return all eligible normal rows before filtering or paging."""
    pool = await run("get_mod_pool", base=base, item_level=item_level, rarity=rarity, affixes=affixes)
    if poe2db:
        from .poe2db import enrich

        return await enrich(pool)
    return pool


def _matches(row, kind, group, tag, query):
    if kind and kind != row["kind"] or group and group != row["group"]:
        return False
    if tag and tag not in row["tags"]:
        return False
    text = [row["id"], row["affix"], row["group"], row.get("essence", ""), *row["lines"]]
    return query.casefold() in " ".join(text).casefold()


@server.tool()
async def get_mod_pool(
    base: Label | None = None, item_level: ItemLevel = 100, rarity: Rarity = "rare",
    affixes: list[ExistingAffix] | None = None, source: Source = "normal",
    kind: Label | None = None, group: Label | None = None, tag: Label | None = None,
    query: str = "", offset: Annotated[int, Field(ge=0)] = 0, limit: Limit = 20, poe2db: bool = False,
) -> str:
    """Omit base to browse PoB bases by name, class or ID. Supply exact name or metadata ID for mods.
    Normal pools exclude existing affix groups and full sides. Tier 1 has the highest native level in
    its base group. Binary weights only indicate eligibility. Opt into PoE2DB for separate estimates.
    Use breach for mods requiring a Genesis Tree tag on this base. Special sources are research only.
    Filter by exact kind, group, tag or text substring.
    Offset is zero-based. Total counts filtered rows before paging.
    """
    if (affixes or poe2db) and (not base or source != "normal"):
        raise ToolError("Existing affixes and PoE2DB require a normal pool with a base.")
    if not base:
        if kind or group or tag or source != "normal":
            raise ToolError("Supply a base for modifier filters or special sources.")
        pool = await run("get_mod_pool", query=query)
        key, rows = "bases", pool["bases"]
    else:
        if source == "normal":
            choices = [entry.model_dump() for entry in affixes or []]
            pool = await full_pool(base, item_level, rarity, choices, poe2db)
        else:
            pool = await run("get_mod_pool", base=base, item_level=item_level, rarity=rarity, source=source)
        key = "mods"
        rows = [row for row in pool[key] if _matches(row, kind, group, tag, query)]
    pool.update(total=len(rows), offset=offset, limit=limit)
    pool[key] = rows[offset:offset + limit]
    return to_text(pool)


@server.tool()
async def get_implicits(base: Label) -> str:
    """Read raw base implicit lines and 1-based variant choices. Browse alternative sources in get_mod_pool."""
    return await run_text("get_implicits", base=base)
