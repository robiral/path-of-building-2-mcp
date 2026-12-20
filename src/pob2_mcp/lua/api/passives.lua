local U = POBMCP.util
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
	local normal, asc, secondary = spec:CountAllocNodes()
	return limits.points - normal, limits.ascendancyPoints - asc - secondary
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

local function route(spec, node)
	if not ordinary(node) or node.alloc or not node.path
		or node.ascendancyName and not sameAscendancy(spec, node) then return end
	if #(node.intuitiveLeapLikesAffecting or {}) > 0 then
		return node.type ~= "Keystone" and { node } or nil
	end
	if #node.path == 0 or not node.pathRoot or not node.pathRoot.alloc or (node.pathRoot.allocMode or 0) ~= 0 then return end
	for _, step in ipairs(node.path) do
		if not ordinary(step) or step.alloc or step.ascendancyName ~= node.ascendancyName then return end
	end
	return node.path
end

local function describe(spec, node)
	local selected = spec.hashOverrides[node.id] or node
	local row = { id = node.id, name = selected.dn, type = node.type, ascendancy = U.ascendancyName(node),
		stats = selected.sd, attribute = node.isAttribute and selected.dn or nil }
	if node.isMultipleChoiceVariant then
		row.isMultipleChoiceVariant = true
		row.variantEffectId = selected.variantEffectId
		row.options = POBMCP.variantOptions(spec.tree.nodes[node.id] or node)
	end
	return row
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

local weaponKeys = { "sword", "axe", "dagger", "spear", "bow", "crossbow", "quarterstaff", "talisman", "unarmed" }
local mechanicKeys = { "bleed", "poison", "ignite", "ailment", "rage", "stance", "totem", "banner", "warcry", "companion", "spirit", "presence", "block", "deflection", "recoup", "critical", "quiver", "shapeshift", "bear", "wolf", "wyvern", "plant", "mark", "flask", "hazard" }
local tagWeights = { attack = 2, spell = 2, projectile = 2, lightning = 2, fire = 2, cold = 2, melee = 2, minion = 2, chaos = 2,
	physical = 2, sword = 2, axe = 2, dagger = 2, spear = 2, bow = 2, quiver = 2, crossbow = 2, quarterstaff = 2, talisman = 2,
	unarmed = 2, trap = 2, totem = 2, banner = 2, warcry = 2, companion = 2, shapeshift = 2, bear = 2, wolf = 2, wyvern = 2,
	plant = 2, hazard = 2, bleed = 1.5, poison = 1.5, ignite = 1.5, ailment = 1.5, ally = 1.5, presence = 1.5, rage = 1.5,
	stance = 1.5, spirit = 1.5, block = 1.5, deflection = 1.5, recoup = 1.5, mark = 1.5, flask = 1.5, critical = 1 }
local aliases = { ally = "allies", quarterstaff = "quarterstaves", warcry = "warcries", bow = "bows", talisman = "talismans" }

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
		local req = U.lower(gem.weaponRequirements or ""):gsub("non%-%a+", "")
		local desc = U.lower(gem.name .. " " .. (gem.grantedEffect.description or ""))
		for _, key in ipairs(weaponKeys) do if req:find("%f[%a]" .. key) then tags[key] = true end end
		for _, key in ipairs(mechanicKeys) do if desc:find("%f[%a]" .. key) then tags[key] = true end end
		if tags.bow then tags.quiver = true end
		if tags.minion or tags.companion or tags.banner or tags.warcry then tags.ally, tags.presence = true, true end
		if tags.minion or tags.persistent or tags.companion then tags.spirit = true end
		if tags.bleed or tags.poison or tags.ignite then tags.ailment = true end
		if tags.active_blocking or req:find("shield", 1, true) then tags.block = true end
		if primary == "Dexterity" or tags.sword or tags.dagger or tags.spear then tags.deflection = true end
		if primary == "Intelligence" or tags.spell then tags.recoup = true end
		if tags.sword then tags.stance = true end
		if tags.sword or tags.dagger or tags.spear or tags.quarterstaff or tags.crossbow or tags.trap then tags.critical = true end
	end
	return { tags = tags, primary = primary, attribute = args.attribute }
