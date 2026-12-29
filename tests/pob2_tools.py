import asyncio
import json

from pob2_mcp.server import server


def call(tool, **args):
    result = asyncio.run(server.call_tool(tool, args))
    assert not result.is_error, result.content
    return json.loads(result.content[0].text)
