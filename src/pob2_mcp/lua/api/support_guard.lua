local U = POBMCP.util
local gemCompat = POBMCP.gemCompat or dofile(POBMCP_API_DIR .. "/gem_compat.lua")
local M = {}

local CONSTANT_TRAPS = {
	["consume_%_of_maximum_life_flask_charges_on_skill_use"] = "Consumes Life Flask charges on skill use (unmodeled sustain cost)",
	["consume_%_of_maximum_mana_flask_charges_on_skill_use"] = "Consumes Mana Flask charges on skill use (unmodeled sustain cost)",
	["sacrifice_%_life_on_skill_use"] = "Sacrifices Life on skill use (unmodeled sustain cost)",
	["support_rageforged_consumes_X_rage_to_enrage_skill_use"] = "Consumes Rage on skill use (unmodeled Rage sustain)",
	["support_hourglass_display_cooldown_time_ms"] = "Imposes a long cooldown lockout on supported skill",
}

local QOL_STATS = {
	["final_strike_is_ancestrally_boosted"] = "ancestral_clear",
	["support_ancestral_call_strike_is_ancestral_boosted"] = "ancestral_clear",
	["projectiles_fork"] = "projectiles",
	["always_pierce"] = "projectiles",
	["projectiles_nova"] = "projectiles",
	["projectile_randomly_fork_chain_or_pierce"] = "projectiles",
	["minion_melee_splash"] = "splash_shockwave",
}

local QOL_CONSTANTS = {
	["ancestral_call_spirit_strike_interval_ms"] = "ancestral_clear",
	["ancestral_advantage_ancestrally_boost_next_X_attacks_on_consuming_parried"] = "ancestral_clear",
	["support_infernal_ancestors_spells_have_ancestral_boost_when_cast_interval_ms"] = "ancestral_clear",
	["support_ancestral_slam_big_hit_max_count"] = "ancestral_clear",
	["number_of_additional_projectiles"] = "projectiles",
	["number_of_chains"] = "projectiles",
	["base_chance_to_pierce_%"] = "projectiles",
	["projectile_chance_to_chain_1_extra_time_from_terrain_%"] = "projectiles",
	["spell_skill_%_chance_to_fire_8_additional_projectiles_in_nova"] = "projectiles",
	["skill_additional_projectiles_per_seal_broken"] = "projectiles",
	["base_skill_area_of_effect_+%"] = "aoe_coverage",
	["support_spell_cascade_number_of_cascades_per_side"] = "aoe_coverage",
	["curse_area_of_effect_+%"] = "aoe_coverage",
	["skill_area_of_effect_+%_per_broken_seal"] = "aoe_coverage",
	["support_impact_shockwave_base_non_slam_aftershock_on_heavy_stun_radius"] = "splash_shockwave",
	["slam_aftershock_chance_%"] = "splash_shockwave",
	["support_ignite_proliferation_radius"] = "splash_shockwave",
	["shock_nearby_enemy_base_area_of_effect_radius"] = "splash_shockwave",
}

local DAMAGE_FLAGS = {
	{ flag = ModFlag.Melee, label = "Melee", skillType = SkillType and SkillType.Melee, baseFlag = "melee" },
	{ flag = ModFlag.Area, label = "Area", skillType = SkillType and SkillType.Area, baseFlag = "area" },
	{ flag = ModFlag.Projectile, label = "Projectile", skillType = SkillType and SkillType.Projectile, baseFlag = "projectile" },
	{ flag = ModFlag.Spell, label = "Spell", skillType = SkillType and SkillType.Spell, baseFlag = "spell" },
}
local DAMAGE_MASK = bit.bor(ModFlag.Melee, ModFlag.Area, ModFlag.Projectile, ModFlag.Spell)

local TRIGGERED_SUBSKILL_TRAPS = {
	TriggeredArmourImplosionPlayer = true,
	TriggeredArmourExplosionPlayer = true,
	TriggeredSupportDismemberPlayer = true,
	TriggeredDeadlyResolvePlayer = true,
	TriggeredLivingLightningAttackPlayer = true,
	TriggeredLivingLightningAttackPlayerTwo = true,
}

