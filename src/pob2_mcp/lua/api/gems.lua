local U = POBMCP.util
local guard = dofile(POBMCP_API_DIR .. "/support_guard.lua")
POBMCP.supportGuard = guard
local attrBudget = POBMCP.attributeBudget or dofile(POBMCP_API_DIR .. "/attribute_budget.lua")
POBMCP.attributeBudget = attrBudget
local M = {}
local stages = { 12, 25, 38, 50, 60, 65, 90 }
local sockets = { 2, 2, 3, 3, 4, 4, 5 }
local pool = {
	"Rapid Casting I", "Rapid Casting II", "Controlled Destruction", "Considered Casting",
	"Rapid Attacks I", "Rapid Attacks II", "Elemental Armament I", "Elemental Armament II",
	"Lightning Attunement", "Cold Attunement", "Fire Attunement", "Heft",
	"Heavy Projectiles I", "Heavy Projectiles II", "Elemental Focus",
	"Lightning Mastery", "Fire Mastery", "Cold Mastery", "Chaos Mastery", "Physical Mastery",
}

local function bounds(args)
	local level = U.build().characterLevel
	if args.level and args.level ~= level then
		U.fail("Set the character level to %s before selecting gems", args.level)
	end
	local stage = 1
	while stage < 7 and level > stages[stage] do
		stage = stage + 1
	end
	if args.stage ~= nil and (type(args.stage) ~= "number" or args.stage % 1 ~= 0 or args.stage < 1 or args.stage > 10) then
		U.fail("Expected stage 1 through 10")
	end
	stage = math.min(stage, math.min(args.stage or stage, 7))
	local slots = args.maxSockets ~= nil and args.maxSockets or sockets[stage]
	if type(slots) ~= "number" or slots % 1 ~= 0 or slots < 0 or slots > 5 then
		U.fail("Expected maxSockets 0 through 5")
	end
	return { level = level, maxTier = math.min(stage, 5), slots = slots }
end

local function available(gem, support)
	return (gem.Tier or 0) > 0 and not gem.grantedEffect.hideFromSideBar
		and (gem.grantedEffect.support or false) == support
end

local function resolve(name, support, optional)
	if type(name) ~= "string" or name == "" then
		U.fail("Expected a nonempty gem name or variant ID")
	end
	local match
	for _, gem in pairs(U.build().data.gems) do
		if available(gem, support) then
			if gem.variantId == name or gem.id == name then
				return gem
			end
			if U.lower(gem.name) == U.lower(name) then
				if match then
					if optional then return nil end
					U.fail("Ambiguous gem %s, specify a variant ID", name)
				end
				match = gem
			end
		end
	end
	if not match and not optional then
		U.fail("Unknown or untiered gem %s", tostring(name))
	end
	return match
end

local function usableLevel(gem, limit, secondary)
	return attrBudget.usableLevel(gem, limit, secondary)
end

local function compatible(active, gem, limit)
	local effect = active.grantedEffect
	return gem.Tier <= limit.maxTier and gem.grantedEffect.levels[1].levelRequirement <= limit.level
		and calcLib.canGrantedEffectSupportActiveSkill(gem.grantedEffect, {
			activeEffect = { grantedEffect = effect, gemData = active }, actor = U.env().player,
			skillTypes = effect.skillTypes, minionSkillTypes = effect.minionSkillTypes,
		})
end

local function priority(active, gem)
	local matches, generic = 0, true
	for tag in pairs(gem.tags) do
		if tag ~= "support" then
			generic = false
			if active.tags[tag] then matches = matches + 1 end
		end
	end
	if not generic and matches == 0 then return end
	local stats = gem.grantedEffect.statSets[1].constantStats
	for _, stat in ipairs(stats or {}) do
		if stat[1]:find("cost") and stat[2] < 0 or stat[1]:find("damage") and stat[2] > 0 then
			return matches + 4
		end
	end
	return matches
end

function POBMCP.supportCandidates(selection, limit)
	local active = resolve(selection.variantId or selection.skill, false)
	local selected, families, candidates, excludedTraps = {}, {}, {}, {}
	for i, name in ipairs(selection.supports) do
		local gem = resolve(name, true)
		selected[gem.id], families[gem.gemFamily or gem.id] = true, i
	end
	for _, gem in pairs(U.build().data.gems) do
		if available(gem, true) and not selected[gem.id] and not gem.tags.trigger and not gem.tags.conditional
			and compatible(active, gem, limit) then
			local rank = priority(active, gem)
			if rank then
				local trap = guard.trapReason(active, gem)
				if trap then
					table.insert(excludedTraps, { name = gem.name, reason = trap })
				else
					table.insert(candidates, { gem = gem, rank = rank, slot = families[gem.gemFamily or gem.id] })
				end
			end
		end
	end
	table.sort(candidates, function(a, b)
		if a.rank ~= b.rank then return a.rank > b.rank end
		if a.gem.Tier ~= b.gem.Tier then return a.gem.Tier > b.gem.Tier end
		return a.gem.id < b.gem.id
	end)
	table.sort(excludedTraps, function(a, b) return a.name < b.name end)
	return candidates, excludedTraps
