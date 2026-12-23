local U, H = POBMCP.util, POBMCP.handlers
local label = "PoB2 MCP sustained reservation"
local M = {}

function M.reset()
	local build = U.build()
	local list = build.skillsTab.socketGroupList
	local changed = false
	for i = #list, 1, -1 do
		if i ~= build.mainSocketGroup and list[i].label == label and not list[i].source then
			table.remove(list, i)
			if i < build.mainSocketGroup then build.mainSocketGroup = build.mainSocketGroup - 1 end
			changed = true
		end
	end
	if changed then
		build.calcsTab.input.skill_number = build.mainSocketGroup
		U.recalc()
	end
	return changed
end

local function spiritRewards(args, apply)
	local build, deduction = U.build(), 0
	local Q = dofile(POBMCP_API_DIR .. "/quest_points.lua")
	for _, quest in ipairs(Q.rewards(build)) do
		local amount = tonumber((quest.Stat or ""):match("^%+(%d+) to Spirit$"))
		if amount then
			local key = "quest" .. quest.Description .. quest.Area .. quest.Info
			local earned = args.stage >= quest.Act and args.level >= quest.AreaLevel
			if apply then
				build.configTab.input[key] = earned
			elseif not earned and build.configTab.input[key] ~= false then
				deduction = deduction + amount
			end
		end
	end
	if apply or Q.rewards(build)[1] or Q.complete(build, args.stage, args.level) then return deduction end
	-- SAFETY: 0.27 grants quest Spirit through free passives with no act or area level, so short of the
	-- full campaign an allocated one is not assumed to be earned.
	for _, node in pairs(build.spec.allocNodes) do
		for _, line in ipairs(node.isQuestReward and node.sd or {}) do
			deduction = deduction + (tonumber(line:match("^%+(%d+) to Spirit$")) or 0)
		end
	end
	return deduction
end

function M.applySpirit(args)
	spiritRewards(args, true)
end

local function availableSpirit(args, result)
	local available = math.min(result.stats.SpiritUnreserved, U.output().SpiritUnreserved)
	return math.max(0, available - spiritRewards(args, false))
end

local function candidates(args, search)
	local used, choices = {}, {}
	for _, group in ipairs(U.build().skillsTab.socketGroupList) do
		if group.enabled ~= false then
			for _, gem in ipairs(group.gemList) do
				local name = gem.nameSpec or (gem.gemData and gem.gemData.name) or (gem.grantedEffect and gem.grantedEffect.name)
				if name then used[name], used[name:gsub(" I+$", "")] = true, true end
				if gem.gemData and gem.gemData.gemFamily then used[gem.gemData.gemFamily] = true end
			end
		end
	end
	local gems = U.build().data.gems
	for _, id in ipairs(U.sortedKeys(gems)) do
		local gem = gems[id]
		local effect = gem.grantedEffect
		if gem.tags.buff and not effect.support and (gem.Tier or 0) > 0 and not effect.hideFromSideBar then
			local cost = effect.levels[gem.Tier].spiritReservationFlat or 0
			local reason
			if not POBMCP.maintainedBuff(effect) then
				reason = "Unproven uptime"
			elseif used[gem.name] then
				reason = "Already socketed"
			elseif cost > search.availableSpirit then
				reason = "Insufficient campaign Spirit"
			else
				table.insert(choices, { name = gem.name, supports = {} })
				local options = H.gems_supports({ skill = gem.id, stage = args.stage })
				for _, support in ipairs(options.supports) do
					local name = support.name
					local family = name:gsub(" I+$", "")
					if not used[family] and (family == "Clarity" or family == "Precision") then
						table.insert(choices, { name = gem.name, supports = { name } })
					end
				end
			end
			if reason then table.insert(search.excluded, { name = gem.name, reason = reason, spiritFlat = cost }) end
		end
	end
	return choices
end

local function prepare(args, choice)
	local build = U.build()
	local list, index = build.skillsTab.socketGroupList, build.mainSocketGroup
	local main = list[index]
	local ok, gems = pcall(H.gems_apply, { skill = choice.name, supports = choice.supports,
		stage = args.stage, includeInFullDPS = false, preserveSecondary = true })
	local group = list[index]
	list[index] = main
	if ok then
		group.label = label
		table.insert(list, group)
		U.recalc()
		return group, gems.groups[1]
	end
	U.recalc()
	if type(gems) ~= "table" or not gems.pobmcp then error(gems, 0) end
	choice.reason = gems.message
end

local function evidence(result, choice)
	for _, source in ipairs(result.combat.states[1].sources) do
		if source.name == choice.name and source.modeledUptime == 1 and not source.excluded then
			for _, buff in ipairs(source.buffs) do
				if buff == (choice.supports[1] or choice.name) then return source end
			end
		end
	end
end

function M.search(args, result, measure)
	local search = { tested = 0, selected = {}, excluded = {}, baselineDPS = result.combat.sustainedDPS,
		selectedDPS = result.combat.sustainedDPS, availableSpirit = availableSpirit(args, result),
		assumption = "Spirit quest rewards through this act and area level assumed. Gem acquisition unverified." }
	local list = U.build().skillsTab.socketGroupList
	local winner, selected, description, best
	for _, choice in ipairs(candidates(args, search)) do
		if search.tested >= 16 then break end
		search.tested = search.tested + 1
		local group, details = prepare(args, choice)
		if group then
			local trial = measure(args)
			local source = evidence(trial, choice)
			choice.spiritCost = result.stats.SpiritUnreserved - trial.stats.SpiritUnreserved
			if choice.spiritCost > search.availableSpirit or (U.output().SpiritUnreserved or 0) < 0 then
				choice.reason = "Insufficient campaign Spirit"
			elseif not source or #trial.failures > 0 or trial.active ~= result.active or trial.skill ~= result.skill then
				choice.reason = trial.failures[1] or "Native buff or loadout unverified"
			elseif trial.combat.sustainedDPS > search.selectedDPS then
				if selected then
					selected.reason = "Lower sustained DPS"
					table.insert(search.excluded, selected)
				end
				winner, selected, description, best = group, choice, details, trial
				search.selectedDPS = trial.combat.sustainedDPS
				choice.modeledUptime, choice.buffs = source.modeledUptime, source.buffs
				choice.gemLevel, choice.requirements = details.gemLevel, details.requirements
			else
				choice.reason = "No sustained gain over incumbent"
			end
			for index, current in ipairs(list) do
				if current == group then table.remove(list, index) break end
			end
			U.recalc()
		end
		if choice.reason then table.insert(search.excluded, choice) end
	end
	if winner then
		winner.enabled = true
		table.insert(list, winner)
		U.recalc()
		search.selected[1] = selected
		for key, value in pairs(best) do result[key] = value end
		table.insert(result.gems.groups, description)
		result.gems.combinedDPS = U.output().CombinedDPS
		result.gems.spiritUnreserved = U.output().SpiritUnreserved
		table.insert(result.gems.warnings, search.assumption)
	end
	result.reservationSearch = search
end

return M
