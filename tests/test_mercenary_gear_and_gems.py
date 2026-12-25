"""Verify Crossbow Cannon exclusion, Ranger multi-weapon, Hollow Palm, Adaptive Capability, and A Solid Plan."""

from __future__ import annotations

import json

import pytest

from conftest import lua_exec

pytestmark = pytest.mark.engine


def _lua_json(engine, code: str):
    return json.loads(lua_exec(engine, code))


def _alloc_nodes(engine, node_ids: list[int]) -> None:
    ids = ", ".join(str(i) for i in node_ids)
    lua_exec(engine, f"""
        local U, spec = POBMCP.util, POBMCP.util.build().spec
        for _, id in ipairs({{{ids}}}) do
            if spec.nodes[id] and not spec.allocNodes[id] then spec:AllocNode(spec.nodes[id]) end
        end
        spec:BuildAllDependsAndPaths(); U.recalc()
    """)


def test_crossbow_cannon_exclusion_and_grenade_allowance(engine):
    """L65+ Crossbow Ammo avoids Trarthan Cannon; Grenade/Totem skills remain eligible for Cannons."""
    engine.call("build_new", className="Mercenary", ascendancy="Witchhunter", level=65)
    lua_exec(engine, """
        local U, spec, n = POBMCP.util, POBMCP.util.build().spec, 0
        for id, node in pairs(spec.nodes) do
            if node.isAttribute and not spec.allocNodes[id] and n < 28 then
                spec:AllocNode(node)
                local idx = spec:GetAttributeIndexForNodeId(id, n < 18 and "Strength" or "Dexterity")
                if idx and idx > 0 then
                    spec:SwitchAttributeNode(id, idx)
                    if spec.hashOverrides[id] then spec:ReplaceNode(spec.nodes[id], spec.hashOverrides[id]) end
                end
                n = n + 1
            end
        end
        spec:BuildAllDependsAndPaths(); U.recalc()
    """)
    ammo_eq = engine.call("equipment_apply", auto=True, skill="Galvanic Rounds", stage=6, level=65)
    w1_ammo = next(item for item in ammo_eq["items"] if item["slot"] == "Weapon 1")
    ammo_tags = _lua_json(engine, f'return require("dkjson").encode(POBMCP.util.build().data.itemBases[{json.dumps(w1_ammo["baseId"])}].tags or {{}})')
    assert w1_ammo["type"] == "Crossbow" and w1_ammo["base"] != "Trarthan Cannon" and not ammo_tags.get("cannon")
    ammo_gems = engine.call("gems_apply", skill="Galvanic Rounds", stage=6)
    assert ammo_gems["skill"] == "Galvanic Rounds" and ammo_gems["combinedDPS"] > 0

    gren_eq = engine.call("equipment_apply", auto=True, skill="Explosive Grenade", stage=6, level=65)
    assert next(item for item in gren_eq["items"] if item["slot"] == "Weapon 1")["base"] == "Trarthan Cannon"
    gren_gems = engine.call("gems_apply", skill="Explosive Grenade", stage=6)
    assert gren_gems["skill"] == "Explosive Grenade" and gren_gems["combinedDPS"] > 0

    profiles = _lua_json(engine, """
        local json, WP, data = require("dkjson"), POBMCP.weaponProfiles, POBMCP.util.build().data
        return json.encode({
            ammo = WP.resolve(data, "Galvanic Rounds", "Mercenary", "Witchhunter"),
            reload = WP.resolve(data, "Emergency Reload", "Mercenary", "Witchhunter"),
            grenade = WP.resolve(data, "Explosive Grenade", "Mercenary", "Witchhunter"),
            ballista = WP.resolve(data, "Artillery Ballista", "Mercenary", "Tactician"),
            mortar = WP.resolve(data, "Mortar Cannon", "Mercenary", "Gemling Legionnaire"),
        })
    """)
    assert profiles["ammo"]["mainNotTag"] == "cannon" and profiles["reload"]["mainNotTag"] == "cannon"
    assert profiles["grenade"].get("mainNotTag") is None
    assert profiles["ballista"].get("mainNotTag") is None and profiles["mortar"].get("mainNotTag") is None


