local U, H = POBMCP.util, POBMCP.handlers

local function equipped(locked)
	local gear = { items = {}, warnings = {} }
	for _, row in ipairs(H.equipment_slots().slots) do
		if row.item ~= U.null then
			row.item.source = locked[row.slot] and "supplied" or "hypothetical"
			table.insert(gear.items, row.item)
		end
	end
	return gear
end

local function affixLimit(args)
	if args.maxAffixes ~= nil then return args.maxAffixes end
	local stage = args.stage or 7
	if stage >= 9 then return 6 end
	if stage == 8 then return 5 end
	if stage == 7 and (args.budgetMode == "capped" or args.budgetMode == "unlimited") then return 6 end
	return stage >= 4 and 4 or 3
end

local function screen(args, item, best, locked, measure)
	local slot = item.slot
	local itemLevel = args.itemLevel or args.level
	local row = { slot = slot, base = item.base, itemLevel = itemLevel, accepted = false,
		baselineDPS = best.combat.sustainedDPS, recheckedDPS = best.combat.sustainedDPS }
	local ok, search = pcall(POBMCP.optimize, { slot = slot, base = item.baseId, item_level = itemLevel,
		max_affixes = affixLimit(args),
		floors = args.floors, generation = true, max_trials = args.trialLimit, finalists = args.finalistLimit })
	if not ok then
		if type(search) ~= "table" or not search.pobmcp then error(search, 0) end
		row.reason = search.message
		return row, best
	end
	row.coverage, row.trials = search.coverage, search.trials
	if locked or not search.improved then
		row.reason = locked and "Retained accepted offer" or search.reason
		return row, best
	end
	local build, history = U.build(), U.history
	local valid, candidate = pcall(function()
		H.assembly_apply({ equipment = { items = { { slot = slot, raw = search.raw } } } })
		local result = measure(args)
		if #result.failures > 0 or result.skill ~= best.skill or result.active ~= args.name
			or result.combat.sustainedDPS ~= search.measured.sustainedDPS
			or result.combat.sustainedDPS < row.baselineDPS
			or result.combat.sustainedDPS == row.baselineDPS and search.defenceGain <= 0 then
			U.fail("Failed equipment or sustained gain recheck")
		end
		return result
	end)
	if not valid then
		U.main().modes.BUILD, U.history = build, history
		if type(candidate) ~= "table" or not candidate.pobmcp then error(candidate, 0) end
		row.reason = candidate.message
		return row, best
	end
	row.accepted, row.affixes = true, {}
	for i, affix in ipairs(search.affixes) do
		row.affixes[i] = { id = affix.id, roll = affix.roll }
	end
	row.recheckedDPS, row.defenceGain = candidate.combat.sustainedDPS, search.defenceGain
	return row, candidate
end

local function utilities(args)
	local plan = POBMCP.utilitySlots(args)
	for _, item in ipairs(plan.recommendations) do
		item.raw, item.seedAffixes, item.requirements = nil, nil, nil
		if args.includeUtilities then item.affixes = nil end
	end
	plan.items = nil
	return plan
end

local function finish(args, best, initial, selectSupports)
	local build, history = U.build(), U.history
	local result = U.transaction("recheck supports", function() return selectSupports(args) end, true)
	if #best.failures == 0 and (#result.failures > 0 or result.combat.sustainedDPS < best.combat.sustainedDPS) then
		U.main().modes.BUILD, U.history = build, history
		best.gems, best.trials, best.supportSearch = initial.gems, initial.trials, initial.supportSearch
		best.supportSearch.selectedDPS = best.combat.sustainedDPS
		best.supportSearch.retained = initial.gems.groups[1]
		best.gems.combinedDPS = U.output().CombinedDPS
		best.gems.spiritUnreserved = U.output().SpiritUnreserved
		return best
	end
	return result
end

return function(measure, selectSupports, reservations)
	return function(args, initial, gear)
		if reservations and reservations.reset() then initial = selectSupports(args) end
		local locked, rows, legacy, best = {}, {}, nil, initial
		for _, slot in ipairs(args.lockedSlots or {}) do locked[slot] = true end
		gear = gear or equipped(locked)
		for _, item in ipairs(gear.items) do
			if item.type ~= "Flask" and item.type ~= "Charm" and item.type ~= "Jewel" then
				local row, candidate = screen(args, item, best, locked[item.slot], measure)
				table.insert(rows, row)
				if not legacy or not legacy.accepted or row.accepted and
					(row.recheckedDPS > row.baselineDPS or legacy.recheckedDPS == legacy.baselineDPS) then
					legacy = row
				end
				best = candidate
			end
		end
		local plan = utilities(args)
		if args.includeUtilities then
			local withUtilities = measure(args)
			if #best.failures == 0 and (#withUtilities.failures > 0 or withUtilities.skill ~= best.skill
				or withUtilities.combat.sustainedDPS < best.combat.sustainedDPS) then
				U.fail("Utility equipment failed stage recheck")
			end
			best = withUtilities
		end
		local result = finish(args, best, initial, selectSupports)
		if reservations then reservations.search(args, result, measure) end
		result.utilities = plan
		result.equipment = equipped(locked)
		result.equipment.warnings = gear.warnings
		result.baselineDPS = initial.combat.sustainedDPS
		result.optimizations = rows
		if legacy then
			result.optimization = {}
			for key, value in pairs(legacy) do result.optimization[key] = value end
			result.optimization.recheckedDPS = result.combat.sustainedDPS
			for _, row in ipairs(rows) do row.trials = nil end
		end
		return result
	end
end
