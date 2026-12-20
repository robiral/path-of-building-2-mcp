local U = POBMCP.util
local V = dofile(POBMCP_API_DIR .. "/path_value.lua")
local M = {}
local trials = { 0, 0, 2, 4, 4, 6, 8 }
local attributes = { Str = "Strength", Dex = "Dexterity", Int = "Intelligence" }

local function integer(value, min, max, label)
	if type(value) ~= "number" or value % 1 ~= 0 or value < min or value > max then
		U.fail("%s must be an integer from %d to %d", label, min, max)
	end
	return value
end

local function budget(args, build)
	local level = integer(args.level or build.characterLevel, 1, build.characterLevel, "level")
	local stage = args.stage and integer(args.stage, 1, 7, "stage")
	local earned = 0
	for index, threshold in ipairs({ 12, 25, 38, 50, 60, 65, 90 }) do
		if level >= threshold then earned = trials[index] end
	end
	local _, asc, secondary = build.spec:CountAllocNodes()
	local cap = math.min(earned, stage and trials[stage] or 8)
	if build.spec.curAscendClassId == 0 then cap = 0 end
	return {
		points = integer(args.points or level - 1, 0, level - 1, "points"),
		ascendancyPoints = integer(args.ascendancyPoints or (stage and cap or asc + secondary), 0, cap, "ascendancyPoints"),
	}
end

local function remaining(spec, limits)
	local counts = V.counts(spec)
	return limits.points - counts.effective, limits.ascendancyPoints - counts.ascendancy, counts.modes, math.max(unpack(counts.modes))
end

local function wsBudget(build)
	local out = U.output()
	return (build.maxWeaponSets or 24)
		+ (out.PassivePointsToWeaponSetPoints or 0)
		+ (out.WeaponSetPassivePoints or 0)
end

local function isGlobalOnly(node)
	return node.type == "Keystone" or node.type == "Socket" or node.containJewelSocket or node.ascendancyName ~= nil
end

local function ordinary(node)
	return node and (node.type == "Normal" or node.type == "Notable" or node.type == "Keystone"
		or node.type == "Socket") and not node.isMultipleChoiceOption and not node.isFreeAllocate
end

local function route(spec, node, ws)
	ws = ws or 0
	if not ordinary(node) or node.alloc or #node.intuitiveLeapLikesAffecting > 0 then return end
	if ws > 0 then
		if isGlobalOnly(node) then return end
		local path = spec:GetAllocationPath(node, ws)
		if not path or #path == 0 or not path.root or not path.root.alloc
			or not spec:CanPathThroughAllocMode(ws, path.root) then return end
		for _, step in ipairs(path) do
			if not ordinary(step) or step.alloc or isGlobalOnly(step) then return end
		end
		local reason = V.edgeError(spec, path, path.root)
		if reason then return nil, reason end
		return path
	end
	if not node.path or #node.path == 0 or node.ascendancyName and node.ascendancyName ~= spec.curAscendClassBaseName then
		return
	end
	local path = node.path
	if not node.pathRoot or not node.pathRoot.alloc or (node.pathRoot.allocMode or 0) ~= 0 then
		path = spec:GetAllocationPath(node, 0)
		if not path or #path == 0 or not path.root or not path.root.alloc or (path.root.allocMode or 0) ~= 0 then return end
	end
	local reason = V.edgeError(spec, path, path.root or node.pathRoot)
	if reason then return nil, reason end
	for _, step in ipairs(path) do
		if not ordinary(step) or step.alloc or step.ascendancyName ~= node.ascendancyName then return end
	end
	return path
end

local function describe(spec, node)
	local selected = spec.hashOverrides[node.id] or node
	return { id = node.id, name = selected.dn, type = node.type, ascendancy = U.ascendancyName(node),
		stats = selected.sd, attribute = node.isAttribute and selected.dn or nil, allocMode = node.allocMode or 0 }
end

