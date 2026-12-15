"""Exercise public build edits and defensive gates through MCP stdio."""

import asyncio
import json
import sys

import pytest
from conftest import requires_pob
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from pob2_mcp import paths

pytestmark = pytest.mark.engine


@requires_pob
def test_stdio_parity(tmp_path):
    env = dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
               pob2_mcp_HOME=str(tmp_path), POB_BUILDS_DIR=str(tmp_path / "builds"))
    params = StdioServerParameters(command=sys.executable, args=["-m", "pob2_mcp", "serve"], env=env, cwd=tmp_path)
    asyncio.run(_exercise(params))


async def _exercise(params):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        names = {tool.name for tool in (await session.list_tools()).tools}
        assert {"combat_report", "generate_build", "skill_stats", "item_slots", "get_config",
                "set_config", "set_main_skill", "assemble_build"} <= names

        async def call(tool, **options):
            result = await session.call_tool(tool, options)
            assert not result.is_error, result.content
            return json.loads(result.content[0].text)

        await call("new_build", class_name="Sorceress", level=12, name="Preserve")
        await call("assemble_build", gems=dict(skill="Spark"))
        before = await call("export_build")
        info = await call("build_info")
        await _check_floors(call)
        assert await call("export_build") == before
        assert await call("build_info") == info
        await _check_rollback(session, call, info)
        assert await call("export_build") == before
        assert await call("build_info") == info


async def _check_floors(call):
    stats = await call("skill_stats", group=1, stats=["CombinedDPS"])
    assert stats["skill"] == "Spark" and stats["values"]["CombinedDPS"] > 0
    life = (await call("get_stats", stats=["Life"]))["values"]["Life"]
    report = await call("combat_report", floors={"Life": life})
    assert not report["floorFailures"] and report["burstDPS"] > 0
    floors = {"PhysicalMaximumHitTaken": 1000000}
    blocked = await call("combat_report", floors=floors)
    result = await call("generate_build", ascendancy="Stormweaver", skill="Spark", floors=floors)
    assert result["status"] == "blocked"
    stage = result["stages"][0]
    assert not stage["verified"] and "code" not in stage
    assert 0 < stage["stats"]["PhysicalMaximumHitTaken"] < floors["PhysicalMaximumHitTaken"]
    assert blocked["floorFailures"] == stage["combat"]["floorFailures"]
    assert "PhysicalMaximumHitTaken" in blocked["floorFailures"][0]
    assert blocked["floorFailures"][0] in result["failures"]


async def _check_rollback(session, call, info):
    ring = "Rarity: RARE\nVital Band\nIron Ring\n--------\n+25 to maximum Life"
    equipment = dict(items=[dict(slot="Ring 2", raw=ring)])
    await call("assemble_build", equipment=equipment)
    slots = {row["slot"]: row for row in (await call("item_slots"))["slots"]}
    assert slots["Ring 2"]["item"]["raw"] == ring and slots["Ring 1"]["item"] is None
    saved = await call("export_build")
    current = await call("build_info")
    assert current["mainSkill"] == "Spark" and current["historyDepth"] == info["historyDepth"] + 1
    equipment["items"][0]["slot"] = "Ring 1"
    failed = await session.call_tool("assemble_build", dict(equipment=equipment, gems=dict(skill="Unknown gem")))
    assert failed.is_error and "Unknown gem" in failed.content[0].text
    assert await call("export_build") == saved
    assert await call("build_info") == current
    assert (await call("undo"))["undone"] == "assemble build"