end

local function allocate(spec, node, limits, style)
	local path = route(spec, node)
	if not path then U.fail("Disconnected or unsupported passive %s", tostring(node and node.id)) end
	local normal, asc = remaining(spec, limits)
	if paidCost(path) > (node.ascendancyName and asc or normal) then U.fail("Passive path exceeds point budget") end
	local attribute = style.attribute or deficit(U.output()) or style.primary
	local mode, index = spec.allocMode, spec.attributeIndex
	spec.allocMode = 0
	for _, step in ipairs(path) do
		if step.isAttribute then
			spec.attributeIndex = spec:GetAttributeIndexForNodeId(step.id, attribute)
			break
		end
	end
	local ok, err = pcall(function()
		spec:AllocNode(node, path)
	end)
	spec.allocMode, spec.attributeIndex = mode, index
	if not ok then error(err, 0) end
	if not node.alloc then U.fail("PoB did not allocate passive %s", node.id) end
	U.recalc()
end

local function relevance(node, style, need)
	if node.isAttribute then return need and 10 or 0.1 end
	local text, base = U.lower(node.dn .. " " .. table.concat(node.sd or {}, " ")), node.type == "Notable" and 1 or 0
	local score = base
	for tag, weight in pairs(tagWeights) do
		local alt = aliases[tag]
		if style.tags[tag] and (text:find("%f[%a]" .. tag) or alt and text:find("%f[%a]" .. alt)) then score = score + weight end
	end
	if score == base and style.tags.area and text:find("area", 1, true) then score = score + 1.5 end
	if text:find("maximum life") or text:find("resistance") or text:find("evasion") or text:find("energy shield") or text:find("armour") then score = score + 1.5 end
	if text:find("skill speed") or text:find("mana regeneration") then score = score + 1 end
	return score
end
POBMCP.passiveRelevance = { profile = profile, score = relevance }

