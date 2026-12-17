"""Breach-only affixes stay outside normal draws and item specifications."""

import asyncio
import json
from collections import Counter

import pytest
from conftest import lua_exec

from pob2_mcp import app, toolset_pools
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def ranger(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", className="Ranger", level=90)
    before = engine.call("build_export")
    depth = engine.call("build_info")["historyDepth"]
    yield engine
    assert engine.call("build_export") == before
    assert engine.call("build_info")["historyDepth"] == depth


def test_breach_research(ranger):
    args = dict(base="Iron Ring", item_level=90)
    normal = asyncio.run(toolset_pools.full_pool("Iron Ring", 90, "rare", []))
    assert normal["total"] == 203
    assert "breach" in ranger.call("get_implicits", base="Iron Ring")["alternativeSources"]
    breach = json.loads(asyncio.run(toolset_pools.get_mod_pool(**args, source="breach", limit=100)))
    assert Counter(row["spawnTag"] for row in breach["mods"]) == {
        "genesis_tree_caster": 43, "genesis_tree_minion": 36,
    }
    assert {row["id"] for row in normal["mods"]}.isdisjoint(row["id"] for row in breach["mods"])
    assert "SpellDamageRing8" in {row["id"] for row in breach["mods"]}
    assert ranger.call("get_mod_pool", base="Iron Ring", item_level=81, source="breach")["total"] < 79
    assert not ranger.call("get_mod_pool", base="Crude Bow", source="breach")["mods"]


def test_breach_spec(ranger):
    args = dict(base="Iron Ring", item_level=90, affixes=[{"id": "SpellDamageRing8"}])
    assert ranger.call("validate_item", **args)["status"] == "invalid"
    for method in ("get_mod_pool", "craft_item", "optimize_item"):
        with pytest.raises(PobError, match="Ineligible normal affix"):
            ranger.call(method, slot="Ring 1", **args)
    args["affixes"] = [{"id": "IncreasedEnergyShield1"}]
    assert ranger.call("validate_item", **(args | {"base": "Gold Amulet"}))["valid"]
    assert not ranger.call("validate_item", **(args | {"base": "Heavy Belt"}))["valid"]


def test_native_spawn_partition(ranger):
    classes = lua_exec(ranger, """
        local seen = {}
        for id, base in pairs(POBMCP.util.build().data.itemBases) do
            local ordinary, tagged = {}, false
            for key, value in pairs(base.tags) do
                if key:find("^genesis_tree_") then tagged = true else ordinary[key] = value end
            end
            if tagged and not base.hidden then
                seen[base.type] = true
                local args = { base = id, item_level = 100 }
                local function index(source)
                    args.source = source
                    local rows = {}
                    for _, row in ipairs(POBMCP.handlers.get_mod_pool(args).mods) do rows[row.id] = true end
                    return rows
                end
                local normal, breach = index("normal"), index("breach")
                local item = new("Item")
                item.requirements = {}
                item:SetBase(base)
                for key, mod in pairs(item.affixes) do
                    if (mod.type == "Prefix" or mod.type == "Suffix") and mod.level <= 100 then
                        local native = item:GetModSpawnWeight(mod) > 0
                        local eligible = item.GetModSpawnWeight({base = {tags = {}}}, mod, ordinary) > 0
                        assert((normal[key] or false) == eligible, id .. " normal " .. key)
                        assert((breach[key] or false) == (native and not eligible), id .. " breach " .. key)
                    end
                end
            end
        end
        return table.concat(POBMCP.util.sortedKeys(seen), ",")
    """)
    assert classes == b"Belt,Body Armour,Ring"
