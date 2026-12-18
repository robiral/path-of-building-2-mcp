local U = POBMCP.util
local H = {}

local COMMON_ROLES = {
	{ "stance_enabler", { "ready stance", "readied stance", "blood stance", "sand stance", "change stance", "ready_stance", "blood_stance", "sand_stance", "readied" } },
	{ "parry_enabler", { "parry", "parried" } },
	{ "warcry_enabler", { "warcry", "warcries", "exert" } },
	{ "curse_mark_enabler", { "curse", "%f[%a]mark%f[%A]", "marked", "marks" } },
	{ "companion_enabler", { "companion", "loyalty", "squire" } },
}
local SUPPORT_ROLES = {
	{ "pin_enabler", { "%f[%a]pin%f[%A]", "%f[%a]pinned", "%f[%a]pinning", "support_pin" } },
	{ "charge_enabler", { "frenzy charge", "power charge", "endurance charge", "additional charge", "generates_charge", "charge_profusion", "perpetual_charge" } },
	{ "armour_break_enabler", { "break armour", "broken armour", "armour break", "armour_break", "splinter" } },
	{ "bleed_enabler", { "bleed", "aggravat", "haemo" } },
	{ "detonator_enabler", { "detonat", "explod", "explosi", "implosion", "rupture", "haemocrystals" } },
	{ "remnant_enabler", { "remnant" } },
}
local ACTIVE_ROLES = {
	{ "charge_enabler", { "frenzy charge", "power charge", "endurance charge", "combat frenzy", "profane ritual" } },
	{ "ailment_enabler", { "%f[%a]pin%f[%A]", "bleed", "break armour", "broken armour", "wither", "exposure", "electrocute", "impale", "shock", "freeze", "ignite", "poison" } },
}
local TYPE_ROLES = {
	{ "GeneratesCharges", "charge_enabler" }, { "Warcry", "warcry_enabler" },
	{ "AppliesCurse", "curse_mark_enabler" }, { "Mark", "curse_mark_enabler" },
	{ "CreatesCompanion", "companion_enabler" }, { "EntersReadiedStance", "stance_enabler" },
	{ "ReadiedStance", "stance_enabler" },
}
local TAG_ROLES = {
	curse = "curse_mark_enabler", mark = "curse_mark_enabler", warcry = "warcry_enabler",
	companion = "companion_enabler", active_blocking = "parry_enabler",
	aura = "aura_enabler", banner = "aura_enabler", herald = "aura_enabler",
}

local function checkInt(v, lo, hi, msg)
	if type(v) ~= "number" or v % 1 ~= 0 or v < lo or (hi and v > hi) then U.fail(msg) end
end
function H.isLineage(gem) return gem ~= nil and gem.grantedEffect ~= nil and gem.grantedEffect.isLineage == true end

function H.weaponSetsOf(group, build)
	local count, sets = build and build.itemsTab and build.itemsTab:GetWeaponSetCount() or 2, {}
	for _, limit in ipairs({ count, 3 }) do
		for set = 1, limit do if group["set" .. set] ~= false then table.insert(sets, set) end end
		if #sets > 0 then break end
	end
	return sets
end

