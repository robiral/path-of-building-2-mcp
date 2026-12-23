"""Every build_readiness blocker carries an id and is resolved or acknowledged with a reason, never dropped."""

import asyncio
import json
import re

import pytest
from conftest import lua_exec
from mcp import ClientSession
from mcp.client.stdio import stdio_client
from test_build_readiness import _ARC, _BLINK, _BLOCKER_KEYS, _SPARK, _SUPPORTS, _blockers, _build, _snapshot
from test_passive_rebalance import _IDLE, _TRAVEL, _witch
from test_readiness_search_stdio import _server
from test_readiness_stdio import _section

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_REASON = "Kept on purpose in this fixture."
_CONDITION = "unset_relevant_condition"
_ID_PARTS = {
    "main_skill_not_top_damage": lambda detail: (detail["main"]["group"],),
    "open_support_sockets": lambda detail: (detail["group"],),
    "underleveled_gem": lambda detail: (detail["group"], detail["gem"]),
    _CONDITION: lambda detail: (detail["var"],),
    "profitable_passive_swaps": lambda detail: ("tree",),
    "passive_search_incomplete": lambda detail: ("tree",),
    "unspent_passive_points": lambda detail: ("tree",),
    "unspent_weapon_set_points": lambda detail: (detail["set"],),
    "empty_equipment_slot": lambda detail: (detail["slot"],),
    "unmet_requirement": lambda detail: (detail["attribute"],),
    "negative_spirit": lambda detail: ("spirit",),
    "config_not_shown": lambda detail: (detail["var"],),
    "unmodelled_mechanic": lambda detail: (detail["code"], detail.get("skillId") or detail.get("nodeId")),
    "weak_support": lambda detail: (detail["group"], detail["replaces"]["variantId"]),
}
_ALWAYS = {_CONDITION, "underleveled_gem", "unspent_weapon_set_points", "profitable_passive_swaps",
           "unmodelled_mechanic", "config_not_shown", "weak_support"}
_STRUCTURAL = {"unspent_passive_points", "empty_equipment_slot", "unmet_requirement"}
_RAISED_HERE = {"main_skill_not_top_damage", "open_support_sockets", "underleveled_gem", _CONDITION}
_ACK_KEYS = {"id", "code", "severity", "subject", "summary", "reason"}
_FINISH_SENTENCE = ("A generated or edited build is unfinished until `build_readiness()` returns `complete: true`, "
                    "with each blocker resolved, or acknowledged through `acknowledge` with its reason.")
_RANKED = {"group": 2, "value": 10, "untested": 0}
_SYNTHETIC = (
    ("main_skill_not_top_damage", {"main": {"group": 3}}, False),
    ("open_support_sockets", {"group": 2, "value": 10}, False),
    ("open_support_sockets", {"group": 2, "value": 10, "fits": 0}, True),
    ("open_support_sockets", {"group": 2, "value": 0}, True),
    ("open_support_sockets", {**_RANKED, "candidates": [{"groupDelta": 0, "mainDelta": -1}]}, True),
    ("open_support_sockets", {**_RANKED, "candidates": [{"groupDelta": 0, "mainDelta": 2}]}, False),
    ("open_support_sockets", {**_RANKED, "candidates": [{"groupDelta": 1, "mainDelta": 0}]}, False),
    ("open_support_sockets", {**_RANKED, "untested": 4, "candidates": []}, False),
    ("open_support_sockets", {**_RANKED, "candidates": [], "candidatesReason": "Ranking failed"}, False),
    ("underleveled_gem", {"group": 1, "gem": "Spark"}, True),
    (_CONDITION, {"var": "conditionEnemyShocked"}, True),
    ("profitable_passive_swaps", {}, True),
    ("passive_search_incomplete", {}, False),
    ("unspent_passive_points", {}, False),
    ("unspent_weapon_set_points", {"set": 2}, True),
    ("empty_equipment_slot", {"slot": "Weapon 1"}, True),
    ("empty_equipment_slot", {"slot": "Weapon 2"}, True),
    ("empty_equipment_slot", {"slot": "Body Armour"}, False),
    ("unmet_requirement", {"attribute": "Str"}, False),
    ("negative_spirit", {}, False),
    ("config_not_shown", {"var": "conditionEnemyShocked"}, True),
    ("unmodelled_mechanic", {"code": "unparsed_skill", "skillId": "SparkPlayer"}, True),
    ("unmodelled_mechanic", {"code": "unparsed_node", "nodeId": 4739}, True),
    ("weak_support", {"group": 1, "replaces": {"variantId": "SupportRapidCastingPlayer"}}, True),
)
_SETTLE = """
local A, json = dofile(POBMCP_API_DIR .. "/readiness_ack.lua"), require("dkjson")
local out = {}
for index, blocker in ipairs(json.decode([==[%s]==])) do
    local named, id = pcall(A.id, blocker)
    local row = { id = named and id or id.message }
    if named then
        local acknowledged = {}
        local settled, kept = pcall(A.settle, { blocker }, acknowledged, { [id] = "Reason." })
        row.acknowledged = settled and #kept == 0 and acknowledged[1].id == id and acknowledged[1].reason == "Reason."
        row.error = not settled and kept.message or nil
    end
    out[index] = row
end
return json.encode(out)
"""


