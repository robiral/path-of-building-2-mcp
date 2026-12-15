"""Real MCP assembly, rollback and PoB export compatibility."""

import asyncio
import json

import pytest
from conftest import lua_exec
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp import app
from pob2_mcp.engine import PobError
from pob2_mcp.server import server

pytestmark = pytest.mark.engine


def call(tool, **args):
    result = asyncio.run(server.call_tool(tool, args))
    assert not result.is_error, result.content
    return json.loads(result.content[0].text)


def test_main_skill_problem(engine):
    engine.call("build_new", className="Ranger", level=12)
    with pytest.raises(PobError, match="Bow|[Ww]eapon"):
        engine.call("gems_apply", skill="Lightning Arrow")
    assert lua_exec(engine, "return POBMCP.util.mainSkillProblem()").startswith(b"Main skill disabled")
    before = engine.call("build_export")
    with pytest.raises(PobError, match="Main skill disabled"):
        engine.call("assembly_apply", combat={"enemy": "boss"})
    assert engine.call("build_export") == before
    engine.call("equipment_apply", items=[dict(slot="Weapon 1", raw="Rarity: NORMAL\nCrude Bow")])
    assert lua_exec(engine, "return POBMCP.util.mainSkillProblem()") is None


def test_assembly(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    skill = "Lightning Arrow"
    call("new_build", class_name="Ranger", level=12, name="Assembly")
    call("load_build", source=call("export_build")["code"], name="Assembly")
    before = call("export_build")
    assert call("equipment_candidates", slot="Weapon 1", query="Crude Bow")["candidates"]
    prizes = call("equipment_candidates", slot="Body Armour", query="Golden Plate")["candidates"]
    assert all(item["source"] != "base" for item in prizes)
    assert call("gems_supports", skill=skill, stage=1)["supports"]
    assert call("passives_search", allocated=False, limit=1)["nodes"]
    assert call("combat_options", query="shock")["options"]
    assert call("export_build") == before
    choices = dict(auto=True, skill=skill, level=12, stage=1)
    result = call("assemble_build", equipment=choices, gems=choices, passives=choices,
                  combat=dict(enemy="boss", config={"conditionEnemyShocked": True, "conditionShockEffect": 20}))
    assert result["equipment"]["items"] and result["gems"]["groups"][0]["supports"]
    assert result["info"]["mainSkill"] == skill and result["passives"]["used"] > 0
    assert result["stats"]["CombinedDPS"] > 0 and result["warnings"]
    assert result["combat"]["config"]["conditionEnemyShocked"]
    saved = call("export_build")
    report = call("combat_report", states=[dict(name="Active", weight=0.5, config={}, reason="Test window")])
    assert report["sustainedDPS"] == pytest.approx(report["burstDPS"] / 2)
    assert call("export_build") == saved
    assert call("undo")["undone"] == "assemble build"
    assert call("export_build") == before
    call("load_build", source=saved["code"], name=saved["name"])
    assert call("build_info")["mainSkill"] == skill
    assert call("get_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"] == result["stats"]["CombinedDPS"]


def test_rollback(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    call("new_build", class_name="Ranger", level=12, name="Rollback")
    lua_exec(engine, """
        local U = POBMCP.util
        for i = 1, 40 do U.checkpoint("entry " .. i) end
    """)
    before = call("export_build")
    with pytest.raises(ToolError, match="Unknown gem"):
        call("assemble_build", equipment={"items": [{"slot": "Weapon 1", "raw": "Rarity: NORMAL\nCrude Bow"}]},
             gems={"skill": "Unknown gem"})
    assert call("export_build") == before
    assert call("build_info")["historyDepth"] == 40
    assert call("undo", steps=40)["undone"] == "entry 1"