function H.applyGroupOptions(group, spec, activeInst, limit)
	activeInst = activeInst or group.gemList[1]
	if spec.gemLevel ~= nil then
		checkInt(spec.gemLevel, 1, nil, "gemLevel must be a positive integer")
		local gem = activeInst.gemData or U.build().data.gems[activeInst.gemId]
		local levels, minL, maxL = gem and gem.grantedEffect and gem.grantedEffect.levels or {}, nil, nil
		for k in pairs(levels) do
			if type(k) == "number" then minL, maxL = minL and math.min(minL, k) or k, maxL and math.max(maxL, k) or k end
		end
		local clamped = minL and math.max(minL, math.min(maxL, spec.gemLevel)) or spec.gemLevel
		while clamped > (minL or 1) and levels[clamped] == nil do clamped = clamped - 1 end
		local req = levels[clamped] and levels[clamped].levelRequirement or 0
		if limit and req > limit.level then U.fail("%s level %d requires character level %d", gem and gem.name or "Gem", clamped, req) end
		activeInst.level = clamped
	end
	if spec.quality ~= nil then
		checkInt(spec.quality, 0, 23, "quality must be an integer from 0 to 23")
		activeInst.quality = spec.quality
	end
	if spec.weaponSets ~= nil then
		if type(spec.weaponSets) ~= "table" or #spec.weaponSets == 0 then U.fail("weaponSets must be a non-empty list of 1..3") end
		for k in pairs(spec.weaponSets) do checkInt(k, 1, #spec.weaponSets, "weaponSets must be an integer array") end
		group.set1, group.set2, group.set3 = false, false, false
		for _, set in ipairs(spec.weaponSets) do checkInt(set, 1, 3, "weaponSets entries must be 1, 2 or 3"); group["set" .. set] = true end
	end
	if spec.label ~= nil then
		if type(spec.label) ~= "string" then U.fail("label must be a string") end
		if spec.label ~= "" then group.label = spec.label end
	end
end

local function collectCorpus(name, tags, effect)
	local parts = { name or "", effect and effect.description or "" }
	for tag, enabled in pairs(tags or {}) do if enabled then table.insert(parts, tag) end end
	for _, set in ipairs(effect and effect.statSets or {}) do
		for _, row in ipairs(set.constantStats or {}) do table.insert(parts, tostring(row[1] or "")) end
		for _, stat in ipairs(set.stats or {}) do table.insert(parts, tostring(stat or "")) end
	end
	return U.lower(table.concat(parts, " "))
end

local function matchRoles(corpus, rules, roleSet)
	for _, entry in ipairs(rules) do
		for _, pat in ipairs(entry[2]) do if corpus:find(pat) then roleSet[entry[1]] = true break end end
	end
end
function H.enrichDescription(result, group, first)
	result.quality, result.weaponSets = first.quality or 0, H.weaponSetsOf(group, U.build())
	if group.label and group.label ~= "" then result.label = group.label end
end

function H.classifySupport(gem)
	local effect = gem.grantedEffect or {}
	local lvl1, tags, roleSet = effect.levels and effect.levels[1] or {}, {}, {}
	for _, tag in ipairs(U.sortedKeys(gem.tags or {})) do if gem.tags[tag] then table.insert(tags, tag) end end
	local spiritFlat = lvl1.spiritReservationFlat or effect.spiritReservationFlat or 0
	local resMult = lvl1.reservationMultiplier or effect.reservationMultiplier or 0
	local corpus = collectCorpus(gem.name, gem.tags, effect)
	matchRoles(corpus, COMMON_ROLES, roleSet)
	matchRoles(corpus, SUPPORT_ROLES, roleSet)
	for _, st in ipairs(effect.requireSkillTypes or {}) do
		for _, pair in ipairs(TYPE_ROLES) do if SkillType[pair[1]] and st == SkillType[pair[1]] then roleSet[pair[2]] = true end end
	end
	if spiritFlat > 0 or resMult ~= 0 or corpus:find("persistent buff") then roleSet.spirit_aura_support = true end
	return { tags = tags, spiritReservationFlat = spiritFlat, reservationMultiplier = resMult,
		isLineage = H.isLineage(gem), enablerRoles = U.sortedKeys(roleSet) }
end

function H.supportRow(gem, role)
	local info = H.classifySupport(gem)
	if role and role ~= "" then
		local wanted, found = U.lower(role), false
		for _, r in ipairs(info.enablerRoles) do if U.lower(r) == wanted then found = true break end end
		if not found then return nil end
	end
	return { name = gem.name, variantId = gem.variantId, tier = gem.Tier, family = gem.gemFamily,
		description = gem.grantedEffect.description, tags = info.tags,
		spiritReservationFlat = info.spiritReservationFlat, reservationMultiplier = info.reservationMultiplier,
		isLineage = info.isLineage, enablerRoles = info.enablerRoles }
end

local function groupActiveGem(group)
	for _, gem in ipairs(group and group.gemList or {}) do
		local effect = gem.gemData and gem.gemData.grantedEffect or gem.grantedEffect
		if gem.enabled ~= false and not (effect and effect.support) then return gem, effect end
	end
	local first = group and group.gemList and group.gemList[1]
	return first, first and (first.gemData and first.gemData.grantedEffect or first.grantedEffect)
end

function H.enablerSummary(build)
	local rows = {}
	for index, group in ipairs(build.skillsTab.socketGroupList) do
		if index ~= build.mainSocketGroup and group.enabled and group.gemList and #group.gemList > 0 then
			local active, effect = groupActiveGem(group)
			local skillName = active and (active.nameSpec or (active.gemData and active.gemData.name) or (effect and effect.name))
			if skillName and skillName ~= "" then
				local tags, types = active.gemData and active.gemData.tags or {}, effect and effect.skillTypes or {}
				local roleSet, supports, corpus = {}, {}, collectCorpus(skillName, tags, effect)
				matchRoles(corpus, COMMON_ROLES, roleSet)
				matchRoles(corpus, ACTIVE_ROLES, roleSet)
				for _, pair in ipairs(TYPE_ROLES) do if SkillType[pair[1]] and types[SkillType[pair[1]]] then roleSet[pair[2]] = true end end
				for tag, role in pairs(TAG_ROLES) do if tags[tag] then roleSet[role] = true end end
				if (tags.buff and tags.persistent) or types[SkillType.HasReservation] then roleSet.aura_enabler = true end
				for _, gem in ipairs(group.gemList) do
					local gEffect = gem.gemData and gem.gemData.grantedEffect or gem.grantedEffect
					if gem.enabled ~= false and gEffect and gEffect.support then
						table.insert(supports, gem.nameSpec or (gem.gemData and gem.gemData.name) or gEffect.name)
						for _, role in ipairs(gem.gemData and H.classifySupport(gem.gemData).enablerRoles or {}) do roleSet[role] = true end
					end
				end
				local roles = U.sortedKeys(roleSet)
				if #roles > 0 then
					table.insert(rows, { index = index, skill = skillName, label = group.label ~= "" and group.label or nil,
						roles = roles, supports = supports, weaponSets = H.weaponSetsOf(group, build) })
				end
			end
		end
	end
	return rows
end

local function upsertSecondary(list, mainIndex, group)
	local label = group.label and group.label ~= "" and group.label or nil
	local active = groupActiveGem(group)
	local nameLow = active and active.nameSpec and U.lower(active.nameSpec) or nil
	for _, byLabel in ipairs({ true, false }) do
		if byLabel and label or not byLabel and nameLow then
			for i, ex in ipairs(list) do
				local exAct = not byLabel and groupActiveGem(ex) or nil
				if i ~= mainIndex and not ex.source and (byLabel and ex.label == label
					or exAct and exAct.nameSpec and U.lower(exAct.nameSpec) == nameLow) then list[i] = group; return end
			end
		end
	end
	table.insert(list, group)
end

function H.mergeGroups(list, mainIndex, mainGroup, specs, addGroups, preserveSecondary, prepareFn)
	local pSpecs, pAdd, touched = {}, {}, {}
	for _, spec in ipairs(specs or {}) do table.insert(pSpecs, prepareFn(spec)) end
	for _, spec in ipairs(addGroups or {}) do table.insert(pAdd, prepareFn(spec)) end
	local function addUpsert(items, idx)
		for _, grp in ipairs(items) do upsertSecondary(list, idx, grp); table.insert(touched, grp) end
	end
	if not mainGroup then addUpsert(pAdd, mainIndex); return touched, mainIndex end
	table.insert(touched, mainGroup)
	if preserveSecondary then
		local target = mainIndex
		if list[target] and not list[target].source then list[target] = mainGroup else target = 1; table.insert(list, 1, mainGroup) end
		addUpsert(pSpecs, target); addUpsert(pAdd, target)
		return touched, target
	end
	local hasSpecs = specs ~= nil
	local index = not hasSpecs and list[mainIndex] and not list[mainIndex].source and mainIndex or 1
	for i = #list, 1, -1 do if not list[i].source and (hasSpecs or i == mainIndex) then table.remove(list, i) end end
	table.insert(list, index, mainGroup)
	for i, grp in ipairs(pSpecs) do table.insert(list, index + i, grp); table.insert(touched, grp) end
	addUpsert(pAdd, index)
	return touched, index
end

return H
