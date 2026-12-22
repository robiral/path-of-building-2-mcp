"""Slot ownership and native resource measurements for granted Meta skills."""

from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec
from test_orphan_meta_bare import QSTAFF, SWORD, _alloc_nodes, _reload, _setup_duelist

from pob2_mcp.synergy.spirit_slots import analyze_spirit_and_slots


@pytest.mark.engine
def test_squire_nested_attack_and_independent_slots(engine):
    _setup_duelist(engine, [dict(slot="Weapon 1", raw=SWORD), dict(slot="Weapon 1 Swap", raw=QSTAFF)])
    _alloc_nodes(engine, [52006])
    engine.call("gems_apply", skill="Perforate", addGroups=[dict(skill="Hand of Chayula", weaponSets=[2])])
    root = ET.fromstring(engine.call("build_export")["xml"])
    skills = root.find("Skills/SkillSet")
    squire = skills.find("Skill[@source='Tree:52006']")
    ET.SubElement(squire, "Gem", skillId="PerforatePlayer", level="1", quality="0", enabled="true")

    def add_paid():
        group = ET.SubElement(skills, "Skill", enabled="true")
        ET.SubElement(group, "Gem", skillId="SparkPlayer", level="1", quality="0", enabled="true")

    for _ in range(7):
        add_paid()
    _reload(engine, root)
    raw = engine.call("audit_spirit_slots")
    report = analyze_spirit_and_slots(raw)
    assert report["slots"]["used"] == 9
    assert not any(w["rule"] == "skill_slot_over_cap" for w in report["warnings"])
    assert {"skill": "Summon Squire", "source": "Tree:52006"} in report["slots"]["excludedFromCap"]
    nested = next(g for g in raw["groups"] if g["source"] == "Tree:52006")
    assert [gem["name"] for gem in nested["gems"]] == ["Summon Squire", "Perforate"]
    assert not nested["countsTowardSlotCap"]
    assert lua_exec(engine, """
        local classify = POBMCP.synergyAuditHelpers.classifyGroupSlot
        for _, group in ipairs(POBMCP.util.build().skillsTab.socketGroupList) do
            if group.source == "Tree:52006" then
                local bad = { enabled = true, gemList = group.gemList, source = "Tree:1", sourceNode = group.sourceNode }
                return classify(bad) and classify({ enabled = true, gemList = group.gemList })
            end
        end
    """)
    attack = squire.find("Gem[@skillId='PerforatePlayer']")
    attack.set("skillId", "SparkPlayer")
    _reload(engine, root)
    assert engine.call("audit_spirit_slots")["slots"]["used"] == 10
    attack.set("skillId", "PerforatePlayer")
    add_paid()
    _reload(engine, root)
    over = analyze_spirit_and_slots(engine.call("audit_spirit_slots"))
    assert over["slots"]["used"] == 10
    assert any(w["rule"] == "skill_slot_over_cap" for w in over["warnings"])


def test_spirit_required_preserves_capped_reservation():
    native = {"total": 100, "reserved": 100, "unreserved": -17}
    report = analyze_spirit_and_slots({"spirit": native, "slots": {"used": 9, "max": 9}})
    spirit = report["spirit"]
    assert spirit["required"] == 117 and spirit["deficit"] == 17
    assert native.items() <= spirit.items()
    assert not report["ok"]
    assert [w["rule"] for w in report["warnings"]] == ["spirit_over_budget"]
    assert "117" in report["warnings"][0]["message"]


def test_charm_overflow_independent_of_spirit():
    raw = {"spirit": {"total": 120, "reserved": 117}, "charms": {"limit": 2, "equipped": 3, "empty": 2}}
    report = analyze_spirit_and_slots(raw)
    charms = report["charms"]
    assert charms["excess"] == 1 and charms["available"] == 0
    assert charms["nativeEmpty"] == 2 and charms["empty"] == 0 and charms["equipped"] == 3
    assert not report["ok"]
    assert [w["rule"] for w in report["warnings"]] == ["charm_slot_over_cap"]
    raw["charms"]["equipped"] = 1
    legal = analyze_spirit_and_slots(raw)
    assert legal["ok"] and legal["charms"]["available"] == 1
    assert legal["spirit"]["required"] == 117
