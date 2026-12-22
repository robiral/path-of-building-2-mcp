local U = POBMCP.util
local M = {}

local function validName(name)
	return type(name) == "string" and name ~= "" and not name:find("[{}%c]")
		and not name:find("^%s") and not name:find("%s$")
end

local function indexSets(build)
	local entries = {}
	local function collect(sets, key)
		for id, set in pairs(sets) do
			local name = set.title or "Default"
			local entry = entries[name] or { name = name }
			if entry[key] then
				entry.ambiguous = true
			end
			entry[key] = id
			entries[name] = entry
		end
	end
	collect(build.treeTab.specList, "specId")
	collect(build.itemsTab.itemSets, "itemSetId")
	collect(build.skillsTab.skillSets, "skillSetId")
	collect(build.configTab.configSets, "configSetId")
	return entries
end

local function complete(entry)
	return entry and validName(entry.name) and not entry.ambiguous
		and entry.specId and entry.itemSetId and entry.skillSetId and entry.configSetId
end

function M.loadout_list()
	local build = U.build()
	local entries = indexSets(build)
	local result = {
		loadouts = {},
		sharedLevel = build.characterLevel,
		activeWeaponSet = build.itemsTab.activeItemSet.weaponSet,
	}
	for _, name in ipairs(U.sortedKeys(entries)) do
		local entry = entries[name]
		if complete(entry) then
			entry.resistancePenalty = build.configTab.configSets[entry.configSetId].input.resistancePenalty
			table.insert(result.loadouts, entry)
			if entry.specId == build.treeTab.activeSpec and entry.itemSetId == build.itemsTab.activeItemSetId
				and entry.skillSetId == build.skillsTab.activeSkillSetId and entry.configSetId == build.configTab.activeConfigSetId then
				result.active = name
			end
		end
	end
	return result
end

function M.loadout_create(args)
	local build = U.build()
	local name = args.name
	if not validName(name) or indexSets(build)[name] then
		U.fail("Use a new nonempty loadout name without braces, control characters or surrounding spaces.")
	end
	if build.spec.treeVersion ~= latestTreeVersion then
		U.fail("Convert the active tree to the latest version in PoB before copying.")
	end
	local penalty = args.resistancePenalty
	if penalty and (type(penalty) ~= "number" or penalty > 0 or penalty < -60 or penalty % 10 ~= 0) then
		U.fail("Use a resistance penalty from -60 to 0 in steps of 10.")
	end
	return U.mutate("create loadout", function()
		local tree = build.treeTab:CopyTree(build.treeTab.activeSpec, name)
		local items = build.itemsTab:CopyItemSet(build.itemsTab.activeItemSetId, name)
		local skills = build.skillsTab:CopySkillSet(build.skillsTab.activeSkillSetId, name)
		local config = build.configTab:CopyConfigSet(build.configTab.activeConfigSetId, name)
		if penalty then
			config.input.resistancePenalty = penalty
		end
		build:SetActiveLoadout({
			specId = tree.id, itemSetId = items.id,
			skillSetId = skills.id, configSetId = config.id,
		})
		build.modFlag = true
		return M.loadout_list()
	end)
end

local function selectLoadout(build, entry)
	-- WHY: PoB populates incoming slots while mainEnv still describes the outgoing tree.
	local tab = build.itemsTab
	local incoming = tab.itemSets[entry.itemSetId]
	local offhands = {}
	for name in pairs(tab.slots) do
		if baseWeaponSlotName(name) == "Weapon 2" then
			local id = incoming[name].selItemId
			if tab.items[id] then offhands[name] = id end
		end
	end
	build:SetActiveLoadout(entry)
	local recalculated = false
	for name, id in pairs(offhands) do
		local slot = tab.slots[name]
		if slot.selItemId == 0 then
			if not recalculated then
				U.recalc()
				recalculated = true
			end
			if tab:IsItemValidForSlot(tab.items[id], name, incoming) then
				slot:SetSelItemId(id)
				slot:Populate()
			end
		end
	end
end

local function validWeaponSet(build, set)
	local limit = build.itemsTab:GetWeaponSetCount()
	if type(set) ~= "number" or set ~= math.floor(set) or set < 1 or set > limit then
		U.fail("Invalid weaponSet '%s'. Expected integer between 1 and %d.", tostring(set), limit)
	end
	return set
end

local function applyWeaponSet(build, set)
	local tab = build.itemsTab
	if tab.activeItemSet.weaponSet ~= set then
		tab.activeItemSet.weaponSet = set
		tab:PopulateSlots()
	end
end

function M.loadout_select(args)
	local build = U.build()
	local entry = indexSets(build)[args.name]
	if not complete(entry) then
		U.fail("Unknown, incomplete or ambiguous loadout. Use list_loadouts for exact names.")
	end
	local weaponSet = args.weaponSet ~= nil and validWeaponSet(build, args.weaponSet) or nil
	return U.mutate("select loadout", function()
		selectLoadout(build, entry)
		if weaponSet then
			applyWeaponSet(build, weaponSet)
		end
		U.recalc()
		return M.loadout_list()
	end)
end

function M.loadout_weapon_set(args)
	local build = U.build()
	local weaponSet = validWeaponSet(build, args.weaponSet)
	return U.mutate("select weapon set", function()
		applyWeaponSet(build, weaponSet)
		U.recalc()
		return M.loadout_list()
	end)
end

return M
