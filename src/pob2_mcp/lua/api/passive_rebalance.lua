--- Equal-cost passive exchanges: allocated points that would add more damage somewhere else on the tree.
local U = POBMCP.util
local V = dofile(POBMCP_API_DIR .. "/path_value.lua")
local G = dofile(POBMCP_API_DIR .. "/passive_guard.lua")
local M = {}
local DEFAULT_POINTS, MAX_POINTS, DEFAULT_TRIALS, MAX_TRIALS = 12, 24, 120, 240
local ADD_SHARE, EXCHANGE_SHARE, FUND_STEPS, REJECTED = 0.3, 0.3, 500, 20
local ATTRIBUTES = { { "Str", "Strength" }, { "Dex", "Dexterity" }, { "Int", "Intelligence" } }
local DEFENCES = { "Life", "EnergyShield", "TotalEHP", "PhysicalMaximumHitTaken", "FireMaximumHitTaken",
	"ColdMaximumHitTaken", "LightningMaximumHitTaken", "ChaosMaximumHitTaken", "FireResist", "ColdResist",
	"LightningResist", "ChaosResist" }
local REPORTED = { "Mana", "Spirit", unpack(DEFENCES) }
POBMCP.passiveDefences = DEFENCES

local function integer(value, min, max, label)
	if type(value) ~= "number" or value % 1 ~= 0 or value < min or value > max then
		U.fail("%s must be an integer from %d to %d", label, min, max)
	end
	return value
end

local function travelAttribute(output, primary)
	local missing, amount = primary, 0
	for _, pair in ipairs(ATTRIBUTES) do
		local gap = (output["Req" .. pair[1]] or 0) - (output[pair[1]] or 0)
		if gap > amount then missing, amount = pair[2], gap end
	end
	return missing, amount > 0 and missing or nil
end

-- SAFETY: a weapon-set trial needs the added nodes in that set's mode. The modes go back even when PoB throws.
local function inMode(nodes, mode, run)
	local saved = {}
	for node in pairs(mode > 0 and nodes or {}) do
		saved[node], node.allocMode = node.allocMode or 0, mode
	end
	local ok, result = pcall(run)
	for node, previous in pairs(saved) do node.allocMode = previous end
	if not ok then error(result, 0) end
	return result
end

local function measurer(build, mode)
	local calculate, base = build.calcsTab:GetMiscCalculator()
	local skill = U.env().player.mainSkill
	local name, value = POBMCP.damageMetric(base, skill)
	local ctx = { metric = name, before = value or 0, tested = 0 }
	local function snapshot(output, amount)
		return V.snapshot({ states = { { metric = name, dps = amount, native = output } }, sustainKnown = true,
			sustainedDPS = amount })
	end
	ctx.base = snapshot(base, ctx.before)
	function ctx.trial(added, removed)
		ctx.tested = ctx.tested + 1
		local output = inMode(added, mode, function()
			return calculate({ addNodes = added, removeNodes = removed }, true)
		end)
		local metric, amount = POBMCP.damageMetric(output, skill)
		amount = metric == name and amount or 0
		return amount, snapshot(output, amount)
	end
	return ctx
end

