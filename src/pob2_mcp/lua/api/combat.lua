local U = POBMCP.util
local skills = dofile(POBMCP_API_DIR .. "/combat_skills.lua")
local M = {}
local enemies = { mapping = "None", boss = "Boss", pinnacle = "Pinnacle" }
local allowed, options = {}, {}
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
multiplierCombo companionInPresence conditionUsedSkillFromReadyStanceRecently changedStance parryActive
bannerPlanted bannerValour conditionBleedAggravated multiplierWitheredStackCount conditionEnemyPinned
conditionPinnedEnemyRecently conditionEnemyImmobilised conditionEnemyElectrocuted conditionImpaledRecently
multiplierImpalesOnEnemy conditionOpenWeaknessEnemyPresence
multiplierNearbyAlly TotalCompanionLife summonCompanionEnableBuffs summonCompanionEnableCurses
conditionEnemyHasOpenWeakness conditionParriedRecently
conditionUsingCharm conditionGainedFrenzyChargeRecently windDancerStacks
]]):gmatch("%S+") do
	allowed[key] = true
end

for _, spec in ipairs(require("Modules.ConfigOptions")) do
	if allowed[spec.var] and (spec.apply or spec.var == "enemyLevel") then
		options[spec.var] = spec
	end
end

function M.combat_options(args)
	local rows = {}
	for _, key in ipairs(U.sortedKeys(options)) do
		local spec = options[key]
		if U.matches(key .. " " .. spec.label, args.query) then
			table.insert(rows, { var = key, label = U.clean(spec.label), type = spec.type,
				requires = spec.ifOption, current = U.build().configTab.input[key] })
		end
	end
	return { options = rows, enemies = U.sortedKeys(enemies) }
end

local function validate(config)
	if type(config) ~= "table" then U.fail("Expected a combat config object.") end
	for key, value in pairs(config) do
		local spec = options[key]
		if not spec then U.fail("Unsupported combat option '%s'.", tostring(key)) end
		if spec.type == "check" then
			if type(value) ~= "boolean" then U.fail("%s requires a boolean.", key) end
		elseif type(value) ~= "number" or math.abs(value) > 999999 or value ~= value
			or spec.type ~= "float" and value % 1 ~= 0
			or value < 0 and spec.type ~= "integer" and spec.type ~= "countAllowZero"
			or key == "enemyLevel" and (value < 1 or value > U.build().data.misc.MaxEnemyLevel) then
			U.fail("Invalid %s value for %s.", spec.type, key)
		end
		if spec.ifOption and value and value ~= 0 and not config[spec.ifOption] then
			U.fail("%s requires %s.", key, spec.ifOption)
		end
	end
	for _, pair in ipairs({
		{"conditionMoving", "conditionStationary"}, {"conditionFullLife", "conditionLowLife"},
		{"conditionFullMana", "conditionLowMana"}, {"conditionEnemyFullLife", "conditionEnemyLowLife"},
		{"conditionEnemyMoving", "conditionEnemyFrozen"}, {"conditionEnemyMoving", "conditionEnemyHeavyStunned"},
	}) do
		if config[pair[1]] and config[pair[2]] and config[pair[2]] ~= 0 then
			U.fail("Incompatible conditions %s and %s.", pair[1], pair[2])
		end
	end
end

local function enemyName(args)
	local enemy = args.enemy == nil and "boss" or U.lower(args.enemy)
	if not enemies[enemy] then U.fail("Use mapping, boss or pinnacle.") end
	return enemy
end

local function calculate(tab)
	tab:BuildModList()
	U.recalc()
end

function M.combat_apply(args)
	local tab, config = U.build().configTab, args.config
	if config == nil then config = {} end
	validate(config)
	local enemy = enemyName(args)
	for key, spec in pairs(options) do if config[key] ~= nil then tab.input[key] = config[key] else tab.input[key] = spec.defaultState end end
	tab.input.enemyIsBoss = enemies[enemy]
	calculate(tab)
	return { enemy = enemy, config = config, hypothetical = true, warnings = U.warnings() }
