"""Readiness gates report an unfinished build instead of letting an audit call it done."""

from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec
from test_engine_gaps import _build_fixture, _state

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_WAND = "Rarity: NORMAL\nTwig Wand\n"
_SPARK, _ARC, _BLINK = "SparkPlayer", "ArcPlayer", "BlinkReservationPlayer"
_SUPPORTS = (
    "SupportControlledDestructionPlayer",
    "SupportAddedLightningDamagePlayer",
    "SupportRapidCastingPlayer",
    "SupportProjectileDecelerationPlayer",
    "SupportConsideredCastingPlayer",
)
_HINDERED_MOD = "30% increased Damage with Hits against Hindered Enemies"
_CHECK = "conditionEnemyHindered"
_COUNT = "enemyDistance"
_KILL_MODS = (
    "20% increased Damage if you've Killed Recently\n"
    "2% increased Damage per Enemy Killed Recently, up to 10%\n"
    "1% increased Damage per Rage\n"
    "Gain 5 Rage on Hit"
)
_BLOCKER_KEYS = {"code", "severity", "subject", "summary", "detail", "nextTool"}


def _build(engine, groups, level=90, main=1, custom_mods=None):
    """Loads a Witch whose socket groups are lists of (skillId, gemLevel)."""
    _build_fixture(engine, "Witch", [(groups[0][0][0], 0)], _WAND, level=level, custom_mods=custom_mods)
    root = ET.fromstring(engine.call("build_export")["xml"])
    skill_set = root.find("Skills/SkillSet")
    for stale in skill_set.findall("Skill"):
        skill_set.remove(stale)
    for gems in groups:
        group = ET.SubElement(skill_set, "Skill", enabled="true", includeInFullDPS="true")
        for skill_id, gem_level in gems:
            ET.SubElement(group, "Gem", skillId=skill_id, enabled="true", level=str(gem_level), quality="0")
    root.find("Build").set("mainSocketGroup", str(main))
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


_HISTORY = """
local history = POBMCP.util.history
local rows = { tostring(history) }
for _, entry in ipairs(history) do rows[#rows + 1] = entry.label .. #entry.xml end
return table.concat(rows, "|")
"""


def _snapshot(engine):
    """Export, config and build info plus the identity and entries of the undo history."""
    return (*_state(engine), lua_exec(engine, _HISTORY))


def _blockers(report, code):
    rows = [row for row in report["blockers"] if row["code"] == code]
    assert all(set(row) == _BLOCKER_KEYS for row in rows)
    return rows


def _unset(coverage):
    return {row["var"]: row for row in coverage["unset"]}


def _combined(engine, group):
    return engine.call("skill_stats", group=group, stats=["CombinedDPS"])["values"]["CombinedDPS"]


def _full_dps(engine):
    return engine.call("calc_stats", stats=["FullDPS"])["values"]["FullDPS"]


def _socket(row):
    return row["group"], row["used"], row["limit"], row["open"], row["estimated"]


def test_open_sockets(engine):
    _build(engine, [[(_SPARK, 20), (_SUPPORTS[0], 1)]])
    report = engine.call("build_readiness")
    (blocker,) = _blockers(report, "open_support_sockets")
    assert (blocker["severity"], blocker["subject"], blocker["nextTool"]) == ("high", "Spark", "supports_rank")
    assert _socket(blocker["detail"]) == (1, 1, 5, 4, False)
    assert report["sockets"] == [blocker["detail"]]
    assert report["complete"] is False

    _build(engine, [[(_SPARK, 20), *((support, 1) for support in _SUPPORTS)]])
    report = engine.call("build_readiness")
    assert not _blockers(report, "open_support_sockets")
    assert [_socket(row) for row in report["sockets"]] == [(1, 5, 5, 0, False)]
    assert report["complete"] is False
    reasons = {row["subject"]: "Not sustained in this fixture." for row in _blockers(report, "unset_relevant_condition")}
    finished = engine.call("build_readiness", excluded=reasons)
    assert {row["var"] for row in finished["acknowledged"]} == set(reasons) and finished["complete"] is False
    assert {row["code"] for row in finished["blockers"] if row["severity"] != "low"} <= {
        "unspent_passive_points", "empty_equipment_slot", "unmet_requirement"}

    _build(engine, [[(_SPARK, 5), (_SUPPORTS[0], 1)]], level=40)
    (blocker,) = _blockers(engine.call("build_readiness"), "open_support_sockets")
    assert blocker["severity"] == "medium"
    assert _socket(blocker["detail"]) == (1, 1, 3, 2, True)


