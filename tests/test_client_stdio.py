"""Exercise engine identification and read-only damage comparisons through MCP."""

import asyncio

import pytest
from conftest import requires_pob
from mcp import ClientSession
from mcp.client.stdio import stdio_client
from pob2_stdio import bind_call, server_parameters

pytestmark = pytest.mark.engine


@requires_pob
def test_client_stdio(tmp_path):
    params = server_parameters(tmp_path)
    asyncio.run(_compare(params))


async def _compare(params):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        welcome = await session.initialize()
        assert "pob_versions" in welcome.instructions and "damage_audit" in welcome.instructions
        guide = await session.read_resource("pob://guides/damage-comparison")
        assert "damage_audit" in guide.contents[0].text

        call = bind_call(session)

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