end

local function scenarios(states)
	if states == nil then
		return {{ name = "Active", config = setmetatable({}, { __jsontype = "object" }), reason = "Repeated main skill, limited by passive recovery." }}
	end
	if type(states) ~= "table" or #states < 1 or #states > 32 then U.fail("Supply 1 to 32 states.") end
	local sum, seen = 0, {}
	for index in pairs(states) do
		if type(index) ~= "number" or index > #states then U.fail("Expected a state array.") end
	end
	for _, state in ipairs(states) do
		if type(state) ~= "table" or type(state.name) ~= "string" or not state.name:find("%S")
			or seen[state.name] or type(state.reason) ~= "string" or not state.reason:find("%S") then
			U.fail("Each state requires a unique name and reason.")
		end
		seen[state.name] = true
		validate(state.config)
		if type(state.weight) ~= "number" or not (state.weight > 0 and state.weight <= 1) then
			U.fail("State weight must be in (0, 1].")
		end
		sum = sum + state.weight
	end
	if sum > 1 + 1e-12 then U.fail("State weights must total at most one.") end
	return states
end

local maintained = {
	["Arctic Armour"] = true, ["Alchemist's Boon"] = true, ["Overwhelming Presence"] = true,
	Archmage = true, Transience = true, Discipline = true, Impurity = true, Warmth = true,
	["Purity of Fire"] = true, ["Purity of Ice"] = true, ["Purity of Lightning"] = true, ["Wind Dancer"] = true,
}

function POBMCP.maintainedBuff(effect)
	return maintained[effect.name] and effect.skillTypes[SkillType.Persistent] and effect.skillTypes[SkillType.Buff]
end

local function sources(player, excluded)
	local rows = {}
	for _, skill in ipairs(player.activeSkillList) do
		local effect, data = skill.activeEffect, skill.skillData
		local level = effect.grantedEffectLevel
		local buffs = {}
		for _, buff in ipairs(skill.buffList or {}) do
			table.insert(buffs, buff.name or buff.type)
		end
		local flat = data.spiritReservationFlat or level.spiritReservationFlat
		local percent = data.spiritReservationPercent or level.spiritReservationPercent
		local triggered = skill.triggeredBy or data.triggered
		if flat or percent or triggered or #buffs > 0 or skill == player.mainSkill then
			local group = skill.socketGroup
			local types = effect.grantedEffect.skillTypes
			local reservedHerald = types[SkillType.Herald] and types[SkillType.Persistent] and types[SkillType.Buff]
				and types[SkillType.HasReservation] and ((flat or 0) > 0 or (percent or 0) > 0)
				and group and group.enabled
			local proven = (POBMCP.maintainedBuff(effect.grantedEffect) or reservedHerald) and not triggered
				and not effect.statSet.skillFlags.disable and #buffs > 0
			local unproven = group and group ~= player.mainSkill.socketGroup and #buffs > 0
				and not group.includeInFullDPS and not proven
			if unproven and excluded and group.enabled then
				excluded[group] = group.enabled
			end
			table.insert(rows, { name = effect.grantedEffect.name, buffs = buffs, spiritFlat = flat,
				excluded = excluded and unproven or false,
				modeledUptime = proven and 1 or nil, reason = unproven and "Unproven uptime" or nil,
				spiritPercent = percent, main = skill == player.mainSkill, duration = data.duration,
				cooldown = data.cooldown or level.cooldown, triggered = not not triggered })
		end
	end
	return rows
end

local native, pools, sustained = dofile(POBMCP_API_DIR .. "/combat_metrics.lua")

