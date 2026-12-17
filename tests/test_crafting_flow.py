"""Exercise registered crafting tools and autonomous generation with native PoB calculations."""

import asyncio
import json

import pytest

from conftest import lua_exec
from pob2_mcp import app, codes
from pob2_mcp.server import server

pytestmark = pytest.mark.engine


def call(tool, **args):
    result = asyncio.run(server.call_tool(tool, args))
    assert not result.is_error, result.content
    return json.loads(result.content[0].text)


def state(engine):
    return engine.call("build_export"), engine.call("build_info")["historyDepth"], engine.call("loadout_list")


@pytest.fixture
def current(engine, monkeypatch, request):
    restore = lua_exec(engine, """
        local U = POBMCP.util
        local history, build = U.history, U.build()
        U.history = {}
        return function() U.history, U.main().modes.BUILD = history, build end
    """)
    request.addfinalizer(lambda: engine._executor.submit(restore).result())
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", className="Ranger", level=90)
    call("assemble_build", equipment={"items": [{"slot": "Weapon 1", "raw": "Rarity: NORMAL\nCrude Bow"}]},
         gems={"skill": "Lightning Arrow", "supports": []})
    engine.call("loadout_create", name="Current", resistancePenalty=0)
    engine.call("build_load_xml", **engine.call("build_export"))
    return engine


def test_flow(current):
    before = state(current)
    base = "Iron Ring"
    assert call("get_implicits", base=base)["lines"]
    spec = dict(base=base, item_level=65)
    pool = call("get_mod_pool", **spec, group="IncreasedLife")
    life = next(row for row in pool["mods"] if row["id"] == "IncreasedLife4")
    spec["affixes"] = [dict(id=life["id"], roll=1)]
    assert call("validate_item", **spec)["valid"]
    craft = call("craft_item", **spec)
    assert "+59 to maximum Life" in craft["raw"]
    assert call("validate_item", raw=craft["raw"])["valid"]
    cost = call("estimate_crafting_cost", base=base, item_level=1, rarity="magic",
                affixes=[dict(id="CastSpeedJewellery1")], league="Standard", currency="Exalted Orb",
                steps=[dict(operation="add_affix", target_id="IncreasedLife1",
                            materials=[dict(name="Orb of Augmentation", quantity=1)])], restart_materials=[])
    assert cost["probability"] is None and cost["budget"] == "unknown"
    result = call("optimize_item", **spec, slot="Ring 1", max_affixes=2, max_trials=50, finalists=2)
    assert result["improved"] and "+59 to maximum Life" in result["raw"]
    assert state(current) == before
    call("assemble_build", equipment={"items": [dict(slot="Ring 1", raw=result["raw"])]})
    measured = call("combat_report", floors=result["floors"])
    assert measured["sustainedDPS"] == pytest.approx(result["measured"]["sustainedDPS"])
    assert measured["sustainedDPS"] > result["baseline"]["sustainedDPS"]
    assert call("undo")["undone"] == "assemble build"
    assert state(current) == before


def test_generation(current):
    before = state(current)
    result = call("generate_build", ascendancy="Deadeye", skill="Lightning Arrow")
    assert state(current) == before
    assert result["status"] == "complete", result["failures"]
    assert result["purchases"] == [] and result["acquisition"] == "unknown"
    end = result["stages"][-1]
    search = end["optimization"]
    assert 1 < search["coverage"]["screened"] <= 60
    assert 0 < search["coverage"]["measured"] == len(search["trials"]) <= 3
    assert search["accepted"] and search["recheckedDPS"] > search["baselineDPS"]
    current.call("build_load_xml", xml=codes.decode(end["code"]))
    assert len(current.call("loadout_list")["loadouts"]) == 7
    actual = call("combat_report", floors=end["floors"])
    assert actual["sustainKnown"] and not actual["floorFailures"]
    assert actual["sustainedDPS"] == pytest.approx(search["recheckedDPS"])
    loadout = current.call("catalog_loadout")
    ring = next(item for item in loadout["items"] if item["slot"] == search["slot"])
    crafted = call("craft_item", base=search["base"], item_level=search["itemLevel"],
                   affixes=[dict(id=a["id"], roll=a["roll"]) for a in search["affixes"]])
    assert set(crafted["lines"]) <= set(ring["mods"])
