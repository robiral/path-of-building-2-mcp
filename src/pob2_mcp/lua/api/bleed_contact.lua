local U = POBMCP.util
local M = {}

local function positive(value, name, limit)
	if type(value) ~= "number" or not (value > 0 and value < math.huge)
		or limit and (value > limit or value % 1 ~= 0) then
		U.fail("Invalid %s", name)
	end
	return value
end

function M.validate(args)
	if args.masterOfTheArena ~= nil and type(args.masterOfTheArena) ~= "boolean" then
		U.fail("Expected boolean masterOfTheArena")
	end
	if args.group ~= nil then positive(args.group, "group", 10000) end
	if args.weaponSet ~= nil then positive(args.weaponSet, "weaponSet", 3) end
	if args.bloodStanceWithin8s ~= nil and type(args.bloodStanceWithin8s) ~= "boolean" then
		U.fail("Expected explicit Blood stance entry within 8 seconds")
	end
	local counts = args.applications or {}
	if type(counts) ~= "table" or #counts > 12 then U.fail("Expected up to 12 application counts") end
	for i, count in pairs(counts) do
		positive(i, "application index", #counts)
		positive(count, "applications", 100)
	end
	if args.landedInterval ~= nil then
		if args.hitsPerCycle or args.cycleSeconds then U.fail("Choose one contact model") end
		positive(args.landedInterval, "landedInterval")
	elseif args.hitsPerCycle ~= nil or args.cycleSeconds ~= nil then
		positive(args.hitsPerCycle, "hitsPerCycle", 32)
		positive(args.cycleSeconds, "cycleSeconds")
	elseif args.usesPerCycle ~= nil then
		U.fail("usesPerCycle requires a contact model")
	end
	if args.usesPerCycle ~= nil then positive(args.usesPerCycle, "usesPerCycle", 100) end
end

local function fractions(hits, cycle, spacing, duration)
	if (hits - 1) * spacing >= cycle then U.fail("Drill hits must fit inside the cycle") end
	if duration / cycle * hits > 100 then U.fail("Too many live applications") end
	local full = math.floor(duration / cycle)
	local live, events = full * hits, { [cycle] = 0 }
	local offsets = {}
	for i = 0, hits - 1 do
		local start = i * spacing
		local finish = start + (duration - full * cycle)
		table.insert(offsets, start)
		if finish >= cycle then
			live = live + 1
			finish = finish - cycle
		end
		events[start] = (events[start] or 0) + 1
		events[finish] = (events[finish] or 0) - 1
	end
	local times, weights, last = {}, {}, 0
	for time in pairs(events) do table.insert(times, time) end
	table.sort(times)
	for _, time in ipairs(times) do
		if time > last then
			if live > 100 then U.fail("Too many live applications") end
			weights[live] = (weights[live] or 0) + (time - last) / cycle
		end
		live, last = live + events[time], time
	end
	return weights, offsets
end

function M.estimate(args, spacing, auto, probe)
	local cycle = args.landedInterval or args.cycleSeconds
	if not cycle then return end
	local weights, offsets = fractions(args.hitsPerCycle or 1, cycle, spacing, auto.BleedDuration)
	local rows, total = {}, 0
	for k = 0, 100 do
		if weights[k] then
			local dps = k == 0 and 0 or probe(k).BleedDPS
			table.insert(rows, { applications = k, fraction = weights[k], bleedDPS = dps })
			total = total + weights[k] * dps
		end
	end
	local coverage = 1 - (weights[0] or 0)
	return {
		assumption = "Conditional on successful bleed applications at each offset every cycle. Misses excluded.",
		cycleSeconds = cycle, offsets = offsets, duration = auto.BleedDuration, coverage = coverage,
		downtimeSeconds = (weights[0] or 0) * cycle, distribution = rows, sustainedBleedDPS = total,
		usesPerCycle = args.usesPerCycle or U.null, affordability = "Unverified. Costs are per skill use.",
		manaPerCycle = args.usesPerCycle and auto.ManaCost and args.usesPerCycle * auto.ManaCost,
	}
end

return M
