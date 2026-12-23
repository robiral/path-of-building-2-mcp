--- Support ranking: what each compatible support adds in a socket group's first open socket.
local U, H = POBMCP.util, POBMCP.handlers
local S = POBMCP.groupSockets
local M = {}
local MAX_TRIALS, MAX_SCREEN, DEFAULT_ROWS, MAX_ROWS, REBUILD_TOLERANCE = 40, 150, 10, 40, 0.005
local ATTRIBUTES = { "Str", "Dex", "Int" }

local function message(err)
	return U.clean(type(err) == "table" and err.message or tostring(err))
end

local function target(build, index)
	if type(index) ~= "number" or index % 1 ~= 0 or index < 1 then U.fail("group must be a socket group number") end
	local audit = POBMCP.auditMechanics().groups[index]
	if not audit then U.fail("Unknown socket group %d", index) end
	local first = audit.socketedActives[1]
	if not (audit.enabled and audit.source == U.null and first and audit.weaponSets[1]) then
		U.fail("Socket group %d is not an enabled player skill group", index)
	end
	if audit.noSupports or first.cannotBeSupported then U.fail("%s (group %d) cannot be supported", first.name, index) end
	local limit, estimated = S.limit(build)
	local used = S.used(audit)
	if used >= limit then
		U.fail("%s (group %d) has no open support socket: %d of %d used", first.name, index, used, limit)
	end
	return { index = index, skill = first.name, meta = audit.isMeta, weaponSets = audit.weaponSets,
		sockets = { used = used, limit = limit, open = limit - used, estimated = estimated } }
end

-- WHY: rows must reproduce when applied, so the group is described the way gems_apply rebuilds it.
local function describe(build, ctx)
	local group = build.skillsTab.socketGroupList[ctx.index]
	local spec = { supports = {}, socketedSkills = ctx.meta and {} or nil, count = group.groupCount or 1,
		includeInFullDPS = group.includeInFullDPS == true, label = group.label ~= "" and group.label or nil }
	for _, gem in ipairs(group.gemList) do
		local data = gem.enabled ~= false and gem.gemData
		if data and data.grantedEffect.support then
			table.insert(spec.supports, data.id)
		elseif data and not spec.skill then
			spec.skill, spec.gemLevel = data.id, gem.level
			spec.quality = math.max(0, math.min(23, math.floor(gem.quality or 0)))
		elseif data and ctx.meta then
			table.insert(spec.socketedSkills, data.id)
		else
			U.fail("%s (group %d) holds a disabled, unknown or second skill gem that gems_apply would drop", ctx.skill, ctx.index)
		end
	end
	if not spec.skill then U.fail("%s (group %d) has no active skill gem", ctx.skill, ctx.index) end
	if group.set1 == false or group.set2 == false or group.set3 == false then spec.weaponSets = ctx.weaponSets end
	ctx.spec, ctx.main = spec, ctx.index == build.mainSocketGroup
end

local function applyArgs(ctx, support)
	local spec = {}
	for key, value in pairs(ctx.spec) do spec[key] = value end
	spec.supports = { unpack(ctx.spec.supports) }
	if support then table.insert(spec.supports, support) end
	if ctx.main then
		spec.preserveSecondary = true
		return spec
	end
	return { addGroups = { spec } }
end
POBMCP.groupSpec = { describe = describe, applyArgs = applyArgs }

local function measure(ctx)
	local output, gaps = U.output(), {}
	local name, value = POBMCP.damageMetric(output, U.env().player.mainSkill)
	for _, key in ipairs(ATTRIBUTES) do gaps[key] = math.max(0, (output["Req" .. key] or 0) - (output[key] or 0)) end
	return { group = S.metric(ctx.index), main = value or 0, mainMetric = name, gaps = gaps }
end

