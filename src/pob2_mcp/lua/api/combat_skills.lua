local M = {}

local function hasSkillType(skill, stKey)
	local st = skill and skill.skillTypes
	if st and st[stKey] then return true end
	local ge = skill and skill.activeEffect and skill.activeEffect.grantedEffect
	return ge ~= nil and ge.skillTypes ~= nil and ge.skillTypes[stKey] == true
end

local function isTriggered(s) return not not (s and (s.triggeredBy or (s.skillData and s.skillData.triggered))) end
local function isMinionSkill(s) return not not (s and (s.minion or hasSkillType(s, SkillType.CreatesMinion) or hasSkillType(s, SkillType.Minion))) end
local function copyShallow(tbl)
	local copy = {}
	for k, v in pairs(tbl or {}) do copy[k] = v end
	return copy
end

local function resolveSkillOutput(build, env, skill)
	local targetId = skill.activeEffect and skill.activeEffect.grantedEffect and skill.activeEffect.grantedEffect.id
	if not targetId then return nil end
	local entry = GlobalCache and GlobalCache.cachedData and GlobalCache.cachedData.MAIN and GlobalCache.cachedData.MAIN[cacheSkillUUID(skill, env)]
	-- WHY: Paired trap throw/detonation skills share a display name and collide on cacheSkillUUID.
	if entry and entry.Env and entry.Env.player and entry.Env.player.output then
		local main = entry.Env.player.mainSkill
		local cachedId = main and main.activeEffect and main.activeEffect.grantedEffect and main.activeEffect.grantedEffect.id
		if cachedId == targetId then return entry.Env.player.output end
	end
	local calcs = build and build.calcsTab and build.calcsTab.calcs
	if not calcs then return nil end
	local calcEnv = calcs.initEnv(build, "CALCULATOR")
	for _, candidate in ipairs(calcEnv.player.activeSkillList or {}) do
		local ge = candidate.activeEffect and candidate.activeEffect.grantedEffect
		if candidate.socketGroup == skill.socketGroup and ge and ge.id == targetId then
			calcEnv.player.mainSkill = candidate
			calcs.perform(calcEnv, true)
			return calcEnv.player.output
		end
	end
	return nil
end

function M.findPairedTrap(player)
	local main = player and player.mainSkill
	if not (main and main.socketGroup) then return nil end
	local mainDet, mainThrow = hasSkillType(main, SkillType.TriggeredByTrap), hasSkillType(main, SkillType.ThrowsTrap)
	if not (mainDet or mainThrow) then return nil end
	local want = mainDet and SkillType.ThrowsTrap or SkillType.TriggeredByTrap
	for _, cand in ipairs(player.activeSkillList or {}) do
		if cand ~= main and cand.socketGroup == main.socketGroup and hasSkillType(cand, want) then
			return { detSkill = mainDet and main or cand, throwSkill = mainThrow and main or cand, companion = cand }
		end
	end
end

M.igniteWarning = "Ignite DPS uses the detonation hit rate, which differs from the trap throw rate. Sustained damage may be inaccurate."

local function igniteWarning(detOut, cooldown, dot)
	local rate = detOut.HitSpeed or detOut.Speed
	if dot > 0 and (detOut.IgniteDPS or 0) > 0 and not detOut.Cooldown
		and rate and rate > 0 and rate < math.huge and cooldown < math.huge and math.abs(rate * cooldown - 1) > 1e-6 then
		return M.igniteWarning
	end
end

