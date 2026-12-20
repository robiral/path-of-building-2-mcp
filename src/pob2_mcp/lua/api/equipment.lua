local U = POBMCP.util
local weaponProfiles = dofile(POBMCP_API_DIR .. "/weapon_profiles.lua")
POBMCP.weaponProfiles = weaponProfiles
local attributeBudget = POBMCP.attributeBudget or dofile(POBMCP_API_DIR .. "/attribute_budget.lua")
POBMCP.attributeBudget = attributeBudget
local M = {}
local slots = { "Weapon 1", "Weapon 2", "Helmet", "Body Armour", "Gloves", "Boots", "Amulet", "Ring 1", "Ring 2", "Belt" }
local resistances = { "FireResistance", "ColdResistance", "LightningResistance" }

local function context(args)
	local build = U.build()
	local level = args.level or build.characterLevel
	if level < 1 or level > build.characterLevel or level % 1 ~= 0 then U.fail("Equipment level must be between 1 and character level.") end
	local stage = args.stage or 7
	if stage < 1 or stage > 10 or stage % 1 ~= 0 then U.fail("Equipment stage must be 1 to 10.") end
	local itemLevel = args.itemLevel or level
	if type(itemLevel) ~= "number" or itemLevel < 1 or itemLevel > 100 or itemLevel % 1 ~= 0 then U.fail("Equipment itemLevel must be between 1 and 100.") end
	return { tab = build.itemsTab, level = level, itemLevel = itemLevel, stage = stage, data = build.data }
end

local function usable(slot)
	if not slot then return false end
	if slot.nodeId then return U.build().spec.allocNodes[slot.nodeId] ~= nil end
	return not slot.inactive and slot.shown()
end

local function active(ctx, name)
	local slot = ctx.tab.slots[name]
	if not usable(slot) then U.fail("Unknown or inactive equipment slot '%s'", tostring(name)) end
	return slot
end

local function editableSlot(tab, name)
	local slot = tab.slots[name]
	if usable(slot) then return slot end
	if slot and not slot.nodeId and not slot.parentSlot and not slot.inactive
		and slot.weaponSet ~= nil and slot.weaponSet <= tab:GetWeaponSetCount() then
		return slot
	end
	U.fail("Unknown or inactive equipment slot '%s'", tostring(name))
end

local function meets(req, level)
	local stats = U.output()
	return (req.level or 0) <= level and (req.strMod or req.str or 0) <= stats.Str
		and (req.dexMod or req.dex or 0) <= stats.Dex and (req.intMod or req.int or 0) <= stats.Int
end

local function eligible(ctx, item)
	if not item.base or (item.base.req.level or 0) > ctx.level or not meets(item.requirements, ctx.level) then
		return false
	end
	if item.classRestriction and item.classRestriction ~= U.build().spec.curClassName then
		return false
	end
	for _, kind in ipairs({ "enchant", "rune", "implicit", "explicit", "buff" }) do
		for _, mod in ipairs(item[kind .. "ModLines"] or {}) do
			local trigger = item.base.charm and kind == "implicit" and mod.line == item.base.implicit
			if mod.extra and not trigger and item:CheckModLineVariant(mod) then
				return false
			end
		end
	end
	return true
end

local function describe(name, item, source)
	local mods, seeds = {}, {}
	if source == "hypothetical" then
		for _, list in ipairs({ item.prefixes, item.suffixes }) do
			for _, entry in ipairs(list) do
				if entry.modId ~= "None" then table.insert(seeds, { id = entry.modId, roll = entry.range }) end
			end
		end
	end
	for _, mod in ipairs(item.explicitModLines) do
		if item:CheckModLineVariant(mod) then table.insert(mods, mod.line) end
	end
	return {
		slot = name, base = item.baseName, type = item.type, name = item.name, rarity = item.rarity,
		baseId = item.base.id, seedAffixes = source == "hypothetical" and seeds or nil,
		raw = item.raw, source = source, affixes = mods, requirements = item.requirements,
	}
