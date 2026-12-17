"""Real-engine tests for multi-skill combo, lineage, weapon-set and enabler primitives."""

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

ATTR_RING = "Rarity: RARE\nOmni Band\nIron Ring\n--------\n+200 to all Attributes"
SWORD = "Rarity: NORMAL\nShortsword"
BOW = "Rarity: NORMAL\nCrude Bow"
FOCUS = "Rarity: NORMAL\nTwig Focus"
IRON_RING = "Rarity: RARE\nVital Band\nIron Ring\n--------\n+25 to maximum Life"


def _setup_duelist(engine, level=90):
    engine.call("build_new", className="Duelist", level=level)
    engine.call("equipment_apply", items=[
        dict(slot="Weapon 1", raw=SWORD),
        dict(slot="Ring 1", raw=ATTR_RING),
    ])


def test_gems_options_preserve_and_add_groups(engine):
    _setup_duelist(engine)
    main = engine.call(
        "gems_apply",
        skill="Perforate",
        supports=["Rapid Attacks I"],
        quality=20,
        weaponSets=[1],
        label="main_perforate",
    )
    grp0 = main["groups"][0]
    assert grp0["quality"] == 20 and grp0["weaponSets"] == [1] and grp0["label"] == "main_perforate"

    added = engine.call(
        "gems_apply",
        addGroups=[
            dict(
                skill="Combat Frenzy",
                gemLevel=10,
                quality=20,
                weaponSets=[1, 2],
                label="frenzy_enabler",
            ),
            dict(
                skill="Rending Dash",
                supports=["Pin"],
                weaponSets=[1],
                label="pin_setup",
            ),
        ],
    )
    assert added["skill"] == "Perforate"
    assert len(added["groups"]) == 2
    frenzy, dash = added["groups"]
    assert frenzy["skill"] == "Combat Frenzy" and frenzy["gemLevel"] == 10
    assert frenzy["quality"] == 20 and frenzy["weaponSets"] == [1, 2]
    assert frenzy["label"] == "frenzy_enabler" and not frenzy["includeInFullDPS"]
    assert dash["supports"] == ["Pin"] and dash["weaponSets"] == [1]

    updated = engine.call(
        "gems_apply",
        addGroups=[dict(skill="Combat Frenzy", gemLevel=11, quality=0, weaponSets=[1, 2], label="frenzy_enabler")],
    )
    assert updated["groups"][0]["gemLevel"] == 11 and updated["groups"][0]["quality"] == 0

    replaced_main = engine.call(
        "gems_apply",
        skill="Perforate",
        supports=["Rapid Attacks I", "Open Wound II"],
        preserveSecondary=True,
    )
    assert replaced_main["groups"][0]["supports"] == ["Rapid Attacks I", "Open Wound II"]

    engine.call("build_load_xml", xml=engine.call("build_export")["xml"])
    skills = [g for g in engine.call("catalog_loadout")["skills"] if not g.get("source")]
    assert len(skills) == 3
    by_name = {g["gems"][0]["name"]: g for g in skills}
    assert [g["name"] for g in by_name["Perforate"]["gems"]] == ["Perforate", "Rapid Attacks I", "Open Wound II"]
    assert by_name["Combat Frenzy"]["gems"][0]["level"] == 11
    assert [g["name"] for g in by_name["Rending Dash"]["gems"]] == ["Rending Dash", "Pin"]

    with pytest.raises(PobError, match="quality"):
        engine.call("gems_apply", skill="Perforate", quality=24)
    with pytest.raises(PobError, match="Expected a skill or non-empty addGroups"):
        engine.call("gems_apply")


