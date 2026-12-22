"""Resolve equal mana-limited rates at the public calculation precision."""

import pytest
from conftest import lua_exec


@pytest.mark.engine
def test_paced_totals(engine):
    lua_exec(engine, """
        local _, _, sustained = dofile(POBMCP_API_DIR .. "/combat_metrics.lua")
        assert(sustained(51.53750000000001) == sustained(51.5375))
        assert(sustained(51.53749999) < sustained(51.5375))
        assert(sustained(0) < sustained(1e-18))
    """)
