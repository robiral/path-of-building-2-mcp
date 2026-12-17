"""Verify PoE2 1.0 weapon profiles, archetype gear, empty-baseFlags scaling, and passive relevance."""

import json

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


def _slot_map(engine):
    return {row["slot"]: row for row in engine.call("equipment_slots")["slots"]}


def _base_tags(engine, base_id):
    code = f"""
        local json = require("dkjson")
        local b = POBMCP.util.build().data.itemBases[{json.dumps(base_id)}]
        return json.encode(b and b.tags or {{}})
    """
    return json.loads(lua_exec(engine, code))


def test_1_0_weapon_profiles(engine):
    cases = [
        ("Duelist", "Gladiator's Prowess", "One Hand Sword", "One Hand Sword", None, False),
        ("Duelist", "Cyclone", "One Hand Sword", "One Hand Sword", None, False),
        ("Shadow", "Duplicity", "Dagger", "Shield", True, False),
        ("Shadow", "Shadow Assault", "Dagger", "Dagger", None, False),
        ("Duelist", "Perforate", "One Hand Sword", "Shield", None, False),
        ("Duelist", "Worldcutter", "Two Hand Sword", None, None, False),
        ("Warrior", "Shield Charge", "One Hand Mace", "Shield", False, False),
        ("Warrior", "Magma Barrier", "One Hand Mace", "Shield", None, False),
        ("Huntress", "Explosive Spear", "Spear", "Shield", True, False),
        ("Mercenary", "High Velocity Rounds", "Crossbow", None, None, False),
        ("Monk", "Tempest Flurry", "Staff", None, None, True),
        ("Druid", "Rolling Magma", "Talisman", None, None, False),
        ("Shadow", "Poison Trap", "Trap", None, None, False),
        ("Witch", "SoulCrystal", "Staff", None, None, False),
        ("Ranger", "Lightning Arrow", "Bow", "Quiver", None, False),
        ("Sorceress", "Spark", "Wand", "Focus", None, False),
    ]
    for class_name, skill, main_type, off_type, want_buckler, want_warstaff in cases:
        engine.call("build_new", className=class_name, level=50)
        res = engine.call("equipment_apply", auto=True, skill=skill, stage=4, level=50)
        items = {row["slot"]: row for row in res["items"]}
        slots = _slot_map(engine)
        assert items["Weapon 1"]["type"] == main_type, (skill, items["Weapon 1"])
        assert items["Weapon 1"]["affixes"], skill
        if main_type == "Talisman":
            assert "/Four" not in items["Weapon 1"]["baseId"]
        if main_type == "Staff":
            w1_tags = _base_tags(engine, items["Weapon 1"]["baseId"])
            assert bool(w1_tags.get("warstaff")) is want_warstaff, (skill, w1_tags)
            assert bool(w1_tags.get("staff")) is (not want_warstaff), (skill, w1_tags)
        if off_type is None:
            assert "Weapon 2" not in items
            assert slots["Weapon 2"]["item"] is None
            assert len(items) == 9
        else:
            assert items["Weapon 2"]["type"] == off_type, (skill, items["Weapon 2"])
            assert items["Weapon 2"]["affixes"], (skill, items["Weapon 2"])
            assert len(items) == 10
            if want_buckler is not None:
                w2_tags = _base_tags(engine, items["Weapon 2"]["baseId"])
                assert bool(w2_tags.get("buckler")) is want_buckler, (skill, w2_tags)

    engine.call("build_new", className="Witch", level=50)
    spirit_before = engine.call("calc_stats", stats=["Spirit"])["values"]["Spirit"]
    sceptre_res = engine.call("equipment_apply", auto=True, skill="Skeletal Sniper", stage=4, level=50)
    sceptre_items = {row["slot"]: row for row in sceptre_res["items"]}
    assert sceptre_items["Weapon 1"]["type"] == "Sceptre"
    assert sceptre_items["Weapon 2"]["type"] == "Focus"
    assert len(sceptre_items["Weapon 1"]["affixes"]) >= 3
    spirit_after = engine.call("calc_stats", stats=["Spirit"])["values"]["Spirit"]
    assert spirit_after >= spirit_before + 100

    engine.call("build_new", className="Monk", level=50)
    engine.call("equipment_apply", auto=True, skill="Gladiator's Prowess", stage=4, level=50)
    assert _slot_map(engine)["Weapon 1"]["item"] is not None
    assert _slot_map(engine)["Weapon 2"]["item"] is not None
    unarmed_res = engine.call("equipment_apply", auto=True, skill="Explosive Concoction", stage=4, level=50)
    unarmed_items = {row["slot"]: row for row in unarmed_res["items"]}
    unarmed_slots = _slot_map(engine)
    assert len(unarmed_items) == 8
    assert "Weapon 1" not in unarmed_items and "Weapon 2" not in unarmed_items
    assert unarmed_slots["Weapon 1"]["item"] is None and unarmed_slots["Weapon 1"]["itemId"] == 0
    assert unarmed_slots["Weapon 2"]["item"] is None and unarmed_slots["Weapon 2"]["itemId"] == 0

    class_checks = [
        ("Duelist", "Herald of Blood", "One Hand Sword", "Shield"),
        ("Shadow", "Herald of Blood", "Dagger", "Shield"),
        ("Huntress", "Herald of Blood", "Spear", "Shield"),
        ("Ranger", "Herald of Blood", "Bow", "Quiver"),
        ("Ranger", "Jagged Edge", "Spear", "Shield"),
        ("Monk", "Herald of Blood", "Staff", None),
        ("Warrior", "Herald of Blood", "One Hand Mace", "Shield"),
        ("Mercenary", "Herald of Blood", "Crossbow", None),
        ("Mercenary", "Jagged Edge", "One Hand Mace", "Shield"),
        ("Druid", "Herald of Blood", "Talisman", None),
        ("Druid", "Temper Weapon", "One Hand Mace", "Shield"),
    ]
    for class_name, skill, main_type, off_type in class_checks:
        engine.call("build_new", className=class_name, level=38)
        res = engine.call("equipment_apply", auto=True, skill=skill, stage=3, level=38)
        items = {row["slot"]: row for row in res["items"]}
        assert items["Weapon 1"]["type"] == main_type, (class_name, skill, items["Weapon 1"])
        if off_type is None:
            assert "Weapon 2" not in items
        else:
            assert items["Weapon 2"]["type"] == off_type, (class_name, skill, items["Weapon 2"])

    all_reqs = json.loads(lua_exec(engine, """
        local json = require("dkjson")
        local data = POBMCP.util.build().data
        local seen, out = {}, {}
        for _, gem in pairs(data.gems) do
            local req = not gem.grantedEffect.support and gem.weaponRequirements
            if req and not seen[req] then
                seen[req] = true
                out[req] = POBMCP.weaponProfiles.fromRequirement(req, "Duelist", gem.tags)
            end
        end
        return json.encode(out)
    """))
    assert len(all_reqs) == 27
    for req, resolved in all_reqs.items():
        assert resolved.get("attr") in {"Strength", "Dexterity", "Intelligence"}, (req, resolved)
        if req == "Unarmed":
            assert resolved["unarmed"] is True and not resolved.get("main")
        else:
            assert resolved.get("main"), (req, resolved)

    with pytest.raises(PobError, match="Unknown equipment skill"):
        engine.call("equipment_apply", auto=True, skill="Not A Real PoE2 Skill", stage=1, level=12)


