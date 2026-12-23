local U = POBMCP.util
local gapsGroups = dofile(POBMCP_API_DIR .. "/gaps_groups.lua")
local M = {}

local FLAG_CHECKS = {
	{ label = "Melee", types = { SkillType.Melee }, modFlag = ModFlag.Melee, baseFlag = "melee" },
	{ label = "Area", types = { SkillType.Area }, modFlag = ModFlag.Area, baseFlag = "area" },
	{ label = "Projectile", types = { SkillType.Projectile }, modFlag = ModFlag.Projectile, baseFlag = "projectile" },
	{ label = "Spell", types = { SkillType.Spell }, modFlag = ModFlag.Spell, baseFlag = "spell" },
	{ label = "Trap", types = { SkillType.Trapped, SkillType.ThrowsTrap, SkillType.TriggeredByTrap }, modFlag = ModFlag.Trap, keywordFlag = KeywordFlag.Trap, baseFlag = "trap" },
	{ label = "Totem", types = { SkillType.SummonsTotem, SkillType.UsedByTotem }, keywordFlag = KeywordFlag.Totem, baseFlag = "totem" },
	{ label = "Channelling", types = { SkillType.Channel }, skillFlag = "channelling" },
}

local ENGINE_META_STATS = {
	["base_deal_no_damage"] = true, ["base_deal_no_damage_over_time"] = true,
	["skill_desired_amount_override"] = true, ["skill_specific_stat_description_mode"] = true,
	["is_area_damage"] = true, ["base_is_projectile"] = true,
	["movement_speed_acceleration_+%_per_second_while_performing_action"] = true,
	["movement_speed_while_performing_action_locked_duration_%"] = true,
	["demon_transformation_cooldown_does_not_tick"] = true,
}