def test_main_skill(engine):
    _build(engine, [[(_SPARK, 1)], [(_ARC, 20)]], main=1)
    weak, strong = _combined(engine, 1), _combined(engine, 2)
    assert strong > weak * 1.05 > 0
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    assert _snapshot(engine) == before
    (blocker,) = _blockers(report, "main_skill_not_top_damage")
    assert (blocker["severity"], blocker["subject"], blocker["nextTool"]) == ("high", "Spark", "set_main_skill")
    detail = blocker["detail"]
    main = {"group": 1, "skill": "Spark", "metric": "CombinedDPS", "value": pytest.approx(weak), "weaponSets": [1, 2]}
    top = {"group": 2, "skill": "Arc", "metric": "CombinedDPS", "value": pytest.approx(strong), "weaponSets": [1, 2]}
    assert detail["main"] == main and detail["top"] == top and detail["groups"] == [main, top]
    state = report["displayState"]
    assert detail["fullDpsGroups"] == state["fullDpsGroups"] == [1, 2]
    assert (state["mainSocketGroup"], state["skill"], state["metric"]) == (1, "Spark", "FullDPS")
    assert state["value"] == pytest.approx(_full_dps(engine))
    assert (report["configCoverage"]["group"], report["configCoverage"]["skill"]) == (2, "Arc")

    coverage = engine.call("config_coverage", group=2)
    assert (coverage["group"], coverage["skill"]) == (2, "Arc")
    with pytest.raises(PobError, match="Unknown or disabled socket group 3"):
        engine.call("config_coverage", group=3)
    assert _snapshot(engine) == before

    engine.call("skill_select", group=2)
    report = engine.call("build_readiness")
    assert not _blockers(report, "main_skill_not_top_damage")
    assert report["displayState"]["mainSocketGroup"] == report["configCoverage"]["group"] == 2


def test_config_coverage(engine):
    _build(engine, [[(_SPARK, 20)]], custom_mods=_HINDERED_MOD)
    base = _full_dps(engine)
    before = _snapshot(engine)
    coverage = engine.call("config_coverage")
    assert _snapshot(engine) == before

    assert (coverage["metric"], coverage["group"], coverage["skill"]) == ("FullDPS", 1, "Spark")
    assert coverage["metricBefore"] == pytest.approx(base) and coverage["set"] == []
    unset = _unset(coverage)
    row = unset[_CHECK]
    assert (row["label"], row["type"], row["current"], row["trial"]) == ("Is the enemy Hindered?", "check", None, True)
    assert row["metricBefore"] == pytest.approx(base) and row["metricAfter"] > base * 1.2
    assert row["deltaPercent"] == pytest.approx((row["metricAfter"] - base) / base * 100, abs=0.01)
    assert unset[_COUNT]["trial"] is None and unset[_COUNT]["reason"] == "no natural maximum"
    assert "deltaPercent" not in unset[_COUNT]
    assert not any(var.startswith("enemy") and var != _COUNT or var.startswith("quest") for var in unset)
    measured = [entry for entry in coverage["unset"] if entry["trial"] is not None]
    assert coverage["tested"] >= len(measured) > 0
    assert coverage["skipped"] == len(coverage["unset"]) - len(measured) > 0

    relevant = {var for var, entry in unset.items() if entry.get("deltaPercent", 0) >= 1}
    idle = set(unset) - relevant
    assert _CHECK in relevant and idle
    report = engine.call("build_readiness")
    flagged = _blockers(report, "unset_relevant_condition")
    assert {entry["subject"] for entry in flagged} == relevant
    assert all(entry["severity"] == "medium" and entry["nextTool"] == "set_config" for entry in flagged)
    assert report["acknowledged"] == [] and report["configCoverage"] == coverage

    reasons = {_CHECK: "No Hinder source in this build.", min(idle): "Changes nothing."}
    report = engine.call("build_readiness", excluded=reasons)
    assert {entry["subject"] for entry in _blockers(report, "unset_relevant_condition")} == relevant - {_CHECK}
    assert report["acknowledged"] == [{"var": _CHECK, "label": row["label"], "reason": reasons[_CHECK],
                                       "trial": True, "deltaPercent": row["deltaPercent"]}]
    with pytest.raises(PobError, match="Each excluded config option needs a reason"):
        engine.call("build_readiness", excluded={_CHECK: " "})
    assert _snapshot(engine) == before

    engine.call("config_set", changes={_CHECK: True})
    assert _full_dps(engine) == pytest.approx(row["metricAfter"])
    coverage = engine.call("config_coverage")
    assert [entry["var"] for entry in coverage["set"]] == [_CHECK]
    assert _CHECK not in _unset(coverage)


