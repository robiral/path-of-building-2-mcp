"""Config tools accept the options PoB shows for the active build and reject the rest."""

import pytest
from conftest import lua_exec
from test_engine_gaps import _build_fixture, _state

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_WAND = "Rarity: NORMAL\nTwig Wand\n"
_HINDERED_MOD = "30% increased Damage with Hits against Hindered Enemies"
_CHECK = "conditionEnemyHindered"
_LIST = "deliriousPercentage"
_PARENT = "conditionEnemyBlinded"
_CHILD = "overrideBuffBlinded"


def _spark(engine, custom_mods=None):
    _build_fixture(engine, "Witch", [("SparkPlayer", 0)], _WAND, custom_mods=custom_mods)


def _dps(engine):
    return engine.call("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"]


def _input(engine, var):
    value = lua_exec(engine, f"return POBMCP.util.build().configTab.input['{var}']")
    return value.decode() if isinstance(value, bytes) else value


def _rows(engine, method="config_get"):
    return {row["var"]: row for row in engine.call(method)["options"]}


def test_shown_check_option_sets_input_and_moves_metric(engine):
    _spark(engine, _HINDERED_MOD)
    for method in ("config_get", "combat_options"):
        row = _rows(engine, method)[_CHECK]
        assert row["type"] == "check" and row["relevant"] is True and not row.get("current")
    base = _dps(engine)
    assert base > 0

    engine.call("config_set", changes={_CHECK: True})
    assert _input(engine, _CHECK) is True
    assert _rows(engine)[_CHECK]["current"] is True
    assert _dps(engine) > base * 1.2

    engine.call("config_set", changes={_CHECK: None})
    assert not _input(engine, _CHECK)
    assert _dps(engine) == pytest.approx(base)

    engine.call("combat_apply", enemy="pinnacle", config={_CHECK: True})
    assert _input(engine, _CHECK) is True
    assert _dps(engine) > base * 1.2


def test_shown_list_option_validates_choices(engine):
    _spark(engine)
    row = _rows(engine)[_LIST]
    assert row["type"] == "list" and row["relevant"] is True
    assert row["default"] == 0 and "100Percent" in row["choices"]
    base = _dps(engine)

    engine.call("config_set", changes={_LIST: "100Percent"})
    assert _input(engine, _LIST) == "100Percent"
    assert _rows(engine)[_LIST]["current"] == "100Percent"
    assert _dps(engine) == pytest.approx(base * 0.2)

    with pytest.raises(PobError, match=f"Invalid list value for {_LIST}"):
        engine.call("config_set", changes={_LIST: "150Percent"})
    assert _input(engine, _LIST) == "100Percent"

    engine.call("config_set", changes={_LIST: None})
    assert _input(engine, _LIST) is None
    assert _dps(engine) == pytest.approx(base)


def test_unknown_and_hidden_options_fail(engine):
    _spark(engine)
    assert _CHECK not in _rows(engine) and _CHILD not in _rows(engine)
    before = _state(engine)
    for var in ("notAConfigOption", _CHECK, _CHILD):
        value = 10 if var == _CHILD else True
        with pytest.raises(PobError, match=f"Unsupported config option '{var}'"):
            engine.call("config_set", changes={var: value})
        with pytest.raises(PobError, match=f"Unsupported combat option '{var}'"):
            engine.call("combat_apply", enemy="pinnacle", config={var: value})
        with pytest.raises(PobError, match=f"Unsupported combat option '{var}'"):
            engine.call("combat_report", states=[dict(name="State", weight=1, config={var: value}, reason="Probe")])
    assert _state(engine) == before


def test_parent_is_applied_before_its_child_is_checked(engine):
    _spark(engine)
    before = _state(engine)
    states = [dict(name="Blind", weight=1, config={_PARENT: True, _CHILD: 10}, reason="Blind window")]
    assert engine.call("combat_report", states=states)["states"][0]["config"][_CHILD] == 10
    assert _state(engine) == before

    engine.call("config_set", changes={_PARENT: True, _CHILD: 10})
    assert _input(engine, _PARENT) is True and _input(engine, _CHILD) == 10
    row = _rows(engine)[_CHILD]
    assert row["relevant"] is True and row["current"] == 10 and row["requires"] == _PARENT

    engine.call("config_set", changes={_CHILD: 20})
    assert _input(engine, _CHILD) == 20


def test_combat_report_states_accept_shown_options(engine):
    _spark(engine)
    before = _state(engine)
    states = [
        dict(name="Delirious", weight=0.5, config={_LIST: "100Percent"}, reason="Delirium window"),
        dict(name="Baseline", weight=0.5, config={}, reason="No delirium"),
    ]
    delirious, baseline = engine.call("combat_report", states=states)["states"]
    assert baseline["dps"] > 0 and delirious["dps"] == pytest.approx(baseline["dps"] * 0.2)
    assert _state(engine) == before