def _expected_id(row):
    return ":".join(str(part) for part in (row["code"], *_ID_PARTS[row["code"]](row["detail"])))


def _ids(report):
    """The report's blocker ids, checked against the id rule of each row."""
    ids = report["blockerIds"]
    assert isinstance(ids, list) and ids == [_expected_id(row) for row in report["blockers"]]
    assert all(set(row) == _BLOCKER_KEYS and "id" not in row["detail"] for row in report["blockers"])
    return ids


def _may_acknowledge(row):
    code, detail = row["code"], row["detail"]
    if code == "empty_equipment_slot":
        return detail["slot"] in ("Weapon 1", "Weapon 2")
    if code == "open_support_sockets":
        ranked = "candidatesReason" not in detail and detail.get("untested") == 0
        return detail.get("fits") == 0 or detail["value"] <= 0 or ranked and not any(
            entry["groupDelta"] > 0 or entry["mainDelta"] > 0 for entry in detail["candidates"])
    return code in _ALWAYS


def _acknowledge_all(engine, report):
    """Acknowledges every blocker that may be acknowledged and checks what is left decides complete."""
    reasons = {bid: _REASON for bid, row in zip(_ids(report), report["blockers"], strict=True) if _may_acknowledge(row)}
    finished = engine.call("build_readiness", acknowledge=reasons)
    left = [row for row in finished["blockers"] if row["severity"] != "low"]
    assert finished["complete"] is (not left)
    assert not set(reasons) & set(_ids(finished))
    return finished, {row["code"] for row in left}


def _refused(engine, message, **args):
    with pytest.raises(PobError, match=message):
        engine.call("build_readiness", **args)


def test_ids_follow_the_blocker_rows(engine):
    _build(engine, [[(_SPARK, 1), (_SUPPORTS[0], 1)], [(_ARC, 20)]], main=1)
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    quick = engine.call("build_readiness", quick=True)
    assert _snapshot(engine) == before

    for result in (report, quick):
        raised = [bid for bid in _ids(result) if bid.split(":")[0] in _RAISED_HERE]
        conditions = [f"{_CONDITION}:{row['subject']}" for row in _blockers(result, _CONDITION)]
        assert conditions and raised == ["main_skill_not_top_damage:1", "open_support_sockets:1",
                                         "open_support_sockets:2", "underleveled_gem:1:Spark", *conditions]
    assert quick == engine.call("damage_audit")["readiness"]
    ranked, failed = (row["detail"] for row in _blockers(report, "open_support_sockets"))
    assert ranked["untested"] > 0 and "untested" not in failed and "candidatesReason" in failed
    assert all("untested" not in row["detail"] for row in _blockers(quick, "open_support_sockets"))

    _witch(engine, [*_TRAVEL, _IDLE])
    report = engine.call("build_readiness")
    (swaps,) = _blockers(report, "profitable_passive_swaps")
    assert _ids(report)[report["blockers"].index(swaps)] == "profitable_passive_swaps:tree"