local function addGap(gaps, code, severity, subject, summary, detail)
	gaps[#gaps + 1] = { code = code, severity = severity, subject = subject, summary = summary, detail = detail }
end

-- WHY: PoB2 statSet.statMap uses a mutating __index metatable; rawget preserves zero-mutation inspection.
local function lookupStatMap(set, ge, globalMap, key)
	local map = set and set.statMap and rawget(set.statMap, key)
	if map ~= nil then return map end
	return (ge and ge.statMap and rawget(ge.statMap, key)) or (globalMap and globalMap[key])
end

local function eachSupport(skill, fn)
	for _, eff in ipairs(skill and skill.effectList or {}) do
		if eff.grantedEffect and eff.grantedEffect.support then fn(eff, eff.grantedEffect) end
	end
end

local function visitMods(list, fn)
	for _, entry in ipairs(list or {}) do
		if type(entry) == "table" then if entry.name then fn(entry) else visitMods(entry, fn) end end
	end
end

local function dealsNoDamage(set)
	for _, key in ipairs(set and set.stats or {}) do if key == "base_deal_no_damage" then return true end end
	for _, stat in ipairs(set and set.constantStats or {}) do if stat[1] == "base_deal_no_damage" then return true end end
	return false
end

local function damagingBaseFlags(active, ge)
	local effects = { ge }
	for _, eff in ipairs(active and active.gemData and active.gemData.grantedEffectList or {}) do
		if eff and eff ~= ge and not eff.support and not eff.hideFromSideBar then effects[#effects + 1] = eff end
	end
	local present, hasPopulated = {}, false
	for _, eff in ipairs(effects) do
		for _, set in ipairs(eff.statSets or {}) do
			if not dealsNoDamage(set) and next(set.baseFlags or {}) ~= nil then
				hasPopulated = true
				for key, enabled in pairs(set.baseFlags) do if enabled then present[key] = true end end
			end
		end
	end
	return hasPopulated and present or nil
end

local function checkEmptyBaseFlags(skill, active, ge, globalMap, gaps)
	local wrap = active.statSet
	local statSet = wrap and wrap.statSet
	if not statSet or next(statSet.baseFlags or {}) ~= nil then return end
	local skillTypes, skillFlags, cfg = ge.skillTypes or skill.skillTypes or {}, wrap.skillFlags or {}, skill.skillCfg or {}
	local cfgFlags, cfgKeys, declared, missing, missingChecks = cfg.flags or 0, cfg.keywordFlags or 0, {}, {}, {}
	local damagingFlags = dealsNoDamage(statSet) and damagingBaseFlags(active, ge) or nil
	for _, check in ipairs(FLAG_CHECKS) do
		local matched = false
		for _, st in ipairs(check.types) do if st and skillTypes[st] then matched = true break end end
		if matched then
			declared[#declared + 1] = check.label
			local isMissing
			if damagingFlags and check.baseFlag then
				isMissing = not damagingFlags[check.baseFlag]
			else
				isMissing = (check.modFlag and AND64(cfgFlags, check.modFlag) == 0)
					or (check.keywordFlag and AND64(cfgKeys, check.keywordFlag) == 0)
					or (check.skillFlag and not skillFlags[check.skillFlag])
			end
			if isMissing then
				missing[#missing + 1], missingChecks[#missingChecks + 1] = check.label, check
			end
		end
	end
	if #missing == 0 then return end
	local affected, names = {}, {}
	eachSupport(skill, function(_, sge)
		local broken, seen = {}, {}
		local function inspectMod(mod)
			for _, check in ipairs(missingChecks) do
				local hit = (check.modFlag and mod.flags and AND64(mod.flags, check.modFlag) ~= 0)
					or (check.keywordFlag and mod.keywordFlags and AND64(mod.keywordFlags, check.keywordFlag) ~= 0)
				if hit and not seen[check.label] then seen[check.label], broken[#broken + 1] = true, check.label end
			end
		end
		for _, set in ipairs(sge.statSets or {}) do
			visitMods(set.baseMods, inspectMod)
			for _, item in ipairs(set.constantStats or {}) do visitMods(lookupStatMap(set, sge, globalMap, item[1]), inspectMod) end
			for _, key in ipairs(set.stats or {}) do visitMods(lookupStatMap(set, sge, globalMap, key), inspectMod) end
		end
		if #broken > 0 then affected[#affected + 1], names[#names + 1] = { name = sge.name, id = sge.id, missingFlags = broken }, sge.name end
	end)
	local suffix = #names > 0 and (" (breaks supports: " .. table.concat(names, ", ") .. ")") or ""
	if #missing > 0 then
		addGap(gaps, "empty_base_flags", "high", ge.name,
			ge.name .. " has empty baseFlags in PoB2 and drops " .. table.concat(missing, "/") .. " scaling" .. suffix,
			{ skillId = ge.id, statSet = statSet.label, declaredSkillTypes = declared, missingFlags = missing, affectedSupports = affected })
	end
end

local function checkMissingFinalStrike(skill, ge, gaps)
	local skillTypes = skill.skillTypes or ge.skillTypes
	if not (skillTypes and skillTypes[SkillType.PerformsFinalStrike]) then return end
	for _, set in ipairs(ge.statSets or {}) do
		local base = set.baseFlags
		if (base and (base.finalStrike or base.is_final_strike)) or (set.statMap and rawget(set.statMap, "is_final_strike") ~= nil) then return end
		for _, key in ipairs(set.stats or {}) do if key == "is_final_strike" then return end end
		for _, entry in ipairs(set.constantStats or {}) do if entry[1] == "is_final_strike" then return end end
		for _, mod in ipairs(set.baseMods or {}) do if type(mod) == "table" and mod.name == "Condition:FinalStrike" then return end end
	end
	local affected = {}
	eachSupport(skill, function(_, sge)
		for _, req in ipairs(sge.requireSkillTypes or {}) do
			if req == SkillType.PerformsFinalStrike then affected[#affected + 1] = sge.name break end
		end
	end)
	local extra = #affected > 0 and (" (blocks: " .. table.concat(affected, ", ") .. ")") or ""
	addGap(gaps, "missing_final_strike", #affected > 0 and "high" or "medium", ge.name,
		ge.name .. " declares PerformsFinalStrike but no statSet sets is_final_strike" .. extra,
		{ skillId = ge.id, statSetCount = #(ge.statSets or {}), affectedSupports = affected })
end

--- Modifier lines PoB did not parse on an allocated passive node.
function M.unparsedLines(spec, id)
	local raw = spec and spec.allocNodes and spec.allocNodes[id]
	local node = (spec and spec.hashOverrides and spec.hashOverrides[id]) or raw
	local unparsed = {}
	if not (node and node.mods and node.sd and node.type ~= "ClassStart" and node.type ~= "AscendClassStart") then
		return unparsed
	end
	for i, mod in ipairs(node.mods) do
		local line = not mod.combined and not mod.isVariantName and U.clean(node.sd[i] or "") or ""
		local hasExtra = type(mod.extra) == "string" and mod.extra:match("%S") ~= nil
		if line ~= "" and not line:match("^%(.*%)$") and (not mod.list or hasExtra) then unparsed[#unparsed + 1] = line end
	end
	return unparsed
end

local function checkUnparsedPassives(build, gaps)
	local spec = build and build.spec
	if not (spec and spec.allocNodes) then return end
	local ids = {}
	for id in pairs(spec.allocNodes) do if type(id) == "number" then ids[#ids + 1] = id end end
	table.sort(ids)
	for _, id in ipairs(ids) do
		local raw = spec.allocNodes[id]
		local node = (spec.hashOverrides and spec.hashOverrides[id]) or raw
		local unparsed = M.unparsedLines(spec, id)
		if #unparsed > 0 then
			local base = spec.tree and spec.tree.nodes and spec.tree.nodes[id]
			local subject = (base and base.dn) or raw.dn or node.dn or tostring(id)
			local sev = (raw.ascendancyName or node.type == "Keystone" or not node.modList or #node.modList == 0) and "high" or "medium"
			addGap(gaps, "unparsed_passive", sev, subject, subject .. " has " .. #unparsed .. " unparsed modifier line(s) in PoB2",
				{ nodeId = id, nodeType = node.type, ascendancy = U.ascendancyName(raw), selectedName = node.dn ~= subject and node.dn or nil, unparsedLines = unparsed })
		end
	end
end

local function collectUnmapped(list, isPair, set, ge, globalMap, out, seen, ignore)
	for _, item in ipairs(list or {}) do
		local key = isPair and item[1] or item
		local skip = type(key) ~= "string" or (ignore and ignore[key]) or key:find("display_", 1, true) ~= nil or key:match("_display$") ~= nil
		if not skip and not seen[key] and not lookupStatMap(set, ge, globalMap, key) then seen[key], out[#out + 1] = true, key end
	end
end

local function checkUnmappedSkillStats(skill, active, ge, env, globalMap, gaps)
	local activeSet = active.statSet and active.statSet.statSet or (ge.statSets and ge.statSets[1])
	local quality = (active.srcInstance and active.srcInstance.quality) or active.quality or 0
	if quality > 0 then
		local unmapped, seen = {}, {}
		collectUnmapped(ge.qualityStats, true, activeSet, ge, globalMap, unmapped, seen)
		if env and env.useAltGemQualityStats then collectUnmapped(ge.altQualityStats, true, activeSet, ge, globalMap, unmapped, seen) end
		if #unmapped > 0 then
			addGap(gaps, "unmapped_skill_stat", "medium", ge.name, ge.name .. " quality stat(s) unmapped: " .. table.concat(unmapped, ", "),
				{ skillId = ge.id, source = "quality", quality = quality, stats = unmapped })
		end
	end
	eachSupport(skill, function(eff, sge)
		local unmapped, seen = {}, {}
		for _, set in ipairs(sge.statSets or {}) do
			collectUnmapped(set.constantStats, true, set, sge, globalMap, unmapped, seen)
			collectUnmapped(set.stats, false, set, sge, globalMap, unmapped, seen)
		end
		if (eff.quality or 0) > 0 then collectUnmapped(sge.qualityStats, true, sge.statSets and sge.statSets[1], sge, globalMap, unmapped, seen) end
		if #unmapped > 0 then
			addGap(gaps, "unmapped_skill_stat", "medium", sge.name, sge.name .. " unmapped support stat(s): " .. table.concat(unmapped, ", "),
				{ skillId = sge.id, source = "support", stats = unmapped })
		end
	end)
end

local function checkTreeSkills(skill, env, globalMap, gaps)
	local seenSkills = {}
	for _, sk in ipairs(env and env.player and env.player.activeSkillList or {}) do
		local sg, ae = sk.socketGroup, sk.activeEffect
		local sge = ae and ae.grantedEffect
		local key = sge and (sge.id or sge.name)
		if key and not seenSkills[key] and sg and sg.enabled and type(sg.source) == "string" and sg.source:sub(1, 5) == "Tree:" then
			seenSkills[key] = true
			local set, unmapped, seen = (ae.statSet and ae.statSet.statSet) or (sge.statSets and sge.statSets[1]), {}, {}
			if set then collectUnmapped(set.constantStats, true, set, sge, globalMap, unmapped, seen, ENGINE_META_STATS); collectUnmapped(set.stats, false, set, sge, globalMap, unmapped, seen, ENGINE_META_STATS) end
			if #unmapped > 0 then
				addGap(gaps, "unmapped_skill_stat", "medium", sge.name, sge.name .. " tree-granted skill stat(s) unmapped: " .. table.concat(unmapped, ", "),
					{ skillId = sge.id, source = "tree_skill", treeSource = sg.source, stats = unmapped })
			end
		end
	end
end

local function eleHit(o, e) return (o[e .. "HitAverage"] or 0) + (o.MainHand and o.MainHand[e .. "HitAverage"] or 0) + (o.OffHand and o.OffHand[e .. "HitAverage"] or 0) end

local function calcEnemyEleRes(env, cfg, ele)
	local enemyDB = env and env.enemyDB
	if not enemyDB then return 0 end
	local misc = (env.data and env.data.misc) or (data and data.misc) or {}
	local dMax, cap, floor = misc.EnemyMaxResist or 75, misc.MaxResistCap or 90, misc.ResistFloor or -200
	local maxRes = enemyDB:Flag(nil, "DoNotChangeMaxResFromConfig") and dMax or math.min(math.max((env.configInput and env.configInput["enemy" .. ele .. "Resist"]) or dMax, dMax), cap)
	local res = enemyDB:Override(cfg, ele .. "Resist")
	if not res then
		if env.modDB and env.modDB:Flag(nil, "Enemy" .. ele .. "ResistEqualToYours") then res = (env.player and env.player.output and env.player.output[ele .. "Resist"]) or 0
		elseif env.partyMembers and env.partyMembers.modDB and env.partyMembers.modDB:Flag(nil, "Enemy" .. ele .. "ResistEqualToYours") then res = (env.partyMembers.output and env.partyMembers.output[ele .. "Resist"]) or 0
		else res = enemyDB:Sum("BASE", cfg, ele .. "Resist", "ElementalResist") * math.max(calcLib.mod(enemyDB, cfg, ele .. "Resist", "ElementalResist"), 0) end
	end
	return math.max(math.min(res, maxRes), floor)
end

local function grantsElePen(sge)
	for _, set in ipairs(sge.statSets or {}) do
		for _, item in ipairs(set.constantStats or {}) do if item[1] == "base_penetrate_elemental_resistances_%" and (type(item[2]) ~= "number" or item[2] > 0) then return true end end
		for _, key in ipairs(set.stats or {}) do if key == "base_penetrate_elemental_resistances_%" then return true end end
	end
end

local function checkPenetrationFloor(skill, ge, env, gaps)
	local penSupports = {}
	eachSupport(skill, function(_, sge) if grantsElePen(sge) then penSupports[#penSupports + 1] = sge.name end end)
	local output = #penSupports > 0 and env and env.player and env.player.output
	if not output then return end
	local out, mSkill = output.Minion or output, skill.minion and skill.minion.mainSkill
	local cfg = (mSkill and mSkill.skillCfg) or skill.skillCfg
	local modList = (mSkill and mSkill.skillModList) or (skill.minion and skill.minion.modDB) or skill.skillModList
	local anyHit, anyEff, elements = false, false, {}
	for _, ele in ipairs({ "Fire", "Cold", "Lightning" }) do
		local hit, res = eleHit(out, ele), calcEnemyEleRes(env, cfg, ele)
		local minPen = modList and modList:Sum("BASE", cfg, ele .. "PenetrationMinimum", "ElementalPenetrationMinimum") or 0
		elements[ele] = { hitAverage = hit, enemyResist = res, minPen = minPen }
		if hit > 0 then anyHit = true; if res > minPen then anyEff = true end end
	end
	if anyHit and anyEff then return end
	addGap(gaps, "penetration_floor_caveat", "medium", ge.name,
		ge.name .. " uses " .. table.concat(penSupports, ", ") .. (anyHit and " while enemy elemental resistance is at or below the penetration floor." or " with zero elemental hit damage."),
		{ skillId = ge.id, supports = penSupports, reason = anyHit and "enemy_resist_at_or_below_pen_floor" or "no_elemental_hit_damage", elements = elements })
end

local function checkDefenceAndCompanion(build, env, gaps)
	local player = env and env.player
	local db, output = player and player.modDB, player and player.output
	if not (db and output) then return end
	local eleBase, eleArmour = not db:Flag(nil, "ArmourDoesNotApplyToElementalDamageTaken") and db:Sum("BASE", nil, "ArmourAppliesToElementalDamageTaken") or 0, {}
	for _, ele in ipairs({ "Fire", "Cold", "Lightning" }) do
		local pct = eleBase + (db:Flag(nil, "ArmourDoesNotApplyTo" .. ele .. "DamageTaken") and 0 or db:Sum("BASE", nil, "ArmourAppliesTo" .. ele .. "DamageTaken"))
		local applied = output[ele .. "EffectiveAppliedArmour"] or 0
		if pct > 0 or applied > 0 then eleArmour[ele] = { percent = pct, effectiveAppliedArmour = applied } end
	end
	if next(eleArmour) then
		addGap(gaps, "defence_or_companion_caveat", "medium", "Armour-to-Elemental",
			"PoB2 v0.26.0 evaluates Armour-to-Elemental against pre-resistance hit damage, underestimating elemental armour DR.",
			{ kind = "armour_to_elemental", elements = eleArmour })
	end
	local deflRating, deflChance = output.DeflectionRating or 0, output.DeflectChance or 0
	if deflRating > 0 or deflChance > 0 then
		addGap(gaps, "defence_or_companion_caveat", "medium", "Deflection",
			"PoB2 v0.26.0 excludes flat base DeflectionRating from scaling and omits Deflection from Max Hit Taken below 100%.",
			{ kind = "deflection", deflectionRating = deflRating, deflectChance = deflChance, flatBaseDeflection = db:Sum("BASE", nil, "DeflectionRating"), excludedFromMaxHit = deflChance < 100 })
	end
	local spec = build and build.spec
	local alloc = spec and spec.allocNodes
	local phased = alloc and alloc[28153] and ((spec.hashOverrides and spec.hashOverrides[28153]) or alloc[28153])
	if phased then
		addGap(gaps, "defence_or_companion_caveat", "medium", phased.dn or "Phased Form",
			"PoB2 v0.26.0 parses Phased Form 30% less Damage Taken without its delayed 30% recoil, inflating Max Hits by ~1.43x.",
			{ kind = "phased_form_recoil", nodeId = 28153, lessDamageTaken = 30, maxHitInflation = 1.43 })
	end
	local phyl = alloc and alloc[17788] and ((spec.hashOverrides and spec.hashOverrides[17788]) or alloc[17788])
	local phylEff = phyl and phyl.modList and phyl.modList:Sum("INC", nil, "SocketedJewelEffect") or 0
	if phyl and phylEff == 0 then
		addGap(gaps, "defence_or_companion_caveat", "medium", phyl.dn or "Crystalline Phylactery",
			"PoB2 v0.26.0 fails to parse Crystalline Phylactery 100% increased Effect of Socketed Jewel (SocketedJewelEffect = 0), applying socketed jewels at 1x instead of 2x.",
			{ kind = "phylactery_jewel_effect", nodeId = 17788, socketedJewelEffect = phylEff })
	end
	if not (db:Flag(nil, "Condition:HaveCompanion") or (db.conditions and db.conditions["HaveCompanion"])) then return end
	local companionSkills, noMinion = {}, {}
	for _, sk in ipairs(player.activeSkillList or {}) do
		local st = sk.skillTypes
		if st and (st[SkillType.CreatesCompanion] or st[SkillType.Companion]) then
			local name = sk.activeEffect and sk.activeEffect.grantedEffect and sk.activeEffect.grantedEffect.name or "Companion"
			companionSkills[#companionSkills + 1] = name
			if not st[SkillType.MinionsAreUndamagable] and not sk.minion then noMinion[#noMinion + 1] = name end
		end
	end
	local input, compLife = build and build.configTab and build.configTab.input, output.TotalCompanionLife or 0
	local missingAlly = (input and input.multiplierNearbyAlly or 0) <= 0 and db:Sum("BASE", nil, "Multiplier:NearbyAlly") <= 0
	local zeroLife = #noMinion > 0 or (compLife <= 0 and ((output.CompanionAllyDamageMitigation or 0) > 0
		or db:HasMod("BASE", nil, "TakenFromCompanionBeforeYou", "TakenFromCompanionBeforeYouFromDeflected")))
	if missingAlly or zeroLife then
		addGap(gaps, "defence_or_companion_caveat", "medium", "Companion",
			"Active Companion sets HaveCompanion without Multiplier:NearbyAlly and/or lacks modeled Companion Life in PoB2 v0.26.0.",
			{ kind = "companion", companionSkills = companionSkills, missingNearbyAlly = missingAlly, zeroCompanionLife = zeroLife, totalCompanionLife = compLife, unmodeledMinionCompanions = noMinion })
	end
end

function M.inspect(build, env)
	local gaps, skill = {}, env and env.player and env.player.mainSkill
	local active = skill and skill.activeEffect
	local ge, globalMap = active and active.grantedEffect, (env and env.data and env.data.skillStatMap) or (data and data.skillStatMap) or {}
	if ge then
		checkEmptyBaseFlags(skill, active, ge, globalMap, gaps)
		checkMissingFinalStrike(skill, ge, gaps)
		checkUnmappedSkillStats(skill, active, ge, env, globalMap, gaps)
		checkPenetrationFloor(skill, ge, env, gaps)
	end
	checkTreeSkills(skill, env, globalMap, gaps)
	gapsGroups.inspect(build, env, globalMap, gaps, { addGap = addGap, collectUnmapped = collectUnmapped,
		ignore = ENGINE_META_STATS })
	checkUnparsedPassives(build, gaps)
	checkDefenceAndCompanion(build, env, gaps)
	return gaps
end

return M
