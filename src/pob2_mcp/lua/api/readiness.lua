--- Finish gates: what still keeps the active build from being presented as done.
local U, H = POBMCP.util, POBMCP.handlers
local M = {}
local MAIN_MARGIN, CONDITION_PERCENT, QUICK_TRIALS = 1.05, 1, 40
local FULL_SOCKET_LEVEL, FULL_SOCKETS = 90, 5
local BLOCKING = { high = true, medium = true }

local function emit(out, code, severity, subject, summary, detail, nextTool)
	out[#out + 1] = { code = code, severity = severity, subject = subject, summary = summary, detail = detail,
		nextTool = nextTool }
end

-- WHY: FullDPS is build-wide and identical whichever group is main, so groups rank by their own skill figure.
local function groupMetric(index)
	local ok, stats = pcall(H.skill_stats, { group = index, stats = { "CombinedDPS", "AverageDamage" } })
	if not ok or stats.disabled then return { group = index, metric = "unavailable", value = 0 } end
	local combined = stats.values.CombinedDPS or 0
	return { group = index, skill = stats.skill, metric = combined > 0 and "CombinedDPS" or "AverageDamage",
		value = combined > 0 and combined or stats.values.AverageDamage or 0 }
end

local function playerGroups(audit)
	local rows = {}
	for _, group in ipairs(audit.groups) do
		local first = group.socketedActives[1]
		if group.enabled and group.source == U.null and first and group.weaponSets[1] then
			local row = groupMetric(group.index)
			row.skill, row.weaponSets = row.skill or first.name, group.weaponSets
			table.insert(rows, { metric = row, audit = group })
		end
	end
	return rows
end

local function displayState(build)
	local skill = U.env().player.mainSkill
	local metric, value = POBMCP.damageMetric(U.output(), skill)
	local full = {}
	for index, group in ipairs(build.skillsTab.socketGroupList) do
		if group.enabled and group.includeInFullDPS then table.insert(full, index) end
	end
	return { mainSocketGroup = build.mainSocketGroup, skill = skill.activeEffect.grantedEffect.name, metric = metric,
		value = value or U.null, fullDpsGroups = full }
end

local function mainSkill(blockers, rows, state)
	local main, top, all = nil, nil, {}
	for _, row in ipairs(rows) do
		table.insert(all, row.metric)
		if row.audit.main then main = row.metric end
		if not top or row.metric.value > top.value then top = row.metric end
	end
	main = main or groupMetric(state.mainSocketGroup)
	local exceeds = top and top.group ~= main.group and top.value > main.value * MAIN_MARGIN
	if not exceeds then return nil end
	emit(blockers, "main_skill_not_top_damage", "high", main.skill or state.skill, string.format(
		"Main socket group %d (%s) shows %s %s, but group %d (%s) shows %s %s. Select the top damage group as the main skill.",
		main.group, tostring(main.skill or state.skill), main.metric, U.fmt(main.value),
		top.group, tostring(top.skill), top.metric, U.fmt(top.value)),
		{ main = main, top = top, groups = all, fullDpsGroups = state.fullDpsGroups }, "set_main_skill")
	return top.group
end

-- WHY: gem sockets below the level where five are routine are a stage estimate, so those rows are marked.
local function socketLimit(build)
	if build.characterLevel >= FULL_SOCKET_LEVEL then return FULL_SOCKETS, false end
	return POBMCP.gemSockets.bounds({}).slots, true
end

local function sockets(blockers, rows, build)
	local limit, estimated = socketLimit(build)
	local out = {}
	for _, row in ipairs(rows) do
		local group = row.audit
		if not group.noSupports and not group.socketedActives[1].cannotBeSupported then
			local used = group.isMeta and group.nonBaseGemCount or #group.socketedSupports
			local entry = { group = group.index, skill = row.metric.skill, meta = group.isMeta, used = used, limit = limit,
				open = math.max(0, limit - used), estimated = estimated, value = row.metric.value }
			table.insert(out, entry)
			if used < limit then
				local severity = (estimated or row.metric.value <= 0) and "medium" or "high"
				emit(blockers, "open_support_sockets", severity, entry.skill, string.format(
					"%s (group %d) uses %d of %d %ssockets, leaving %d open.", tostring(entry.skill), entry.group, used,
					limit, estimated and "estimated " or "", entry.open), entry, "supports_rank")
			end
		end
	end
	return out