local function sustain(output, warnings)
	local result = { fraction = 1, resources = {}, spiritReserved = output.SpiritReserved,
		spiritUnreserved = output.SpiritUnreserved }
	for _, pool in ipairs(pools) do
		local key = pool == "EnergyShield" and "ES" or pool
		local available = output[key .. "CostPayablePool"] or output[pool .. "Unreserved"] or output[pool]
		local basePool = output[pool] or available
		local rawPctCost, rawPctRate = output[key .. "PercentCost"], output[key .. "PercentPerSecondCost"]
		local pctCost = rawPctCost and basePool and rawPctCost * basePool / 100 or 0
		local pctRate = rawPctRate and basePool and rawPctRate * basePool / 100 or 0
		local cost = (output[key .. "Cost"] or 0) + pctCost
		local rate = (output[key .. "PerSecondCost"] or 0) + pctRate
		local pctUnknown = (((rawPctCost or 0) > 0 or (rawPctRate or 0) > 0) and not basePool)
			or (output[key .. "PercentHasCost"] and not rawPctCost)
			or (output[key .. "PercentPerSecondHasCost"] and not rawPctRate)
		local regen = output[pool .. "RegenRecovery"] or output[pool .. "Regen"]
		local recovery = output["Net" .. pool .. "Regen"] or regen
		local net = recovery and math.max(0, recovery)
		if rate > 0 or cost > 0 or pool == "Mana" or output[key .. "HasCost"] or output[key .. "PerSecondHasCost"]
			or output[key .. "PercentHasCost"] or output[key .. "PercentPerSecondHasCost"] or pctUnknown then
			local fraction = 1
			if (cost > 0 and not available) or output[key .. "HasCost"] and not output[key .. "Cost"]
				or output[key .. "PerSecondHasCost"] and not output[key .. "PerSecondCost"] or pctUnknown then
				result.unknown = true
				table.insert(warnings, pool .. " cost or payable pool unknown.")
			elseif cost > 0 and cost > available then
				fraction = 0
			elseif rate > 0 and net then
				fraction = math.min(1, net / rate)
			elseif rate > 0 or cost > 0 then
				result.unknown = true
				table.insert(warnings, pool .. " recovery or use rate unknown.")
			end
			result.resources[pool] = { cost = cost, available = available, perSecond = rate,
				netRegen = net, fraction = fraction }
			result.fraction = math.min(result.fraction, fraction)
		end
	end
	if (output.SoulCost or 0) > 0 then
		result.unknown = true
		table.insert(warnings, "Soul recovery unknown.")
	end
	if (output.SpiritUnreserved or 0) < 0 then result.fraction = 0 end
	result.sustainable = result.fraction == 1 and not result.unknown
	if result.fraction < 1 then table.insert(warnings, "Full rate exceeds available resources or regeneration.") end
	return result
end

