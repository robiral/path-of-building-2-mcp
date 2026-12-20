local U = POBMCP.util
local contact = dofile(POBMCP_API_DIR .. "/bleed_contact.lua")
local quality = "non_skill_base_all_damage_%_to_gain_as_physical_if_used_from_readied"
local area = "perforate_area_of_effect_+%_final_with_two_handed_weapon"
local M = {}

local function measure(env)
	local skill, out = env.player.mainSkill, env.player.output
	local effect = skill.activeEffect
	local flags = effect.statSet.skillFlags
	local row = {
		skill = effect.grantedEffect.name, group = env.mainSocketGroup, weaponSet = env.weaponSet,
		statSet = effect.statSet.index, part = effect.statSet.statSet.label, quality = effect.quality,
		melee = not not flags.melee, area = not not flags.area, supports = {},
		readied = not not env.modDB:GetCondition("Readied"),
		twoHanded = not not env.modDB:GetCondition("UsingTwoHandedWeapon"),
		finalStrike = not not skill.skillModList:GetCondition("FinalStrike", skill.skillCfg),
		enemyBleeding = not not env.enemyDB:GetCondition("Bleeding"),
		enemyMoving = not not env.enemyDB:GetCondition("Moving"),
		bleedCountOverride = env.enemyDB:Sum("BASE", nil, "Multiplier:BleedStacks"),
		stackLimitOverride = skill.skillModList:Override(skill.skillCfg, "BleedStacksMax"),
	}
	for _, support in ipairs(skill.effectList) do
		if support.grantedEffect.support then table.insert(row.supports, support.grantedEffect.name) end
	end
	for key in ([[
FullDPS CombinedDPS TotalDPS AverageDamage AverageHit HitChance CritChance CritMultiplier Speed HitSpeed HitTime
BleedDPS TotalBleedDPS BleedStackPotential BleedStacksMax BleedRollAverage BleedDuration BleedChancePerHit
BleedMagnitudeEffect BleedUnmitigatedDamage ManaCost LifeCost ESCost RageCost ManaUnreserved ManaRegen
Armour Evasion AreaOfEffectMod AreaOfEffectRadius
]]):gmatch("%S+") do
		row[key] = out[key]
	end
	if row.CritChance and row.BleedStackPotential and not flags.weapon2Attack then
		row.derivedBleedCritPercent = 100 * (1 - (1 - row.CritChance / 100) ^ math.max(row.BleedStackPotential, 1))
	end
	return row
end

local function selectGem(build, args)
	local selected, gem
	for i, group in ipairs(build.skillsTab.socketGroupList) do
		if group.enabled and (not args.group or args.group == i) then
			for _, candidate in ipairs(group.gemList) do
				if candidate.enabled and candidate.skillId == "PerforatePlayer" and candidate.gemData then
					if gem then U.fail("Ambiguous Perforate. Specify a unique group") end
					selected, gem = i, candidate
				end
			end
		end
	end
	if not gem then U.fail("Expected an enabled Perforate gem in the requested group") end
	local group = build.skillsTab.socketGroupList[selected]
	local set = args.weaponSet or build.skillsTab:GetSocketGroupWeaponSet(group)
	if set > build.itemsTab:GetWeaponSetCount() or group["set" .. set] == false then
		U.fail("Unavailable Perforate weapon set")
	end
	build.itemsTab.activeItemSet.weaponSet = set
	build.mainSocketGroup = selected
	gem.gemData = copyTableSafe(gem.gemData, false, true)
	gem.grantedEffect = gem.gemData.grantedEffect
	local drill = gem.grantedEffect.statSets[2]
	if not drill or drill.label ~= "Drill" then U.fail("Unsupported Perforate data") end
	gem.statSet = { PerforatePlayer = 2 }
	return drill, set
end

local function addMapping(map, key, name, kind, condition)
	if map[key] then return false end
	map[key] = { { name = name, type = kind, flags = 0, keywordFlags = 0,
		{ type = "Condition", var = condition } } }
	return true
end

local function correct(drill)
	local stats = {}
	for _, stat in ipairs(drill.constantStats) do stats[stat[1]] = stat[2] end
	local frequency = stats.perforate_drill_hit_frequency_ms
	if not frequency or frequency <= 0 then U.fail("Missing Drill frequency") end
	local flags = drill.baseFlags
	flags.attack, flags.area = true, true
	flags.melee = true
	return {
		frequencyMs = frequency, nativeBleedMore = stats["active_skill_bleeding_effect_+%_final"],
		readiedMappingAdded = addMapping(drill.statMap, quality, "DamageGainAsPhysical", "BASE", "Readied"),
		areaMappingAdded = addMapping(drill.statMap, area, "AreaOfEffect", "MORE", "UsingTwoHandedWeapon"),
		twoHandedAreaMore = stats[area],
	}
