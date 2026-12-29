from __future__ import annotations

import asyncio
from typing import Any

from mcp.server.mcpserver.exceptions import ToolError

from .app import engines
from .engine import PobError
from .synergy.graph import query_synergies


async def _query_synergies(
    skill: str | None = None,
    ascendancy: str | None = None,
    tag: str | None = None,
    include_active_build: bool = True,
) -> dict[str, Any]:
    engine = engines.get()
    try:
        return await asyncio.to_thread(
            query_synergies,
            engine.call,
            skill=skill,
            ascendancy=ascendancy,
            tag=tag,
            include_active_build=include_active_build,
        )
    except PobError as exc:
        raise ToolError(str(exc)) from exc
