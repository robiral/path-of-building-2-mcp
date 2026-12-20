"""Verify multi-endgame progression stages, quest passive books and post-passive base upgrade wiring."""

import asyncio
import json
from pathlib import Path
from unittest.mock import Mock

import pytest
from conftest import lua_exec
from lupa.luajit21 import LuaRuntime
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp import app, codes, toolset_assembly, toolset_generate
from pob2_mcp.engine import PobError
from pob2_mcp.server import server
from pob2_mcp.toolset_generate import Progression, Upgrade, _quest_points, _schedule

_QUEST_CASES = [
    (1, 12, 4, 15),
    (2, 25, 6, 30),
    (2, 28, 8, 35),
    (3, 38, 10, 47),
    (4, 50, 12, 61),
    (5, 60, 16, 75),
    (6, 62, 22, 83),
    (6, 64, 24, 87),
    (6, 65, 24, 88),
    (7, 75, 24, 98),
    (8, 82, 24, 105),
    (9, 90, 24, 113),
    (10, 100, 24, 123),
]


def test_legacy_schedule_unchanged():
    route = _schedule(None, None, None)
    assert len(route) == 7
    assert [r["name"] for r in route] == [f"Act {i}" for i in range(1, 7)] + ["Endgame"]
    assert [r["level"] for r in route] == [12, 25, 38, 50, 60, 65, 90]
    assert [r["points"] for r in route] == [11, 24, 37, 49, 59, 64, 89]
    assert [r["penalty"] for r in route] == [0, -10, -20, -30, -40, -50, -60]
    legacy_keys = {"stage", "name", "level", "penalty", "points", "ascendancyPoints", "floors", "incursionLimbs"}
    assert all(set(r.keys()) == legacy_keys for r in route)


def test_endgame_tier_schedules_and_overrides():
    r90 = _schedule(90, None, None, endgame_tiers=True)
    assert [r["name"] for r in r90] == [
        "Act 1", "Act 2", "Act 3", "Act 4", "Act 5", "Act 6", "Early Maps", "Mid Maps", "T15 Pinnacle",
    ]
    assert [r["level"] for r in r90] == [12, 25, 38, 50, 60, 65, 75, 82, 90]
    assert [r["itemLevel"] for r in r90[6:]] == [75, 79, 82]
    assert [r["maxAffixes"] for r in r90[6:]] == [4, 5, 6]
    assert [r["penalty"] for r in r90] == [0, -10, -20, -30, -40, -50, -60, -60, -60]
    assert [r["isEndgame"] for r in r90] == [False] * 8 + [True]
    assert r90[6]["floors"] == {"Life": 750, "FireResist": 75, "ColdResist": 75, "LightningResist": 75, "ChaosResist": 0}
    assert r90[7]["floors"] == {"Life": 820, "FireResist": 75, "ColdResist": 75, "LightningResist": 75, "ChaosResist": 35}
    assert r90[8]["floors"] == {"Life": 900, "FireResist": 75, "ColdResist": 75, "LightningResist": 75, "ChaosResist": 75}
    assert r90[-1]["expectedPenalties"] == {r["name"]: r["penalty"] for r in r90}

    r92 = _schedule(92, None, None, endgame_tiers=True)
    assert len(r92) == 9 and r92[-1]["name"] == "T15 Pinnacle" and r92[-1]["level"] == 92
    assert r92[-1]["itemLevel"] == 82 and r92[-1]["isEndgame"] is True

    for target in (95, 100):
        route = _schedule(target, None, None, endgame_tiers=True)
        assert len(route) == 10 and route[-1]["name"] == "Chase" and route[-1]["level"] == target
        assert route[-1]["itemLevel"] == 84 and route[-1]["maxAffixes"] == 6 and route[-1]["penalty"] == -60
        assert [r["isEndgame"] for r in route] == [False] * 9 + [True]
        assert route[-1]["expectedPenalties"] == {r["name"]: r["penalty"] for r in route}

    for target, last_name, count, ilvl in [
        (70, "Early Maps", 7, 70),
        (75, "Early Maps", 7, 75),
        (80, "Mid Maps", 8, 79),
        (82, "Mid Maps", 8, 79),
        (85, "T15 Pinnacle", 9, 82),
        (50, "Act 4", 4, 50),
    ]:
        route = _schedule(target, None, None, endgame_tiers=True)
        levels = [r["level"] for r in route]
        assert len(route) == count and route[-1]["name"] == last_name and levels[-1] == target
        assert levels == sorted(levels) and len(set(levels)) == len(levels)
        assert route[-1]["itemLevel"] == ilvl

    overridden = _schedule(
        90,
        [Progression(stage=8, floors={"ChaosResist": 20})],
        {"ChaosResist": 50, "FireResist": 78},
        endgame_tiers=True,
    )
    assert overridden[6]["floors"]["ChaosResist"] == 50 and overridden[6]["floors"]["FireResist"] == 78
    assert overridden[7]["floors"]["ChaosResist"] == 20 and overridden[7]["floors"]["FireResist"] == 78
    assert overridden[8]["floors"]["ChaosResist"] == 50


