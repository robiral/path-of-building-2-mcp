"""Ground-truth PoB2 v0.26.0 skill mechanics classification and curated support legality tests."""

from __future__ import annotations

import pytest
from conftest import lua_exec

from pob2_mcp.synergy.mechanics import classify_skill_mechanics
from pob2_mcp.synergy.rules_caster import CASTER_PACKAGES, CROSS_TAG_PACKAGES
from pob2_mcp.synergy.rules_martial import MARTIAL_PACKAGES

pytestmark = pytest.mark.engine

_STANCES = {"ready_stance", "blood_stance", "sand_stance"}

_LUA_COMPAT_SCRIPT = """
local function resolveGem(data, name)
	local lq, best, bestKey = name:lower(), nil, nil
	for _, gem in pairs(data.gems or {}) do
		if gem.grantedEffect and ((gem.name or ""):lower() == lq or (gem.variantId or ""):lower() == lq or (gem.grantedEffectId or ""):lower() == lq) then
			local key = ((gem.Tier or 0) > 0 and 0 or 1) * 100 + (gem.grantedEffect.hideFromSideBar and 10 or 0) + (gem.grantedEffect.fromItem and 1 or 0)
			if not best or key < bestKey then best, bestKey = gem, key end
		end
	end
	if best then return best, best.grantedEffect end
	for sid, eff in pairs(data.skills or {}) do
		if (eff.name or ""):lower() == lq or sid:lower() == lq then
			return { name = eff.name, grantedEffectId = sid, grantedEffect = eff, additionalGrantedEffects = {} }, eff
		end
	end
end
local function supportsEffect(supEff, actGem, actEff, actor)
	return calcLib.canGrantedEffectSupportActiveSkill(supEff, {
		activeEffect = { grantedEffect = actEff, gemData = actGem }, actor = actor,
		skillTypes = actEff.skillTypes, minionSkillTypes = actEff.minionSkillTypes,
	})
end
return function(activeName, attachedName, groupActivesStr)
	local build = POBMCP.util.build()
	local data, actor = build.data, POBMCP.util.env().player
	local actGem, actEff = resolveGem(data, activeName)
	local attGem, attEff = resolveGem(data, attachedName)
	if not actEff then return "MISSING_ACTIVE:" .. activeName end
	if not attEff then return "MISSING_ATTACHED:" .. attachedName end
	local isMeta = actEff.skillTypes and actEff.skillTypes[SkillType.Meta] == true
	if not attEff.support then
		if isMeta then
			for _, addEff in ipairs(actGem.additionalGrantedEffects or {}) do
				if addEff.support and supportsEffect(addEff, attGem, attEff, actor) then return "OK_META_ACTIVE" end
			end
			return "FAIL_META_ACTIVE"
		end
		return "FAIL_NOT_SUPPORT_ON_NON_META"
	end
	if supportsEffect(attEff, actGem, actEff, actor) then return "OK_DIRECT" end
	for _, addEff in ipairs(actGem.additionalGrantedEffects or {}) do
		if not addEff.support and supportsEffect(attEff, actGem, addEff, actor) then return "OK_ADDITIONAL_ACTIVE" end
	end
	if isMeta and groupActivesStr and groupActivesStr ~= "" then
		for sname in groupActivesStr:gmatch("[^|]+") do
			local gGem, gEff = resolveGem(data, sname)
			if gEff and not gEff.support and supportsEffect(attEff, gGem, gEff, actor) then return "OK_META_VIA_SOCKETED:" .. sname end
		end
	end
	return "FAIL_INCOMPATIBLE"
end
"""


def _mech(engine, skill: str) -> dict:
    raw = engine.call("skill_inspect", skill=skill, includeLevelCurve=False)
    return classify_skill_mechanics(raw)


def _check_compat(checker, active: str, attached: str, group_items: str = "") -> str:
    res = checker(active.encode(), attached.encode(), group_items.encode())
    return res.decode() if isinstance(res, bytes) else str(res)


