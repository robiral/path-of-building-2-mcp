"""supports_rank(replace=true) swaps out weak supports on full groups and readiness flags weak_support."""

import time

import pytest
from test_build_readiness import _ARC, _SPARK, _SUPPORTS, _blockers, _build, _combined, _full_dps, _snapshot

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_RING_INT = "Rarity: RARE\nScholar Band\nIron Ring\n--------\n+120 to Intelligence\n"
_RING_DEX = "Rarity: RARE\nScout Band\nIron Ring\n--------\n+60 to Dexterity\n"
_WEAK_SUPPORT = "SupportStunPlayer"


def _full_spark(engine, supports=None):
    picked = supports or (_WEAK_SUPPORT, *_SUPPORTS[:4])
    _build(engine, [[(_SPARK, 1), *((support, 1) for support in picked)]], level=90)
    engine.call("equipment_apply", items=[{"slot": "Ring 1", "raw": _RING_INT}, {"slot": "Ring 2", "raw": _RING_DEX}])


def test_replace_ranks_swaps_and_reproduces(engine):
    _full_spark(engine)
    own, full = _combined(engine, 1), _full_dps(engine)
    before = _snapshot(engine)
    ranked = engine.call("supports_rank", group=1, limit=5, replace=True)
    assert _snapshot(engine) == before

    assert ranked["replace"] is True and ranked["sockets"]["open"] == 0
    rows = ranked["rows"]
    assert len(rows) == 5
    deltas = [row["groupDelta"] for row in rows]
    assert deltas == sorted(deltas, reverse=True) and deltas[0] > 0
    top = rows[0]
    assert set(top["replaces"]) == {"support", "variantId"}
    assert top["apply"]

    engine.call("gems_apply", **top["apply"])
    assert _combined(engine, 1) == pytest.approx(own + top["groupDelta"], rel=0.005)
    assert _full_dps(engine) == pytest.approx(full + top["mainDelta"], rel=0.005)


def test_replace_rejected_when_socket_open(engine):
    _build(engine, [[(_SPARK, 1), (_SUPPORTS[0], 1)]], level=90)
    with pytest.raises(PobError, match="has open support sockets"):
        engine.call("supports_rank", group=1, replace=True)


def test_readiness_emits_weak_support_and_quick_skips_it(engine):
    _full_spark(engine)
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    quick = engine.call("build_readiness", quick=True)
    assert _snapshot(engine) == before

    (blocker,) = _blockers(report, "weak_support")
    blocker_id = report["blockerIds"][report["blockers"].index(blocker)]
    assert (blocker["severity"], blocker["nextTool"]) == ("medium", "supports_rank")
    assert blocker_id == f"weak_support:1:{blocker['detail']['replaces']['variantId']}"
    assert not _blockers(quick, "weak_support")

    ack = engine.call("build_readiness", acknowledge={blocker_id: "Keeping current support setup."})
    assert blocker_id not in ack["blockerIds"]
    assert any(row["id"] == blocker_id for row in ack["acknowledged"])


def test_six_group_readiness_under_budget(engine):
    groups = [
        [(_SPARK, 1), (_WEAK_SUPPORT, 1), *((s, 1) for s in _SUPPORTS[:4])],
        [(_ARC, 1), (_WEAK_SUPPORT, 1), *((s, 1) for s in _SUPPORTS[:4])],
        [(_SPARK, 1), (_SUPPORTS[0], 1)],
        [(_ARC, 1), (_SUPPORTS[0], 1)],
        [(_SPARK, 1), (_SUPPORTS[1], 1)],
        [(_ARC, 1), (_SUPPORTS[1], 1)],
    ]
    _build(engine, groups, level=90)
    engine.call("equipment_apply", items=[{"slot": "Ring 1", "raw": _RING_INT}, {"slot": "Ring 2", "raw": _RING_DEX}])
    started = time.monotonic()
    report = engine.call("build_readiness")
    elapsed = time.monotonic() - started
    assert elapsed < 15.0, f"build_readiness took {elapsed:.2f}s"
    assert isinstance(report["blockers"], list)