local function byCost(a, b)
	if a.cost ~= b.cost then return a.cost < b.cost end
	return a.id < b.id
end

function M.passives_search(args)
	local spec = U.build().spec
	local matches = {}
	for _, node in pairs(spec.nodes) do
		if ordinary(node) and (args.ascendancy == nil or args.ascendancy == (node.ascendancyName ~= nil))
			and (args.allocated == nil or args.allocated == not not node.alloc) then
			local path = node.alloc and {} or route(spec, node)
			if path and U.matches(node.dn .. " " .. table.concat(node.sd or {}, " "), args.query) then
				local row = describe(spec, node)
				row.path, row.cost, row.allocated = {}, #path, not not node.alloc
				for i = #path, 1, -1 do table.insert(row.path, path[i].id) end
				table.insert(matches, row)
			end
		end
	end
	table.sort(matches, byCost)
	return { nodes = U.limit(matches, integer(args.limit or 20, 1, 100, "limit")), total = #matches }
end

local function deficit(output)
	local missing, amount = nil, 0
	for _, key in ipairs({ "Str", "Dex", "Int" }) do
		local gap = (output["Req" .. key] or 0) - (output[key] or 0)
		if gap > amount then missing, amount = attributes[key], gap end
	end
	return missing
end

local function profile(build, args)
	local tags = {}
	for _, gem in pairs(build.data.gems) do
		if not gem.grantedEffect.support and U.lower(gem.name) == U.lower(args.skill) then
			tags = gem.tags
			break
		end
	end
	local class = build.spec.curClass
	local primary = class.base_int > class.base_str and class.base_int > class.base_dex and "Intelligence"
		or class.base_dex > class.base_str and "Dexterity" or "Strength"
	return { tags = tags, primary = primary, attribute = args.attribute,
		goal = args.goal or "mixed", floors = args.floors }
end

local function allocate(spec, node, limits, style, ws)
	ws = ws or 0
	if ws > 0 and isGlobalOnly(node) then
		U.fail("Cannot allocate %s passive %s in weapon set %d", node.ascendancyName and "ascendancy" or node.type, tostring(node.id), ws)
	end
	local path, reason = route(spec, node, ws)
	if reason then U.fail("%s", reason) end
	if not path then U.fail("Disconnected or unsupported passive %s", tostring(node and node.id)) end
	local normal, asc, wsCounts, wsMax = remaining(spec, limits)
	if ws > 0 then
		local newWs = wsCounts[ws] + #path
		local cap = wsBudget(U.build())
		if newWs > cap then U.fail("Weapon set %d passives exceed budget (%d)", ws, cap) end
		if math.max(0, newWs - wsMax) > normal then U.fail("Passive path exceeds point budget") end
	elseif #path > (node.ascendancyName and asc or normal) then
		U.fail("Passive path exceeds point budget")
	end
	local attribute = style.attribute or deficit(U.output()) or style.primary
	local index = spec.attributeIndex
	spec.allocMode = ws
	for _, step in ipairs(path) do
		if step.isAttribute then
			spec.attributeIndex = spec:GetAttributeIndexForNodeId(step.id, attribute)
			break
		end
	end
	local ok, err = pcall(function()
		spec:AllocNode(node, path)
	end)
	spec.allocMode, spec.attributeIndex = 0, index
	if not ok then error(err, 0) end
	if not node.alloc then U.fail("PoB did not allocate passive %s", node.id) end
	U.recalc()
end

function M.passives_compare(args)
	return V.compare(args, route, describe, ordinary, deficit(U.output()) or profile(U.build(), args).primary)
end

local function relevance(node, style, need)
	if node.isAttribute then return need and 10 or 0.1, "attribute" end
	local text = U.lower(node.dn .. " " .. table.concat(node.sd or {}, " "))
	local score = node.type == "Notable" and 1 or 0
	for _, tag in ipairs({ "attack", "spell", "projectile", "lightning", "fire", "cold", "melee", "minion", "chaos" }) do
		if style.tags[tag] and text:find(tag, 1, true) then score = score + 2 end
	end
	if text:find("damage") or text:find("speed") or text:find("area of effect") then score = score + 1 end
	if text:find("mana regeneration") or text:find("cost efficiency") then return score + 2, "sustain" end
	if text:find("maximum life") or text:find("resistance") or text:find("evasion") or text:find("block")
		or text:find("energy shield") or text:find("armour") then return score + 1.5, "defence" end
	return score, "offence"
end

local function shortlist(list, available, asc)
	table.sort(list, function(a, b)
		if a.priority == b.priority then return byCost(a, b) end
		return a.priority > b.priority
	end)
	local result = {}
	local limit = (asc or available == 1) and 24 or 12
	local function take(kind, count, cheap)
		for _, row in ipairs(list) do
			if #result >= limit or count == 0 then break end
			if not row.selected and (not kind or row.kind == kind) and (not cheap or row.cost == 1) then
				row.selected = true
				table.insert(result, row)
				count = count - 1
			end
		end
	end
	take("attribute", 1)
	for _, kind in ipairs({ "offence", "defence", "sustain" }) do
		take(kind, 1, true)
		take(kind, 1)
	end
	take(nil, limit)
	return result
end

local function candidates(spec, style, asc, available)
	local list, need = {}, deficit(U.output())
	for _, node in pairs(spec.nodes) do
		if (node.ascendancyName ~= nil) == asc and node.pathDist and node.pathDist <= math.min(available, 7)
			and (node.type == "Normal" or node.type == "Notable") and route(spec, node) then
			local priority, kind = 0
			for _, step in ipairs(node.path) do
				if step.type == "Keystone" or step.type == "Socket" then priority = nil break end
				local score, category = relevance(step, style, need)
				priority = priority + score
				if step == node then kind = category end
			end
			if priority then
				table.insert(list, { node = node, priority = priority / #node.path, kind = kind, id = node.id, cost = #node.path })
			end
		end
	end
	return shortlist(list, available, asc)
end

local function additions(spec, path, attribute)
	local added = {}
	for _, step in ipairs(path) do
		local node = step
		if step.isAttribute then
			local previous = spec.hashOverrides[step.id]
			spec:SwitchAttributeNode(step.id, spec:GetAttributeIndexForNodeId(step.id, attribute))
			node = spec.hashOverrides[step.id] or step
			spec.hashOverrides[step.id] = previous
		end
		added[node] = true
	end
	return added
end

local function value(before, after, candidate, style)
	local score, reason, defence = V.score(before, after, candidate.cost, style.goal, style.floors)
	if reason == "Inconclusive sustained Boss DPS" and not before.sustainedDPS then
		if defence > 0 or candidate.kind == "attribute" then return defence / candidate.cost end
	end
	return score
end

local function choose(build, style, asc, available, limits, measure)
	local spec = build.spec
	local list = candidates(spec, style, asc, available)
	local before = V.snapshot(measure(U.output()))
	local need = deficit(before)
	local calculate = build.calcsTab:GetMiscCalculator()
	local state = spec:CreateUndoState()
	local ranked = {}
	for _, candidate in ipairs(list) do
		local after
		if asc then
			allocate(spec, candidate.node, limits, style)
			after = V.snapshot(measure(U.output()))
			spec:RestoreUndoState(state)
			U.recalc()
		else
			local added = additions(spec, candidate.node.path, style.attribute or need or style.primary)
			after = V.snapshot(measure(calculate({ addNodes = added }, true)))
		end
		candidate.score = value(before, after, candidate, style)
		if candidate.score and candidate.score >= 0 then
			candidate.repair = need and candidate.kind == "attribute" or false
			table.insert(ranked, candidate)
		end
	end
	table.sort(ranked, function(a, b)
		if a.repair ~= b.repair then return a.repair end
		if a.score == b.score then return byCost(a, b) end
		return a.score > b.score
	end)
	for _, candidate in ipairs(ranked) do
		allocate(spec, candidate.node, limits, style)
		local score = value(before, V.snapshot(measure(U.output())), candidate, style)
		if score and score >= 0 then return true end
		spec:RestoreUndoState(state)
		U.recalc()
	end
end

local function automatic(build, style, limits, measure)
	for _, ascendancy in ipairs({ true, false }) do
		while true do
			local normal, asc = remaining(build.spec, limits)
			local available = ascendancy and asc or normal
			if available <= 0 or not choose(build, style, ascendancy, available, limits, measure) then break end
		end
	end
end

local function apply(build, args, limits)
	local spec, style = build.spec, profile(build, args)
	local ws = args.weaponSet == nil and 0 or integer(args.weaponSet, 0, 3, "weaponSet")
	if ws > 0 and ws > build.itemsTab:GetWeaponSetCount() then
		U.fail("Weapon set %d is not available on this build", ws)
	end
	local refunds = {}
	for _, id in ipairs(args.refund or {}) do
		if not ordinary(spec.allocNodes[id]) then U.fail("Cannot refund passive %s", tostring(id)) end
		table.insert(refunds, spec.allocNodes[id])
	end
	for _, node in ipairs(refunds) do
		if node.alloc then spec:DeallocNode(node) end
	end
	if #refunds > 0 then U.recalc() end
	for _, id in ipairs(args.nodes or {}) do
		local node = spec.nodes[id]
		if not ordinary(node) then U.fail("Unknown or unsupported passive %s", tostring(id)) end
		if ws > 0 and isGlobalOnly(node) then
			U.fail("Cannot allocate %s passive %s in weapon set %d", node.ascendancyName and "ascendancy" or node.type, tostring(id), ws)
		end
		if node.alloc and ws > 0 and (node.allocMode or 0) ~= ws then
			U.fail("Passive %s is already allocated in mode %d", tostring(id), node.allocMode or 0)
		end
		if not node.alloc then allocate(spec, node, limits, style, ws) end
	end
	if args.auto then POBMCP.withBoss(function(measure) automatic(build, style, limits, measure) end) end
	local reason = V.edgeError(spec)
	if reason then U.fail("%s", reason) end
	local normal, asc, wsCounts = remaining(spec, limits)
	if normal < 0 or asc < 0 then U.fail("Allocated passives exceed point budget") end
	local result = { nodes = {}, warnings = {}, points = limits.points, ascendancyPoints = limits.ascendancyPoints,
		used = limits.points - normal, ascendancyUsed = limits.ascendancyPoints - asc,
		weaponSetUsed = wsCounts, attributes = {} }
	for _, id in ipairs(U.sortedKeys(spec.allocNodes)) do
		local node = spec.allocNodes[id]
		if ordinary(node) then table.insert(result.nodes, describe(spec, node)) end
	end
	local output = U.output()
	for key, name in pairs(attributes) do
		local value, required = output[key], output["Req" .. key] or 0
		result.attributes[key] = { value = value, required = required }
		if value < required then table.insert(result.warnings, name .. " requirement unmet") end
	end
	if result.ascendancyUsed > 0 then table.insert(result.warnings, "Assumes corresponding trials completed") end
	if args.auto and normal + asc > 0 then table.insert(result.warnings, "Unused passive points") end
	return result
end

function M.passives_apply(args)
	local build = U.build()
	local limits = budget(args, build)
	if args.attribute and args.attribute ~= "Strength" and args.attribute ~= "Dexterity" and args.attribute ~= "Intelligence" then
		U.fail("Invalid travel attribute")
	end
	local state = build.spec:CreateUndoState()
	local ok, result = pcall(apply, build, args, limits)
	build.spec.allocMode = 0
	if not ok then
		build.spec:RestoreUndoState(state)
		build.spec.allocMode = 0
		U.recalc()
		error(result, 0)
	end
	return result
end

return M
