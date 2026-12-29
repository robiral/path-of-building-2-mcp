local function hasStat(set, target)
	for _, key in ipairs(set and set.stats or {}) do if key == target then return true end end
	for _, pair in ipairs(set and set.constantStats or {}) do if pair[1] == target then return true end end
	return false
end

local function dealsNoDamage(set) return hasStat(set, "base_deal_no_damage") end

return dealsNoDamage, hasStat
