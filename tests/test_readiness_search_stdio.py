"""Exercise the measured support and passive searches, their schemas and their guidance through a real MCP session."""

import asyncio
import json
import sys

import pytest
from conftest import requires_pob
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from test_passive_rebalance import _DAMAGE, _IDLE, _TRAVEL, _witch
from test_readiness_stdio import _section

from pob2_mcp import paths

pytestmark = pytest.mark.engine

_SEARCHES = ("passives_rebalance", "supports_rank")
_GATES = ("build_readiness", "config_coverage", *_SEARCHES)
_BOUNDS = {
    ("passives_rebalance", "points"): (1, 24),
    ("passives_rebalance", "max_trials"): (1, 240),
    ("passives_rebalance", "weapon_set"): (1, 3),
    ("supports_rank", "limit"): (1, 40),
}
_OUT_OF_BOUNDS = (
    ("supports_rank", {"group": 1, "limit": 41}),
    ("supports_rank", {"group": 1, "limit": 0}),
    ("supports_rank", {"group": 0}),
    ("supports_rank", {}),
    ("passives_rebalance", {"points": 0}),
    ("passives_rebalance", {"points": 25}),
    ("passives_rebalance", {"weapon_set": 4}),
    ("passives_rebalance", {"max_trials": 241}),
    ("passives_rebalance", {"floors": {"NoSuchStat": 1}}),
)
_RETIRED = ("tree_not_reviewed", "gems_supports", "not callable yet")
_ROW_KEYS = {"support", "groupDelta", "mainDelta", "requirements", "warnings", "apply"}
_PROPOSAL_KEYS = {"metric", "before", "after", "remove", "add", "pointsMoved", "floors", "lowered", "tested",
                  "rejected", "complete", "apply"}


def _server(tmp_path):
    env = dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
               APPDATA=str(tmp_path / "app"), POB2_MCP_HOME=str(tmp_path / "home"), POB_BUILDS_DIR=str(tmp_path / "builds"))
    return StdioServerParameters(command=sys.executable, args=["-m", "pob2_mcp", "serve"], env=env, cwd=tmp_path)


def _bounds(schema, name):
    spec = schema["properties"][name]
    (number,) = [kind for kind in spec.get("anyOf", [spec]) if kind["type"] == "integer"]
    return number["minimum"], number["maximum"]


def _coded(report, code):
    return [row for row in report["blockers"] if row["code"] == code]


@requires_pob
def test_search_tools_schemas_and_guides(tmp_path):
    asyncio.run(_describe(_server(tmp_path)))


async def _describe(params):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        tools = {tool.name: tool for tool in (await session.list_tools()).tools}
        assert set(_SEARCHES) <= tools.keys(), sorted(tools)
        for name in _SEARCHES:
            assert tools[name].annotations.read_only_hint, name
            assert "include_lineage" not in tools[name].input_schema["properties"], name
            assert "The build is unchanged" in tools[name].description, name
            assert "assemble_build" in tools[name].description and "assemble_build" in tools, name
        assert tools["supports_rank"].input_schema["required"] == ["group"]
        for (name, argument), limits in _BOUNDS.items():
            assert _bounds(tools[name].input_schema, argument) == limits, (name, argument)
        for name, arguments in _OUT_OF_BOUNDS:
            assert (await session.call_tool(name, arguments)).is_error, (name, arguments)

        async def read(uri):
            return (await session.read_resource(uri)).contents[0].text

        topics = [row["topic"] for row in json.loads(await read("pob://guides"))]
        guides = {topic: await read(f"pob://guides/{topic}") for topic in topics}
        assert {"construction", "path-value", "damage-comparison"} <= guides.keys()
        assert "passives_rebalance" in guides["construction"] and "passives_rebalance" in guides["path-value"]
        assert "supports_rank" in guides["construction"]
        assert not [topic for topic, text in guides.items() if "tree_not_reviewed" in text]
        assert not [topic for topic, text in guides.items() if "does not list yet" in " ".join(text.split())]
        finishing = _section(guides["construction"], "Finishing a build")
        guidance = {"construction": finishing, "damage-comparison": _section(guides["damage-comparison"], "Primary figure"),
                    **{name: tools[name].description for name in _GATES}}
        assert not [(source, phrase) for source, text in guidance.items() for phrase in _RETIRED if phrase in text]
        assert "does not list" not in finishing and "does not list" not in tools["build_readiness"].description
        for text in (finishing, tools["build_readiness"].description):
            assert all(name in text for name in ("profitable_passive_swaps", "tree_reviewed", *_SEARCHES)), text


