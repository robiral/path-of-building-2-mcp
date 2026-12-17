"""Verify generated equipment and linked stage codes through the public MCP client."""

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
def test_equipment_stdio(tmp_path):
    env = dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
               pob2_mcp_HOME=str(tmp_path), POB_BUILDS_DIR=str(tmp_path / "builds"))
    params = StdioServerParameters(command=sys.executable, args=["-m", "pob2_mcp", "serve"], env=env, cwd=tmp_path)
    asyncio.run(_exercise(params))


async def _exercise(params):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        welcome = await session.initialize()
        assert "include_utilities=true" in welcome.instructions
        tool = next(t for t in (await session.list_tools()).tools if t.name == "generate_build")
        fields = tool.input_schema["properties"]
        assert fields["include_utilities"]["default"] is False
        assert {"target_level", "progression", "trial_limit", "finalist_limit"} <= fields.keys()

        async def call(tool, **options):
            result = await session.call_tool(tool, options)
            assert not result.is_error, result.content
            return json.loads(result.content[0].text)

        await call("new_build", class_name="Warrior", level=23, name="Preserve")
        before = await call("export_build")
        info = await call("build_info")
        route = await call("generate_build", ascendancy="Deadeye", skill="Lightning Arrow",
                           include_utilities=True, target_level=18, trial_limit=3, finalist_limit=1,
                           progression=[dict(stage=2, points=15)])
        assert await call("export_build") == before
        assert await call("build_info") == info
        assert route["status"] == "complete", route["failures"]
        first, last = route["stages"]
        assert last["points"]["used"] <= 15
        original = await _reload(call, first, "Act 1", 12)
        await _reload(call, last, "Act 2", 18)
        selected = await call("select_loadout", name="Act 1")
        assert selected["active"] == "Act 1" and selected["sharedLevel"] == 18
        assert (await call("inspect_loadout"))["items"] == original


async def _reload(call, stage, name, level):
    assert stage["verified"]
    info = await call("load_build", source=stage["code"])
    assert info["level"] == level and info["mainSkill"] == "Lightning Arrow"
    assert (await call("list_loadouts"))["active"] == name
    items = (await call("inspect_loadout"))["items"]
    equipped = {item["slot"]: item["name"] for item in items}
    assert equipped == {item["slot"]: item["name"] for item in stage["equipment"]["items"]}
    planned = {item["slot"] for item in stage["utilities"]["recommendations"]}
    assert {"Flask 1", "Flask 2", "Charm 1"} <= planned <= equipped.keys()
    assert {row["slot"] for row in stage["optimizations"]} == equipped.keys() - planned
    report = await call("combat_report", enemy="boss")
    assert report["sustainedDPS"] == pytest.approx(stage["combat"]["sustainedDPS"], abs=0.01)
    return items
