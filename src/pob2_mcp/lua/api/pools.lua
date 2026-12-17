local U = POBMCP.util
local P, M = {}, {}
POBMCP.pools = P

function P.resolve(base)
	local data = U.build().data
	if data.itemBases[base] then
		return data.itemBases[base]
	end
	local matches = data.itemBasesByName[base] or {}
	if #matches > 1 then
		U.fail("Ambiguous base '%s'. Browse bases and supply a metadata ID.", base)
	end
	if not matches[1] or matches[1].name ~= base then
		U.fail("Unknown base '%s'", tostring(base))
	end
	return matches[1]
end

local function probe(base, level, rarity)
	local item = new("Item")
	local lines = { rarity == "rare" and "Rarity: RARE\nPlanned Gear" or "Rarity: MAGIC",
		base.name, "Base Type Id: " .. base.id, "Item Level: " .. level, "Quality: 0", "Crafted: true" }
	local implicit = {}
	for _, line in ipairs(base.implicitLines) do
		if not line:find("{variant:") then
			table.insert(implicit, itemLib.applyRange(line, 0))
		end
	end
	table.insert(lines, "Implicits: " .. #implicit)
	for _, line in ipairs(implicit) do
		table.insert(lines, line)
	end
	item:ParseRaw(table.concat(lines, "\n"), nil, nil, base.id)
	if item.base ~= base then
		U.fail("PoB could not resolve base '%s' for crafting.", base.id)
	end
	return item
end

function P.native(base, id)
	local item = new("Item")
	item.requirements = {}
	item:SetBase(base)
	return item.affixes[id]
end

local function metadata(base)
	return { base = base.name, baseId = base.id, baseType = base.type, baseTags = U.sortedKeys(base.tags),
		subType = base.subType, requirements = base.req, variantRequired = base.variantList ~= nil,
		hidden = base.hidden or false }
end

local function describe(id, mod, weight)
	local lines, ranges = {}, {}
	for i, line in ipairs(mod) do
		lines[i] = line
		for low, high in line:gmatch("%((%-?%d+%.?%d*)%-(%-?%d+%.?%d*)%)") do
			table.insert(ranges, { line = i, min = tonumber(low), max = tonumber(high) })
		end
	end
	local stats = {}
	for _, hash in ipairs(U.sortedKeys(mod.tradeHashes or {})) do
		table.insert(stats, { hash = tostring(hash), lines = mod.tradeHashes[hash] })
	end
	return { id = id, kind = (mod.type or "unknown"):lower(), group = mod.group or id,
		level = mod.level, affix = mod.affix or "", lines = lines, tags = mod.modTags or {},
		weight = weight, ranges = ranges, stats = stats, statOrder = mod.statOrder }
end

local function before(a, b)
	if a.kind ~= b.kind then return a.kind < b.kind end
	if a.group ~= b.group then return a.group < b.group end
	if a.level ~= b.level then return (a.level or 0) > (b.level or 0) end
	if a.id ~= b.id then return a.id < b.id end
	return (a.essenceId or "") < (b.essenceId or "")
end

local function ordinary(item)
	local tags = {}
	for key, value in pairs(item.base.tags) do
		if not key:find("^genesis_tree_") then tags[key] = value end
	end
	return setmetatable({ base = { tags = tags } }, { __index = item })
end

local function compatible(item, mod, tags, existing)
	local weight = item:GetModSpawnWeight(mod, tags)
	if weight > 0 and mod.tags and #existing > 0 then
		local combined = setmetatable({}, { __index = tags })
		for _, tag in ipairs(mod.tags) do combined[tag] = true end
		for _, entry in ipairs(existing) do
			if item:GetModSpawnWeight(item.affixes[entry.id], combined) <= 0 then return 0 end
		end
	end
	return weight
end

local function choose(item, args, pool)
	local tags, groups = {}, {}
	local remaining = { prefix = pool.limits.prefix, suffix = pool.limits.suffix }
	for _, entry in ipairs(args.affixes or {}) do
		local mod = item.affixes[entry.id]
		local kind = mod and mod.type and mod.type:lower()
		local weight = remaining[kind] and compatible(item, mod, tags, pool.affixes)
		if not weight or mod.level > pool.itemLevel or weight <= 0 then
			U.fail("Ineligible normal affix '%s' for this base and level.", tostring(entry.id))
		end
		if groups[mod.group] then U.fail("Duplicate affix group '%s'", mod.group) end
		if remaining[kind] <= 0 then U.fail("Exceeded %s limit", kind) end
		local row = describe(entry.id, mod, weight)
		row.roll = entry.roll == nil and 0.5 or entry.roll
		if type(row.roll) ~= "number" or not (row.roll >= 0 and row.roll <= 1) then
			U.fail("Affix roll must be between 0 and 1.")
		end
		table.insert(pool.affixes, row)
		groups[mod.group] = true
		remaining[kind] = remaining[kind] - 1
		for _, tag in ipairs(mod.tags or {}) do tags[tag] = true end
	end
	pool.remaining = remaining
	return tags, groups
end

local function normal(item, args, pool)
	local tags, groups = choose(item, args, pool)
	local ranked = {}
	pool.nativeWeightUsable = false
	for id, mod in pairs(item.affixes) do
		if mod.type == "Prefix" or mod.type == "Suffix" then
			local weight = compatible(item, mod, tags, pool.affixes)
			if weight > 0 and not groups[mod.group] and pool.remaining[mod.type:lower()] > 0 then
				table.insert(ranked, describe(id, mod, weight))
			end
		end
	end
	table.sort(ranked, before)
	local previous, tier
	for _, row in ipairs(ranked) do
		if not previous or previous.kind ~= row.kind or previous.group ~= row.group then
			tier = 1
		elseif previous.level ~= row.level then
			tier = tier + 1
		end
		row.tier, previous = tier, row
		if row.level <= pool.itemLevel then
			table.insert(pool.mods, row)
			if row.weight ~= 1 then pool.nativeWeightUsable = true end
		end
	end
	pool.weightBasis = pool.nativeWeightUsable and "native spawn weights" or "binary eligibility only"
end

local function breach(item, pool)
	local normalItem = ordinary(item)
	for id, mod in pairs(item.affixes) do
		if (mod.type == "Prefix" or mod.type == "Suffix") and mod.level <= pool.itemLevel
			and normalItem:GetModSpawnWeight(mod) <= 0 then
			for _, tag in ipairs(mod.weightKey) do
				if item.base.tags[tag] and tag:find("^genesis_tree_") then
					local weight = normalItem:GetModSpawnWeight(mod, { [tag] = true })
					if weight > 0 then
						local row = describe(id, mod, weight)
						row.spawnTag = tag
						table.insert(pool.mods, row)
						break
					end
				end
			end
		end
	end
end

local function special(item, source, pool)
	local data = U.build().data
	if source == "breach" then
		breach(item, pool)
	elseif source == "rune" then
		for _, rune in ipairs(U.build().itemsTab:GetValidRunesForItem(item)) do
			if rune.slot ~= "None" then
				table.insert(pool.mods, { id = rune.name, kind = "rune", group = rune.type, affix = rune.name,
					lines = rune.lines, tags = {}, level = rune.req, limit = rune.limit })
			end
		end
	elseif source == "essence" then
		local class = item.type == "Staff" and item.base.subType or item.type
		for key, essence in pairs(data.essences) do
			local id = essence.mods[class]
			local mod = item.affixes[id] or data.itemMods.Exclusive[id]
			if mod then
				local row = describe(id, mod)
				row.essenceId, row.essence, row.tierLevel = key, essence.name, essence.tierLevel
				table.insert(pool.mods, row)
			end
		end
	elseif source == "desecration" or source == "corruption" then
		local corruption = source == "corruption"
		if corruption and not item.corruptible then return end
		for id, mod in pairs(corruption and data.itemMods.Corruption or data.itemMods.Desecrated) do
			local supported = corruption and mod.type == "Corrupted"
			for _, tag in ipairs(mod.modTags or {}) do
				if tag == "ulaman_mod" or tag == "amanamu_mod" or tag == "kurgal_mod" or tag == "unveiled_mod" then
					supported = true
				end
			end
			local weight = item:GetModSpawnWeight(mod)
			if supported and weight > 0 and mod.level <= pool.itemLevel then
				table.insert(pool.mods, describe(id, mod, weight))
			end
		end
	else
		U.fail("Unknown modifier source '%s'", source)
	end
	table.sort(pool.mods, before)
end

local function context(args)
	local level, rarity = args.item_level or 100, args.rarity or "rare"
	if type(level) ~= "number" or level % 1 ~= 0 or level < 1 or level > 100 then
		U.fail("Item level must be an integer from 1 to 100.")
	end
	if rarity ~= "magic" and rarity ~= "rare" then U.fail("Expected magic or rare rarity.") end
	local base = P.resolve(args.base)
	local item = probe(base, level, rarity)
	local pool = metadata(base)
	pool.itemLevel, pool.rarity = level, rarity
	pool.limits = { prefix = #item.prefixes, suffix = #item.suffixes, total = item.affixLimit }
	pool.mods, pool.affixes = {}, {}
	return pool, item
end

function P.list(args)
	local pool, item = context(args)
	pool.source = "normal"
	normal(ordinary(item), args, pool)
	pool.total = #pool.mods
	return pool
end

local alternatives = { "breach", "corruption", "desecration", "essence", "rune" }
local limitations = {
	"Special sources are separate catalogues. Existing affixes, application rules and odds are not simulated.",
	"Breach lists only modifiers requiring a genesis_tree_* spawn tag on this base.",
	"Desecration lists special rows only. Ordinary affixes are in the normal pool.",
	"Rune level is a character requirement. Slot compatibility does not guarantee an available socket.",
	"Essences show native class mappings, including display placeholders, independent of item level.",
}

function M.get_mod_pool(args)
	if not args.base then
		local bases, data = {}, U.build().data
		for _, id in ipairs(U.sortedKeys(data.itemBases)) do
			local base = data.itemBases[id]
			if not base.hidden and U.matches(base.name .. " " .. base.type .. " " .. id, args.query) then
				table.insert(bases, metadata(base))
			end
		end
		return { bases = bases, total = #bases }
	end
	if not args.source or args.source == "normal" then return P.list(args) end
	local pool, item = context(args)
	pool.source, pool.limitations = args.source, limitations
	special(item, args.source, pool)
	pool.total = #pool.mods
	return pool
end

function M.get_implicits(args)
	local base = P.resolve(args.base)
	local result = metadata(base)
	result.lines = base.implicitLines
	result.variants = base.variantList or {}
	result.implicitModTypes = base.implicitModTypes
	result.alternativeSources, result.limitations = alternatives, limitations
	return result
end

return M