local function candidates(spec, style, asc, available)
	local list, need = {}, deficit(U.output())
	for _, node in pairs(spec.nodes) do
		local leap = #(node.intuitiveLeapLikesAffecting or {}) > 0
		if (node.ascendancyName ~= nil) == asc and (leap or node.pathDist and node.pathDist <= math.min(available + 1, 8))
			and (node.type == "Normal" or node.type == "Notable") then
			local path = route(spec, node)
			local cost = path and paidCost(path)
			if path and cost <= math.min(available, 7) then
				local score = 0
				for _, step in ipairs(path) do
					if step.type == "Keystone" or step.type == "Socket" then score = -math.huge break end
					score = score + relevance(step, style, need)
				end
				table.insert(list, { node = node, path = path, score = score / #path, id = node.id, cost = cost })
			end
		end
	end
	table.sort(list, function(a, b)
		if a.score == b.score then return byCost(a, b) end
		return a.score > b.score
	end)
	return list
end

local function pacedGain(before, after, floors)
	for key, floor in pairs(floors or {}) do
		local value = before.states[1].native[key]
		if value and (after.states[1].native[key] or -math.huge) < math.min(value, floor) then return end
	end
	if not after.sustainKnown then
		if before.sustainKnown then return end
		return 0
	end
	if before.sustainedDPS > 0 and after.sustainedDPS <= 0 then return end
	return (after.sustainedDPS - before.sustainedDPS) / math.max(before.sustainedDPS, 1)
end

local function bestPath(build, style, asc, available, limits, floors)
	local list = candidates(build.spec, style, asc, available)
	local calculate, base = build.calcsTab:GetMiscCalculator()
	local state = asc and build.spec:CreateUndoState()
	local before = asc and POBMCP.handlers.combat_report({ enemy = "boss" })
	local best, high = nil, -math.huge
	for i = 1, math.min((asc or style.tags.melee) and 24 or 4, #list) do
		local candidate = list[i]
		if candidate.score == -math.huge then break end
		local offence, defence
		if asc then
			allocate(build.spec, candidate.node, limits, style)
			local after = POBMCP.handlers.combat_report({ enemy = "boss" })
			offence, defence = build.calcsTab:CalculateCombinedOffDefStat(U.output(), base)
			offence = pacedGain(before, after, floors)
			build.spec:RestoreUndoState(state)
			U.recalc()
		else
			local added = {}
			for _, step in ipairs(candidate.path) do added[step] = true end
			local output = calculate({ addNodes = added }, false)
			offence, defence = build.calcsTab:CalculateCombinedOffDefStat(output, base)
			if base.CombinedDPS <= 0 then offence = 0 end
		end
		if offence then
			local score = (offence + defence * 3) / math.max(candidate.cost, 1) + candidate.score * 0.01
			if score > high then best, high = candidate.node, score end
		end
	end
	return best
end

local function automatic(build, style, limits, floors)
	for _, ascendancy in ipairs({ true, false }) do
		while true do
			local normal, asc = remaining(build.spec, limits)
			local available = ascendancy and asc or normal
			if available <= 0 then break end
			local node = bestPath(build, style, ascendancy, available, limits, floors)
			if not node then break end
			allocate(build.spec, node, limits, style)
		end
	end
end

local function resolveVariant(treeNode, choice)
	local num = type(choice) == "number" and choice % 1 == 0
	local want = type(choice) == "string" and U.lower(U.clean(choice)) or nil
	if not num and (not want or want == "") then return nil end
	for _, opt in ipairs(treeNode.options or {}) do
		if num and opt.effectId == choice or want and U.lower(U.clean(opt.dn or opt.name)) == want then
			return opt.effectId
		end
	end
end

local function applyVariants(spec, variants)
	if type(variants) ~= "table" then U.fail("variants must be a table") end
	local entries = {}
	for k, choice in pairs(variants) do
		local id = (type(k) == "number" or (type(k) == "string" and k:match("^%d+$"))) and tonumber(k) or nil
		if not id or id ~= math.floor(id) or id <= 0 or id == math.huge then U.fail("Invalid variant passive id '%s'", tostring(k)) end
		table.insert(entries, { id = id, choice = choice })
	end
	if #entries == 0 then return end
	table.sort(entries, function(a, b) return a.id < b.id end)
	for _, entry in ipairs(entries) do
		local node = spec.allocNodes[entry.id]
		if not node or not node.isMultipleChoiceVariant then U.fail("Passive %d is not an allocated variant node", entry.id) end
		local effId = resolveVariant(spec.tree.nodes[entry.id] or node, entry.choice)
		if not effId then U.fail("Invalid variant '%s' for passive %d", tostring(entry.choice), entry.id) end
		if not spec:SwitchVariantNode(entry.id, effId) then U.fail("Failed to switch variant for passive %d", entry.id) end
	end
	spec:BuildAllDependsAndPaths()
	U.recalc()
end

local function apply(build, args, limits)
	local spec, style = build.spec, profile(build, args)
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
		if not node.alloc then allocate(spec, node, limits, style) end
	end
	if args.variants ~= nil then applyVariants(spec, args.variants) end
	if args.auto then automatic(build, style, limits, args.floors) end
	local normal, asc = remaining(spec, limits)
	if normal < 0 or asc < 0 then U.fail("Allocated passives exceed point budget") end
	local result = { nodes = {}, warnings = {}, points = limits.points, ascendancyPoints = limits.ascendancyPoints,
		used = limits.points - normal, ascendancyUsed = limits.ascendancyPoints - asc, attributes = {} }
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
	if not ok then
		build.spec:RestoreUndoState(state)
		U.recalc()
		error(result, 0)
	end
	return result
end

return M
