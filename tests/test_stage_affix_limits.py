"""Check the affix budget passed to each core equipment search."""

from pathlib import Path

import pytest
from lupa.luajit21 import LuaRuntime

from pob2_mcp import toolset_generate


@pytest.mark.engine
def test_level_twelve_search(engine):
    args = toolset_generate._schedule(12, None, None)[0]
    stage = engine.call("generate_stage", **args, ascendancy="Deadeye", skill="Lightning Arrow", trialLimit=4)
    assert len(stage["optimizations"]) == 10
    for row in stage["optimizations"]:
        assert row["coverage"]["maxAffixes"] == 3
        assert len(row.get("affixes", [])) <= 3


def test_stage_limits():
    lua = LuaRuntime()
    lua.execute("""
        POBMCP = {
            util = { build = function() end, transaction = function(_, fn) return fn() end },
            handlers = { equipment_slots = function() return { slots = {} } end },
            utilitySlots = function() return { recommendations = {} } end,
            optimize = function(args) return { coverage = { maxAffixes = args.max_affixes } } end,
        }
    """)
    source = Path(toolset_generate.__file__).parent / "lua/api/progression.lua"
    search = lua.eval("""function(progress, stage, budgetMode)
        local best = { failures = {}, combat = { sustainedDPS = 1 } }
        local run = progress(nil, function() return best end)
        local args = { stage = stage, budgetMode = budgetMode }
        local result = run(args, best, { items = { { slot = "Helmet" } } })
        return result.optimizations[1].coverage.maxAffixes
    end""")
    progress = lua.execute(source.read_text(encoding="utf-8"))
    for mode, endgame in [(None, 4), ("league_start", 4), ("capped", 6), ("unlimited", 6)]:
        assert [search(progress, stage, mode) for stage in range(1, 8)] == [3, 3, 3, 4, 4, 4, endgame]
