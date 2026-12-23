--- Finish gates: what still keeps the active build from being presented as done.
local U, H = POBMCP.util, POBMCP.handlers
local A = dofile(POBMCP_API_DIR .. "/readiness_ack.lua")
local S = dofile(POBMCP_API_DIR .. "/readiness_structure.lua")
local G = dofile(POBMCP_API_DIR .. "/readiness_gems.lua")
local GAPS = dofile(POBMCP_API_DIR .. "/gaps.lua")
local M = {}
local MAIN_MARGIN, CONDITION_PERCENT, QUICK_TRIALS = 1.05, 1, 40
local FULL_SOCKET_LEVEL, FULL_SOCKETS = 90, 5
local RANK_TRIALS, RANK_BUDGET, RANK_ROWS, PROBE_MARGIN = 6, 30, 3, 1.01
local BLOCKING = { high = true, medium = true }

local function message(err)
	return U.clean(type(err) == "table" and err.message or tostring(err))
end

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

local function usedSockets(group)
	return group.isMeta and group.nonBaseGemCount or #group.socketedSupports
end
POBMCP.groupSockets = { limit = socketLimit, used = usedSockets, metric = groupMetric }

local function sockets(blockers, rows, build)
	local limit, estimated = socketLimit(build)
	local out, room = {}, nil
	for _, row in ipairs(rows) do
		local group = row.audit
		if not group.noSupports and not group.socketedActives[1].cannotBeSupported then
			local used = usedSockets(group)
			local entry = { group = group.index, skill = row.metric.skill, meta = group.isMeta, used = used, limit = limit,
				open = math.max(0, limit - used), estimated = estimated, value = row.metric.value }
			table.insert(out, entry)
			if used < limit then
				room = room or G.room(build)
				local severity = G.socketRoom(entry, build, group, room)
				emit(blockers, "open_support_sockets", severity, entry.skill, string.format(
					"%s (group %d) uses %d of %d %ssockets, leaving %d open.", tostring(entry.skill), entry.group, used,
					limit, estimated and "estimated " or "", entry.open), entry, "supports_rank")
			end
		end
	end
	return out
end

-- WHY: the strongest groups are ranked first, so the shared trial budget goes where a support matters most.
local function rankOpen(entries)
	local open, groups, spent = {}, {}, 0
	for _, entry in ipairs(entries) do
		if entry.open > 0 and entry.value > 0 then
			table.insert(open, entry)
		elseif entry.open > 0 then
			entry.candidates, entry.candidatesReason = {}, "This group shows no damage figure to rank supports by"
		end
	end
	table.sort(open, function(a, b)
		if a.value ~= b.value then return a.value > b.value end
		return a.group < b.group
	end)
	for index, entry in ipairs(open) do groups[index] = entry.group end
	if not open[1] then return spent end
	local ok, ranked = pcall(POBMCP.rankSupports, groups, RANK_TRIALS, RANK_BUDGET, RANK_ROWS)
	for index, entry in ipairs(open) do
		local result = ok and ranked[index] or { error = message(ranked) }
		entry.candidates, entry.candidatesReason, entry.untested = result.rows or {}, result.error, result.untested
		spent = spent + (result.tested or 0)
	end
	return spent
end

local function weakSupports(blockers, entries, displayState, budget)
	local full, groups = {}, {}
	for _, entry in ipairs(entries) do
		if entry.open == 0 and entry.value > 0 then table.insert(full, entry) end
	end
	if not full[1] or budget <= 0 then return end
	table.sort(full, function(a, b) return a.value ~= b.value and a.value > b.value or a.group < b.group end)
	for index, entry in ipairs(full) do groups[index] = entry.group end
	local ok, ranked = pcall(POBMCP.rankSwaps, groups, RANK_TRIALS, budget, 1)
	local mainValue = type(displayState.value) == "number" and displayState.value or 0
	for index, entry in ipairs(full) do
		local row = ok and ranked[index] and ranked[index].rows and ranked[index].rows[1]
		if row and (row.groupDelta >= entry.value * 0.01 or (mainValue > 0 and row.mainDelta >= mainValue * 0.01)) then
			emit(blockers, "weak_support", "medium", row.replaces.support, string.format(
				"Replacing %s with %s in %s (group %d) raises group damage by %+.2f and main damage by %+.2f.",
				row.replaces.support, row.support, entry.skill, entry.group, row.groupDelta, row.mainDelta),
				{ group = entry.group, skill = entry.skill, replaces = row.replaces, support = row.support,
					variantId = row.variantId, groupDelta = row.groupDelta, mainDelta = row.mainDelta,
					apply = row.apply }, "supports_rank")
		end
	end