local function reach(spec, removed, mode)
	local seen, queue, head = {}, {}, 1
	for _, node in pairs(spec.allocNodes) do
		if node.type == "ClassStart" or node.type == "AscendClassStart" then
			seen[node], queue[#queue + 1] = true, node
		end
	end
	while queue[head] do
		for _, other in ipairs(queue[head].type ~= "Mastery" and queue[head].linked or {}) do
			if other.alloc and not seen[other] and not removed[other] and spec:CanPathThroughAllocMode(mode, other) then
				seen[other], queue[#queue + 1] = true, other
			end
		end
		head = head + 1
	end
	return seen
end

-- INVARIANT: node.depends only follows the node's own mode, so every removal is rechecked for the shared
-- allocation and each weapon set: a node that reached a start before must still reach one.
local function connectivity(spec)
	local baseline = {}
	for mode = 0, 3 do baseline[mode] = reach(spec, {}, mode) end
	return baseline, function(removed)
		for mode = 0, 3 do
			local after = reach(spec, removed, mode)
			for node in pairs(baseline[mode]) do
				if (node.allocMode or 0) == mode and not removed[node] and not after[node] then return false end
			end
		end
		return true
	end
end

local function removable(node, mode, baseline, ordinary)
	if not ordinary(node) or node.type == "Keystone" or node.type == "Socket" or node.containJewelSocket
		or node.ascendancyName or node.isFreeAllocate or node.isQuestReward or node.isMultipleChoice
		or node.isMultipleChoiceVariant or #node.intuitiveLeapLikesAffecting > 0
		or (node.allocMode or 0) ~= mode or not baseline[mode][node] then
		return false
	end
	for _, other in ipairs(node.linked) do
		if other.alloc and not baseline[other.allocMode or 0][other] then return false end
	end
	return true
end

local function removals(search, style, need)
	local rows, score = {}, POBMCP.passiveRelevance.score
	for _, id in ipairs(U.sortedKeys(search.spec.allocNodes)) do
		local row = { id = id, nodes = {}, ids = {}, cost = 0, weight = 0 }
		for _, step in ipairs(search.spec.allocNodes[id].depends) do
			if not removable(step, search.mode, search.baseline, search.routes.ordinary) then row = nil break end
			row.nodes[step], row.cost, row.weight = true, row.cost + 1, row.weight + score(step, style, need)
			table.insert(row.ids, step.id)
		end
		if row and row.cost >= 1 and row.cost <= search.points and G.rowAllowed(row, search.protected)
			and search.intact(row.nodes) then
			table.insert(rows, row)
		end
	end
	table.sort(rows, function(a, b)
		if a.weight / a.cost ~= b.weight / b.cost then return a.weight / a.cost < b.weight / b.cost end
		if a.cost ~= b.cost then return a.cost < b.cost end
		return a.id < b.id
	end)
	return rows
end

local function additions(search, style, attribute)
	local rows, seen = {}, {}
	for _, available in ipairs({ search.points, 1 }) do
		for _, found in ipairs(search.routes.candidates(search.spec, style, false, available)) do
			local path = found.path
			if search.mode > 0 then path = search.routes.route(search.spec, found.node, search.mode) end
			local cost = path and V.paidCost(path) or 0
			if not seen[found.id] and cost >= 1 and cost <= search.points then
				local row = { id = found.id, cost = cost, priority = found.priority, steps = {},
					root = path.root or found.node.pathRoot, nodes = V.additions(search.spec, path, attribute) }
				for index = #path, 1, -1 do table.insert(row.steps, path[index]) end
				seen[found.id] = true
				table.insert(rows, row)
			end
		end
	end
	table.sort(rows, function(a, b)
		if a.priority ~= b.priority then return a.priority > b.priority end
		if a.cost ~= b.cost then return a.cost < b.cost end
		return a.id < b.id
	end)
	return rows
end

local function union(base, rows)
	local nodes = {}
	for node in pairs(base) do nodes[node] = true end
	for _, row in ipairs(rows) do
		for node in pairs(row.nodes) do nodes[node] = true end
	end
	return nodes
end

local function free(search, row, picked)
	if search.skip and search.skip[row] then return false end
	for node in pairs(row.nodes) do
		if search.removed[node] or search.roots[node] or node == search.pending then return false end
		for _, other in ipairs(picked) do
			if other.nodes[node] then return false end
		end
	end
	return true
end

local function fund(search, need, from, picked)
	if need == 0 then return union(search.removed, picked) end
	for index = from, #search.funding do
		local row = search.funding[index]
		search.steps = search.steps + 1
		if search.steps > FUND_STEPS then search.incomplete = true; return nil end
		if row.cost <= need and free(search, row, picked) then
			table.insert(picked, row)
			local removed = search.intact(union(search.removed, picked)) and fund(search, need - row.cost, index + 1, picked)
			if removed then return removed end
			table.remove(picked)
		end
	end
end

local function edgeAfter(search, removed, candidate)
	local allocated = {}
	for id, node in pairs(search.spec.allocNodes) do
		if not removed[node] then allocated[id] = node end
	end
	for id in pairs(search.addedIds) do allocated[id] = search.spec.nodes[id] end
	for _, step in ipairs(candidate.steps) do allocated[step.id] = step end
	return V.edgeError({ nodes = search.spec.nodes, allocNodes = allocated })
end

local function commit(search, candidate, picked, removed, amount, snapshot)
	local swap = { add = {}, remove = {}, cost = 0, after = amount }
	for _, step in ipairs(candidate.steps) do
		if not search.addedIds[step.id] then
			search.addedIds[step.id] = true
			table.insert(search.add, step.id)
			table.insert(swap.add, search.routes.describe(search.spec, step))
			swap.cost = swap.cost + (step.isFreeAllocate and 0 or 1)
		end
	end
	for _, row in ipairs(picked) do
		for _, id in ipairs(row.ids) do
			table.insert(search.remove, id)
			table.insert(swap.remove, search.routes.describe(search.spec, search.spec.allocNodes[id]))
		end
	end
	search.added, search.removed = union(search.added, { candidate }), removed
	search.roots[candidate.root], candidate.taken = true, true
	search.moved, search.value, search.final = search.moved + swap.cost, amount, snapshot
	table.insert(search.swaps, swap)
end

local function attempt(search, ctx, candidate, cap)
	local extra = 0
	for _, step in ipairs(candidate.steps) do
		if not search.addedIds[step.id] and not step.isFreeAllocate then extra = extra + 1 end
	end
	if extra == 0 or search.removed[candidate.root] or search.moved + extra > search.points then return nil end
	local function run(skip)
		local picked = {}
		search.pending, search.steps, search.skip = candidate.root, 0, skip
		local removed = fund(search, extra, 1, picked)
		search.skip = nil
		if not removed then return nil, "No equal-cost removal keeps the tree connected" end
		local reason = edgeAfter(search, removed, candidate)
		if reason then return nil, reason end
		local amount, snapshot = ctx.trial(union(search.added, { candidate }), removed)
		if amount <= search.value then return nil, "No net gain" end
		reason = select(2, V.score(ctx.base, snapshot, 1, "boss", search.floors))
		if reason then return picked, reason, true end
		commit(search, candidate, picked, removed, amount, snapshot)
		return true
	end
	return G.attempt(search, ctx, run, cap)
end

local function exchange(search, ctx, cap)
	local progressed = true
	while progressed and search.moved < search.points do
		progressed = false
		for _, candidate in ipairs(search.ranked) do
			if not candidate.taken then
				if ctx.tested >= cap then return false end
				local outcome = attempt(search, ctx, candidate, cap)
				if outcome == true then
					progressed = true
					break
				elseif outcome and #search.rejected < REJECTED then
					table.insert(search.rejected, { add = candidate.id, cost = candidate.cost, reason = outcome })
				end
			end
		end
	end
	return true
end

local function evaluate(search, ctx, cap, added, removed)
	local complete, reserve = true, math.floor(cap * EXCHANGE_SHARE)
	local share = math.max(1, math.floor(cap * ADD_SHARE), cap - reserve - #removed)
	for index, row in ipairs(added) do
		if index > share or ctx.tested >= cap then complete = false break end
		row.gain = ctx.trial(row.nodes, {}) - ctx.before
		if row.gain > 0 then table.insert(search.ranked, row) end
	end
	table.sort(search.ranked, function(a, b)
		if a.gain / a.cost ~= b.gain / b.cost then return a.gain / a.cost > b.gain / b.cost end
		return a.id < b.id
	end)
	if not search.ranked[1] then return complete end
	-- WHY: an unmeasured removal still funds an exchange, because the exchange trial measures the net result.
	reserve = math.min(reserve, 2 * #search.ranked)
	for position, row in ipairs(removed) do
		if ctx.tested >= math.max(1, cap - reserve) then
			complete = false
		else
			row.loss = ctx.before - ctx.trial({}, row.nodes)
		end
		row.position = position
		table.insert(search.funding, row)
	end
	table.sort(search.funding, function(a, b)
		if (a.loss == nil) ~= (b.loss == nil) then return a.loss ~= nil end
		if a.loss and a.loss / a.cost ~= b.loss / b.cost then return a.loss / a.cost < b.loss / b.cost end
		return a.position < b.position
	end)
	return complete
end

local function heldFloors(args, ctx, final)
	if args.floors ~= nil and type(args.floors) ~= "table" then U.fail("Expected numeric floors") end
	local rows = setmetatable({}, { __jsontype = "object" })
	for name, value in pairs(args.floors or {}) do
		if type(name) ~= "string" or type(value) ~= "number" or value ~= value or math.abs(value) == math.huge then
			U.fail("Expected numeric floors")
		end
		if ctx.base[name] == nil then U.fail("Unsupported floor %s", name) end
		rows[name] = { floor = value, before = ctx.base[name], after = final and final[name] or ctx.base[name] }
	end
	return rows
end

local function lowered(ctx, final)
	local rows = {}
	for _, key in ipairs(final and REPORTED or {}) do
		if ctx.base[key] and final[key] and final[key] < ctx.base[key] then
			table.insert(rows, { stat = key, before = ctx.base[key], after = final[key] })
		end
	end
	return rows
end

--- Proposes equal-cost passive exchanges that raise the main skill's configured damage. The build is unchanged.
--- args.points caps the points moved, args.floors holds stats as in passives_compare, args.weapon_set searches that
--- weapon set's pool and args.max_trials caps the calculations. remove and add feed passives_apply as refund and
--- nodes, and lowered lists the defences, Mana and Spirit the proposal reduces.
function M.passives_rebalance(args)
	local build = U.build()
	local points = args.points == nil and DEFAULT_POINTS or integer(args.points, 1, MAX_POINTS, "points")
	local cap = args.max_trials == nil and DEFAULT_TRIALS or integer(args.max_trials, 1, MAX_TRIALS, "max_trials")
	local mode = args.weapon_set == nil and 0 or integer(args.weapon_set, 1, 3, "weapon_set")
	if mode > build.itemsTab:GetWeaponSetCount() then U.fail("Weapon set %d is not available on this build", mode) end
	local ctx = measurer(build, mode)
	heldFloors(args, ctx)
	local skill = U.env().player.mainSkill.activeEffect
	local style = POBMCP.passiveRelevance.profile(build, { skill = skill.gemData and skill.gemData.name
		or skill.grantedEffect.name })
	local attribute, need = travelAttribute(U.output(), style.primary)
	local protected, protectedRows = G.protectedSet(build.spec, args.keep)
	local search = { spec = build.spec, routes = POBMCP.passiveRoutes, mode = mode, points = points,
		floors = args.floors, value = ctx.before, moved = 0, added = {}, addedIds = {}, removed = {}, roots = {},
		add = {}, remove = {}, swaps = {}, rejected = {}, ranked = {}, funding = {}, protected = protected }
	search.baseline, search.intact = connectivity(build.spec)
	local added, removed = additions(search, style, attribute), removals(search, style, need)
	local complete = removed[1] == nil or evaluate(search, ctx, cap, added, removed)
	complete = exchange(search, ctx, cap) and complete and not search.incomplete
	table.sort(search.remove)
	local counts = V.counts(build.spec)
	return { metric = ctx.metric, before = ctx.before, after = search.value, remove = search.remove, add = search.add,
		pointsMoved = search.moved, floors = heldFloors(args, ctx, search.final), tested = ctx.tested,
		rejected = search.rejected, complete = complete, swaps = search.swaps, lowered = lowered(ctx, search.final),
		protected = protectedRows, warnings = G.warnings(build, ctx, mode),
		considered = { additions = #added, removals = #removed },
		apply = { refund = search.remove, nodes = search.add, attribute = attribute,
			weaponSet = mode > 0 and mode or nil,
			includeQuestPoints = counts.effective > build.characterLevel - 1 or nil } }
end

return M
