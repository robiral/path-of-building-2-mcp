local U = POBMCP.util
local M = {}

local ATTRS = { "Str", "Dex", "Int" }
local SHORT_TO_NAME = { Str = "Strength", Dex = "Dexterity", Int = "Intelligence" }
local NAME_TO_SHORT = { Strength = "Str", Dexterity = "Dex", Intelligence = "Int" }
local COLOR_TO_COUNT = { [1] = "R", [2] = "G", [3] = "B" }

local function supportEffect(entry)
	if type(entry) ~= "table" then return nil end
	local se = entry.supportEffect and entry.supportEffect.grantedEffect
	if se then return not se.hidden and se or nil end
	local ge = entry.grantedEffect or (entry.gemData and entry.gemData.grantedEffect)
	return (ge and ge.support and not ge.hidden) and ge or nil
end

local function tallySupport(counts, entry)
	local ge = supportEffect(entry)
	local key = ge and COLOR_TO_COUNT[ge.color]
	if key then counts[key] = counts[key] + 1 end
end

function M.supportAttrOverhead(build, extraSupport)
	build = build or U.build()
	local counts = { R = 0, G = 0, B = 0 }
	for _, group in pairs(build.skillsTab and build.skillsTab.socketGroupList or {}) do
		if group.enabled and group.gemList then
			for _, gem in pairs(group.gemList) do
				if gem.enabled ~= false then tallySupport(counts, gem) end
			end
		end
	end
	if extraSupport then
		if extraSupport.grantedEffect or extraSupport.gemData or extraSupport.supportEffect then
			tallySupport(counts, extraSupport)
		else
			for _, entry in ipairs(extraSupport) do tallySupport(counts, entry) end
		end
	end
	return { Str = counts.R * 5, Dex = counts.G * 5, Int = counts.B * 5, counts = counts }
end

function M.meetsAttrs(output)
	output = output or U.output()
	for _, key in ipairs(ATTRS) do
		if (output[key] or 0) < (output["Req" .. key] or 0) then return false end
	end
	return true
end

function M.fitsSupport(build, supportGem, output)
	output = output or U.output()
	local overhead = M.supportAttrOverhead(build, supportGem)
	for _, key in ipairs(ATTRS) do
		if overhead[key] > (output[key] or 0) then return false end
	end
	return true
end

local function isBuffGem(gem)
	if gem.tags and (gem.tags.buff or gem.tags.persistent) then return true end
	local first = gem.grantedEffect and gem.grantedEffect.levels and gem.grantedEffect.levels[1]
	return first and (first.spiritReservationFlat or 0) > 0 or false
end

local function resolveModDB(modDB)
	if modDB ~= nil then return modDB end
	local env = U.env and U.env()
	return env and env.player and env.player.modDB or nil
end

local function highestSatisfies(modDB)
	return modDB and modDB:Flag(nil, "GemAttributeRequirementsSatisfiedByHighestAttribute") or false
end

function M.gemReqMet(inst, output, modDB)
	output = output or U.output()
	local anyHighest = highestSatisfies(resolveModDB(modDB))
	local mult = output.GlobalGemAttributeRequirements or 1
	local maxAttr = math.max(output.Str or 0, output.Dex or 0, output.Int or 0)
	for _, attr in ipairs(ATTRS) do
		local need = math.floor((inst["req" .. attr] or 0) * mult)
		local have = anyHighest and maxAttr or (output[attr] or 0)
		if need > have then return false, attr end
	end
	return true
end