end

function M.gems_supports(args)
	local active, limit = resolve(args.skill, false), bounds(args)
	local matches = {}
	for _, gem in pairs(U.build().data.gems) do
		if available(gem, true) and compatible(active, gem, limit)
			and U.lower(gem.name):find(U.lower(args.query), 1, true) then
			table.insert(matches, {
				name = gem.name, variantId = gem.variantId, tier = gem.Tier,
				family = gem.gemFamily, description = gem.grantedEffect.description,
				qol = guard.qolTag(gem), trap = guard.trapReason(active, gem),
			})
		end
	end
	table.sort(matches, function(a, b)
		if a.name == b.name then
			return a.variantId < b.variantId
		end
		return a.name < b.name
	end)
	return { skill = active.name, supports = U.limit(matches, args.limit or 100), total = #matches, limits = limit }
end

local function instance(gem, level)
	return {
		gemId = gem.id, level = level, quality = 0, enabled = true, enableGlobal1 = true,
		corruptLevel = 0, corrupted = false,
		enableGlobal2 = false, count = 1, statSet = { index = 1 }, statSetCalcs = { index = 1 },
	}
end

local function starterFor(gem, limit)
	if not gem.tags.attack then
		return resolve("Spark", false)
	end
	local starter
	for _, candidate in pairs(U.build().data.gems) do
		if candidate.Tier == 1 and candidate.tags.attack and candidate.weaponRequirements == gem.weaponRequirements
			and available(candidate, false) and usableLevel(candidate, limit) then
			if candidate.name == "Lightning Arrow" then
				return candidate
			end
			if not starter or candidate.id < starter.id then
				starter = candidate
			end
		end
	end
	return starter
end

local function prepare(args, limit, warnings, secondary)
	local isSecondary = args.includeInFullDPS == false or (secondary and args.includeInFullDPS ~= true)
	local gem = resolve(args.skill, false)
	local level = usableLevel(gem, limit, isSecondary)
	if not level and args.auto then
		local starter = starterFor(gem, limit)
		if not starter then
			U.fail("No eligible starter for %s with matching weapon requirements", gem.name)
		end
		table.insert(warnings, gem.name .. " requires more levels or attributes. Using " .. starter.name)
		gem = starter
		level = usableLevel(gem, limit, isSecondary)
	end
	if not level then
		U.fail("%s requires more levels or attributes (tier %d)", gem.name, gem.Tier)
	end
	local count = args.count or 1
	if type(count) ~= "number" or count < 1 or count % 1 ~= 0 then
		U.fail("Expected a positive integer skill count")
	end
	local group = {
		enabled = true, includeInFullDPS = not isSecondary, groupCount = count,
		mainActiveSkill = 1, mainActiveSkillCalcs = 1, gemList = { instance(gem, level) },
	}
	local families = {}
	for _, name in ipairs(args.supports or {}) do
		local support = resolve(name, true)
		local family = support.gemFamily or support.id
		if families[family] or #group.gemList > limit.slots or not compatible(gem, support, limit) then
			U.fail("Incompatible, duplicate or gated support %s for %s", name, gem.name)
		end
		local trap = guard.trapReason(gem, support)
		if trap then table.insert(warnings, support.name .. ": " .. trap) end
		families[family] = true
		table.insert(group.gemList, instance(support, 1))
	end
	U.build().skillsTab:ProcessSocketGroup(group)
	return group
end

local function refresh(group)
	U.build().skillsTab:ProcessSocketGroup(group)
	U.recalc()
	return U.output().CombinedDPS or 0
end

local function applied(skill, gem)
	for _, effect in ipairs(skill.effectList) do
		if effect.grantedEffect == gem.grantedEffect then
			return true
		end
	end
end

local function optimise(group, limit)
	local active = group.gemList[1].gemData
	local choices, used = {}, {}
	for _, name in ipairs(pool) do
		local gem = resolve(name, true, true)
		if gem and compatible(active, gem, limit) and not guard.trapReason(active, gem) then
			table.insert(choices, gem)
		end
	end
	local score = U.output().CombinedDPS or 0
	while #group.gemList <= limit.slots do
		local best
		for _, gem in ipairs(choices) do
			if not used[gem.gemFamily or gem.id] and attrBudget.fitsSupport(U.build(), gem, U.output()) then
				table.insert(group.gemList, instance(gem, 1))
				local value = refresh(group)
				if value > score and applied(U.env().player.mainSkill, gem) and U.output().SpiritUnreserved >= 0
					and attrBudget.meetsAttrs(U.output()) then
					best, score = gem, value
				end
				table.remove(group.gemList)
			end
		end
		if not best then
			break
		end
		used[best.gemFamily or best.id] = true
		table.insert(group.gemList, instance(best, 1))
	end
	refresh(group)
end

local function describe(group)
	local first = group.gemList[1]
	for _, attr in ipairs({ "Str", "Dex", "Int" }) do
		if first["req"..attr] > U.output()[attr] then
			U.fail("Insufficient %s for %s after recalculation", attr, first.nameSpec)
		end
	end
	local result = {
		skill = first.nameSpec, variantId = first.gemData.variantId, gemLevel = first.level,
		requirements = { level = first.reqLevel, Str = first.reqStr, Dex = first.reqDex, Int = first.reqInt },
		count = group.groupCount, includeInFullDPS = group.includeInFullDPS, supports = {},
	}
	for _, skill in ipairs(U.env().player.activeSkillList) do
		if skill.socketGroup == group and skill.activeEffect.grantedEffect == first.gemData.grantedEffect then
			if skill.activeEffect.statSet.skillFlags.disable then
				U.fail("Disabled %s: %s", result.skill, skill.disableReason or "check weapon requirements")
			end
			for i = 2, #group.gemList do
				local support = group.gemList[i].gemData
				if not applied(skill, support) then
					U.fail("Inactive support %s for %s", support.name, result.skill)
				end
				table.insert(result.supports, support.name)
			end
			return result
		end
	end
	U.fail("PoB did not enable %s. Check weapon and spirit requirements", result.skill)
end

local function socketGroup(build, index)
	local group = build.skillsTab.socketGroupList[index]
	if not group or not group.enabled then U.fail("Unknown or disabled socket group %s", tostring(index)) end
	return group
end

function M.skill_stats(args)
	local build = U.build()
	local index = args.group or build.mainSocketGroup
	local group = socketGroup(build, index)
	local calcs = build.calcsTab.calcs
	local env = calcs.initEnv(build, "CALCULATOR", { mainSocketGroup = index, weaponSet = group.usingSkillSet })
	calcs.perform(env)
	local skill = env.player.mainSkill
	if skill.socketGroup ~= group then U.fail("No active skill for group %d", index) end
	local output = env.player.output
	local values, missing = {}, {}
	for _, key in ipairs(args.stats or { "CombinedDPS", "AverageDamage", "TotalDotDPS", "ManaCost", "Speed" }) do
		if type(output[key]) == "number" then values[key] = output[key] else table.insert(missing, key) end
	end
	return { group = index, skill = skill.activeEffect.grantedEffect.name, values = values, missing = missing,
		disabled = skill.activeEffect.statSet.skillFlags.disable or false, reason = skill.disableReason }
end

function M.skill_select(args)
	local build = U.build()
	local group = socketGroup(build, args.group)
	return U.mutate("select main skill", function()
		U.build().mainSocketGroup = args.group
		return { group = args.group, label = group.displayLabel or group.label }
	end, true)
end

function M.gems_apply(args, deferSpiritCheck)
	local build, limit, warnings = U.build(), bounds(args), {}
	local groups = { prepare(args, limit, warnings) }
	for _, spec in ipairs(args.groups or {}) do
		table.insert(groups, prepare(spec, limit, warnings, true))
	end
	local list = build.skillsTab.socketGroupList
	local index = not args.groups and list[build.mainSocketGroup] and not list[build.mainSocketGroup].source
		and build.mainSocketGroup or 1
	for i = #list, 1, -1 do
		if not list[i].source and (args.groups or i == build.mainSocketGroup) then
			table.remove(list, i)
		end
	end
	for i, group in ipairs(groups) do
		table.insert(list, index + i - 1, group)
	end
	build.mainSocketGroup = index
	build.calcsTab.input.skill_number = index
	U.recalc()
	if U.env().player.mainSkill.socketGroup ~= groups[1] then
		U.fail("PoB did not select the requested main skill. Check weapon requirements")
	end
	if args.auto and not args.supports and not U.env().player.mainSkill.activeEffect.statSet.skillFlags.disable then
		optimise(groups[1], limit)
	end
	if not deferSpiritCheck and U.output().SpiritUnreserved < 0 then
		U.fail("Insufficient spirit for selected skills")
	end
	if U.output().SpiritReserved > 0 then
		table.insert(warnings, "Confirm campaign spirit rewards. PoB uses the configured spirit total.")
	end
	local selections = {}
	for _, group in ipairs(groups) do
		table.insert(selections, describe(group))
	end
	for _, warning in ipairs(U.warnings()) do
		table.insert(warnings, warning)
	end
	return {
		skill = selections[1].skill, requested = args.skill, groups = selections, warnings = warnings,
		limits = limit, spiritUnreserved = U.output().SpiritUnreserved, combinedDPS = U.output().CombinedDPS,
		acquisition = "Support tier and socket limits are stage estimates. Drops and jeweller's orbs are unverified.",
	}
end

return M
