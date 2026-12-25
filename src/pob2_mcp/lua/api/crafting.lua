local U = POBMCP.util
local M = {}

local talismanSkills = { Maul = true, Shred = true, Rend = true }

local function isCharmImplicit(base, isImplicit, line)
	return base and base.charm ~= nil and isImplicit and line == base.implicit
end

local function isTalismanSkillMod(base, mod)
	if base and base.type == "Talisman" and mod and mod.extra == nil then
		local lvlStr, skill = (mod.line or ""):match("^Grants Skill: Level (%d+) (%a+)$")
		local lvl = tonumber(lvlStr)
		return lvl ~= nil and tostring(lvl) == lvlStr and lvl >= 1 and lvl <= 20 and talismanSkills[skill] == true
	end
	return false
end

local function stripTalismanSkillImplicit(item, implicits)
	local matched, out = nil, {}
	for _, mod in ipairs(item.implicitModLines or {}) do
		if item:CheckModLineVariant(mod) and isTalismanSkillMod(item.base, mod) then
			if matched then U.fail("Multiple Talisman skill implicits are not allowed.") end
			matched = mod.line
		end
	end
	local skipped = false
	for _, line in ipairs(implicits) do
		if matched and not skipped and line == matched then skipped = true else out[#out + 1] = line end
	end
	return out, matched
end

local function socketCap(base)
	local t, tags = base.type or "", base.tags or {}
	if t == "Body Armour" or t == "Trap" or tags.two_hand_weapon or tags.twohand then return 2 end
	if tags.one_hand_weapon or tags.onehand or t == "Shield" or t == "Focus"
		or t == "Helmet" or t == "Gloves" or t == "Boots" then return 1 end
	return 0
end

local function unexpectedBuff(item)
	local buffs = item.buffModLines or {}
	if #buffs == 0 then return false end
	local innate = item.base.charm and item.base.charm.buff
	if not innate or #buffs ~= #innate then return true end
	for i, mod in ipairs(buffs) do
		if mod.line ~= innate[i] then return true end
	end
	return false
end

local function rawAffixCounts(raw)
	local p, s = 0, 0
	for line in (raw .. "\n"):gmatch("([^\n]*)\n") do
		local t = line:match("^%s*(.-)%s*$")
		local pv = t:match("^Prefix:%s*(.+)$")
		if pv and pv ~= "None" then p = p + 1 end
		local sv = t:match("^Suffix:%s*(.+)$")
		if sv and sv ~= "None" then s = s + 1 end
	end
	return p, s
end

local function sortedLines(lines)
	local out = {}
	for _, line in ipairs(lines or {}) do out[#out + 1] = line end
	table.sort(out)
	return table.concat(out, "\n")
end

local function activeModLines(item, lines, isImplicit)
	local out = {}
	for _, mod in ipairs(lines or {}) do
		if item:CheckModLineVariant(mod) then
			if mod.extra and not isCharmImplicit(item.base, isImplicit, mod.line) then
				U.fail("Unsupported PoB modifier '%s'.", mod.line)
			end
			out[#out + 1] = mod.line
		end
	end
	return out
end

local function validateAugments(item, sockets)
	local runes = {}
	for _, r in ipairs(item.runes or {}) do
		if r ~= "None" then runes[#runes + 1] = r end
	end
	if #runes > 0 or #(item.runeModLines or {}) > 0 then
		if #runes == 0 or #runes > sockets then
			U.fail("Rune count %d does not fit %d sockets.", #runes, sockets)
		end
		local valid = {}
		for _, vr in ipairs(U.build().itemsTab:GetValidRunesForItem(item) or {}) do
			if vr.slot ~= "None" then valid[vr.name] = true end
		end
		for _, r in ipairs(runes) do
			if not valid[r] then U.fail("Invalid rune '%s' for %s.", tostring(r), item.base.name) end
		end
	end
	local enchants = item.enchantModLines or {}
	if #enchants > 0 then
		if item.base.type ~= "Amulet" and not item.canBeAnointed then
			U.fail("Unexpected enchant on %s.", item.base.type)
		end
		if #enchants > 1 then U.fail("Multiple enchants are not allowed on %s.", item.base.name) end
		local notableMap = U.build().spec.tree.notableMap or {}
		for _, mod in ipairs(enchants) do
			local notable = (mod.line or ""):match("^Allocates (.+)$")
			if not notable or not notableMap[notable:lower()] then
				U.fail("Invalid anoint enchant '%s'.", tostring(mod.line))
			end
		end
	end
	return runes, enchants
end

local function blank(base, level, rarity, variant)
	local lines = { "Rarity: " .. rarity:upper() }
	if rarity == "rare" then table.insert(lines, "Planned Gear") end
	table.insert(lines, base.name)
	table.insert(lines, "Base Type Id: " .. base.id)
	table.insert(lines, "Item Level: " .. level)
	table.insert(lines, "Quality: 0")
	table.insert(lines, "Crafted: true")
	if base.variantList then
		if not base.variantList[variant] then U.fail("Choose a base variant from get_implicits.") end
		for _, name in ipairs(base.variantList) do table.insert(lines, "Variant: " .. name) end
		table.insert(lines, "Selected Variant: " .. variant)
	elseif variant then
		U.fail("This base has no variants.")
	end
	table.insert(lines, "Implicits: " .. #base.implicitLines)
	for _, line in ipairs(base.implicitLines) do
		table.insert(lines, itemLib.applyRange(line, line:find("Grants Skill") and 0 or 0.5))
	end
	local item = new("Item"):Item(table.concat(lines, "\n"))
	if not item.crafted or item.base ~= base then U.fail("PoB cannot craft this base.") end
	return item
end

local function craft(item, selected)
	local count = { prefix = 0, suffix = 0 }
	for _, row in ipairs(selected) do
		local slots = row.kind == "prefix" and item.prefixes or item.suffixes
		count[row.kind] = count[row.kind] + 1
		slots[count[row.kind]] = { modId = row.id, range = row.roll }
	end
	item:Craft()
end

local function roundtrip(item, selected, base, variant)
	local rolls = {}
	for _, row in ipairs(selected) do rolls[row.id] = row.roll end
	local raw = item.raw:gsub("({range:)([^}]+)}([^\n]+)", function(prefix, range, id)
		if rolls[id] and tonumber(range) ~= rolls[id] then
			return prefix .. string.format("%.17g", rolls[id]) .. "}" .. id
		end
	end)
	local parsed = new("Item"):Item(raw)
	if parsed.base ~= base or not parsed.crafted or (variant and parsed.variant ~= variant) then
		U.fail("Base or variant changed on PoB import.")
	end
	for _, slots in ipairs({ parsed.prefixes, parsed.suffixes }) do
		for _, slot in ipairs(slots) do
			if slot.modId ~= "None" then
				if rolls[slot.modId] ~= slot.range then U.fail("Affix changed on PoB import.") end
				rolls[slot.modId] = nil
			end
		end
	end
	if next(rolls) then U.fail("Affix lost on PoB import.") end
	return raw, activeModLines(parsed, parsed.implicitModLines, true), activeModLines(parsed, parsed.explicitModLines, false)
end

local function make(args)
	local level, rarity = args.item_level, args.rarity or "rare"
	if type(level) ~= "number" or level % 1 ~= 0 or level < 1 or level > 100 then
		U.fail("Item level must be an integer from 1 to 100.")
	end
	if rarity ~= "magic" and rarity ~= "rare" then U.fail("Choose magic or rare rarity.") end
	if type(args.affixes) ~= "table" or #args.affixes == 0 then U.fail("Choose at least one normal affix.") end
	local base = POBMCP.pools.resolve(args.base)
	local pool = POBMCP.pools.list({ base = base.id, item_level = level, rarity = rarity, affixes = args.affixes })
	local item = blank(base, level, rarity, args.variant)
	local selected = pool.affixes
	craft(item, selected)
	local raw, implicits, lines = roundtrip(item, selected, base, args.variant)
	return {
		status = "valid", valid = true, raw = raw, name = item.name, base = base.name, baseId = base.id,
		baseType = base.type, itemLevel = level, rarity = rarity, variant = args.variant, limits = pool.limits,
		affixes = selected, implicits = implicits, lines = lines,
	}
end

local function unknown()
	return { status = "unknown", valid = U.null, reason = "Missing or unsupported PoB crafting evidence." }
end

local function validate(args)
	if args.raw == nil then return make(args) end
	if args.base or args.item_level or args.rarity or args.affixes or args.variant then
		U.fail("Provide either raw or a crafting specification.")
	end
	local raw = args.raw:gsub("\r\n", "\n"):gsub("\n+$", "")
	if not raw:find("\nCrafted: true\n", 1, true) or not raw:find("\nItem Level: %d+") then return unknown() end
	local item = new("Item"):Item(raw)
	if not item.crafted or not item.base or item.corrupted or item.mirrored or item.sanctified
		or unexpectedBuff(item) then return unknown() end
	for _, list in ipairs({ item.implicitModLines, item.explicitModLines, item.runeModLines, item.enchantModLines }) do
		for _, mod in ipairs(list or {}) do
			if mod.custom or mod.fractured or mod.desecrated then return unknown() end
		end
	end
	local qual = item.quality or 0
	if type(qual) ~= "number" or qual % 1 ~= 0 or qual < 0 or qual > 20 then
		U.fail("Item quality must be an integer from 0 to 20.")
	end
	if item.base.charm and qual ~= 0 then U.fail("Charm quality must be 0.") end
	local sockets = #(item.sockets or {})
	local maxSockets = socketCap(item.base)
	if sockets > maxSockets then
		U.fail("Socket count %d exceeds non-corrupted cap %d for %s.", sockets, maxSockets, item.base.type)
	end
	local actualImplicits = activeModLines(item, item.implicitModLines, true)
	local baseImplicits, talismanSkill = stripTalismanSkillImplicit(item, actualImplicits)
	local actualExplicits = activeModLines(item, item.explicitModLines, false)
	activeModLines(item, item.runeModLines, false)
	activeModLines(item, item.enchantModLines, false)
	local runes, enchants = validateAugments(item, sockets)
	local choices, parsedP, parsedS = {}, 0, 0
	for idx, slots in ipairs({ item.prefixes, item.suffixes }) do
		for _, slot in ipairs(slots) do
			if slot.fractured or type(slot.range) == "table" then return unknown() end
			if slot.modId ~= "None" then
				table.insert(choices, { id = slot.modId, roll = slot.range })
				if idx == 1 then parsedP = parsedP + 1 else parsedS = parsedS + 1 end
			end
		end
	end
	local rawP, rawS = rawAffixCounts(raw)
	if rawP ~= parsedP or rawS ~= parsedS then
		U.fail("Raw Prefix/Suffix count (%dP/%dS) does not match parsed affixes (%dP/%dS).", rawP, rawS, parsedP, parsedS)
	end
	if #choices == 0 then return unknown() end
	local result = make({
		base = item.base.id, item_level = item.itemLevel, rarity = item.rarity:lower(),
		affixes = choices, variant = item.base.variantList and item.variant,
	})
	if qual == 0 and sockets == 0 and #runes == 0 and #enchants == 0 and not talismanSkill then
		if result.raw ~= raw then U.fail("Raw text differs from native crafting output for these rolls.") end
		return result
	end
	if sortedLines(baseImplicits) ~= sortedLines(result.implicits) then
		U.fail("Implicit modifiers differ from native crafting output.")
	end
	if sortedLines(actualExplicits) ~= sortedLines(result.lines) then
		U.fail("Explicit modifiers differ from native crafting output for these rolls.")
	end
	result.raw = raw
	if talismanSkill then result.implicits = actualImplicits end
	return result
end

function M.validate_item(args)
	local ok, result = pcall(validate, args)
	if ok then return result end
	if type(result) == "table" and result.pobmcp then
		return { status = "invalid", valid = false, reason = result.message }
	end
	if args.raw then return unknown() end
	error(result)
end

POBMCP.crafting = { make = make, socketCap = socketCap }
M.craft_item = make
return M
