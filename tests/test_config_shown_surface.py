"""Config tools follow every control PoB shows, flag hidden set options and cover untrialled settings."""

import json

import pytest
from conftest import lua_exec
from test_build_readiness import _SPARK, _blockers, _build, _snapshot

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_HINDERED_MOD = "30% increased Damage with Hits against Hindered Enemies"
_HIDDEN_ALLOW = "bannerPlanted"
_SHOWN_CHECK = "conditionEnemyHindered"
_OMITTED_SECTIONS = {"Enemy Stats", "Quest Rewards"}

_ENUM_SHOWN = """
local tab = POBMCP.util.build().configTab
local section, out = nil, {}
local allowed = { check = true, list = true, count = true, integer = true, countAllowZero = true, float = true }
for _, spec in ipairs(require("Modules.ConfigOptions")) do
	if spec.section then
		section = spec.section
	elseif spec.var and allowed[spec.type] and POBMCP.configEligible(spec.var) then
		local row = { var = spec.var, type = spec.type, section = section }
		if spec.type == "list" then
			row.choices = {}
			for _, choice in ipairs(spec.list) do row.choices[#row.choices + 1] = choice.val end
		end
		out[#out + 1] = row
	end
end
return require("dkjson").encode(out)
"""


def _shown_controls(engine):
    return json.loads(lua_exec(engine, _ENUM_SHOWN))


def _valid_value(row):
    if row["var"] == "enemyIsBoss":
        return "Boss"
    if row["type"] == "check":
        return True
    if row["type"] == "list":
        return row["choices"][0]
    if row["type"] == "float":
        return 1.5
    return 1


def _assert_surface(engine):
    controls = _shown_controls(engine)
    assert len(controls) > 50
    cfg = engine.call("config_get")
    assert "notShown" not in cfg
    by_var = {row["var"]: row for row in cfg["options"]}
    combat_by_var = {row["var"]: row for row in engine.call("combat_options")["options"]}

    for control in controls:
        var = control["var"]
        assert var in by_var and by_var[var]["shown"] is True and "current" in by_var[var], var
        if var not in ("enemyIsBoss", "resistancePenalty"):
            assert var in combat_by_var and combat_by_var[var]["shown"] is True, var
        if control["type"] != "check" or var in ("ailmentMode", "cooldownMode", "enemyDamageType"):
            val = _valid_value(control)
            engine.call("config_set", changes={var: val})
            engine.call("build_undo")

    return controls


def test_config_shown_surface_on_two_fixtures(engine):
    _build(engine, [[(_SPARK, 20)]])
    bare_controls = _assert_surface(engine)
    bare_names = {row["var"] for row in bare_controls}
    assert {"ailmentMode", "cooldownMode", "ignoreJewelLimits", "enemyLevel"} <= bare_names

    _build(engine, [[(_SPARK, 20)]], custom_mods=_HINDERED_MOD)
    hindered_controls = _assert_surface(engine)
    assert _SHOWN_CHECK in {row["var"] for row in hindered_controls}

    with pytest.raises(PobError, match="Unsupported config option 'noSuchOptionEver'"):
        engine.call("config_set", changes={"noSuchOptionEver": True})


def test_hidden_allowlisted_option_and_config_not_shown_blocker(engine):
    _build(engine, [[(_SPARK, 20)]])
    cfg = engine.call("config_get")
    by_var = {row["var"]: row for row in cfg["options"]}
    assert _HIDDEN_ALLOW in by_var and by_var[_HIDDEN_ALLOW]["shown"] is False
    assert not _blockers(engine.call("build_readiness", quick=True), "config_not_shown")

    updated = engine.call("config_set", changes={_HIDDEN_ALLOW: True})
    assert _HIDDEN_ALLOW in updated.get("notShown", [])
    assert "notShown" not in engine.call("config_get")

    before = _snapshot(engine)
    report = engine.call("build_readiness", quick=True)
    assert _snapshot(engine) == before
    (blocker,) = _blockers(report, "config_not_shown")
    assert (blocker["severity"], blocker["subject"], blocker["nextTool"]) == ("medium", _HIDDEN_ALLOW, "set_config")
    assert report["blockerIds"][report["blockers"].index(blocker)] == f"config_not_shown:{_HIDDEN_ALLOW}"

    engine.call("config_set", changes={_HIDDEN_ALLOW: None})
    assert not _blockers(engine.call("build_readiness", quick=True), "config_not_shown")


def test_config_coverage_includes_untrialled_shown_settings(engine):
    _build(engine, [[(_SPARK, 20)]], custom_mods=_HINDERED_MOD)
    expected = {row["var"] for row in _shown_controls(engine) if row["section"] not in _OMITTED_SECTIONS}
    coverage = engine.call("config_coverage")
    rows = {row["var"]: row for row in [*coverage["set"], *coverage["unset"]]}
    assert set(rows) == expected
    for setting in ("ailmentMode", "cooldownMode", "ignoreJewelLimits"):
        assert setting in rows
        assert rows[setting]["trial"] is None
        assert rows[setting]["reason"] == "calculation setting, not trialled"