end

local function attainable(data, characterLevel)
	for level = data.naturalMaxLevel, 1, -1 do
		local stats = data.grantedEffect.levels[level]
		if stats and (stats.levelRequirement or 0) <= characterLevel then return level, stats.levelRequirement or 0 end
	end
end

local function gemLevels(blockers, rows, build)
	local out = {}
	for _, row in ipairs(rows) do
		local index = row.audit.index
		for _, gem in ipairs(row.metric.value > 0 and build.skillsTab.socketGroupList[index].gemList or {}) do
			local data = gem.enabled and not gem.fromItem and not gem.fromTree and gem.gemData
			local level, required = nil, nil
			if data and not data.grantedEffect.support then level, required = attainable(data, build.characterLevel) end
			if level then
				local entry = { group = index, gem = data.name, level = gem.level, attainable = level, requirements = {
					level = required, Str = calcLib.getGemStatRequirement(required, data.reqStr or 0, false),
					Dex = calcLib.getGemStatRequirement(required, data.reqDex or 0, false),
					Int = calcLib.getGemStatRequirement(required, data.reqInt or 0, false) } }
				table.insert(out, entry)
				if gem.level < level then
					emit(blockers, "underleveled_gem", "medium", data.name, string.format(
						"%s (group %d) is level %d and can be level %d at character level %d.", data.name, index,
						gem.level, level, build.characterLevel), entry, "assemble_build")
				end
			end
		end
	end
	return out
end

local function conditions(blockers, acknowledged, coverage, excluded)
	for _, row in ipairs(coverage.unset) do
		local relevant = (row.deltaPercent or 0) >= CONDITION_PERCENT
		if relevant and excluded[row.var] then
			table.insert(acknowledged, { var = row.var, label = row.label, reason = excluded[row.var], trial = row.trial,
				deltaPercent = row.deltaPercent })
		elseif relevant then
			emit(blockers, "unset_relevant_condition", "medium", row.var, string.format(
				"Config option %s (%s) is unset. Setting it to %s changes %s by %+.2f%%. Enable it only with an in-build source and reported uptime, or pass it in excluded with the reason.",
				row.var, row.label, tostring(row.trial), coverage.metric, row.deltaPercent), row, "set_config")
		end
	end
end

local function exclusions(excluded)
	if excluded == nil then return {} end
	if type(excluded) ~= "table" then U.fail("excluded maps config option names to reasons") end
	for var, reason in pairs(excluded) do
		if type(var) ~= "string" or type(reason) ~= "string" or not reason:find("%S") then
			U.fail("Each excluded config option needs a reason")
		end
	end
	return excluded
end

--- Reports blockers for the main skill choice, open support sockets, gem levels and unset relevant conditions.
--- args.excluded maps a config option to the reason it stays unset, args.tree_reviewed clears the tree reminder
--- and args.quick caps config trials and returns coverage counts without its rows.
function M.build_readiness(args)
	local excluded = exclusions(args.excluded)
	local build, blockers = U.build(), {}
	local rows = playerGroups(POBMCP.auditMechanics())
	local result = { displayState = displayState(build), acknowledged = {} }
	local top = mainSkill(blockers, rows, result.displayState)
	result.sockets, result.gems = sockets(blockers, rows, build), gemLevels(blockers, rows, build)
	local coverage = H.config_coverage({ group = top, cap = args.quick and QUICK_TRIALS or nil })
	conditions(blockers, result.acknowledged, coverage, excluded)
	if args.quick then coverage.set, coverage.unset = nil, nil end
	if args.tree_reviewed ~= true then
		emit(blockers, "tree_not_reviewed", "low", "passive tree",
			"No measured reallocation of the passive tree has been reviewed for this build.", U.null, "passives_rebalance")
	end
	result.configCoverage, result.blockers, result.complete = coverage, blockers, true
	for _, blocker in ipairs(blockers) do
		if BLOCKING[blocker.severity] then result.complete = false end
	end
	return result
end

--- build_readiness for damage_audit. Never throws: a failure comes back as complete = false with the error.
function POBMCP.quickReadiness()
	local ok, result = pcall(M.build_readiness, { quick = true })
	if ok then return result end
	return { complete = false, error = U.clean(type(result) == "table" and result.message or tostring(result)) }
end

return M
