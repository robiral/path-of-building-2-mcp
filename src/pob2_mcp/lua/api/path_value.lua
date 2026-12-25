local U = POBMCP.util
local V = {}

function V.counts(spec)
	local total, asc, secondary = spec:CountAllocNodes()
	local modes = { 0, 0, 0 }
	for _, node in pairs(spec.allocNodes) do
		local mode = node.allocMode or 0
		if mode ~= 0 and not node.ascendancyName and node.type ~= "ClassStart" and node.isFreeAllocate == nil then
			if not modes[mode] then U.fail("Unsupported weapon mode %s", mode) end
			modes[mode] = modes[mode] + 1
		end
	end
	local shared = total - modes[1] - modes[2] - modes[3]
	return { total = total, modes = modes, shared = shared, ascendancy = asc + secondary,
		effective = shared + math.max(unpack(modes)) }
end

function V.paidCost(path)
	local cost = 0
	for _, step in ipairs(path) do
		if not step.isFreeAllocate then cost = cost + 1 end
	end
	return cost
end

local function affected(spec)
	local node = spec.nodes[58815]
	for _, id in ipairs(node and node.linkedId or {}) do
		if id == 37084 then return true end
	end
end

function V.edgeError(spec, path, root)
	if not affected(spec) then return end
	local allocated = spec.allocNodes
	local previous = root
	for i = #(path or {}), 1, -1 do
		local step = path[i]
		if previous.id == 58815 and step.id == 37084 or previous.id == 37084 and step.id == 58815 then
			return "Invalid Greatsword shortcut 58815-37084. Route via 29997, 30636, 57292."
		end
		previous = step
	end
	if allocated[58815] and allocated[37084] then
		local missing = {}
		for _, id in ipairs({ 29997, 30636, 57292 }) do
			if not allocated[id] then table.insert(missing, id) end
		end
		if #missing > 0 then return "Existing Greatsword shortcut 58815-37084 missing " .. table.concat(missing, ", ") end
	end
end

local function finite(value)
	return type(value) == "number" and math.abs(value) < math.huge
end

function V.snapshot(report)
	local state = report.states[1]
	local result = { activeDPS = state.metric ~= "unavailable" and state.dps or nil,
		sustainedDPS = report.sustainKnown and report.sustainedDPS or nil }
	for key, value in pairs(state.native) do
		if finite(value) then result[key] = value end
	end
	for _, kind in ipairs({ "Physical", "Fire", "Cold", "Lightning", "Chaos" }) do
		local hit = result[kind .. "MaximumHitTaken"]
		if hit then result.minimumHit = math.min(result.minimumHit or hit, hit) end
	end
	if result.Life then result.pool = result.Life + (result.EnergyShield or 0) end
	if result.CritMultiplier then result.critBonusPercent = (result.CritMultiplier - 1) * 100 end
	local minion = state.native.Minion
	if minion then
		for _, key in ipairs({ "CombinedDPS", "Life", "PhysicalDamageReduction", "FireResist", "ColdResist", "LightningResist", "ChaosResist" }) do
			if finite(minion[key]) then result["Minion" .. key] = minion[key] end
		end
	end
	return result
end

local function change(a, b)
	if a and b then return math.max(-1, math.min(1, (b - a) / math.max(math.abs(a), 1))) end
end

local function mean(...)
	local sum, count = 0, 0
	for i = 1, select("#", ...) do
		local value = select(i, ...)
		if value then sum, count = sum + value, count + 1 end
	end
	if count > 0 then return sum / count end
end

local function guard(a, b, floors)
	for _, key in ipairs(U.sortedKeys(floors or {})) do
		if not a[key] or not b[key] then return "Unsupported floor " .. key end
		if b[key] < math.min(a[key], floors[key]) then return "Below floor " .. key end
	end
	for _, key in ipairs({ "Str", "Dex", "Int" }) do
		local gap = (b["Req" .. key] or 0) - (b[key] or 0)
		if gap > math.max(0, (a["Req" .. key] or 0) - (a[key] or 0)) then return "Lost requirement " .. key end
	end
	if (b.SpiritUnreserved or 0) < 0 then return "Insufficient Spirit" end
	if not a.sustainedDPS or not b.sustainedDPS then return "Inconclusive sustained Boss DPS" end
	if a.sustainedDPS > 0 and b.sustainedDPS <= 0 then return "Unusable skill" end
end

