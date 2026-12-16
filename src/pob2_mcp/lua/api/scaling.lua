local function priorities(skill, groups)
	local effect = skill.activeEffect
	local flags = effect.statSet.skillFlags
	local gem = effect.srcInstance and effect.srcInstance.gemData
	local tags = gem and gem.tags or {}
	local ranked, seen = {}, {}
	local function prefer(...)
		for _, group in ipairs({ ... }) do
			if groups[group] and not seen[group] then
				table.insert(ranked, groups[group])
				seen[group] = true
			end
		end
	end
	local function level(family)
		local group = "GlobalIncrease" .. family .. "SkillGemLevel"
		prefer(group .. "Weapon", group)
	end
	if skill.minion or tags.minion then
		level("MinionSpell")
		prefer("MinionDamage", "AlliesInPresenceAllDamage", "MinionAttackSpeedAndCastSpeed",
			"AlliesInPresenceIncreasedAttackSpeed", "AlliesInPresenceIncreasedCastSpeed",
			"MinionCriticalStrikeChanceIncrease", "MinionCriticalStrikeMultiplier", "MinionReservationEfficiency")
		return ranked
	end
	local attack, spell = flags.attack or tags.attack, flags.spell or tags.spell
	local dot = flags.dot or tags.damage_over_time
	if flags.melee or tags.melee then level("Melee") end
	for _, family in ipairs({ "Lightning", "Cold", "Fire", "Chaos", "Physical" }) do
		local key = family:lower()
		if tags[key] or flags[key] then
			if spell then level(family .. "Spell") end
			if dot then prefer(family .. "DamageOverTimeMultiplier") end
			if attack then
				prefer("Local" .. family .. "Damage", family .. "Damage")
				if key ~= "physical" and key ~= "chaos" then prefer("IncreasedWeaponElementalDamagePercent") end
			end
			if key == "chaos" then prefer("IncreasedChaosDamage") end
			prefer(family .. "DamageWeaponPrefix", family .. "DamagePercentage")
			if flags.hit then prefer("DamageGainedAs" .. family, family .. "ResistancePenetration") end
		end
	end
	if flags.projectile or tags.projectile then
		level("Projectile")
		prefer("ProjectileDamage")
	end
	if spell then
		level("Spell")
		prefer("WandMoreSpellDamage", "StaffMoreSpellDamage", "FocusMoreSpellDamage",
			"WeaponSpellDamage", "SpellDamage", "WandMoreSpellDamageManaHybrid", "ManaRegeneration")
		if flags.hit then prefer("IncreasedCastSpeed", "SpellCriticalStrikeChance", "SpellCriticalStrikeMultiplier") end
	end
	if attack then
		prefer("LocalPhysicalDamagePercent", "LocalPhysicalDamage", "PhysicalDamage", "AttackDamage",
			"LocalIncreasedAttackSpeed", "IncreasedAttackSpeed", "LocalBaseCriticalStrikeChance",
			"LocalCriticalStrikeChance", "LocalCriticalStrikeMultiplier")
	end
	if flags.hit then prefer("CriticalStrikeChance", "CriticalStrikeMultiplier") end
	return ranked
end

return function(skill, groups, remaining)
	local ranked = priorities(skill, groups)
	local result = {}
	for j, second in ipairs(ranked) do
		for i = 1, j - 1 do
			local first = ranked[i]
			if first.kind ~= second.kind or remaining[first.kind] >= 2 then
				table.insert(result, { first, second })
			end
		end
	end
	return result
end
