local U = POBMCP.util
local V = dofile(POBMCP_API_DIR .. "/path_value.lua")
local M = {}
local trials = { 0, 0, 2, 4, 4, 6, 8, 8, 8, 8 }
local attributes = { Str = "Strength", Dex = "Dexterity", Int = "Intelligence" }

local function integer(value, min, max, label)
	if type(value) ~= "number" or value % 1 ~= 0 or value < min or value > max then
		U.fail("%s must be an integer from %d to %d", label, min, max)
	end
	return value
end

local function questPoints(build, stage, level)
	local total = 0
	for _, quest in ipairs(build.data and build.data.questRewards or {}) do
		if quest.questPoints and quest.Act <= (stage or 7) and level >= quest.AreaLevel then
			total = total + quest.questPoints
		end
	end
	return total
end

local function budget(args, build)
	local level = integer(args.level or build.characterLevel, 1, build.characterLevel, "level")
	local stage = args.stage and integer(args.stage, 1, 10, "stage")
	local earned = 0
	for index, threshold in ipairs({ 12, 25, 38, 50, 60, 65, 90 }) do
		if level >= threshold then earned = trials[index] end
	end
	local _, asc, secondary = build.spec:CountAllocNodes()
	local cap = math.min(earned, stage and trials[stage] or 8)
	if build.spec.curAscendClassId == 0 then cap = 0 end
	local maxPoints = level - 1 + (args.includeQuestPoints == true and questPoints(build, stage, level) or 0)
	return {
		points = integer(args.points or maxPoints, 0, maxPoints, "points"),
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
		or node.type == "Socket") and not node.isMultipleChoiceOption and not node.isGrantedPassive
end

local function sameAscendancy(spec, node)
	return node.ascendancyName == spec.curAscendClassBaseName
		or (spec.curAscendClass and node.ascendancyName == spec.curAscendClass.replace)
end

local function paidCost(path)
	local cost = 0
	for _, step in ipairs(path) do
		if not step.isFreeAllocate then cost = cost + 1 end
	end
	return cost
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
	if not node.path or #node.path == 0 or node.ascendancyName and not sameAscendancy(spec, node) then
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
			local selected = spec.hashOverrides[node.id] or node
			if path and U.matches(selected.dn .. " " .. table.concat(selected.sd or {}, " "), args.query) then
				local row = describe(spec, node)
				row.path, row.cost, row.allocated = {}, paidCost(path), not not node.alloc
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

local weaponKeys = { "sword", "axe", "dagger", "spear", "crossbow", "quarterstaff", "unarmed" }
local mechanicKeys = { "bleed", "poison", "ignite", "ailment", "rage", "stance", "totem", "banner", "warcry", "companion", "spirit", "presence", "block", "deflection", "recoup", "critical" }
local tagWeights = { attack = 2, spell = 2, projectile = 2, lightning = 2, fire = 2, cold = 2, melee = 2, minion = 2, chaos = 2,
	physical = 2, sword = 2, axe = 2, dagger = 2, spear = 2, crossbow = 2, quarterstaff = 2, unarmed = 2, trap = 2, totem = 2,
	banner = 2, warcry = 2, companion = 2, bleed = 1.5, poison = 1.5, ignite = 1.5, ailment = 1.5, ally = 1.5, presence = 1.5,
	rage = 1.5, stance = 1.5, spirit = 1.5, block = 1.5, deflection = 1.5, recoup = 1.5, critical = 1 }
local aliases = { ally = "allies", quarterstaff = "quarterstaves", warcry = "warcries" }

local function profile(build, args)
	local tags, class = {}, build.spec.curClass
	local primary = class.base_int > class.base_str and class.base_int > class.base_dex and "Intelligence"
		or class.base_dex > class.base_str and "Dexterity" or "Strength"
	local gem = POBMCP.weaponProfiles and POBMCP.weaponProfiles.findGem(build.data, args.skill)
	for _, g in pairs(not gem and args.skill and build.data.gems or {}) do
		if not g.grantedEffect.support and U.lower(g.name) == U.lower(args.skill) then gem = g break end
	end
	if gem then
		for k, v in pairs(gem.tags or {}) do if v then tags[k] = true end end
		local req, desc = U.lower(gem.weaponRequirements or ""), U.lower(gem.name .. " " .. (gem.grantedEffect.description or ""))
		for _, key in ipairs(weaponKeys) do if req:find(key, 1, true) then tags[key] = true end end
		for _, key in ipairs(mechanicKeys) do if desc:find(key, 1, true) then tags[key] = true end end
		if tags.minion or tags.companion or tags.banner or tags.warcry then tags.ally, tags.presence = true, true end
		if tags.minion or tags.persistent or tags.companion then tags.spirit = true end
		if tags.bleed or tags.poison or tags.ignite then tags.ailment = true end
		if tags.active_blocking or req:find("shield", 1, true) then tags.block = true end
		if primary == "Dexterity" or tags.sword or tags.dagger or tags.spear then tags.deflection = true end
		if primary == "Intelligence" or tags.spell then tags.recoup = true end
		if tags.sword then tags.stance = true end
		if tags.sword or tags.dagger or tags.spear or tags.quarterstaff or tags.crossbow or tags.trap then tags.critical = true end
	end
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
		local newWs = wsCounts[ws] + paidCost(path)
		local cap = wsBudget(U.build())
		if newWs > cap then U.fail("Weapon set %d passives exceed budget (%d)", ws, cap) end
		if math.max(0, newWs - wsMax) > normal then U.fail("Passive path exceeds point budget") end
	elseif paidCost(path) > (node.ascendancyName and asc or normal) then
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
	local text, base = U.lower(node.dn .. " " .. table.concat(node.sd or {}, " ")), node.type == "Notable" and 1 or 0
	local score = base
	for tag, weight in pairs(tagWeights) do
		local alt = aliases[tag]
		if style.tags[tag] and (text:find(tag, 1, true) or alt and text:find(alt, 1, true)) then score = score + weight end
	end
	if score == base and style.tags.area and text:find("area", 1, true) then score = score + 1.5 end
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
POBMCP.passiveRelevance = { profile = profile, score = relevance }

local function candidates(spec, style, asc, available)
	local list, need = {}, deficit(U.output())
	for _, node in pairs(spec.nodes) do
		if (node.ascendancyName ~= nil) == asc and node.pathDist and node.pathDist <= math.min(available + 1, 8)
			and (node.type == "Normal" or node.type == "Notable") then
			local path = route(spec, node)
			local cost = path and paidCost(path)
			if path and cost <= math.min(available, 7) then
				local priority, kind = 0
				for _, step in ipairs(path) do
					if step.type == "Keystone" or step.type == "Socket" then priority = nil break end
					local score, category = relevance(step, style, need)
					priority = priority + score
					if step == node then kind = category end
				end
				if priority then
					table.insert(list, { node = node, priority = priority / #path, kind = kind, id = node.id, cost = cost, path = path })
				end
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
	local score, reason, defence = V.score(before, after, math.max(candidate.cost, 1), style.goal, style.floors)
	if reason == "Inconclusive sustained Boss DPS" and not before.sustainedDPS then
		if defence > 0 or candidate.kind == "attribute" then return defence / math.max(candidate.cost, 1) end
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
			local added = additions(spec, candidate.path, style.attribute or need or style.primary)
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