def test_id_and_acknowledgement_rules(engine):
    rows = [{"code": code, "severity": "medium", "subject": "subject", "summary": "summary", "detail": detail,
             "nextTool": "supports_rank"} for code, detail, _ in _SYNTHETIC]
    assert {code for code, _, _ in _SYNTHETIC} == set(_ID_PARTS) and len(_ID_PARTS) == 14
    broken = [{"code": "brand_new_blocker", "detail": {}}, {"code": "underleveled_gem", "detail": {"group": 1}}]
    *settled, unruled, partial = json.loads(lua_exec(engine, _SETTLE % json.dumps(rows + broken)))

    for row, result, (code, _, allowed) in zip(rows, settled, _SYNTHETIC, strict=True):
        assert result["id"] == _expected_id(row), code
        assert result.get("acknowledged", False) is allowed, row
        assert allowed or f"Blocker {result['id']} may not be acknowledged" in result["error"], row
    assert "brand_new_blocker" in unruled["id"] and "no id rule" in unruled["id"]
    assert "underleveled_gem" in partial["id"] and "acknowledged" not in partial


def test_acknowledged_condition_matches_excluded(engine):
    _build(engine, [[(_SPARK, 20), *((support, 1) for support in _SUPPORTS)]])
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    flagged = _blockers(report, _CONDITION)
    assert len(flagged) > 1
    detail = flagged[0]["detail"]
    var, blocker_id = detail["var"], _ids(report)[report["blockers"].index(flagged[0])]
    assert blocker_id == f"{_CONDITION}:{var}"

    excused = engine.call("build_readiness", excluded={var: _REASON})
    noted = engine.call("build_readiness", acknowledge={blocker_id: _REASON})
    assert noted["acknowledged"] == excused["acknowledged"] == [
        {"var": var, "label": detail["label"], "reason": _REASON, "trial": detail["trial"],
         "deltaPercent": detail["deltaPercent"]}]
    assert _ids(noted) == _ids(excused) == [bid for bid in _ids(report) if bid != blocker_id]
    assert noted["complete"] is False and noted["configCoverage"] == report["configCoverage"]
    both = engine.call("build_readiness", excluded={var: "Excluded."}, acknowledge={blocker_id: "Acknowledged."})
    assert [row["reason"] for row in both["acknowledged"]] == ["Acknowledged."]

    finished, left = _acknowledge_all(engine, report)
    assert left <= _STRUCTURAL and not _blockers(finished, _CONDITION)
    assert {row["var"] for row in finished["acknowledged"] if "var" in row} == {row["subject"] for row in flagged}
    assert _snapshot(engine) == before


def test_acknowledged_gem_and_idle_socket(engine):
    _build(engine, [[(_SPARK, 5)], [(_BLINK, 1)]], level=50)
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    (gem,) = _blockers(report, "underleveled_gem")
    idle = next(row for row in _blockers(report, "open_support_sockets") if row["detail"]["group"] == 2)
    assert idle["detail"]["value"] == 0 and {"underleveled_gem:1:Spark", "open_support_sockets:2"} <= set(_ids(report))

    noted = engine.call("build_readiness", acknowledge={"underleveled_gem:1:Spark": _REASON})
    assert not _blockers(noted, "underleveled_gem") and noted["gems"] == report["gems"]
    assert _ids(noted) == [bid for bid in _ids(report) if bid != "underleveled_gem:1:Spark"]
    assert noted["acknowledged"] == [{"id": "underleveled_gem:1:Spark", "code": "underleveled_gem",
                                      "severity": "medium", "subject": "Spark", "summary": gem["summary"],
                                      "reason": _REASON}]

    noted = engine.call("build_readiness", acknowledge={"open_support_sockets:2": "Blink deals no damage."})
    assert "open_support_sockets:2" not in _ids(noted) and "open_support_sockets:1" in _ids(noted)
    (row,) = noted["acknowledged"]
    assert set(row) == _ACK_KEYS and (row["id"], row["code"], row["subject"], row["summary"], row["reason"]) == (
        "open_support_sockets:2", "open_support_sockets", "Blink", idle["summary"], "Blink deals no damage.")

    finished, left = _acknowledge_all(engine, report)
    acknowledged = {row["id"] for row in finished["acknowledged"] if "id" in row}
    assert {"underleveled_gem:1:Spark", "open_support_sockets:2"} <= acknowledged
    assert left <= _STRUCTURAL | {"open_support_sockets"}
    assert _snapshot(engine) == before


