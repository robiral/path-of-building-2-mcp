local U = POBMCP.util
local helpers = dofile(POBMCP_API_DIR .. "/gem_helpers.lua")
POBMCP.enablerSummary = helpers.enablerSummary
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
	if args.stage and not stages[args.stage] then
		U.fail("Expected stage 1 through 7")
	end
	stage = math.min(stage, args.stage or stage)
	return { level = level, maxTier = math.min(stage, 5), slots = sockets[stage] }
end

local function available(gem, support, includeLineage)
	local okTier = (gem.Tier or 0) > 0 and not helpers.isLineage(gem) or includeLineage and helpers.isLineage(gem)
	return okTier and not gem.grantedEffect.hideFromSideBar
		and (gem.grantedEffect.support or false) == support
end

local function resolve(name, support, optional)
	if type(name) ~= "string" or name == "" then
		U.fail("Expected a nonempty gem name or variant ID")
	end
	local match
	for _, gem in pairs(U.build().data.gems) do
		if available(gem, support, support) then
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

local function usableLevel(gem, limit)
	for level = gem.naturalMaxLevel, gem.Tier, -1 do
		local stats = gem.grantedEffect.levels[level]
		local req = stats and stats.levelRequirement
		if req and req <= limit.level then
			local valid = true
			for _, attr in ipairs({ "Str", "Dex", "Int" }) do
				if calcLib.getGemStatRequirement(req, gem["req"..attr], false) > U.output()[attr] then
					valid = false
				end
			end
			if valid then
				return level
			end
		end
	end
end

