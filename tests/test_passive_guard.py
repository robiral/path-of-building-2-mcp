"""passives_rebalance protects unparsed and kept nodes, retries alternative removals and warns cleanly."""

import json
from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec
from test_build_readiness import _SPARK, _blockers, _build, _full_dps, _snapshot
from test_passive_rebalance import _DAMAGE, _IDLE, _TRAVEL, _witch

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_UNPARSED = 61615
_ATTR_NODE = 22419
_ADD_SHARED = """
local spec = POBMCP.util.build().spec
local want, skip = %d, {}
for _, id in ipairs(require("dkjson").decode([==[%s]==])) do skip[id] = true end
local out = {}
while #out < want do
	local picked
	local seen, queue, head = {}, {}, 1
	for id, node in pairs(spec.allocNodes) do
		seen[id] = true
		table.insert(queue, node)
	end
	while queue[head] and not picked do
		local cur = queue[head]
		head = head + 1
		for _, nxt in ipairs(cur.linked or {}) do
			if not seen[nxt.id] and not skip[nxt.id] and not nxt.alloc
				and (nxt.type == "Normal" or nxt.type == "Notable")
				and not nxt.ascendancyName and not nxt.containJewelSocket
				and not nxt.isMultipleChoiceOption and not nxt.isAttribute then
				seen[nxt.id] = true
				local path = spec:GetAllocationPath(nxt, 0)
				if path and #path == 1 and path.root and path.root.alloc then picked = nxt end
			end
		end
	end
	if not picked then break end
	spec:AllocNode(picked, spec:GetAllocationPath(picked, 0))
	table.insert(out, picked.id)
end
POBMCP.util.recalc()
return require("dkjson").encode(out)
"""


_RING_INT = "Rarity: RARE\nTest Band\nIron Ring\n--------\n+1 to Intelligence\n"


def test_protected_unparsed_and_keep_nodes(engine):
    _witch(engine, [*_TRAVEL, _IDLE])
    engine.call("passives_apply", nodes=[_UNPARSED])
    before = _snapshot(engine)
    proposal = engine.call("passives_rebalance")
    assert _snapshot(engine) == before
    protected = {row["id"]: row for row in proposal["protected"]}
    assert _UNPARSED in protected and protected[_UNPARSED]["reason"] == "unparsed"
    assert protected[_UNPARSED]["lines"]
    assert _UNPARSED not in proposal["remove"]

    _witch(engine, [*_TRAVEL, _IDLE])
    kept = engine.call("passives_rebalance", keep=[_IDLE])
    kept_map = {row["id"]: row for row in kept["protected"]}
    assert kept_map[_IDLE]["reason"] == "keep"
    assert _IDLE not in kept["remove"]

    with pytest.raises(PobError, match=f"keep names passive {_DAMAGE}, which is not allocated"):
        engine.call("passives_rebalance", keep=[_DAMAGE])


def test_alternative_funding_skips_broken_removal(engine):
    _build(engine, [[(_SPARK, 4)]], level=90)
    engine.call("equipment_apply", items=[{"slot": "Ring 1", "raw": _RING_INT}])
    engine.call("passives_apply", nodes=[*_TRAVEL, _IDLE])
    engine.call("passives_apply", nodes=[_ATTR_NODE], attribute="Intelligence")
    stats = engine.call("calc_stats", stats=["Int", "ReqInt"])["values"]
    assert stats["Int"] == 21 and stats["ReqInt"] == 21

    before = _snapshot(engine)
    proposal = engine.call("passives_rebalance", points=1)
    assert _snapshot(engine) == before
    assert _ATTR_NODE not in proposal["remove"]
    assert (proposal["remove"], proposal["add"]) == ([_IDLE], [_DAMAGE])
    assert proposal["after"] > proposal["before"]

    engine.call("passives_apply", refund=proposal["remove"], nodes=proposal["add"])
    assert _full_dps(engine) == pytest.approx(proposal["after"], rel=0.005)


def test_negative_spirit_and_weapon_set_warnings(engine):
    _build(engine, [[(_SPARK, 1)], [("ArchmagePlayer", 1)], [("GhostDancePlayer", 1)]], main=1)
    engine.call("passives_apply", nodes=[*_TRAVEL, _IDLE])
    assert engine.call("calc_stats", stats=["SpiritUnreserved"])["values"]["SpiritUnreserved"] < 0

    before = _snapshot(engine)
    proposal = engine.call("passives_rebalance")
    assert _snapshot(engine) == before
    assert (proposal["remove"], proposal["add"]) == ([_IDLE], [_DAMAGE])
    assert any("Unreserved Spirit is below zero" in msg for msg in proposal["warnings"])

    _witch(engine, _TRAVEL, weapon_set=[_IDLE])
    root = ET.fromstring(engine.call("build_export")["xml"])
    group = root.find("Skills/SkillSet/Skill")
    group.set("set1", "false")
    group.set("set2", "true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))

    ws_proposal = engine.call("passives_rebalance", weapon_set=1)
    assert any("Main skill is not used on weapon set 1" in msg for msg in ws_proposal["warnings"])


def test_readiness_probe_default_budget_and_incomplete(engine):
    _witch(engine, [*_TRAVEL, _IDLE])
    extra = json.loads(lua_exec(engine, _ADD_SHARED % (14, json.dumps([_DAMAGE]))))
    assert len(extra) == 14

    capped = engine.call("passives_rebalance", max_trials=30)
    assert capped["complete"] is False

    report = engine.call("build_readiness")
    probe = report["passiveProbe"]
    assert probe["ran"] is True
    assert probe["tested"] > 30 or probe["complete"] is True

    lua_exec(engine, """
    local H = POBMCP.handlers
    POBMCP_TEST_ORIG_REBAL = H.passives_rebalance
    H.passives_rebalance = function()
        return { metric = "FullDPS", before = 10, after = 10, remove = {}, add = {}, pointsMoved = 0,
            tested = 120, complete = false, floors = {}, lowered = {}, protected = {}, warnings = {}, rejected = {} }
    end
    """)
    try:
        inc = engine.call("build_readiness")
        (blocker,) = _blockers(inc, "passive_search_incomplete")
        assert (blocker["severity"], blocker["nextTool"]) == ("medium", "passives_rebalance")
        assert inc["blockerIds"][inc["blockers"].index(blocker)] == "passive_search_incomplete:tree"
        with pytest.raises(PobError, match="passive_search_incomplete:tree may not be acknowledged"):
            engine.call("build_readiness", acknowledge={"passive_search_incomplete:tree": "Skip."})
        reviewed = engine.call("build_readiness", tree_reviewed=True)
        assert not _blockers(reviewed, "passive_search_incomplete")
    finally:
        lua_exec(engine, "POBMCP.handlers.passives_rebalance = POBMCP_TEST_ORIG_REBAL; POBMCP_TEST_ORIG_REBAL = nil")
