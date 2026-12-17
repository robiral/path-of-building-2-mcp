"""Native enemy level overrides and normalized combat isolation."""

import asyncio
import json

import pytest
from conftest import lua_exec

from pob2_mcp import app
from pob2_mcp.engine import PobError
from pob2_mcp.server import server

pytestmark = pytest.mark.engine


def test_enemy_level(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", level=90)

    def tool(name, **args):
        result = asyncio.run(server.call_tool(name, args))
        assert not result.is_error, result.content
        return json.loads(result.content[0].text)

    def native():
        return lua_exec(engine, """
            local b = __mainObject__.main.modes.BUILD
            return b.configTab.input.enemyLevel, b.configTab.enemyLevel, b.calcsTab.mainEnv.enemyLevel
        """)

    def current(result):
        return next(row for row in result["options"] if row["var"] == "enemyLevel").get("current")

    maximum = lua_exec(engine, "return POBMCP.util.build().data.misc.MaxEnemyLevel")
    engine.call("combat_apply", enemy="mapping", config={"enemyLevel": 1})
    assert native() == (1, 1, 1)
    assert current(tool("set_config", changes={"enemyLevel": 79})) == 79
    assert native() == (79, 79, 79)
    saved = engine.call("build_export")
    engine.call("build_load_xml", **saved)
    assert current(tool("get_config")) == 79
    assert native() == (79, 79, 79)
    state = dict(name="Maximum", weight=0.5, reason="Level boundary", config={"enemyLevel": maximum})
    for invalid in (0, maximum + 1, 79.5, True, "79"):
        with pytest.raises(PobError, match="enemyLevel"):
            engine.call("combat_report", states=[dict(state, config={"enemyLevel": invalid})])
    assert tool("combat_report", enemy="mapping")["states"][0]["enemyLevel"] == 79
    rows = tool("combat_report", states=[state, dict(state, name="Map", config={})])["states"]
    assert [row["enemyLevel"] for row in rows] == [maximum, 79]
    assert native() == (79, 79, 79)
    assert engine.call("build_export") == saved
    lua_exec(engine, """
        local U = POBMCP.util
        local original = U.warnings
        U.warnings = function()
            U.warnings = original
            assert(U.env().enemyLevel == U.build().data.misc.MaxEnemyLevel)
            error("level measurement failed")
        end
    """)
    with pytest.raises(PobError, match="level measurement failed"):
        engine.call("combat_report", states=[state])
    assert native() == (79, 79, 79)
    assert engine.call("build_export") == saved
    assert current(tool("set_config", changes={"enemyLevel": None})) is None
    assert native() == (None, maximum, maximum)
    engine.call("combat_report", states=[dict(state, config={"enemyLevel": 79})])
    assert native() == (None, maximum, maximum)
