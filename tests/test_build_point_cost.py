"""Effective passive spend on parallel weapon trees."""

import pytest


@pytest.mark.engine
def test_mixed_set_cost(engine):
    call = engine.call
    call("build_new", className="Ranger", level=20)

    call("passives_apply", nodes=[13828], points=3)
    assert call("build_info")["passivePoints"] == {"used": 1, "ascendancyUsed": 0}
    call("passives_apply", nodes=[15507], weaponSet=1, points=3)
    for count, node in enumerate((49691, 56651), 1):
        applied = call("passives_apply", nodes=[node], weaponSet=2, points=3)
        assert applied["used"] == 3
        assert applied["weaponSetUsed"] == [2, count, 0]
        exported = call("build_export")
        points = call("build_info")["passivePoints"]
        assert points["used"] == applied["used"]
        assert points["rawUsed"] == 3 + count
        assert points["sharedUsed"] == 1
        assert points["weaponSetUsed"] == applied["weaponSetUsed"]
        assert call("build_export") == exported
        call("build_load_xml", xml=exported["xml"])
        assert call("build_info")["passivePoints"] == points
