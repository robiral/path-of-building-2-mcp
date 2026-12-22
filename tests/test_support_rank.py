"""supports_rank orders the supports for an open socket by measured damage and leaves the build unchanged."""

from xml.etree import ElementTree as ET

import pytest
from test_build_readiness import _ARC, _SPARK, _SUPPORTS, _blockers, _build, _combined, _full_dps, _snapshot

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_FIREBALL = "FireballPlayer"
_ROW_KEYS = {"support", "variantId", "tier", "groupDelta", "mainDelta", "groupValue", "mainValue", "requirements",
             "warnings", "apply"}


def _three_groups(engine):
    _build(engine, [[(_SPARK, 3), (_SUPPORTS[0], 1)], [(_ARC, 1)], [(_FIREBALL, 1)]])


def _names(rows):
    return [row["support"] for row in rows]


def _keys(value):
    if isinstance(value, dict):
        return set(value).union(*(_keys(item) for item in value.values()))
    if isinstance(value, list):
        return set().union(*(_keys(item) for item in value))
    return set()


def _gems(engine, group):
    groups = ET.fromstring(engine.call("build_export")["xml"]).findall("Skills/SkillSet/Skill")
    return [gem.get("nameSpec") for gem in groups[group - 1].findall("Gem")]


def test_rows_rank_and_reproduce(engine):
    _three_groups(engine)
    own, full = _combined(engine, 2), _full_dps(engine)
    before = _snapshot(engine)
    ranked = engine.call("supports_rank", group=2, limit=5)
    assert _snapshot(engine) == before

    assert (ranked["group"], ranked["skill"]) == (2, "Arc")
    assert ranked["sockets"] == {"used": 0, "limit": 5, "open": 5, "estimated": False}
    assert ranked["metric"] == {"group": "CombinedDPS", "main": "FullDPS"}
    assert ranked["before"] == {"group": pytest.approx(own), "main": pytest.approx(full)}
    assert 5 <= ranked["tested"] <= 40 and ranked["tested"] + ranked["untested"] == ranked["screened"]
    assert ranked["raising"] >= 5 and all(row["reason"] for row in ranked["skipped"])
    rows = ranked["rows"]
    deltas = [row["groupDelta"] for row in rows]
    assert len(rows) == 5 and all(set(row) - {"qol"} == _ROW_KEYS for row in rows)
    assert deltas == sorted(deltas, reverse=True) and deltas[0] > deltas[-1] > 0
    assert all(row["groupValue"] == pytest.approx(own + row["groupDelta"]) for row in rows)
    assert not [row["support"] for row in rows if "maxSockets" in _keys(row["apply"])]

    top = rows[0]
    engine.call("gems_apply", **top["apply"])
    assert _gems(engine, 2) == ["Arc", top["support"]]
    assert _combined(engine, 2) == pytest.approx(own + top["groupDelta"], rel=0.005)
    assert _full_dps(engine) == pytest.approx(full + top["mainDelta"], rel=0.005)
    assert top["mainDelta"] > 0 and _gems(engine, 1)[0] == "Spark" and len(_gems(engine, 1)) == 2


def test_main_group_keeps_its_supports(engine):
    _three_groups(engine)
    own = _combined(engine, 1)
    held = _gems(engine, 1)
    ranked = engine.call("supports_rank", group=1, limit=3)
    assert ranked["sockets"] == {"used": 1, "limit": 5, "open": 4, "estimated": False}
    top = ranked["rows"][0]
    assert top["support"] not in held and len(ranked["rows"]) == 3
    assert not [row["support"] for row in ranked["rows"] if "maxSockets" in _keys(row["apply"])]
    engine.call("gems_apply", **top["apply"])
    assert _gems(engine, 1) == [*held, top["support"]]
    assert _combined(engine, 1) == pytest.approx(own + top["groupDelta"], rel=0.005)
    assert [_gems(engine, group)[0] for group in (2, 3)] == ["Arc", "Fireball"]


def test_failures_are_clear(engine):
    _build(engine, [[(_SPARK, 3), *((support, 1) for support in _SUPPORTS)], [(_ARC, 20)]])
    before = _snapshot(engine)
    for args, message in (
        ({"group": 1}, r"Spark \(group 1\) has no open support socket: 5 of 5 used"),
        ({"group": 2}, r"Arc \(group 2\) cannot be re-applied through gems_apply, so no support can be ranked: "),
        ({"group": 9}, "Unknown socket group 9"),
        ({"group": 1.5}, "group must be a socket group number"),
        ({}, "group must be a socket group number"),
        ({"group": 2, "limit": 41}, "limit must be an integer from 1 to 40"),
    ):
        with pytest.raises(PobError, match=message):
            engine.call("supports_rank", **args)
    assert _snapshot(engine) == before


def test_readiness_attaches_top_rows(engine):
    _three_groups(engine)
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    quick = engine.call("build_readiness", quick=True)
    assert _snapshot(engine) == before

    blockers = _blockers(report, "open_support_sockets")
    assert [row["detail"]["group"] for row in blockers] == [1, 2, 3]
    assert report["sockets"] == [row["detail"] for row in blockers]
    for row in blockers:
        detail = row["detail"]
        expected = engine.call("supports_rank", group=detail["group"], limit=3)["rows"]
        assert _names(detail["candidates"]) == _names(expected) and len(expected) == 3
        assert [entry["groupDelta"] for entry in detail["candidates"]] == pytest.approx(
            [entry["groupDelta"] for entry in expected])
        assert "candidatesReason" not in detail
    assert all("candidates" not in row["detail"] for row in _blockers(quick, "open_support_sockets"))

    _build(engine, [[(_SPARK, 3)], [(_ARC, 20)]])
    report = engine.call("build_readiness")
    ranked, failed = (row["detail"] for row in _blockers(report, "open_support_sockets"))
    assert len(ranked["candidates"]) == 3 and "candidatesReason" not in ranked
    assert failed["candidates"] == [] and "cannot be re-applied through gems_apply" in failed["candidatesReason"]
