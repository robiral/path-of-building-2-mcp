"""Hand-calculated rotation timelines with synthetic PoB snapshots."""

from copy import deepcopy

import pytest
from pydantic import ValidationError

from pob2_mcp.rotation import RotationPlan, simulate


def _row(action=1, window=1, **values):
    return dict({
        "action": action, "window": window, "hit": 0, "dots": {}, "mana": 0,
        "manaPool": 100, "manaRegen": 0, "cooldown": 0, "native": {}, "reasons": {},
    }, **values)


def _dot(kind, dps, duration=5, cap=1, **values):
    return dict(kind=kind, dps=dps, duration=duration, cap=cap, **values)


def _run(actions, rows, duration=4, **options):
    plan = RotationPlan(actions=actions, duration=duration, **options)
    raw = {"snapshots": rows, "reasons": {}}
    original = deepcopy(raw)
    result = simulate(plan, raw)
    assert raw == original
    assert result["complete"] is False
    return result


@pytest.mark.parametrize("override", [
    {"duration": -1}, {"duration": 0}, {"duration": 3601}, {"duration": float("inf")}, {"duration": True},
    {"duration": "3"}, {"repeat_every": 0.0001}, {"actions": []}, {"unexpected": 1},
    {"actions": [{"at": 0, "group": True}]}, {"actions": [{"at": 0, "group": 1, "hits": [-1]}]},
    {"actions": [{"at": 0, "group": 1, "consume": 1.1}]},
    {"windows": [{"start": 0, "end": 1, "config": {"rage": float("nan")}}]},
    {"windows": [{"start": 0, "end": 2, "config": {}}, {"start": 1, "end": 3, "config": {}}]},
    {"actions": [{"group": 1, "at": 0}] * 33,
     "windows": [{"start": 0, "end": 1, "config": {}}, {"start": 1, "end": 2, "config": {}}]},
])
def test_invalid_plan(override):
    with pytest.raises(ValidationError):
        RotationPlan.model_validate({"duration": 4, "actions": [{"group": 1, "at": 0}], **override})


def test_application_assumption_requires_explicit_boolean_per_action():
    base = dict(group=1, at=0)
    plan = RotationPlan(duration=1, actions=[base, dict(base, assume_applications=True)])
    actions = plan.model_dump(mode="json", exclude_none=True)["actions"]
    assert actions[0]["assume_applications"] is False
    assert actions[1]["assume_applications"] is True
    for value in (1, "true", None):
        with pytest.raises(ValidationError):
            RotationPlan(duration=1, actions=[dict(base, assume_applications=value)])


def test_strongest_expiry_and_capped_poison():
    rows = [
        _row(dots=[_dot("bleed", 4), _dot("ignite", 5), _dot("poison", 2, cap=2)]),
        _row(2, dots=[_dot("bleed", 10, 1), _dot("ignite", 1), _dot("poison", 3, 1, 2)]),
    ]
    result = _run([dict(group=1, at=0), dict(group=2, at=1, hits=[0, 0])], rows)
    assert result["breakdown"]["bleed"] == 22
    assert result["breakdown"]["ignite"] == 20
    assert result["breakdown"]["poison"] == 12


def test_mixed_drill_windows_and_downtime():
    rows = [_row(window=i, hit=i, dots=[_dot("bleed", d, 3, curve=[d, d * 2])])
            for i, d in enumerate([10, 20], 1)]
    windows = [dict(start=0, end=1, config={"multiplierRage": 0}),
               dict(start=1, end=2, config={"multiplierRage": 15})]
    result = _run([dict(group=6, weapon_set=2, at=0, drill=True, hits=[0, 1, 2])], rows,
                  windows=windows, repeat_every=2)
    assert result["uses"] == 1
    assert result["breakdown"] == {"playerHits": 3, "bleed": 90}
    assert "mixed_curve_approximation" in result["reasons"]


@pytest.mark.parametrize("plain, expected", [(2, 20), (25, 25)])
def test_drill_curve_competes_with_plain_bleed(plain, expected):
    actions = [dict(group=6, at=0, drill=True, hits=[0, 0]), dict(group=7, at=0)]
    rows = [_row(dots=[_dot("bleed", 10, curve=[10, 20])]), _row(2, dots=[_dot("bleed", plain)])]
    result = _run(actions, rows, duration=1)
    assert result["breakdown"]["bleed"] == expected
    assert "mixed_curve_approximation" in result["reasons"]
    assert "curve_count_unmeasured" not in result["reasons"]


def test_blood_loss_paid_over_time_without_reuse():
    actions = [dict(group=6, at=0), dict(group=7, at=1, hits=[0, 0, 1], consume=.5, payout_rate=.1)]
    rows = [_row(dots=[_dot("bleed", 40, 1)]), _row(2)]
    result = _run(actions, rows, target_life=100)
    assert result["breakdown"]["bloodLoss"] == 20
    assert result["totalDamage"] == 60
    assert result["timeToKill"] is None
    assert _run(actions, rows, target_life=100, duration=2)["totalDamage"] == 50


def test_continuous_kill_and_eligible_cull():
    rows = [_row(hit=80, dots=[_dot("ignite", 8)]), _row(2, hit=1)]
    actions = [dict(group=1, at=0), dict(group=2, at=2, cull=.05, hits=[0, .1])]
    result = _run(actions, rows, target_life=100)
    assert result["timeToKill"] == 2
    assert result["breakdown"]["cull"] == 3
    assert result["dps"] == 50
    assert _run(actions[:1], rows[:1], target_life=100)["timeToKill"] == 2.5


def test_repeat_boundary_and_resources():
    result = _run([dict(group=1, at=0, hits=[0, .05])],
                  [_row(hit=5, mana=50, manaRegen=100, cooldown=.11)],
                  duration=.3, repeat_every=.1)
    assert (result["uses"], result["mana"], result["totalDamage"]) == (3, 150, 30)
    assert result["manaDeficit"] == 30
    assert result["manaRecovered"] == 30
    assert result["manaRemaining"] == 10
    assert {"mana_deficit", "cooldown_conflict"} <= set(result["reasons"])


def test_concurrent_sources_and_unknowns():
    actions = [dict(group=i, at=0, source=s) for i, s in enumerate(["player", "trigger", "minion"], 1)]
    raw = {"snapshots": [_row(hit=3, native={"CombinedDPS": 999}), _row(2, hit=4),
                        _row(3, hit=5, reasons=["unverified_proc"])],
           "omittedGroups": [{"group": 4, "name": "Aura", "role": "support"}]}
    plan = RotationPlan(duration=1, actions=actions)
    result = simulate(plan, raw)
    assert result["breakdown"] == {"playerHits": 3, "triggerHits": 4, "minionHits": 5}
    assert result["omittedGroups"] == raw["omittedGroups"]
    assert "unverified_proc" in result["reasons"]
    raw["snapshots"] = [_row(hit=None, mana=None, dots=[_dot("poison", 10, cap=None)])]
    result = simulate(plan, raw)
    assert result["totalDamage"] == 0
    assert {"unknown_hit", "missing_snapshot", "unknown_dot_cap"} <= set(result["reasons"])