def test_count_and_implied_options(engine):
    _build(engine, [[(_SPARK, 20)]], custom_mods=_KILL_MODS)
    maximum = engine.call("calc_stats", stats=["MaximumRage"])["values"]["MaximumRage"]
    unset = _unset(engine.call("config_coverage"))
    assert unset["multiplierRage"]["trial"] == maximum > 0 and unset["multiplierRage"]["deltaPercent"] >= 1
    assert unset["multiplierKilledRecently"]["trial"] is None
    assert unset["multiplierKilledRecently"]["reason"] == "no natural maximum"
    assert unset["conditionKilledRecently"]["trial"] is True and unset["conditionKilledRecently"]["deltaPercent"] >= 1

    engine.call("config_set", changes={"multiplierKilledRecently": 3})
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    assert _snapshot(engine) == before
    implied = _unset(report["configCoverage"])["conditionKilledRecently"]
    assert implied["trial"] is None and implied["reason"] == "already implied by multiplierKilledRecently"
    subjects = {row["subject"] for row in _blockers(report, "unset_relevant_condition")}
    assert "multiplierRage" in subjects and "conditionKilledRecently" not in subjects

    capped = engine.call("config_coverage", cap=1)
    assert (capped["tested"], capped["cap"]) == (1, 1)
    assert len([row for row in capped["unset"] if row["trial"] is not None]) == 1
    assert "trial cap reached" in {row.get("reason") for row in capped["unset"]}
    with pytest.raises(PobError, match="Expected cap 0 through 80"):
        engine.call("config_coverage", cap=81)


def test_gem_levels(engine):
    level = 50
    requirement = [lua_exec(engine, f"return POBMCP.util.build().data.skills.{_SPARK}.levels[{gem}].levelRequirement")
                   for gem in range(1, 21)]
    attainable = max(gem for gem, required in enumerate(requirement, 1) if required <= level)
    assert 5 < attainable < 20

    _build(engine, [[(_SPARK, 5)], [(_BLINK, 1)]], level=level)
    report = engine.call("build_readiness")
    (blocker,) = _blockers(report, "underleveled_gem")
    assert (blocker["severity"], blocker["subject"]) == ("medium", "Spark")
    detail = blocker["detail"]
    assert (detail["group"], detail["gem"], detail["level"], detail["attainable"]) == (1, "Spark", 5, attainable)
    assert detail["requirements"]["level"] == requirement[attainable - 1]
    assert detail["requirements"]["Int"] > 0 and detail["requirements"]["Str"] == 0
    assert report["gems"] == [detail]

    _build(engine, [[(_SPARK, attainable)], [(_BLINK, 1)]], level=level)
    report = engine.call("build_readiness")
    assert not _blockers(report, "underleveled_gem")
    assert [(row["gem"], row["level"], row["attainable"]) for row in report["gems"]] == [("Spark", attainable, attainable)]


def test_audit_carries_readiness(engine):
    _build(engine, [[(_SPARK, 10), (_SUPPORTS[0], 1)]])
    before = _snapshot(engine)
    readiness = engine.call("damage_audit")["readiness"]
    assert _snapshot(engine) == before
    assert readiness["complete"] is False
    codes = {row["code"] for row in readiness["blockers"]}
    assert {"open_support_sockets", "underleveled_gem", "unset_relevant_condition"} <= codes
    assert readiness == engine.call("build_readiness", quick=True)
    assert readiness["configCoverage"]["cap"] == 40 and "unset" not in readiness["configCoverage"]

    engine.call("build_new", className="Witch", level=90)
    before = _snapshot(engine)
    readiness = engine.call("damage_audit")["readiness"]
    assert _snapshot(engine) == before
    assert "error" not in readiness and isinstance(readiness["complete"], bool)
    assert isinstance(readiness["blockers"], list) and readiness["sockets"] == [] and readiness["gems"] == []
