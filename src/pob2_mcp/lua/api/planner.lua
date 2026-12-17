local U = POBMCP.util
local equip = dofile(POBMCP_API_DIR .. "/planner_items.lua")
local json = require("dkjson")

local function newReport()
	local r = { warnings = {}, assumptions = {}, counts = {}, mappings = {}, losses = {} }
	for _, key in ipairs({ "passives", "actives", "supports", "items" }) do
		r.counts[key], r.counts[key .. "Missing"] = 0, 0
		r.mappings[key], r.losses[key] = {}, {}
	end
	function r.map(key, index, value)
		r.counts[key] = r.counts[key] + 1
		table.insert(r.mappings[key], { index = index, native = value })
	end
	function r.miss(key, index, id, reason)
		r.counts[key .. "Missing"] = r.counts[key .. "Missing"] + 1
		table.insert(r.losses[key], { index = index, id = id, reason = reason })
		table.insert(r.warnings, key .. "[" .. index .. "] " .. id .. " - " .. reason)
	end
	return r
end

local function importTree(spec, source, r)
	local asc = spec.tree.internalAscendNameMap[source.ascendancy]
	if source.ascendancy and not asc then U.fail("Unknown ascendancy %s", source.ascendancy) end
	if not asc then table.insert(r.warnings, "No ascendancy supplied. Check the default class " .. spec.curClassName) end
	local lookup, ids, modes, selected = {}, {}, {}, {}
	for id, node in pairs(spec.nodes) do
		if node.stringId and id < 65536 then lookup[node.stringId] = id end
	end
	local entries = source.passives or {}
	local class = asc and asc.class or spec.curClass
	for i, entry in ipairs(entries) do
		local id = lookup[entry.id]
		local node = spec.nodes[id]
		local mode = entry.weapon_set or 0
		if not node then
			r.miss("passives", i, entry.id, "unknown passive")
		elseif node.type == "ClassStart" and id ~= class.startNodeId
			or node.ascendancyName and (not asc or node.ascendancyName ~= (asc.ascendClass.id or asc.ascendClass.name)) then
			r.miss("passives", i, entry.id, "different class or ascendancy")
		elseif selected[id] and (modes[id] == 0 or mode ~= 0) then
			r.miss("passives", i, entry.id, "duplicate or conflicting allocation")
		else
			if selected[id] then
				r.miss("passives", selected[id], entry.id, "shared allocation takes precedence")
			else
				table.insert(ids, id)
			end
			selected[id], modes[id] = i, mode
		end
	end
	spec:ImportFromNodeList(nil, asc and asc.classId or spec.curClassId, asc and asc.ascendClassId or 0,
		0, ids, modes, {}, {})
	for _, id in ipairs(ids) do
		local i, node = selected[id], spec.allocNodes[id]
		if node then
			spec.nodeNotes[id] = entries[i].additional_text
			r.map("passives", i, { id = id, allocMode = node.allocMode })
		else
			r.miss("passives", i, entries[i].id, "not allocated by PoB")
		end
	end
	table.insert(r.assumptions, "Check passive connectivity, attribute choices, point budgets and campaign rewards. Shared allocations take precedence over duplicate set-specific entries.")
	U.recalc()
end

local function instance(gem, entry, r)
	local text = entry.additional_text or ""
	local hint = tonumber(text:match("^Level (%d+)"))
	local quality = tonumber(text:match(", (%d+)%% Quality")) or 0
	local level = gem.grantedEffect.support and 1 or gem.Tier
	if hint and gem.grantedEffect.levels[hint] then level = hint end
	if hint and level ~= hint or quality > 23 then
		table.insert(r.warnings, "Unsupported level or quality for " .. gem.name)
		if quality > 23 then quality = 0 end
	end
	return { gemId = gem.id, level = level, quality = quality, enabled = true, note = entry.additional_text,
		enableGlobal1 = true, enableGlobal2 = false, count = 1, corrupted = false, corruptLevel = 0,
		statSet = { index = 1 }, statSetCalcs = { index = 1 } }
end

local function compatible(active, gem)
	local effect = active.grantedEffect
	return calcLib.canGrantedEffectSupportActiveSkill(gem.grantedEffect, {
		activeEffect = { grantedEffect = effect, gemData = active }, actor = U.env().player,
		skillTypes = effect.skillTypes, minionSkillTypes = effect.minionSkillTypes,
	})
end

local function addSupports(group, active, gems, entry, index, r)
	local families = {}
	for j, value in ipairs(entry.support_skills or {}) do
		local support = type(value) == "string" and { id = value } or value
		local gem = gems[support.id]
		local key = index .. "." .. j
		local family = gem and (gem.gemFamily or gem.id)
		if not group or not gem or not gem.grantedEffect.support or families[family]
			or #group.gemList > 5 or not compatible(active, gem) then
			r.miss("supports", key, support.id, group and "unknown, duplicate or incompatible support" or "missing active")
		else
			families[family] = true
			table.insert(group.gemList, instance(gem, support, r))
			r.map("supports", key, gem.id)
		end
	end
end

local function importSkills(build, args, r)
	local gems, groups = {}, build.skillsTab.socketGroupList
	for _, gem in pairs(build.data.gems) do
		if gem.gameId and (gem.Tier or 0) > 0 and not gem.grantedEffect.hideFromSideBar then
			gems[gem.gameId] = gem
		end
	end
	local main
	for i, entry in ipairs(args.build.skills or {}) do
		local gem, group = gems[entry.id]
		if gem and not gem.grantedEffect.support then
			group = { enabled = not gem.tags.persistent, includeInFullDPS = false, groupCount = 1,
				mainActiveSkill = 1, mainActiveSkillCalcs = 1, gemList = { instance(gem, entry, r) } }
			if not group.enabled then table.insert(r.warnings, gem.name .. " left disabled pending spirit review") end
			r.map("actives", i, gem.id)
		else
			r.miss("actives", i, entry.id, "unknown or source-granted skill, not socketed")
		end
		addSupports(group, gem, gems, entry, i, r)
		if group then
			build.skillsTab:ProcessSocketGroup(group)
			table.insert(groups, group)
			if group.enabled and not main and (not args.mainSkill or U.lower(gem.name) == U.lower(args.mainSkill)
				or entry.id == args.mainSkill) then main = #groups end
		end
	end
	if args.mainSkill and not main then U.fail("No enabled planner skill %s", args.mainSkill) end
	if main then
		groups[main].includeInFullDPS = true
		build.mainSocketGroup, build.calcsTab.input.skill_number = main, main
	end
	U.recalc()
	if main and U.env().player.mainSkill.socketGroup ~= groups[main] then U.fail("PoB changed the selected skill") end
	table.insert(r.assumptions, "Unspecified gems use their minimum tier level, supports level 1 and zero quality. Check sockets, attributes and level intervals.")
end

local function plannerImport(args)
	local source, r = args.build, newReport()
	POBMCP.handlers.build_new({ name = source.name, level = args.level })
	local build = U.build()
	importTree(build.spec, source, r)
	equip(build, source.inventory_slots or {}, r)
	importSkills(build, args, r)
	for _, warning in ipairs(U.warnings()) do table.insert(r.warnings, warning) end
	build.notesTab.controls.edit:SetText(table.concat(r.assumptions, "\n") .. "\n" ..
		table.concat(r.warnings, "\n") .. "\nBuildPlanner\n" .. json.encode(source))
	r.map, r.miss = nil, nil
	return r
end

return { planner_import = plannerImport }
