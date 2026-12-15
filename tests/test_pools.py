"""Modifier eligibility and implicit data through the live PoB engine."""

import asyncio
import json

import pytest
from conftest import lua_exec
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp import app, toolset_pools

pytestmark = pytest.mark.engine


@pytest.fixture
def browse(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    lua_exec(engine, """
        if not POBMCP.handlers.get_mod_pool then
            for name, handler in pairs(dofile(POBMCP_API_DIR .. "/pools.lua")) do
                POBMCP.handlers[name] = handler
            end
        end
    """)
    engine.call("build_new", className="Ranger", level=1)
    before = engine.call("build_export")
    depth = engine.call("build_info")["historyDepth"]

    def call(**args):
        return json.loads(asyncio.run(toolset_pools.get_mod_pool(**args)))

    yield call
    assert engine.call("build_export") == before
    assert engine.call("build_info")["historyDepth"] == depth


def test_pool_level(browse):
    low = browse(base="Iron Ring", item_level=10, group="Strength")
    assert [row["id"] for row in low["mods"]] == ["Strength1"]
    args = dict(base=low["baseId"], item_level=11, kind="suffix", group="Strength", tag="attribute", limit=1)
    high = browse(**args)
    assert high["total"] == 2 and high["baseType"] == "Ring" and "ring" in high["baseTags"]
    row = high["mods"][0]
    assert row["id"] == "Strength2" and row["tier"] < low["mods"][0]["tier"]
    assert row["weight"] == 1 and row["stats"] and not high["nativeWeightUsable"]
    assert row["ranges"] == [{"line": 1, "min": 9, "max": 12}]
    assert browse(**args, offset=1)["mods"] == low["mods"]
    assert browse(**args, offset=2)["mods"] == []
    assert browse(base="Ruby")["limits"] == {"prefix": 2, "suffix": 2, "total": 4}
    assert browse(base="Dusk Ring")["limits"]["prefix"] == 4
    existing = toolset_pools.ExistingAffix(id="Strength1")
    rare = browse(base="Iron Ring", affixes=[existing], group="Strength")
    assert not rare["mods"] and rare["affixes"][0]["roll"] == 0.5
    magic = browse(base="Iron Ring", rarity="magic", affixes=[existing])
    assert magic["mods"] and all(mod["kind"] == "prefix" for mod in magic["mods"])
    with pytest.raises(ToolError, match="Duplicate"):
        browse(base="Iron Ring", affixes=[existing, existing])
    with pytest.raises(ToolError, match="Ineligible"):
        browse(base="Crude Bow", affixes=[existing])
    wand = dict(base="Attuned Wand", query="GlobalPhysicalSpellGemsLevelWeaponPrefix4")
    assert browse(base="Withered Wand", query=wand["query"])["total"] == 0
    assert browse(**wand)["total"] == 1
    ignite = toolset_pools.ExistingAffix(id="IgniteChanceIncrease1")
    assert browse(**wand, affixes=[ignite])["total"] == 0


def test_implicit(browse):
    ring = json.loads(asyncio.run(toolset_pools.get_implicits("Ruby Ring")))
    assert ring["lines"] == ["+(20-30)% to Fire Resistance"]
    assert not ring["variantRequired"]
    amulet = json.loads(asyncio.run(toolset_pools.get_implicits("Lament Amulet")))
    assert amulet["variantRequired"] and amulet["variants"][0] == "Arctic Armour"
    assert any("{variant:1}" in line for line in amulet["lines"])
    with pytest.raises(ToolError, match="Ambiguous"):
        browse(base="Two-Stone Ring")
    bases = browse(query="Two-Stone Ring")["bases"]
    assert len({row["baseId"] for row in bases}) == 3
    assert browse(base=bases[0]["baseId"])["base"] == "Two-Stone Ring"
    normal = asyncio.run(toolset_pools.full_pool("Iron Ring", 100, "rare", []))
    ids = {mod["id"] for mod in normal["mods"]}
    assert len(ids) == normal["total"] > 100
    for source in ("corruption", "desecration", "essence"):
        assert source in ring["alternativeSources"]
        special = browse(base="Iron Ring", source=source, limit=100)
        assert special["limitations"] and {mod["id"] for mod in special["mods"]} - ids
    assert browse(base="Crude Bow", source="rune")["mods"]
    assert not browse(base="Ruby", source="rune")["mods"]