end

-- WHY: the probe reports swaps that cost no defence, so a balanced build is not told to trade survival for damage.
local function heldDefences()
	local floors, output = {}, U.output()
	for _, key in ipairs(POBMCP.passiveDefences) do
		local value = output[key]
		if type(value) == "number" and value == value and math.abs(value) < math.huge then floors[key] = value end
	end
	return floors
end

local function passiveProbe(blockers, args)
	if args.quick or args.tree_reviewed == true then
		return { ran = false, reason = args.quick and "quick" or "tree_reviewed" }
	end
	local ok, proposal = pcall(H.passives_rebalance, { floors = heldDefences() })
	if not ok then return { ran = false, reason = "failed", error = message(proposal) } end
	if proposal.after > proposal.before * PROBE_MARGIN then
		emit(blockers, "profitable_passive_swaps", "medium", "passive tree", string.format(
			"Moving %d passive points raises %s from %s to %s without lowering the held defences in detail.floors. Review detail.remove and detail.add.",
			proposal.pointsMoved, proposal.metric, U.fmt(proposal.before), U.fmt(proposal.after)), proposal,
			"passives_rebalance")
	elseif not proposal.complete then
		emit(blockers, "passive_search_incomplete", "medium", "passive tree", string.format(
			"The passive rebalance probe stopped incomplete after %d trials without finding a proposal. Run passives_rebalance or set tree_reviewed=true after reviewing.",
			proposal.tested), proposal, "passives_rebalance")
	end
	return { ran = true, before = proposal.before, after = proposal.after, tested = proposal.tested,
		complete = proposal.complete }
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

local function unmodelled(blockers, build)
	for _, gap in ipairs(GAPS.inspect(build, U.env())) do
		if gap.code == "unmapped_skill_stat" or gap.code == "unparsed_passive" then
			emit(blockers, "unmodelled_mechanic", "medium", gap.subject, gap.summary,
				{ code = gap.code, skillId = gap.detail.skillId, nodeId = gap.detail.nodeId,
					stats = gap.detail.stats, unparsedLines = gap.detail.unparsedLines }, "damage_audit")
		end
	end
end

local function hiddenConfigs(blockers)
	for _, row in ipairs(POBMCP.configOptions.hiddenSet()) do
		emit(blockers, "config_not_shown", "medium", row.var, string.format(
			"Config option %s (%s) is set to %s while PoB hides it for the active build.",
			row.var, row.label, tostring(row.current)), row, "set_config")
	end
end

--- Reports blockers for the main skill choice, open support sockets, gem levels, unset relevant conditions and
--- profitable passive swaps. blockerIds holds one id per blockers row, index for index. args.acknowledge maps such
--- an id to the reason that blocker stays and args.excluded maps a config option to the reason it stays unset:
--- both move the blocker to acknowledged. args.tree_reviewed skips the passive swap probe and args.quick caps
--- config trials, returns coverage counts without its rows and runs neither the probe nor the support ranking
--- attached to open sockets as detail.candidates.
function M.build_readiness(args)
	local excluded, ids = A.read(args)
	local build, blockers = U.build(), {}
	local rows = playerGroups(POBMCP.auditMechanics())
	local result = { displayState = displayState(build), acknowledged = {} }
	S.emit(blockers, build, emit)
	unmodelled(blockers, build)
	hiddenConfigs(blockers)
	local top = mainSkill(blockers, rows, result.displayState)
	result.sockets, result.gems = sockets(blockers, rows, build), gemLevels(blockers, rows, build)
	if not args.quick then
		local spent = rankOpen(result.sockets)
		weakSupports(blockers, result.sockets, result.displayState, RANK_BUDGET - spent)
		G.trialGems(result.gems)
	end
	local coverage = H.config_coverage({ group = top, cap = args.quick and QUICK_TRIALS or nil })
	conditions(blockers, result.acknowledged, coverage, excluded)
	if args.quick then coverage.set, coverage.unset = nil, nil end
	result.passiveProbe = passiveProbe(blockers, args)
	result.blockers, result.blockerIds = A.settle(blockers, result.acknowledged, ids)
	result.configCoverage, result.complete = coverage, true
	for _, blocker in ipairs(result.blockers) do
		if BLOCKING[blocker.severity] then result.complete = false end
	end
	return result
end

--- build_readiness for damage_audit. Never throws: a failure comes back as complete = false with the error.
function POBMCP.quickReadiness()
	local ok, result = pcall(M.build_readiness, { quick = true })
	if ok then return result end
	return { complete = false, error = message(result) }
end

return M