function V.score(a, b, cost, goal, floors)
	local function gain(key) return change(a[key], b[key]) end
	local defence = mean(gain("minimumHit"), gain("pool"),
		mean(gain("PhysicalDamageReduction"), gain("FireResist"), gain("ColdResist"),
			gain("LightningResist"), gain("ChaosResist")),
		mean(gain("EvadeChance"), gain("BlockChance"), gain("SpellBlockChance")),
		mean(gain("LifeRegenRecovery"), gain("EnergyShieldRegenRecovery"), gain("EnergyShieldRecharge"))) or 0
	local area = gain("AreaOfEffectRadius") or gain("AreaOfEffectMod")
	local movement = mean(gain("Speed"), gain("MovementSpeedMod"), area, gain("ChainMax"), gain("ProjectileCount")) or 0
	local reason = guard(a, b, floors)
	if reason or cost <= 0 then return nil, reason or "No charged points", defence, movement end
	local damage = gain("sustainedDPS")
	local values = { boss = damage + 0.15 * defence, balanced = 0.5 * (damage + defence),
		mixed = 0.5 * damage + 0.30 * movement + 0.20 * defence,
		defence = defence, mapping = 0.5 * damage + 0.25 * defence + 0.25 * movement }
	return values[goal or "mixed"] / cost, nil, defence, movement
end

function V.additions(spec, path, attribute)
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

local function minionGain(before, after)
	if not before.MinionCombinedDPS then return 0 end
	local mit = 0
	for _, key in ipairs({ "MinionPhysicalDamageReduction", "MinionFireResist", "MinionColdResist", "MinionLightningResist", "MinionChaosResist" }) do
		if before[key] and after[key] then mit = mit + (after[key] - before[key]) / 100 end
	end
	return 0.5 * (change(before.MinionCombinedDPS, after.MinionCombinedDPS) or 0)
		+ 0.25 * (change(before.MinionLife, after.MinionLife) or 0) + 0.25 * mit
end

function V.candidateValue(before, after, candidate, style)
	local score, reason, defence = V.score(before, after, math.max(candidate.cost, 1), style.goal, style.floors)
	if reason == "Inconclusive sustained Boss DPS" and not before.sustainedDPS then
		local gain = math.max(defence, minionGain(before, after))
		if gain > 0 or candidate.kind == "attribute" then return gain / math.max(candidate.cost, 1) end
	end
	return score
end

local function review(node, warnings)
	for _, line in ipairs(node.sd or {}) do
		local text = " " .. U.lower(line) .. " "
		for _, word in ipairs({ " if ", " while ", " when ", " recently", " on kill", " on hit", " against ",
			" charge", " per ", " after ", " before ", " during ", " every ", " chance to ", " unless " }) do
			if text:find(word, 1, true) then
				table.insert(warnings, "Verify conditional enabler and uptime: " .. line)
				break
			end
		end
	end
	if node.unknown or node.extra or not node.modList or #node.modList == 0 then
		table.insert(warnings, "Review potentially unmodelled stats on " .. node.id)
	end
end

local function validate(args)
	local nodes, seen = args.nodes, {}
	if type(nodes) ~= "table" or #nodes < 1 or #nodes > 12 then U.fail("Supply 1 to 12 passive IDs") end
	for i, id in pairs(nodes) do
		if not finite(i) or i < 1 or i > #nodes or i % 1 ~= 0
			or not finite(id) or id <= 0 or id % 1 ~= 0 or seen[id] then U.fail("Expected distinct positive integer IDs") end
		seen[id] = true
	end
	for i = 1, #nodes do if not nodes[i] then U.fail("Expected passive IDs") end end
	if args.goal ~= nil and not ({ mixed = true, boss = true, balanced = true, defence = true, mapping = true })[args.goal] then
		U.fail("Unsupported goal")
	end
	if args.floors ~= nil and type(args.floors) ~= "table" then U.fail("Expected numeric floors") end
	for name, value in pairs(args.floors or {}) do
		if type(name) ~= "string" or not finite(value) then U.fail("Expected numeric floors") end
	end
end

local function unsupported(node, ordinary, mode)
	return not ordinary(node) or node.isMultipleChoiceVariant or node.isMultipleChoice
		or #node.intuitiveLeapLikesAffecting > 0 or node.type == "Socket" or node.containJewelSocket
		or mode > 0 and (node.ascendancyName or node.type == "Keystone")
end

