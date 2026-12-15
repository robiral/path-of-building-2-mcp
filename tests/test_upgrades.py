"""Single-slot replacements against a real PoB attack build."""

import asyncio
import json
from datetime import datetime, timezone
from xml.etree import ElementTree as ET

import pytest

from pob2_mcp import app
from pob2_mcp.server import server

pytestmark = pytest.mark.engine


def test_upgrades(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", className="Ranger", level=65)
    root = ET.fromstring(engine.call("build_export")["xml"])
    for index, (slot, raw) in enumerate([
        ("Weapon 1", "Rarity: NORMAL\nCrude Bow"),
        ("Ring 1", "Rarity: RARE\nOld Band\nIron Ring\n--------\n+10 to maximum Life"),
    ], 1):
        ET.SubElement(root.find("Items"), "Item", id=str(index)).text = raw
        root.find(f"Items/ItemSet/Slot[@name='{slot}']").set("itemId", str(index))
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
    ET.SubElement(group, "Gem", skillId="LightningArrowPlayer", level="2", quality="0", enabled="true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    before = engine.call("build_export")
    market = dict(league="Standard", currency="Exalted Orb")
    quote = dict(market, quantity=1, source="fixture", observed_at=datetime.now(timezone.utc).isoformat())

    def ring(name, life, price, extra=""):
        raw = f"Rarity: RARE\n{name}\nIron Ring\n--------\n+{life} to maximum Life{extra}"
        return dict(raw=raw, purchase=dict(quote, name=name, unit_price=price))

    candidates = [
        ring("Vital", 50, "7"), ring("Weak", 20, "1"), ring("Expensive", 90, "8"),
        ring("Frail", 5, "1", "\nAdds 20 to 40 Physical Damage to Attacks"),
        ring("Swift", 25, "5", "\nAdds 2 to 4 Physical Damage to Attacks"),
        ring("Unknown", 100, None), ring("Unsupported", 80, "1", "\n+55 to imaginary stat"),
        dict(raw="Rarity: NORMAL\nCrude Bow", purchase=dict(quote, name="Bow", unit_price="1")),
    ]
    prior = [dict(quote, name="Prior", unit_price="3")]

    def rank(**options):
        args = dict(market, slot="Ring 1", cap="10", candidates=candidates, prior_purchases=prior, **options)
        result = asyncio.run(server.call_tool("rank_upgrades", args))
        return json.loads(result.content[0].text)

    life = engine.call("calc_stats", stats=["Life"])["values"]["Life"]
    result = rank(floors={"Life": life + 10})
    assert result["baseline"]["Life"] == life and result["baseline"]["TotalDPS"] > 0
    assert [row["name"] for row in result["choices"]] == ["Vital", "Swift"], result
    vital, swift = result["choices"]
    assert vital["budget"]["known_subtotal"] == "10" and vital["deltas"]["Life"] > 0
    assert swift["deltas"]["TotalDPS"] > 0 and swift["deltas"]["Life"] > 0
    assert {row["name"]: row["reason"] for row in result["excluded"]} == {
        "Weak": "dominated", "Expensive": "over_budget", "Frail": "below_floor",
        "Unknown": "unknown", "Unsupported": "unsupported_mod", "Bow": "invalid_item",
    }
    missing = rank(damage_stat="NotAStat")
    assert not missing["choices"] and missing["excluded"][0]["missing"] == ["NotAStat"]
    assert engine.call("build_export") == before
    for row in result["choices"]:
        root.find("Items/Item[@id='2']").text = candidates[row["index"]]["raw"]
        engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
        equipped = engine.call("calc_stats", stats=["Life", "TotalDPS"])["values"]
        assert row["values"]["Life"] == equipped["Life"] == life + row["deltas"]["Life"]
        assert row["values"]["TotalDPS"] == pytest.approx(equipped["TotalDPS"], abs=0.01)
