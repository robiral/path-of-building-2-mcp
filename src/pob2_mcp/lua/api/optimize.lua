local U, H = POBMCP.util, POBMCP.handlers

local function bound(value, default, limit)
	value = value or default
	if type(value) ~= "number" or value % 1 ~= 0 or value < 1 or value > limit then
		U.fail("Expected an integer between 1 and %d.", limit)
	end
	return value
end

local defences = { "Life", "EnergyShield", "Armour", "Evasion", "FireResist", "ColdResist",
	"LightningResist", "ChaosResist", "BlockChance", "PhysicalMaximumHitTaken", "FireMaximumHitTaken",
	"ColdMaximumHitTaken", "LightningMaximumHitTaken", "ChaosMaximumHitTaken" }

local function defenceGain(output, baseline)
	local gain = 0
	for _, key in ipairs(defences) do
		local before, after = baseline[key] or 0, output[key] or 0
		if after < before then return -1 end
		if after > before then gain = gain + (after - before) / math.max(1, math.abs(before)) end
	end
	return gain
end

local function pacedDamage(output, damage)
	if (output.SpiritUnreserved or 0) < 0 then return 0 end
	for _, key in ipairs({ "Str", "Dex", "Int" }) do
		if (output[key] or 0) < (output["Req" .. key] or 0) then return 0 end
	end
	local rate = output.ManaPerSecondCost or 0
	local recovery = output.NetManaRegen or output.ManaRegenRecovery or output.ManaRegen or 0
	if rate <= 0 then return damage end
	return damage * math.min(1, math.max(0, recovery) / rate)
end

local function better(a, b)
	if a.deficit ~= b.deficit then return a.deficit < b.deficit end
	if a.dps ~= b.dps then return a.dps > b.dps end
	if a.defence ~= b.defence then return a.defence > b.defence end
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
	local output = ctx.calculate({ repSlotName = ctx.slot, repItem = item }, not ctx.generation)
	local deficit = 0
	for _, key in ipairs(ctx.keys) do
		local minimum = ctx.floors[key]
		local value = output[key] or -math.huge
		if value < minimum then
			deficit = deficit + (minimum - value) / math.max(1, math.abs(minimum))
		end
	end
	local row = { craft = craft, choices = choices, deficit = deficit, index = search.screened,
		dps = output.CombinedDPS or output.TotalDPS or 0 }
	if ctx.generation then
		row.dps = pacedDamage(output, row.dps)
		row.defence = defenceGain(output, ctx.initial)
	end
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
end

local scaling = dofile(POBMCP_API_DIR .. "/scaling.lua")
local priorities = {
	"IncreasedLife", "WandMoreSpellDamage", "FocusMoreSpellDamage", "LocalPhysicalDamagePercent",
	"LocalPhysicalDamage", "LocalLightningDamage", "PhysicalDamage", "LightningDamage", "ColdDamage",
	"SpellDamage", "DamageGainedAsLightning", "DamageGainedAsCold", "IncreasedAttackSpeed",
	"LocalIncreasedAttackSpeed", "IncreasedCastSpeed", "ManaRegeneration", "IncreasedMana",
	"AllResistances", "FireResistance", "ColdResistance", "LightningResistance", "ChaosResistance",
	"CriticalStrikeChance", "LocalCriticalStrikeChance", "SpellCriticalStrikeChance", "Strength",
	"GlobalIncreaseProjectileSkillGemLevel", "GlobalIncreaseSpellSkillGemLevel", "Intelligence", "Dexterity",
}

local function candidates(ctx, pool, equipped)
	local groups, ordered, seen = {}, {}, {}
	for _, mod in ipairs(pool.mods) do
		groups[mod.group] = groups[mod.group] or mod
	end
	local function prefer(group)
		if groups[group] and not seen[group] then
			table.insert(ordered, groups[group])
			seen[group] = true
		end
	end
	if equipped and equipped.base.id == ctx.spec.base then
		for _, list in ipairs({ equipped.prefixes, equipped.suffixes }) do
			for _, slot in ipairs(list) do
				local mod = equipped.affixes[slot.modId]
				if mod then prefer(mod.group) end
			end
		end
	end
	for _, group in ipairs(priorities) do prefer(group) end
	for _, mod in ipairs(pool.mods) do prefer(mod.group) end
	return ordered, groups
end

local function generationTrials(ctx, pool, equipped)
	local mods, groups = candidates(ctx, pool, equipped)
	local mandatory, seen, best = ctx.spec.affixes, {}, nil
	local function propose(first, second)
		local choices, ids, used = { unpack(mandatory) }, {}, {}
		local room = { prefix = pool.remaining.prefix, suffix = pool.remaining.suffix }
		local function add(mod)
			if not mod or used[mod.group] or room[mod.kind] == 0 or #choices >= ctx.coverage.maxAffixes then return end
			used[mod.group] = true
			room[mod.kind] = room[mod.kind] - 1
			table.insert(choices, { id = mod.id, roll = 0.5 })
			table.insert(ids, mod.id)
		end
		add(first)
		add(second)
		if best then
			for i = #mandatory + 1, #best.craft.affixes do add(best.craft.affixes[i]) end
		end
		for _, mod in ipairs(mods) do add(mod) end
		table.sort(ids)
		local key = table.concat(ids, "|")
		if seen[key] or #choices == 0 then return end
		seen[key] = true
		local row = screen(ctx, choices)
		if row and (not best or better(row, best)) then best = row end
	end
	propose()
	if #mandatory == ctx.coverage.maxAffixes then return end
	local coverage = ctx.coverage
	local tryPairs = coverage.limit > 4 and coverage.maxAffixes - #mandatory >= 2
	for offset = 0, #mods - 1 do
		for i, mod in ipairs(mods) do
			if tryPairs and coverage.screened >= 4 then
				tryPairs = false
				local priorityPairs = scaling(U.env().player.mainSkill, groups, pool.remaining)
				local stop = math.min(coverage.limit, coverage.screened + math.floor(coverage.limit / 2))
				for _, pair in ipairs(priorityPairs) do
					if coverage.screened >= stop then break end
					propose(pair[1], pair[2])
				end
			end
			if coverage.screened >= coverage.limit then return end
			propose(mod, mods[i + offset])
		end
	end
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

