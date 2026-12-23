"""Structural finish gates report unspent points, empty slots, unmet attributes and negative Spirit."""

import json

import pytest
from conftest import lua_exec
from test_build_readiness import _SPARK, _SUPPORTS, _blockers, _build, _snapshot
from test_readiness_spirit import _groups, _shown

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_REASON = "Kept on purpose in this fixture."
_GREATCLUB = "Rarity: NORMAL\nFelled Greatclub\n"
_BOW = "Rarity: NORMAL\nCrude Bow\n"
_TWO_HAND_MACE_BASE = "Felled Greatclub"
_BOW_BASE = "Crude Bow"

_CLEAR_SLOT = """
local build = POBMCP.util.build()
local slot = build.itemsTab.slots[%s]
slot:SetSelItemId(0)
build.itemsTab:PopulateSlots()
POBMCP.util.recalc()
"""

_ADD_WS_NODES = """
local spec = POBMCP.util.build().spec
local ws, want, skip = %d, %d, {}
for _, id in ipairs(require("dkjson").decode([==[%s]==])) do skip[id] = true end
local out = {}
local function pick()
	local seen, queue, head = {}, {}, 1
	for id, node in pairs(spec.allocNodes) do
		seen[id] = true
		if (node.allocMode or 0) == ws or (node.allocMode or 0) == 0 then
			table.insert(queue, node)
		end
	end
	while queue[head] do
		local cur = queue[head]
		head = head + 1
		for _, nxt in ipairs(cur.linked or {}) do
			if not seen[nxt.id] and not skip[nxt.id] and not nxt.alloc
				and (nxt.type == "Normal" or nxt.type == "Notable")
				and not nxt.ascendancyName and not nxt.containJewelSocket and not nxt.isMultipleChoiceOption then
				seen[nxt.id] = true
				local path = spec:GetAllocationPath(nxt, ws)
				if path and #path == 1 and path.root and spec:CanPathThroughAllocMode(ws, path.root) then
					return nxt
				end
			end
		end
	end
end
while #out < want do
	local node = pick()
	if not node then break end
	spec.allocMode = ws
	spec:AllocNode(node, spec:GetAllocationPath(node, ws))
	spec.allocMode = 0
	table.insert(out, node.id)
end
POBMCP.util.recalc()
return require("dkjson").encode(out)
"""


def _equip_one(engine, slot, raw):
    engine.call("equipment_apply", items=[{"slot": slot, "raw": raw}])


def _clear_slot(engine, slot):
    lua_exec(engine, _CLEAR_SLOT % json.dumps(slot))


def test_unspent_passive_points_and_weapon_sets(engine):
    _build(engine, [[(_SPARK, 1)]], level=90)
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    assert _snapshot(engine) == before
    (blocker,) = _blockers(report, "unspent_passive_points")
    assert (blocker["severity"], blocker["nextTool"]) == ("high", "assemble_build")
    detail = blocker["detail"]
    assert detail["used"] == 0 and detail["levelPoints"] == 89 and detail["questPoints"] == 24
    assert detail["available"] == 113 + detail["extraPoints"] and detail["unspent"] == detail["available"]
    assert report["blockerIds"][report["blockers"].index(blocker)] == "unspent_passive_points:tree"

    engine.call("build_new", className="Witch", level=2)
    engine.call("gems_apply", skill="Spark")
    first = engine.call("passives_search", allocated=False, limit=5)["nodes"][0]
    engine.call("passives_apply", nodes=[first["id"]])
    spent = engine.call("build_readiness")
    assert not _blockers(spent, "unspent_passive_points")

    engine.call("build_new", className="Witch", level=90)
    engine.call("gems_apply", skill="Spark")
    engine.call("passives_apply", nodes=[4739])
    set1 = json.loads(lua_exec(engine, _ADD_WS_NODES % (1, 3, "[]")))
    set2 = json.loads(lua_exec(engine, _ADD_WS_NODES % (2, 5, json.dumps(set1))))
    assert len(set1) == 3 and len(set2) == 5

    ws_report = engine.call("build_readiness")
    (ws_blocker,) = _blockers(ws_report, "unspent_weapon_set_points")
    assert (ws_blocker["severity"], ws_blocker["nextTool"]) == ("medium", "assemble_build")
    assert ws_blocker["detail"] == {"set": 1, "count": 3, "otherSet": 2, "otherCount": 5}
    assert ws_report["blockerIds"][ws_report["blockers"].index(ws_blocker)] == "unspent_weapon_set_points:1"

    added = json.loads(lua_exec(engine, _ADD_WS_NODES % (1, 2, json.dumps(set1 + set2))))
    assert len(added) == 2
    assert not _blockers(engine.call("build_readiness"), "unspent_weapon_set_points")


