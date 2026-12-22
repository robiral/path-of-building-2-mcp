"""Rotation timing, downtime and measured ailment cap regressions."""

import pytest
from test_engine_gaps import _build_fixture
from test_rotation_engine import _knight, _windows
from test_rotation_model import _dot, _row, _run


@pytest.mark.parametrize("kind", ["ignite", "bleed"])
def test_measured_ailment_caps(kind):
    actions = [dict(group=1, at=0, hits=[0, 0]), dict(group=2, at=0)]
    rows = [_row(dots=[_dot(kind, 10, cap=2)]), _row(2, dots=[_dot(kind, 5, cap=3)])]
    assert _run(actions[:1], rows[:1], duration=1)["breakdown"][kind] == 20
    result = _run(actions, rows, duration=1)
    assert result["breakdown"][kind] == 20
    assert "mixed_dot_caps" in result["reasons"]


@pytest.mark.parametrize("at, conflict", [(.29, True), (.3, False)])
def test_player_occupancy_across_groups_and_windows(at, conflict):
    actions = [dict(group=1, at=.1, hits=[0, .2]), dict(group=2, at=at)]
    windows = [dict(start=0, end=.2, config={}), dict(start=.2, end=1, config={})]
    rows = [_row(hit=3, actionTime=.2), _row(1, 2, hit=4), _row(2, 2, hit=5, actionTime=.1)]
    result = _run(actions, rows, duration=1, windows=windows)
    assert ("action_time_conflict" in result["reasons"]) is conflict
    assert "unknown_action_time" not in result["reasons"]
    assert "cooldown_conflict" not in result["reasons"]
    assert (result["uses"], result["totalDamage"]) == (2, 12)


@pytest.mark.parametrize("duration", [None, 0, -1, True])
def test_unknown_player_time_keeps_contacts(duration):
    row = _row(hit=7) if duration is None else _row(hit=7, actionTime=duration)
    result = _run([dict(group=1, at=0)], [row])
    assert "unknown_action_time" in result["reasons"]
    assert result["totalDamage"] == 7


@pytest.mark.parametrize("source", ["trigger", "minion"])
def test_automatic_actions_ignore_player_occupancy(source):
    actions = [dict(group=1, at=0), dict(group=2, at=.1, source=source),
               dict(group=3, at=.2, source=source), dict(group=1, at=.3)]
    rows = [_row(actionTime=.3, cooldown=1), _row(2), _row(3, actionTime=1), _row(4, actionTime=.3)]
    reasons = _run(actions, rows)["reasons"]
    assert "cooldown_conflict" in reasons
    assert "action_time_conflict" not in reasons
    assert "unknown_action_time" not in reasons


@pytest.mark.parametrize("intervals, downtime", [
    ([(0, 5), (5, 10), (10, 15), (15, 20), (20, 40)], False),
    ([(1, 40)], True),
    ([(0, 5), (6, 40)], True),
    ([(0, 39)], True),
])
def test_mana_warning_requires_elapsed_downtime(intervals, downtime):
    windows = [dict(start=start, end=end, config={}) for start, end in intervals]
    rows = [_row(window=i, hit=5, actionTime=.2) for i in range(1, len(windows) + 1)]
    result = _run([dict(group=1, at=2)], rows, duration=40, windows=windows)
    assert result["totalDamage"] == 5
    assert ("downtime_mana_assumed" in result["reasons"]) is downtime


@pytest.mark.engine
@pytest.mark.parametrize("gem", ["SparkPlayer", "FlameblastPlayer"])
def test_player_action_duration(engine, gem):
    _build_fixture(engine, "Witch", [(gem, 0)], "Rarity: NORMAL\nTwig Wand\n")
    values = engine.call("skill_stats", group=1, stats=["Time", "Speed"])["values"]
    row, = engine.call("rotation_snapshots", plan=dict(duration=1, actions=[dict(group=1, at=0)]))["snapshots"]
    assert values["Time"] > 0
    if gem == "SparkPlayer":
        assert row["actionTime"] == pytest.approx(values["Time"])
        assert row["actionTime"] == pytest.approx(1 / values["Speed"])
    else:
        assert "actionTime" not in row and "Action time unknown." in row["reasons"]


@pytest.mark.engine
def test_drill_action_duration_unknown(engine):
    _knight(engine)
    actions = [dict(group=1, at=0, weapon_set=1), dict(group=1, at=0.1, weapon_set=2, drill=True)]
    report = engine.call("rotation_snapshots", plan=dict(duration=3, actions=actions, windows=_windows()))
    rows = report["snapshots"][1::2]
    assert len(rows) == 3
    for row in rows:
        assert "actionTime" not in row and "Action time unknown." in row["reasons"]