local function reject(report, baseline, gain)
	if #report.floorFailures > 0 then return table.concat(report.floorFailures, ", ") end
	if report.states[1].skill ~= baseline.states[1].skill then return "Main skill changed" end
	if not report.sustainKnown or report.sustainedDPS <= 0 then return "Unverified sustain" end
	if report.sustainedDPS < baseline.sustainedDPS
		or report.sustainedDPS == baseline.sustainedDPS and gain <= 0 then return "No sustained gain" end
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
		local gain = 0
		if report then
			if ctx.generation then gain = defenceGain(report.states[1].native, baseline.states[1].native) end
			reason = reject(report, baseline, gain)
		end
		result.trials[i] = { affixes = craft.affixes, reason = reason, feasible = not reason,
			sustainedDPS = report and report.sustainedDPS, burstDPS = report and report.burstDPS }
		if not reason and (not result.improved or report.sustainedDPS > result.measured.sustainedDPS
			or ctx.generation and report.sustainedDPS == result.measured.sustainedDPS and gain > result.defenceGain) then
			result.improved, result.measured = true, report
			if ctx.generation then result.defenceGain = gain end
			result.raw, result.affixes = craft.raw, craft.affixes
			result.deltas = deltas(baseline, report)
		end
	end
	ctx.coverage.measured = #result.trials
	if not result.improved then result.reason = "No verified sustained gain among finalists" end
	return result
end

local function checkBaseImplicits(base, level, variant)
	if not base.implicitLines or #base.implicitLines == 0 then return end
	local lines = { "Rarity: NORMAL", base.name, "Base Type Id: " .. base.id, "Item Level: " .. level, "Quality: 0" }
	if base.variantList then
		for _, name in ipairs(base.variantList) do table.insert(lines, "Variant: " .. name) end
		table.insert(lines, "Selected Variant: " .. variant)
	end
	table.insert(lines, "Implicits: " .. #base.implicitLines)
	for _, line in ipairs(base.implicitLines) do
		table.insert(lines, itemLib.applyRange(line, line:find("Grants Skill") and 0 or 0.5))
	end
	local probe = new("Item"):Item(table.concat(lines, "\n"))
	for _, mod in ipairs(probe.implicitModLines or {}) do
		local trigger = base.charm and mod.line == base.implicit
		if mod.extra and not trigger and probe:CheckModLineVariant(mod) then
			U.fail("Base '%s' has unsupported implicit '%s'", base.name, mod.line)
		end
	end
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
	if (base.req.level or 0) > level then
		U.fail("Base '%s' requires level %d above character level %d", base.name, base.req.level, level)
	end
	if base.variantList and not base.variantList[args.variant] or not base.variantList and args.variant then
		U.fail("Check base variant with get_implicits.")
	end
	checkBaseImplicits(base, level, args.variant)
	local generation = args.generation == true
	local itemLevel = generation and math.min(level, args.item_level or level) or args.item_level
	local spec = { base = base.id, rarity = args.rarity or "rare", item_level = itemLevel,
		variant = args.variant, affixes = args.affixes or {} }
	local pool = POBMCP.pools.list(spec)
	local maximum = bound(args.max_affixes, pool.limits.total, generation and 6 or pool.limits.total)
	maximum = math.min(maximum, pool.limits.total)
	if #spec.affixes > maximum then U.fail("Mandatory affixes exceed max_affixes.") end
	local floors = { Life = 10 * level, FireResist = 0, ColdResist = 0, LightningResist = 0 }
	for key, value in pairs(args.floors or {}) do floors[key] = value end
	local coverage = { limit = bound(args.max_trials, generation and 24 or 60, 100),
		finalistLimit = bound(args.finalists, generation and 1 or 3, 5),
		eligibleMods = #pool.mods, mandatory = #spec.affixes, maxAffixes = maximum, screened = 0,
		unsupported = 0, overLevel = 0, measured = 0, exhaustive = false,
		method = "Greedy floor deficit then CombinedDPS, highest eligible level per group at midpoint rolls" }
	local ctx = { spec = spec, coverage = coverage, slot = args.slot, rows = {}, level = level,
		floors = floors, keys = U.sortedKeys(floors), calculate = build.calcsTab:GetMiscCalculator() }
	if generation then
		ctx.generation, ctx.initial = true, U.output()
		coverage.method = "Equipped groups and skill pairs at midpoint rolls by floors, mana-paced DPS and defence"
		generationTrials(ctx, pool, tab.items[slot.selItemId])
	else
		shortlist(ctx, pool)
	end
	table.sort(ctx.rows, better)
	coverage.truncated = coverage.screened >= coverage.limit or #ctx.rows > coverage.finalistLimit
		or coverage.eligibleMods > 0 and coverage.maxAffixes > coverage.mandatory
	return compare(ctx)
end

return { optimize_item = POBMCP.optimize }