function M.pairedTrapEstimate(build, env, output, pools)
	local pair = M.findPairedTrap(env and env.player)
	if not pair then return nil end
	local detOut = pair.detSkill == env.player.mainSkill and output or resolveSkillOutput(build, env, pair.detSkill)
	local throwOut = pair.throwSkill == env.player.mainSkill and output or resolveSkillOutput(build, env, pair.throwSkill)
	local effCD = throwOut and throwOut.Cooldown or 0
	if not detOut or effCD <= 0 then return nil end
	local dot, sustainOut = detOut.TotalDotDPS or detOut.IgniteDPS or 0, copyShallow(output)
	for _, pool in ipairs(pools or {}) do
		local key = pool == "EnergyShield" and "ES" or pool
		local cost = throwOut[key .. "Cost"]
		if cost ~= nil then sustainOut[key .. "Cost"], sustainOut[key .. "PerSecondCost"] = cost, cost / effCD end
		for _, sfx in ipairs({ "HasCost", "PerSecondHasCost", "CostPayablePool" }) do
			if throwOut[key .. sfx] ~= nil then sustainOut[key .. sfx] = throwOut[key .. sfx] end
		end
	end
	return { companion = pair.companion, dps = (detOut.AverageDamage or 0) / effCD + dot, dot = dot,
		cooldown = effCD, sustainOutput = sustainOut, metric = "PairedTrapDPS", warning = igniteWarning(detOut, effCD, dot) }
end

local function recoverCrossbowCosts(build, env, main, output, sustainOut)
	local ml, cfg = main.skillModList, main.skillCfg
	if not (ml and cfg) or ml:Flag(cfg, "HasNoCost") then return end
	local orig = build and build.data and build.data.skills and build.data.skills[main.activeEffect.grantedEffect.id]
	local lvl = orig and orig.levels and orig.levels[main.activeEffect.level]
	local rawMana = ml:Override(cfg, "BaseManaCostOverride") or (lvl and lvl.cost and lvl.cost.Mana) or 0
	if rawMana <= 0 then return end
	local mult = math.floor(ml:More(cfg, "SupportManaMultiplier") * 1e4) / 1e4
	local function rBase(r, extra) return math.floor(((extra or 0) + ml:Sum("BASE", cfg, r .. "CostBase")) * mult + (ml:Sum("BASE", cfg, r .. "CostNoMult") or 0)) end
	local baseMana = rawMana + ml:Sum("BASE", cfg, "ManaCostBase")
	local fMana, fLife, fES = rBase("Mana", rawMana), rBase("Life"), rBase("ES")
	local mFlat, lFlat, eFlat = ml:Sum("BASE", cfg, "ManaCost", "Cost"), ml:Sum("BASE", cfg, "LifeCost", "Cost"), ml:Sum("BASE", cfg, "ESCost", "Cost")
	local lifeOnly, rawManaFlat = ml:Flag(cfg, "CostLifeInsteadOfMana"), ml:Sum("BASE", cfg, "ManaCost")
	local hybrid = math.min(ml:Sum("BASE", cfg, "HybridManaAndLifeCost_Life"), 100) / 100
	local addLife, addES = ml:Sum("BASE", cfg, "BaseManaCostAsLifeCost") / 100, ml:Sum("BASE", cfg, "ManaCostAsEnergyShieldCost") / 100
	if lifeOnly then
		fLife, lFlat, mFlat, fMana = fLife + fMana, lFlat + math.max(0, rawManaFlat), mFlat - rawManaFlat, 0
	elseif addLife > 0 or hybrid > 0 then
		fLife = math.floor(fLife + math.floor(fMana * hybrid + 0.5) + math.floor(baseMana * mult) * addLife + 0.5)
		if hybrid > 0 then lFlat = lFlat + math.floor(math.max(0, rawManaFlat) * hybrid + 0.5) end
	end
	if addES > 0 and not lifeOnly then fES = fES + math.floor(fMana * addES + 0.5) end
	local function scale(fBase, flat, rType)
		local inc, mType, mCost = ml:Sum("INC", cfg, rType .. "Cost", "Cost"), ml:More(cfg, rType .. "Cost"), ml:More(cfg, "Cost")
		local eff = calcLib.mod(ml, cfg, rType .. "CostEfficiency", "CostEfficiency")
		local c = math.max(0, (inc < 0 and math.ceil or math.floor)((1 + inc / 100) * fBase))
		c = math.max(0, (mType < 1 and math.ceil or math.floor)(mType * c))
		c = math.max(0, (mCost < 1 and math.ceil or math.floor)(mCost * c))
		return math.max(0, math.max(0, math.floor(c / eff + 0.5)) + flat)
	end
	local manaCost = fMana > 0 and scale(fMana, mFlat, "Mana") or 0
	if hybrid > 0 and not lifeOnly then manaCost = math.max(0, math.floor((1 - hybrid) * manaCost)) end
	local lifeCost, esCost = fLife > 0 and scale(fLife, lFlat, "Life") or (output.LifeCost or 0), fES > 0 and scale(fES, eFlat, "ES") or (output.ESCost or 0)
	local firing, reload, bolts = output.TotalFiringTime or 0, output.EffectiveReloadTime or 0, output.EffectiveBoltCount or 0
	local rate = (bolts > 0 and (firing + reload) > 0) and (1 / (firing + reload)) or 0
	local eb = env.modDB and env.modDB:Flag(nil, "EnergyShieldProtectsMana")
	sustainOut.ManaCost, sustainOut.ManaHasCost, sustainOut.ManaPerSecondCost, sustainOut.ManaPerSecondHasCost = 0, false, 0, false
	if fLife > 0 then sustainOut.LifePerSecondCost, sustainOut.LifePerSecondHasCost = 0, false end
	if fES > 0 then sustainOut.ESPerSecondCost, sustainOut.ESPerSecondHasCost = 0, false end
	for _, pair in ipairs({ { "Mana", manaCost }, { "Life", lifeCost }, { "ES", esCost } }) do
		local key, cost = pair[1], pair[2]
		if cost > 0 then
			sustainOut[key .. "Cost"], sustainOut[key .. "HasCost"] = cost, true
			local uKey = (eb and key == "Mana") and "ES" or key
			if rate > 0 then sustainOut[uKey .. "PerSecondCost"], sustainOut[uKey .. "PerSecondHasCost"] = (sustainOut[uKey .. "PerSecondCost"] or 0) + cost * rate, true end
		end
	end
