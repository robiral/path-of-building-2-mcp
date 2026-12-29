"""Verify PoE2 1.0 attribute budgeting, travel-node flexing, hybrid profiling, and basetype realism."""

from __future__ import annotations

import json

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


def _lua_json(engine, code: str):
    return json.loads(lua_exec(engine, code))


def _equip_raw(engine, slot: str, raw: str) -> None:
    engine.call("equipment_apply", items=[dict(slot=slot, raw=raw)])


def test_post_passive_upgrade_and_attr_budget(engine):
    """Verify support +5 overhead, live SwitchAttributeNode+ReplaceNode flex, buff capping, and upgradeBases."""
    engine.call("build_new", className="Warrior", level=65)
    _equip_raw(engine, "Weapon 1", "Rarity: NORMAL\nWooden Club")
    _equip_raw(engine, "Ring 1", "Rarity: RARE\nStat Band\nIron Ring\n--------\n+13 to Intelligence\n+10 to Dexterity")
    engine.call(
        "gems_apply", skill="Earthquake",
        supports=["Fire Attunement", "Rapid Attacks I", "Concentrated Area"],
        groups=[dict(skill="Spark", supports=["Controlled Destruction", "Elemental Focus"], includeInFullDPS=False)],
        stage=6,
    )
    overhead = _lua_json(engine, """
        local json = require("dkjson")
        local AB = POBMCP.attributeBudget
        local build, out = POBMCP.util.build(), POBMCP.util.output()
        local base = AB.supportAttrOverhead(build)
        local blueGem
        for _, g in pairs(build.data.gems) do
            if g.name == "Considered Casting" and g.grantedEffect and g.grantedEffect.support then
                blueGem = g
                break
            end
        end
        local plus1 = AB.supportAttrOverhead(build, blueGem)
        local plus2 = AB.supportAttrOverhead(build, { blueGem, blueGem })
        return json.encode({
            base = base,
            plus1 = plus1,
            plus2 = plus2,
            fits1 = AB.fitsSupport(build, blueGem, out),
            fits2 = AB.fitsSupport(build, { blueGem, blueGem }, out),
            live = { Str = out.Str, Dex = out.Dex, Int = out.Int, ReqStr = out.ReqStr, ReqDex = out.ReqDex, ReqInt = out.ReqInt },
        })
    """)
    assert overhead["base"]["counts"] == {"R": 1, "G": 1, "B": 3}
    assert overhead["base"]["Str"] == 5 and overhead["base"]["Dex"] == 5 and overhead["base"]["Int"] == 15
    assert overhead["plus1"]["Int"] == 20 and overhead["plus2"]["Int"] == 25
    assert overhead["live"]["Int"] == 20 and overhead["live"]["ReqInt"] == 15
    assert overhead["fits1"] is True and overhead["fits2"] is False

    engine.call("build_new", className="Duelist", ascendancy="Knight", level=65)
    engine.call("equipment_apply", auto=True, skill="Perforate", stage=6, level=65)
    engine.call("gems_apply", skill="Perforate", supports=[], auto=True, stage=6)
    engine.call("passives_apply", auto=True, skill="Perforate", stage=6, level=65, points=25, ascendancyPoints=0, attribute="Strength")
    flex_out = _lua_json(engine, """
        local json = require("dkjson")
        local U, AB = POBMCP.util, POBMCP.attributeBudget
        local build = U.build()
        local before = { Str = U.output().Str, Dex = U.output().Dex, Int = U.output().Int }
        local targetInt = before.Int + 10
        local gem
        for _, g in pairs(build.data.gems) do
            if g.name == "Spark" and (g.Tier or 0) > 0 and not g.grantedEffect.support then gem = g break end
        end
        local pickedLv = 1
        for lv = 1, gem.naturalMaxLevel do
            local st = gem.grantedEffect.levels[lv]
            if st and calcLib.getGemStatRequirement(st.levelRequirement, gem.reqInt, false) >= targetInt then
                pickedLv = lv
                break
            end
        end
        local grp = {
            enabled = true, includeInFullDPS = false, groupCount = 1,
            mainActiveSkill = 1, mainActiveSkillCalcs = 1,
            gemList = { { gemId = gem.id, level = pickedLv, quality = 0, enabled = true, enableGlobal1 = true,
                corruptLevel = 0, corrupted = false, enableGlobal2 = false, count = 1,
                statSet = { index = 1 }, statSetCalcs = { index = 1 } } },
        }
        build.skillsTab:ProcessSocketGroup(grp)
        table.insert(build.skillsTab.socketGroupList, grp)
        U.recalc()
        local preDef = { Str = U.output().Str, Int = U.output().Int, ReqInt = U.output().ReqInt }
        local res1 = AB.rebalance({})
        local liveAfter = { Str = U.output().Str, Int = U.output().Int, ReqInt = U.output().ReqInt }
        local res2 = AB.rebalance({})
        return json.encode({
            before = before, preDef = preDef, res1 = res1, liveAfter = liveAfter, res2 = res2,
        })
    """)
    assert flex_out["preDef"]["ReqInt"] > flex_out["preDef"]["Int"]
    assert flex_out["res1"]["ok"] is True
    assert flex_out["res1"]["deficitBefore"] > 0 and flex_out["res1"]["deficitAfter"] == 0
    assert len(flex_out["res1"]["changed"]) >= 2
    delta = 5 * len(flex_out["res1"]["changed"])
    assert flex_out["liveAfter"]["Int"] == flex_out["preDef"]["Int"] + delta
    assert flex_out["liveAfter"]["Str"] == flex_out["preDef"]["Str"] - delta
    assert flex_out["liveAfter"]["Int"] >= flex_out["liveAfter"]["ReqInt"]
    assert flex_out["res2"]["changed"] == [] and flex_out["res2"]["ok"] is True
    exported = engine.call("build_export")["xml"]
    engine.call("build_load_xml", xml=exported)
    reloaded = engine.call("calc_stats", stats=["Str", "Int", "ReqInt"])["values"]
    assert reloaded["Int"] == flex_out["liveAfter"]["Int"]
    assert reloaded["Str"] == flex_out["liveAfter"]["Str"]

    rollback_out = _lua_json(engine, """
        local json = require("dkjson")
        local U, AB = POBMCP.util, POBMCP.attributeBudget
        local build = U.build()
        local curStr = U.output().Str
        local strItem = new("Item"):Item("Rarity: RARE\\nTight Club\\nWooden Club\\n--------\\n+1 to maximum Life")
        strItem.requirements.str = curStr - 2
        strItem.requirements.strMod = curStr - 2
        build.itemsTab:AddItem(strItem, true)
        build.itemsTab.slots["Weapon 1"]:SetSelItemId(strItem.id)
        build.itemsTab:PopulateSlots()
        U.recalc()
        local curInt = U.output().Int
        local gem
        for _, g in pairs(build.data.gems) do
            if g.name == "Comet" and (g.Tier or 0) > 0 and not g.grantedEffect.support then gem = g break end
        end
        local grp = {
            enabled = true, includeInFullDPS = false, groupCount = 1,
            mainActiveSkill = 1, mainActiveSkillCalcs = 1,
            gemList = { { gemId = gem.id, level = gem.naturalMaxLevel, quality = 0, enabled = true, enableGlobal1 = true,
                corruptLevel = 0, corrupted = false, enableGlobal2 = false, count = 1,
                statSet = { index = 1 }, statSetCalcs = { index = 1 } } },
        }
        build.skillsTab:ProcessSocketGroup(grp)
        table.insert(build.skillsTab.socketGroupList, grp)
        U.recalc()
        local before = { Str = U.output().Str, ReqStr = U.output().ReqStr, Int = U.output().Int, ReqInt = U.output().ReqInt }
        local rb = AB.rebalance({})
        local after = { Str = U.output().Str, ReqStr = U.output().ReqStr, Int = U.output().Int, ReqInt = U.output().ReqInt }
        return json.encode({ before = before, rb = rb, after = after })
    """)
    assert rollback_out["before"]["Str"] >= rollback_out["before"]["ReqStr"]
    assert rollback_out["after"]["Str"] >= rollback_out["after"]["ReqStr"]
    assert rollback_out["after"]["Str"] == rollback_out["before"]["Str"]

    engine.call("build_new", className="Warrior", level=90)
    _equip_raw(engine, "Weapon 1", "Rarity: NORMAL\nWooden Club")
    _equip_raw(engine, "Ring 1", "Rarity: RARE\nBig Stats\nIron Ring\n--------\n+165 to Strength\n+73 to Intelligence")
    war_gems = engine.call("gems_apply", skill="Earthquake", supports=[], groups=[dict(skill="Arctic Armour")], stage=7)
    assert war_gems["groups"][1]["skill"] == "Arctic Armour"
    assert war_gems["groups"][1]["gemLevel"] == 4
    assert war_gems["groups"][1]["requirements"]["Int"] == 21

    engine.call("build_new", className="Sorceress", level=90)
    _equip_raw(engine, "Ring 1", "Rarity: RARE\nSage Band\nIron Ring\n--------\n+165 to Intelligence")
    sorc_gems = engine.call("gems_apply", skill="Spark", supports=[], groups=[dict(skill="Arctic Armour")], stage=7)
    assert sorc_gems["groups"][1]["gemLevel"] >= 15

    engine.call("build_new", className="Duelist", ascendancy="Knight", level=65)
    engine.call("equipment_apply", auto=True, skill="Perforate", stage=6, level=65)
    engine.call("gems_apply", skill="Perforate", supports=[], auto=True, stage=6)
    engine.call("passives_apply", auto=True, skill="Perforate", stage=6, level=65, points=55, ascendancyPoints=0)
    up_res = _lua_json(engine, f"""
        local json = require("dkjson")
        local U, AB = POBMCP.util, POBMCP.attributeBudget
        local tab = U.build().itemsTab
        local function reqMap()
            local m = {{}}
            for _, name in ipairs({{ "Weapon 1", "Weapon 2", "Helmet", "Body Armour", "Gloves", "Boots" }}) do
                local it = tab.items[tab.slots[name].selItemId]
                m[name] = {{ base = it and it.baseName, reqLv = it and it.base and it.base.req.level or 0 }}
            end
            return m
        end
        local before = reqMap()
        local overItem = new("Item"):Item("Rarity: NORMAL\\nGemini Bow")
        tab:AddItem(overItem, true)
        tab.slots["Weapon 1 Swap"]:SetSelItemId(overItem.id)
        local ws2Bad = AB.validateWeaponSets(U.build(), 65)
        local wsRestored = tab.activeItemSet.weaponSet
        local beforeCount = #tab.itemOrderList
        local rbOut = POBMCP.upgradeBases({{
            level = 65, stage = 6, skill = "Perforate", lockedSlots = {{ "Helmet" }},
            floors = {{ Life = 100 }},
        }}, {{ items = {{}}, warnings = {{ "seed-warning" }} }})
        local afterRollback = reqMap()
        local orderDelta = #tab.itemOrderList - beforeCount
        tab:DeleteItem(overItem, true)
        tab:PopulateSlots()
        U.recalc()
        local ws1Ok = AB.validateWeaponSets(U.build(), 65)
        local out = POBMCP.upgradeBases({{
            level = 65, stage = 6, skill = "Perforate", lockedSlots = {{ "Helmet" }},
            floors = {{ Life = 100 }},
        }}, {{ items = {{}}, warnings = {{ "seed-warning" }} }})
        local after = reqMap()
        return json.encode({{
            before = before, afterRollback = afterRollback, after = after,
            itemCount = #out.items, warnings = out.warnings,
            ws1Ok = ws1Ok, ws2Bad = ws2Bad, wsRestored = wsRestored,
            orderDelta = orderDelta, rbItemCount = #rbOut.items,
        }})
    """)
    assert up_res["ws2Bad"]["ok"] is False and "Weapon Set 2" in up_res["ws2Bad"]["reason"]
    assert up_res["wsRestored"] == 1
    assert up_res["afterRollback"] == up_res["before"]
    assert up_res["orderDelta"] == 0 and up_res["rbItemCount"] == 10
    assert up_res["ws1Ok"]["ok"] is True
    assert up_res["itemCount"] == 10
    assert up_res["warnings"] == ["seed-warning"]
    assert up_res["after"]["Helmet"]["base"] == up_res["before"]["Helmet"]["base"]
    upgraded_slots = [
        slot for slot in ("Weapon 1", "Weapon 2", "Body Armour", "Gloves", "Boots")
        if up_res["after"][slot]["reqLv"] > up_res["before"][slot]["reqLv"]
    ]
    assert upgraded_slots, (up_res["before"], up_res["after"])
    for slot, row in up_res["after"].items():
        assert row["reqLv"] <= 65, (slot, row)