def test_schema_and_quest_points_python():
    for stage, level, earned_quest, total_cap in _QUEST_CASES:
        assert _quest_points(stage, level) == earned_quest
        assert level - 1 + earned_quest == total_cap

    r100 = _schedule(100, None, None, endgame_tiers=True, include_quest_points=True)
    assert [r["points"] for r in r100] == [15, 30, 47, 61, 75, 88, 98, 105, 113, 123]
    assert all(r["includeQuestPoints"] is True for r in r100)

    r62 = _schedule(62, None, None, endgame_tiers=True, include_quest_points=True)
    assert r62[-1]["stage"] == 6 and r62[-1]["level"] == 62 and r62[-1]["points"] == 83

    with pytest.raises(ToolError, match="allows at most 89"):
        _schedule(90, [Progression(stage=9, points=90)], None, endgame_tiers=True, include_quest_points=False)

    assert Progression(stage=10, points=123).points == 123
    assert toolset_assembly.Passives(stage=10, includeQuestPoints=True).includeQuestPoints is True
    assert Upgrade(stage=10, slot="Ring 1", raw="raw", purchase=dict(
        name="Ring", quantity=1, league="Standard", currency="Exalted Orb",
        source="fixture", observed_at="2026-01-01T00:00:00Z", unit_price="1",
    )).stage == 10


def test_simulated_endgame_tiers_verify_and_fallback(monkeypatch):
    sets = []
    measured = {}

    async def acall(method, **args):
        if method == "generate_stage":
            sets.append(dict(name=args["name"], resistancePenalty=args["penalty"]))
            combat = dict(sustainedDPS=10, states=[dict(sustain=dict(sustainable=True))])
            measured.update(level=args["level"], active=args["name"], skill="Spark", points={}, stats={},
                            ascendancy=args["ascendancy"], combat=combat, failures=[])
            return dict(measured, equipment=dict(items=[]), passives=dict(nodes=[]), trials=[{}],
                        gems=dict(groups=[dict(skill="Spark", supports=[])]))
        return {
            "build_export": dict(xml="<PathOfBuilding/>", name="Test"),
            "build_load_xml": None,
            "generate_measure": measured,
            "catalog_loadout": dict(items=[], passives=[], skills=[dict(main=True, gems=[dict(name="Spark", enabled=True)])]),
            "loadout_list": dict(loadouts=sets, active=measured.get("active"), sharedLevel=measured.get("level")),
        }[method]

    factory = Mock()
    factory.return_value.acall = acall
    monkeypatch.setattr(app.engines, "get", Mock())
    monkeypatch.setattr(toolset_generate, "PobEngine", factory)

    ok = json.loads(asyncio.run(toolset_generate.generate_build(
        "Stormweaver", "Spark", target_level=95, endgame_tiers=True, include_quest_points=True,
    )))
    assert ok["status"] == "complete", ok["failures"]
    assert len(ok["stages"]) == 10 and ok["stages"][-1]["name"] == "Chase"

    sets.clear()
    gated = json.loads(asyncio.run(toolset_generate.generate_build(
        "Stormweaver", "Arc", target_level=95, endgame_tiers=True,
    )))
    assert gated["status"] == "partial"
    assert len(gated["stages"]) == 10
    assert all(stage["verified"] for stage in gated["stages"][:-1])
    assert gated["stages"][-1]["failures"] == ["Requested skill unavailable at Endgame"]


def test_progression_lua_stages_8_to_10_and_item_level():
    lua = LuaRuntime()
    lua.execute("""
        POBMCP = {
            util = { build = function() end, transaction = function(_, fn) return fn() end },
            handlers = { equipment_slots = function() return { slots = {} } end },
            utilitySlots = function() return { recommendations = {} } end,
            optimize = function(args)
                return { coverage = { maxAffixes = args.max_affixes, itemLevel = args.item_level } }
            end,
        }
    """)
    source = Path(toolset_generate.__file__).parent / "lua/api/progression.lua"
    progress = lua.execute(source.read_text(encoding="utf-8"))
    probe = lua.eval("""function(progress, stage, budgetMode, maxAffixes, level, itemLevel)
        local best = { failures = {}, combat = { sustainedDPS = 1 } }
        local run = progress(nil, function() return best end)
        local args = { stage = stage, budgetMode = budgetMode, maxAffixes = maxAffixes,
            level = level, itemLevel = itemLevel }
        local result = run(args, best, { items = { { slot = "Helmet" } } })
        local row = result.optimizations[1]
        return row.coverage.maxAffixes, row.coverage.itemLevel, row.itemLevel
    end""")
    assert [probe(progress, st, "league_start", None, 90, None)[0] for st in range(1, 11)] == [
        3, 3, 3, 4, 4, 4, 4, 5, 6, 6,
    ]
    assert probe(progress, 7, "league_start", 5, 75, 72) == (5, 72, 72)
    assert probe(progress, 9, "league_start", 6, 90, 82) == (6, 82, 82)
    assert probe(progress, 10, "league_start", None, 95, 84) == (6, 84, 84)