end

local function applyTotemUpkeep(env, summonOut, sustainOut, pools, limit, duration)
	local eb = env.modDB and env.modDB:Flag(nil, "EnergyShieldProtectsMana")
	for _, pool in ipairs(pools or {}) do
		local key = pool == "EnergyShield" and "ES" or pool
		for _, sfx in ipairs({ "Cost", "HasCost", "PercentCost", "PercentHasCost", "CostPayablePool" }) do sustainOut[key .. sfx] = summonOut[key .. sfx] end
		sustainOut[key .. "PerSecondCost"], sustainOut[key .. "PerSecondHasCost"] = 0, false
		sustainOut[key .. "PercentPerSecondCost"], sustainOut[key .. "PercentPerSecondHasCost"] = 0, false
	end
	for _, pool in ipairs(pools or {}) do
		local key = pool == "EnergyShield" and "ES" or pool
		local uKey = (eb and key == "Mana") and "ES" or key
		for _, p in ipairs({ { "Cost", "PerSecondCost", "PerSecondHasCost" }, { "PercentCost", "PercentPerSecondCost", "PercentPerSecondHasCost" } }) do
			local cost = summonOut[key .. p[1]] or 0
			if cost > 0 then sustainOut[uKey .. p[2]], sustainOut[uKey .. p[3]] = (sustainOut[uKey .. p[2]] or 0) + cost * limit / duration, true end
		end
	end
end

local function isTotemUsedSibling(cand, main)
	return cand ~= main and cand.socketGroup == main.socketGroup and not isTriggered(cand)
		and not hasSkillType(cand, SkillType.Herald) and not isMinionSkill(cand) and hasSkillType(cand, SkillType.UsedByTotem)
