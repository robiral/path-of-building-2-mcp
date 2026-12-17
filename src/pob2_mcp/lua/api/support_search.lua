local H = POBMCP.handlers
local maxTrials = 16

local function qolList(candidates)
	local guard = POBMCP.supportGuard
	local out = {}
	if not guard then return out end
	for _, candidate in ipairs(candidates) do
		local tag = guard.qolTag(candidate.gem)
		if tag then
			table.insert(out, { name = candidate.gem.name, tag = tag, tier = candidate.gem.Tier })
		end
	end
	table.sort(out, function(a, b) return a.name < b.name end)
	return out
end

local function trial(args, measure)
	local ok, gems = pcall(H.gems_apply, args)
	if not ok then
		if type(gems) ~= "table" or not gems.pobmcp then error(gems, 0) end
		return
	end
	return measure(args)
end

return function(args, best, gems, measure)
	local selection = gems.groups[1]
	local candidates, excludedTraps = POBMCP.supportCandidates(selection, gems.limits)
	local search = {
		considered = #candidates, tested = 0, baselineDPS = best.combat.sustainedDPS,
		excludedTraps = excludedTraps or {}, qolSupports = qolList(candidates),
	}
	local winner = selection.supports
	local slots = math.min(#winner + 1, gems.limits.slots)
	for _, candidate in ipairs(candidates) do
		if search.tested >= maxTrials then break end
		for slot = candidate.slot or slots, candidate.slot or 1, -1 do
			if search.tested >= maxTrials then break end
			args.supports = { unpack(selection.supports) }
			args.supports[slot] = candidate.gem.name
			search.tested = search.tested + 1
			local result = trial(args, measure)
			if result and #result.failures == 0 and result.skill == best.skill
				and (#best.failures > 0 or result.combat.sustainedDPS > best.combat.sustainedDPS) then
				best, winner = result, args.supports
			end
		end
	end
	args.supports = winner
	best.gems = H.gems_apply(args)
	search.selectedDPS = best.combat.sustainedDPS
	best.supportSearch = search
	return best
end
