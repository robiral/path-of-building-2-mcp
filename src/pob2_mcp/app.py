"""MCP application object, lazily-started PoB engine and shared tool helpers."""

from __future__ import annotations

import json
import logging
import threading
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from . import __version__
from .engine import PobEngine, PobError
from .net import NetError
from .codes import CodeError

log = logging.getLogger("pob2_mcp")

INSTRUCTIONS = """\
Path of Building 2 (Path of Exile 2) running headlessly: every number comes from PoB2's own calculation engine.
Start with list_classes and new_build, or load_build with a PoB2 share code; build_info shows the result.
export_build returns the share code; undo reverts mutations; snapshot/compare_snapshot measure changes.
"""


class EngineHolder:
    """Starts the PoB engine on first use (or eagerly from the lifespan) and keeps one instance."""

    def __init__(self) -> None:
        self._engine: PobEngine | None = None
        self._error: Exception | None = None
        self._lock = threading.Lock()

    def start(self) -> None:
        """Begin booting in the background; errors are reported on first tool call."""
        with self._lock:
            if self._engine is None and self._error is None:
                try:
                    self._engine = PobEngine()
                except Exception as exc:  # noqa: BLE001 - surfaced to the caller as a tool error
                    self._error = exc

    def get(self) -> PobEngine:
        """Return the engine, raising a ToolError with setup guidance if it cannot start."""
        self.start()
        if self._error is not None:
            raise ToolError(f"Path of Building engine unavailable: {self._error}")
        assert self._engine is not None
        return self._engine

    def shutdown(self) -> None:
        with self._lock:
            engine, self._engine, self._error = self._engine, None, None
        if engine is not None:
            engine.shutdown()


engines = EngineHolder()


@asynccontextmanager
async def lifespan(_server: MCPServer) -> AsyncIterator[None]:
    engines.start()
    try:
        yield None
    finally:
        engines.shutdown()


server = MCPServer(
    "path-of-building-2",
    title="Path of Building 2",
    description="Create, inspect and optimise Path of Exile 2 builds with Path of Building's calculation engine.",
    instructions=INSTRUCTIONS,
    version=__version__,
    lifespan=lifespan,
)


def to_text(result: Any) -> str:
    """Serialise a tool result compactly for the model."""
    return json.dumps(result, ensure_ascii=False, separators=(",", ":"))


async def run(method: str, **args: Any) -> Any:
    """Call a Lua API method, converting engine errors into tool errors the model can act on."""
    engine = engines.get()
    try:
        return await engine.acall(method, **args)
    except PobError as exc:
        raise ToolError(str(exc)) from exc


async def run_text(method: str, **args: Any) -> str:
    return to_text(await run(method, **args))


def user_error(exc: Exception) -> ToolError:
    """Map expected failures (network, bad codes) to tool errors."""
    if isinstance(exc, (NetError, CodeError, PobError, ValueError)):
        return ToolError(str(exc))
    return ToolError(f"{type(exc).__name__}: {exc}")