def test_lineage_supports_and_role_filtering(engine):
    _setup_duelist(engine)
    default_perforate = engine.call("gems_supports", skill="Perforate", query="Uruk")["supports"]
    assert default_perforate == []

    with_lineage = engine.call("gems_supports", skill="Perforate", query="Uruk", includeLineage=True)["supports"]
    assert len(with_lineage) == 1
    uruk = with_lineage[0]
    assert uruk["name"] == "Uruk's Smelting" and uruk["isLineage"] is True
    assert "armour_break_enabler" in uruk["enablerRoles"]
    assert "lineage" in uruk["tags"]

    wall_default = engine.call("gems_supports", skill="Flame Wall", query="Ahn")["supports"]
    assert wall_default == []
    wall_lineage = engine.call("gems_supports", skill="Flame Wall", query="Ahn", includeLineage=True)["supports"]
    assert [row["name"] for row in wall_lineage] == ["Ahn's Citadel"]
    assert wall_lineage[0]["isLineage"] is True

    pin_roles = engine.call("gems_supports", skill="Rending Dash", role="pin_enabler")["supports"]
    pin_row = next(row for row in pin_roles if row["name"] == "Pin")
    assert "pin_enabler" in pin_row["enablerRoles"] and pin_row["isLineage"] is False
    assert pin_row["spiritReservationFlat"] == 0 and pin_row["reservationMultiplier"] == 0

    socketed = engine.call("gems_apply", skill="Perforate", supports=["Uruk's Smelting"])
    assert socketed["groups"][0]["supports"] == ["Uruk's Smelting"]

    with pytest.raises(PobError, match="Unknown or untiered gem"):
        engine.call("gems_apply", skill="Rending Dash", supports=["Pin II"])

    has_lineage = lua_exec(engine, """
        local cands = POBMCP.supportCandidates({ skill = "Perforate", supports = {} }, { level = 90, maxTier = 5, slots = 5 })
        for _, c in ipairs(cands) do
            if c.gem.grantedEffect and c.gem.grantedEffect.isLineage then return true end
        end
        return false
    """)
    assert has_lineage is False


def test_weapon_set_passives_shared_budget_and_keystone_rejection(engine):
    engine.call("build_new", className="Ranger", level=20)
    trunk = next(
        n for n in engine.call("passives_search", ascendancy=False, limit=10)["nodes"]
        if n["type"] == "Normal" and n["cost"] == 1
    )
    r0 = engine.call("passives_apply", nodes=[trunk["id"]], points=3)
    assert r0["used"] == 1 and r0["weaponSetUsed"] == [0, 0, 0]

    near = [
        n for n in engine.call("passives_search", ascendancy=False, limit=100)["nodes"]
        if n["type"] == "Normal" and n["cost"] == 2
    ]
    ws1_node = near[0]
    ws1_path = set(ws1_node["path"])
    ws2_node = next(n for n in near[1:] if ws1_path.isdisjoint(n["path"]))

    r1 = engine.call("passives_apply", nodes=[ws1_node["id"]], weaponSet=1, points=3)
    assert r1["used"] == 3 and r1["weaponSetUsed"] == [2, 0, 0]
    modes1 = {n["id"]: n["allocMode"] for n in r1["nodes"]}
    assert modes1[trunk["id"]] == 0 and modes1[ws1_node["id"]] == 1

    r2 = engine.call("passives_apply", nodes=[ws2_node["id"]], weaponSet=2, points=3)
    assert r2["used"] == 3 and r2["weaponSetUsed"] == [2, 2, 0]
    modes2 = {n["id"]: n["allocMode"] for n in r2["nodes"]}
    assert modes2[trunk["id"]] == 0 and modes2[ws1_node["id"]] == 1 and modes2[ws2_node["id"]] == 2

    engine.call("build_load_xml", xml=engine.call("build_export")["xml"])
    persisted = {n["id"]: n["allocMode"] for n in engine.call("passives_search", allocated=True)["nodes"]}
    assert persisted[trunk["id"]] == 0 and persisted[ws1_node["id"]] == 1 and persisted[ws2_node["id"]] == 2

    keystone = next(
        n for n in engine.call("passives_search", query="Resonance", ascendancy=False, limit=10)["nodes"]
        if n["type"] == "Keystone"
    )
    with pytest.raises(PobError, match="Cannot allocate Keystone"):
        engine.call("passives_apply", nodes=[keystone["id"]], weaponSet=1, points=19)
    assert lua_exec(engine, "return POBMCP.util.build().spec.allocMode") == 0


