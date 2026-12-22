local U = POBMCP.util
local groups = {
	Flask = { "FlaskIncreasedRecoveryAmount", "FlaskGainChargePerMinute", "FlaskIncreasedChargesAdded" },
	Charm = { "CharmIncreasedDuration", "FlaskGainChargePerMinute", "FlaskIncreasedChargesAdded" },
	Ring = { "IncreasedLife", "FireResistance", "ColdResistance", "LightningResistance", "IncreasedMana" },
	Jewel = { "ManaRegeneration", "GlobalEnergyShieldPercent", "GlobalEvasionRatingPercent",
		"LifeRecoupForJewel", "GlobalFlaskLifeRecovery", "LifeRegenerationRate" },
	["Prospero's Coin"] = { "AllResistances", "AllDefences" },
}
local charms = { "Thawing Charm", "Staunching Charm", "Grounding Charm", "Antidote Charm",
	"Stone Charm", "Silver Charm", "Ruby Charm", "Sapphire Charm", "Topaz Charm" }
local jewels = { Ruby = true, Emerald = true, Sapphire = true }
local limbType = "Transcendent Limb"

local function limbPriority(item)
	local flags = U.env().player.mainSkill.activeEffect.statSet.skillFlags
	local name = item.baseName
	if flags.attack and name == "Combat Arm" or flags.spell and name == "Caster Arm" then return 3 end
	if name == "Restorative Leg" or name == "Deflective Arm" then return 2 end
	if name == "Sturdy Leg" or name == "Guarding Arm" then return 1 end
	return 0
end

local function priority(item)
	if item.type == limbType then
		return limbPriority(item)
	elseif item.flaskData then
		return (item.flaskData.lifeTotal or 0) + (item.flaskData.manaTotal or 0)
	elseif item.type == "Charm" then
		for index, name in ipairs(charms) do
			if name == item.baseName then return #charms - index + 1 end
		end
		return 0
	end
	return #item.explicitModLines
end

local function selectItem(E, ctx, name, kind, used)
	local best, score, count = nil, 0, 0
	for _, base in pairs(ctx.data.itemBases) do
		if base.type == kind and (kind ~= "Jewel" or jewels[base.name])
			and (kind ~= "Charm" or not used[base.name]) and E.available(base, ctx.level)
			and ctx.tab:IsItemValidForSlot({ type = kind, baseName = base.name, base = base }, name) then
			local item
			if kind == limbType then
				item = E.baseItem(base, ctx.level)
			else
				local rare = kind == "Jewel" or kind == "Ring"
				item = E.baseItem(base, ctx.level, rare and "RARE" or "MAGIC")
				E.targets(item, groups[kind], ctx.level, rare and (ctx.stage >= 4 and 4 or 3) or 2)
			end
			if E.eligible(ctx, item) and ctx.tab:IsItemValidForSlot(item, name) then
				local value = priority(item)
				count = count + 1
				if value > score or value == score and best and base.id < best.base.id then
					best, score = item, value
				end
			end
		end
	end
	return best, count, score
end

local function consider(E, ctx, slot, kind, plan)
	local name = slot.slotName
	local function skip(reason)
		table.insert(plan.result.skips, { slot = name, reason = reason })
	end
	if not E.usable(slot) then return skip("Requires a native slot unlock") end
	if kind == "Charm" and tonumber(name:match("%d+$")) > plan.limit then
		return skip("Exceeds calculated charm limit")
	end
	if plan.locked[name] or slot.active or (name == "Ring 3" and (slot.selItemId or 0) > 0) then return skip("Retained explicit equipment or active effect") end
	if kind == "Arm" or kind == "Leg" then
		if not plan.incursionLimbs then return skip("Incursion limb availability unconfirmed for this stage") end
		kind = limbType
	end
	local item, count, score = selectItem(E, ctx, name, kind, plan.used)
	if not item then return skip("No compatible level-eligible base with targeted modifiers") end
	plan.used[item.baseName] = true
	local row = E.describe(name, item, "hypothetical")
	row.candidates = count
	if kind == limbType then row.implicit = item.implicitModLines[1].line end
	if kind == "Flask" then row.recovery = score end
	if kind == "Charm" then row.protection = item.base.charm.buff end
	table.insert(plan.result.recommendations, row)
	table.insert(plan.pending, { slot = name, raw = item.raw })
end

local function utilitySlots(E, args)
	local ctx, db = E.context(args), U.env().modDB
	local result = { items = {}, recommendations = {}, skips = {} }
	local plan = { result = result, pending = {}, locked = {}, used = {},
		incursionLimbs = args.incursionLimbs == true,
		limit = math.min(3, db:Override(nil, "CharmLimit") or db:Sum("BASE", nil, "CharmLimit")) }
	for _, name in ipairs(args.lockedSlots or {}) do plan.locked[name] = true end
	for index = 1, plan.limit do
		local slot = ctx.tab.slots["Charm " .. index]
		local item = ctx.tab.items[slot.selItemId]
		if item and (slot.active or plan.locked[slot.slotName]) then plan.used[item.baseName] = true end
	end
	local sockets = 0
	for _, slot in ipairs(ctx.tab.orderedSlots) do
		local name = slot.slotName
		local kind = baseWeaponSlotName(name):match("^(.-) %d+$")
		if slot.nodeId or slot.parentSlot then
			if E.usable(slot) then
				sockets = sockets + 1
				consider(E, ctx, slot, "Jewel", plan)
			end
		elseif name == "Ring 3" or kind == "Arm" or kind == "Leg" or kind ~= "Ring" and groups[kind] then
			consider(E, ctx, slot, kind, plan)
		elseif kind == "Weapon" and E.usable(slot) and slot.selItemId == 0 then
			table.insert(result.skips, { slot = name, reason = "No paired item for active weapon profile" })
		end
	end
	if sockets == 0 then
		table.insert(result.skips, { slot = "Jewel", reason = "No allocated or equipped jewel socket" })
	end
	if args.includeUtilities and #plan.pending > 0 then
		result.items = E.apply({ level = ctx.level, stage = ctx.stage, items = plan.pending }).items
		for _, item in ipairs(result.items) do item.source = "hypothetical" end
	end
	return result
end

return function(equipment)
	return function(args) return utilitySlots(equipment, args) end
end
