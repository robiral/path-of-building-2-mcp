--- Guards for passives_rebalance: protected nodes, keep validation, bounded funding retries and warnings.
local U = POBMCP.util
local gaps = dofile(POBMCP_API_DIR .. "/gaps.lua")
local M = {}
local MAX_KEEP, MAX_RETRIES = 64, 8

local function nodeName(spec, id)
	local raw = spec.allocNodes[id]
	local node = (spec.hashOverrides and spec.hashOverrides[id]) or raw
	local base = spec.tree and spec.tree.nodes and spec.tree.nodes[id]
	return (base and base.dn) or (node and node.dn) or tostring(id)
end

--- Returns a map of protected node ids and a sorted list of { id, name, reason, lines } rows.
--- Fails when any id in keep is invalid or not currently allocated.
function M.protectedSet(spec, keep)
	local map, rows = {}, {}
	if keep ~= nil then
		if type(keep) ~= "table" or #keep > MAX_KEEP then U.fail("keep must be an array of at most %d node IDs", MAX_KEEP) end
		for _, id in ipairs(keep) do
			if type(id) ~= "number" or id % 1 ~= 0 or id <= 0 then U.fail("keep IDs must be positive integers") end
			if not spec.allocNodes[id] then U.fail("keep names passive %s, which is not allocated", tostring(id)) end
			map[id] = "keep"
		end
	end
	for _, id in ipairs(U.sortedKeys(spec.allocNodes)) do
		if type(id) == "number" then
			local lines = gaps.unparsedLines(spec, id)
			if #lines > 0 then
				table.insert(rows, { id = id, name = nodeName(spec, id), reason = map[id] == "keep" and "keep,unparsed" or "unparsed",
					lines = lines })
				map[id] = map[id] or "unparsed"
			elseif map[id] == "keep" then
				table.insert(rows, { id = id, name = nodeName(spec, id), reason = "keep" })
			end
		end
	end
	return map, rows
end

--- False when any node in a removal chain is protected or in keep.
function M.rowAllowed(row, protected)
	for _, id in ipairs(row.ids) do
		if protected[id] then return false end
	end
	return true
end

--- Retries funding without previously rejected removal rows up to MAX_RETRIES times after a V.score rejection.
function M.attempt(search, ctx, run, cap)
	local outcome, reason, retryable = run(nil)
	if outcome == true then return true end
	if not retryable then return reason end
	local firstReason = reason
	local skip = {}
	for _, row in ipairs(outcome) do skip[row] = true end
	for _ = 1, MAX_RETRIES do
		if ctx.tested >= cap then
			search.incomplete = true
			return firstReason
		end
		outcome, reason, retryable = run(skip)
		if outcome == true then return true end
		if not retryable then return outcome == nil and firstReason or reason end
		for _, row in ipairs(outcome) do skip[row] = true end
	end
	search.incomplete = true
	return firstReason
end

--- Warnings when Spirit is already negative before the search or weapon_set omits the main skill.
function M.warnings(build, ctx, mode)
	local out = {}
	if (ctx.base.SpiritUnreserved or 0) < 0 then
		out[#out + 1] = "Unreserved Spirit is below zero before the search; exchanges that do not lower it further are still proposed."
	end
	local mainGroup = build.skillsTab and build.skillsTab.socketGroupList and build.skillsTab.socketGroupList[build.mainSocketGroup]
	if mode > 0 and mainGroup and mainGroup["set" .. mode] == false then
		out[#out + 1] = "Main skill is not used on weapon set " .. mode .. "; gains come from effects PoB applies across sets."
	end
	return out
end

return M