local function compatible(active, gem, limit)
	local effect = active.grantedEffect or active.eff
	local gemData = active.grantedEffect and active or active.gem
	local lvl1 = gem.grantedEffect.levels[1]
	return (gem.Tier or 0) <= limit.maxTier and ((lvl1 and lvl1.levelRequirement) or 0) <= limit.level
		and calcLib.canGrantedEffectSupportActiveSkill(gem.grantedEffect, {
			activeEffect = { grantedEffect = effect, gemData = gemData }, actor = U.env().player,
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
	local selected, families, candidates = {}, {}, {}
	for i, name in ipairs(selection.supports) do
		local gem = resolve(name, true)
		selected[gem.id], families[gem.gemFamily or gem.id] = true, i
	end
	for _, gem in pairs(U.build().data.gems) do
		if available(gem, true) and not selected[gem.id] and not gem.tags.trigger and not gem.tags.conditional
			and compatible(active, gem, limit) then
			local rank = priority(active, gem)
			if rank then
				table.insert(candidates, { gem = gem, rank = rank, slot = families[gem.gemFamily or gem.id] })
			end
		end
	end
	table.sort(candidates, function(a, b)
		if a.rank ~= b.rank then return a.rank > b.rank end
		if a.gem.Tier ~= b.gem.Tier then return a.gem.Tier > b.gem.Tier end
		return a.gem.id < b.gem.id
	end)
	return candidates
end

function M.gems_supports(args)
	local active, limit = resolve(args.skill, false), bounds(args)
	local matches = {}
	for _, gem in pairs(U.build().data.gems) do
		if available(gem, true, args.includeLineage) and compatible(active, gem, limit)
			and U.lower(gem.name):find(U.lower(args.query), 1, true) then
			local row = helpers.supportRow(gem, args.role)
			if row then table.insert(matches, row) end
		end
	end
	table.sort(matches, function(a, b)
		if a.name == b.name then return a.variantId < b.variantId end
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
	local deps = { resolve = resolve, usableLevel = usableLevel, compatible = compatible, instance = instance }
	local existing = secondary and helpers.findSourceGroup(U.build(), args) or nil
	if existing then
		local first = existing.gemList[1]
		local eff = first.grantedEffect or (first.gemData and first.gemData.grantedEffect)
		local name = (first.nameSpec ~= "" and first.nameSpec) or (first.gemData and first.gemData.name) or (eff and eff.name) or args.skill
		if existing.noSupports and (#(args.supports or {}) > 0 or #(args.socketedSkills or {}) > 0) then U.fail("%s cannot be supported", name) end
		if args.label ~= nil and type(args.label) ~= "string" then U.fail("label must be a string") end
		if args.weaponSets ~= nil then helpers.applyWeaponSets(nil, args.weaponSets) end
		return { _existing = existing, spec = args, gemList = helpers.populateGroupGems(first.gemData, eff, name, first, args, limit, deps) }
	end
	local gem = resolve(args.skill, false)
	local level = args.gemLevel ~= nil and 1 or usableLevel(gem, limit)
	if not level and args.auto then
		local starter = starterFor(gem, limit)
		if not starter then U.fail("No eligible starter for %s with matching weapon requirements", gem.name) end
		table.insert(warnings, gem.name .. " requires more levels or attributes. Using " .. starter.name)
		gem, level = starter, usableLevel(starter, limit)
	end
	if not level then U.fail("%s requires more levels or attributes (tier %d)", gem.name, gem.Tier) end
	local count = args.count or 1
	if type(count) ~= "number" or count < 1 or count % 1 ~= 0 then U.fail("Expected a positive integer skill count") end
	local group = { enabled = true, includeInFullDPS = true, groupCount = count, mainActiveSkill = 1, mainActiveSkillCalcs = 1, gemList = { instance(gem, level) } }
	if args.includeInFullDPS == false or secondary and args.includeInFullDPS ~= true then group.includeInFullDPS = false end
	helpers.applyGroupOptions(group, args, group.gemList[1], limit)
	group.gemList = helpers.populateGroupGems(gem, gem.grantedEffect, gem.name, group.gemList[1], args, limit, deps)
	U.build().skillsTab:ProcessSocketGroup(group)
	return group
end

local function refresh(group)
	U.build().skillsTab:ProcessSocketGroup(group)
	U.recalc()
	return U.output().CombinedDPS or 0
end

local function applied(skill, gemOrEff)
	local target = gemOrEff and (gemOrEff.grantedEffect or gemOrEff)
	for _, effect in ipairs(skill.effectList) do
		if effect.grantedEffect == target then return true end
	end
end

local function optimise(group, limit)
	local active = group.gemList[1].gemData
	local choices, used = {}, {}
	for _, name in ipairs(pool) do
		local gem = resolve(name, true, true)
		if gem and compatible(active, gem, limit) then
			table.insert(choices, gem)
		end
	end
	local score = U.output().CombinedDPS or 0
	while #group.gemList <= limit.slots do
		local best
		for _, gem in ipairs(choices) do
			if not used[gem.gemFamily or gem.id] then
				table.insert(group.gemList, instance(gem, 1))
				local value = refresh(group)
				if value > score and applied(U.env().player.mainSkill, gem) and U.output().SpiritUnreserved >= 0 then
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

local function checkReqAttrs(gi, name)
	if gi.fromTree or gi.fromItem then return end
	for _, attr in ipairs({ "Str", "Dex", "Int" }) do
		if (gi["req" .. attr] or 0) > U.output()[attr] then U.fail("Insufficient %s for %s after recalculation", attr, name) end
	end
end

local function describe(group)
	local first = group.gemList[1]
	local firstEff = first.grantedEffect or (first.gemData and first.gemData.grantedEffect)
	local name = (first.nameSpec ~= "" and first.nameSpec) or (firstEff and firstEff.name) or ""
	checkReqAttrs(first, name)
	local result = {
		skill = name, variantId = first.gemData and first.gemData.variantId or nil, gemLevel = first.level,
		requirements = { level = first.reqLevel or 0, Str = first.reqStr or 0, Dex = first.reqDex or 0, Int = first.reqInt or 0 },
		count = group.groupCount, includeInFullDPS = group.includeInFullDPS, supports = {},
	}
	local groupSkills, mainSkill, sockSkills = {}, nil, {}
	for _, skill in ipairs(U.env().player.activeSkillList or {}) do
		if skill.socketGroup == group then
			table.insert(groupSkills, skill)
			if not mainSkill and (skill.activeEffect.srcInstance == first or skill.activeEffect.grantedEffect == firstEff) then mainSkill = skill end
		end
	end
	if not mainSkill then U.fail("PoB did not enable %s. Check weapon and spirit requirements", name) end
	local activeWS = U.build().itemsTab.activeItemSet.weaponSet or 1
	if mainSkill.activeEffect.statSet.skillFlags.disable and group["set" .. activeWS] ~= false then
		U.fail("Disabled %s: %s", name, mainSkill.disableReason or "check weapon requirements")
	end
	for i = 2, #group.gemList do
		local gi = group.gemList[i]
		local ge = gi.grantedEffect or (gi.gemData and gi.gemData.grantedEffect)
		local gName = (gi.gemData and gi.gemData.name) or gi.nameSpec or (ge and ge.name) or ""
		if ge and not ge.support then
			checkReqAttrs(gi, gName)
			table.insert(sockSkills, gName)
		elseif ge then
			local ok = false
			for _, sk in ipairs(groupSkills) do if applied(sk, ge) then ok = true; break end end
			if not ok then U.fail("Inactive support %s for %s", gName, name) end
			table.insert(result.supports, gName)
		end
	end
	if #sockSkills > 0 or helpers.isMetaEffect(firstEff, first.gemData) then result.socketedSkills = sockSkills end
	helpers.enrichDescription(result, group, first)
	return result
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
	if args.skill == nil and (type(args.addGroups) ~= "table" or #args.addGroups == 0) then
		U.fail("Expected a skill or non-empty addGroups")
	end
	local build, limit, warnings = U.build(), bounds(args), {}
	local mainGroup = args.skill ~= nil and prepare(args, limit, warnings) or nil
	local list = build.skillsTab.socketGroupList
	local groups, index = helpers.mergeGroups(list, build.mainSocketGroup, mainGroup, args.groups,
		args.addGroups, args.preserveSecondary == true, function(spec) return prepare(spec, limit, warnings, true) end)
	build.mainSocketGroup = index
	build.calcsTab.input.skill_number = index
	U.recalc()
	if mainGroup then
		if U.env().player.mainSkill.socketGroup ~= mainGroup then
			U.fail("PoB did not select the requested main skill. Check weapon requirements")
		end
		if args.auto and not args.supports and not U.env().player.mainSkill.activeEffect.statSet.skillFlags.disable then
			optimise(mainGroup, limit)
		end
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
	local mainSkill = U.env().player.mainSkill
	local activeName = mainGroup and selections[1].skill
		or (mainSkill and mainSkill.activeEffect.grantedEffect.name) or (selections[1] and selections[1].skill)
	return {
		skill = activeName, requested = args.skill, groups = selections, warnings = warnings,
		limits = limit, spiritUnreserved = U.output().SpiritUnreserved, combinedDPS = U.output().CombinedDPS,
		acquisition = "Support tier and socket limits are stage estimates. Drops and jeweller's orbs are unverified.",
	}
end

return M
