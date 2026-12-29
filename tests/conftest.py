"""Shared fixtures: one booted PoB engine per test session, sandboxed to a temporary home."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path

import pytest

from pob2_mcp import paths

_ROOT = paths.find_pob_root()
if _ROOT is not None:
    os.environ["POB_PATH"] = str(_ROOT)
_HOME = Path(tempfile.mkdtemp(prefix="pob2-mcp-test-")).resolve()
os.environ["POB2_MCP_HOME"] = os.environ["pob2_mcp_HOME"] = str(_HOME)
os.environ["POB_BUILDS_DIR"] = str(_HOME / "builds")


def pob_available() -> bool:
    return paths.find_pob_root() is not None


requires_pob = pytest.mark.skipif(not pob_available(), reason="Path of Building source not found (run pob2-mcp setup)")


@pytest.fixture(scope="session")
def engine():
    if not pob_available():
        pytest.skip("Path of Building source not found")
    from pob2_mcp.engine import PobEngine

    eng = PobEngine()
    eng.wait_ready()
    yield eng
    eng.shutdown()


def lua_exec(engine, code: str):
    """Run raw Lua on the engine thread (test-only; the server never exposes this)."""
    return engine._executor.submit(engine._lua.execute, code.encode()).result()
