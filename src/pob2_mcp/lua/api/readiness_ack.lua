--- Blocker ids for build_readiness and the acknowledgements that take a blocker out of the finish count.
local U = POBMCP.util
local M = {}
local CONDITION = "unset_relevant_condition"
local REFUSED = "Blocker %s may not be acknowledged%s. Resolve it with %s."
local UNMATCHED = "acknowledge names %s, which matches no current blocker. Use an id from blockerIds."

local function always()
	return true
end

local function tree()
	return "tree"
end

-- WHY: an open socket is settled only when no support was left unmeasured and none measured raises a figure.
local function socketSettled(detail)
	if detail.fits == 0 or detail.value <= 0 then return true end
	if detail.candidatesReason ~= nil or detail.untested ~= 0 then return false end
	for _, row in ipairs(detail.candidates) do
		if row.groupDelta > 0 or row.mainDelta > 0 then return false end
	end
	return true
end

-- INVARIANT: one entry per blocker code. id returns the detail fields that tell two blockers of the code apart and
-- ack says whether that blocker may be acknowledged. A code without ack must be resolved.
local RULES = {
	main_skill_not_top_damage = { id = function(detail) return detail.main.group end },
	open_support_sockets = { id = function(detail) return detail.group end, ack = socketSettled,
		when = " while a support is unmeasured or raises damage" },
	underleveled_gem = { id = function(detail) return detail.group, detail.gem end, ack = always },
	[CONDITION] = { id = function(detail) return detail.var end, ack = always },
	profitable_passive_swaps = { id = tree, ack = always },
	passive_search_incomplete = { id = tree },
	unspent_passive_points = { id = tree },
	unspent_weapon_set_points = { id = function(detail) return detail.set end, ack = always },
	empty_equipment_slot = { id = function(detail) return detail.slot end, when = " outside Weapon 1 and Weapon 2",
		ack = function(detail) return detail.slot == "Weapon 1" or detail.slot == "Weapon 2" end },
	unmet_requirement = { id = function(detail) return detail.attribute end },
	negative_spirit = { id = function() return "spirit" end },
	config_not_shown = { id = function(detail) return detail.var end, ack = always },
	unmodelled_mechanic = { id = function(detail) return detail.code, detail.skillId or detail.nodeId end, ack = always },
	weak_support = { id = function(detail) return detail.group, detail.replaces.variantId end, ack = always },
}

local function compose(code, ...)
	local parts = { code }
	for index = 1, select("#", ...) do
		local part = select(index, ...)
		if part == nil then U.fail("Blocker %s lacks the detail its id is built from", code) end
		parts[index + 1] = tostring(part)
	end
	return table.concat(parts, ":")
end

--- The id of a blocker row: its code, then the detail fields that tell two blockers of that code apart.
function M.id(blocker)
	local rule = RULES[blocker.code]
	if not rule then U.fail("Blocker code %s has no id rule", tostring(blocker.code)) end
	return compose(blocker.code, rule.id(blocker.detail))
end

local function reasons(map, shape, each)
	local out = {}
	if map == nil then return out end
	if type(map) ~= "table" then U.fail(shape) end
	for key, reason in pairs(map) do
		if type(key) ~= "string" or type(reason) ~= "string" or not reason:find("%S") then U.fail(each) end
		out[key] = reason
	end
	return out
end

--- Validates args.excluded and args.acknowledge. Returns the reason per config option, where an acknowledged
--- unset_relevant_condition id counts as that option excluded, and the reason per acknowledged blocker id.
function M.read(args)
	local excluded = reasons(args.excluded, "excluded maps config option names to reasons",
		"Each excluded config option needs a reason")
	local known = U.build().configTab.varControls
	for _, var in ipairs(U.sortedKeys(excluded)) do
		if not known[var] then U.fail("excluded names %s, which is not a config option", var) end
	end
	local ids = reasons(args.acknowledge, "acknowledge maps blocker ids to reasons",
		"Each acknowledged blocker needs a reason")
	for id, reason in pairs(ids) do
		local var = id:match("^" .. CONDITION .. ":(.+)$")
		if var then excluded[var] = reason end
	end
	return excluded, ids
end

local RANK = { high = 3, medium = 2, low = 1 }

local function appendUnique(target, extra)
	if type(extra) ~= "table" or not extra[1] then return target end
	local out, seen = {}, {}
	for _, list in ipairs({ target or {}, extra }) do
		for _, item in ipairs(list) do
			if not seen[item] then seen[item], out[#out + 1] = true, item end
		end
	end
	return out
end

local function mergeInto(existing, incoming)
	if (RANK[incoming.severity] or 0) > (RANK[existing.severity] or 0) then
		existing.severity = incoming.severity
	end
	if incoming.summary and incoming.summary ~= existing.summary
		and not tostring(existing.summary):find(incoming.summary, 1, true) then
		existing.summary = existing.summary .. "; " .. incoming.summary
	end
	local left, right = existing.detail, incoming.detail
	if type(left) == "table" and type(right) == "table" then
		if right.stats then left.stats = appendUnique(left.stats, right.stats) end
		if right.unparsedLines then left.unparsedLines = appendUnique(left.unparsedLines, right.unparsedLines) end
	end
end

-- INVARIANT: every blocker id is unique so acknowledge addresses one merged entry instead of colliding rows.
local function uniqueBlockers(blockers)
	local out, seen = {}, {}
	for _, blocker in ipairs(blockers) do
		local id = M.id(blocker)
		if seen[id] then
			mergeInto(out[seen[id]], blocker)
		else
			seen[id], out[#out + 1] = #out + 1, blocker
		end
	end
	return out
end

--- Moves each blocker named in ids to acknowledged with its reason. Returns the blockers left and their ids,
--- index for index. Merges blockers that share an id before settling so blockerIds has no duplicates.
--- Fails for a blocker that may not be acknowledged and for an id that matches no blocker.
function M.settle(blockers, acknowledged, ids)
	local kept, keptIds, unmatched = {}, {}, {}
	for id in pairs(ids) do unmatched[id] = true end
	for _, row in ipairs(acknowledged) do unmatched[CONDITION .. ":" .. tostring(row.var)] = nil end
	for _, blocker in ipairs(uniqueBlockers(blockers)) do
		local id, rule = M.id(blocker), RULES[blocker.code]
		if ids[id] == nil then
			kept[#kept + 1], keptIds[#keptIds + 1] = blocker, id
		else
			local allowed = rule.ack and rule.ack(blocker.detail)
			if not allowed then U.fail(REFUSED, id, rule.when or "", tostring(blocker.nextTool)) end
			unmatched[id] = nil
			table.insert(acknowledged, { id = id, code = blocker.code, severity = blocker.severity,
				subject = blocker.subject, summary = blocker.summary, reason = ids[id] })
		end
	end
	local unknown = U.sortedKeys(unmatched)[1]
	if unknown then U.fail(UNMATCHED, unknown) end
	return kept, keptIds
end

return M
