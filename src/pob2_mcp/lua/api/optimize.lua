local U, H = POBMCP.util, POBMCP.handlers

local function bound(value, default, limit)
	value = value or default
	if type(value) ~= "number" or value % 1 ~= 0 or value < 1 or value > limit then
		U.fail("Expected an integer between 1 and %d.", limit)
	end
	return value
end

local function better(a, b)
	if a.deficit ~= b.deficit then return a.deficit < b.deficit end
	if a.dps ~= b.dps then return a.dps > b.dps end
	return a.index < b.index
end

local function screen(ctx, choices)
	local search, spec = ctx.coverage, ctx.spec
	search.screened = search.screened + 1
	spec.affixes = choices
	local ok, craft = pcall(POBMCP.crafting.make, spec)
	if not ok then
		if type(craft) ~= "table" or not craft.pobmcp then error(craft, 0) end
		search.unsupported = search.unsupported + 1
		return
	end
	local item = new("Item"):Item(craft.raw)
	if (item.requirements.level or 0) > ctx.level then
		search.overLevel = search.overLevel + 1
		return
	end
	local output = ctx.calculate({ repSlotName = ctx.slot, repItem = item })
	local deficit = 0
	for _, key in ipairs(ctx.keys) do
		local minimum = ctx.floors[key]
		deficit = deficit + math.max(0, minimum - (output[key] or -math.huge)) / math.max(1, math.abs(minimum))
	end
	local row = { craft = craft, choices = choices, deficit = deficit, index = search.screened,
		dps = output.CombinedDPS or output.TotalDPS or 0 }
	table.insert(ctx.rows, row)
	return row
end

local function shortlist(ctx, pool)
	local spec, search = ctx.spec, ctx.coverage
	local chosen = spec.affixes
	if #chosen > 0 then screen(ctx, chosen) end
	while #chosen < search.maxAffixes and search.screened < search.limit do
		local seen, best = {}, nil
		for _, mod in ipairs(pool.mods) do
			if not seen[mod.group] then
				if search.screened == search.limit then break end
				seen[mod.group] = true
				local choices = { unpack(chosen) }
				table.insert(choices, { id = mod.id, roll = 0.5 })
				local row = screen(ctx, choices)
				if row and (not best or better(row, best)) then best = row end
			end
		end
		if not best then break end
		chosen = best.choices
		spec.affixes = chosen
		if #chosen < search.maxAffixes and search.screened < search.limit then
			pool = POBMCP.pools.list(spec)
		end
	end
	table.sort(ctx.rows, better)
	search.truncated = search.screened >= search.limit or #ctx.rows > search.finalistLimit
		or search.eligibleMods > 0 and search.maxAffixes > search.mandatory
end

local function trial(ctx, raw)
	local build, history = U.build(), U.history
	local ok, report = pcall(function()
		H.assembly_apply({ equipment = { items = { { slot = ctx.slot, raw = raw } } } })
		return H.combat_report({ enemy = "boss", floors = ctx.floors })
	end)
	U.main().modes.BUILD, U.history = build, history
	if ok then return report end
	if type(report) == "table" and report.pobmcp then return nil, report.message end
	error(report, 0)
end

local function reject(report, baseline)
	if #report.floorFailures > 0 then return table.concat(report.floorFailures, ", ") end
	if report.states[1].skill ~= baseline.states[1].skill then return "Main skill changed" end
	if not report.sustainKnown or report.sustainedDPS <= 0 then return "Unverified sustain" end
	if report.sustainedDPS <= baseline.sustainedDPS then return "No sustained gain" end
end

local function deltas(before, after)
	local result = { sustainedDPS = after.sustainedDPS - before.sustainedDPS,
		burstDPS = after.burstDPS - before.burstDPS }
	local initial, final = before.states[1].native, after.states[1].native
	for key, value in pairs(final) do
		if type(value) == "number" and type(initial[key]) == "number" then
			result[key] = value - initial[key]
		end
	end
	return result
end

local function compare(ctx)
	local baseline = H.combat_report({ enemy = "boss", floors = ctx.floors })
	local result = { improved = false, slot = ctx.slot, floors = ctx.floors, baseline = baseline,
		measured = U.null, coverage = ctx.coverage, trials = {}, acquisition = "unknown" }
	if not baseline.sustainKnown or U.mainSkillProblem() then
		result.reason = "Cannot verify baseline skill or sustain"
		return result
	end
	for i = 1, math.min(#ctx.rows, ctx.coverage.finalistLimit) do
		local craft = ctx.rows[i].craft
		local report, reason = trial(ctx, craft.raw)
		if report then reason = reject(report, baseline) end
		result.trials[i] = { affixes = craft.affixes, reason = reason, feasible = not reason,
			sustainedDPS = report and report.sustainedDPS, burstDPS = report and report.burstDPS }
		if not reason and (not result.improved or report.sustainedDPS > result.measured.sustainedDPS) then
			result.improved, result.measured = true, report
			result.raw, result.affixes = craft.raw, craft.affixes
			result.deltas = deltas(baseline, report)
		end
	end
	ctx.coverage.measured = #result.trials
	if not result.improved then result.reason = "No verified sustained gain among finalists" end
	return result
end

function POBMCP.optimize(args)
	local build = U.build()
	local tab, level = build.itemsTab, build.characterLevel
	local slot = tab.slots[args.slot]
	if not slot or slot.inactive or slot.nodeId or not slot.shown() then
		U.fail("Unknown or inactive equipment slot '%s'", tostring(args.slot))
	end
	local base = POBMCP.pools.resolve(args.base)
	if not tab:IsItemValidForSlot({ type = base.type, base = base, baseName = base.name }, args.slot) then
		U.fail("Invalid base for '%s'", args.slot)
	end
	if base.variantList and not base.variantList[args.variant] or not base.variantList and args.variant then
		U.fail("Check base variant with get_implicits.")
	end
	local spec = { base = base.id, rarity = args.rarity or "rare", item_level = args.item_level,
		variant = args.variant, affixes = args.affixes or {} }
	local pool = POBMCP.pools.list(spec)
	local maximum = bound(args.max_affixes, pool.limits.total, pool.limits.total)
	if #spec.affixes > maximum then U.fail("Mandatory affixes exceed max_affixes.") end
	local floors = { Life = 10 * level, FireResist = 0, ColdResist = 0, LightningResist = 0 }
	for key, value in pairs(args.floors or {}) do floors[key] = value end
	local coverage = { limit = bound(args.max_trials, 60, 100), finalistLimit = bound(args.finalists, 3, 5),
		eligibleMods = #pool.mods, mandatory = #spec.affixes, maxAffixes = maximum, screened = 0,
		unsupported = 0, overLevel = 0, measured = 0, exhaustive = false,
		method = "Greedy floor deficit then CombinedDPS, highest eligible level per group at midpoint rolls" }
	local ctx = { spec = spec, coverage = coverage, slot = args.slot, rows = {}, level = level,
		floors = floors, keys = U.sortedKeys(floors), calculate = build.calcsTab:GetMiscCalculator() }
	shortlist(ctx, pool)
	return compare(ctx)
end

return { optimize_item = POBMCP.optimize }
