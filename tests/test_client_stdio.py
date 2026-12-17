"""Exercise engine identification and read-only damage comparisons through MCP."""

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
def test_client_stdio(tmp_path):
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "pob2_mcp", "serve"], cwd=tmp_path,
        env=dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
                 POB2_MCP_HOME=str(tmp_path / "home"), POB_BUILDS_DIR=str(tmp_path / "builds"),
                 APPDATA=str(tmp_path / "appdata")),
    )
    asyncio.run(_compare(params))


async def _compare(params):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        welcome = await session.initialize()
        assert "pob_versions" in welcome.instructions and "damage_audit" in welcome.instructions
        guide = await session.read_resource("pob://guides/damage-comparison")
        assert "damage_audit" in guide.contents[0].text

        async def call(tool, **options):
            result = await session.call_tool(tool, options)
            assert not result.is_error, result.content
            return json.loads(result.content[0].text)

        await call("new_build", class_name="Warrior", level=23)
        await call("set_character", level=24)
        before = await call("export_build")
        info = await call("build_info")
        assert info["historyDepth"] > 0
        version = await call("pob_versions")
        assert version["engineSource"] == "POB_PATH" and version["engineVersion"]
        assert version["clientVersion"] is None and version["status"] == "unknown"
        native = await call("get_stats", stats=["CombinedDPS"])
        audit = await call("damage_audit")
        assert audit["mainSkill"] == info["mainSkill"]
        assert audit["configured"]["native"]["CombinedDPS"] == native["values"]["CombinedDPS"]
        assert audit["boss"]["enemy"] == "boss"
        assert await call("export_build") == before
        assert await call("build_info") == info
        assert (await call("undo"))["info"]["level"] == 23
