local U, H = POBMCP.util, POBMCP.handlers
local M = {}

local function check(combat)
	local failures, stats = {}, {}
	local build, output = U.build(), combat.states[1].native
	for _, failure in ipairs(combat.floorFailures) do table.insert(failures, failure) end
	local group = build.skillsTab.socketGroupList[build.mainSocketGroup]
	if not group or not group.enabled or not group.includeInFullDPS then
		table.insert(failures, "Missing enabled Full DPS group")
	end
	local problem = U.mainSkillProblem()
	if problem then table.insert(failures, problem) end
	for _, key in ipairs({ "Life", "EnergyShield", "FireResist", "ColdResist", "LightningResist",
		"ChaosResist", "SpiritUnreserved", "ManaUnreserved", "Str", "Dex", "Int", "ReqStr", "ReqDex", "ReqInt",
		"Armour", "Evasion", "PhysicalDamageReduction", "BlockChance", "PhysicalMaximumHitTaken",
		"FireMaximumHitTaken", "ColdMaximumHitTaken", "LightningMaximumHitTaken", "ChaosMaximumHitTaken" }) do
		stats[key] = output[key]
	end
	for _, key in ipairs({ "Str", "Dex", "Int" }) do
		if output[key] < (output["Req" .. key] or 0) then table.insert(failures, key .. " requirement unmet") end
	end
	if output.SpiritUnreserved < 0 then table.insert(failures, "Insufficient spirit") end
	if not combat.sustainKnown then table.insert(failures, "Resource sustain unknown") end
	if combat.sustainedDPS <= 0 then table.insert(failures, "No sustained DPS") end
	return failures, stats
end

function M.generate_measure(args)
	local combat = H.combat_report({ enemy = "boss", floors = args.floors })
	local failures, stats = check(combat)
	local info = H.build_info()
	local points = info.passivePoints
	if points.used > args.points or points.ascendancyUsed > args.ascendancyPoints then
		table.insert(failures, "Exceeded passive budget")
	end
	return { combat = combat, failures = failures, stats = stats, skill = info.mainSkill,
		className = info.className, level = info.level, ascendancy = info.ascendancy, points = points, active = H.loadout_list().active }
end

local exchange = dofile(POBMCP_API_DIR .. "/support_search.lua")

local function selectSupports(args)
	args.supports = nil
	local initial = H.gems_apply(args, true)
	local pool = initial.groups[1].supports
	local best, bestGems, trials = nil, nil, {}
	for mask = 2 ^ #pool - 1, 0, -1 do
		args.supports = {}
		for i, name in ipairs(pool) do
			if bit.band(mask, 2 ^ (i - 1)) ~= 0 then table.insert(args.supports, name) end
		end
		local gems = mask == 2 ^ #pool - 1 and initial or H.gems_apply(args, true)
		local result = M.generate_measure(args)
		local combat = result.combat
		local mana = combat.states[1].sustain.resources.Mana
		table.insert(trials, { supports = args.supports, sustainedDPS = combat.sustainedDPS,
			manaPerSecond = mana and mana.perSecond, burstDPS = combat.burstDPS, feasible = #result.failures == 0 })
		if not best or #result.failures == 0 and (#best.failures > 0 or combat.sustainedDPS >= best.combat.sustainedDPS) then
			best, bestGems = result, gems
		end
	end
	if best.stats.SpiritUnreserved < 0 then
		args.supports = bestGems.groups[1].supports
		best.gems = H.gems_apply(args, true)
		local dps = best.combat.sustainedDPS
		best.supportSearch = { considered = 0, tested = 0, baselineDPS = dps, selectedDPS = dps }
	else
		best = exchange(args, best, bestGems, M.generate_measure)
	end
	best.trials = trials
	return best
end

local reservations = dofile(POBMCP_API_DIR .. "/reservations.lua")
local progress = dofile(POBMCP_API_DIR .. "/progression.lua")(M.generate_measure, selectSupports, reservations)

local function stage(args)
	if args.stage == 1 then
		local class = H.catalog_nodes(args)
		H.build_new({ className = class.className, ascendancy = class.ascendancy, level = args.level,
			name = class.ascendancy .. " - " .. args.skill })
		local build = U.build()
		build.spec.title = args.name
		build.itemsTab.activeItemSet.title = args.name
		build.skillsTab.skillSets[build.skillsTab.activeSkillSetId].title = args.name
		build.configTab.configSets[build.configTab.activeConfigSetId].title = args.name
		build.configTab.input.resistancePenalty = 0
	else
		H.build_set_character({ level = args.level })
		H.loadout_create({ name = args.name, resistancePenalty = args.penalty })
		local tab = U.build().itemsTab
		for _, slot in ipairs(tab.orderedSlots) do
			if slot.selItemId > 0 then slot:SetSelItemId(0) end
		end
		tab:PopulateSlots()
		U.recalc()
	end
	reservations.applySpirit(args)
	H.combat_apply({ enemy = "boss" })
	args.auto = true
	local gear = H.equipment_apply(args)
	args.supports = {}
	H.gems_apply(args, true)
	local passives = H.passives_apply(args)
	if POBMCP.attributeBudget and POBMCP.attributeBudget.rebalance then
		POBMCP.attributeBudget.rebalance(args)
	end
	if not args.deferOptimization and POBMCP.upgradeBases then
		gear = POBMCP.upgradeBases(args, gear)
	end
	local result = selectSupports(args)
	if args.deferOptimization then
		result.equipment = gear
	else
		result = progress(args, result, gear)
	end
	result.passives = passives
	return result
end

function M.generate_stage(args)
	local build, history = U.build(), U.history
	local ok, result = pcall(stage, args)
	if ok then return result end
	U.main().modes.BUILD, U.history = build, history
	error(result, 0)
end

function M.generate_finish(args)
	return U.transaction("finish stage", function()
		args.auto = true
		if POBMCP.upgradeBases then POBMCP.upgradeBases(args) end
		return progress(args, selectSupports(args))
	end, true)
end

local function upgrade(args)
	local gear = H.equipment_apply({ items = { args.item } })
	args.auto = true
	local result = selectSupports(args)
	result.item = gear.items[1]
	return result
end

function M.generate_upgrade(args)
	return U.transaction("try offer", function() return upgrade(args) end, true)
end

return M
