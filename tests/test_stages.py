"""Exercise an offline skill transition and a quoted upgrade through MCP."""

import asyncio
import json
from datetime import datetime, timezone
from xml.etree import ElementTree as ET

import pytest

from pob2_mcp import app, market
from pob2_mcp.server import server

pytestmark = pytest.mark.engine


def _call(tool, **args):
    result = asyncio.run(server.call_tool(tool, args))
    assert not result.is_error, result.content
    return json.loads(result.content[0].text)


def test_stages(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", className="Sorceress", ascendancy="Stormweaver", level=55)
    root = ET.fromstring(engine.call("build_export")["xml"])
    ET.SubElement(root.find("Items"), "Item", id="1").text = "Rarity: NORMAL\nIron Ring"
    root.find("Items/ItemSet/Slot[@name='Ring 1']").set("itemId", "1")
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
    ET.SubElement(group, "Gem", skillId="CometPlayer", level="11", quality="0", enabled="true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    before = _call("export_build")
    fetched = []
    now = datetime.now(timezone.utc).isoformat()

    def fetch(url):
        fetched.append(url)
        return market.Snapshot([{"id": "Season"}, {"id": "Standard"}], url, now, 0, None)

    monkeypatch.setattr(market, "_fetch", fetch)
    vague = _call("build_advice", intent="improve")
    assert vague["status"] == "clarify" and len(vague["questions"]) == 2
    create = dict(intent="create", ascendancy="Stormweaver", archetype="Comet")
    route = _call("build_advice", **create)["evidence"]["route"]
    assert [s["stage"] for s in route["stages"]] == [f"Act {i}" for i in range(1, 7)] + ["Endgame"]
    assert [s["resistance_penalty"] for s in route["stages"]] == list(range(0, -61, -10))
    assert {s["name"] for s in route["starters"]} == {"Frost Bomb", "Ice Nova"}
    assert all(term in route["switch"] for term in ("Comet", "tier 11", "41", "Ice Nova", "2.4s", "67 Mana"))
    assert "wand" in route["stages"][1]["action"] and "mana" in route["stages"][3]["action"]
    nodes = _call("ascendancy_nodes", ascendancy="Stormweaver")["nodes"]
    assert route["trial_candidates"] and all(node in nodes for node in route["trial_candidates"])
    capped = dict(create, budget_mode="capped", currency="Exalted Orb", cap=10)
    discovery = _call("build_advice", **capped)
    assert discovery["status"] == "discover_league" and not fetched
    current = _call(discovery["next_calls"][0]["tool"])["current"]
    assert current == "Season" and fetched == [market.ROOT + "leagues"]
    plan = _call("build_advice", **capped, league=current)
    assert plan["budget"]["league"] == current and "progression" not in plan["guides"]
    assert "prior purchases" in plan["evidence"]["route"]["budget_gate"]
    assert "Act 6" in plan["guides"]["stages"] and "create_loadout" in plan["guides"]["stages"]
    explicit = _call("build_advice", **capped, league="Standard")
    assert explicit["budget"]["league"] == "Standard" and len(fetched) == 1
    assert _call("export_build") == before
    _rank_ring(plan["budget"], now)
    assert _call("export_build") == before


def _rank_ring(budget, now):
    manual = _call("lookup_price", category="Rare", league=budget["league"], name="Iron Ring")
    assert manual["status"] == "manual" and manual["trade_url"].endswith("/Season")
    quote = dict(league=budget["league"], currency=budget["currency"], quantity=1,
                 source=manual["trade_url"], observed_at=now)
    prior = dict(quote, name="Boots", unit_price=3)
    candidates = [
        dict(raw=f"Rarity: RARE\n{name}\nIron Ring\n--------\n+{life} to maximum Life",
             purchase=dict(quote, name=name, unit_price=price))
        for name, life, price in [("Vital Loop", 45, 7), ("Gold Loop", 55, 8)]
    ]
    life = _call("get_stats", stats=["Life"])["values"]["Life"]
    ranked = _call("rank_upgrades", slot="Ring 1", candidates=candidates, prior_purchases=[prior],
                   floors={"Life": life}, **{k: budget[k] for k in ("league", "currency", "cap")})
    assert ranked["baseline"]["TotalDPS"] > 0
    choice, = ranked["choices"]
    assert choice["name"] == "Vital Loop" and choice["deltas"]["Life"] > 0
    assert choice["budget"]["known_subtotal"] == "10"
    assert ranked["excluded"][0]["reason"] == "over_budget"
