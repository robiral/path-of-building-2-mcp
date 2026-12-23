--- Unmapped skill stats for every enabled player socket group, including supports and buff active skills.
local M = {}

local function existingKeys(gaps)
	local seen = {}
	for _, gap in ipairs(gaps) do
		if gap.code == "unmapped_skill_stat" and gap.detail and gap.detail.skillId then
			seen[tostring(gap.detail.skillId) .. ":" .. tostring(gap.detail.source or "")] = true
		end
	end
	return seen
end

local function hasDescription(describe, stat, scope)
	if type(describe) ~= "function" then return true end
	local ok, lines = pcall(describe, { [stat] = 1 }, scope)
	return ok and type(lines) == "table" and #lines > 0
end

local function checkSupport(index, gem, ge, globalMap, gaps, seen, helpers)
	local key = tostring(ge.id) .. ":support"
	if seen[key] then return end
	local unmapped, seenStats = {}, {}
	for _, set in ipairs(ge.statSets or {}) do
		helpers.collectUnmapped(set.constantStats, true, set, ge, globalMap, unmapped, seenStats)
		helpers.collectUnmapped(set.stats, false, set, ge, globalMap, unmapped, seenStats)
	end
	if (gem.quality or 0) > 0 then
		helpers.collectUnmapped(ge.qualityStats, true, ge.statSets and ge.statSets[1], ge, globalMap, unmapped, seenStats)
	end
	if #unmapped > 0 then
		seen[key] = true
		helpers.addGap(gaps, "unmapped_skill_stat", "medium", ge.name,
			ge.name .. " unmapped support stat(s): " .. table.concat(unmapped, ", "),
			{ skillId = ge.id, source = "support", group = index, stats = unmapped })
	end
end

local function checkBuff(build, index, ge, globalMap, gaps, seen, helpers)
	local key = tostring(ge.id) .. ":buff"
	if seen[key] then return end
	local describe = build.data and build.data.describeStats
	local unmapped, seenOut = {}, {}
	for _, set in ipairs(ge.statSets or {}) do
		local raw, seenRaw = {}, {}
		helpers.collectUnmapped(set.constantStats, true, set, ge, globalMap, raw, seenRaw, helpers.ignore)
		helpers.collectUnmapped(set.stats, false, set, ge, globalMap, raw, seenRaw, helpers.ignore)
		for _, stat in ipairs(raw) do
			if not seenOut[stat] and hasDescription(describe, stat, set.statDescriptionScope) then
				seenOut[stat], unmapped[#unmapped + 1] = true, stat
			end
		end
	end
	if #unmapped > 0 then
		seen[key] = true
		helpers.addGap(gaps, "unmapped_skill_stat", "medium", ge.name,
			ge.name .. " buff skill stat(s) unmapped: " .. table.concat(unmapped, ", "),
			{ skillId = ge.id, source = "buff", group = index, stats = unmapped })
	end
end

--- Scans all enabled player socket groups (including inactive weapon sets and Meta groups) for unmapped stats.
function M.inspect(build, env, globalMap, gaps, helpers)
	local list = build and build.skillsTab and build.skillsTab.socketGroupList
	if not list then return end
	local seen = existingKeys(gaps)
	for index, group in ipairs(list) do
		if group.enabled and group.source == nil then
			for _, gem in ipairs(group.gemList or {}) do
				local data = gem.enabled ~= false and gem.gemData
				local ge = data and data.grantedEffect
				if ge then
					if ge.support then
						checkSupport(index, gem, ge, globalMap, gaps, seen, helpers)
					elseif ge.skillTypes and ge.skillTypes[SkillType.Buff] then
						checkBuff(build, index, ge, globalMap, gaps, seen, helpers)
					end
				end
			end
		end
	end
end

return M
