"""generate_build takes each stage's quest passive ceiling from the loaded PoB version through the engine."""

import asyncio
from types import SimpleNamespace

import pytest
from mcp.server.mcpserver.exceptions import ToolError
from test_quest_point_budget import _cumulative_act_rows

from pob2_mcp import app, toolset_generate
from pob2_mcp.engine import PobEngine
from pob2_mcp.toolset_generate import Progression

pytestmark = pytest.mark.engine

_SHIPPED_TABLE = [15, 30, 47, 61, 75, 88, 98, 105, 113, 123]
_CUMULATIVE_ACTS = [11, 28, 45, 61, 75, 88, 98, 105, 113, 123]


def _generated_route(engine, monkeypatch, **options):
    """The stage arguments generate_build hands to construction when this engine is its isolated engine."""
    seen = []

    async def construct(_engine, route, *_args, **_options):
        seen.extend(route)
        return [], []

    isolated = SimpleNamespace(acall=engine.acall, shutdown=lambda: None)
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    monkeypatch.setattr(toolset_generate, "PobEngine", lambda _root: isolated)
    monkeypatch.setattr(toolset_generate, "_construct", construct)
    options = dict(target_level=100, endgame_tiers=True) | options
    asyncio.run(toolset_generate.generate_build("Deadeye", "Lightning Arrow", include_quest_points=True, **options))
    return seen


def _engine_ceiling(engine, row, **budget):
    """The passive point budget the engine reports for a stage, or accepts when one is supplied."""
    return engine.call("passives_apply", includeQuestPoints=True, stage=row["stage"], level=row["level"],
                       **budget)["points"]


def test_stage_ceilings_follow_the_cumulative_act_rows(engine, monkeypatch):
    engine.call("build_new", className="Ranger", ascendancy="Deadeye", level=100)
    with _cumulative_act_rows(engine):
        route = _generated_route(engine, monkeypatch)
        assert len(route) == 10
        for row in route:
            assert row["points"] == _engine_ceiling(engine, row), row["name"]
            assert _engine_ceiling(engine, row, points=row["points"]) == row["points"], row["name"]
        assert [row["points"] for row in route] == _CUMULATIVE_ACTS

        with pytest.raises(ToolError, match="Act 1 allows at most 11 passive"):
            _generated_route(engine, monkeypatch, progression=[Progression(stage=1, points=12)])

        late = _generated_route(engine, monkeypatch, target_level=61, progression=[Progression(stage=6, points=80)])
        assert (late[-1]["stage"], late[-1]["level"], late[-1]["points"]) == (6, 61, 80)
        assert _engine_ceiling(engine, late[-1]) == _engine_ceiling(engine, late[-1], points=80) == 80


def test_shipped_table_schedule_is_unchanged(engine, monkeypatch):
    engine.call("build_new", className="Ranger", ascendancy="Deadeye", level=100)
    route = _generated_route(engine, monkeypatch)
    assert [row["points"] for row in route] == _SHIPPED_TABLE
    assert route == toolset_generate._schedule(100, None, None, endgame_tiers=True, include_quest_points=True)
    for row in route:
        assert row["points"] == _engine_ceiling(engine, row), row["name"]
    with pytest.raises(ToolError, match="Act 6 allows at most 78 passive"):
        _generated_route(engine, monkeypatch, target_level=61, progression=[Progression(stage=6, points=80)])


def test_isolated_engine_answers_before_any_build_is_created():
    isolated = PobEngine()
    try:
        earned = isolated.call("quest_budget", levels={1: 12, 6: 65, 10: 100})
    finally:
        isolated.shutdown()
    assert earned == {"1": 4, "6": 24, "10": 24}
