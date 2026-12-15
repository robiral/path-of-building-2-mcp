local U = POBMCP.util
local M = {}
local enemies = { mapping = "None", boss = "Boss", pinnacle = "Pinnacle" }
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
]]):gmatch("%S+") do
	allowed[key] = true
end

local options = {}
for _, spec in ipairs(require("Modules.ConfigOptions")) do
	if allowed[spec.var] and spec.apply then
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
	local tab = U.build().configTab
	local config = args.config
	if config == nil then config = {} end
	validate(config)
	local enemy = enemyName(args)
	for key in pairs(options) do tab.input[key] = config[key] end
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
		if flat or percent or #buffs > 0 or skill == player.mainSkill then
			local group = skill.socketGroup
			local unproven = group and group ~= player.mainSkill.socketGroup and #buffs > 0
				and not group.includeInFullDPS and (flat or 0) == 0 and (percent or 0) == 0
			if unproven and excluded and group.enabled then
				excluded[group] = group.enabled
			end
			table.insert(rows, { name = effect.grantedEffect.name, buffs = buffs, spiritFlat = flat,
				excluded = excluded and unproven or false,
				spiritPercent = percent, main = skill == player.mainSkill, duration = data.duration,
				cooldown = data.cooldown or level.cooldown, triggered = not not data.triggered })
		end
	end
	return rows
end

local function sustain(output, warnings)
	local result = { fraction = 1, resources = {}, spiritReserved = output.SpiritReserved,
		spiritUnreserved = output.SpiritUnreserved }
	for _, pool in ipairs({"Mana", "Life", "EnergyShield", "Rage", "Ward"}) do
		local key = pool == "EnergyShield" and "ES" or pool
		local cost = output[key .. "Cost"] or 0
		local rate = output[key .. "PerSecondCost"] or 0
		local available = output[key .. "CostPayablePool"] or output[pool .. "Unreserved"] or output[pool]
		local regen = output[pool .. "RegenRecovery"] or output[pool .. "Regen"]
		local net = regen and math.max(0, regen - (output[pool .. "Degen"] or 0))
		if rate > 0 or cost > 0 or pool == "Mana" then
			local fraction = 1
			if cost > 0 and (not available or cost > available) then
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
	if (output.SpiritUnreserved or 0) < 0 then result.fraction = 0 end
	result.sustainable = result.fraction == 1 and not result.unknown
	if result.fraction < 1 then table.insert(warnings, "Full rate exceeds available resources or regeneration.") end
	return result
end

local function measure(state, inspected)
	local output, player = U.output(), U.env().player
	local skill = player.mainSkill
	local warnings = U.warnings()
	local resource = sustain(output, warnings)
	local full = output.FullDPS or 0
	local dps, metric = full, "FullDPS"
	if full <= 0 then
		if skill.skillData.showAverage or not output.CombinedDPS then
			dps, metric = 0, "unavailable"
			table.insert(warnings, "No DPS rate available. Average hit excluded.")
		else
			dps, metric = output.CombinedDPS, "CombinedDPS"
			table.insert(warnings, "No positive FullDPS. Using main skill CombinedDPS.")
		end
	end
	local speed = output.Speed or 0
	local interval = speed > 0 and math.max((output.Repeats or 1) / speed, output.Cooldown or 0) or nil
	local fraction = resource.fraction
	local cycle = interval and fraction > 0 and interval / fraction or nil
	local duration = output.Duration
	local dot = output.FullDotDPS or 0
	if metric == "CombinedDPS" then dot = output.TotalDotDPS or 0 end
	local coverage = cycle and duration and math.min(1, duration / cycle) or nil
	local singleDot = dot > 0 and duration and duration > 0 and cycle and dot == output.TotalDotInstance
		and dot == output.TotalDot and not (skill.skillFlags and skill.skillFlags.DotCanStack) and not output.Minion
	if singleDot and not state.weight then
		table.insert(warnings, "Single non-stacking DoT refreshed each cycle. Coverage capped at one.")
	elseif dot > 0 then
		table.insert(warnings, "PoB DoT overlap retained. No residual damage credited in idle windows.")
	end
	if skill.skillData.triggered or output.Minion or #(output.SkillDPS or {}) > 1 and not singleDot then
		resource.unknown = true
		resource.sustainable = false
		table.insert(warnings, "Only main skill costs checked. Trigger, minion and secondary uptime unverified.")
	end
	return { name = state.name, reason = state.reason, config = state.config, warnings = warnings,
		skill = skill.activeEffect.grantedEffect.name, sources = inspected, sustain = resource,
		fullDPS = full, components = output.SkillDPS or {}, metric = metric, dps = dps, dotDPS = dot,
		duration = duration, cooldown = output.Cooldown, useInterval = interval, cycle = cycle,
		durationCoverage = coverage, activeSeconds = cycle and interval, idleSeconds = cycle and cycle - interval,
		dotWeight = singleDot and not state.weight and coverage or nil }