def test_refused_acknowledgements_leave_the_build_alone(engine):
    _build(engine, [[(_SPARK, 1), (_SUPPORTS[0], 1)], [(_ARC, 20)]], main=1)
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    socket = _blockers(report, "open_support_sockets")[0]
    assert socket["severity"] == "high" and socket["detail"]["candidates"][0]["groupDelta"] > 0
    unset = {row["var"]: row.get("deltaPercent", 0) for row in report["configCoverage"]["unset"]}
    idle = min(var for var, delta in unset.items() if delta < 1)

    for blocker_id in ("underleveled_gem:9:Spark", f"{_CONDITION}:{idle}", f"{_CONDITION}:notAnOption"):
        _refused(engine, re.escape(blocker_id) + ", which matches no current blocker", acknowledge={blocker_id: _REASON})
    _refused(engine, "unspent_passive_points:tree", acknowledge={"unspent_passive_points:tree": _REASON})
    _refused(engine, "underleveled_gem:9:Spark",
             acknowledge={"underleveled_gem:1:Spark": _REASON, "underleveled_gem:9:Spark": _REASON})
    for blocker_id in ("main_skill_not_top_damage:1", "open_support_sockets:1"):
        _refused(engine, f"Blocker {blocker_id} may not be acknowledged", acknowledge={blocker_id: _REASON})
    for reason in (" ", "", 3):
        _refused(engine, "Each acknowledged blocker needs a reason", acknowledge={"underleveled_gem:1:Spark": reason})
    _refused(engine, "acknowledge maps blocker ids to reasons", acknowledge="underleveled_gem:1:Spark")
    _refused(engine, "excluded names notAnOption, which is not a config option", excluded={"notAnOption": _REASON})
    _refused(engine, "excluded names notAnOption", excluded={"notAnOption": _REASON},
             acknowledge={"underleveled_gem:1:Spark": _REASON})
    assert _snapshot(engine) == before

    tolerated = engine.call("build_readiness", excluded={idle: _REASON})
    assert tolerated["acknowledged"] == [] and _ids(tolerated) == _ids(report)
    assert _snapshot(engine) == before


def test_acknowledge_through_mcp(engine, tmp_path):
    _build(engine, [[(_SPARK, 10), (_SUPPORTS[0], 1)]])
    asyncio.run(_exercise(_server(tmp_path), engine.call("build_export")["xml"]))


async def _exercise(params, xml):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        tool = {entry.name: entry for entry in (await session.list_tools()).tools}["build_readiness"]
        kinds = tool.input_schema["properties"]["acknowledge"]["anyOf"]
        (bounded,) = [kind for kind in kinds if kind["type"] == "object"]
        ((pattern, reason),) = bounded["patternProperties"].items()
        assert (bounded["maxProperties"], pattern, reason["maxLength"]) == (80, r"^[a-z_]+:.+$", 240)
        assert all(word in tool.description for word in ("blockerIds", "acknowledge={id: reason}", "may not be"))
        assert "measured cost" not in tool.description

        guide = (await session.read_resource("pob://guides/construction")).contents[0].text
        finishing = " ".join(_section(guide, "Finishing a build").split())
        assert _FINISH_SENTENCE in finishing and "blockerIds" in finishing
        assert "listed with its measured cost" not in finishing

        async def call(name, **kwargs):
            reply = await session.call_tool(name, kwargs)
            assert not reply.is_error, reply.content
            return json.loads(reply.content[0].text)

        await call("load_build", source=xml)
        before = await call("export_build")
        report = await call("build_readiness")
        ids = _ids(report)
        condition = next(bid for bid in ids if bid.startswith(_CONDITION))
        reasons = {"underleveled_gem:1:Spark": _REASON, condition: "No source in this fixture."}
        assert set(reasons) <= set(ids)

        noted = await call("build_readiness", acknowledge=reasons)
        assert _ids(noted) == [bid for bid in ids if bid not in reasons]
        by_condition, by_id = noted["acknowledged"]
        assert (by_condition["var"], by_condition["reason"]) == (condition.split(":", 1)[1], reasons[condition])
        assert set(by_id) == _ACK_KEYS and (by_id["id"], by_id["reason"]) == ("underleveled_gem:1:Spark", _REASON)

        for rejected in ({"No Colon": _REASON}, {"underleveled_gem:1:Spark": "x" * 241}):
            assert (await session.call_tool("build_readiness", {"acknowledge": rejected})).is_error
        for argument, named in (("acknowledge", "underleveled_gem:9:Spark"), ("acknowledge", "open_support_sockets:1"),
                                ("excluded", "notAnOption")):
            reply = await session.call_tool("build_readiness", {argument: {named: _REASON}})
            assert reply.is_error and named in reply.content[0].text
        assert await call("export_build") == before
