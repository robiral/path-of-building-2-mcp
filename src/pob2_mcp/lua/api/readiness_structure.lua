--- Structural readings and finish-gate blockers for passive points, equipment slots, requirements and Spirit.
local U = POBMCP.util
local V = dofile(POBMCP_API_DIR .. "/path_value.lua")
local Q = dofile(POBMCP_API_DIR .. "/quest_points.lua")
local M = {}
local ATTRS = { "Str", "Dex", "Int" }
local SKIP_SLOTS = { "^Charm", "^Flask", "^Arm", "^Leg", "^Prospero" }

local function playerGroup(build, set)
	for index, group in ipairs(build.skillsTab.socketGroupList) do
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

local function passivePoints(blockers, build, counts, emit)
	local levelPoints = math.max(0, build.characterLevel - 1)
	local questPoints = Q.points(build, nil, build.characterLevel)
	local extraPoints = U.output().ExtraPoints or 0
	local available = levelPoints + questPoints + extraPoints
	local used = counts.effective
	local unspent = available - used
	local ascAvailable = POBMCP.ascendancyCap(build, build.characterLevel)
	local ascUsed = counts.ascendancy
	local ascUnspent = ascAvailable - ascUsed
	if unspent > 0 or ascUnspent > 0 then
		local parts = {}
		if unspent > 0 then
			parts[#parts + 1] = string.format("%d of %d normal passive points used (%d unspent: %d level, %d quest)",
				used, available, unspent, levelPoints, questPoints)
		end
		if ascUnspent > 0 then
			parts[#parts + 1] = string.format("%d of %d ascendancy points used (%d unspent)",
				ascUsed, ascAvailable, ascUnspent)
		end
		emit(blockers, "unspent_passive_points", "high", "passive tree", table.concat(parts, "; ") .. ".",
			{ used = used, available = available, unspent = math.max(0, unspent),
				levelPoints = levelPoints, questPoints = questPoints, extraPoints = extraPoints,
				ascendancyUsed = ascUsed, ascendancyAvailable = ascAvailable,
				ascendancyUnspent = math.max(0, ascUnspent) }, "assemble_build")
	end
end

local function weaponSetPoints(blockers, build, counts, emit)
	local setCount = build.itemsTab:GetWeaponSetCount()
	for set = 1, setCount do
		if playerGroup(build, set) then
			local mine = counts.modes[set] or 0
			local other, otherCount = nil, mine
			for candidate = 1, setCount do
				local count = counts.modes[candidate] or 0
				if candidate ~= set and count > otherCount then other, otherCount = candidate, count end
			end
			if other then
				emit(blockers, "unspent_weapon_set_points", "medium", "Weapon set " .. set, string.format(
					"Weapon set %d has %d weapon-set passive points allocated while weapon set %d has %d.",
					set, mine, other, otherCount),
					{ set = set, count = mine, otherSet = other, otherCount = otherCount }, "assemble_build")
			end
		end
	end
end

local function skippedSlot(name)
	for _, pattern in ipairs(SKIP_SLOTS) do
		if name:find(pattern) then return true end
	end
	return false
end

local function offhandAllowed(tab, slot)
	local w1Name = weaponSetSlotName("Weapon 1", slot.weaponSet)
	local sel = tab.activeItemSet and tab.activeItemSet[w1Name]
	local w1 = sel and tab.items[sel.selItemId or 0]
	local base = w1 and w1.base
	if not base or not base.tags or not base.tags.twohand then return true end
	local modDB = U.env().modDB
	if base.type == "Bow" then return true end
	if base.type == "Talisman" and modDB and modDB:Flag(nil, "LordOfTheWilds") then return true end
	if base.type == "Staff" and modDB and modDB:Flag(nil, "InstrumentsOfPower") then return true end
	if (base.tags.axe or base.tags.mace or base.tags.sword) and modDB and modDB:Flag(nil, "GiantsBlood") then
		return true
	end
	return false
end

local function emptySlots(blockers, build, emit)
	local tab = build.itemsTab
	for _, slot in ipairs(tab.orderedSlots) do
		if not slot.nodeId and not slot.parentSlot and not slot.inactive and slot.shown()
			and not skippedSlot(slot.slotName) and (slot.selItemId or 0) == 0 then
			if baseWeaponSlotName(slot.slotName) ~= "Weapon 2" or offhandAllowed(tab, slot) then
				emit(blockers, "empty_equipment_slot", "high", slot.slotName,
					string.format("Equipment slot %s is empty.", slot.slotName),
					{ slot = slot.slotName }, "assemble_build")
			end
		end
	end
end

local function requirements(blockers, emit)
	local output = U.output()
	for _, attr in ipairs(ATTRS) do
		local actual = output[attr] or 0
		local required = output["Req" .. attr] or 0
		if required > actual then
			emit(blockers, "unmet_requirement", "high", attr,
				string.format("%s requirement unmet: %d required, %d available.", attr, required, actual),
				{ attribute = attr, required = required, actual = actual }, "assemble_build")
		end
	end
end

local function negativeSpirit(blockers, emit)
	local spirit = M.spirit()
	if spirit.minimum ~= nil and spirit.minimum < 0 then
		local parts = {}
		for _, row in ipairs(spirit.perSet) do
			parts[#parts + 1] = string.format("set %d: %d", row.set, row.unreserved)
		end
		emit(blockers, "negative_spirit", "high", "spirit",
			string.format("Unreserved Spirit is below zero (minimum %d; %s).", spirit.minimum, table.concat(parts, ", ")),
			spirit, "assemble_build")
	end
end

--- Appends structural blockers for unspent points, empty equipment slots, unmet attributes and negative Spirit.
function M.emit(blockers, build, emit)
	local counts = V.counts(build.spec)
	passivePoints(blockers, build, counts, emit)
	weaponSetPoints(blockers, build, counts, emit)
	emptySlots(blockers, build, emit)
	requirements(blockers, emit)
	negativeSpirit(blockers, emit)
end

POBMCP.readinessStructure = M
return M