local function simulate(build, row, ctx)
	local original = build.spec
	local spec = new("PassiveSpec"):PassiveSpec(build, original.treeVersion)
	build.spec = spec
	spec.jewels = copyTable(original.jewels, true)
	spec:RestoreUndoState(original:CreateUndoState())
	spec.allocMode = original.allocMode
	for id, current in pairs(original.allocNodes) do
		local copy = spec.allocNodes[id]
		if not copy or copy.allocMode ~= current.allocMode then return "Unsupported allocation state at " .. id end
	end
	local node = spec.nodes[row.id]
	local path, reason
	if node.alloc then
		path = { unpack(node.depends) }
	else
		path, reason = ctx.route(spec, node, spec.allocMode)
	end
	if not path then return reason or "Disconnected or unsupported route" end
	for _, step in ipairs(path) do
		if unsupported(step, ctx.ordinary, step.alloc and step.allocMode or spec.allocMode) then
			return "Unsupported special passive " .. step.id
		end
		if step.isAttribute then spec.attributeIndex = spec:GetAttributeIndexForNodeId(step.id, ctx.attribute) end
	end
	if node.alloc then spec:DeallocNode(node) else spec:AllocNode(node, path) end
	if (not not node.alloc) == row.allocated then return "Native allocation failed" end
	local source = row.allocated and original or spec
	local other = row.allocated and spec or original
	for i = #path, 1, -1 do
		local id = path[i].id
		if source.allocNodes[id] and not other.allocNodes[id] then
			local step = source.nodes[id]
			local detail = ctx.describe(source, step)
			detail.mode = step.allocMode
			table.insert(row.path, id)
			table.insert(row.nodes, detail)
			review(step, row.warnings)
		end
	end
	row.counts = V.counts(spec)
	row.effectiveDelta = row.counts.effective - ctx.counts.effective
	row.cost = math.abs(row.counts.total - ctx.counts.total) + math.abs(row.counts.ascendancy - ctx.counts.ascendancy)
	if row.cost ~= #row.path then return "Unsupported dependent allocation change" end
	local edge = V.edgeError(spec)
	if edge then return edge end
	local report = POBMCP.handlers.combat_report({ enemy = "boss" })
	row.after = V.snapshot(report)
	for _, warning in ipairs(report.warnings) do table.insert(row.warnings, warning) end
	row.delta, row.perPoint = {}, {}
	for key, value in pairs(row.after) do
		if ctx.before[key] and row.cost > 0 then
			row.delta[key] = value - ctx.before[key]
			row.perPoint[key] = row.delta[key] / row.cost
		end
	end
	row.score, reason, row.defenceGain, row.speedProxy = V.score(ctx.before, row.after, row.cost, ctx.goal, ctx.floors)
	return reason
end

local function restore(build, original, search)
	build.spec = original
	build.treeTab.viewer.searchStrCached = search
	U.recalc()
end

local function trial(build, row, ctx)
	local original, search = build.spec, build.treeTab.viewer.searchStrCached
	local node = original.nodes[row.id]
	if ctx.edge then return ctx.edge end
	if ctx.mode ~= 0 and (ctx.mode ~= ctx.weaponSet or not ctx.counts.modes[ctx.mode]) then
		return "Unsupported inactive weapon mode"
	end
	if unsupported(node, ctx.ordinary, ctx.mode) then return "Unknown or unsupported special passive" end
	row.name, row.allocated = node.dn, not not node.alloc
	if node.alloc and node.allocMode ~= 0 and node.allocMode ~= ctx.weaponSet then return "Inactive weapon passive" end
	local ok, reason = pcall(simulate, build, row, ctx)
	restore(build, original, search)
	if not ok then error(reason, 0) end
	return reason
end

function V.compare(args, route, describe, ordinary, attribute)
	validate(args)
	local build = U.build()
	local report = POBMCP.handlers.combat_report({ enemy = "boss" })
	local ctx = { route = route, describe = describe, ordinary = ordinary, attribute = attribute,
		goal = args.goal or "mixed", floors = args.floors, before = V.snapshot(report),
		counts = V.counts(build.spec), mode = build.spec.allocMode, weaponSet = build.itemsTab.activeItemSet.weaponSet,
		edge = V.edgeError(build.spec) }
	local result = { goal = ctx.goal, before = ctx.before, counts = ctx.counts, mode = ctx.mode,
		weaponSet = ctx.weaponSet, rows = {}, warnings = report.warnings, speedIsProxy = true, enemy = report.enemy,
		proxyNote = "Speed, movement, area, chains and projectiles proxy pack coverage. Unavailable metrics are omitted. No extra Boss hits assumed." }
	if ctx.edge then table.insert(result.warnings, ctx.edge) end
	for _, id in ipairs(args.nodes) do
		local row = { id = id, path = {}, nodes = {}, warnings = {} }
		row.reason = trial(build, row, ctx)
		row.eligible = row.reason == nil
		table.insert(result.rows, row)
	end
	table.sort(result.rows, function(a, b)
		if a.score ~= b.score then return (a.score or -math.huge) > (b.score or -math.huge) end
		if a.cost ~= b.cost then return (a.cost or math.huge) < (b.cost or math.huge) end
		return a.id < b.id
	end)
	return result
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

function V.applyVariants(spec, variants)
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

function V.shortlist(list, available, asc, byCost)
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

return V