end

function M.equipment_slots()
	local tab = U.build().itemsTab
	local rows, swapRows, maxSet = {}, {}, tab:GetWeaponSetCount()
	for _, slot in ipairs(tab.orderedSlots) do
		local item = tab.items[slot.selItemId]
		if usable(slot) then
			table.insert(rows, { slot = slot.slotName, itemId = slot.selItemId,
				item = item and describe(slot.slotName, item, "equipped") or U.null })
		elseif slot.weaponSet and not slot.parentSlot and not slot.inactive and slot.weaponSet <= maxSet then
			table.insert(swapRows, { slot = slot.slotName, weaponSet = slot.weaponSet, itemId = slot.selItemId,
				item = item and describe(slot.slotName, item, "equipped") or U.null })
		end
	end
	return { weaponSet = tab.activeItemSet.weaponSet, weaponSetCount = maxSet, slots = rows, swapSlots = swapRows }
end

local function baseItem(base, level, rarity)
	local lines = { "Rarity: " .. (rarity or "NORMAL") .. (rarity == "RARE" and "\nPlanned Gear" or ""), base.name,
		"Base Type Id: " .. base.id, "Item Level: " .. level, "Quality: 0" }
	if rarity then table.insert(lines, "Crafted: true") end
	table.insert(lines, "Implicits: " .. #base.implicitLines)
	for _, line in ipairs(base.implicitLines) do
		table.insert(lines, itemLib.applyRange(line, line:find("Grants Skill") and 0 or 0.5))
	end
	return new("Item"):Item(table.concat(lines, "\n"))
end

local function targets(item, groups, cap, count)
	local best = {}
	local pool = POBMCP.pools.list({ base = item.base.id, item_level = cap, rarity = item.rarity:lower() })
	for _, row in ipairs(pool.mods) do
		best[row.group] = best[row.group] or row.id
	end
	local used = { Prefix = 0, Suffix = 0 }
	for _, group in ipairs(groups) do
		local id = best[group]
		if id and count > 0 then
			best[group] = nil
			local kind = item.affixes[id].type
			local list = kind == "Prefix" and item.prefixes or item.suffixes
			if used[kind] < (list.limit or item.affixLimit / 2) then
				used[kind] = used[kind] + 1
				list[used[kind]] = { modId = id, range = 0.5 }
				count = count - 1
			end
		end
	end
	item:Craft()
end

local function craft(ctx, base, index)
	local item = baseItem(base, ctx.itemLevel, "RARE")
	local groups
	if base.type == "Sceptre" then
		groups = { "LocalIncreasedSpiritPercent", "LocalIncreasedSpiritAndMana",
			"GlobalIncreaseMinionSpellSkillGemLevelWeapon", "AlliesInPresenceAllDamage",
			"AlliesInPresenceIncreasedAttackSpeed", "AlliesInPresenceIncreasedCastSpeed",
			"MinionLife", "ManaRegeneration" }
	elseif index == 1 or base.weapon then
		groups = { "WandMoreSpellDamage", "StaffMoreSpellDamage", "LocalPhysicalDamagePercent",
			"LocalPhysicalDamage", "IncreasedCastSpeed", "LocalIncreasedAttackSpeed", "ManaRegeneration",
			"LocalLightningDamage", "GlobalIncreaseTrapSkillGemLevelWeapon", "StaffMoreSpellDamageManaHybrid" }
	elseif base.type == "Quiver" then
		groups = { "PhysicalDamage", "IncreasedAttackSpeed", "LightningDamage", "Dexterity", "ColdDamage" }
	else
		local primaryAttr = (index == 9 and ctx.secondaryAttr) or ctx.attribute
		local fallbackAttr = (index == 9 and ctx.attribute) or ctx.secondaryAttr
		groups = { "IncreasedLife", resistances[index % 3 + 1], resistances[(index + 1) % 3 + 1],
			"FocusMoreSpellDamage", "MovementVelocity", index >= 7 and primaryAttr or "IncreasedMana",
			index >= 7 and (fallbackAttr or "IncreasedMana") or "IncreasedMana", "IncreasedMana", "LocalEnergyShield" }
	end
	targets(item, groups, math.max(1, math.floor(ctx.itemLevel * 0.65)), ctx.stage >= 4 and 4 or 3)
	return item
end

local function profile(ctx, skill)
	local specData = U.build().spec
	local spec = weaponProfiles.resolve(ctx.data, skill, specData.curClassName, specData.curAscendClassName)
	ctx.attribute = spec.attr
	ctx.secondaryAttr = spec.secondaryAttr
	ctx.defences = spec.defences
	return spec
end

local function available(base, level)
	return not base.hidden and not base.id:find("Demigod") and base.name ~= "Golden Plate"
		and not base.tags.not_for_sale and not base.tags.runeforged
		and not base.variantList and meets(base.req, level)
end

local function matchesKind(base, kind)
	if kind == "Quarterstaff" then return base.tags.warstaff == true end
	if kind == "Staff" then return base.type == "Staff" and base.tags.staff == true end
	return base.type == kind
end

local function defScore(base, defences)
	if not base.armour or not defences or #defences == 0 then return 0 end
	local want, matched, present = {}, 0, 0
	for _, key in ipairs(defences) do want[key] = true end
	for _, key in ipairs({ "Armour", "Evasion", "EnergyShield" }) do
		if (base.armour[key] or 0) > 0 then
			present = present + 1
			if want[key] then matched = matched + 1 end
		end
	end
	if matched == #defences and present == #defences then return 8 end
	if matched > 0 then return 2 * matched / math.max(1, present) end
	return 0
end

local function choose(ctx, kind, index, tag, notTag, minReqLevel)
	local preferred = { Intelligence = "Lapis Amulet", Strength = "Amber Amulet", Dexterity = "Jade Amulet" }
	local favorite = not minReqLevel and ({ [7] = preferred[ctx.attribute], [8] = "Ruby Ring", [9] = "Sapphire Ring", [10] = "Rawhide Belt", [11] = "Topaz Ring" })[index] or nil
	local choices = {}
	for _, base in pairs(ctx.data.itemBases) do
		local reqLv = base.req.level or 1
		if matchesKind(base, kind) and (base.id:find("/Four") or base.type == "Talisman")
			and (not tag or base.tags[tag]) and (not notTag or not base.tags[notTag])
			and (not minReqLevel or reqLv > minReqLevel) and available(base, ctx.level) then
			local rank = (base.name == favorite and 1000 or reqLv) + defScore(base, ctx.defences)
			table.insert(choices, { base = base, rank = rank })
		end
	end
	table.sort(choices, function(a, b) return a.rank > b.rank or a.rank == b.rank and a.base.id < b.base.id end)
	for _, choice in ipairs(choices) do
		local item = craft(ctx, choice.base, index)
		if eligible(ctx, item) then return item end
	end
	if minReqLevel then return nil end
	U.fail("No usable %s base at level %d", kind, ctx.level)
end

local function add(ctx, pending, name, item)
	editableSlot(ctx.tab, name)
	if pending[name] then
		U.fail("Duplicate equipment slot '%s'", name)
	end
	if not eligible(ctx, item) or baseWeaponSlotName(name) ~= "Weapon 2" and not ctx.tab:IsItemValidForSlot(item, name) then
		U.fail("Invalid item, unsupported modifier or unmet requirements for '%s'", name)
	end
	pending[name] = item
end

local function validatePair(ctx, pending, auto)
	local tab = ctx.tab
	local set = tab.activeItemSet
	for ws = 1, tab:GetWeaponSetCount() do
		local main = weaponSetSlotName("Weapon 1", ws)
		local off = weaponSetSlotName("Weapon 2", ws)
		local other = pending[off] or tab.items[set[off] and set[off].selItemId or 0]
		if other and (pending[main] or pending[off]) then
			local view = setmetatable({ items = setmetatable({ [-1] = pending[main] }, { __index = tab.items }) }, { __index = tab })
			local selection = pending[main] and { [main] = { selItemId = -1 } } or set
			if not view:IsItemValidForSlot(other, off, selection) then
				if auto and not pending[off] then
					tab.slots[off]:SetSelItemId(0)
				else
					U.fail("Incompatible offhand for '%s'", main)
				end
			end
		end
	end
end

local function slotSpec(spec, index, name, ws)
	local slotName = index <= 2 and weaponSetSlotName(name, ws) or name
	if index == 1 then return slotName, spec.main, nil, nil end
	if index == 2 then return slotName, spec.off, spec.offTag, spec.offNotTag end
	return slotName, name:gsub(" %d$", ""), nil, nil
end

local function resetCore(tab, ws, restore)
	local saved, dirty = {}, false
	for i = 1, #slots + 1 do
		local name = slots[i] or "Ring 3"
		local s = tab.slots[i <= 2 and weaponSetSlotName(name, ws) or name]
		if s then
			if restore then
				if restore[s.slotName] ~= nil then s:SetSelItemId(restore[s.slotName]); dirty = true end
			elseif s.selItemId > 0 then
				saved[s.slotName], dirty = s.selItemId, true
				s:SetSelItemId(0)
			end
		end
	end
	if dirty then tab:PopulateSlots(); U.recalc() end
	return saved, dirty
end

function M.equipment_apply(args)
	local ctx = context(args)
	local maxSet = ctx.tab:GetWeaponSetCount()
	if args.weaponSet ~= nil and (type(args.weaponSet) ~= "number" or args.weaponSet % 1 ~= 0 or args.weaponSet < 1 or args.weaponSet > maxSet) then
		U.fail("Equipment weaponSet must be between 1 and %d.", maxSet)
	end
	local pending, result, saved, dirty = {}, { items = {}, warnings = {} }, nil, false
	if args.auto then
		if args.items and next(args.items) then U.fail("Choose automatic gear or explicit items.") end
		local spec, ws = profile(ctx, args.skill), args.weaponSet or ctx.tab.activeItemSet.weaponSet
		saved, dirty = resetCore(ctx.tab, ws)
		local ok, err = pcall(function()
			for index, name in ipairs(slots) do
				local slotName, kind, tag, notTag = slotSpec(spec, index, name, ws)
				if kind then add(ctx, pending, slotName, choose(ctx, kind, index, tag, notTag)) end
			end
			if usable(ctx.tab.slots["Ring 3"]) then
				add(ctx, pending, "Ring 3", choose(ctx, "Ring", 11))
			end
		end)
		if not ok then
			if dirty then resetCore(ctx.tab, ws, saved) end
			error(err, 0)
		end
		table.insert(result.warnings, "Hypothetical rare affixes on local bases. Drops, prices and acquisition are unverified.")
	else
		for _, entry in ipairs(args.items or {}) do
			add(ctx, pending, entry.slot, new("Item"):Item(entry.raw))
		end
	end
	if not next(pending) and args.weaponSet == nil then
		U.fail("Specify equipment items or auto.")
	end
	validatePair(ctx, pending, args.auto)
	if args.weaponSet ~= nil then
		ctx.tab.activeItemSet.weaponSet = args.weaponSet
	end
	for _, name in ipairs(U.sortedKeys(pending)) do
		local item = pending[name]
		ctx.tab:AddItem(item, true)
		ctx.tab.slots[name]:SetSelItemId(item.id)
		table.insert(result.items, describe(name, item, args.auto and "hypothetical" or "supplied"))
	end
	ctx.tab:PopulateSlots()
	U.recalc()
	for name, item in pairs(pending) do
		if editableSlot(ctx.tab, name).selItemId ~= item.id or not meets(item.requirements, ctx.level) then
			U.fail("Equipment failed final validation for '%s'", name)
		end
	end
	result.weaponSet = ctx.tab.activeItemSet.weaponSet
	return result
end

function M.equipment_candidates(args)
	local ctx = context(args)
	local name = args.slot
	active(ctx, name)
	local result = { candidates = {}, total = 0, warnings = { "Availability and prices are unverified." } }
	local function consider(item, source)
		if eligible(ctx, item) and ctx.tab:IsItemValidForSlot(item, name) and U.matches(item.name, args.query) then
			result.total = result.total + 1
			if #result.candidates < math.min(args.limit or 20, 100) then
				table.insert(result.candidates, describe(name, item, source))
			end
		end
	end
	for _, entry in ipairs(U.uniques()) do
		consider(entry.item, "unique")
	end
	for _, id in ipairs(U.sortedKeys(ctx.data.itemBases)) do
		local base = ctx.data.itemBases[id]
		if available(base, ctx.level) and ctx.tab:IsItemValidForSlot({ type = base.type, base = base, baseName = base.name }, name) then
			consider(baseItem(base, ctx.level), "base")
		end
	end
	return result
end

local function floorsHold(before, floors)
	local out = U.output()
	for key, floor in pairs(floors or {}) do
		local b, a = before[key], out[key]
		if type(b) == "number" and (type(a) ~= "number" or a < math.min(b, floor)) then return false end
	end
	return true
end

function POBMCP.upgradeBases(args, gear)
	local ctx, mainSkill = context(args), U.env().player.mainSkill
	local tab, ws = ctx.tab, ctx.tab.activeItemSet.weaponSet
	local skillName = args.skill or (mainSkill and mainSkill.activeEffect and mainSkill.activeEffect.grantedEffect.name)
	local spec, locked, sources = profile(ctx, skillName), {}, {}
	for _, name in ipairs(args.lockedSlots or {}) do locked[name] = true end
	for _, row in ipairs(gear and gear.items or {}) do sources[row.slot] = row.source end
	for index = 1, 6 do
		local name = slots[index]
		local slotName, kind, tag, notTag = slotSpec(spec, index, name, ws)
		local slot = tab.slots[slotName]
		local current = slot and usable(slot) and tab.items[slot.selItemId]
		local curReq = current and current.base and current.base.req and current.base.req.level or 0
		if kind and current and not locked[slotName] and not locked[name] then
			local candidate = choose(ctx, kind, index, tag, notTag, curReq)
			if candidate and tab:IsItemValidForSlot(candidate, slotName) then
				local prevId, before = slot.selItemId, {}
				for key in pairs(args.floors or {}) do before[key] = U.output()[key] end
				tab:AddItem(candidate, true)
				slot:SetSelItemId(candidate.id)
				tab:PopulateSlots()
				U.recalc()
				local ok = slot.selItemId == candidate.id and eligible(ctx, candidate)
					and U.mainSkillProblem() == nil and (U.output().SpiritUnreserved or 0) >= 0
					and attributeBudget.validateWeaponSets(U.build(), ctx.level).ok and floorsHold(before, args.floors)
				if not ok then
					tab:DeleteItem(candidate, true)
					slot:SetSelItemId(prevId)
					tab:PopulateSlots()
					U.recalc()
				end
			end
		end
	end
	local items = {}
	for index = 1, #slots + 1 do
		local name = slots[index] or "Ring 3"
		local slotName = index <= 2 and weaponSetSlotName(name, ws) or name
		local slot = tab.slots[slotName]
		local item = slot and usable(slot) and tab.items[slot.selItemId]
		if item then
			table.insert(items, describe(slotName, item, sources[slotName] or ((locked[slotName] or locked[name]) and "supplied" or "hypothetical")))
		end
	end
	return { items = items, warnings = gear and gear.warnings or {} }
end

POBMCP.utilitySlots = dofile(POBMCP_API_DIR .. "/utility_slots.lua")({
	context = context, available = available, eligible = eligible, usable = usable,
	baseItem = baseItem, targets = targets, describe = describe, apply = M.equipment_apply,
})

return M
