local U = POBMCP.util
local M = {}

local function values(output, stats)
	local result = {}
	for _, stat in ipairs(stats) do
		local value = output[stat]
		if type(value) == "number" and math.abs(value) < math.huge then
			result[stat] = value
		else
			result[stat] = U.null
		end
	end
	return result
end

local function evaluate(tab, args, calculate, raw)
	local item = new("Item"):Item(raw)
	if not item.base or not tab:IsItemValidForSlot(item, args.slot) then
		return { reason = "invalid_item" }
	end
	for _, kind in ipairs({ "enchant", "rune", "implicit", "explicit", "buff" }) do
		for _, mod in ipairs(item[kind .. "ModLines"] or {}) do
			if mod.extra and item:CheckModLineVariant(mod) then
				return { reason = "unsupported_mod", mod = U.clean(mod.line) }
			end
		end
	end
	local output = calculate({ repSlotName = args.slot, repItem = item })
	return { item = item.name, values = values(output, args.stats) }
end

function M.upgrades_compare(args)
	local build = U.build()
	local tab = build.itemsTab
	local slot = tab.slots[args.slot]
	if not slot or slot.inactive or slot.nodeId or not (slot.weaponSet or slot.shown()) then
		U.fail("Unknown or inactive equipment slot '%s'", args.slot)
	end
	local calculate, base = build.calcsTab:GetMiscCalculator()
	local result = { baseline = values(base, args.stats), candidates = {} }
	for index, raw in ipairs(args.items) do
		local ok, row = pcall(evaluate, tab, args, calculate, raw)
		result.candidates[index] = ok and row or { reason = "calculation_failed" }
	end
	return result
end

return M
