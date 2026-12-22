local pools = {"Mana", "Life", "EnergyShield", "Rage", "Ward"}

local function native(output)
	local values = {}
	for key in ([[
FullDPS SkillDPS FullDotDPS CombinedDPS AverageDamage TotalDPS TotalDotDPS TotalDot TotalDotInstance IgniteDPS
Life EnergyShield FireResist ColdResist LightningResist ChaosResist Armour Evasion PhysicalDamageReduction
BlockChance SpellBlockChance PhysicalMaximumHitTaken FireMaximumHitTaken ColdMaximumHitTaken
LightningMaximumHitTaken ChaosMaximumHitTaken SpiritReserved SpiritUnreserved ManaUnreserved ManaCostPayablePool SoulCost
Str Dex Int ReqStr ReqDex ReqInt Speed Cooldown Duration
CritChance CritMultiplier BleedDPS TotalBleedDPS MovementSpeedMod MovementSpeedWhileUsingSkill
AreaOfEffectRadius AreaOfEffectMod ChainMax ProjectileCount
EvadeChance SpellEvadeChance EnergyShieldRecharge LifeRegen ManaRegen EnergyShieldRegen
]]):gmatch("%S+") do
		values[key] = output[key]
	end
	for _, pool in ipairs(pools) do
		local key = pool == "EnergyShield" and "ES" or pool
		for _, stat in ipairs({ key .. "Cost", key .. "PerSecondCost", pool .. "RegenRecovery", "Net" .. pool .. "Regen" }) do
			values[stat] = output[stat]
		end
	end
	if output.Minion then values.Minion = native(output.Minion) end
	return values
end

local function sustained(value)
	-- WHY: Compare paced totals at the same precision as the Lua JSON boundary.
	return tonumber(string.format("%.14g", value))
end

return native, pools, sustained