def test_searches_propose_and_reproduce(engine, tmp_path):
    _witch(engine, [*_TRAVEL, _IDLE])
    asyncio.run(_search(_server(tmp_path), engine.call("build_export")["xml"]))


async def _search(params, xml):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        listed = {tool.name for tool in (await session.list_tools()).tools}

        async def call(name, **kwargs):
            reply = await session.call_tool(name, kwargs)
            assert not reply.is_error, reply.content
            return json.loads(reply.content[0].text)

        await call("load_build", source=xml)
        before = await call("export_build")
        info = await call("build_info")

        ranked = await call("supports_rank", group=1, limit=3)
        rows = ranked["rows"]
        deltas = [row["groupDelta"] for row in rows]
        assert len(rows) == 3 and all(_ROW_KEYS <= row.keys() for row in rows)
        assert deltas == sorted(deltas, reverse=True) and deltas[0] > 0
        assert ranked["sockets"]["open"] > 0 and ranked["tested"] >= 3
        assert ranked["tested"] + ranked["untested"] == ranked["screened"]
        assert all(row["support"] and row["reason"] for row in ranked["skipped"])

        proposal = await call("passives_rebalance")
        assert _PROPOSAL_KEYS <= proposal.keys()
        assert (proposal["remove"], proposal["add"], proposal["pointsMoved"]) == ([_IDLE], [_DAMAGE], 1)
        assert proposal["after"] > proposal["before"] > 0 and proposal["complete"] is True
        assert (proposal["apply"]["refund"], proposal["apply"]["nodes"]) == (proposal["remove"], proposal["add"])
        capped = await call("passives_rebalance", max_trials=1)
        assert (capped["tested"], capped["complete"], capped["add"]) == (1, False, [])
        held = await call("passives_rebalance", points=1, floors={"Life": 1})
        assert held["floors"]["Life"]["floor"] == 1 and held["add"] == proposal["add"]

        report = await call("build_readiness")
        assert not _coded(report, "tree_not_reviewed")
        assert {row["nextTool"] for row in report["blockers"]} <= listed
        probe = report["passiveProbe"]
        assert probe["ran"] is True
        assert (probe["before"], probe["after"]) == pytest.approx((proposal["before"], proposal["after"]))
        (swaps,) = _coded(report, "profitable_passive_swaps")
        assert (swaps["severity"], swaps["nextTool"]) == ("medium", "passives_rebalance")
        assert (swaps["detail"]["remove"], swaps["detail"]["add"]) == (proposal["remove"], proposal["add"])
        (socket,) = _coded(report, "open_support_sockets")
        assert socket["nextTool"] == "supports_rank"
        assert [row["support"] for row in socket["detail"]["candidates"]] == [row["support"] for row in rows]

        reviewed = await call("build_readiness", tree_reviewed=True)
        assert reviewed["passiveProbe"] == {"ran": False, "reason": "tree_reviewed"}
        assert not _coded(reviewed, "profitable_passive_swaps") and not _coded(reviewed, "tree_not_reviewed")

        assert await call("export_build") == before
        assert await call("build_info") == info

        moved = await call("assemble_build", passives=proposal["apply"])
        assert moved["stats"][proposal["metric"]] == pytest.approx(proposal["after"], rel=0.005)
        await call("undo")
        assert await call("export_build") == before
        top = rows[0]
        socketed = await call("assemble_build", gems=top["apply"])
        assert socketed["gems"]["groups"][0]["supports"] == [top["support"]]
        assert socketed["stats"][ranked["metric"]["main"]] == pytest.approx(top["mainValue"], rel=0.005)
        own = (await call("skill_stats", group=1))["values"][ranked["metric"]["group"]]
        assert own == pytest.approx(top["groupValue"], rel=0.005)
