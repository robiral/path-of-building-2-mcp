"""Real-engine tests for mechanic_audit.lua, Meta 5-socket enforcement, and what_if snapshots."""

import json
from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

ATTR_RING = "Rarity: RARE\nOmni Band\nIron Ring\n--------\n+200 to all Attributes"
SWORD = "Rarity: NORMAL\nShortsword"
CHIMING_STAFF = "Rarity: NORMAL\nChiming Staff\nImplicits: 1\nGrants Skill: Level 18 Sigil of Power"


def _reload(engine, root):
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _xml_allocate_connected(engine, targets, avoid=()):
    payload = json.dumps({"targets": list(targets), "avoid": list(avoid)})
    ids = json.loads(lua_exec(engine, f"""
        local req = require("dkjson").decode({payload!r})
        local spec = POBMCP.util.build().spec
        local avoid, have = {{}}, {{}}
        for _, id in ipairs(req.avoid) do avoid[id] = true end
        for id in pairs(spec.allocNodes) do have[id] = true end
        for _, targetId in ipairs(req.targets) do
            if not have[targetId] then
                local q, prev, seen = {{}}, {{}}, {{}}
                for id in pairs(have) do table.insert(q, id); seen[id] = true end
                local head = 1
                while head <= #q and not seen[targetId] do
                    local cur = q[head]; head = head + 1
                    local n = spec.nodes[cur]
                    for _, nb in ipairs((n and n.linked) or {{}}) do
                        if not seen[nb.id] and not avoid[nb.id]
                            and (not nb.ascendancyName or nb.ascendancyName == (n and n.ascendancyName)) then
                            seen[nb.id] = true; prev[nb.id] = cur; table.insert(q, nb.id)
                        end
                    end
                end
                assert(seen[targetId], "No path to " .. tostring(targetId))
                local cur = targetId
                while cur and not have[cur] do have[cur] = true; cur = prev[cur] end
            end
        end
        local out = {{}}
        for id in pairs(have) do table.insert(out, id) end
        table.sort(out)
        return require("dkjson").encode(out)
    """))
    root = ET.fromstring(engine.call("build_export")["xml"])
    root.find("Tree/Spec").set("nodes", ",".join(str(i) for i in ids))
    _reload(engine, root)


def _group_by_skill(mech, skill_name, ws=None):
    for grp in mech["groups"]:
        names = [a["name"] for a in grp["socketedActives"]]
        if skill_name in names and (ws is None or ws in grp["weaponSets"]):
            return grp
    raise AssertionError(f"Group for {skill_name!r} (ws={ws}) not found")


def test_meta_socket_cap_and_unlock_constraint(engine):
    engine.call("build_new", className="Duelist", ascendancy="Knight", level=90)
    engine.call("equipment_apply", items=[dict(slot="Ring 1", raw=ATTR_RING)])
    engine.call("equipment_apply", items=[dict(slot="Weapon 1", raw=SWORD), dict(slot="Weapon 2", raw=SWORD)])
    _xml_allocate_connected(engine, [23537, 55483, 32768, 56910, 52006], avoid=[43370, 5571])

    before_xml = engine.call("build_export")["xml"]
    before_depth = engine.call("build_info")["historyDepth"]
    mech = engine.call("audit_mechanics")
    assert engine.call("build_export")["xml"] == before_xml
    assert engine.call("build_info")["historyDepth"] == before_depth

    passives = {p["id"]: p for p in mech["allocatedPassives"]}
    arena_uc = passives[55483]["unlockConstraint"]
    assert 43370 in [m["id"] for m in arena_uc["missingNodes"]]
    assert arena_uc["ascendancyMismatch"] is False

    oracle_uc = passives[32768]["unlockConstraint"]
    assert oracle_uc["ascendancy"] == "Oracle"
    assert oracle_uc["ascendancyMismatch"] is True

    assert passives[56910]["name"] == "Untouchable"
    assert any("Block chance" in s for s in passives[56910]["stats"])
    assert mech["hasShield"] is False
    assert mech["baseBlockChance"] == 0 and mech["effectiveBlockChance"] == 0
    assert any(w["slot"] == "Weapon 1" and w["weaponSet"] == 1 for w in mech["weapons"])
    assert any(m["slot"] == "Ring 1" and any("+200" in ln for ln in m["lines"]) for m in mech["itemMods"])

    bare_squire = _group_by_skill(mech, "Summon Squire")
    assert bare_squire["isMeta"] is True and bare_squire["isBareUsable"] is False
    assert "Melee" in bare_squire["metaReqSkillTypes"]
    assert bare_squire["socketedActives"][0]["support"] is False
    assert len(bare_squire["socketedActives"][0]["statSets"]) >= 1

    applied = engine.call(
        "gems_apply",
        addGroups=[dict(
            skill="Summon Squire",
            socketedSkills=["Perforate"],
            supports=["Romira's Requital", "Open Wound II", "Uruk's Smelting"],
        )],
    )
    squire_res = applied["groups"][0]
    assert squire_res["skill"] == "Summon Squire"
    assert squire_res["socketedSkills"] == ["Perforate"]
    assert squire_res["supports"] == ["Romira's Requital", "Open Wound II", "Uruk's Smelting"]

    mech_squire = _group_by_skill(engine.call("audit_mechanics"), "Summon Squire")
    assert mech_squire["nonBaseGemCount"] == 4
    assert mech_squire["unappliedSupports"] == []
    assert mech_squire["isBareUsable"] is False
    sup_map = {s["name"]: s for s in mech_squire["socketedSupports"]}
    assert sup_map["Romira's Requital"]["appliedTo"] == ["Summon Squire"]
    assert sup_map["Open Wound II"]["appliedTo"] == ["Perforate"]
    assert "Perforate" in sup_map["Uruk's Smelting"]["appliedTo"]

    exported_xml = engine.call("build_export")["xml"]
    engine.call("build_load_xml", xml=exported_xml)
    reloaded_squire = _group_by_skill(engine.call("audit_mechanics"), "Summon Squire")
    assert reloaded_squire["source"] == "Tree:52006"
    assert reloaded_squire["nonBaseGemCount"] == 4
    assert [a["name"] for a in reloaded_squire["socketedActives"]] == ["Summon Squire", "Perforate"]
    assert reloaded_squire["unappliedSupports"] == []

    with pytest.raises(PobError, match="exceeds 5 shared sockets"):
        engine.call(
            "gems_apply",
            addGroups=[dict(
                skill="Summon Squire",
                socketedSkills=["Perforate"],
                supports=[
                    "Romira's Requital", "Open Wound II", "Uruk's Smelting",
                    "Rapid Attacks I", "Rage I",
                ],
            )],
        )
    after_fail = _group_by_skill(engine.call("audit_mechanics"), "Summon Squire")
    assert after_fail["nonBaseGemCount"] == 4
    assert [s["name"] for s in after_fail["socketedSupports"]] == [
        "Romira's Requital", "Open Wound II", "Uruk's Smelting",
    ]

    with pytest.raises(PobError, match="Only Meta skills"):
        engine.call("gems_apply", skill="Perforate", socketedSkills=["Rending Dash"])

    root = ET.fromstring(engine.call("build_export")["xml"])
    for sk_el in root.findall("Skills/SkillSet/Skill"):
        if sk_el.get("source") == "Tree:52006":
            for g in list(sk_el)[1:]:
                sk_el.remove(g)
            ET.SubElement(
                sk_el, "Gem", skillId="SupportOpenWoundPlayerTwo",
                level="1", quality="0", enabled="true",
            )
    _reload(engine, root)
    bad_squire = _group_by_skill(engine.call("audit_mechanics"), "Summon Squire")
    assert "Open Wound II" in bad_squire["unappliedSupports"]
    assert bad_squire["isBareUsable"] is False


