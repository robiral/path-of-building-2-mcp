local U = POBMCP.util

local function slotName(data, entry)
	local x = entry.slot_x or 0
	if (entry.slot_y or 0) ~= 0 then return end
	if entry.inventory_id == "Charm1" and x >= 0 and x < 3 then return "Charm " .. (x + 1) end
	for name, mapping in pairs(data.buildFileInventorySlotMap) do
		if mapping.id == entry.inventory_id and mapping.slot_x == x then return name end
	end
end

local function swordEstimate(build)
	local stats, best = U.output()
	for _, base in pairs(build.data.itemBases) do
		local req = base.req
		if base.type == "Two Hand Sword" and base.id:find("/Four") and not base.hidden
			and not base.tags.not_for_sale and not base.tags.runeforged and not base.variantList
			and (req.level or 1) <= build.characterLevel and (req.str or 0) <= stats.Str
			and (req.dex or 0) <= stats.Dex and (req.int or 0) <= stats.Int then
			local level = req.level or 1
			if not best or level > (best.req.level or 1) or level == (best.req.level or 1) and base.id < best.id then
				best = base
			end
		end
	end
	return best
end

local function magicBase(name, bases, slot)
	if not name or name:find("[{}:]") then return end
	local item = new("Item"):Item("Rarity: MAGIC\n" .. name)
	if not item.base or not bases[item.base.name] or not item.affixes then return end
	if not U.build().itemsTab:IsItemValidForSlot(item, slot) then return end
	local prefix, suffix = item.namePrefix == "", item.nameSuffix == ""
	if prefix and suffix then return end
	for _, mod in pairs(item.affixes) do
		if mod.type == "Prefix" and mod.affix .. " " == item.namePrefix and item:GetModSpawnWeight(mod) > 0 then
			prefix = true
		elseif mod.type == "Suffix" and " " .. mod.affix == item.nameSuffix and item:GetModSpawnWeight(mod) > 0 then
			suffix = true
		end
		if prefix and suffix then return item.base end
	end
end

local function parseHints(entry, bases, uniques, warnings, slot)
	local lines = {}
	for line in (entry.additional_text or ""):gmatch("[^\r\n]+") do
		local plain = line:gsub("<[^>]+>{", ""):gsub("}", ""):gsub("^%s*%d+%.%s+", "")
		table.insert(lines, plain)
	end
	local unique = uniques[entry.unique_name or lines[1]]
	if unique then return new("Item"):Item(unique.raw) end
	if entry.unique_name then return end
	local index = bases[lines[1]] and 1 or 2
	local base, original = bases[lines[index]]
	if not base and bases[lines[1]] == nil and (slot == "Weapon 1" or slot == "Weapon 1 Swap")
		and (lines[1] or ""):match("%f[%a]Greatsword$") then
		base, original, index = swordEstimate(U.build()), lines[1], 1
	end
	local raw
	if not base and (slot:match("^Flask ") or slot:match("^Charm ")) then
		base, index = magicBase(lines[1], bases, slot), 1
		raw = { "Rarity: MAGIC", lines[1] }
	elseif base then
		raw = { "Rarity: RARE", "Planner Estimate", base.name }
	end
	if not base then return end
	table.insert(raw, "Base Type Id: " .. base.id)
	table.insert(raw, "Quality: 0")
	table.insert(raw, "Implicits: 0")
	for i = index + 1, #lines do
		local mods, extra = modLib.parseMod(lines[i])
		if mods and not extra and not lines[i]:find("[{}]") then
			table.insert(raw, lines[i])
		else
			table.insert(warnings, base.name .. " ignored hint " .. lines[i])
		end
	end
	return new("Item"):Item(table.concat(raw, "\n")), original
end

local function parseItems(build, entries, report)
	local bases, uniques, pending = {}, {}, {}
	for _, base in pairs(build.data.itemBases) do
		if bases[base.name] == nil then bases[base.name] = base else bases[base.name] = false end
	end
	for _, entry in ipairs(U.uniques()) do uniques[entry.name] = entry.item end
	for i, entry in ipairs(entries) do
		local slot = slotName(build.data, entry)
		local item, original
		if slot and build.itemsTab.slots[slot] then
			item, original = parseHints(entry, bases, uniques, report.warnings, slot)
		end
		if item and item.base and (not pending[slot] or pending[slot].original and not original) then
			pending[slot] = { item = item, index = i, original = original }
			if original then report.miss("items", i, entry.inventory_id, "unavailable base " .. original) end
		else
			local hint = entry.unique_name or (entry.additional_text or ""):match("[^\r\n]+") or ""
			report.miss("items", i, entry.inventory_id, "unknown, ambiguous or duplicate item/slot " .. hint)
		end
	end
	return pending
end

return function(build, entries, report)
	report.counts.itemsEstimated = 0
	if #entries == 0 then return end
	local tab = build.itemsTab
	local pending = parseItems(build, entries, report)
	for _, slot in ipairs(U.sortedKeys(pending)) do
		local item = pending[slot].item
		if tab:IsItemValidForSlot(item, slot) then
			tab:AddItem(item, true)
			tab.slots[slot]:SetSelItemId(item.id)
		end
	end
	tab:PopulateSlots()
	U.recalc()
	for _, slot in ipairs(U.sortedKeys(pending)) do
		local p = pending[slot]
		local equipped = p.item.id and tab.slots[slot].selItemId == p.item.id
		if p.original and equipped then
			report.counts.itemsEstimated = report.counts.itemsEstimated + 1
			table.insert(report.warnings, slot .. " estimate: replaced " .. p.original .. " with " .. p.item.base.name)
		elseif p.original then
			table.insert(report.warnings, slot .. " estimate rejected by PoB for " .. p.original)
		elseif equipped then
			report.map("items", p.index, slot)
		else
			report.miss("items", p.index, slot, "PoB rejected equipment")
		end
	end
	table.insert(report.assumptions, "Gear is estimated from hints. Only recognized modifier lines are applied, without inferred implicits. Uniques use database rolls. Check requirements and weapon pairs.")
end
