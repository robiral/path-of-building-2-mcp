"""Real-engine tests for orphaned mechanics, Meta 5-socket audit, bare skills, and edit diffs."""

from __future__ import annotations

import json
from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec

from pob2_mcp.synergy.consistency import analyze_build_mechanics, diff_mechanic_consistency

pytestmark = pytest.mark.engine

ATTR_RING = "Rarity: RARE\nOmni Band\nIron Ring\n--------\n+200 to all Attributes"
SPIRIT_AMULET = "Rarity: RARE\nSpirit Charm\nSolar Amulet\n--------\n+120 to Spirit"
SWORD = "Rarity: NORMAL\nShortsword"
QSTAFF = "Rarity: NORMAL\nWrapped Quarterstaff"
SHIELD = "Rarity: NORMAL\nSplintered Tower Shield"
SCEPTRE_DISC = "Rarity: NORMAL\nRattling Sceptre\nImplicits: 1\nGrants Skill: Level 18 Discipline"


def _reload(engine, root: ET.Element) -> None:
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def _alloc_nodes(engine, targets: list[int], avoid: tuple[int, ...] = ()) -> None:
    req = json.dumps({"targets": targets, "avoid": list(avoid)})
    ids = json.loads(lua_exec(engine, f"""
        local req = require("dkjson").decode({req!r})
        local spec, avoid, have = POBMCP.util.build().spec, {{}}, {{}}
        for _, id in ipairs(req.avoid) do avoid[id] = true end
        for id in pairs(spec.allocNodes) do have[id] = true end
        for _, tid in ipairs(req.targets) do
            if not have[tid] then
                local q, prev, seen, head = {{}}, {{}}, {{}}, 1
                for id in pairs(have) do table.insert(q, id); seen[id] = true end
                while head <= #q and not seen[tid] do
                    local cur = q[head]; head = head + 1
                    local n = spec.nodes[cur]
                    for _, nb in ipairs((n and n.linked) or {{}}) do
                        if not seen[nb.id] and not avoid[nb.id]
                            and (not nb.ascendancyName or nb.ascendancyName == (n and n.ascendancyName)) then
                            seen[nb.id] = true; prev[nb.id] = cur; table.insert(q, nb.id)
                        end
                    end
                end
                assert(seen[tid], "No path to " .. tostring(tid))
                local cur = tid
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


def _setup_duelist(engine, weapons: list[dict]) -> None:
    engine.call("build_new", className="Duelist", ascendancy="Knight", level=90)
    engine.call("equipment_apply", items=[
        dict(slot="Ring 1", raw=ATTR_RING),
        dict(slot="Amulet", raw=SPIRIT_AMULET),
        *weapons,
    ])


def test_duelist_knight_orphans_meta_and_bare(engine):
    _setup_duelist(engine, [dict(slot="Weapon 1", raw=SWORD), dict(slot="Weapon 2", raw=SWORD)])
    _alloc_nodes(engine, [23537, 43370, 55483, 49326, 60831, 52684, 56910])
    engine.call(
        "gems_apply",
        skill="Perforate",
        supports=["Armour Demolisher II"],
        addGroups=[
            dict(skill="Sandblast"),
            dict(skill="Combat Frenzy", gemLevel=10, quality=20),
            dict(skill="Berserk"),
        ],
    )

    broken_raw = engine.call("audit_mechanics")
    assert broken_raw["baseBlockChance"] == 0 and broken_raw["effectiveBlockChance"] == 0
    report = analyze_build_mechanics(broken_raw)
    assert report["ok"] is False and report["hasCriticalIssues"] is False

    pass_by_id = {p["nodeId"]: p for p in report["orphanedPassives"]}
    assert 43370 in pass_by_id and "sand_stance" in pass_by_id[43370]["missingMechanics"]
    assert pass_by_id[43370]["severity"] == "high"
    assert 23537 in pass_by_id and "blood_stance" in pass_by_id[23537]["missingMechanics"]
    assert 55483 in pass_by_id and {"sand_stance", "blood_stance"} <= set(pass_by_id[55483]["missingMechanics"])
    for blind_id in (49326, 60831, 52684):
        assert blind_id in pass_by_id
        assert "blind" in pass_by_id[blind_id]["missingMechanics"]
        assert pass_by_id[blind_id]["severity"] == "high"
    assert 56910 in pass_by_id
    assert "block" in pass_by_id[56910]["missingMechanics"]
    assert pass_by_id[56910]["severity"] == "medium"
    for ready_id in (7094, 16234, 40318):
        assert ready_id in pass_by_id
        assert "ready_stance" in pass_by_id[ready_id]["missingMechanics"]
        assert pass_by_id[ready_id]["severity"] == "high"
    assert 14091 in pass_by_id
    assert "armour_break" in pass_by_id[14091]["missingMechanics"]
    assert pass_by_id[14091]["severity"] == "medium"
    assert not any(c["source"] == "companionInPresence" for c in report["orphanedSkillsAndConfig"])

    sup_orphans = {(s["skill"], s["support"]): s for s in report["orphanedSupports"]}
    assert ("Perforate", "Armour Demolisher II") in sup_orphans
    assert sup_orphans[("Perforate", "Armour Demolisher II")]["missingMechanic"] == "armour_break"
    assert sup_orphans[("Perforate", "Armour Demolisher II")]["severity"] == "high"

    bare_by_skill = {b["skill"]: b for b in report["bareGrantedSkills"]}
    assert "Sword Slash" in bare_by_skill
    assert bare_by_skill["Sword Slash"]["source"] == "Default Attack"
    assert len(bare_by_skill["Sword Slash"]["suggestedSupports"]) >= 1

    engine.call(
        "gems_apply",
        skill="Perforate",
        supports=["Ancestral Crescendo"],
        addGroups=[
            dict(skill="Sandblast"),
            dict(skill="Combat Frenzy", gemLevel=10, quality=20),
            dict(skill="Berserk"),
            dict(skill="Bloodied Blade"),
            dict(skill="Sand Scour", supports=["Eroding Sands", "Armour Demolisher II"]),
        ],
    )
    fixed_raw = engine.call("audit_mechanics")
    fixed = analyze_build_mechanics(fixed_raw)
    assert {"sand_stance", "blood_stance", "ready_stance", "blind", "armour_break"} <= set(fixed["activeProducers"]["buildWide"])
    fixed_pass_ids = {p["nodeId"] for p in fixed["orphanedPassives"]}
    assert not ({23537, 43370, 55483, 49326, 60831, 52684, 7094, 16234, 40318, 14091} & fixed_pass_ids)
    assert 56910 in fixed_pass_ids
    assert not any(s["support"] == "Armour Demolisher II" for s in fixed["orphanedSupports"])
    assert not any(c["source"] == "companionInPresence" for c in fixed["orphanedSkillsAndConfig"])

    engine.call(
        "gems_apply",
        skill="Perforate",
        supports=["Ancestral Crescendo"],
        groups=[
            dict(skill="Sandblast"),
            dict(skill="Combat Frenzy", gemLevel=10, quality=20),
            dict(skill="Berserk"),
            dict(skill="Bloodied Blade"),
        ],
    )
    after_remove_raw = engine.call("audit_mechanics")
    diff = diff_mechanic_consistency(fixed_raw, after_remove_raw)
    assert diff["hasRegressions"] is True
    assert {"blind", "sand_stance", "armour_break"} <= set(diff["lostProducers"])
    new_pass_ids = {p["nodeId"] for p in diff["newlyOrphanedPassives"]}
    assert {43370, 55483, 49326, 60831, 52684, 14091} <= new_pass_ids


def test_unmet_unlock_constraints_critical(engine):
    _setup_duelist(engine, [dict(slot="Weapon 1", raw=SWORD)])
    _alloc_nodes(engine, [23537, 55483, 32768], avoid=(43370, 5571))

    report = analyze_build_mechanics(engine.call("audit_mechanics"))
    assert report["hasCriticalIssues"] is True and report["ok"] is False
    crit = {p["nodeId"]: p for p in report["orphanedPassives"] if p["rule"] == "unmet_unlock_constraint"}
    assert 55483 in crit and crit[55483]["severity"] == "critical"
    assert 43370 in [m["id"] for m in crit[55483]["missingPrerequisites"]]
    assert 32768 in crit and crit[32768]["severity"] == "critical"
    assert crit[32768]["ascendancyMismatch"] is True


def test_meta_six_socket_bare_and_split_companion(engine):
    _setup_duelist(engine, [
        dict(slot="Weapon 1", raw=SWORD),
        dict(slot="Weapon 2", raw=SWORD),
        dict(slot="Weapon 1 Swap", raw=QSTAFF),
    ])
    _alloc_nodes(engine, [52006])
    engine.call(
        "gems_apply",
        skill="Perforate",
        supports=["Ancestral Crescendo"],
        addGroups=[
            dict(skill="Perforate", supports=["Rapid Attacks I"], label="Squire - Perforate"),
            dict(skill="Hand of Chayula", weaponSets=[2]),
        ],
    )

    rep_bare = analyze_build_mechanics(engine.call("audit_mechanics"))
    meta_issues = rep_bare["metaSocketAudit"]["issues"]
    squire_bare = [i for i in meta_issues if i["rule"] == "bare_meta_skill" and i["skill"] == "Summon Squire"]
    assert squire_bare and squire_bare[0]["severity"] == "high"
    hoc_bare = [i for i in meta_issues if i["rule"] == "bare_meta_skill" and i["skill"] == "Hand of Chayula"]
    assert hoc_bare and hoc_bare[0]["severity"] == "medium"
    assert not any(b["skill"] == "Summon Squire" for b in rep_bare["bareGrantedSkills"])

    split_issues = [i for i in meta_issues if i["rule"] == "split_companion_meta_group"]
    assert split_issues and split_issues[0]["severity"] == "high"
    assert split_issues[0]["metaSkill"] == "Summon Squire"

    root = ET.fromstring(engine.call("build_export")["xml"])
    for sk_el in root.findall("Skills/SkillSet/Skill"):
        if sk_el.get("source") == "Tree:52006":
            for sid in (
                "PerforatePlayer",
                "SupportRomirasRequitalPlayer",
                "SupportOpenWoundPlayerTwo",
                "SupportUruksSmeltingPlayer",
                "SupportRapidAttacksPlayer",
                "SupportRagePlayer",
            ):
                ET.SubElement(sk_el, "Gem", skillId=sid, level="1", quality="0", enabled="true")
    _reload(engine, root)

    rep_over = analyze_build_mechanics(engine.call("audit_mechanics"))
    assert rep_over["metaSocketAudit"]["ok"] is False
    assert rep_over["hasCriticalIssues"] is True and rep_over["ok"] is False
    over = [i for i in rep_over["metaSocketAudit"]["issues"] if i["rule"] == "meta_socket_cap_exceeded"]
    assert over and over[0]["severity"] == "critical" and over[0]["nonBaseGemCount"] == 6


def test_xml_untiered_blindside_exploit_weakness_and_config(engine):
    _setup_duelist(engine, [dict(slot="Weapon 1", raw=SWORD)])
    engine.call("gems_apply", skill="Perforate", supports=["Exploit Weakness"])
    engine.call("config_set", changes={"conditionEnemyBlinded": True})

    root = ET.fromstring(engine.call("build_export")["xml"])
    for sk_el in root.findall("Skills/SkillSet/Skill"):
        if sk_el.get("source") is None and any(g.get("skillId") == "PerforatePlayer" for g in sk_el):
            ET.SubElement(sk_el, "Gem", skillId="SupportBlindsidePlayer", level="1", quality="0", enabled="true")
    _reload(engine, root)

    report = analyze_build_mechanics(engine.call("audit_mechanics"))
    by_sup = {s["support"]: s for s in report["orphanedSupports"]}
    assert "Blindside" in by_sup and by_sup["Blindside"]["missingMechanic"] == "blind"
    assert by_sup["Blindside"]["severity"] == "high"
    assert "Exploit Weakness" in by_sup and by_sup["Exploit Weakness"]["missingMechanic"] == "armour_break"
    assert by_sup["Exploit Weakness"]["severity"] == "high"

    cfg_orphans = {c["source"]: c for c in report["orphanedSkillsAndConfig"] if c["kind"] == "config"}
    assert "conditionEnemyBlinded" in cfg_orphans
    assert cfg_orphans["conditionEnemyBlinded"]["missingMechanic"] == "blind"
    assert cfg_orphans["conditionEnemyBlinded"]["severity"] == "medium"


def test_shield_block_and_passive_sceptre_aura_not_flagged(engine):
    _setup_duelist(engine, [
        dict(slot="Weapon 1", raw=SWORD),
        dict(slot="Weapon 2", raw=SHIELD),
        dict(slot="Weapon 2 Swap", raw=SCEPTRE_DISC),
    ])
    _alloc_nodes(engine, [56910])
    engine.call("gems_apply", skill="Perforate", weaponSets=[1])

    raw = engine.call("audit_mechanics")
    assert raw["baseBlockChance"] > 0
    assert any(
        g["isBareUsable"] and any(a["name"] == "Discipline" for a in g["socketedActives"])
        for g in raw["groups"]
    )
    report = analyze_build_mechanics(raw)
    assert "block" in report["activeProducers"]["fromGearAndPassives"]
    assert not any(p["nodeId"] == 56910 for p in report["orphanedPassives"])
    assert not any(b["skill"] == "Discipline" for b in report["bareGrantedSkills"])
