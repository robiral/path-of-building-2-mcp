"""Exercise the build finish gates, their schemas and their guidance through a real MCP session."""

import asyncio
import json
import re
import sys

import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from test_build_readiness import _BLOCKER_KEYS, _SPARK, _SUPPORTS, _build

from pob2_mcp import paths

pytestmark = pytest.mark.engine

_GATES = ("build_readiness", "config_coverage")
_FINISH_RULE = ("build_readiness", "producer", "uptime", "Custom modifiers never stand in")
_UNFINISHED = {"open_support_sockets", "underleveled_gem", "unset_relevant_condition"}
_COVERAGE_KEYS = {"var", "label", "type", "current", "trial", "deltaPercent", "metricBefore", "metricAfter"}
_REASON = "No source in this fixture."


def _section(text, heading):
    bodies = dict(part.split("\n", 1) for part in re.split(r"^## ", text, flags=re.MULTILINE)[1:])
    return bodies[heading]


def _conditions(report):
    return [row for row in report["blockers"] if row["code"] == "unset_relevant_condition"]


def test_tools_and_guides(engine, tmp_path):
    _build(engine, [[(_SPARK, 10), (_SUPPORTS[0], 1)]])
    xml = engine.call("build_export")["xml"]
    env = dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
               APPDATA=str(tmp_path / "app"), POB2_MCP_HOME=str(tmp_path / "home"), POB_BUILDS_DIR=str(tmp_path / "builds"))
    params = StdioServerParameters(command=sys.executable, args=["-m", "pob2_mcp", "serve"], env=env, cwd=tmp_path)
    asyncio.run(_exercise(params, xml))


async def _exercise(params, xml):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        welcome = await session.initialize()
        assert "build_readiness" in welcome.instructions
        tools = {tool.name: tool for tool in (await session.list_tools()).tools}
        assert set(_GATES) <= tools.keys(), sorted(tools)
        assert all(tools[name].annotations.read_only_hint for name in _GATES)
        (bounded,) = [kind for kind in tools["build_readiness"].input_schema["properties"]["excluded"]["anyOf"]
                      if kind["type"] == "object"]
        ((pattern, reason),) = bounded["patternProperties"].items()
        assert bounded["maxProperties"] > 0 and reason["maxLength"] > 0
        assert re.search(pattern, "conditionEnemyShocked") and not re.search(pattern, "not an option!")

        async def guide(topic):
            return (await session.read_resource(f"pob://guides/{topic}")).contents[0].text

        comparison = await guide("damage-comparison")
        assert len(re.findall(r"```json\s+(.*?)```", comparison, re.DOTALL)) == 2
        sections = (_section(await guide("construction"), "Finishing a build"), _section(comparison, "Primary figure"))
        for section in sections:
            assert all(phrase in section for phrase in _FINISH_RULE), section

        async def call(name, **kwargs):
            reply = await session.call_tool(name, kwargs)
            assert not reply.is_error, reply.content
            return json.loads(reply.content[0].text)

        await call("load_build", source=xml)
        before = await call("export_build")
        info = await call("build_info")
        assert info["historyDepth"] > 0

        report = await call("build_readiness")
        assert report["complete"] is False
        assert {"displayState", "sockets", "gems", "configCoverage", "acknowledged"} <= report.keys()
        assert all(set(row) == _BLOCKER_KEYS for row in report["blockers"])
        assert _UNFINISHED <= {row["code"] for row in report["blockers"]}
        unlisted = {row["nextTool"] for row in report["blockers"]} - tools.keys()
        guidance = (*sections, *(tools[name].description for name in _GATES))
        assert not [name for name in unlisted for text in guidance if name in text]
        flagged = _conditions(report)
        option = flagged[0]["subject"]

        excused = await call("build_readiness", excluded={option: _REASON})
        (noted,) = excused["acknowledged"]
        assert (noted["var"], noted["reason"]) == (option, _REASON)
        assert noted["deltaPercent"] == flagged[0]["detail"]["deltaPercent"] >= 1
        assert [row["subject"] for row in _conditions(excused)] == [row["subject"] for row in flagged[1:]]
        assert len(excused["blockers"]) == len(report["blockers"]) - 1

        for rejected in ({option: "x" * (reason["maxLength"] + 1)}, {"not an option!": _REASON}):
            assert (await session.call_tool("build_readiness", {"excluded": rejected})).is_error
        assert (await session.call_tool("config_coverage", {"group": 0})).is_error

        coverage = await call("config_coverage")
        assert coverage["tested"] > 0 and coverage == report["configCoverage"]
        rows = {row["var"]: row for row in coverage["unset"]}
        assert _COVERAGE_KEYS <= rows[option].keys()
        assert {row["subject"] for row in flagged} <= rows.keys()

        readiness = (await call("damage_audit"))["readiness"]
        assert readiness["complete"] is False
        assert all(set(row) == _BLOCKER_KEYS for row in readiness["blockers"])
        assert _UNFINISHED <= {row["code"] for row in readiness["blockers"]}
        assert "unset" not in readiness["configCoverage"]

        assert await call("export_build") == before
        assert await call("build_info") == info