def test_ranger_multi_weapon_and_hollow_palm(engine):
    """Ranger resolves Spear/Bow multi-weapon skills to Bow+Quiver; Hollow Palm resolves Quarterstaff unarmed."""
    engine.call("build_new", className="Ranger", ascendancy="Deadeye", level=50)
    resolved = _lua_json(engine, """
        local json, WP, data = require("dkjson"), POBMCP.weaponProfiles, POBMCP.util.build().data
        return json.encode({
            rangerSB = WP.resolve(data, "Barrage", "Ranger", "Deadeye"),
            rangerAscOnly = WP.resolve(data, "Projected Mirage", nil, "Pathfinder"),
            huntressSB = WP.resolve(data, "Barrage", "Huntress", "Amazon"),
            huntressSBC = WP.resolve(data, "Projected Mirage", "Huntress", "Ritualist"),
            mercSBC = WP.resolve(data, "Projected Mirage", "Mercenary", "Witchhunter"),
        })
    """)
    assert (resolved["rangerSB"]["main"], resolved["rangerSB"]["off"]) == ("Bow", "Quiver")
    assert (resolved["rangerAscOnly"]["main"], resolved["rangerAscOnly"]["off"]) == ("Bow", "Quiver")
    assert (resolved["huntressSB"]["main"], resolved["huntressSB"]["off"], resolved["huntressSB"]["offTag"]) == ("Spear", "Shield", "buckler")
    assert (resolved["huntressSBC"]["main"], resolved["huntressSBC"]["off"], resolved["huntressSBC"]["offTag"]) == ("Spear", "Shield", "buckler")
    assert (resolved["mercSBC"]["main"], resolved["mercSBC"]["off"]) == ("Spear", "Shield")

    r_eq = {r["slot"]: r for r in engine.call("equipment_apply", auto=True, skill="Barrage", stage=4, level=50)["items"]}
    assert (r_eq["Weapon 1"]["type"], r_eq["Weapon 2"]["type"]) == ("Bow", "Quiver")
    engine.call("build_new", className="Huntress", ascendancy="Amazon", level=50)
    h_eq = {r["slot"]: r for r in engine.call("equipment_apply", auto=True, skill="Barrage", stage=4, level=50)["items"]}
    assert (h_eq["Weapon 1"]["type"], h_eq["Weapon 2"]["type"]) == ("Spear", "Shield")

    engine.call("build_new", className="Monk", ascendancy="Invoker", level=65)
    before_hp = _lua_json(engine, 'return require("dkjson").encode(POBMCP.weaponProfiles.resolve(POBMCP.util.build().data, "Tempest Flurry", "Monk", "Invoker"))')
    assert before_hp["main"] == "Quarterstaff" and before_hp["unarmed"] is False
    _alloc_nodes(engine, [64601])
    after_hp = _lua_json(engine, 'return require("dkjson").encode(POBMCP.weaponProfiles.resolve(POBMCP.util.build().data, "Tempest Flurry", "Monk", "Invoker"))')
    assert after_hp.get("main") is None and after_hp.get("off") is None
    assert after_hp["attr"] == "Dexterity" and after_hp["unarmed"] is True
    hp_eq = {r["slot"]: r for r in engine.call("equipment_apply", auto=True, skill="Tempest Flurry", stage=6, level=65)["items"]}
    assert "Weapon 1" not in hp_eq and "Weapon 2" not in hp_eq and len(hp_eq) == 8


