"""Exercise the guide index and Markdown resources through MCP."""

import asyncio
import json

from pob2_mcp.server import server


def test_guides():
    expected = {
        "progression": ("Deadeye", "Lightning Arrow", "Act 1", "Acts 2–3", "Acts 4–6", "Endgame", "Lightning Rod"),
        "combat": ("Projectile", "Beam", "Earthquake", "Gas Grenade", "Essence Drain", "Skeletal Arsonist"),
        "economy": ("league_start", "capped", "unlimited", "24 hours", "subtotal is 8", "reference#currencyexchange"),
    }
    index, = asyncio.run(server.read_resource("pob://guides"))
    assert index.mime_type == "application/json"
    titles = {entry["topic"]: entry["title"] for entry in json.loads(index.content)}
    for topic, examples in expected.items():
        guide, = asyncio.run(server.read_resource(f"pob://guides/{topic}"))
        assert guide.mime_type == "text/markdown"
        assert guide.content.startswith(f"# {titles[topic]}\n")
        for marker in ("v0.26.0", "](https://", *examples):
            assert marker in guide.content, (topic, marker)