def test_ground_truth_producers_and_legal_supports(engine):
    sb = _mech(engine, "Sandblast")
    assert {"sand_disk", "glory"} <= set(sb["produces"])
    assert "glory" in sb["consumes"]
    assert not ((_STANCES | {"bleed"}) & set(sb["produces"]))
    assert not ({"sand_stance", "bleed"} & set(sb["consumes"]))

    gp = _mech(engine, "Gladiator's Prowess")
    assert {"blood_stance", "sand_stance", "ready_stance", "sand_disk", "heavy_stun", "bleed"} <= set(gp["produces"])
    assert {"frenzy_charge", "parried", "primed_stun"} <= set(gp["consumes"])
    assert "primed_stun" not in gp["produces"] and "heavy_stun" not in gp["consumes"]

    ss = _mech(engine, "Sand Scour")
    assert {"blind", "sand_stance", "ready_stance", "sand_disk", "heavy_stun"} <= set(ss["produces"])
    assert {"frenzy_charge", "primed_stun"} <= set(ss["consumes"])
    assert not ({"blood_stance", "primed_stun"} & set(ss["produces"]))
    assert "heavy_stun" not in ss["consumes"]

    bb = _mech(engine, "Bloodied Blade")
    assert {"blood_stance", "ready_stance", "bleed"} <= set(bb["produces"])
    assert {"frenzy_charge", "parried"} <= set(bb["consumes"])
    assert not ({"sand_stance", "parried"} & set(bb["produces"]))

    for stance_consumer in ("Perforate", "Sword Slash"):
        m = _mech(engine, stance_consumer)
        assert {"sand_disk", "bleed"} <= set(m["produces"]), stance_consumer
        assert not (_STANCES & set(m["produces"])), stance_consumer
        assert _STANCES <= set(m["consumes"]), stance_consumer
    perf = _mech(engine, "Perforate")
    assert "combo" not in perf["produces"] and "combo" not in perf["consumes"]

    eroding = _mech(engine, "Eroding Sands")
    assert "armour_break" in eroding["produces"] and "sand_disk" in eroding["consumes"]
    assert not ({"sand_stance", "sand_disk"} & set(eroding["produces"]))

    bpin = _mech(engine, "Breaking Pin")
    assert "armour_break" in bpin["produces"] and "pin" in bpin["consumes"]
    assert "pin" not in bpin["produces"]
    assert "armour" in (bpin["enablerReason"] or "").lower()

    sparry = _mech(engine, "Shattering Parry")
    assert "armour_break" in sparry["produces"] and "parried" in sparry["consumes"]
    assert "parried" not in sparry["produces"]

    for scaler in ("Armour Demolisher II", "Uruk's Smelting"):
        m = _mech(engine, scaler)
        assert "armour_break" in m["scalesWith"], scaler
        assert "armour_break" not in m["produces"], scaler
        assert m["role"] == "support_enabler", scaler
    assert "companion_ally" not in _mech(engine, "Uruk's Smelting")["consumes"]

    ew = _mech(engine, "Exploit Weakness")
    assert ew["consumes"] == ["armour_break"]
    assert "armour_break" not in ew["produces"]
    assert "stun" not in (ew["enablerReason"] or "").lower()

    bp = _mech(engine, "Blinding Potency")
    assert "blind" in bp["scalesWith"] and bp["role"] == "support_enabler"
    assert "blind" not in bp["produces"] and "blind" not in bp["consumes"]

    bs = _mech(engine, "Blindside")
    assert "blind" in bs["consumes"] and "blind" not in bs["produces"]
    assert "blind" in _mech(engine, "Surprise Attack")["produces"]
    assert "blind" in _mech(engine, "Flash Grenade")["produces"]
    sad = _mech(engine, "Sand and Death")
    assert "blind" in sad["consumes"] and "blind" not in sad["produces"]

    for banner in ("War Banner", "Dread Banner", "Defiance Banner"):
        bm = _mech(engine, banner)
        assert "glory" in bm["produces"] and "glory" in bm["consumes"]
        assert "valour" not in bm["produces"] and "valour" not in bm["consumes"]
    hb = _mech(engine, "Honourbound Blade")
    assert "valour" in hb["produces"] and "valour" in hb["consumes"]

    assert "shock" in _mech(engine, "Charged Slash")["produces"]
    gc = _mech(engine, "Glacial Cascade")
    assert "freeze" not in gc["produces"] and "freeze" in gc["consumes"]

    parry = _mech(engine, "Parry")
    assert "parried" in parry["produces"] and "heavy_stun" not in parry["produces"]

    berserk = _mech(engine, "Berserk")
    assert "rage" not in berserk["produces"] and "rage" in berserk["consumes"] and "rage" in berserk["scalesWith"]
    brage = _mech(engine, "Blood Rage")
    assert "rage" in brage["consumes"] and "frenzy_charge" in brage["produces"]

    cp2 = _mech(engine, "Charge Profusion II")
    assert "frenzy_charge" not in cp2["produces"]
    assert {"generates_charges", "frenzy_charge", "power_charge", "endurance_charge"} <= set(cp2["scalesWith"])

    for bleed_cons in ("Bloodthirst", "Open Wound II", "Haemocrystals", "Blood Hunt", "Herald of Blood"):
        m = _mech(engine, bleed_cons)
        assert "bleed" in m["consumes"] and "bleed" not in m["produces"], bleed_cons

    assert "fissure" not in _mech(engine, "Shield Wall")["produces"]

    expected_roles = {
        "Summon Squire": "companion_minion",
        "Blasphemy": "aura_buff",
        "Ancestral Warrior Totem": "totem",
        "Mortar Cannon": "totem",
        "Hand of Chayula": "curse_mark",
        "Pounce": "curse_mark",
        "Ferocious Roar": "warcry",
        "Cast on Elemental Ailment": "trigger",
    }
    for skill_name, expected_role in expected_roles.items():
        assert _mech(engine, skill_name)["role"] == expected_role, skill_name
    coea = _mech(engine, "Cast on Elemental Ailment")
    assert {"freeze", "shock", "ignite"} <= set(coea["consumes"])
    assert not ({"freeze", "shock", "ignite"} & set(coea["produces"]))

    ac = _mech(engine, "Ancestral Crescendo")
    assert "ancestrally boosts" in (ac["enablerReason"] or "").lower()
    assert "valour" not in (_mech(engine, "War Banner")["enablerReason"] or "").lower()

    checker = lua_exec(engine, _LUA_COMPAT_SCRIPT)
    for bad_active, bad_sup in (
        ("Berserk", "Bloodthirst"),
        ("Summon Squire", "Open Wound II"),
        ("Shield Wall", "Branching Fissures I"),
        ("Sunder", "Exploit Weakness"),
        ("Kelari's Malediction", "Commandment"),
    ):
        verdict = _check_compat(checker, bad_active, bad_sup)
        assert not verdict.startswith("OK_"), f"Expected illegal pair {bad_active}<-{bad_sup}, got {verdict}"

    failures: list[str] = []
    checked = 0
    for package in (*MARTIAL_PACKAGES, *CASTER_PACKAGES, *CROSS_TAG_PACKAGES):
        pid = package["id"]
        for section in ("parallelEnablers", "spiritStack"):
            for row in package[section]:
                act = row["skill"]
                attached = list(row.get("supports") or ())
                if len(attached) > 5:
                    failures.append(f"{pid}.{section}: {act} exceeds 5 sockets ({len(attached)})")
                joined = "|".join(attached)
                for item in attached:
                    checked += 1
                    verdict = _check_compat(checker, act, item, joined)
                    if not verdict.startswith("OK_"):
                        failures.append(f"{pid}.{section}: {act} <- {item} => {verdict}")
        for row in package["protectedSupports"]:
            checked += 1
            verdict = _check_compat(checker, row["onSkill"], row["support"])
            if not verdict.startswith("OK_"):
                failures.append(f"{pid}.protectedSupports: {row['onSkill']} <- {row['support']} => {verdict}")

    assert checked >= 80, f"Unexpectedly few curated pairings checked: {checked}"
    assert failures == [], "Illegal curated pairings found:\n" + "\n".join(failures)
