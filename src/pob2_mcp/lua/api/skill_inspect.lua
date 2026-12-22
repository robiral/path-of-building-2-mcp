-- Skill/gem mechanical introspection and read-only PoB2 blind-spot auditing.
local U = POBMCP.util
local M = {}

local SKILL_TYPE_NAMES = {}
for name, id in pairs(SkillType or {}) do SKILL_TYPE_NAMES[id] = name end

local CAP_STATS = {
	skill_curses_cannot_apply_to_targets_above_level = true,
	frost_bomb_exposure_does_not_apply_to_enemies_of_level_higher_than_X = true,
	thunderstorm_wet_debuff_cannot_apply_to_targets_above_level = true,
}
local COSMETIC_EXACT = { base_is_projectile = true, is_area_damage = true, base_skill_is_minions_only = true }
local COSMETIC_PREFIXES = {
	"^display_", "^quality_display_", "^action_allowed_queue_time",
	"^precise_cursor_", "^disable_visual_", "^console_", "^cannot_be_supported_by_",
}

local function isCosmeticStat(name)
	if COSMETIC_EXACT[name] then return true end
	for _, pat in ipairs(COSMETIC_PREFIXES) do if name:find(pat) then return true end end
	return false
end

local function targetLevelCap(effect, lvl)
	for _, ss in ipairs(effect.statSets or {}) do
		for idx, statName in ipairs(ss.stats or {}) do
			if CAP_STATS[statName] then
				local val = ss.levels and ss.levels[lvl] and ss.levels[lvl][idx]
				if type(val) == "number" then return val end
			end
		end
		for _, pair in ipairs(ss.constantStats or {}) do
			if CAP_STATS[pair[1]] and type(pair[2]) == "number" then return pair[2] end
		end
	end
end

local function collectSkillTypes(raw, preserveOrder)
	local out = {}
	if not raw then return out end
	if preserveOrder and #raw > 0 then
		for _, v in ipairs(raw) do table.insert(out, SKILL_TYPE_NAMES[v] or tostring(v)) end
		return out
	end
	for k, v in pairs(raw) do if v then table.insert(out, SKILL_TYPE_NAMES[k] or tostring(k)) end end
	table.sort(out)
	return out
end

local function gemLevelEntry(data, gem, effect, lvl)
	local lv = effect.levels and effect.levels[lvl]
	if not lv then return nil end
	local reqLvl, isSup, costs = lv.levelRequirement or 0, effect.support == true, {}
	for _, res in ipairs(data.costs or {}) do
		local amt = lv.cost and lv.cost[res.Resource]
		if amt then costs[res.Resource] = U.round(amt / res.Divisor, 2) end
	end
	local cap = targetLevelCap(effect, lvl)
	return {
		level = lvl, levelRequirement = reqLvl,
		reqStr = gem.reqStr and calcLib.getGemStatRequirement(reqLvl, gem.reqStr, isSup) or 0,
		reqDex = gem.reqDex and calcLib.getGemStatRequirement(reqLvl, gem.reqDex, isSup) or 0,
		reqInt = gem.reqInt and calcLib.getGemStatRequirement(reqLvl, gem.reqInt, isSup) or 0,
		costs = next(costs) and costs or U.null,
		spiritReservationFlat = lv.spiritReservationFlat ~= nil and lv.spiritReservationFlat or U.null,
		spiritReservationPercent = lv.spiritReservationPercent ~= nil and lv.spiritReservationPercent or U.null,
		cooldown = lv.cooldown ~= nil and lv.cooldown or U.null,
		storedUses = lv.storedUses ~= nil and lv.storedUses or U.null,
		targetLevelCap = cap ~= nil and cap or U.null,
	}
end

local function buildLevelCurve(data, gem, effect, extraLevel)
	local levels, minLvl, seen, chosen, curve = effect.levels or {}, nil, {}, {}, {}
	for k in pairs(levels) do if type(k) == "number" and (not minLvl or k < minLvl) then minLvl = k end end
	for _, lvl in ipairs({ minLvl, (gem.Tier and gem.Tier > 0) and gem.Tier or nil, 10, 12, 18, 20, extraLevel }) do
		if type(lvl) == "number" and levels[lvl] and not seen[lvl] then
			seen[lvl] = true
			table.insert(chosen, lvl)
		end
	end
	table.sort(chosen)
	for _, lvl in ipairs(chosen) do table.insert(curve, gemLevelEntry(data, gem, effect, lvl)) end
	return curve
end

