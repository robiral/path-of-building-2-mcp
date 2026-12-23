"""Quest passive points and quest Spirit come from whichever campaign table the loaded PoB version ships."""

from contextlib import contextmanager

import pytest
from conftest import lua_exec

pytestmark = pytest.mark.engine

_CUMULATIVE_ACTS = """
local build = POBMCP.util.build()
POBMCP_TEST_CAMPAIGN = { rewards = build.data.questRewards, acts = build.acts }
build.data.questRewards = nil
build.acts = { { level = 1, questPoints = 0 }, { level = 16, questPoints = 4 }, { level = 33, questPoints = 8 },
	{ level = 46, questPoints = 12 }, { level = 54, questPoints = 16 }, { level = 61, questPoints = 20 },
	{ level = 65, questPoints = 24 } }
"""
_RESTORE = """
local build, saved = POBMCP.util.build(), POBMCP_TEST_CAMPAIGN
build.data.questRewards, build.acts = saved.rewards, saved.acts
POBMCP_TEST_CAMPAIGN = nil
"""
_AVAILABLE_SPIRIT = """
local M = dofile(POBMCP_API_DIR .. "/reservations.lua")
local build, output = POBMCP.util.build(), POBMCP.util.output()
local maintained, unreserved = POBMCP.maintainedBuff, output.SpiritUnreserved
POBMCP.maintainedBuff = function() return false end
output.SpiritUnreserved = 1000
if %s then build.spec.allocNodes[-1] = { isQuestReward = true, sd = { "+30 to Spirit" } } end
local result = { stats = { SpiritUnreserved = 1000 }, combat = { sustainedDPS = 0 } }
local ok, err = pcall(M.search, { stage = %d, level = %d }, result, nil)
build.spec.allocNodes[-1], output.SpiritUnreserved, POBMCP.maintainedBuff = nil, unreserved, maintained
if not ok then error(type(err) == "table" and err.message or err, 0) end
return result.reservationSearch.availableSpirit
"""
_APPLY_SPIRIT = """
dofile(POBMCP_API_DIR .. "/reservations.lua").applySpirit({ stage = 3, level = 40 })
"""


@contextmanager
def _cumulative_act_rows(engine):
    """Swaps the per-quest reward rows for the cumulative per-act rows later PoB versions ship."""
    lua_exec(engine, _CUMULATIVE_ACTS)
    try:
        yield
    finally:
        lua_exec(engine, _RESTORE)


def _points(engine, **args):
    return engine.call("passives_apply", includeQuestPoints=True, **args)["points"]


def _available_spirit(engine, stage, level, quest_node=False):
    """Spirit left of 1000 for sustained reservations, optionally with an allocated quest Spirit passive."""
    return lua_exec(engine, _AVAILABLE_SPIRIT % ("true" if quest_node else "false", stage, level))


def test_quest_points_follow_the_shipped_table(engine):
    engine.call("build_new", className="Duelist", level=95)
    shipped = [_points(engine), _points(engine, level=40), _points(engine, stage=1)]
    assert shipped == [118, 49, 98]

    with _cumulative_act_rows(engine):
        assert _points(engine) == 118
        assert _points(engine, level=40) == 47
        assert _points(engine, stage=2) == 102
        assert _points(engine, stage=1) == 98
        assert _points(engine, stage=6, level=65) == 88
        assert engine.call("passives_apply")["points"] == 94

    assert [_points(engine), _points(engine, level=40), _points(engine, stage=1)] == shipped


def test_quest_spirit_is_not_assumed_before_the_campaign_ends(engine):
    engine.call("build_new", className="Duelist", level=95)
    assert _available_spirit(engine, 1, 5) == _available_spirit(engine, 1, 5, quest_node=True) == 900
    assert _available_spirit(engine, 7, 95) == 1000

    with _cumulative_act_rows(engine):
        config = engine.call("config_get")
        lua_exec(engine, _APPLY_SPIRIT)
        assert engine.call("config_get") == config
        assert _available_spirit(engine, 3, 40) == 1000
        assert _available_spirit(engine, 3, 40, quest_node=True) == 970
        assert _available_spirit(engine, 5, 95, quest_node=True) == 970
        assert _available_spirit(engine, 6, 65, quest_node=True) == 1000

    assert _available_spirit(engine, 1, 5) == 900
