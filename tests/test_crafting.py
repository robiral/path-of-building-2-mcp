"""Native crafting and validation against the pinned PoB engine."""

import asyncio
import json

import pytest

from conftest import lua_exec
from pob2_mcp import app, toolset_crafting
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def crafting(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    lua_exec(engine, """
        for _, name in ipairs({"pools", "crafting"}) do
            if not POBMCP[name] then
                for method, handler in pairs(dofile(POBMCP_API_DIR .. "/" .. name .. ".lua")) do
                    POBMCP.handlers[method] = handler
                end
            end
        end
    """)
    engine.call("build_new", className="Ranger", level=1)
    before = engine.call("build_export")
    history = engine.call("build_info")["historyDepth"]
    yield engine.call
    assert engine.call("build_export") == before
    assert engine.call("build_info")["historyDepth"] == history


def test_conflict(crafting):
    life = {"id": "IncreasedLife4"}
    mana = {"id": "IncreasedMana1"}
    jewel = [{"id": name} for name in ("JewelAreaofEffect", "JewelArmourBreak", "JewelAttackDamage")]
    for changes in (
        dict(affixes=[life, {"id": "IncreasedLife1"}]),
        dict(rarity="magic", affixes=[life, mana]),
        dict(base="Ruby", affixes=jewel),
        dict(base="Crude Bow"),
        dict(base="Unknown Ring"),
        dict(item_level=23),
        dict(item_level=101),
        dict(rarity="unique"),
        dict(affixes=[dict(life, roll=-0.1)]),
        dict(affixes=[dict(life, roll=1.1)]),
        dict(affixes=[{"id": "HandWrapsIncreasedLife4"}]),
        dict(base="Lament Amulet"),
        dict(base="Lament Amulet", variant=999),
    ):
        spec = dict(base="Iron Ring", item_level=80, rarity="rare", affixes=[life]) | changes
        assert crafting("validate_item", **spec)["status"] == "invalid", spec
        with pytest.raises(PobError):
            crafting("craft_item", **spec)
    ruby = crafting("craft_item", base="Ruby", item_level=80, rarity="rare", affixes=jewel[:2])
    assert ruby["limits"]["prefix"] == 2
    assert crafting("validate_item", raw=ruby["raw"])["valid"] is True
    amulet = crafting("craft_item", base="Lament Amulet", item_level=80, rarity="rare",
                      affixes=[{"id": "IncreasedSpirit1"}], variant=2)
    assert "Grants Skill: Level 1 Herald of Ash" in amulet["implicits"]
    assert crafting("validate_item", raw=amulet["raw"])["variant"] == 2


def test_roll(crafting):
    def call(name, **args):
        result = asyncio.run(toolset_crafting.server.call_tool(name, args))
        return json.loads(result.content[0].text)

    life = dict(id="IncreasedLife4", roll=1)
    spec = dict(base="Iron Ring", item_level=24, rarity="magic", affixes=[life, dict(id="FireResist1", roll=0)])
    ring = call("craft_item", **spec)
    assert "+59 to maximum Life" in ring["lines"]
    assert "+6% to Fire Resistance" in ring["lines"]
    assert ring["implicits"] == ["Adds 1 to 4 Physical Damage to Attacks"]
    assert ring["affixes"][0]["group"] == "IncreasedLife"
    assert call("validate_item", **spec) == ring
    raw = ring["raw"]
    assert call("validate_item", raw=raw.replace("\n", "\r\n")) == ring
    for old, new in (("+59", "+58"), ("1 to 4", "1 to 8"), ("range:1", "range:0"), ("Level: 24", "Level: 23")):
        assert call("validate_item", raw=raw.replace(old, new))["status"] == "invalid"
    for pasted in ("Rarity: MAGIC\nIron Ring\n+59 to maximum Life", raw + "\nCorrupted",
                   raw + "\n{custom}+3 to maximum Mana"):
        result = call("validate_item", raw=pasted)
        assert result["status"] == "unknown" and result["valid"] is None
    rare = crafting("craft_item", base=ring["baseId"], item_level=80, rarity="rare",
                    affixes=[dict(life, roll=0.12345), dict(id="IncreasedMana1")])
    assert [row["roll"] for row in rare["affixes"]] == [0.12345, 0.5]
    assert crafting("validate_item", raw=rare["raw"]) == rare
