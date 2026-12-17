local function priorities(skill, groups)
	local effect = skill.activeEffect
	local statSet = effect.statSet
	local flags = statSet.skillFlags or {}
	local gem = effect.srcInstance and effect.srcInstance.gemData
	local tags = gem and gem.tags or {}
	local emptyBase = not statSet.baseFlags or not next(statSet.baseFlags)
	local st = skill.skillTypes or (effect.grantedEffect and effect.grantedEffect.skillTypes) or {}
	local function hasType(name)
		return emptyBase and SkillType and SkillType[name] and st[SkillType[name]] or false
	end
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
	if skill.minion or tags.minion or hasType("Minion") or hasType("CreatesMinion") then
		level("MinionSpell")
		prefer("LocalIncreasedSpiritPercent", "LocalIncreasedSpiritAndMana", "BaseSpirit",
			"MinionDamage", "AlliesInPresenceAllDamage", "AlliesInPresenceAddedPhysicalDamage",
			"MinionAttackSpeedAndCastSpeed", "AlliesInPresenceIncreasedAttackSpeed",
			"AlliesInPresenceIncreasedCastSpeed", "MinionCriticalStrikeChanceIncrease",
			"MinionCriticalStrikeMultiplier", "AlliesInPresenceCriticalStrikeChance",
			"AlliesInPresenceCriticalStrikeMultiplier", "MinionReservationEfficiency")
		return ranked
	end
	local attack = flags.attack or tags.attack or hasType("Attack")
	local spell = flags.spell or tags.spell or hasType("Spell")
	local melee = flags.melee or tags.melee or hasType("Melee")
	local projectile = flags.projectile or tags.projectile or hasType("Projectile")
	local area = flags.area or tags.area or hasType("Area") or hasType("AreaSpell")
	local hit = flags.hit or hasType("Hit") or hasType("Damage")
	local dot = flags.dot or tags.damage_over_time or hasType("DamageOverTime")
	local trap = tags.trap or hasType("ThrowsTrap")
	if melee then level("Melee") end
	if trap then
		level("Trap")
		prefer("TrapCooldownRecoveryWeapon", "TrapGlobalLimit")
	end
	for _, family in ipairs({ "Lightning", "Cold", "Fire", "Chaos", "Physical" }) do
		local key = family:lower()
		if tags[key] or flags[key] or hasType(family) then
			if spell then level(family .. "Spell") end
			if dot then prefer(family .. "DamageOverTimeMultiplier") end
			if attack then
				prefer("Local" .. family .. "Damage", family .. "Damage")
				if key ~= "physical" and key ~= "chaos" then prefer("IncreasedWeaponElementalDamagePercent") end
			end
			if key == "chaos" then prefer("IncreasedChaosDamage") end
			prefer(family .. "DamageWeaponPrefix", family .. "DamagePercentage")
			if hit then prefer("DamageGainedAs" .. family, family .. "ResistancePenetration") end
		end
	end
	if projectile then
		level("Projectile")
		prefer("ProjectileDamage")
	end
	if spell then
		level("Spell")
		prefer("WandMoreSpellDamage", "StaffMoreSpellDamage", "FocusMoreSpellDamage",
			"WeaponSpellDamage", "SpellDamage", "WandMoreSpellDamageManaHybrid", "ManaRegeneration")
		if hit then prefer("IncreasedCastSpeed", "SpellCriticalStrikeChance", "SpellCriticalStrikeMultiplier") end
	end
	if attack then
		prefer("LocalPhysicalDamagePercent", "LocalPhysicalDamage", "PhysicalDamage", "AttackDamage",
			"LocalIncreasedAttackSpeed", "IncreasedAttackSpeed", "LocalBaseCriticalStrikeChance",
			"LocalCriticalStrikeChance", "LocalCriticalStrikeMultiplier")
	end
	if hit then prefer("CriticalStrikeChance", "CriticalStrikeMultiplier") end
	if attack then
		prefer("LocalIncreasedPhysicalDamagePercentAndAccuracyRating",
			"AttackCriticalStrikeChance", "AttackCriticalStrikeMultiplier",
			"LocalAccuracyRating", "IncreasedAccuracy", "AccuracyAttackSpeedHybrid", "AccuracyCritChanceHybrid")
	end
	local bleed = flags.bleed or tags.bleed
	local poison = flags.poison or tags.poison
	local ignite = flags.ignite or tags.ignite
	if bleed then prefer("BleedDotMultiplier", "ChanceToBleed", "AggravateBleedOnAttackHitChance", "BleedDuration", "PhysicalDamageOverTimeMultiplier") end
	if poison then prefer("PoisonEffect", "PoisonDuration", "PoisonDurationChaosDamage", "ChaosDamageOverTimeMultiplier") end
	if ignite then prefer("IgniteEffect", "IgniteChanceIncrease", "FireDamageOverTimeMultiplier") end
	if bleed or poison or ignite or dot or tags.ailment or (attack and (tags.physical or hasType("Physical"))) then
		prefer("DamagingAilmentEffect", "DamagingAilmentDuration", "AilmentEffect", "FasterAilmentDamage")
	end
	if area then
		if attack then prefer("IncreasedAttackAreaOfEffect") end
		if spell then prefer("SpellAreaOfEffectPercent") end
		prefer("AreaOfEffect")
	end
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
