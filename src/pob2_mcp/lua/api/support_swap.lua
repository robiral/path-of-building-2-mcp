--- Support replacement ranking: swapping each socketed support on a full group for compatible candidates.
local U, H = POBMCP.util, POBMCP.handlers
local S, K = POBMCP.groupSockets, POBMCP.supportCommon
local M = {}
local MAX_TRIALS, MAX_SCREEN, DEFAULT_ROWS, MAX_ROWS, REBUILD_TOLERANCE = 40, 150, 10, 40, 0.005

local function fullTarget(build, index)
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
	if used < limit then
		U.fail("%s (group %d) has open support sockets (%d of %d used); call supports_rank without replace",
			first.name, index, used, limit)
	end
	return { index = index, skill = first.name, meta = audit.isMeta, weaponSets = audit.weaponSets,
		sockets = { used = used, limit = limit, open = 0, estimated = estimated } }
end

local function replaceArgs(ctx, pos, supportId)
	local spec = {}
	for key, value in pairs(ctx.spec) do spec[key] = value end
	spec.supports = { unpack(ctx.spec.supports) }
	if pos and supportId then spec.supports[pos] = supportId end
	if ctx.main then
		spec.preserveSecondary = true
		return spec
	end
	return { addGroups = { spec } }
end

local function trial(clone, ctx, pos, supportId)
	local list, main = clone.skillsTab.socketGroupList, clone.mainSocketGroup
	local saved, args = { unpack(list) }, replaceArgs(ctx, pos, supportId)
	local ok, result = pcall(function()
		local gems = H.gems_apply(args)
		if #list ~= #saved or list[ctx.index] == saved[ctx.index] then U.fail("gems_apply rebuilt another group") end
		local after = K.measure(ctx)
		after.warnings = gems.warnings
		return after
	end)
	for index = math.max(#list, #saved), 1, -1 do list[index] = saved[index] end
	clone.mainSocketGroup, clone.calcsTab.input.skill_number = main, main
	if not ok and not (type(result) == "table" and result.pobmcp) then error(result, 0) end
	return ok and result or nil, args, not ok and result.message or nil
end

local function supportGems(group)
	local out = {}
	for gemIndex, gem in ipairs(group.gemList) do
		local data = gem.enabled ~= false and gem.gemData
		if data and data.grantedEffect.support then
			out[#out + 1] = { gemIndex = gemIndex, data = data, gem = gem }
		end
	end
	return out
end

local function fitsReplacing(clone, oldGem, newGem, output)
	local saved = oldGem.enabled
	oldGem.enabled = false
	local ok = POBMCP.attributeBudget.fitsSupport(clone, newGem, output)
	oldGem.enabled = saved
	return ok
end

local function pairsToTry(clone, ctx, existing)
	local limits = POBMCP.gemSockets.bounds({ maxSockets = ctx.sockets.limit })
	local output, found, seen = U.output(), {}, {}
	for _, active in ipairs({ ctx.spec.skill, unpack(ctx.spec.socketedSkills or {}) }) do
		local okList, list = pcall(POBMCP.supportCandidates, { variantId = active, supports = ctx.spec.supports }, limits)
		for _, candidate in ipairs(okList and list or {}) do
			local gem = candidate.gem
			if not seen[gem.id] then
				seen[gem.id] = true
				if candidate.slot then
					local slotInfo = existing[candidate.slot]
					if slotInfo and slotInfo.data.id ~= gem.id and fitsReplacing(clone, slotInfo.gem, gem, output) then
						found[#found + 1] = { pos = candidate.slot, gem = gem, old = slotInfo, rank = candidate.rank or 0 }
					end
				else
					for pos, slotInfo in ipairs(existing) do
						if fitsReplacing(clone, slotInfo.gem, gem, output) then
							found[#found + 1] = { pos = pos, gem = gem, old = slotInfo, rank = candidate.rank or 0 }
						end
					end
				end
			end
		end
	end
	table.sort(found, function(a, b)
		if a.rank ~= b.rank then return a.rank > b.rank end
		if a.gem.Tier ~= b.gem.Tier then return a.gem.Tier > b.gem.Tier end
		if a.pos ~= b.pos then return a.pos < b.pos end
		return a.gem.id < b.gem.id
	end)
	local group = clone.skillsTab.socketGroupList[ctx.index]
	local screened = math.min(#found, MAX_SCREEN)
	for position = 1, screened do
		local pair = found[position]
		local saved = group.gemList[pair.old.gemIndex]
		group.gemList[pair.old.gemIndex] = POBMCP.gemSockets.instance(pair.gem, 1)
		local ok, figure = pcall(function()
			clone.skillsTab:ProcessSocketGroup(group)
			return S.metric(ctx.index).value
		end)
		group.gemList[pair.old.gemIndex] = saved
		pair.figure = ok and figure or nil
	end
	clone.skillsTab:ProcessSocketGroup(group)
	table.sort(found, function(a, b)
		if a.figure ~= b.figure then return (a.figure or -math.huge) > (b.figure or -math.huge) end
		if a.rank ~= b.rank then return a.rank > b.rank end
		return a.gem.id < b.gem.id
	end)
	return found, screened
end

local function rankOne(clone, index, cap, limit)
	local ctx = fullTarget(clone, index)
	POBMCP.groupSpec.describe(clone, ctx)
	U.recalc()
	local before = K.measure(ctx)
	local result = { group = index, skill = ctx.skill, sockets = ctx.sockets, replace = true,
		tested = 0, untested = 0, rows = {}, skipped = {}, warnings = {},
		metric = { group = before.group.metric, main = before.mainMetric },
		before = { group = before.group.value, main = before.main } }
	local baseline, _, reason = trial(clone, ctx, nil, nil)
	if not baseline then
		U.fail("%s (group %d) cannot be re-applied through gems_apply, so no replacement can be ranked: %s",
			ctx.skill, index, reason)
	end
	for _, pair in ipairs({ { baseline.group.value, before.group.value, "group" }, { baseline.main, before.main, "main skill" } }) do
		if math.abs(pair[1] - pair[2]) > REBUILD_TOLERANCE * math.max(math.abs(pair[2]), 1) then
			result.warnings[#result.warnings + 1] = string.format(
				"Rebuilding this group through gems_apply alone moves the %s figure from %s to %s. Rows include that change.",
				pair[3], U.fmt(pair[2]), U.fmt(pair[1]))
		end
	end
	local existing = supportGems(clone.skillsTab.socketGroupList[index])
	local found, screened = pairsToTry(clone, ctx, existing)
	result.screened, result.raising = screened, 0
	for _, pair in ipairs(found) do
		if (pair.figure or 0) > before.group.value then result.raising = result.raising + 1 end
		if result.tested >= cap or #result.rows >= limit then
			result.untested = result.untested + 1
		else
			result.tested = result.tested + 1
			local after, args, failure = trial(clone, ctx, pair.pos, pair.gem.id)
			local entry
			if after then entry, failure = K.row(ctx, before, baseline, pair.gem, after, args) end
			if entry then
				entry.replaces = { support = pair.old.data.name, variantId = pair.old.data.variantId }
				result.rows[#result.rows + 1] = entry
			else
				result.skipped[#result.skipped + 1] = { support = pair.gem.name, reason = failure }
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

--- Ranks replacements across multiple full groups on one build copy within a shared trial budget.
function POBMCP.rankSwaps(groups, perGroup, total, limit)
	return POBMCP.onClone(function(clone)
		local out, spent = {}, 0
		for position, index in ipairs(groups) do
			local cap = math.min(perGroup, total - spent)
			local ok, result = false, "Trial budget spent on stronger groups"
			if cap > 0 then ok, result = pcall(rankOne, clone, index, cap, limit) end
			out[position] = ok and result or { error = K.message(result) }
			spent = spent + (ok and result.tested or 0)
		end
		return out
	end)
end

--- Entry point for supports_rank(group, limit, replace=true).
function M.rank(args)
	local limit = args.limit == nil and DEFAULT_ROWS or args.limit
	if type(limit) ~= "number" or limit % 1 ~= 0 or limit < 1 or limit > MAX_ROWS then
		U.fail("limit must be an integer from 1 to %d", MAX_ROWS)
	end
	fullTarget(U.build(), args.group)
	return POBMCP.onClone(function(clone)
		return rankOne(clone, args.group, MAX_TRIALS, limit)
	end)
end

return M
