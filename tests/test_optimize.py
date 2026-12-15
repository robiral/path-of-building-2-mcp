"""Verify crafted replacements against an independently equipped PoB build."""

import asyncio
import json

import pytest

from conftest import lua_exec
from pob2_mcp import app, toolset_optimize
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def ranger(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    lua_exec(engine, """
        for _, name in ipairs({"pools", "crafting", "optimize"}) do
            if not POBMCP[name] then
                for method, handler in pairs(dofile(POBMCP_API_DIR .. "/" .. name .. ".lua")) do
                    POBMCP.handlers[method] = handler
                end
            end
        end
    """)
    engine.call("build_new", className="Ranger", level=90)
    engine.call("assembly_apply", equipment={"items": [{"slot": "Weapon 1", "raw": "Rarity: NORMAL\nCrude Bow"}]},
                gems={"skill": "Lightning Arrow", "supports": []})
    engine.call("loadout_create", name="Trials", resistancePenalty=0)
    return engine


def search(engine, **options):
    def state():
        return (engine.call("build_export"), engine.call("build_info")["historyDepth"], engine.call("loadout_list"))

    before = state()
    args = dict(slot="Ring 1", base="Iron Ring", item_level=65, max_affixes=2, max_trials=50, finalists=2)
    try:
        result = asyncio.run(toolset_optimize.server.call_tool("optimize_item", args | options))
        assert not result.is_error, result.content
        return json.loads(result.content[0].text)
    finally:
        assert state() == before


def test_gain(ranger):
    required = dict(id="IncreasedLife4", roll=1)
    result = search(ranger, affixes=[required])
    assert result["improved"], result["trials"]
    assert len(result["affixes"]) == 2
    assert result["affixes"][0].items() >= required.items()
    assert "+59 to maximum Life" in result["raw"]
    assert result["deltas"]["Life"] == 61
    assert 1 < result["coverage"]["screened"] <= 50
    assert result["coverage"]["truncated"] and len(result["trials"]) == 2
    assert result["baseline"]["sustainedDPS"] > 0
    assert ranger.call("validate_item", raw=result["raw"])["valid"]
    ranger.call("assembly_apply", equipment={"items": [{"slot": "Ring 1", "raw": result["raw"]}]})
    actual = ranger.call("combat_report", enemy="boss", floors=result["floors"])
    assert actual["states"][0]["native"]["Life"] - result["baseline"]["states"][0]["native"]["Life"] == 61
    assert actual["sustainKnown"] and not actual["floorFailures"]
    for key in ("sustainedDPS", "burstDPS"):
        assert actual[key] == pytest.approx(result["measured"][key])
        assert actual[key] - result["baseline"][key] == pytest.approx(result["deltas"][key])
    assert result["deltas"]["sustainedDPS"] > 0
    again = search(ranger, affixes=[required])
    assert not again["improved"] and "raw" not in again


def test_floor(ranger):
    result = search(ranger, floors={"Life": 1000000}, max_trials=7, finalists=1)
    assert not result["improved"] and "raw" not in result
    assert result["coverage"]["screened"] == 7
    assert "Life below floor" in result["trials"][0]["reason"]
    before = ranger.call("build_export"), ranger.call("build_info")["historyDepth"]
    for options in (dict(slot="Boots"), dict(slot="Invalid"), dict(max_trials=101),
                    dict(max_affixes=1, affixes=[dict(id="IncreasedLife4"), dict(id="FireResist1")])):
        with pytest.raises(PobError):
            ranger.call("optimize_item", **(dict(base="Iron Ring", slot="Ring 1", item_level=65) | options))
        assert (ranger.call("build_export"), ranger.call("build_info")["historyDepth"]) == before
