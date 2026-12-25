local U = POBMCP.util
local M = {}

local function matchesTag(gem, tag)
	if tag == "" or gem.tags[tag] or U.lower(gem.gemType) == tag then
		return true
	end
	for label in (gem.tagString or ""):gmatch("[^,]+") do
		if U.lower(U.clean(label)) == tag then
			return true
		end
	end
	return false
end

local function describeGem(data, gem, level)
	local effect = gem.grantedEffect
	local stats = effect.levels[level] or {}
	local costs, tags = {}, {}
	for _, resource in ipairs(data.costs) do
		local amount = stats.cost and stats.cost[resource.Resource]
		if amount then
			costs[resource.Resource] = U.round(amount / resource.Divisor, 2)
		end
	end
	for tag, present in pairs(gem.tags) do
		if present then
			table.insert(tags, tag)
		end
	end
	table.sort(tags)
	local statSetLabels, hasEmptyBaseFlags = {}, false
	for _, ss in ipairs(effect.statSets or {}) do
		table.insert(statSetLabels, ss.label or effect.name)
		if not effect.support and not next(ss.baseFlags or {}) then
			hasEmptyBaseFlags = true
		end
	end
	return {
		name = gem.name, variantId = gem.variantId, gemId = gem.id, tags = tags,
		tier = gem.Tier and gem.Tier > 0 and gem.Tier or U.null,
		gemLevel = level, levelRequirement = stats.levelRequirement or U.null,
		weaponRequirements = gem.weaponRequirements or U.null,
		description = effect.description or U.null,
		castTime = not gem.tags.attack and effect.castTime or U.null,
		attackTime = stats.attackTime and stats.attackTime / 1000 or U.null,
		attackSpeedPercentOfBase = stats.attackSpeedMultiplier and 100 + stats.attackSpeedMultiplier or U.null,
		cooldown = stats.cooldown or U.null, storedUses = stats.storedUses,
		costs = next(costs) and costs or U.null,
		spiritReservationFlat = stats.spiritReservationFlat,
		spiritReservationPercent = stats.spiritReservationPercent,
		statSetCount = #statSetLabels,
		statSetLabels = statSetLabels,
		hasEmptyBaseFlags = hasEmptyBaseFlags,
	}
end

function M.catalog_skills(args)
	local data = U.build().data
	local query, tag = U.lower(args.query), U.lower(args.tag)
	local maxTier = args.maxTier
	local matches, skills = {}, {}
	for _, gem in pairs(data.gems) do
		local tier = gem.Tier or 0
		if not gem.grantedEffect.support and U.lower(gem.name):find(query, 1, true)
			and matchesTag(gem, tag) and (not maxTier or tier > 0 and tier <= maxTier) then
			table.insert(matches, gem)
		end
	end
	table.sort(matches, function(a, b)
		if a.name == b.name then
			return a.id < b.id
		end
		return a.name < b.name
	end)
	for i = 1, math.min(#matches, args.limit or 20, 100) do
		local gem = matches[i]
		table.insert(skills, describeGem(data, gem, args.gemLevel or math.max(1, gem.Tier or 0)))
	end
	return {
		skills = skills, total = #matches,
		acquisition = "Unknown. A tier or level requirement does not establish availability. Untiered skills may be granted by items or passives.",
	}
end

local function byId(a, b)
	return a.id < b.id
end

local function variantOptions(node)
	local options = {}
	for _, opt in ipairs(node.options or {}) do
		local stats = {}
		for _, line in ipairs(opt.stats or opt.sd or {}) do
			table.insert(stats, U.clean(line))
		end
		table.insert(options, { effectId = opt.effectId, name = U.clean(opt.dn or opt.name), stats = stats })
	end
	return options
end
POBMCP.variantOptions = variantOptions

local function describeNode(id, node, override)
	local active = override or node
	local stats = {}
	for _, line in ipairs(active.sd or {}) do
		table.insert(stats, U.clean(line))
	end
	local row = { id = id, name = active.dn, type = node.type, stats = stats }
	if node.isMultipleChoiceVariant then
		row.isMultipleChoiceVariant = true
		row.variantEffectId = active.variantEffectId
		row.options = variantOptions(node)
	end
	return row
end

function M.catalog_nodes(args)
	local tree = U.build().spec.tree
	local target = U.lower(args.ascendancy)
	for key, entry in pairs(tree.ascendNameMap) do
		local name = entry.ascendClass.name
		if entry.ascendClassId ~= 0 and U.lower(name) == target then
			local nodes = {}
			for id, node in pairs(tree.nodes) do
				local selected = node.isSwitchable and node.options[key] or node
				if selected.ascendancyName == key and selected.type ~= "AscendClassStart" then
					table.insert(nodes, describeNode(id, selected))
				end
			end
			table.sort(nodes, byId)
			return { ascendancy = name, className = entry.class.name, nodes = nodes }
		end
	end
	U.fail("Unknown ascendancy '%s'. Use list_classes for valid names.", args.ascendancy)
end

local function equipment(tab)
	local items = {}
	for _, slot in ipairs(tab.orderedSlots) do
		local item = tab.items[slot.selItemId]
		if item then
			local mods = {}
			for _, kind in ipairs({ "enchant", "rune", "implicit", "explicit", "buff" }) do
				for _, mod in ipairs(item[kind .. "ModLines"] or {}) do
					if item:CheckModLineVariant(mod) then
						table.insert(mods, U.clean(mod.line))
					end
				end
			end
			table.insert(items, { slot = slot.slotName, name = item.name, mods = mods })
		end
	end
	return items
end

function M.catalog_loadout()
	local build = U.build()
	local passives, skills = {}, {}
	local wsCount = build.itemsTab:GetWeaponSetCount()
	local helpers = POBMCP.synergyAuditHelpers
	local usedSlots = 0
	for id, node in pairs(build.spec.allocNodes) do
		local row = describeNode(id, node, build.spec.hashOverrides[id])
		row.allocMode = node.allocMode or 0
		table.insert(passives, row)
	end
	table.sort(passives, byId)
	for index, group in ipairs(build.skillsTab.socketGroupList) do
		if helpers and helpers.classifyGroupSlot(group) then
			usedSlots = usedSlots + 1
		end
		local gems = {}
		for _, gem in ipairs(group.gemList) do
			table.insert(gems, {
				name = gem.nameSpec, level = gem.level, quality = gem.quality,
				enabled = gem.enabled, variantId = gem.gemData and gem.gemData.variantId,
			})
		end
		table.insert(skills, {
			index = index, main = index == build.mainSocketGroup, enabled = group.enabled,
			label = group.displayLabel or group.label, source = group.source,
			includeInFullDPS = not not group.includeInFullDPS,
			weaponSets = helpers and helpers.groupWeaponSets(group, wsCount) or {},
			gems = gems,
		})
	end
	local maxSlots = U.env().player.modDB:Sum("BASE", nil, "SkillSlots")
	return {
		items = equipment(build.itemsTab), passives = passives, skills = skills,
		weaponSet = build.itemsTab.activeItemSet.weaponSet or 1,
		weaponSetCount = wsCount,
		slotUsage = { used = usedSlots, max = maxSlots },
	}
end

return M