end

local function stanceBuff(env, effects)
	local nodes = env.allocNodes
	local source, buffs
	if effects.master then
		if not (nodes[23537] and nodes[43370] and nodes[55483]) or effects.champion then
			U.fail("Master requires all three nodes and replaces both Champions")
		end
		source = "Tree:55483"
		buffs = { BleedFaster = 15, Speed = 15, Armour = 30, Evasion = 30 }
	else
		if not nodes[23537] then U.fail("Champion requires node 23537") end
		source = "Tree:23537"
		buffs = { BleedFaster = 10, Armour = 30 }
	end
	for _, name in ipairs({ "BleedFaster", "Armour", "Evasion", "ArmourAndEvasion", "Speed" }) do
		local expected = name == "ArmourAndEvasion" and buffs.Armour or buffs[name]
		for _, mod in ipairs(env.modDB.mods[name] or {}) do
			local origin = mod.source or ""
			local custom = origin:match("^Custom") and expected and mod.value == expected
			if mod.type == "INC" and (origin == "Tree:23537" or origin == "Tree:43370" or origin == "Tree:55483" or custom) then
				U.fail("Potential duplicate stance modifier for %s", name)
			end
		end
	end
	for name, value in pairs(buffs) do env.modDB:NewMod(name, "INC", value, source) end
	effects.stanceModifiers = buffs
end

local function calculate(build, set, effects)
	local calcs = build.calcsTab.calcs
	local env = calcs.initEnv(build, "CALCULATOR", { mainSocketGroup = build.mainSocketGroup, weaponSet = set })
	local skill = env.player.mainSkill
	if skill.socketGroup ~= build.skillsTab.socketGroupList[build.mainSocketGroup]
		or skill.activeEffect.grantedEffect.id ~= "PerforatePlayer" or skill.activeEffect.statSet.index ~= 2
		or skill.activeEffect.statSet.skillFlags.disable then U.fail("PoB could not select Perforate Drill") end
	if effects then
		skill.skillData.hitTimeOverride = effects.frequencyMs / 1000
		if effects.champion or effects.master then stanceBuff(env, effects) end
	end
	calcs.perform(env)
	return measure(env)
end

local function compare(args, report)
	POBMCP.handlers.build_load_xml(POBMCP.handlers.build_export())
	local build = U.build()
	build.skillsTab:UpdateGlobalGemCountAssignments()
	local drill, set = selectGem(build, args)
	local tab = build.configTab
	report.inheritedApplications = tab.input.multiplierBleedsOnEnemy
	report.nativeDrill = calculate(build, set)
	if args.readied ~= nil then
		if type(args.readied) ~= "boolean" then U.fail("Expected boolean readied") end
		tab.input.conditionReadied = args.readied
	end
	local effects = correct(drill)
	effects.champion = args.bloodStanceWithin8s or false
	effects.master = args.masterOfTheArena or false
	report.corrections = effects
	local function recalc(count)
		tab.input.multiplierBleedsOnEnemy = count
		tab:BuildModList()
		local row = calculate(build, set, effects)
		if row.BleedStacksMax ~= 1 or (row.stackLimitOverride or 1) ~= 1
			or (row.BleedDPS or 0) <= 0 or (row.BleedDuration or 0) <= 0 then
			U.fail("Requires a damaging single-stack bleed")
		end
		if row.bleedCountOverride ~= (count or 0)
			or count and math.abs(row.BleedStackPotential * row.BleedStacksMax - count) > 0.000001 then
			U.fail("PoB ignored the requested bleed count")
		end
		return row
	end
	report.automatic = recalc(nil)
	local cache = {}
	local function probe(count)
		if not cache[count] then cache[count] = recalc(count) end
		return cache[count]
	end
	report.single = probe(1)
	report.probes = {}
	for _, count in ipairs(args.applications or {}) do
		table.insert(report.probes, { applications = count, result = probe(count) })
	end
	report.estimate = contact.estimate(args, effects.frequencyMs / 1000, report.automatic, probe)
end

function M.bleed_report(args)
	contact.validate(args)
	local build, history = U.build(), U.history
	local report = {
		configured = measure(U.env()),
		assumptions = "Automatic assumes continuous Drill contact. Probes fix successful applications with one damaging bleed.",
		gaps = { "Drill excludes Final Strike and its Ancestral Crescendo bonus.",
			"No inferred movement, banner, Squire, stance uptime, secondary hits or contact duration." },
	}
	local ok, err = pcall(compare, args, report)
	U.main().modes.BUILD, U.history = build, history
	build.itemsTab:PopulateSlots()
	build.skillsTab:UpdateGlobalGemCountAssignments()
	U.recalc()
	if not ok then error(err, 0) end
	return report
end

return M