def test_bare_granted_skills_and_what_if_snapshot(engine):
    engine.call("build_new", className="Duelist", ascendancy="Knight", level=90)
    engine.call("equipment_apply", items=[dict(slot="Ring 1", raw=ATTR_RING)])
    engine.call("equipment_apply", items=[
        dict(slot="Weapon 1", raw=SWORD),
        dict(slot="Weapon 2", raw=SWORD),
        dict(slot="Weapon 1 Swap", raw=CHIMING_STAFF),
    ])

    mech = engine.call("audit_mechanics")
    sword_slash = _group_by_skill(mech, "Sword Slash", ws=1)
    assert sword_slash["source"] == "Default Attack"
    assert sword_slash["isBareUsable"] is True
    slash_sugs = [s["name"] for s in sword_slash["bareSuggestions"]]
    assert 1 <= len(slash_sugs) <= 6
    assert "Rage I" in slash_sugs and "Rapid Attacks I" in slash_sugs
    assert all(s["spiritFlat"] == 0 for s in sword_slash["bareSuggestions"])

    sigil = _group_by_skill(mech, "Sigil of Power", ws=2)
    assert str(sigil["source"]).startswith("Item:")
    assert sigil["isBareUsable"] is True
    sigil_sugs = [s["name"] for s in sigil["bareSuggestions"]]
    assert "Prolonged Duration I" in sigil_sugs and "Magnified Area I" in sigil_sugs

    engine.call("gems_apply", addGroups=[dict(skill="Sword Slash", supports=["Rage I"], weaponSets=[1, 2])])
    updated_slash = _group_by_skill(engine.call("audit_mechanics"), "Sword Slash", ws=1)
    assert updated_slash["source"] == "Default Attack"
    assert updated_slash["weaponSets"] == [1]
    assert updated_slash["isBareUsable"] is False
    assert [s["name"] for s in updated_slash["socketedSupports"]] == ["Rage I"]

    engine.call("equipment_apply", items=[dict(slot="Weapon 1 Swap", raw=SWORD)])
    engine.call("gems_apply", addGroups=[dict(skill="Sword Slash", supports=["Rapid Attacks I"], weaponSets=[2])])
    mech_dual = engine.call("audit_mechanics")
    assert [s["name"] for s in _group_by_skill(mech_dual, "Sword Slash", ws=1)["socketedSupports"]] == ["Rage I"]
    ws2_slash = _group_by_skill(mech_dual, "Sword Slash", ws=2)
    assert ws2_slash["weaponSets"] == [2]
    assert [s["name"] for s in ws2_slash["socketedSupports"]] == ["Rapid Attacks I"]

    engine.call("build_load_xml", xml=engine.call("build_export")["xml"])
    before_xml = engine.call("build_export")["xml"]
    before_depth = engine.call("build_info")["historyDepth"]
    ops = [{"method": "config_set", "args": {"changes": {"conditionEnemyBlinded": True}}}]

    plain = engine.call("calc_what_if", operations=ops)
    assert "mechanicSnapshot" not in plain
    assert engine.call("build_export")["xml"] == before_xml

    diff_res = engine.call("calc_what_if", operations=ops, includeMechanicDiff=True)
    snap = diff_res["mechanicSnapshot"]
    assert snap["before"]["configInput"].get("conditionEnemyBlinded") is not True
    assert snap["after"]["configInput"].get("conditionEnemyBlinded") is True
    assert engine.call("build_export")["xml"] == before_xml
    assert engine.call("build_info")["historyDepth"] == before_depth