local function measure(state, inspected, output)
	local env = U.env()
	local player = env.player
	local skill = player.mainSkill
	local warnings = U.warnings()
	local trap = skills.pairedTrapEstimate(U.build(), env, output, pools)
	local resource = sustain(trap and trap.sustainOutput or output, warnings)
	if (resource.spiritUnreserved or 0) < 0 then
		for _, source in ipairs(inspected) do
			if source.modeledUptime and (source.spiritFlat or source.spiritPercent) then
				source.modeledUptime, source.reason = nil, "Insufficient Spirit"
			end
		end
	end
	local flags = skill.activeEffect.statSet.skillFlags
	local reason = skills.uncertain(player, output, trap and trap.companion)
	if reason then
		resource.unknown = true
		resource.sustainable = false
		table.insert(warnings, reason)
	end
	local full = output.FullDPS or 0
	local dps, metric, dot = full, "FullDPS", output.FullDotDPS or 0
	if trap then
		dps, metric, dot = trap.dps, trap.metric, trap.dot
		table.insert(warnings, "Paired trap cooldown-gated DPS used (AvgHit / Cooldown + DoT).")
	elseif full <= 0 then
		local avgFallback = skills.showAverageFallback(skill, flags, output)
		if avgFallback then
			dps, metric, dot = avgFallback.dps, avgFallback.metric, avgFallback.dot
		elseif flags.showAverage or skill.skillData.showAverage or not output.CombinedDPS then
			resource.unknown, resource.sustainable = true, false
			dps, metric = 0, "unavailable"
			table.insert(warnings, "No DPS rate available. Average hit excluded.")
		else
			dps, metric, dot = output.CombinedDPS, "CombinedDPS", output.TotalDotDPS or 0
			table.insert(warnings, "No positive FullDPS. Using main skill CombinedDPS.")
		end
	end
	local speed = output.Speed or 0
	local cooldown = trap and trap.cooldown or output.Cooldown
	local interval = trap and trap.cooldown or (speed > 0 and math.max((output.Repeats or 1) / speed, cooldown or 0) or nil)
	local fraction = resource.fraction
	local cycle = interval and fraction > 0 and interval / fraction or nil
	local duration = output.Duration
	local coverage = cycle and duration and math.min(1, duration / cycle) or nil
	local baseDot = output.TotalDot or 0
	local singleDot = baseDot > 0 and baseDot <= dot and coverage and duration > 0 and not resource.unknown
		and baseDot == output.TotalDotInstance and not flags.DotCanStack and not state.weight
	if singleDot then
		table.insert(warnings, "Single non-stacking base DoT refreshed each cycle. Coverage capped at one.")
	end
	local overlap = flags.projectile or output.ProjectileSpeedMod ~= nil or dot > (singleDot and baseDot or 0)
	if overlap then table.insert(warnings, "Actual overlap unknown. No extra hits or lingering ailments assumed.") end
	return { name = state.name, reason = state.reason, config = state.config, warnings = warnings,
		enemyLevel = env.enemyLevel,
		skill = skill.activeEffect.grantedEffect.name, sources = inspected, sustain = resource,
		native = native(output), averageMode = not not (flags.showAverage or skill.skillData.showAverage),
		overlapUnknown = not not overlap, fullDPS = full, components = output.SkillDPS or {}, metric = metric, dps = dps, dotDPS = dot,
		duration = duration, cooldown = cooldown, useInterval = interval, cycle = cycle,
		durationCoverage = coverage, activeSeconds = cycle and interval, idleSeconds = cycle and cycle - interval,
		dotWeight = singleDot and coverage or nil }
end

local function contribution(row)
	return row.weight * row.dps + ((row.dotWeight or row.weight) - row.weight) * (row.native.TotalDot or 0)
end

local function prepare(tab, base, enemy, config, excluded)
	local set = tab.configSets[tab.activeConfigSetId]
	tab.placeholder = {}
	set.placeholder = tab.placeholder
	local input = { enemyIsBoss = enemies[enemy], enemyLevel = base.enemyLevel, resistancePenalty = base.resistancePenalty }
	for key, value in pairs(base) do
		if type(key) == "string" and key:match("^quest") then input[key] = value end
	end
	for key, value in pairs(config) do input[key] = value end
	tab.input, set.input = input, input
	calculate(tab)
	local inspected = sources(U.env().player, excluded)
	if excluded and next(excluded) then
		for group in pairs(excluded) do group.enabled = false end
		calculate(tab)
	end
	return inspected
end