def test_equipment_swap_slots_and_pair_validation(engine):
    engine.call("build_new", className="Ranger", level=12)
    base_slots = engine.call("equipment_slots")
    assert base_slots["weaponSet"] == 1 and len(base_slots["swapSlots"]) == 2

    with pytest.raises(PobError, match="slot|Invalid item"):
        engine.call("equipment_apply", items=[dict(slot="Weapon 1 Swap", raw=IRON_RING)])

    equipped = engine.call("equipment_apply", items=[dict(slot="Weapon 1 Swap", raw=BOW)])
    assert equipped["weaponSet"] == 1 and equipped["items"][0]["slot"] == "Weapon 1 Swap"

    after = engine.call("equipment_slots")
    assert len(after["slots"]) == len(base_slots["slots"])
    swap1 = next(s for s in after["swapSlots"] if s["slot"] == "Weapon 1 Swap")
    assert swap1["item"]["base"] == "Crude Bow"

    with pytest.raises(PobError, match="Incompatible offhand for 'Weapon 1 Swap'"):
        engine.call("equipment_apply", items=[dict(slot="Weapon 2 Swap", raw=FOCUS)])

    switched = engine.call("equipment_apply", weaponSet=2)
    assert switched["weaponSet"] == 2
    assert engine.call("equipment_slots")["weaponSet"] == 2


def test_combat_combo_options_and_shock_invariant(engine):
    engine.call("build_new", className="Duelist", level=90)
    shock = engine.call("combat_options", query="shock")["options"]
    assert {row["var"]: row["type"] for row in shock} == {
        "conditionEnemyShocked": "check",
        "conditionShockEffect": "count",
    }

    all_vars = {row["var"] for row in engine.call("combat_options")["options"]}
    expected = {
        "multiplierCombo", "companionInPresence", "conditionUsedSkillFromReadyStanceRecently",
        "changedStance", "parryActive", "bannerPlanted", "bannerValour", "conditionBleedAggravated",
        "multiplierWitheredStackCount", "conditionEnemyPinned", "conditionPinnedEnemyRecently",
        "conditionEnemyImmobilised", "conditionEnemyElectrocuted", "conditionImpaledRecently",
        "multiplierImpalesOnEnemy", "conditionOpenWeaknessEnemyPresence",
    }
    assert expected.issubset(all_vars)

    applied = engine.call(
        "combat_apply",
        enemy="boss",
        config={"conditionEnemyPinned": True, "parryActive": True, "bannerPlanted": True, "bannerValour": 15},
    )
    assert applied["config"]["conditionEnemyPinned"] is True and applied["config"]["bannerValour"] == 15


def test_damage_audit_enabler_groups_and_reservations_reset(engine):
    _setup_duelist(engine)
    engine.call("gems_apply", skill="Perforate", supports=["Rapid Attacks I"])
    engine.call(
        "gems_apply",
        addGroups=[
            dict(skill="Combat Frenzy", gemLevel=10, quality=20, label="frenzy_enabler"),
            dict(skill="Rending Dash", supports=["Pin"], label="pin_enabler_group"),
        ],
    )

    audit = engine.call("damage_audit")
    enablers = {row["skill"]: row for row in audit["enablerGroups"]}
    assert "Combat Frenzy" in enablers and "charge_enabler" in enablers["Combat Frenzy"]["roles"]
    assert "Rending Dash" in enablers and "pin_enabler" in enablers["Rending Dash"]["roles"]
    assert enablers["Rending Dash"]["supports"] == ["Pin"]

    lua_exec(engine, """
        local res = dofile(POBMCP_API_DIR .. "/reservations.lua")
        local b = POBMCP.util.build()
        local g = { enabled = true, includeInFullDPS = false, label = "PoB2 MCP sustained reservation",
            mainActiveSkill = 1, mainActiveSkillCalcs = 1, gemList = {} }
        table.insert(b.skillsTab.socketGroupList, g)
        assert(res.reset() == true)
    """)
    remaining = [g["gems"][0]["name"] for g in engine.call("catalog_loadout")["skills"] if not g.get("source") and g["gems"]]
    assert remaining == ["Perforate", "Combat Frenzy", "Rending Dash"]
