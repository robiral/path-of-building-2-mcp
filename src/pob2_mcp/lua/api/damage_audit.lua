local U, H = POBMCP.util, POBMCP.handlers
local gaps = dofile(POBMCP_API_DIR .. "/gaps.lua")
local invariants = dofile(POBMCP_API_DIR .. "/audit_invariants.lua")
local skills = dofile(POBMCP_API_DIR .. "/combat_skills.lua")
POBMCP.auditInvariants = invariants
local M = {}

local function groups(build)
	local rows = {}
	for index, group in ipairs(build.skillsTab.socketGroupList) do
		table.insert(rows, { index = index, label = group.displayLabel or group.label,
			enabled = not not group.enabled, includeInFullDPS = not not group.includeInFullDPS,
			count = group.groupCount or 1, main = index == build.mainSocketGroup })
	end
	return rows
end

local function native(output)
	local values = {}
	for key in ([[
FullDPS SkillDPS FullDotDPS CombinedDPS AverageDamage AverageHit TotalDPS TotalDotDPS TotalDot IgniteDPS
CritChance CritMultiplier HitChance Accuracy Speed Cooldown Duration Repeats SoulCost
SpiritReserved SpiritUnreserved Str Dex Int ReqStr ReqDex ReqInt
]]):gmatch("%S+") do
		values[key] = output[key]
	end
	for _, pool in ipairs({ "Mana", "Life", "EnergyShield", "Rage", "Ward" }) do
		local key = pool == "EnergyShield" and "ES" or pool
		for _, stat in ipairs({ key .. "Cost", key .. "CostPayablePool", key .. "PerSecondCost",
			pool .. "Unreserved", pool .. "Regen", pool .. "RegenRecovery", "Net" .. pool .. "Regen" }) do
			values[stat] = output[stat]
		end
	end
	for _, hand in ipairs({ "MainHand", "OffHand" }) do
		local weapon = output[hand]
		if weapon then
			values[hand] = { Accuracy = weapon.Accuracy, AccuracyVsEnemy = weapon.AccuracyVsEnemy,
				HitChance = weapon.HitChance, CritChance = weapon.CritChance, CritMultiplier = weapon.CritMultiplier }
		end
	end
	if output.Minion then values.Minion = native(output.Minion) end
	return values
end

local function requirements(output, reasons)
	if (output.SpiritUnreserved or 0) < 0 then table.insert(reasons, "Negative unreserved Spirit.") end
	for _, key in ipairs({ "Str", "Dex", "Int" }) do
		local required = output["Req" .. key]
		if required and (not output[key] or output[key] < required) then
			table.insert(reasons, key .. " requirement unmet.")
		end
	end
end

--- PoB's configured damage figure for a skill: FullDPS, else CombinedDPS, else the average-hit fallback.
function POBMCP.damageMetric(output, skill)
	local flags = skill.activeEffect.statSet.skillFlags
	local average = flags.showAverage or skill.skillData.showAverage
	if (output.FullDPS or 0) > 0 then return "FullDPS", output.FullDPS, average end
	if not average and (output.CombinedDPS or 0) > 0 then return "CombinedDPS", output.CombinedDPS, average end
	local fb = average and skills.showAverageFallback(skill, flags, output)
	if fb then return fb.metric, fb.dps, average end
	return "unavailable", nil, average
end

local function measure()
	local skill, out = U.env().player.mainSkill, U.output()
	local values = native(out)
	local metric, dps, average = POBMCP.damageMetric(out, skill)
	local reasons = {}
	requirements(values, reasons)
	local problem = U.mainSkillProblem()
	if problem then table.insert(reasons, problem) end
	if metric == "unavailable" then table.insert(reasons, "No DPS rate available. Average hit excluded.") end
	return { native = values, metric = metric, dps = dps, averageMode = not not average,
		warnings = U.warnings(), unverified = #reasons > 0, reasons = reasons }
end

local function recalculate(tab, previous, removed)
	tab:BuildModList()
	U.recalc()
	local row = measure()
	row.removed, row.delta = removed, {}
	for _, key in ipairs({ "FullDPS", "CombinedDPS", "AverageDamage" }) do
		if previous.native[key] and row.native[key] then
			row.delta[key] = row.native[key] - previous.native[key]
		end
	end
	return row
end

local function compare(report)
	H.build_load_xml(H.build_export())
	local clone = U.build()
	if clone.skillsTab then clone.skillsTab:UpdateGlobalGemCountAssignments() end
	local tab = clone.configTab
	local set = tab.configSets[tab.activeConfigSetId]
	set.customModsList, tab.input.customMods = {}, nil
	report.withoutCustomMods = recalculate(tab, report.configured, { "customMods", "customModsList" })
	local conditions = { "conditionKilledRecently", "conditionKilledShockedLast3Seconds", "conditionSurrounded" }
	for _, key in ipairs(conditions) do tab.input[key] = nil end
	report.withoutConditions = recalculate(tab, report.withoutCustomMods, conditions)
	local boss = H.combat_report({ enemy = "boss" })
	local state, reasons = boss.states[1], {}
	requirements(state.native, reasons)
	if not boss.sustainKnown then table.insert(reasons, "Resource sustain unknown.") end
	if state.sustain.fraction <= 0 then table.insert(reasons, "No resource-supported uptime.") end
	if boss.sustainedDPS <= 0 then table.insert(reasons, "No positive sustained DPS estimate.") end
	boss.unverified, boss.reasons = #reasons > 0 or report.configured.unverified, reasons
	if report.configured.unverified then table.insert(reasons, "Configured skill or requirements unverified.") end
	if boss.unverified then boss.sustainKnown = false end
	report.boss = boss
end

function M.damage_audit()
	local build, history = U.build(), U.history
	local tab, skill = build.configTab, U.env().player.mainSkill
	local set = tab.configSets[tab.activeConfigSetId]
	local report = {
		mainSkill = skill.activeEffect.grantedEffect.name, mainSocketGroup = build.mainSocketGroup,
		skillPart = skill.skillPart or U.null, skillPartName = skill.skillPartName or U.null,
		treeVersion = build.spec.treeVersion, groups = groups(build), configured = measure(),
		untrustedConfig = { configSetId = tab.activeConfigSetId, input = set.input,
			customModsList = set.customModsList or {} },
	}
	report.engineGaps = gaps.inspect(build, U.env())
	report.auditInvariants = invariants.inspect(build, U.env())
	local ok, err = pcall(compare, report)
	U.main().modes.BUILD, U.history = build, history
	if build.itemsTab then build.itemsTab:PopulateSlots() end
	if build.skillsTab then build.skillsTab:UpdateGlobalGemCountAssignments() end
	U.recalc()
	if not ok then error(err, 0) end
	report.readiness = POBMCP.quickReadiness()
	report.blindSpots = POBMCP.auditBlindSpots and POBMCP.auditBlindSpots() or nil
	report.enablerGroups = POBMCP.enablerSummary and POBMCP.enablerSummary(build) or {}
	return report
end

return M