def test_empty_equipment_slots_and_two_handed_offhand(engine):
    engine.call("build_new", className="Witch", level=10)
    engine.call("gems_apply", skill="Spark")
    engine.call("equipment_apply", auto=True, skill="Spark")
    assert not _blockers(engine.call("build_readiness"), "empty_equipment_slot")

    _clear_slot(engine, "Body Armour")
    report = engine.call("build_readiness")
    (armour,) = _blockers(report, "empty_equipment_slot")
    assert (armour["severity"], armour["subject"], armour["nextTool"]) == ("high", "Body Armour", "assemble_build")
    assert armour["detail"] == {"slot": "Body Armour"}
    assert report["blockerIds"][report["blockers"].index(armour)] == "empty_equipment_slot:Body Armour"

    _clear_slot(engine, "Weapon 2")
    _equip_one(engine, "Weapon 1", _GREATCLUB)
    assert lua_exec(engine, 'return POBMCP.util.build().itemsTab.items[POBMCP.util.build().itemsTab.slots["Weapon 1"].selItemId].baseName') == _TWO_HAND_MACE_BASE.encode()
    mace_slots = {row["detail"]["slot"] for row in _blockers(engine.call("build_readiness"), "empty_equipment_slot")}
    assert "Body Armour" in mace_slots and "Weapon 2" not in mace_slots

    _equip_one(engine, "Weapon 1", _BOW)
    assert lua_exec(engine, 'return POBMCP.util.build().itemsTab.items[POBMCP.util.build().itemsTab.slots["Weapon 1"].selItemId].baseName') == _BOW_BASE.encode()
    bow_slots = {row["detail"]["slot"] for row in _blockers(engine.call("build_readiness"), "empty_equipment_slot")}
    assert {"Body Armour", "Weapon 2"} <= bow_slots


def test_unmet_requirement_and_negative_spirit(engine):
    _build(engine, [[(_SPARK, 20)]], level=90)
    report = engine.call("build_readiness")
    int_rows = [row for row in _blockers(report, "unmet_requirement") if row["detail"]["attribute"] == "Int"]
    (int_blocker,) = int_rows
    assert (int_blocker["severity"], int_blocker["nextTool"]) == ("high", "assemble_build")
    assert int_blocker["detail"]["required"] > int_blocker["detail"]["actual"]
    assert report["blockerIds"][report["blockers"].index(int_blocker)] == "unmet_requirement:Int"

    sets = [(2,), (1,), (1,)]
    _groups(engine, sets, main=2)
    overspent = _shown(engine)
    _groups(engine, sets, main=1)
    hidden = _shown(engine)
    assert overspent < 0 < hidden
    spirit_report = engine.call("build_readiness")
    (spirit_blocker,) = _blockers(spirit_report, "negative_spirit")
    assert (spirit_blocker["severity"], spirit_blocker["nextTool"]) == ("high", "assemble_build")
    assert spirit_blocker["detail"] == {
        "perSet": [{"set": 1, "group": 2, "unreserved": overspent}, {"set": 2, "group": 1, "unreserved": hidden}],
        "minimum": overspent,
    }
    assert spirit_report["blockerIds"][spirit_report["blockers"].index(spirit_blocker)] == "negative_spirit:spirit"


def test_weapon_acknowledgement_and_complete_build(engine):
    engine.call("build_new", className="Witch", level=2)
    engine.call("gems_apply", skill="Spark")
    engine.call("equipment_apply", auto=True, skill="Spark")
    first = engine.call("passives_search", allocated=False, limit=5)["nodes"][0]
    engine.call("passives_apply", nodes=[first["id"]])
    limit = engine.call("build_readiness")["sockets"][0]["limit"]
    for _ in range(limit):
        rows = engine.call("supports_rank", group=1, limit=1)["rows"]
        if not rows:
            break
        engine.call("gems_apply", **rows[0]["apply"])

    report = engine.call("build_readiness")
    for code in ("unspent_passive_points", "empty_equipment_slot", "unmet_requirement", "negative_spirit",
                 "open_support_sockets"):
        assert not _blockers(report, code)
    reasons = {bid: _REASON for bid in report["blockerIds"]}
    finished = engine.call("build_readiness", acknowledge=reasons)
    assert finished["complete"] is True and finished["blockers"] == []

    _clear_slot(engine, "Body Armour")
    _clear_slot(engine, "Weapon 2")
    _equip_one(engine, "Weapon 1", _BOW)
    ack_w2 = engine.call("build_readiness", acknowledge={"empty_equipment_slot:Weapon 2": "No quiver equipped."})
    assert "empty_equipment_slot:Weapon 2" not in ack_w2["blockerIds"]
    assert any(row["id"] == "empty_equipment_slot:Weapon 2" for row in ack_w2["acknowledged"])
    with pytest.raises(PobError, match="empty_equipment_slot:Body Armour may not be acknowledged"):
        engine.call("build_readiness", acknowledge={"empty_equipment_slot:Body Armour": _REASON})
    _build(engine, [[(_SPARK, 1)]], level=90)
    with pytest.raises(PobError, match="unspent_passive_points:tree may not be acknowledged"):
        engine.call("build_readiness", acknowledge={"unspent_passive_points:tree": _REASON})