local function unmappedStatsForEffect(effect)
	local seen, out = {}, {}
	local function check(ss, name)
		if type(name) ~= "string" or seen[name] or isCosmeticStat(name) then return end
		-- INVARIANT: statSet.statMap inherits data.skillStatMap via skillStatMapMeta.
		if (not ss.statMap or ss.statMap[name] == nil) and (not effect.statMap or effect.statMap[name] == nil) then
			seen[name] = true
			table.insert(out, name)
		end
	end
	for _, ss in ipairs(effect.statSets or {}) do
		for _, name in ipairs(ss.stats or {}) do check(ss, name) end
		for _, pair in ipairs(ss.constantStats or {}) do check(ss, pair[1]) end
	end
	table.sort(out)
	return out
end

local function lessKey(a, b)
	for i = 1, #a do if a[i] ~= b[i] then return a[i] < b[i] end end
	return false
end

local function resolveSkill(data, query)
	if type(query) ~= "string" or query == "" then U.fail("Expected a nonempty skill name or ID") end
	local lq, matches, skillMatches = U.lower(query), {}, {}
	for _, gem in pairs(data.gems or {}) do
		local pri = (gem.id == query or gem.variantId == query) and 1 or gem.grantedEffectId == query and 2
			or U.lower(gem.name or "") == lq and 3
			or (U.lower(gem.variantId or "") == lq or U.lower(gem.grantedEffectId or "") == lq) and 4 or nil
		if pri and gem.grantedEffect then
			local eff, gid = gem.grantedEffect, gem.gameId or ""
			local canonical = not gid:find("Unique", 1, true) and (gid:find("/SkillGem", 1, true) or gid:find("/SupportGem", 1, true))
			table.insert(matches, { gem = gem, key = { pri, (gem.Tier or 0) > 0 and 0 or 1,
				eff.hideFromSideBar and 1 or 0, gem.uniqueTriggered and 1 or 0, eff.fromItem and 1 or 0,
				canonical and 0 or 1, gem.id or "" } })
		end
	end
	if #matches > 0 then
		table.sort(matches, function(a, b) return lessKey(a.key, b.key) end)
		return matches[1].gem, matches[1].gem.grantedEffect
	end
	for skillId, eff in pairs(data.skills or {}) do
		local pri = skillId == query and 1 or U.lower(eff.name or "") == lq and 2 or U.lower(skillId) == lq and 3 or nil
		if pri then
			table.insert(skillMatches, { id = skillId, eff = eff, key = { pri, eff.hideFromSideBar and 1 or 0,
				eff.fromItem and 1 or 0, skillId:sub(-6) == "Player" and 0 or 1, skillId } })
		end
	end
	if #skillMatches > 0 then
		table.sort(skillMatches, function(a, b) return lessKey(a.key, b.key) end)
		return { name = skillMatches[1].eff.name, grantedEffectId = skillMatches[1].id, Tier = 0, tags = {} }, skillMatches[1].eff
	end
	U.fail("Unknown skill or gem '%s'", tostring(query))
end

local function sortedTruthyKeys(tbl)
	local out = {}
	for k, v in pairs(tbl or {}) do if v then table.insert(out, k) end end
	table.sort(out)
	return out
end