function M.capBuffLevel(gem, limit, output, isSecondary, overhead, modDB)
	output = output or U.output()
	local anyHighest = highestSatisfies(resolveModDB(modDB))
	local mult = output.GlobalGemAttributeRequirements or 1
	local capOffAttr = isSecondary == true and isBuffGem(gem) and not anyHighest
	local maxAttr = math.max(output.Str or 0, output.Dex or 0, output.Int or 0)
	local minStats = gem.grantedEffect.levels[gem.Tier]
	local minReqLv = minStats and minStats.levelRequirement or 1
	local caps = {}
	for _, attr in ipairs(ATTRS) do
		local avail = anyHighest and maxAttr or (output[attr] or 0)
		if capOffAttr and (gem["req" .. attr] or 0) > 0 and avail < maxAttr * 0.75 then
			local minReq = math.floor(calcLib.getGemStatRequirement(minReqLv, gem["req" .. attr], false) * mult)
			local existing = math.max(output["Req" .. attr] or 0, overhead and overhead[attr] or 0)
			caps[attr] = math.min(avail, math.max(minReq, existing))
		else
			caps[attr] = avail
		end
	end
	for level = gem.naturalMaxLevel, gem.Tier, -1 do
		local stats = gem.grantedEffect.levels[level]
		local req = stats and stats.levelRequirement
		if req and req <= limit.level then
			local ok = true
			for _, attr in ipairs(ATTRS) do
				if math.floor(calcLib.getGemStatRequirement(req, gem["req" .. attr], false) * mult) > caps[attr] then
					ok = false
					break
				end
			end
			if ok then return level end
		end
	end
	return nil
end

function M.usableLevel(gem, limit, isSecondary, modDB)
	local build = U.build()
	return M.capBuffLevel(gem, limit, U.output(), isSecondary == true, M.supportAttrOverhead(build), resolveModDB(modDB))
end

local function computeDeficits(output)
	local d, total, worstKey, worstGap = {}, 0, nil, 0
	for _, key in ipairs(ATTRS) do
		local gap = math.max(0, (output["Req" .. key] or 0) - (output[key] or 0))
		d[key], total = gap, total + gap
		if gap > worstGap then worstKey, worstGap = key, gap end
	end
	return d, total, worstKey
end

local function nodeAttrName(spec, nodeId)
	return (spec.hashOverrides[nodeId] and spec.hashOverrides[nodeId].dn) or (spec.nodes[nodeId] and spec.nodes[nodeId].dn)
end

local function applyNodeAttr(spec, nodeId, attrName)
	local idx = spec:GetAttributeIndexForNodeId(nodeId, attrName)
	if not idx or idx <= 0 then return false end
	if spec.IsUnlockedAttributeForNodeId and not spec:IsUnlockedAttributeForNodeId(nodeId, attrName) then return false end
	spec:SwitchAttributeNode(nodeId, idx)
	if spec.hashOverrides[nodeId] then
		spec:ReplaceNode(spec.nodes[nodeId], spec.hashOverrides[nodeId])
	end
	return true
end

local function restoreNodeAttr(spec, nodeId, prevDn, hadOverride)
	if hadOverride and NAME_TO_SHORT[prevDn] then
		applyNodeAttr(spec, nodeId, prevDn)
	else
		spec.hashOverrides[nodeId] = nil
		if spec.nodes[nodeId] and spec.tree.nodes[nodeId] then
			spec:ReplaceNode(spec.nodes[nodeId], spec.tree.nodes[nodeId])
		end
	end
end

local function flexNodes(spec)
	local ids = {}
	for _, id in ipairs(U.sortedKeys(spec.allocNodes)) do
		if spec.allocNodes[id] and spec.allocNodes[id].isAttribute then table.insert(ids, id) end
	end
	table.sort(ids, function(a, b)
		local ma, mb = (spec.nodes[a].allocMode or 0), (spec.nodes[b].allocMode or 0)
		if ma ~= mb then return ma < mb end
		return a < b
	end)
	return ids
end

local function tryFlex(spec, nodeId, targetName, requireReduction)
	local curOverride = spec.hashOverrides[nodeId]
	local prevDn = nodeAttrName(spec, nodeId)
	if prevDn == targetName then return false end
	local beforeD, beforeTotal = computeDeficits(U.output())
	if not applyNodeAttr(spec, nodeId, targetName) then return false end
	U.recalc()
	local afterD, afterTotal = computeDeficits(U.output())
	local brokeOther = false
	for _, key in ipairs(ATTRS) do
		if beforeD[key] == 0 and afterD[key] > 0 then brokeOther = true; break end
	end
	if brokeOther or (requireReduction and afterTotal >= beforeTotal) or (not requireReduction and afterTotal > beforeTotal) then
		restoreNodeAttr(spec, nodeId, prevDn, curOverride ~= nil)
		U.recalc()
		return false
	end
	return true, prevDn