end

local function evaluate(tab, base, enemy, states, hypothetical, excluded)
	local result = { enemy = enemy, states = {}, burstDPS = 0, sustainedDPS = 0, downtime = 1,
		hypothetical = hypothetical, warnings = {}, assumptions = {
			"Whole states are disjoint. Downtime stops new uses. Only measured single-instance DoT can persist.",
			"PoB reservations retained. Unproved charges, ailments, exposure, movement and buff toggles excluded.",
			"Passive recovery only. No flasks, leech, kills or assumed movement schedule.",
		} }
	local set = tab.configSets[tab.activeConfigSetId]
	for _, state in ipairs(states) do
		set.placeholder = {}
		tab.placeholder = set.placeholder
		local input = { enemyIsBoss = enemies[enemy], resistancePenalty = base.resistancePenalty }
		for key, value in pairs(base) do
			if type(key) == "string" and key:match("^quest") then input[key] = value end
		end
		for key, value in pairs(state.config) do input[key] = value end
		tab.input, set.input = input, input
		calculate(tab)
		local inspected = sources(U.env().player, not hypothetical and excluded or nil)
		if next(excluded) then
			for group in pairs(excluded) do group.enabled = false end
			calculate(tab)
		end
		local row = measure(state, inspected)
		for group, enabled in pairs(excluded) do group.enabled = enabled end
		if next(excluded) then
			table.insert(row.warnings, "Secondary buffs without verified uptime excluded from automatic damage.")
		end
		row.weight = state.weight or row.sustain.fraction
		if hypothetical and row.weight > row.sustain.fraction then
			table.insert(row.warnings, "Hypothetical window exceeds regeneration-only uptime.")
		end
		table.insert(result.states, row)
		for _, warning in ipairs(row.warnings) do table.insert(result.warnings, row.name .. ": " .. warning) end
		result.burstDPS = math.max(result.burstDPS, row.dps)
		row.contribution = row.weight * row.dps + ((row.dotWeight or row.weight) - row.weight) * row.dotDPS
		result.sustainedDPS = result.sustainedDPS + row.contribution
		result.downtime = math.max(0, result.downtime - row.weight)
	end
	return result
end

function M.combat_report(args)
	local enemy, states = enemyName(args), scenarios(args.states)
	local tab = U.build().configTab
	local set = tab.configSets[tab.activeConfigSetId]
	local input, placeholder = set.input, set.placeholder
	local excluded = {}
	local ok, report = pcall(function()
		local result = evaluate(tab, input, enemy, states, args.states ~= nil, excluded)
		result.comparison = {}
		for _, name in ipairs(U.sortedKeys(enemies)) do
			local other = name == enemy and result or evaluate(tab, input, name, states, args.states ~= nil, excluded)
			result.comparison[name] = { sustainedDPS = other.sustainedDPS, burstDPS = other.burstDPS }
		end
		return result
	end)
	for group, enabled in pairs(excluded) do group.enabled = enabled end
	tab.input, set.input = input, input
	tab.placeholder, set.placeholder = placeholder, placeholder
	calculate(tab)
	if not ok then error(report, 0) end
	return report
end

return M