end

function M.companionEstimate(build, env, output, pools)
	local player = env and env.player
	local main = player and player.mainSkill
	if not (main and main.socketGroup) then return nil end
	local companions = {}
	if hasSkillType(main, SkillType.CrossbowSkill) and not hasSkillType(main, SkillType.Grenade) and not hasSkillType(main, SkillType.CrossbowAmmoSkill) then
		local ammoSkill
		for _, cand in ipairs(player.activeSkillList or {}) do
			if cand ~= main and cand.socketGroup == main.socketGroup and hasSkillType(cand, SkillType.CrossbowAmmoSkill)
				and (not ammoSkill or (cand.activeEffect and main.activeEffect and cand.activeEffect.srcInstance == main.activeEffect.srcInstance)) then
				ammoSkill = cand
			end
		end
		if ammoSkill then
			companions[ammoSkill] = true
			local sustainOut = copyShallow(output)
			recoverCrossbowCosts(build, env, main, output, sustainOut)
			local ammoName, phantomHit, phantomDot, cullDps, filtered = ammoSkill.activeEffect.grantedEffect.name, 0, 0, 0, {}
			for _, entry in ipairs(output.SkillDPS or {}) do
				if entry.name == ammoName then phantomHit = phantomHit + (entry.dps or 0) * (entry.count or 1)
				elseif entry.source == ammoName then phantomDot = phantomDot + (entry.dps or 0) * (entry.count or 1)
				else
					if entry.name == "Full Culling DPS" then cullDps = entry.dps or 0 end
					table.insert(filtered, entry)
				end
			end
			local dps, dot, metric, comps
			if (output.FullDPS or 0) > 0 and (phantomHit > 0 or phantomDot > 0) then
				local preCull = output.FullDPS - cullDps
				local cullMult = preCull > 0 and (output.FullDPS / preCull) or 1
				dps, dot = math.max(0, (preCull - phantomHit - phantomDot) * cullMult), math.max(0, (output.FullDotDPS or 0) - phantomDot)
				metric, comps = "FullDPS", filtered
			end
			return { companions = companions, sustainOutput = sustainOut, dps = dps, dot = dot, metric = metric, components = comps,
				warning = "Crossbow ammo phantom Load DPS stripped and reload-cycle cost recovered." }
		end
	end
	if not isTriggered(main) then
		local summonSkill, usedSkills = nil, {}
		if hasSkillType(main, SkillType.SummonsTotem) then
			summonSkill = main
			for _, cand in ipairs(player.activeSkillList or {}) do
				if isTotemUsedSibling(cand, main) then companions[cand] = true; table.insert(usedSkills, cand) end
			end
		elseif hasSkillType(main, SkillType.UsedByTotem) then
			for _, cand in ipairs(player.activeSkillList or {}) do
				if cand ~= main and cand.socketGroup == main.socketGroup and not isTriggered(cand) and hasSkillType(cand, SkillType.SummonsTotem) then
					summonSkill, companions[cand] = cand, true; break
				end
			end
			for _, cand in ipairs(summonSkill and player.activeSkillList or {}) do
				if cand ~= summonSkill and isTotemUsedSibling(cand, main) then companions[cand] = true end
			end
		end
		if summonSkill and (summonSkill ~= main or #usedSkills > 0) then
			local summonOut, sustainOut = summonSkill == main and output or resolveSkillOutput(build, env, summonSkill), copyShallow(output)
			local duration = summonOut and ((summonOut.TotemDuration or 0) > 0 and summonOut.TotemDuration or (summonOut.Duration or 0)) or 0
			if summonOut and duration > 0 then
				applyTotemUpkeep(env, summonOut, sustainOut, pools, math.max(1, summonOut.ActiveTotemLimit or output.ActiveTotemLimit or 1), duration)
			end
			local dps, dot, metric
			if (output.FullDPS or 0) <= 0 and (output.CombinedDPS or 0) <= 0 and summonSkill == main and #usedSkills == 1 then
				local usedOut = resolveSkillOutput(build, env, usedSkills[1])
				if usedOut and (usedOut.CombinedDPS or 0) > 0 then dps, dot, metric = usedOut.CombinedDPS, usedOut.TotalDotDPS or 0, "TotemDPS" end
			end
			return { companions = companions, sustainOutput = sustainOut, dps = dps, dot = dot, metric = metric,
				warning = duration > 0 and "Totem duration upkeep cost used (Cost * ActiveTotemLimit / Duration)." or nil }
		end
	end
	local mainSrc, found = main.activeEffect and main.activeEffect.srcInstance, false
	for _, cand in ipairs(player.activeSkillList or {}) do
		if cand ~= main and cand.socketGroup == main.socketGroup
			and (not mainSrc or (cand.activeEffect and cand.activeEffect.srcInstance == mainSrc))
			and not hasSkillType(cand, SkillType.Herald) and not isTriggered(cand) and not isMinionSkill(cand)
			and not hasSkillType(cand, SkillType.CrossbowAmmoSkill) and not hasSkillType(cand, SkillType.Meta)
			and not hasSkillType(cand, SkillType.ThrowsTrap) and not hasSkillType(cand, SkillType.TriggeredByTrap) then
			companions[cand], found = true, true
		end
	end
	return found and { companions = companions } or nil
end

function M.untrackedCostReason(skill)
	local msgs = { flask_throw_base_charges_used = "Flask charge sustain unknown.", active_skill_requires_X_glory = "Glory generation and sustain unknown." }
	local function checkSet(ss)
		if not ss then return nil end
		for _, cs in ipairs(ss.constantStats or {}) do if msgs[cs[1]] and (cs[2] or 0) > 0 then return msgs[cs[1]] end end
		for _, st in ipairs(ss.stats or {}) do if msgs[st] then return msgs[st] end end
	end
	for _, eff in ipairs(skill and skill.effectList or {}) do
		local reason = checkSet(eff.statSet)
		if reason then return reason end
		for _, ss in ipairs(eff.grantedEffect and eff.grantedEffect.statSets or {}) do reason = checkSet(ss); if reason then return reason end end
	end
end

function M.showAverageFallback(skill, flags, output)
	local ge = skill and skill.activeEffect and skill.activeEffect.grantedEffect
	local st = ge and ge.skillTypes or {}
	if st[SkillType.Channel] or st[SkillType.GainsStages] then return nil end
	if not (flags.showAverage or (skill.skillData and skill.skillData.showAverage)) then return nil end
	local speed, hitDps = output.Speed or 0, output.TotalDPS or 0
	if speed <= 0 or hitDps <= 0 then return nil end
	local cd = output.Cooldown or 0
	if cd > 0 and speed > 1 / cd then hitDps = hitDps * (1 / cd) / speed end
	local dot = output.TotalDotDPS or 0
	return { dps = hitDps + dot, dot = dot, metric = "TotalDPS" }
end

function M.uncertain(player, output, companions)
	if output.Minion then return "Minion survival and revival uptime unknown." end
	local main = player.mainSkill
	if main.activeEffect.grantedEffect.skillTypes[SkillType.Herald] then return "Herald damage rate unknown." end
	if main.triggeredBy or main.skillData.triggered then return "Trigger rate and costs unknown." end
	for _, skill in ipairs(player.activeSkillList) do
		if skill ~= main and skill.socketGroup and skill.socketGroup.includeInFullDPS and not (companions and companions[skill]) then
			if skill.activeEffect.grantedEffect.skillTypes[SkillType.Herald] then return "Herald damage rate unknown." end
			if skill.triggeredBy or skill.skillData.triggered then return "Trigger rate and costs unknown." end
			return "Secondary Full DPS costs and uptime unknown."
		end
	end
end

return M