def test_scaling_empty_base_flags_and_passives_relevance(engine):
    engine.call("build_new", className="Duelist", level=70)
    engine.call("equipment_apply", auto=True, skill="Perforate", stage=6, level=70)
    engine.call("equipment_apply", items=[dict(
        slot="Amulet",
        raw="Rarity: RARE\nStat Neck\nAmber Amulet\n--------\n+80 to Strength\n+80 to Dexterity",
    )])
    engine.call("gems_apply", skill="Perforate", supports=[])
    scaling_out = json.loads(lua_exec(engine, """
        local json = require("dkjson")
        local scaling = dofile(POBMCP_API_DIR .. "/scaling.lua")
        local skill = POBMCP.util.env().player.mainSkill
        local swordPool = POBMCP.pools.list({
            base = "Metadata/Items/Weapons/OneHandWeapons/OneHandSwords/FourOneHandSword13",
            item_level = 70, rarity = "rare",
        })
        local groups = {}
        for _, m in ipairs(swordPool.mods) do groups[m.group] = groups[m.group] or m end
        local pairs1 = scaling(skill, groups, swordPool.remaining)
        local seen1 = {}
        for _, pair in ipairs(pairs1) do
            seen1[pair[1].group] = true
            seen1[pair[2].group] = true
        end
        local synthetic = {
            activeEffect = {
                statSet = { baseFlags = {}, skillFlags = {} },
                grantedEffect = { skillTypes = { [SkillType.Attack] = true, [SkillType.Melee] = true, [SkillType.Area] = true, [SkillType.Physical] = true, [SkillType.Hit] = true } },
            },
        }
        local synthGroups = {
            GlobalIncreaseMeleeSkillGemLevel = { id = "m", group = "GlobalIncreaseMeleeSkillGemLevel", kind = "suffix" },
            LocalPhysicalDamagePercent = { id = "p", group = "LocalPhysicalDamagePercent", kind = "prefix" },
            IncreasedAttackAreaOfEffect = { id = "a", group = "IncreasedAttackAreaOfEffect", kind = "suffix" },
            LocalAccuracyRating = { id = "acc", group = "LocalAccuracyRating", kind = "prefix" },
        }
        local pairs2 = scaling(synthetic, synthGroups, { prefix = 3, suffix = 3 })
        local seen2 = {}
        for _, pair in ipairs(pairs2) do
            seen2[pair[1].group] = true
            seen2[pair[2].group] = true
        end
        return json.encode({ live = seen1, synthetic = seen2 })
    """))
    assert {"GlobalIncreaseMeleeSkillGemLevel", "LocalPhysicalDamagePercent", "LocalPhysicalDamage",
            "LocalAccuracyRating", "LocalCriticalStrikeChance", "DamagingAilmentEffect"} <= set(scaling_out["live"])
    assert {"GlobalIncreaseMeleeSkillGemLevel", "LocalPhysicalDamagePercent",
            "IncreasedAttackAreaOfEffect", "LocalAccuracyRating"} <= set(scaling_out["synthetic"])

    passive_scores = json.loads(lua_exec(engine, """
        local json = require("dkjson")
        local build = POBMCP.util.build()
        local pr = POBMCP.passiveRelevance
        local function score(skillName, dn, line)
            local style = pr.profile(build, { skill = skillName })
            return pr.score({ type = "Normal", dn = dn, sd = { line } }, style, nil)
        end
        return json.encode({
            physical = score("Perforate", "Honed", "15% increased Physical Damage"),
            area = score("Perforate", "Sweep", "15% increased Area Damage"),
            sword = score("Perforate", "Blade Art", "15% increased Damage with Swords"),
            stance = score("Perforate", "Ready", "15% increased Stance Effect"),
            bleed = score("Bloodied Blade", "Rupture", "20% increased Bleeding Magnitude"),
            ailment = score("Bloodied Blade", "Afflict", "15% increased Ailment Magnitude"),
            poison = score("Poison Trap", "Venom", "20% increased Poison Damage"),
            trap = score("Poison Trap", "Snare", "15% increased Trap Damage"),
            dagger = score("Shadow Assault", "Shiv", "15% increased Damage with Daggers"),
            spear = score("Explosive Spear", "Pike", "15% increased Damage with Spears"),
            crossbow = score("High Velocity Rounds", "Bolt", "15% increased Crossbow Damage"),
            quarterstaff = score("Tempest Flurry", "Bo", "15% increased Damage with Quarterstaves"),
            unarmed = score("Explosive Concoction", "Fist", "15% increased Unarmed Damage"),
            warcry = score("Ancestral Cry", "Roar", "15% increased Warcry Speed"),
            ally = score("Skeletal Sniper", "Command", "Allies in your Presence deal 15% increased Damage"),
            presence = score("Skeletal Sniper", "Aura", "20% increased Presence Area of Effect"),
            spirit = score("Skeletal Sniper", "Will", "10% increased Spirit"),
            deflection = score("Perforate", "Parry", "15% increased Deflection Rating"),
            block = score("Shield Charge", "Bulwark", "5% increased Block Chance"),
            recoup = score("Spark", "Siphon", "10% of Damage Taken Recouped as Life"),
            critical = score("Perforate", "Precision", "15% increased Critical Hit Chance"),
            baseline = score("Perforate", "Blank", "5% increased Light Radius"),
        })
    """))
    assert passive_scores["baseline"] == 0
    for key, val in passive_scores.items():
        if key != "baseline":
            assert val > 0, (key, val)

    before_dps = engine.call("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"]
    allocated = engine.call("passives_apply", auto=True, skill="Perforate", stage=3, level=38, points=20, ascendancyPoints=0)
    assert allocated["used"] == 20
    assert engine.call("calc_stats", stats=["CombinedDPS"])["values"]["CombinedDPS"] > before_dps
