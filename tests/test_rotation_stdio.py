"""Run the published rotation examples through a real MCP session."""

import asyncio
import json
import re
import sys
from xml.etree import ElementTree as ET

import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from test_bleed_report import _fixture
from test_parity_b import load_skill

from pob2_mcp import paths

pytestmark = pytest.mark.engine


@pytest.mark.parametrize("knight", [False, True], ids=["spark", "knight"])
def test_rotation_examples(engine, tmp_path, knight):
    if knight:
        _fixture(engine)
        engine.call("equipment_apply", items=[dict(slot="Weapon 1 Swap", raw="Rarity: NORMAL\nBastard Sword")])
        root = ET.fromstring(engine.call("build_export")["xml"])
        for index, skill in enumerate(("RendingDashPlayer", "ChannelledBloodiedBladePlayer"), start=1):
            group = ET.Element("Skill", enabled="true")
            ET.SubElement(group, "Gem", skillId=skill, level="10", quality="0", enabled="true")
            root.find("Skills/SkillSet").insert(index, group)
        xml = ET.tostring(root, encoding="unicode")
    else:
        load_skill(engine, "SparkPlayer")
        xml = engine.call("build_export")["xml"]
    env = dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
               APPDATA=str(tmp_path / "app"), POB2_MCP_HOME=str(tmp_path / "home"), POB_BUILDS_DIR=str(tmp_path / "builds"))
    params = StdioServerParameters(command=sys.executable, args=["-m", "pob2_mcp", "serve"], env=env, cwd=tmp_path)
    asyncio.run(_exercise(params, xml, knight))


async def _exercise(params, xml, knight):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        tools = {tool.name: tool for tool in (await session.list_tools()).tools}
        assert "rotation_report" in tools
        tool = tools["rotation_report"]
        assert tool.annotations.read_only_hint
        guide = await session.read_resource("pob://guides/damage-comparison")
        spark, melee = re.findall(r"```json\s+(.*?)```", guide.contents[0].text, re.DOTALL)
        args = json.loads(melee if knight else spark)

        async def call(name, **kwargs):
            reply = await session.call_tool(name, kwargs)
            assert not reply.is_error, reply.content
            return json.loads(reply.content[0].text)

        await call("load_build", source=xml)
        await call("set_character", level=75)
        before = await call("export_build")
        info = await call("build_info")
        assert info["historyDepth"] > 0
        report = await call(tool.name, **args)
        assert report["complete"] is False and report["reasons"]
        assert report["duration"] == args["plan"]["duration"]
        assert report["dps"] == pytest.approx(report["totalDamage"] / report["duration"])
        rows = report["snapshots"]
        if knight:
            assert {(row["action"], row["window"]) for row in rows} == {
                (action, window) for action in range(1, 4) for window in range(1, 4)
            }
            assert {(row["action"], row["native"]["skill"], row["native"]["weaponSet"]) for row in rows} == {
                (1, "Rending Dash", 1), (2, "Bloodied Blade", 1), (3, "Perforate", 2)
            }
            drills = [row for row in rows if row["action"] == 3]
            assert all(any(dot["kind"] == "bleed" and dot["curve"] for dot in row["dots"]) for row in drills)
        else:
            assert len(rows) == 2 and rows[0]["hit"] > 0
            assert report["totalDamage"] == pytest.approx(4 * rows[0]["hit"])
        assert await call("export_build") == before
        for group in (True, 9999):
            invalid = {"duration": 2, "actions": [{"group": group, "at": 0}]}
            assert (await session.call_tool(tool.name, {"plan": invalid})).is_error
        assert await call("export_build") == before
        assert await call("build_info") == info
        assert (await call("undo"))["info"]["level"] == (80 if knight else 60)
