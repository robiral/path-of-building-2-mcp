local allowed = {}
for key in ([[
conditionMoving conditionStationary conditionFullLife conditionLowLife conditionFullMana conditionLowMana
conditionEnemyFullLife conditionEnemyLowLife conditionEnemyMoving conditionEnemyFrozen conditionEnemyBleeding
conditionEnemyShocked conditionShockEffect conditionEnemyChilled conditionEnemyChilledEffect conditionEnemyIgnited
conditionEnemyPoisoned conditionEnemyFireExposure conditionEnemyColdExposure conditionEnemyLightningExposure
conditionEnemyCursed conditionEnemyArmourBroken conditionEnemyStunned conditionEnemyHeavyStunned
conditionEnemyIntimidated conditionEnemyUnnerved conditionEnemyDazed conditionEnemyBlinded
usePowerCharges useFrenzyCharges useEnduranceCharges overridePowerCharges overrideFrenzyCharges overrideEnduranceCharges
buffOnslaught buffArcaneSurge buffAdrenaline buffUnholyMight multiplierRage multiplierTailwind
conditionLeeching conditionHitRecently conditionCritRecently conditionKilledRecently conditionUsingFlask
enemyDistance enemyLevel enemyFireResist enemyColdResist enemyLightningResist enemyChaosResist
multiplierNearbyAlly companionInPresence TotalCompanionLife summonCompanionEnableBuffs summonCompanionEnableCurses
conditionEnemyHasOpenWeakness conditionOpenWeaknessEnemyPresence parryActive conditionParriedRecently
conditionUsingCharm conditionGainedFrenzyChargeRecently windDancerStacks
conditionEnemyPinned conditionEnemyImmobilised conditionEnemyElectrocuted conditionPinnedEnemyRecently conditionReloadedRecently
bannerPlanted bannerValour conditionHaveTotem TotemsSummoned conditionSummonedTotemRecently
multiplierBoltsReloadedPer6Seconds multiplierBoltsReloadedPer8Seconds multiplierDifferentAmmoFired multiplierDifferentGrenadeFired
purpleFlameStacks multiplierCombo conditionGainedPowerChargeRecently conditionEmpowered monsterPower reservedNightguard Unbound
conditionUnravelling conditionEnemyCriticalWeakness enemyCriticalWeaknessStacks multiplierPoisonOnEnemy
conditionShapeshifted conditionShapeshiftToAnimal conditionShapeshiftToHuman conditionSprinting
conditionUsingLifeFlask conditionUsingManaFlask conditionCastMarkRecently multiplierEnemyAffectedByGraspingVines
conditionUsedSkillFromReadyStanceRecently changedStance conditionBleedAggravated multiplierWitheredStackCount
conditionImpaledRecently multiplierImpalesOnEnemy
]]):gmatch("%S+") do
	allowed[key] = true
end

local maintained = {
	["Arctic Armour"] = true, ["Alchemist's Boon"] = true, ["Overwhelming Presence"] = true,
	Archmage = true, Transience = true, Discipline = true, Impurity = true, Warmth = true,
	["Purity of Fire"] = true, ["Purity of Ice"] = true, ["Purity of Lightning"] = true,
	["Wind Dancer"] = true, ["Sorcery Ward"] = true,
}

local incompatible = {
	{"conditionMoving", "conditionStationary"}, {"conditionFullLife", "conditionLowLife"},
	{"conditionFullMana", "conditionLowMana"}, {"conditionEnemyFullLife", "conditionEnemyLowLife"},
	{"conditionEnemyMoving", "conditionEnemyFrozen"}, {"conditionEnemyMoving", "conditionEnemyHeavyStunned"},
}

local function listValues(spec)
	if spec.type ~= "list" or not spec.list then return nil end
	local vals = {}
	for _, item in ipairs(spec.list) do
		if item.val ~= nil then table.insert(vals, item.val) end
	end
	return vals
end

local function isValidListValue(spec, value)
	if type(value) ~= "string" then return false end
	for _, item in ipairs(spec.list or {}) do
		if item.val == value then return true end
	end
	return false
end

return {
	allowed = allowed, maintained = maintained, incompatible = incompatible,
	listValues = listValues, isValidListValue = isValidListValue,
}
