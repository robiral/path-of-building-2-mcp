"""Socket room/fit counts and copy-trialled gem upgrades make readiness blockers actionable."""

import pytest
from test_build_readiness import _ARC, _BLINK, _SPARK, _SUPPORTS, _blockers, _build, _combined, _full_dps, _snapshot

pytestmark = pytest.mark.engine

_LIGHTNING_ARROW = "LightningArrowPlayer"
_RED_SUPPORT = "SupportBrutalityPlayer"
_GREEN_SUPPORT = "SupportPiercePlayer"
_RING_INT = "Rarity: RARE\nScholar Band\nIron Ring\n--------\n+120 to Intelligence\n"
_RING_DEX = "Rarity: RARE\nScout Band\nIron Ring\n--------\n+60 to Dexterity\n"


def _fill_room_on_second_group(engine):
    """Spend the bare Witch's 7 Str / 7 Dex / 15 Int support budget (1 R, 1 G, 3 B) on group 2."""
    _build(
        engine,
        [
            [(_SPARK, 1)],
            [(_ARC, 1), (_SUPPORTS[0], 1), (_SUPPORTS[2], 1), (_SUPPORTS[4], 1), (_RED_SUPPORT, 1), (_GREEN_SUPPORT, 1)],
        ],
        main=1,
    )


def test_socket_room_and_fits_attributes(engine):
    _build(engine, [[(_SPARK, 1), (_SUPPORTS[0], 1)]], level=90)
    open_report = engine.call("build_readiness")
    (open_blocker,) = _blockers(open_report, "open_support_sockets")
    assert open_blocker["severity"] == "high"
    assert open_blocker["detail"]["room"]["Int"] == 2
    assert open_blocker["detail"]["fits"] > 0
    assert "limitReason" not in open_blocker["detail"]
    assert open_blocker["detail"]["limit"] == 5

    _fill_room_on_second_group(engine)
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    quick = engine.call("build_readiness", quick=True)
    assert _snapshot(engine) == before

    for result in (report, quick):
        (blocker,) = _blockers(result, "open_support_sockets")
        detail = blocker["detail"]
        assert blocker["severity"] == "medium"
        assert detail["room"]["Str"] == 0 and detail["room"]["Dex"] == 0 and detail["room"]["Int"] == 0
        assert detail["fits"] == 0 and detail["limitReason"] == "attributes"

    ack = engine.call("build_readiness", acknowledge={"open_support_sockets:1": "Attribute room is full."})
    assert not _blockers(ack, "open_support_sockets")
    assert any(row["id"] == "open_support_sockets:1" for row in ack["acknowledged"])


def test_negative_spirit_does_not_block_zero_cost_supports(engine):
    _build(engine, [[(_SPARK, 1)], [("ArchmagePlayer", 1)], [("GhostDancePlayer", 1)]], main=1)
    report = engine.call("build_readiness")
    (spirit_blocker,) = _blockers(report, "negative_spirit")
    assert spirit_blocker["detail"]["minimum"] < 0
    socket_blocker = next(row for row in _blockers(report, "open_support_sockets") if row["detail"]["group"] == 1)
    detail = socket_blocker["detail"]
    assert detail["room"]["spirit"] < 0
    assert detail["fits"] > 0 and socket_blocker["severity"] == "high"


def test_underleveled_gem_usability_and_apply(engine):
    _build(engine, [[(_LIGHTNING_ARROW, 1)], [(_BLINK, 1)]], level=50)
    engine.call("equipment_apply", items=[{"slot": "Weapon 1", "raw": "Rarity: NORMAL\nCrude Bow\n"}])
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    quick = engine.call("build_readiness", quick=True)
    assert _snapshot(engine) == before

    (gem,) = _blockers(report, "underleveled_gem")
    detail = gem["detail"]
    assert gem["severity"] == "medium"
    assert detail["usable"] is False
    assert detail["unmet"]["Dex"]["required"] > detail["unmet"]["Dex"]["actual"]
    assert "apply" not in detail and "groupDelta" not in detail and "raises" not in detail

    (qgem,) = _blockers(quick, "underleveled_gem")
    assert "usable" not in qgem["detail"] and "apply" not in qgem["detail"]

    _build(engine, [[(_SPARK, 1)]], level=50)
    engine.call("equipment_apply", items=[{"slot": "Ring 1", "raw": _RING_INT}, {"slot": "Ring 2", "raw": _RING_DEX}])
    own_before, main_before = _combined(engine, 1), _full_dps(engine)
    before = _snapshot(engine)
    usable_report = engine.call("build_readiness")
    assert _snapshot(engine) == before

    (usable_gem,) = _blockers(usable_report, "underleveled_gem")
    u = usable_gem["detail"]
    assert u["usable"] is True and u["raises"] is True
    assert set(u["costDelta"]) == {"mana", "spirit"}
    assert u["groupDelta"] > 0 and u["mainDelta"] > 0
    engine.call("gems_apply", **u["apply"])
    assert _combined(engine, 1) == pytest.approx(own_before + u["groupDelta"], rel=0.005)
    assert _full_dps(engine) == pytest.approx(main_before + u["mainDelta"], rel=0.005)
