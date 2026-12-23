--- Structural readings for build_readiness that PoB reports for one weapon set at a time.
local U = POBMCP.util
local M = {}

local function playerGroup(clone, set)
	for index, group in ipairs(clone.skillsTab.socketGroupList) do
		if group.enabled and group.source == nil and group["set" .. set] ~= false then return index end
	end
end

--- Unreserved Spirit per weapon set, read on a copy of the build with that set active and its first enabled player
--- group as the main skill. perSet lists { set, group, unreserved } for each weapon set that has such a group.
--- minimum is the lowest of those figures and is absent when no set has one.
-- INVARIANT: PoB reports Spirit reserved as 0 when the main skill is on weapon set 2 and the Spirit skills are
-- flagged for set 1, so the figure is the minimum over one main skill per weapon set.
function M.spirit()
	return POBMCP.onClone(function(clone)
		local result = { perSet = {} }
		for set = 1, clone.itemsTab:GetWeaponSetCount() do
			local index = playerGroup(clone, set)
			if index then
				clone.itemsTab.activeItemSet.weaponSet = set
				clone.mainSocketGroup, clone.calcsTab.input.skill_number = index, index
				clone.itemsTab:PopulateSlots()
				U.recalc()
				local unreserved = U.output().SpiritUnreserved or 0
				table.insert(result.perSet, { set = set, group = index, unreserved = unreserved })
				result.minimum = math.min(result.minimum or unreserved, unreserved)
			end
		end
		return result
	end)
end

POBMCP.readinessStructure = M
return M