def test_hybrid_profiles_and_armour_selection(engine):
    """Verify all 10 classes & 27 ascendancies resolve defence/attribute profiles and select matching hybrid armour."""
    engine.call("build_new", className="Duelist", level=65)
    classes = engine.call("build_list_classes")["classes"]
    assert len(classes) == 10
    all_ascs = [asc for cls in classes for asc in cls["ascendancies"]]
    assert len(all_ascs) == 27

    profiles = _lua_json(engine, """
        local json = require("dkjson")
        local WP = POBMCP.weaponProfiles
        local data = POBMCP.util.build().data
        local out = { classes = {}, ascendancies = {}, threeArg = {}, fourArg = {} }
        for _, cls in pairs(POBMCP.util.build().spec.tree.classes) do
            out.classes[cls.name] = WP.classProfile(cls.name)
            for id, asc in pairs(cls.classes or {}) do
                if id ~= 0 then
                    out.ascendancies[asc.name] = WP.classProfile(cls.name, asc.name)
                end
            end
        end
        out.threeArg.duelist = WP.resolve(data, "Perforate", "Duelist")
        out.fourArg.knight = WP.resolve(data, "Perforate", "Duelist", "Knight")
        out.fourArg.assassin = WP.resolve(data, "Shadow Assault", "Shadow", "Assassin")
        out.fourArg.shaman = WP.resolve(data, "Rolling Magma", "Druid", "Shaman")
        out.fourArg.titan = WP.resolve(data, "Earthquake", "Warrior", "Titan")
        out.fourArg.deadeye = WP.resolve(data, "Lightning Arrow", "Ranger", "Deadeye")
        out.fourArg.stormweaver = WP.resolve(data, "Spark", "Sorceress", "Stormweaver")
        return json.encode(out)
    """)
    assert len(profiles["classes"]) == 10 and len(profiles["ascendancies"]) == 27
    for name, prof in profiles["ascendancies"].items():
        assert prof and prof["attr"] in {"Strength", "Dexterity", "Intelligence"}, (name, prof)
        assert prof["defences"], (name, prof)
    assert profiles["threeArg"]["duelist"]["defences"] == ["Armour", "Evasion"]
    assert profiles["fourArg"]["knight"]["defences"] == ["Armour", "Evasion"]
    assert profiles["fourArg"]["knight"]["secondaryAttr"] == "Dexterity"
    assert profiles["fourArg"]["assassin"]["defences"] == ["Evasion", "EnergyShield"]
    assert profiles["fourArg"]["assassin"]["secondaryAttr"] == "Intelligence"
    assert profiles["fourArg"]["shaman"]["defences"] == ["Armour", "EnergyShield"]
    assert profiles["fourArg"]["shaman"]["secondaryAttr"] == "Intelligence"
    assert profiles["fourArg"]["titan"]["defences"] == ["Armour"] and profiles["fourArg"]["titan"].get("secondaryAttr") is None
    assert profiles["fourArg"]["deadeye"]["defences"] == ["Evasion"]
    assert profiles["fourArg"]["stormweaver"]["defences"] == ["EnergyShield"]

    for cls, asc, skill, want_defs, want_sec_mod in [
        ("Duelist", "Knight", "Perforate", {"Armour", "Evasion"}, "Dexterity"),
        ("Shadow", "Assassin", "Shadow Assault", {"Evasion", "EnergyShield"}, "Intelligence"),
        ("Druid", "Shaman", "Rolling Magma", {"Armour", "EnergyShield"}, "Intelligence"),
    ]:
        engine.call("build_new", className=cls, ascendancy=asc, level=65)
        res = engine.call("equipment_apply", auto=True, skill=skill, stage=6, level=65)
        items = {row["slot"]: row for row in res["items"]}
        assert items["Body Armour"]["base"] != "Golden Plate"
        chest_defs = _lua_json(engine, f"""
            local json = require("dkjson")
            local b = POBMCP.util.build().data.itemBases[{json.dumps(items["Body Armour"]["baseId"])}]
            local got = {{}}
            for _, k in ipairs({{ "Armour", "Evasion", "EnergyShield" }}) do
                if b.armour and (b.armour[k] or 0) > 0 then table.insert(got, k) end
            end
            return json.encode(got)
        """)
        assert set(chest_defs) == want_defs, (cls, asc, items["Body Armour"]["base"], chest_defs)
        ring2_mods = " ".join(items["Ring 2"]["affixes"])
        assert want_sec_mod in ring2_mods, (cls, items["Ring 2"]["affixes"])