local function evaluate(tab, base, enemy, states, hypothetical, excluded)
	local gaps = { ["No encounter timeline. Supply timed group actions, swaps and downtime windows."] = true }
	local result = { enemy = enemy, states = {}, burstDPS = 0, sustainedDPS = 0, downtime = 1,
		sustainKnown = true, hypothetical = hypothetical, warnings = {}, assumptions = {
			"Whole states are disjoint. Downtime stops new uses. Only measured single-instance DoT can persist.",
			"Persistent native buffs modeled while enabled. No credit for unproven secondary buff uptime.",
			"Passive recovery only. No flasks, leech, kills or assumed movement schedule.",
		} }
	for _, state in ipairs(states) do
		local inspected = prepare(tab, base, enemy, state.config, not hypothetical and excluded or nil)
		local row = measure(state, inspected, U.output())
		for group, enabled in pairs(excluded) do group.enabled = enabled end
		if next(excluded) then
			table.insert(row.warnings, "Secondary buffs without verified uptime excluded from automatic damage.")
		end
		if row.overlapUnknown then gaps["Unknown overlap. Supply measured hit offsets for " .. row.skill .. "."] = true end
		if row.metric == "CombinedDPS" then gaps["Main skill only. Include concurrent sources as separate actions."] = true end
		for _, source in ipairs(inspected) do
			if source.triggered then gaps["Supply measured trigger times for " .. source.name .. "."] = true end
			if source.reason then gaps["Supply uptime windows for " .. source.name .. "."] = true end
		end
		if row.sustain.unknown then result.sustainKnown = false end
		row.weight = state.weight or (row.sustain.unknown and 0 or row.sustain.fraction)
		if hypothetical and row.weight > row.sustain.fraction then
			table.insert(row.warnings, "Hypothetical window exceeds regeneration-only uptime.")
		end
		table.insert(result.states, row)
		for _, warning in ipairs(row.warnings) do table.insert(result.warnings, row.name .. ": " .. warning) end
		result.burstDPS = math.max(result.burstDPS, row.dps)
		row.contribution = contribution(row)
		result.sustainedDPS = result.sustainedDPS + row.contribution
		result.downtime = math.max(0, result.downtime - row.weight)
	end
	result.sustainedDPS = sustained(result.sustainedDPS)
	if not result.sustainKnown then gaps["Unknown sustain. Verify resource recovery and use intervals."] = true end
	result.rotationCoverage = { complete = false, nextTool = "rotation_report", reasons = U.sortedKeys(gaps) }
	return result
end

local function floorFailures(states, floors)
	local failures = {}
	for _, key in ipairs(U.sortedKeys(floors)) do
		for _, row in ipairs(states) do
			local value = row.native[key]
			if type(value) ~= "number" or value < floors[key] then
				table.insert(failures, key .. " below floor " .. floors[key] .. " or unknown")
				break
			end
		end
	end
	return failures
end

local function isolated(run)
	local tab = U.build().configTab
	local set = tab.configSets[tab.activeConfigSetId]
	local input, placeholder, customModsList = set.input, set.placeholder, set.customModsList
	local excluded = {}
	set.customModsList = {}
	local ok, report = pcall(run, tab, input, excluded)
	for group, enabled in pairs(excluded) do group.enabled = enabled end
	tab.input, tab.placeholder = input, placeholder
	set.input, set.placeholder, set.customModsList = input, placeholder, customModsList
	calculate(tab)
	if not ok then error(report, 0) end
	return report
end

function POBMCP.withBoss(run)
	return isolated(function(tab, input, excluded)
		prepare(tab, input, "boss", {}, excluded)
		return run(function(output)
			local row = measure({}, {}, output)
			row.weight = row.sustain.fraction
			return { states = { row }, sustainKnown = not row.sustain.unknown, sustainedDPS = sustained(contribution(row)) }
		end)
	end)
end

function M.combat_report(args)
	local enemy, states = enemyName(args), scenarios(args.states)
	local report = isolated(function(tab, input, excluded)
		local result = evaluate(tab, input, enemy, states, args.states ~= nil, excluded)
		result.floorFailures = floorFailures(result.states, args.floors or {})
		result.comparison = {}
		for _, name in ipairs(U.sortedKeys(enemies)) do
			local other = name == enemy and result or evaluate(tab, input, name, states, args.states ~= nil, excluded)
			result.comparison[name] = { sustainedDPS = other.sustainedDPS, burstDPS = other.burstDPS,
				sustainKnown = other.sustainKnown, rotationCoverage = other.rotationCoverage }
		end
		return result
	end)
	report.blindSpots = POBMCP.auditBlindSpots and POBMCP.auditBlindSpots() or nil
	report.enablerGroups = POBMCP.enablerSummary and POBMCP.enablerSummary(U.build()) or {}
	return report
end

return M
