local U = POBMCP.util
local native = dofile(POBMCP_API_DIR .. "/combat_metrics.lua")
local skills = dofile(POBMCP_API_DIR .. "/combat_skills.lua")
local M = {}
local ailments = { "Bleed", "Ignite", "Poison" }

local function calculate(build, action, set, single, throwing)
	local calcs = build.calcsTab.calcs
	local env = calcs.initEnv(build, "CALCULATOR", { mainSocketGroup = action.group, weaponSet = set })
	local pair = skills.findPairedTrap(env.player)
	if pair then env.player.mainSkill = throwing and pair.throwSkill or pair.detSkill end
	local skill = env.player.mainSkill
	if skill.socketGroup ~= build.skillsTab.socketGroupList[action.group] or skill.activeEffect.statSet.skillFlags.disable then
		U.fail("Unavailable skill in group %d on weapon set %d", action.group, set)
	end
	if single then
		local key = "Multiplier:" .. single .. "Stacks"
		env.enemyDB:NewMod(key, "BASE", 1 - env.enemyDB:Sum("BASE", nil, key), "Config")
	end
	calcs.perform(env, pair ~= nil)
	local player = env.player.output
	if action.source == "minion" then
		if not player.Minion then U.fail("No minion output for group %d", action.group) end
		return player.Minion, player, skill
	end
	return player, player, skill, pair
end

local function drill(row, action, set)
	if action.source and action.source ~= "player" then U.fail("Drill requires player source") end
	local report = POBMCP.handlers.bleed_report({
		group = action.group, weaponSet = set, applications = { 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 },
	})
	local curve = {}
	for index, probe in ipairs(report.probes) do curve[index] = probe.result.BleedDPS end
	row.native.nativeDrill, row.native.drill = report.nativeDrill, report.automatic
	table.insert(row.dots, { kind = "bleed", cap = 1, curve = curve,
		duration = report.single.BleedDuration, dps = report.single.BleedDPS })
	table.insert(row.reasons, "Drill assumes successful bleeds. Probes cover 1 to 12 live applications. Other DoTs and Final Strike excluded.")
	return report.automatic
end

local function addAilments(row, build, action, set, out, stacking)
	for _, name in ipairs(ailments) do
		local chance = out[name .. "ChancePerHit"]
		local guaranteed = chance == 100 and out.HitChance == 100
		if (out[name .. "DPS"] or 0) > 0 and not guaranteed and action.assume_applications ~= true then
			table.insert(row.reasons, name .. " omitted because hit or application chance is below 100% or unknown. Set assume_applications=true for successful applications.")
		elseif (out[name .. "DPS"] or 0) > 0 then
			local single = calculate(build, action, set, name)
			local dps, cap = single[name .. "DPS"], single[name .. "StacksMax"]
			local duration, potential = single[name .. "Duration"], single[name .. "StackPotential"]
			if dps and dps > 0 and duration and duration > 0 and cap and cap >= 1 and cap % 1 == 0
				and potential and math.abs(potential * cap - 1) < 0.000001 then
				table.insert(row.dots, { kind = name:lower(), dps = dps, duration = duration, cap = cap })
				table.insert(row.reasons, name .. " assumes successful applications at the single-application roll.")
			else
				table.insert(row.reasons, name .. " omitted because a single application could not be isolated.")
			end
		end
	end
	if (out.TotalDotInstance or 0) > 0 then
		if out.TotalDotInstance == out.TotalDot and (out.Duration or 0) > 0 and not stacking then
			table.insert(row.dots, { kind = "skill:" .. row.native.skill, dps = out.TotalDotInstance, duration = out.Duration, cap = 1 })
		else
			table.insert(row.reasons, "Base DoT duration or stacking unknown. Base DoT omitted.")
		end
	end
end

local function actionTime(skill, use)
	local types = skill.skillTypes
	if types[SkillType.Channel] or types[SkillType.GainsStages] or types[SkillType.Sustained]
		or use.ChannelSpeed or use.TriggerTime or use.FiringRate or use.Repeats ~= 1 then return end
	if types[SkillType.ThrowsTrap] then
		local time = use.TrapThrowingTime
		if time and time > 0 and time < math.huge then return time end
		return
	end
	if not (types[SkillType.Attack] or types[SkillType.Spell]) or skill.activeEffect.statSet.skillFlags.totem then return end
	if use.MainHand and use.OffHand then return end
	-- WHY: PoB caps Speed by cooldown before deriving Time, but preserves the uncapped CastRate.
	local rate = (use.MainHand or use.OffHand or use).CastRate
	if rate and rate > 0 and rate < math.huge then return 1 / rate end
end

function M.snapshot(build, action)
	local group = build.skillsTab.socketGroupList[action.group]
	if not group or not group.enabled then U.fail("Unknown or disabled group %s", tostring(action.group)) end
	local set = action.weapon_set or build.skillsTab:GetSocketGroupWeaponSet(group)
	if set < 1 or set > build.itemsTab:GetWeaponSetCount() or group["set" .. set] == false then
		U.fail("Unavailable weapon set %d for group %d", set, action.group)
	end
	local out, player, skill, pair = calculate(build, action, set)
	local values = native(out)
	values.skill, values.weaponSet, values.group = skill.activeEffect.grantedEffect.name, set, action.group
	for key in ("AverageHit HitChance CullPercent CullMultiplier Rage MaximumRage RageEffect HitTime"):gmatch("%S+") do
		values[key] = out[key]
	end
	for _, name in ipairs(ailments) do
		for _, suffix in ipairs({ "DPS", "Duration", "ChancePerHit", "StacksMax" }) do
			values[name .. suffix] = out[name .. suffix]
		end
	end
	local row = { native = values, reasons = {}, dots = {}, manaPool = player.ManaUnreserved,
		manaRegen = player.ManaRegenRecovery }
	if action.drill then
		out = drill(row, action, set)
	else
		addAilments(row, build, action, set, out, skill.activeEffect.statSet.skillFlags.DotCanStack)
	end
	local use = out
	if pair then
		use = calculate(build, action, set, nil, true)
		values.throw = native(use)
		table.insert(row.reasons, "Trap uses throw cost and cooldown with detonation damage. Trigger timing unverified.")
	elseif skill.activeEffect.grantedEffect.skillTypes[SkillType.TriggeredByTrap] then
		use = {}
		table.insert(row.reasons, "Trap throw unavailable. Cost and cooldown unknown.")
	elseif skill.activeEffect.grantedEffect.skillTypes[SkillType.ThrowsTrap] then
		out = {}
		row.dots = {}
		table.insert(row.reasons, "Trap detonation unavailable. Damage unknown.")
	end
	row.hit, row.mana, row.cooldown = out.AverageDamage, use.ManaCost, use.Cooldown
	if action.drill then row.cooldown = values.Cooldown end
	if not row.mana then table.insert(row.reasons, "Mana cost unknown.") end
	if not row.cooldown then table.insert(row.reasons, "Cooldown unknown.") end
	if not out.AverageDamage then table.insert(row.reasons, "No measured average hit. Hit damage omitted.") end
	if action.source == "minion" then
		row.mana = nil
		table.insert(row.reasons, "Minion survival, summoning cost and attack schedule unverified.")
	elseif action.source == "trigger" or (not pair and (skill.triggeredBy or skill.skillData.triggered)) then
		table.insert(row.reasons, "Trigger eligibility, timing and costs unverified.")
	else
		if not action.drill then row.actionTime = actionTime(pair and pair.throwSkill or skill, use) end
		if not row.actionTime then table.insert(row.reasons, "Action time unknown.") end
	end
	return row
end

return M