@pytest.mark.engine
def test_multi_endgame_and_quest_points(engine, monkeypatch):
    r90 = _schedule(90, None, None, endgame_tiers=True, include_quest_points=True)
    r100 = _schedule(100, None, None, endgame_tiers=True, include_quest_points=True)
    assert len(r90) == 9 and r90[-1]["name"] == "T15 Pinnacle" and r90[-1]["points"] == 113
    assert len(r100) == 10 and r100[-1]["name"] == "Chase" and r100[-1]["points"] == 123

    engine.call("build_new", className="Ranger", ascendancy="Deadeye", level=100)
    for stage, level, _quest, expected_cap in _QUEST_CASES:
        res = engine.call("passives_apply", stage=stage, level=level, points=expected_cap, includeQuestPoints=True)
        assert res["points"] == expected_cap
        with pytest.raises(PobError, match="points"):
            engine.call("passives_apply", stage=stage, level=level, points=expected_cap + 1, includeQuestPoints=True)
        with pytest.raises(PobError, match="points"):
            engine.call("passives_apply", stage=stage, level=level, points=level)

    engine.call("build_new", className="Ranger", ascendancy="Deadeye", level=90)
    engine.call("equipment_apply", auto=True, skill="Lightning Arrow", stage=9, level=90, itemLevel=82)
    engine.call("gems_apply", skill="Lightning Arrow", supports=[], stage=9)
    applied = engine.call(
        "passives_apply", auto=True, skill="Lightning Arrow", stage=9, level=90, includeQuestPoints=True,
    )
    assert applied["points"] == 113 and applied["used"] == 113 and applied["ascendancyUsed"] == 8
    engine.call("build_load_xml", xml=engine.call("build_export")["xml"])
    assert engine.call("build_info")["passivePoints"] == {"used": 113, "ascendancyUsed": 8}

    monkeypatch.setattr(app.engines, "get", lambda: engine)
    assembled = asyncio.run(server.call_tool("assemble_build", dict(
        passives=dict(stage=9, level=90, points=113, includeQuestPoints=True),
    )))
    assert not assembled.is_error, assembled.content
    assert json.loads(assembled.content[0].text)["passives"]["points"] == 113

    act1 = dict(r90[0], floors={"Life": 120})
    s1 = engine.call("generate_stage", **act1, ascendancy="Deadeye", skill="Lightning Arrow", trialLimit=2)
    assert not s1["failures"] and s1["points"]["used"] == 15

    t15 = dict(r90[-1], floors={"Life": 900})
    lua_exec(engine, """
        POBMCP._cp3aCalls = {}
        POBMCP._cp3aOrigRebalance = POBMCP.attributeBudget.rebalance
        POBMCP._cp3aOrigUpgrade = POBMCP.upgradeBases
        POBMCP.attributeBudget.rebalance = function(args)
            table.insert(POBMCP._cp3aCalls, "rebalance")
            return POBMCP._cp3aOrigRebalance(args)
        end
        POBMCP.upgradeBases = function(args, gear)
            table.insert(POBMCP._cp3aCalls, "upgradeBases")
            return POBMCP._cp3aOrigUpgrade(args, gear)
        end
    """)
    try:
        s9 = engine.call("generate_stage", **t15, ascendancy="Deadeye", skill="Lightning Arrow", trialLimit=2)
        hook_calls = json.loads(lua_exec(engine, 'return require("dkjson").encode(POBMCP._cp3aCalls)'))
    finally:
        lua_exec(engine, """
            POBMCP.attributeBudget.rebalance = POBMCP._cp3aOrigRebalance
            POBMCP.upgradeBases = POBMCP._cp3aOrigUpgrade
            POBMCP._cp3aCalls, POBMCP._cp3aOrigRebalance, POBMCP._cp3aOrigUpgrade = nil, nil, nil
        """)
    assert hook_calls == ["rebalance", "upgradeBases"]
    assert not s9["failures"], s9["failures"]
    assert s9["points"] == {"used": 113, "ascendancyUsed": 8}
    rows = s9["optimizations"]
    assert len(rows) == 10
    assert rows[0]["baselineDPS"] == pytest.approx(s9["baselineDPS"])
    assert all(row["itemLevel"] == 82 and row["coverage"]["maxAffixes"] == 6 for row in rows)
    engine.call("build_load_xml", xml=codes.decode(codes.encode(engine.call("build_export")["xml"])))
    restored = engine.call("generate_measure", **t15)
    assert not restored["failures"]
    assert restored["points"] == {"used": 113, "ascendancyUsed": 8}
    assert restored["combat"]["sustainedDPS"] == pytest.approx(s9["combat"]["sustainedDPS"], abs=0.01)
