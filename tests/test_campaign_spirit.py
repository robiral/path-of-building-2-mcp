"""Verify native Spirit across exported campaign configurations."""

import pytest
from conftest import lua_exec

from pob2_mcp.toolset_generate import _schedule


@pytest.mark.engine
def test_campaign_spirit(engine):
    route = _schedule(70, None, None)
    totals = [30, 30, 60, 60, 60, 100, 100]
    for args, expected in zip(route, totals, strict=True):
        args.update(points=0, ascendancyPoints=0, floors={})
        engine.call("generate_stage", **args, ascendancy="Deadeye", skill="Lightning Arrow", deferOptimization=True)
        lua_exec(engine, """
            local tab = POBMCP.util.build().itemsTab
            for _, slot in ipairs(tab.orderedSlots) do
                if slot.selItemId > 0 then slot:SetSelItemId(0) end
            end
            tab:PopulateSlots()
            POBMCP.util.recalc()
        """)
        engine.call("build_load_xml", **engine.call("build_export"))
        assert lua_exec(engine, "return POBMCP.util.output().Spirit") == expected
    for args, expected in zip(route, totals, strict=True):
        engine.call("loadout_select", name=args["name"])
        assert lua_exec(engine, "return POBMCP.util.output().Spirit") == expected
