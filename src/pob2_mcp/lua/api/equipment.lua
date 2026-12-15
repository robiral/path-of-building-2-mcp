local U = POBMCP.util
local M = {}
local slots = { "Weapon 1", "Weapon 2", "Helmet", "Body Armour", "Gloves", "Boots", "Amulet", "Ring 1", "Ring 2", "Belt" }
local resistances = { "FireResistance", "ColdResistance", "LightningResistance" }

local function context(args)
	local build = U.build()
	local level = args.level or build.characterLevel
	if level < 1 or level > build.characterLevel or level % 1 ~= 0 then
		U.fail("Equipment level must be between 1 and character level.")
	end
	local stage = args.stage or 7
	if stage < 1 or stage > 7 or stage % 1 ~= 0 then
		U.fail("Equipment stage must be 1 to 7.")
	end
	return { tab = build.itemsTab, level = level, stage = stage, data = build.data }
end

local function usable(slot)
	return slot and not slot.nodeId and not slot.inactive and slot.shown()
end

local function active(ctx, name)
	local slot = ctx.tab.slots[name]
	if not usable(slot) then
		U.fail("Unknown or inactive equipment slot '%s'", tostring(name))
	end
	return slot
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
			if mod.extra and item:CheckModLineVariant(mod) then
				return false
			end
		end
	end
	return true
end

local function describe(name, item, source)
	local mods = {}
	for _, mod in ipairs(item.explicitModLines) do
		if item:CheckModLineVariant(mod) then
			table.insert(mods, mod.line)
		end
	end
	return {
		slot = name, base = item.baseName, type = item.type, name = item.name, rarity = item.rarity,
		raw = item.raw, source = source, affixes = mods, requirements = item.requirements,
	}
end

function M.equipment_slots()
	local tab = U.build().itemsTab
	local rows = {}
	for _, slot in ipairs(tab.orderedSlots) do
		if usable(slot) then
			local item = tab.items[slot.selItemId]
			table.insert(rows, { slot = slot.slotName, itemId = slot.selItemId,
				item = item and describe(slot.slotName, item, "equipped") or U.null })
		end
	end
	return { weaponSet = tab.activeItemSet.weaponSet, slots = rows }
end