local PURE_SPEED_STATS = {
	["attack_speed_+%"] = true,
	["base_cast_speed_+%"] = true,
}

local function triggeredSubskillTrap(support)
	local addId = support and support.additionalGrantedEffectId1
	if not (addId and TRIGGERED_SUBSKILL_TRAPS[addId]) then return nil end
	local build = U.build()
	local addSkill = build and build.data and build.data.skills and build.data.skills[addId]
	local st = addSkill and addSkill.skillTypes
	if st and (st[SkillType.SkillGrantedBySupport] or st[SkillType.Triggered]) then
		return "Grants triggered sub-skill (" .. (addSkill.name or addId) .. ") that pads FullDPS or zeroes combat_report"
	end
	return nil
end

local function isCooldownTrap(active)
	local age = active and active.grantedEffect
	local st = age and age.skillTypes
	if not (st and (st[SkillType.ThrowsTrap] or st[SkillType.TriggeredByTrap])) then return false end
	local cd = age.levels and age.levels[1] and age.levels[1].cooldown or 0
	return type(cd) == "number" and cd > 0
end

local function isPureSpeedSupport(effect, set)
	local consts = set and set.constantStats
	if not (consts and #consts > 0) then return false end
	if #(set.stats or {}) > 0 or #(set.baseMods or {}) > 0 or #(effect.baseMods or {}) > 0 then return false end
	for _, entry in ipairs(consts) do
		if not PURE_SPEED_STATS[entry[1]] or (type(entry[2]) == "number" and entry[2] <= 0) then return false end
	end
	return true
end

local function isUnmappedElementalConfluence(effect, set)
	if effect.id ~= "SupportElementalArmamentPlayerThree" then return false end
	local build = U.build()
	local globalMap = build and build.data and build.data.skillStatMap
	local key = "support_attack_skills_elemental_damage_+%_final"
	local mapped = (set and set.statMap and rawget(set.statMap, key) ~= nil) or (globalMap and globalMap[key] ~= nil)
	return not mapped
end

local function hasElementalPenetration(set)
	for _, stat in ipairs(set and set.constantStats or {}) do
		if stat[1] == "base_penetrate_elemental_resistances_%" and type(stat[2]) == "number" and stat[2] > 0 then
			return true
		end
	end
	return false
end

local function hasElementalTag(active)
	local tags = active and active.tags or {}
	return tags.fire or tags.cold or tags.lightning or tags.elemental
end

local function hasAddSkillType(effect, target)
	local add = target and effect.addSkillTypes
	if not add then return false end
	if add[target] == true then return true end
	for _, skillType in pairs(add) do
		if skillType == target then return true end
	end
	return false
end

local function dealsNoDamage(set)
	for _, key in ipairs(set and set.stats or {}) do
		if key == "base_deal_no_damage" then return true end
	end
	for _, stat in ipairs(set and set.constantStats or {}) do
		if stat[1] == "base_deal_no_damage" then return true end
	end
	return false
end

local function missingDamageFlags(active, mask)
	if mask == 0 then return 0 end
	local effect = active and active.grantedEffect
	local first = effect and effect.statSets and effect.statSets[1]
	if not first or next(first.baseFlags or {}) ~= nil then return 0 end
	local skillTypes, present, hasPopulated = {}, {}, false
	for _, eff in ipairs(gemCompat.activeEffects(active)) do
		for st, enabled in pairs(eff.skillTypes or {}) do
			if enabled then skillTypes[st] = true end
		end
		for _, set in ipairs(eff.statSets or {}) do
			if not dealsNoDamage(set) and next(set.baseFlags or {}) ~= nil then
				hasPopulated = true
				for flagName, enabled in pairs(set.baseFlags) do
					if enabled then present[flagName] = true end
				end
			end
		end
	end
	if not hasPopulated then return mask end
	local missing = 0
	for _, item in ipairs(DAMAGE_FLAGS) do
		if bit.band(mask, item.flag) ~= 0 and item.skillType and skillTypes[item.skillType] and not present[item.baseFlag] then
			missing = bit.bor(missing, item.flag)
		end
	end
	return missing
end

local function collectModFlags(entry, mask)
	if type(entry) ~= "table" then return mask end
	if type(entry.name) == "string" then
		if entry.name:find("Damage", 1, true) and type(entry.flags) == "number" then
			mask = bit.bor(mask, bit.band(entry.flags, DAMAGE_MASK))
		end
		return mask
	end
	for _, sub in ipairs(entry) do
		mask = collectModFlags(sub, mask)
	end
	return mask
end

local function damageFlagMask(effect, set)
	local mask = 0
	for _, entry in ipairs(effect.baseMods or {}) do
		mask = collectModFlags(entry, mask)
	end
	if not set then return mask end
	for _, entry in ipairs(set.baseMods or {}) do
		mask = collectModFlags(entry, mask)
	end
	local values = {}
	for _, stat in ipairs(set.constantStats or {}) do
		values[stat[1]] = stat[2]
	end
	if type(set.statMap) == "table" then
		for key, entry in pairs(set.statMap) do
			if key ~= "_grantedEffect" and (type(values[key]) ~= "number" or values[key] > 0) then
				mask = collectModFlags(entry, mask)
			end
		end
	end
	local build = U.build()
	local globalMap = build and build.data and build.data.skillStatMap
	if globalMap then
		for key, value in pairs(values) do
			if type(value) == "number" and value > 0 and not rawget(set.statMap or {}, key) then
				mask = collectModFlags(globalMap[key], mask)
			end
		end
	end
	return mask
end

local function formatFlags(mask)
	local labels = {}
	for _, item in ipairs(DAMAGE_FLAGS) do
		if bit.band(mask, item.flag) ~= 0 then
			table.insert(labels, item.label)
		end
	end
	return table.concat(labels, "/")
end

local function checkTrap(active, support)
	local effect = support and support.grantedEffect
	if not effect then return nil end
	local set = effect.statSets and effect.statSets[1]
	for _, stat in ipairs(set and set.constantStats or {}) do
		local reason = CONSTANT_TRAPS[stat[1]]
		if reason and (type(stat[2]) ~= "number" or stat[2] > 0) then
			return reason
		end
	end
	if hasAddSkillType(effect, SkillType and SkillType.ConsumesRage) then
		return "Consumes Rage on skill use (unmodeled Rage sustain)"
	end
	local level = effect.levels and effect.levels[1]
	if level and type(level.cooldown) == "number" and level.cooldown >= 5 then
		return "Imposes a long cooldown lockout on supported skill"
	end
	local triggered = triggeredSubskillTrap(support)
	if triggered then return triggered end
	if isUnmappedElementalConfluence(effect, set) then
		return "Unmapped Elemental Confluence damage stats in PoB2 v0.26.0 (disables elemental ailments with +0% modeled damage)"
	end
	if isCooldownTrap(active) and isPureSpeedSupport(effect, set) then
		return "Pure attack/cast speed support does not reduce trap cooldown and inflates cooldown-blind trap DPS"
	end
	if hasElementalPenetration(set) and not hasElementalTag(active) then
		return "Elemental Penetration has no effect on non-elemental skill " .. (active and active.name or "active skill") .. " without elemental conversion"
	end
	local mask = damageFlagMask(effect, set)
	if mask ~= 0 then
		local missing = missingDamageFlags(active, mask)
		if missing ~= 0 then
			return "Requires ModFlag." .. formatFlags(missing) .. " damage flag missing on empty-baseFlags skill " .. active.name
		end
	end
	return nil
end

function M.trapReason(active, support)
	return checkTrap(active, support)
end

function M.qolTag(support)
	local effect = support and support.grantedEffect
	local set = effect and effect.statSets and effect.statSets[1]
	if not set then return nil end
	for _, stat in ipairs(set.stats or {}) do
		local tag = QOL_STATS[stat]
		if tag then return tag end
	end
	for _, stat in ipairs(set.constantStats or {}) do
		local tag = QOL_CONSTANTS[stat[1]]
		if tag and (type(stat[2]) ~= "number" or stat[2] > 0) then
			return tag
		end
	end
	return nil
end

return M
