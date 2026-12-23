"""Every build_readiness result carries unique blockerIds, merging colliding rows cleanly."""

import json
from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec
from test_build_readiness import _ARC, _SPARK, _SUPPORTS, _blockers, _build, _snapshot

pytestmark = pytest.mark.engine

_BLOOD_RAGE = "BloodRagePlayer"
_QUALITY_STAT = "damage_+%_if_consumed_frenzy_charge_recently"
_BUFF_STAT = "blood_rage_surpassing_chance_%_to_gain_frenzy_charge_per_rage_consumed"
_HERALD = "HeraldOfBloodPlayer"
_UNPARSED_NODE = 61615
_BLOOD_RAGE_ID = f"unmodelled_mechanic:unmapped_skill_stat:{_BLOOD_RAGE}"


def _set_quality(engine, group_index, quality):
    root = ET.fromstring(engine.call("build_export")["xml"])
    group = root.findall("Skills/SkillSet/Skill")[group_index - 1]
    group.find("Gem").set("quality", str(quality))
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def test_blood_rage_quality_and_buff_gaps_merge_to_one_id(engine):
    _build(engine, [[(_BLOOD_RAGE, 1)]], main=1)
    _set_quality(engine, 1, 20)

    gaps = [
        gap for gap in engine.call("damage_audit")["engineGaps"]
        if gap["code"] == "unmapped_skill_stat" and gap["detail"].get("skillId") == _BLOOD_RAGE
    ]
    assert {gap["detail"].get("source") for gap in gaps} == {"quality", "buff"}

    before = _snapshot(engine)
    report = engine.call("build_readiness", quick=True)
    assert _snapshot(engine) == before
    ids = report["blockerIds"]
    assert len(set(ids)) == len(ids)

    matches = [
        row for row in _blockers(report, "unmodelled_mechanic")
        if row["detail"].get("skillId") == _BLOOD_RAGE
    ]
    (blocker,) = matches
    assert ids[report["blockers"].index(blocker)] == _BLOOD_RAGE_ID
    assert {_QUALITY_STAT, _BUFF_STAT} <= set(blocker["detail"]["stats"])

    ack = engine.call("build_readiness", quick=True, acknowledge={_BLOOD_RAGE_ID: "PoB 0.26 omits both stats."})
    assert _BLOOD_RAGE_ID not in ack["blockerIds"]
    assert len(set(ack["blockerIds"])) == len(ack["blockerIds"])
    assert any(row["id"] == _BLOOD_RAGE_ID for row in ack["acknowledged"])


def test_duplicate_ids_merged_for_any_blocker_code(engine):
    lua = """
    local A, json = dofile(POBMCP_API_DIR .. "/readiness_ack.lua"), require("dkjson")
    local blockers = {
        { code = "open_support_sockets", severity = "medium", subject = "Spark", summary = "First.",
            detail = { group = 1, value = 0 }, nextTool = "supports_rank" },
        { code = "open_support_sockets", severity = "high", subject = "Spark", summary = "Second.",
            detail = { group = 1, value = 0 }, nextTool = "supports_rank" },
        { code = "unmodelled_mechanic", severity = "medium", subject = "Spark", summary = "Quality.",
            detail = { code = "unmapped_skill_stat", skillId = "SparkPlayer", stats = { "stat_a" } }, nextTool = "damage_audit" },
        { code = "unmodelled_mechanic", severity = "medium", subject = "Spark", summary = "Buff.",
            detail = { code = "unmapped_skill_stat", skillId = "SparkPlayer", stats = { "stat_b" } }, nextTool = "damage_audit" },
    }
    local kept, ids = A.settle(blockers, {}, {})
    local acked = {}
    local left, leftIds = A.settle(blockers, acked, { ["unmodelled_mechanic:unmapped_skill_stat:SparkPlayer"] = "Known." })
    return json.encode({ ids = ids, kept = kept, leftIds = leftIds, acked = acked })
    """
    result = json.loads(lua_exec(engine, lua))
    assert result["ids"] == ["open_support_sockets:1", "unmodelled_mechanic:unmapped_skill_stat:SparkPlayer"]
    assert result["kept"][0]["severity"] == "high"
    assert result["kept"][1]["detail"]["stats"] == ["stat_a", "stat_b"]
    assert result["leftIds"] == ["open_support_sockets:1"]
    assert len(result["acked"]) == 1


def test_blocker_ids_unique_on_other_fixtures(engine):
    _build(engine, [[(_SPARK, 1)], [(_HERALD, 1)]], main=1)
    engine.call("passives_apply", nodes=[4739, 18845, _UNPARSED_NODE])
    first = engine.call("build_readiness", quick=True)
    assert len(first["blockerIds"]) > 0
    assert len(set(first["blockerIds"])) == len(first["blockerIds"])

    _build(engine, [[(_SPARK, 1), (_SUPPORTS[0], 1)], [(_ARC, 20)]], main=1)
    second = engine.call("build_readiness", quick=True)
    assert len(second["blockerIds"]) > 0
    assert len(set(second["blockerIds"])) == len(second["blockerIds"])