local function baseItem(base, level, rare)
	local lines = { rare and "Rarity: RARE\nPlanned Gear" or "Rarity: NORMAL", base.name,
		"Base Type Id: " .. base.id, "Item Level: " .. level, "Quality: 0" }
	if rare then
		table.insert(lines, "Crafted: true")
	end
	table.insert(lines, "Implicits: " .. #base.implicitLines)
	for _, line in ipairs(base.implicitLines) do
		table.insert(lines, itemLib.applyRange(line, line:find("Grants Skill") and 0 or 0.5))
	end
	return new("Item"):Item(table.concat(lines, "\n"))
end

local function targets(item, groups, cap, count)
	local best = {}
	for id, mod in pairs(item.affixes) do
		if mod.level <= cap and item:GetModSpawnWeight(mod) > 0 then
			local prior = best[mod.group]
			if not prior or mod.level > item.affixes[prior].level or mod.level == item.affixes[prior].level and id < prior then
				best[mod.group] = id
			end
		end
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
	local item = baseItem(base, ctx.level, true)
	local groups
	if index == 1 then
		groups = { "WandMoreSpellDamage", "LocalPhysicalDamagePercent", "LocalPhysicalDamage",
			"IncreasedCastSpeed", "LocalIncreasedAttackSpeed", "ManaRegeneration", "LocalLightningDamage" }
	elseif base.type == "Quiver" then
		groups = { "PhysicalDamage", "IncreasedAttackSpeed", "LightningDamage", "Dexterity", "ColdDamage" }
	else
		groups = { "IncreasedLife", resistances[index % 3 + 1], resistances[(index + 1) % 3 + 1],
			"FocusMoreSpellDamage", "MovementVelocity", index >= 7 and ctx.attribute or "IncreasedMana", "IncreasedMana", "LocalEnergyShield" }
	end
	targets(item, groups, math.max(1, math.floor(ctx.level * 0.65)), ctx.stage >= 4 and 4 or 3)
	return item
end

local function profile(ctx, skill)
	for _, gem in pairs(ctx.data.gems) do
		if not gem.grantedEffect.support and (U.lower(gem.name) == U.lower(skill) or gem.variantId == skill and skill) then
			local req = gem.weaponRequirements or (gem.tags.attack and "Any Martial Weapon" or "Wand")
			local main = req:match("^[^,]+")
			if main:match("^Any ") or main == "Armoured Shield" then
				main = "One Hand Mace"
			end
			local off = { Bow = "Quiver", Wand = "Focus", ["One Hand Mace"] = "Shield",
				["One Hand Sword"] = "Shield", Spear = "Shield", Dagger = "Shield" }
			ctx.attribute = main == "Wand" and "Intelligence" or main:find("Mace") and "Strength" or "Dexterity"
			return main, off[main]
		end
	end
	U.fail("Unknown equipment skill '%s'", tostring(skill))
end

local function available(base, level)
	return not base.hidden and not base.id:find("Demigod") and not base.tags.not_for_sale and not base.tags.runeforged
		and not base.variantList and meets(base.req, level)
end

local function choose(ctx, kind, index)
	local preferred = { Intelligence = "Lapis Amulet", Strength = "Amber Amulet", Dexterity = "Jade Amulet" }
	local favorite = ({ [7] = preferred[ctx.attribute], [8] = "Ruby Ring", [9] = "Sapphire Ring", [10] = "Rawhide Belt" })[index]
	local choices = {}
	for _, base in pairs(ctx.data.itemBases) do
		if (base.type == kind or kind == "Quarterstaff" and base.tags.warstaff)
			and base.id:find("/Four") and available(base, ctx.level) then
			local rank = base.name == favorite and 1000 or base.req.level or 1
			local defense = ({ Dexterity = "Evasion", Strength = "Armour", Intelligence = "EnergyShield" })[ctx.attribute]
			if base.armour and base.armour[defense] then
				rank = rank + 0.5
			end
			table.insert(choices, { base = base, rank = rank })
		end
	end
	table.sort(choices, function(a, b)
		return a.rank > b.rank or a.rank == b.rank and a.base.id < b.base.id
	end)
	for _, choice in ipairs(choices) do
		local item = craft(ctx, choice.base, index)
		if eligible(ctx, item) then
			return item
		end
	end
	U.fail("No usable %s base at level %d", kind, ctx.level)
end

local function add(ctx, pending, name, item)
	active(ctx, name)
	if pending[name] then
		U.fail("Duplicate equipment slot '%s'", name)
	end
	if not eligible(ctx, item) or baseWeaponSlotName(name) ~= "Weapon 2" and not ctx.tab:IsItemValidForSlot(item, name) then
		U.fail("Invalid item, unsupported modifier or unmet requirements for '%s'", name)
	end
	pending[name] = item
end

local function validatePair(ctx, pending)
	local tab = ctx.tab
	local set = tab.activeItemSet
	local main = weaponSetSlotName("Weapon 1", set.weaponSet)
	local off = weaponSetSlotName("Weapon 2", set.weaponSet)
	local other = pending[off] or tab.items[set[off].selItemId]
	if other and (pending[main] or pending[off]) then
		local view = setmetatable({ items = setmetatable({ [-1] = pending[main] }, { __index = tab.items }) }, { __index = tab })
		local selection = pending[main] and { [main] = { selItemId = -1 } } or set
		if not view:IsItemValidForSlot(other, off, selection) then
			U.fail("Incompatible offhand for '%s'", main)
		end
	end
end

function M.equipment_apply(args)
	local ctx = context(args)
	local pending, result = {}, { items = {}, warnings = {} }
	if args.auto then
		if args.items and next(args.items) then
			U.fail("Choose automatic gear or explicit items.")
		end
		local main, off = profile(ctx, args.skill)
		for index, name in ipairs(slots) do
			local kind = name:gsub(" %d$", "")
			if index <= 2 then
				kind = ({ main, off })[index]
				name = weaponSetSlotName(name, ctx.tab.activeItemSet.weaponSet)
			end
			if kind then
				add(ctx, pending, name, choose(ctx, kind, index))
			end
		end
		table.insert(result.warnings, "Hypothetical rare affixes on local bases. Drops, prices and acquisition are unverified.")
	else
		for _, entry in ipairs(args.items or {}) do
			add(ctx, pending, entry.slot, new("Item"):Item(entry.raw))
		end
	end
	if not next(pending) then
		U.fail("Specify equipment items or auto.")
	end
	validatePair(ctx, pending)
	for _, name in ipairs(U.sortedKeys(pending)) do
		local item = pending[name]
		ctx.tab:AddItem(item, true)
		ctx.tab.slots[name]:SetSelItemId(item.id)
		table.insert(result.items, describe(name, item, args.auto and "hypothetical" or "supplied"))
	end
	ctx.tab:PopulateSlots()
	U.recalc()
	for name, item in pairs(pending) do
		if active(ctx, name).selItemId ~= item.id or not meets(item.requirements, ctx.level) then
			U.fail("Equipment failed final validation for '%s'", name)
		end
	end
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
			consider(baseItem(base, ctx.level, false), "base")
		end
	end
	return result
end

return M