-- SAFETY: every trial runs on the clone and puts the clone's socket groups back, also when gems_apply fails.
local function trial(clone, ctx, support)
	local list, main = clone.skillsTab.socketGroupList, clone.mainSocketGroup
	local saved, args = { unpack(list) }, applyArgs(ctx, support)
	local ok, result = pcall(function()
		local gems = H.gems_apply(args)
		if #list ~= #saved or list[ctx.index] == saved[ctx.index] then U.fail("gems_apply rebuilt another group") end
		local after = measure(ctx)
		after.warnings = gems.warnings
		return after
	end)
	for index = math.max(#list, #saved), 1, -1 do list[index] = saved[index] end
	clone.mainSocketGroup, clone.calcsTab.input.skill_number = main, main
	if not ok and not (type(result) == "table" and result.pobmcp) then error(result, 0) end
	return ok and result or nil, args, not ok and result.message or nil
end

local function requirements(gem)
	local first = gem.grantedEffect.levels[1]
	local level = first.levelRequirement or 0
	return { level = level, spirit = first.spiritReservationFlat or 0,
		Str = calcLib.getGemStatRequirement(level, gem.reqStr or 0, true),
		Dex = calcLib.getGemStatRequirement(level, gem.reqDex or 0, true),
		Int = calcLib.getGemStatRequirement(level, gem.reqInt or 0, true) }
end

-- WHY: the name-tag order from supportCandidates does not follow damage, so one single-skill calculation per
-- candidate orders them and the capped gems_apply trials go to the strongest.
local function screen(clone, ctx, found)
	local group = clone.skillsTab.socketGroupList[ctx.index]
	local screened = math.min(#found, MAX_SCREEN)
	for position = 1, screened do
		table.insert(group.gemList, POBMCP.gemSockets.instance(found[position].gem, 1))
		local ok, figure = pcall(function()
			clone.skillsTab:ProcessSocketGroup(group)
			return S.metric(ctx.index).value
		end)
		table.remove(group.gemList)
		found[position].figure = ok and figure or nil
	end
	clone.skillsTab:ProcessSocketGroup(group)
	return screened
end

local function candidates(clone, ctx, skipped)
	local limits = POBMCP.gemSockets.bounds({ maxSockets = ctx.sockets.limit })
	local found, seen, failure = {}, {}, nil
	for _, active in ipairs({ ctx.spec.skill, unpack(ctx.spec.socketedSkills or {}) }) do
		local ok, list, traps = pcall(POBMCP.supportCandidates, { variantId = active, supports = ctx.spec.supports }, limits)
		if not ok then failure = failure or message(list) end
		for _, trap in ipairs(ok and traps or {}) do
			if not seen[trap.name] then table.insert(skipped, { support = trap.name, reason = trap.reason }) end
			seen[trap.name] = true
		end
		for _, candidate in ipairs(ok and list or {}) do
			local gem = candidate.gem
			if not seen[gem.id] and candidate.slot then
				table.insert(skipped, { support = gem.name, reason = "Shares a family with a socketed support" })
			elseif not seen[gem.id] and not POBMCP.attributeBudget.fitsSupport(clone, gem, U.output()) then
				table.insert(skipped, { support = gem.name, reason = "Support attribute requirement unmet" })
			elseif not seen[gem.id] then
				table.insert(found, candidate)
			end
			seen[gem.id] = true
		end
	end
	if not found[1] and failure then U.fail("No support candidates for %s (group %d): %s", ctx.skill, ctx.index, failure) end
	local function order(a, b)
		if a.rank ~= b.rank then return a.rank > b.rank end
		if a.gem.Tier ~= b.gem.Tier then return a.gem.Tier > b.gem.Tier end
		return a.gem.id < b.gem.id
	end
	table.sort(found, order)
	local screened = screen(clone, ctx, found)
	table.sort(found, function(a, b)
		if a.figure ~= b.figure then return (a.figure or -math.huge) > (b.figure or -math.huge) end
		return order(a, b)
	end)
	return found, screened
end

local function row(ctx, before, baseline, gem, after, args)
	for _, key in ipairs(ATTRIBUTES) do
		if after.gaps[key] > before.gaps[key] then return nil, "Raises the unmet " .. key .. " requirement" end
	end
	local known, warnings = {}, {}
	for _, warning in ipairs(baseline.warnings) do known[warning] = true end
	for _, warning in ipairs(after.warnings) do
		if not known[warning] then table.insert(warnings, warning) end
	end
	if after.group.metric ~= before.group.metric then
		table.insert(warnings, "Group figure changed from " .. before.group.metric .. " to " .. after.group.metric)
	end
	return { support = gem.name, variantId = gem.variantId, tier = gem.Tier, qol = POBMCP.supportGuard.qolTag(gem),
		groupDelta = after.group.value - before.group.value, mainDelta = after.main - before.main,
		groupValue = after.group.value, mainValue = after.main, requirements = requirements(gem),
		warnings = warnings, apply = args }
end
POBMCP.supportCommon = { message = message, measure = measure, requirements = requirements, row = row }
local SWAP = dofile(POBMCP_API_DIR .. "/support_swap.lua")

local function rank(clone, index, cap, limit)
	local ctx = target(clone, index)
	describe(clone, ctx)
	U.recalc()
	local before = measure(ctx)
	local result = { group = index, skill = ctx.skill, sockets = ctx.sockets, tested = 0, untested = 0, rows = {},
		skipped = {}, warnings = {}, metric = { group = before.group.metric, main = before.mainMetric },
		before = { group = before.group.value, main = before.main } }
	local baseline, _, reason = trial(clone, ctx, nil)
	if not baseline then
		U.fail("%s (group %d) cannot be re-applied through gems_apply, so no support can be ranked: %s", ctx.skill, index, reason)
	end
	for _, pair in ipairs({ { baseline.group.value, before.group.value, "group" }, { baseline.main, before.main, "main skill" } }) do
		if math.abs(pair[1] - pair[2]) > REBUILD_TOLERANCE * math.max(math.abs(pair[2]), 1) then
			table.insert(result.warnings, string.format(
				"Rebuilding this group through gems_apply alone moves the %s figure from %s to %s. Rows include that change.",
				pair[3], U.fmt(pair[2]), U.fmt(pair[1])))
		end
	end
	local found, screened = candidates(clone, ctx, result.skipped)
	result.screened, result.raising = screened, 0
	for _, candidate in ipairs(found) do
		if (candidate.figure or 0) > before.group.value then result.raising = result.raising + 1 end
		if result.tested >= cap or #result.rows >= limit then
			result.untested = result.untested + 1
		else
			result.tested = result.tested + 1
			local after, args, failure = trial(clone, ctx, candidate.gem.id)
			local entry
			if after then entry, failure = row(ctx, before, baseline, candidate.gem, after, args) end
			if entry then
				table.insert(result.rows, entry)
			else
				table.insert(result.skipped, { support = candidate.gem.name, reason = failure })
			end
		end
	end
	table.sort(result.rows, function(a, b)
		if a.groupDelta ~= b.groupDelta then return a.groupDelta > b.groupDelta end
		if a.mainDelta ~= b.mainDelta then return a.mainDelta > b.mainDelta end
		return a.support < b.support
	end)
	return result
end

--- Ranks several groups on one copy of the build within a shared trial budget.
--- A group that cannot be ranked comes back as { error = message } instead of failing the caller.
function POBMCP.rankSupports(groups, perGroup, total, limit)
	return POBMCP.onClone(function(clone)
		local out, spent = {}, 0
		for position, index in ipairs(groups) do
			local cap = math.min(perGroup, total - spent)
			local ok, result = false, "Trial budget spent on stronger groups"
			if cap > 0 then ok, result = pcall(rank, clone, index, cap, limit) end
			out[position] = ok and result or { error = message(result) }
			spent = spent + (ok and result.tested or 0)
		end
		return out
	end)
end

--- Ranks compatible supports for the group's first open socket on a copy of the build by the group's own damage
--- figure, then the main skill's. screened counts candidates ordered by a single-skill calculation, tested the
--- gems_apply trials behind the rows (at most 40), untested the candidates left once args.limit rows were measured
--- and raising the screened candidates above the current figure. Each row's apply holds the gems_apply arguments
--- that reproduce it.
function M.supports_rank(args)
	if args.replace == true then return SWAP.rank(args) end
	local limit = args.limit == nil and DEFAULT_ROWS or args.limit
	if type(limit) ~= "number" or limit % 1 ~= 0 or limit < 1 or limit > MAX_ROWS then
		U.fail("limit must be an integer from 1 to %d", MAX_ROWS)
	end
	target(U.build(), args.group)
	return POBMCP.onClone(function(clone)
		return rank(clone, args.group, MAX_TRIALS, limit)
	end)
end

return M
