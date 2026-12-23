"""passives_rebalance proposes equal-cost passive exchanges and leaves the build unchanged."""

import pytest
from test_build_readiness import _blockers, _full_dps, _snapshot

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_TRAVEL = [4739, 18845]
_IDLE, _DAMAGE = 55807, 1755
_PROBE_KEYS = {"ran", "before", "after", "tested", "complete"}


def _witch(engine, shared, weapon_set=None):
    """A Spark Witch with the shared passives and, optionally, further passives in weapon set 1."""
    engine.call("build_new", className="Witch", level=90)
    engine.call("gems_apply", skill="Spark")
    used = engine.call("passives_apply", nodes=shared)["used"]
    if weapon_set:
        used = engine.call("passives_apply", nodes=weapon_set, weaponSet=1)["used"]
    return used


def test_exchange_reproduces_after_apply(engine):
    used = _witch(engine, [*_TRAVEL, _IDLE])
    base = _full_dps(engine)
    before = _snapshot(engine)
    proposal = engine.call("passives_rebalance")
    assert _snapshot(engine) == before

    assert (proposal["metric"], proposal["before"]) == ("FullDPS", pytest.approx(base))
    assert proposal["after"] > proposal["before"] > 0
    assert (proposal["remove"], proposal["add"], proposal["pointsMoved"]) == ([_IDLE], [_DAMAGE], 1)
    assert proposal["complete"] is True and proposal["tested"] > 0 and proposal["lowered"] == []
    assert proposal["considered"]["additions"] > 0 and proposal["considered"]["removals"] >= 1
    assert (proposal["apply"]["refund"], proposal["apply"]["nodes"]) == (proposal["remove"], proposal["add"])
    assert "weaponSet" not in proposal["apply"]

    applied = engine.call("passives_apply", refund=proposal["remove"], nodes=proposal["add"])
    assert applied["used"] == used
    assert _full_dps(engine) == pytest.approx(proposal["after"], rel=0.005)
    assert engine.call("passives_rebalance")["add"] == []


def test_floors_and_arguments(engine):
    _witch(engine, [*_TRAVEL, _IDLE])
    before = _snapshot(engine)
    held = engine.call("passives_rebalance", floors={"Life": 1})
    life = engine.call("calc_stats", stats=["Life"])["values"]["Life"]
    assert held["floors"] == {"Life": {"floor": 1, "before": life, "after": life}} and held["add"] == [_DAMAGE]
    for args, message in (
        ({"floors": {"NoSuchStat": 1}}, "Unsupported floor NoSuchStat"),
        ({"floors": "Life"}, "Expected numeric floors"),
        ({"points": 0}, "points must be an integer from 1 to 24"),
        ({"max_trials": 241}, "max_trials must be an integer from 1 to 240"),
        ({"weapon_set": 4}, "weapon_set must be an integer from 1 to 3"),
        ({"weapon_set": 3}, "Weapon set 3 is not available on this build"),
    ):
        with pytest.raises(PobError, match=message):
            engine.call("passives_rebalance", **args)
    assert _snapshot(engine) == before


def test_weapon_set_pool(engine):
    used = _witch(engine, _TRAVEL, weapon_set=[_IDLE])
    before = _snapshot(engine)
    shared = engine.call("passives_rebalance")
    proposal = engine.call("passives_rebalance", weapon_set=1)
    assert _snapshot(engine) == before

    assert (shared["remove"], shared["add"], shared["considered"]["removals"]) == ([], [], 0)
    assert (proposal["remove"], proposal["add"]) == ([_IDLE], [_DAMAGE])
    assert proposal["apply"]["weaponSet"] == 1 and proposal["after"] > proposal["before"]
    applied = engine.call("passives_apply", refund=proposal["remove"], nodes=proposal["add"], weaponSet=1)
    assert (applied["used"], applied["weaponSetUsed"]) == (used, [1, 0, 0])
    assert _full_dps(engine) == pytest.approx(proposal["after"], rel=0.005)


def test_no_gain_and_trial_cap(engine):
    _witch(engine, _TRAVEL[:1])
    base = _full_dps(engine)
    before = _snapshot(engine)
    proposal = engine.call("passives_rebalance")
    assert _snapshot(engine) == before
    assert (proposal["remove"], proposal["add"], proposal["pointsMoved"], proposal["swaps"]) == ([], [], 0, [])
    assert proposal["before"] == proposal["after"] == pytest.approx(base)
    considered = proposal["considered"]
    assert proposal["complete"] is True and considered["additions"] > 0 and considered["removals"] == 1
    assert proposal["tested"] == considered["additions"] + considered["removals"]
    assert proposal["rejected"] and all(row["reason"] for row in proposal["rejected"])

    _witch(engine, [*_TRAVEL, _IDLE])
    capped = engine.call("passives_rebalance", max_trials=1)
    assert (capped["tested"], capped["complete"], capped["add"]) == (1, False, [])
    assert capped["before"] == capped["after"]


def test_readiness_probe(engine):
    _witch(engine, [*_TRAVEL, _IDLE])
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    reviewed = engine.call("build_readiness", tree_reviewed=True)
    quick = engine.call("build_readiness", quick=True)
    audit = engine.call("damage_audit")["readiness"]
    assert _snapshot(engine) == before

    (blocker,) = _blockers(report, "profitable_passive_swaps")
    assert (blocker["severity"], blocker["subject"], blocker["nextTool"]) == ("medium", "passive tree", "passives_rebalance")
    detail, probe = blocker["detail"], report["passiveProbe"]
    assert (detail["remove"], detail["add"]) == ([_IDLE], [_DAMAGE])
    assert set(probe) == _PROBE_KEYS and probe["ran"] is True and probe["tested"] == detail["tested"] <= 30
    assert (probe["before"], probe["after"]) == (detail["before"], detail["after"])
    assert probe["after"] > probe["before"] * 1.01 and report["complete"] is False
    assert set(detail["floors"]) >= {"Life", "FireResist"}

    assert reviewed["passiveProbe"] == {"ran": False, "reason": "tree_reviewed"}
    assert quick["passiveProbe"] == audit["passiveProbe"] == {"ran": False, "reason": "quick"}
    for skipped in (reviewed, quick, audit):
        assert not _blockers(skipped, "profitable_passive_swaps")
    for row in (report, reviewed, quick, audit):
        assert not _blockers(row, "tree_not_reviewed")

    _witch(engine, _TRAVEL[:1])
    settled = engine.call("build_readiness")
    assert not _blockers(settled, "profitable_passive_swaps")
    probe = settled["passiveProbe"]
    assert set(probe) == _PROBE_KEYS and probe["ran"] is True and probe["before"] == probe["after"]
