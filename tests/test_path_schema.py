"""Passive comparison and allocation contracts through the MCP registry."""

import asyncio
from unittest.mock import AsyncMock, call

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp.server import server, toolset_assembly


def test_schema(monkeypatch):
    tools = {tool.name: tool for tool in asyncio.run(server.list_tools())}
    compare = tools["passives_compare"]
    assert compare.annotations.read_only_hint is True
    assert compare.input_schema["required"] == ["nodes"]
    fields = compare.input_schema["properties"]
    nodes = fields["nodes"]
    assert (nodes["minItems"], nodes["maxItems"], nodes["uniqueItems"]) == (1, 12, True)
    assert nodes["items"]["type"] == "integer" and nodes["items"]["exclusiveMinimum"] == 0
    assert fields["goal"]["default"] == "mixed"
    assert set(fields["goal"]["enum"]) == {"mixed", "boss", "balanced", "defence", "mapping"}
    edit = tools["assemble_build"].input_schema["$defs"]["Passives"]["properties"]
    assert edit["goal"] == fields["goal"]
    assert edit["floors"] == fields["floors"]

    dispatch = AsyncMock(return_value="{}")
    monkeypatch.setattr(toolset_assembly, "run_text", dispatch)
    assembly = AsyncMock(side_effect=lambda *args, **kwargs: {})
    monkeypatch.setattr(toolset_assembly, "run", assembly)
    for invalid in ([], list(range(1, 14)), [1, 1], [0], [-1], [True], [1.5], ["1"]):
        with pytest.raises(ToolError):
            asyncio.run(server.call_tool(compare.name, {"nodes": invalid}))
    for invalid in ({"goal": "speed"}, {"floors": {"Unknown": 1}}, {"floors": {"Life": True}}):
        with pytest.raises(ToolError):
            asyncio.run(server.call_tool(compare.name, {"nodes": [1], **invalid}))
    dispatch.assert_not_awaited()
    assembly.assert_not_awaited()

    asyncio.run(server.call_tool(compare.name, {"nodes": [1]}))
    dispatch.assert_awaited_once_with(compare.name, nodes=[1], floors=None, goal="mixed")
    automatic = dict(auto=True, skill="Spark")
    asyncio.run(server.call_tool("assemble_build", {"passives": automatic}))
    assert assembly.await_args_list == [
        call("audit_mechanics"),
        call("assembly_apply", passives=dict(automatic, goal="mixed", includeQuestPoints=False)),
        call("audit_mechanics"),
    ]
    assembly.reset_mock()
    options = dict(goal="mapping", floors={"Life": 900, "ChaosResist": -10.5})
    destinations = list(range(12, 0, -1))
    asyncio.run(server.call_tool(compare.name, dict(nodes=destinations, **options)))
    dispatch.assert_awaited_with(compare.name, nodes=destinations, **options)
    passives = dict(auto=True, skill="Spark", **options)
    asyncio.run(server.call_tool("assemble_build", {"passives": passives}))
    assert assembly.await_args_list == [
        call("audit_mechanics"),
        call("assembly_apply", passives=dict(passives, includeQuestPoints=False)),
        call("audit_mechanics"),
    ]
