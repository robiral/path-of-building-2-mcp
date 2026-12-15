"""Build advice journeys through registered MCP tools and the pinned engine."""

import asyncio
import json
from datetime import datetime, timezone
from xml.etree import ElementTree as ET

import pytest

from pob2_mcp import app
from pob2_mcp.server import TOOLSETS, server

pytestmark = pytest.mark.engine


@pytest.fixture(autouse=True)
def active_build(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", className="Ranger", ascendancy="Deadeye", level=65)


def _call(name, **args):
    result = asyncio.run(server.call_tool(name, args))
    return json.loads(result.content[0].text)


def test_clarify():
    before = _call("export_build")
    summary = _call("build_info")
    vague = _call("build_advice", intent="improve")
    assert vague["status"] == "clarify" and vague["current"] == summary
    assert len(vague["questions"]) == 2 and "steps" not in vague
    missing = _call("build_advice", intent="improve", scope="gear")
    assert missing["questions"] == vague["questions"][:1]
    custom = _call("build_advice", intent="improve", goal="life", scope="custom")
    assert custom["questions"] == vague["questions"][1:]
    invalid = _call("build_advice", intent="create", ascendancy="Imaginary", archetype="slams")
    assert invalid["status"] == "clarify" and len(invalid["questions"]) == 1
    route = dict(intent="create", ascendancy="Titan", archetype="Earthquake")
    capped = _call("build_advice", **route, budget_mode="capped", cap=0)
    assert len(capped["questions"]) == 2
    titan = _call("build_advice", **route, budget_mode="unlimited")
    assert titan["className"] == "Warrior" and "progression" not in titan["guides"]
    assert "aftershocks" in " ".join(titan["steps"])
    assert "Deadeye" not in json.dumps(titan)
    assert _call("export_build") == before and _call("build_info") == summary


def test_journey(engine):
    modules = {module.__name__.split(".")[-1] for module in TOOLSETS}
    assert {"toolset_advice", "toolset_catalog", "toolset_budget"} <= modules
    assert "build_advice" in app.INSTRUCTIONS and "wait" in app.INSTRUCTIONS
    starter = _call("build_advice", intent="create", ascendancy="deadeye", archetype="Lightning Arrow")
    assert starter["status"] == "ready" and starter["className"] == "Ranger"
    assert starter["budget"]["mode"] == "league_start"
    assert starter["steps"][1].startswith("Acts 2-3:")
    assert starter["steps"][2].startswith("Acts 4-6:")
    route = starter["guides"]["progression"]
    assert all(stage in route for stage in ("Act 1", "Acts 2", "Acts 4", "Endgame"))
    assert "vendor bow" in route and "fall back to direct shots" in route
    assert "Projectile and Beam" in starter["guides"]["combat"]
    arrow = starter["evidence"]["skills"]["skills"][0]
    assert arrow["weaponRequirements"] == "Bow" and arrow["tier"] == 1
    results = [_call(step["tool"], **step["args"]) for step in starter["next_calls"]]
    assert any(node["name"] == "Gathering Winds" for result in results for node in result.get("nodes", []))
    assert any(skill["name"] == "Lightning Rod" for result in results for skill in result.get("skills", []))

    root = ET.fromstring(engine.call("build_export")["xml"])
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
    ET.SubElement(group, "Gem", skillId="LightningArrowPlayer", level="2", quality="0", enabled="true")
    _call("load_build", source=ET.tostring(root, encoding="unicode"))
    before = _call("export_build")
    market = {"league": "Standard", "currency": "Exalted Orb"}
    upgrade = _call("build_advice", intent="improve", goal="boss damage", scope="quiver only",
                    budget_mode="capped", cap="10", **market)
    assert upgrade["status"] == "ready" and upgrade["current"] == _call("build_info")
    assert upgrade["evidence"]["loadout"] == _call("inspect_loadout")
    assert "Lightning Arrow" in json.dumps(upgrade["evidence"]["loadout"]["skills"])
    assert "quiver only" in upgrade["steps"][0] and "boss damage" in upgrade["steps"][0]
    assert "Stay within the agreed scope (quiver only)." in upgrade["steps"][0]
    assert "progression" not in upgrade["guides"]
    assert _call("get_stats", stats=["Life"])["values"]["Life"] > 0
    quote = dict(market, quantity=1, source="test listing", observed_at=datetime.now(timezone.utc).isoformat())
    basket = [dict(quote, name="Prior purchase", unit_price="3"), dict(quote, name="Quiver", unit_price="7")]
    assert _call("check_budget", purchases=basket, **upgrade["budget"])["status"] == "within_budget"
    basket[1]["unit_price"] = "8"
    assert _call("check_budget", purchases=basket, **upgrade["budget"])["status"] == "over_budget"
    assert "fallback" in " ".join(upgrade["steps"])
    assert _call("export_build") == before
