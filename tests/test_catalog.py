"""Catalog tools exercised through the real PoB engine."""

import asyncio
import json
from xml.etree import ElementTree as ET

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp import app, toolset_catalog

pytestmark = pytest.mark.engine


@pytest.fixture
def catalog(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", className="Ranger", ascendancy="Deadeye")
    return engine


def call(tool, **kwargs):
    return json.loads(asyncio.run(tool(**kwargs)))


def test_skills(catalog):
    search = toolset_catalog.search_skills
    before = catalog.call("build_info")
    result = call(search, query="lightning ARROW", tag="Projectile", max_tier=1, gem_level=2)
    arrow = result["skills"][0]
    assert arrow["name"] == "Lightning Arrow" and arrow["variantId"] == "LightningArrow"
    assert arrow["tier"] == 1 and arrow["levelRequirement"] == 3
    assert arrow["weaponRequirements"] == "Bow" and arrow["costs"]["Mana"] == 7
    assert "beams" in arrow["description"] and "Unknown" in result["acquisition"]
    assert call(search, query="Gas Grenade", max_tier=4)["skills"] == []
    grenade = call(search, query="Gas Grenade", max_tier=5)["skills"][0]
    assert grenade["cooldown"] == 3 and grenade["attackSpeedPercentOfBase"] == 75
    assert call(search, query="Skeletal Arsonist", gem_level=1)["skills"][0]["spiritReservationFlat"] == 90
    assert call(search, query=".*[")["skills"] == []
    assert call(search, query="Lightning Arrow", tag="minion")["skills"] == []
    bounded = call(search, limit=2)
    assert bounded["total"] > len(bounded["skills"]) == 2
    assert bounded == call(search, limit=2)
    assert catalog.call("build_info") == before


def test_nodes(catalog):
    before = catalog.call("build_info")
    result = call(toolset_catalog.ascendancy_nodes, ascendancy="deadEYE")
    assert result["className"] == "Ranger"
    nodes = {node["name"]: node["stats"] for node in result["nodes"]}
    assert "Gain Tailwind on Skill use" in nodes["Gathering Winds"]
    abyssal = call(toolset_catalog.ascendancy_nodes, ascendancy="Abyssal Lich")
    names = {node["name"] for node in abyssal["nodes"]}
    assert {"Steward of Kulemak", "Incessant Cacophony"} <= names
    assert "Price of Power" not in names
    with pytest.raises(ToolError, match="Unknown ascendancy"):
        call(toolset_catalog.ascendancy_nodes, ascendancy="imaginary")
    assert catalog.call("build_info") == before


def test_loadout(catalog):
    assert call(toolset_catalog.inspect_loadout)["items"] == []
    root = ET.fromstring(catalog.call("build_export")["xml"])
    ring = ET.SubElement(root.find("Items"), "Item", id="1")
    ring.text = "Rarity: RARE\nStorm Band\nIron Ring\n--------\n+30 to maximum Life"
    root.find("Items/ItemSet/Slot[@name='Ring 1']").set("itemId", "1")
    skill = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
    ET.SubElement(skill, "Gem", skillId="LightningArrowPlayer", level="2", quality="0", enabled="true")
    catalog.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    before = catalog.call("build_export")
    loadout = call(toolset_catalog.inspect_loadout)
    item = loadout["items"][0]
    assert item["slot"] == "Ring 1" and "Storm Band" in item["name"]
    assert "+30 to maximum Life" in item["mods"]
    assert any(node["name"] == "Deadeye" and node["id"] == 46990 for node in loadout["passives"])
    gems = [gem for group in loadout["skills"] for gem in group["gems"]]
    assert any(gem["name"] == "Lightning Arrow" and gem["level"] == 2 for gem in gems)
    assert catalog.call("build_export") == before