end

function M.rebalance(args)
	args = args or {}
	local spec = U.build().spec
	local _, initialTotal, needKey = computeDeficits(U.output())
	local changed, nodes = {}, flexNodes(spec)
	if initialTotal > 0 and #nodes > 0 then
		local guard = #nodes * 3
		while needKey and guard > 0 do
			guard = guard - 1
			local targetName, output = SHORT_TO_NAME[needKey], U.output()
			table.sort(nodes, function(a, b)
				local ka, kb = NAME_TO_SHORT[nodeAttrName(spec, a)], NAME_TO_SHORT[nodeAttrName(spec, b)]
				local sa = ka and ((output[ka] or 0) - (output["Req" .. ka] or 0)) or math.huge
				local sb = kb and ((output[kb] or 0) - (output["Req" .. kb] or 0)) or math.huge
				if sa ~= sb then return sa > sb end
				return a < b
			end)
			local progressed = false
			for _, id in ipairs(nodes) do
				local ok, prevDn = tryFlex(spec, id, targetName, true)
				if ok then
					table.insert(changed, { nodeId = id, from = prevDn, to = targetName })
					progressed = true
					break
				end
			end
			if not progressed then break end
			_, _, needKey = computeDeficits(U.output())
		end
	end
	local _, finalTotal = computeDeficits(U.output())
	if finalTotal == 0 and NAME_TO_SHORT[args.attribute] then
		for _, id in ipairs(flexNodes(spec)) do
			local ok, prevDn = tryFlex(spec, id, args.attribute, false)
			if ok then table.insert(changed, { nodeId = id, from = prevDn, to = args.attribute }) end
		end
		_, finalTotal = computeDeficits(U.output())
	end
	return { ok = finalTotal == 0, changed = changed, deficitBefore = initialTotal, deficitAfter = finalTotal }
end

function M.validateWeaponSets(build, level)
	build = build or U.build()
	level = level or build.characterLevel
	local tab = build.itemsTab
	local set = tab and tab.activeItemSet
	if not set then return { ok = true } end
	local origSet = set.weaponSet or 1
	local w1n, w2n = weaponSetSlotName("Weapon 1", 2), weaponSetSlotName("Weapon 2", 2)
	local has2 = (tab.slots[w1n] and tab.slots[w1n].selItemId or 0) > 0 or (set[w1n] and (set[w1n].selItemId or 0) > 0)
		or (tab.slots[w2n] and tab.slots[w2n].selItemId or 0) > 0 or (set[w2n] and (set[w2n].selItemId or 0) > 0)
	local setsToCheck = has2 and { 1, 2 } or { 1 }
	local function checkOne(ws)
		if set.weaponSet ~= ws then set.weaponSet = ws; tab:PopulateSlots(); U.recalc() end
		local output = U.output()
		for _, key in ipairs(ATTRS) do
			if (output[key] or 0) < (output["Req" .. key] or 0) then
				return false, string.format("Weapon Set %d unmet %s (%d < %d)", ws, key, output[key] or 0, output["Req" .. key] or 0)
			end
		end
		for _, slot in ipairs(tab.orderedSlots) do
			if not slot.inactive and slot.shown() and (slot.selItemId or 0) > 0 then
				local item = tab.items[slot.selItemId]
				if item and item.requirements and (item.requirements.level or 0) > level then
					return false, string.format("Weapon Set %d %s requires level %d > %d", ws, slot.slotName, item.requirements.level, level)
				end
			end
		end
		return true
	end
	local okCall, valid, reason = pcall(function()
		for _, ws in ipairs(setsToCheck) do
			local okSet, err = checkOne(ws)
			if not okSet then return false, err end
		end
		return true, nil
	end)
	if set.weaponSet ~= origSet then set.weaponSet = origSet; tab:PopulateSlots(); U.recalc() end
	if not okCall then error(valid, 0) end
	return { ok = valid, reason = reason }
end

return M