function M.skill_inspect(args)
	local data = U.build().data
	local gem, effect = resolveSkill(data, args.skill)
	local statSets, qualityStats, anyEmpty = {}, {}, false
	for index, ss in ipairs(effect.statSets or {}) do
		local flags, constStats, stats = sortedTruthyKeys(ss.baseFlags), {}, {}
		local emptyBaseFlags = #flags == 0
		if not effect.support and emptyBaseFlags then anyEmpty = true end
		for _, pair in ipairs(ss.constantStats or {}) do table.insert(constStats, { stat = pair[1], value = pair[2] }) end
		for _, name in ipairs(ss.stats or {}) do table.insert(stats, name) end
		table.insert(statSets, { index = index, label = ss.label or effect.name, baseFlags = flags,
			emptyBaseFlags = emptyBaseFlags, constantStats = constStats, stats = stats })
	end
	for _, pair in ipairs(effect.qualityStats or {}) do
		table.insert(qualityStats, { stat = pair[1], value = pair[2], at20 = U.round(pair[2] * 20, 4) })
	end
	local family = gem.gemFamily or (type(effect.gemFamily) == "table" and effect.gemFamily[1]) or U.null
	return {
		name = gem.name or effect.name, variantId = gem.variantId or U.null, gemId = gem.id or U.null,
		grantedEffectId = effect.id or gem.grantedEffectId or U.null, tier = gem.Tier or 0,
		support = not not effect.support, isLineage = effect.isLineage == true, gemFamily = family,
		weaponRequirements = gem.weaponRequirements or U.null,
		description = effect.description and U.clean(effect.description) or U.null,
		tags = sortedTruthyKeys(gem.tags), skillTypes = collectSkillTypes(effect.skillTypes, false),
		requireSkillTypes = collectSkillTypes(effect.requireSkillTypes, true),
		addSkillTypes = collectSkillTypes(effect.addSkillTypes, true),
		statSets = statSets, qualityStats = qualityStats,
		levelCurve = args.includeLevelCurve == false and {} or buildLevelCurve(data, gem, effect, args.gemLevel),
		blindSpots = { emptyBaseFlags = anyEmpty, unmappedSkillStats = unmappedStatsForEffect(effect), multiStatSet = #statSets > 1 },
	}
end

local function isUnparsedLine(rawLine)
	local line = U.clean(rawLine)
	if not line or line == "" or (itemLib.isZeroValueLine and itemLib.isZeroValueLine(line)) then return nil end
	local mods, extra = modLib.parseMod(line)
	return (mods == nil or extra ~= nil) and line or nil
end

function M.audit_blind_spots()
	local build = U.build()
	local spec, tab, seenSkills, nodeIds = build.spec, build.itemsTab, {}, {}
	local out = { unmappedPassives = {}, unmappedItemMods = {}, emptyBaseFlagSkills = {}, unmappedSkillStats = {}, multiStatSetSkills = {} }
	for id in pairs(spec.allocNodes or {}) do table.insert(nodeIds, id) end
	table.sort(nodeIds)
	for _, id in ipairs(nodeIds) do
		local selected, lines = (spec.hashOverrides and spec.hashOverrides[id]) or spec.allocNodes[id], {}
		for i, rawLine in ipairs(selected.sd or {}) do
			local cached = selected.mods and selected.mods[i]
			if not (cached and (cached.combined or (cached.list and not cached.extra))) then
				local bad = isUnparsedLine(rawLine)
				if bad then table.insert(lines, bad) end
			end
		end
		if #lines > 0 then table.insert(out.unmappedPassives, { id = id, name = selected.dn or "", lines = lines }) end
	end
	for _, slot in ipairs(tab.orderedSlots or {}) do
		local item = not slot.inactive and tab.items[slot.selItemId]
		if item then
			local lines = {}
			for _, kind in ipairs({ "enchant", "rune", "implicit", "explicit", "buff" }) do
				for _, mod in ipairs(item[kind .. "ModLines"] or {}) do
					local trig = item.base and item.base.charm and kind == "implicit" and mod.line == item.base.implicit
					if not trig and item:CheckModLineVariant(mod) and (mod.extra ~= nil or not mod.modList or #mod.modList == 0) then
						local bad = isUnparsedLine(itemLib.applyRange(mod.line:gsub("\n", " "), mod.range or 0.5, mod.valueScalar, mod.corruptedRange))
						if bad then table.insert(lines, bad) end
					end
				end
			end
			if #lines > 0 then table.insert(out.unmappedItemMods, { slot = slot.slotName, item = item.name, lines = lines }) end
		end
	end
	for _, group in ipairs(build.skillsTab.socketGroupList or {}) do
		for _, gemInst in ipairs(group.enabled and group.gemList or {}) do
			local eff = gemInst.enabled and (gemInst.grantedEffect or (gemInst.gemData and gemInst.gemData.grantedEffect))
			local key = eff and (eff.id or eff.name)
			if eff and key and not seenSkills[key] then
				seenSkills[key] = true
				local name = (gemInst.gemData and gemInst.gemData.name) or gemInst.nameSpec or eff.name
				if not eff.support then
					local labels = {}
					for _, ss in ipairs(eff.statSets or {}) do
						table.insert(labels, ss.label or name)
						if not next(ss.baseFlags or {}) then table.insert(out.emptyBaseFlagSkills, { skill = name, statSetLabel = ss.label or name }) end
					end
					if #labels > 1 then table.insert(out.multiStatSetSkills, { skill = name, labels = labels }) end
				end
				local unmapped = unmappedStatsForEffect(eff)
				if #unmapped > 0 then table.insert(out.unmappedSkillStats, { skill = name, stats = unmapped }) end
			end
		end
	end
	return out
end

POBMCP.skillInspectHelpers = { targetLevelCap = targetLevelCap, buildLevelCurve = buildLevelCurve }
POBMCP.auditBlindSpots = M.audit_blind_spots
return M
