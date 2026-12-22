local M = {}

local function hasSkillType(skill, stKey)
	local ge = skill and skill.activeEffect and skill.activeEffect.grantedEffect
	return ge ~= nil and ge.skillTypes ~= nil and ge.skillTypes[stKey] == true
end

local function resolveSkillOutput(build, env, skill)
	local targetId = skill.activeEffect and skill.activeEffect.grantedEffect and skill.activeEffect.grantedEffect.id
	if not targetId then return nil end
	local uuid = cacheSkillUUID(skill, env)
	local cache = GlobalCache and GlobalCache.cachedData and GlobalCache.cachedData.MAIN
	local entry = cache and cache[uuid]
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
	local mainDet = hasSkillType(main, SkillType.TriggeredByTrap)
	local mainThrow = hasSkillType(main, SkillType.ThrowsTrap)
	if not (mainDet or mainThrow) then return nil end
	local want = mainDet and SkillType.ThrowsTrap or SkillType.TriggeredByTrap
	for _, candidate in ipairs(player.activeSkillList or {}) do
		if candidate ~= main and candidate.socketGroup == main.socketGroup and hasSkillType(candidate, want) then
			return {
				detSkill = mainDet and main or candidate,
				throwSkill = mainThrow and main or candidate,
				companion = candidate,
			}
		end
	end
	return nil
end

function M.pairedTrapEstimate(build, env, output, pools)
	local pair = M.findPairedTrap(env and env.player)
	if not pair then return nil end
	local detOut = pair.detSkill == env.player.mainSkill and output or resolveSkillOutput(build, env, pair.detSkill)
	local throwOut = pair.throwSkill == env.player.mainSkill and output or resolveSkillOutput(build, env, pair.throwSkill)
	if not (detOut and throwOut) then return nil end
	local effCD = throwOut.Cooldown or 0
	if effCD <= 0 then return nil end
	local dot = detOut.TotalDotDPS or detOut.IgniteDPS or 0
	local dps = (detOut.AverageDamage or 0) / effCD + dot
	local sustainOut = {}
	for k, v in pairs(output) do sustainOut[k] = v end
	for _, pool in ipairs(pools or {}) do
		local key = pool == "EnergyShield" and "ES" or pool
		local cost = throwOut[key .. "Cost"]
		if cost ~= nil then
			sustainOut[key .. "Cost"] = cost
			sustainOut[key .. "PerSecondCost"] = cost / effCD
		end
		if throwOut[key .. "HasCost"] ~= nil then sustainOut[key .. "HasCost"] = throwOut[key .. "HasCost"] end
		if throwOut[key .. "PerSecondHasCost"] ~= nil then sustainOut[key .. "PerSecondHasCost"] = throwOut[key .. "PerSecondHasCost"] end
		if throwOut[key .. "CostPayablePool"] ~= nil then sustainOut[key .. "CostPayablePool"] = throwOut[key .. "CostPayablePool"] end
	end
	return {
		companion = pair.companion,
		dps = dps,
		dot = dot,
		cooldown = effCD,
		sustainOutput = sustainOut,
		metric = "PairedTrapDPS",
	}
end

function M.showAverageFallback(skill, flags, output)
	local ge = skill and skill.activeEffect and skill.activeEffect.grantedEffect
	local st = ge and ge.skillTypes or {}
	if st[SkillType.Channel] or st[SkillType.GainsStages] then return nil end
	if not (flags.showAverage or (skill.skillData and skill.skillData.showAverage)) then return nil end
	if (output.Speed or 0) <= 0 or (output.TotalDPS or 0) <= 0 then return nil end
	local dot = output.TotalDotDPS or 0
	return { dps = output.TotalDPS + dot, dot = dot, metric = "TotalDPS" }
end

function M.uncertain(player, output, companion)
	if output.Minion then return "Minion survival and revival uptime unknown." end
	for _, skill in ipairs(player.activeSkillList) do
		local included = skill.socketGroup and skill.socketGroup.includeInFullDPS
		if skill == player.mainSkill or (included and skill ~= companion) then
			if skill.activeEffect.grantedEffect.skillTypes[SkillType.Herald] then return "Herald damage rate unknown." end
			if skill.triggeredBy or skill.skillData.triggered then return "Trigger rate and costs unknown." end
			if skill ~= player.mainSkill then return "Secondary Full DPS costs and uptime unknown." end
		end
	end
end

return M
