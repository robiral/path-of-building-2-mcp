"""Check native BuildPlanner allocations, socket groups and equipment through PoB XML."""

import pytest
from conftest import lua_exec

pytestmark = pytest.mark.engine

GEMS = "Metadata/Items/Gems/"


@pytest.fixture
def convert(engine):
    lua_exec(engine, 'POBMCP.handlers.test_planner = dofile(POBMCP_API_DIR .. "/planner.lua").planner_import')

    def apply(**entries):
        source = {"name": "Guide", "ascendancy": "Duelist1", **entries}
        report = engine.call("test_planner", build=source, level=55)
        saved = engine.call("build_export")
        info = engine.call("build_load_xml", **saved)
        return report, info, engine.call("catalog_loadout")

    yield apply
    lua_exec(engine, "POBMCP.handlers.test_planner = nil")


def test_tree(engine, convert):
    report, info, loadout = convert(passives=[{"id": "projectiles18", "weapon_set": 2}])
    assert info["className"] == "Duelist" and info["ascendancy"] == "Master at Arms"
    assert info["level"] == 55 and not info["levelAutoMode"]
    assert report["counts"]["passives"] == 1
    assert any(node["id"] == 59915 for node in loadout["passives"])
    assert lua_exec(engine, "return POBMCP.util.build().spec.allocNodes[59915].allocMode") == 2


def test_items(convert):
    report, _, loadout = convert(inventory_slots=[
        {"inventory_id": "Weapon2", "additional_text": "Bastard Sword\n1. 25% increased Physical Damage"},
        {"inventory_id": "Belt1", "unique_name": "Ryslatha's Coil"},
        {"inventory_id": "Ring1", "additional_text": "<yellow>{<b>{Named\nIron Ring}}\n<white>{+30 to maximum Life}"},
    ])
    items = {item["slot"]: item for item in loadout["items"]}
    assert report["counts"]["items"] == len(items) == 3
    assert "25% increased Physical Damage" in items["Weapon 1 Swap"]["mods"]
    assert "Ryslatha's Coil" in items["Belt"]["name"]
    assert "+30 to maximum Life" in items["Ring 1"]["mods"]


def test_greatsword_estimate(engine, convert):
    hint = "Fictional Greatsword"
    report, info, loadout = convert(
        skills=[{"id": GEMS + "SkillGemPerforate"}],
        inventory_slots=[
            {"inventory_id": "Weapon1", "additional_text": hint + "\n25% increased Physical Damage"},
            {"inventory_id": "Weapon2", "additional_text": hint, "unique_name": "Imaginary Unique"},
            {"inventory_id": "Ring1", "additional_text": hint},
            {"inventory_id": "Weapon2", "additional_text": "Fictional Shortsword"},
        ],
    )
    assert info["mainSkill"] == "Perforate"
    assert lua_exec(engine, "return POBMCP.util.mainSkillProblem()") is None
    assert lua_exec(engine, "return POBMCP.util.output().TotalDPS") > 0
    item, = loadout["items"]
    assert item["slot"] == "Weapon 1" and "25% increased Physical Damage" in item["mods"]
    assert report["counts"]["items"] == 0 and report["counts"]["itemsMissing"] == 4
    assert report["counts"]["itemsEstimated"] == 1
    assert any(loss["index"] == 1 and hint in loss["reason"] for loss in report["losses"]["items"])
    warning, = [line for line in report["warnings"] if hint in line and "estimate" in line]
    assert "Weapon 1" in warning and warning in engine.call("build_export")["xml"]


def test_supports(convert):
    report, info, loadout = convert(skills=[
        {"id": GEMS + "SkillGemPerforate", "additional_text": "Level 9, 10% Quality",
         "support_skills": [GEMS + "SupportGemMartialTempoTwo", {"id": GEMS + "SupportGemBrutality"}]},
        {"id": "Metadata/Items/Gem/SkillGemHeraldOfBlood"},
    ])
    assert info["mainSkill"] == "Perforate"
    groups = [group for group in loadout["skills"] if not group.get("source")]
    assert len(groups) == report["counts"]["actives"] == 2
    assert not groups[1]["enabled"]
    gems = groups[0]["gems"]
    assert report["counts"]["supports"] == len(gems) - 1 == 2
    assert gems[0]["level"] == 9 and gems[0]["quality"] == 10
    assert gems[1]["name"] == "Rapid Attacks II"


def test_losses(engine, convert):
    report, _, _ = convert(
        passives=[{"id": "unknown-node"}],
        skills=[{"id": "Metadata/Items/Gem/SkillGemShieldBlock", "support_skills": ["unknown-support"]}],
        inventory_slots=[{"inventory_id": "Ring1", "additional_text": "unresolved hint"}],
    )
    for key in ("passives", "actives", "supports", "items"):
        assert report["counts"][key] == 0 and report["counts"][key + "Missing"] == 1
        assert len(report["losses"][key]) == 1
        assert any(key in warning for warning in report["warnings"])
    assert "unresolved hint" in engine.call("build_export")["xml"]
