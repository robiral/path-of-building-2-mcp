local M = {}

local function addGap(gaps, code, severity, subject, summary, detail)
	gaps[#gaps + 1] = { code = code, severity = severity, subject = subject, summary = summary, detail = detail }
end

local function hasStat(set, target)
	for _, key in ipairs(set and set.stats or {}) do if key == target then return true end end
	for _, pair in ipairs(set and set.constantStats or {}) do if pair[1] == target then return true end end
	return false
end

local function dealsNoDamage(set) return hasStat(set, "base_deal_no_damage") end

local function skillActive(sk)
	local grp, eff = sk and sk.socketGroup, sk and sk.activeEffect
	if not (eff and eff.grantedEffect) or (grp and grp.enabled == false) then return false end
	local sf = eff.statSet and eff.statSet.skillFlags
	return not (sf and sf.disable)
end

local function checkSorceryWard(output, gaps)
	local eleAegis, sharedAegis = output.sharedElementalAegis or 0, output.sharedAegis or 0
	if eleAegis > 5000 or sharedAegis > 5000 then
		addGap(gaps, "sorcery_ward_uncapped", "high", "Sorcery Ward",
			string.format("PoB2 v0.26.0 omits Sorcery Ward's 5,000 cap (sharedElementalAegis=%d, sharedAegis=%d), inflating Max Hit Taken.", math.floor(eleAegis), math.floor(sharedAegis)),
			{ cap = 5000, sharedElementalAegis = eleAegis, sharedAegis = sharedAegis })
	end
end

local function checkCrossbowAmmo(player, output, gaps)
	local skills, names, seen, nameSet = {}, {}, {}, {}
	for _, sk in ipairs(player.activeSkillList or {}) do
		local ge = skillActive(sk) and sk.activeEffect.grantedEffect
		local st = ge and (sk.skillTypes or ge.skillTypes) or nil
		if st and st[SkillType.CrossbowAmmoSkill] and ge.id ~= "UnloadAmmoPlayer" and not ge.hidden and not seen[ge.id] then
			seen[ge.id], nameSet[ge.name] = true, true
			skills[#skills + 1], names[#names + 1] = { id = ge.id, name = ge.name }, ge.name
		end
	end
	if #skills == 0 then return end
	local phantom = {}
	for _, row in ipairs(output.SkillDPS or {}) do
		if nameSet[row.name] or nameSet[row.source] then phantom[#phantom + 1] = { name = row.name, source = row.source, dps = row.dps or 0 } end
	end
	addGap(gaps, "crossbow_ammo_zero_mana_and_phantom_dps", "medium", #names == 1 and names[1] or "Crossbow Ammo",
		"PoB2 v0.26.0 zeroes Crossbow Ammo bolt Mana cost (CalcOffence.lua:1422) and adds phantom Load DPS to FullDPS.",
		{ skills = skills, phantomDpsEntries = phantom })
end

local function checkVirtuousBarrier(player, db, output, gaps)
	local es, active = output.EnergyShield or 0, false
	if es <= 0 then return end
	for _, sk in ipairs(player.activeSkillList or {}) do
		if skillActive(sk) and sk.activeEffect.grantedEffect.id == "VirtuousBarrierPlayer" then active = true; break end
	end
	local dexMotes = (db.multipliers and db.multipliers.DexterityMoteSkillCount) or 0
	if active and dexMotes > 0 then
		addGap(gaps, "virtuous_barrier_es_bug", "medium", "Virtuous Barrier",
			string.format("PoB2 v0.26.0 maps Virtuous Barrier's ES recharge delay stat to +%d%% increased Energy Shield (other.lua:19935).", dexMotes * 5),
			{ nodeId = 11641, energyShield = es, dexMotes = dexMotes, phantomEnergyShieldInc = dexMotes * 5 })
	end
end

local function checkFuriousWellspring(build, db, output, gaps)
	local pct = db:Sum("BASE", nil, "RageRegenPercent")
	local rage, maxRage, rec = output.Rage or 0, output.MaximumRage or 0, output.RageRegenRecovery or 0
	if pct > 0 and (rec == 0 or (maxRage > 0 and rage < maxRage)) then
		local alloc = build and build.spec and build.spec.allocNodes
		addGap(gaps, "furious_wellspring_rage_regen_bug", "medium", "Furious Wellspring",
			string.format("PoB2 v0.26.0 computes RageRegenPercent (%g%%) off current Rage (%d) instead of MaximumRage (%d) (CalcDefence.lua:1681,1699).", pct, math.floor(rage), math.floor(maxRage)),
			{ nodeId = alloc and alloc[35762] and 35762 or nil, rageRegenPercent = pct, rage = rage, maximumRage = maxRage, rageRegenRecovery = rec })
	end
end

local function checkPurpleFlame(env, db, gaps)
	local buff = env and env.buffs and env.buffs["Into the Breach"]
	local stacks = db:Sum("BASE", nil, "Multiplier:PurpleFlamesCount")
	if buff and stacks >= 10 then
		local extra = type(buff) == "table" and buff.Sum and buff:Sum("BASE", nil, "DamageGainAsChaos") or 0
		addGap(gaps, "purple_flame_default_inflation", "medium", "Into the Breach",
			string.format("PoB2 v0.26.0 defaults purpleFlameStacks to 10 (ConfigOptions.lua:473), injecting +%d%% Damage Gained as Chaos.", math.floor(extra)),
			{ stacks = stacks, defaultStacks = 10, extraChaosPercent = extra })
	end
end

local function checkNightguard(db, output, gaps)
	local total, unreserved = output.Nightguard or 0, output.UnreservedNightguard or 0
	if db:Flag(nil, "PlayerHasNightguard") or total > 0 then
		addGap(gaps, "nightguard_excluded_from_maxhit", "medium", "Nightguard",
			string.format("PoB2 v0.26.0 excludes Nightguard (%d unreserved / %d max) from Maximum Hit Taken and EHP calculations.", math.floor(unreserved), math.floor(total)),
			{ nightguard = total, reservedNightguard = output.ReservedNightguard or 0, unreservedNightguard = unreserved })
	end
end

local function checkEvasionToElemental(db, output, gaps)
	local evasion, eleEv = output.Evasion or 0, {}
	for _, ele in ipairs({ "Fire", "Cold", "Lightning" }) do
		local pct = db:Flag(nil, "EvasionDoesNotApplyTo" .. ele .. "DamageTaken") and 0 or db:Sum("BASE", nil, "EvasionAppliesTo" .. ele .. "DamageTaken")
		if pct > 0 then eleEv[ele] = { percent = pct, effectiveAppliedEvasion = math.max(evasion * pct / 100, 0) } end
	end
	if next(eleEv) then
		addGap(gaps, "evasion_to_elemental", "medium", "Evasion-to-Elemental",
			"PoB2 v0.26.0 evaluates Evasion-to-Elemental damage reduction against pre-resistance hit damage, underestimating elemental mitigation.",
			{ evasion = evasion, elements = eleEv })
	end
end

local function checkMissingBaseFlags(player, gaps)
	local seen = {}
	for _, sk in ipairs(player.activeSkillList or {}) do
		local ge = skillActive(sk) and sk.activeEffect.grantedEffect
		if ge and not ge.support and not seen[ge.id] then
			seen[ge.id] = true
			local st, missing, affected = ge.skillTypes or sk.skillTypes or {}, {}, {}
			if st[SkillType.Area] and not st[SkillType.Buff] then
				local areaBad = false
				for idx, set in ipairs(ge.statSets or {}) do
					if not dealsNoDamage(set) and next(set.baseFlags or {}) ~= nil and hasStat(set, "is_area_damage") and not set.baseFlags.area then
						areaBad, affected[#affected + 1] = true, { index = idx, label = set.label, flag = "Area" }
					end
				end
				if areaBad then missing[#missing + 1] = "Area" end
			end
			if st[SkillType.Melee] and not st[SkillType.SummonsTotem] and ge.statSets and ge.statSets[1] and next(ge.statSets[1].baseFlags or {}) ~= nil then
				local hasDamaging, hasMelee, dmgSets = false, false, {}
				for idx, set in ipairs(ge.statSets or {}) do
					if not dealsNoDamage(set) then
						hasDamaging, dmgSets[#dmgSets + 1] = true, { index = idx, label = set.label, flag = "Melee" }
						if (set.baseFlags and set.baseFlags.melee) or hasStat(set, "attack_is_not_melee_override") then hasMelee = true; break end
					end
				end
				if hasDamaging and not hasMelee then
					missing[#missing + 1] = "Melee"
					for _, entry in ipairs(dmgSets) do affected[#affected + 1] = entry end
				end
			end
			if #missing > 0 then
				addGap(gaps, "missing_base_flag", "high", ge.name,
					ge.name .. " has non-empty baseFlags in PoB2 but drops " .. table.concat(missing, "/") .. " scaling",
					{ skillId = ge.id, missingFlags = missing, affectedStatSets = affected })
			end
		end
	end
end

function M.inspect(build, env, gaps)
	local player = env and env.player
	local db, output = player and player.modDB, player and player.output
	if not (player and db and output) then return end
	checkSorceryWard(output, gaps); checkCrossbowAmmo(player, output, gaps); checkVirtuousBarrier(player, db, output, gaps)
	checkFuriousWellspring(build, db, output, gaps); checkPurpleFlame(env, db, gaps); checkNightguard(db, output, gaps)
	checkEvasionToElemental(db, output, gaps); checkMissingBaseFlags(player, gaps)
end

return M