def test_gemling_adaptive_capability_and_global_gem_req_scaling(engine):
    """Adaptive Capability satisfies active gems via maxAttr while support off-attr checks stay enforced."""
    engine.call("build_new", className="Mercenary", ascendancy="Gemling Legionnaire", level=90)
    _alloc_nodes(engine, [1442, 53108])
    engine.call("equipment_apply", items=[dict(slot="Ring 1", raw="Rarity: RARE\nTitan Band\nIron Ring\n--------\n+200 to Strength")])
    spark_only = engine.call("gems_apply", skill="Spark", supports=[], stage=7)
    assert spark_only["groups"][0]["gemLevel"] == 20 and spark_only["combinedDPS"] > 0
    res = engine.call("gems_apply", skill="Spark", supports=[], groups=[dict(skill="Arctic Armour")], stage=7)
    assert res["groups"][0]["gemLevel"] == 20 and res["groups"][1]["gemLevel"] == 20
    support_check = _lua_json(engine, """
        local json, U, AB = require("dkjson"), POBMCP.util, POBMCP.attributeBudget
        local build, out, mdb, blue = U.build(), U.output(), U.env().player.modDB, nil
        local first = build.skillsTab.socketGroupList[build.mainSocketGroup].gemList[1]
        for _, g in pairs(build.data.gems) do
            if g.name == "Controlled Destruction" and g.grantedEffect.support then blue = g break end
        end
        local fits1, fits2 = AB.fitsSupport(build, blue, out), AB.fitsSupport(build, { blue, blue }, out)
        POBMCP.handlers.gems_apply({ skill = "Spark", supports = { "Controlled Destruction", "Elemental Focus" }, stage = 7 })
        local out2 = U.output()
        return json.encode({
            gemMet = AB.gemReqMet(first, out, mdb), fits1 = fits1, fits2 = fits2,
            intAfter = out2.Int, reqIntAfter = out2.ReqInt, meetsAfter = AB.meetsAttrs(out2),
        })
    """)
    assert support_check["gemMet"] is True and support_check["fits1"] is True and support_check["fits2"] is False
    assert support_check["reqIntAfter"] == 10 and support_check["intAfter"] < 10 and support_check["meetsAfter"] is False

    engine.call("build_new", className="Mercenary", ascendancy="Gemling Legionnaire", level=90)
    _alloc_nodes(engine, [53762, 18146, 3084, 45278, 35688])
    engine.call("equipment_apply", items=[dict(slot="Ring 1", raw="Rarity: RARE\nScholar Band\nIron Ring\n--------\n+105 to Intelligence")])
    scaled = _lua_json(engine, """
        local json, U, AB = require("dkjson"), POBMCP.util, POBMCP.attributeBudget
        local out = U.output()
        local applied = POBMCP.handlers.gems_apply({ skill = "Spark", supports = {}, stage = 7 })
        local first = U.build().skillsTab.socketGroupList[U.build().mainSocketGroup].gemList[1]
        return json.encode({
            mult = out.GlobalGemAttributeRequirements, intVal = out.Int,
            level = applied.groups[1].gemLevel, rawReq = first.reqInt,
            met = AB.gemReqMet(first, out, U.env().player.modDB),
            metLow = AB.gemReqMet(first, { Str = 10, Dex = 10, Int = 120, GlobalGemAttributeRequirements = out.GlobalGemAttributeRequirements }, false),
        })
    """)
    assert scaled["mult"] == pytest.approx(0.8) and 125 <= scaled["intVal"] < scaled["rawReq"]
    assert scaled["level"] == 20 and scaled["met"] is True and scaled["metLow"] is False


def test_tactician_a_solid_plan_spirit_reservation_prefilter(engine):
    """Tactician A Solid Plan [15044] halves Spirit reservation during reservations pre-filtering."""
    def run_probe(alloc_solid_plan: bool, spirit_budget: int) -> dict:
        engine.call("build_new", className="Mercenary", ascendancy="Tactician", level=90)
        if alloc_solid_plan:
            _alloc_nodes(engine, [29162, 15044])
        engine.call("equipment_apply", items=[dict(slot="Ring 1", raw="Rarity: RARE\nSage Band\nIron Ring\n--------\n+200 to Intelligence\n+200 to Strength")])
        engine.call("gems_apply", skill="Spark", supports=[], stage=7)
        return _lua_json(engine, f"""
            local json, U, resv = require("dkjson"), POBMCP.util, dofile(POBMCP_API_DIR .. "/reservations.lua")
            local args = {{ stage = 7, level = 90 }}
            resv.applySpirit(args); U.recalc()
            local result = {{
                active = "Spark", skill = "Spark", failures = {{}}, stats = {{ SpiritUnreserved = {spirit_budget} }},
                combat = {{ sustainedDPS = U.output().CombinedDPS or 1, states = {{ {{ sources = {{}} }} }} }},
                gems = {{ groups = {{}}, warnings = {{}} }},
            }}
            local tried, excl = {{}}, {{}}
            resv.search(args, result, function()
                local g = U.build().skillsTab.socketGroupList[#U.build().skillsTab.socketGroupList]
                if g and g.gemList and g.gemList[1] then tried[g.gemList[1].nameSpec] = true end
                return {{ active = "Spark", skill = "Spark", failures = {{}}, stats = {{ SpiritUnreserved = U.output().SpiritUnreserved }},
                    combat = {{ sustainedDPS = 0, states = {{ {{ sources = {{}} }} }} }} }}
            end)
            for _, row in ipairs(result.reservationSearch.excluded) do if not excl[row.name] then excl[row.name] = row end end
            return json.encode({{ tried = tried, excl = excl }})
        """)

    without_50, with_50 = run_probe(False, 50), run_probe(True, 50)
    assert "Archmage" not in without_50["tried"] and without_50["excl"]["Archmage"] == {"name": "Archmage", "reason": "Insufficient campaign Spirit", "spiritFlat": 100}
    assert "Archmage" in with_50["tried"]
    assert with_50["excl"]["Blink"]["spiritFlat"] == 30 and without_50["excl"]["Blink"]["spiritFlat"] == 60

    without_20, with_20 = run_probe(False, 20), run_probe(True, 20)
    assert "Arctic Armour" not in without_20["tried"] and without_20["excl"]["Arctic Armour"]["reason"] == "Insufficient campaign Spirit"
    assert "Arctic Armour" in with_20["tried"] and "Overwhelming Presence" in with_20["tried"]