def test_basetype_level_and_stage_1_to_10_bounds(engine):
    """Verify optimize.lua rejects over-level & mod.extra bases, exempts Charms, and stages 8..10 + itemLevel work."""
    engine.call("build_new", className="Ranger", level=12)
    engine.call("equipment_apply", auto=True, skill="Lightning Arrow", stage=1, level=12)
    engine.call("gems_apply", skill="Lightning Arrow", supports=[], stage=1)
    with pytest.raises(PobError, match="requires level"):
        engine.call("optimize_item", slot="Weapon 1", base="Gemini Bow", max_trials=2)

    engine.call("build_new", className="Duelist", level=65)
    engine.call("equipment_apply", auto=True, skill="Perforate", stage=6, level=65)
    with pytest.raises(PobError, match="unsupported implicit"):
        engine.call("optimize_item", slot="Body Armour", base="Gladiator Armour", max_trials=2)

    charm_ok = _lua_json(engine, """
        local json = require("dkjson")
        local ok, result = pcall(POBMCP.optimize, { slot = "Charm 1", base = "Thawing Charm", max_trials = 1 })
        if ok then return json.encode({ ok = true, slot = result.slot, err = json.null }) end
        return json.encode({ ok = false, err = type(result) == "table" and result.message or tostring(result) })
    """)
    assert not (charm_ok["err"] and "unsupported implicit" in charm_ok["err"]), charm_ok
    assert charm_ok["ok"] is True and charm_ok["slot"] == "Charm 1", charm_ok

    engine.call("build_new", className="Sorceress", level=90)
    for st in (8, 9, 10):
        eq = engine.call("equipment_apply", auto=True, skill="Spark", stage=st, level=90, itemLevel=82)
        assert len(eq["items"]) == 10
        assert all("Item Level: 82\n" in row["raw"] for row in eq["items"])
        gm = engine.call("gems_apply", skill="Spark", supports=[], stage=st, maxSockets=3)
        assert gm["limits"]["slots"] == 3 and gm["limits"]["maxTier"] == 5
    with pytest.raises(PobError, match="1 to 10"):
        engine.call("equipment_apply", auto=True, skill="Spark", stage=11, level=90)
    with pytest.raises(PobError, match="1 through 10"):
        engine.call("gems_apply", skill="Spark", supports=[], stage=11)
