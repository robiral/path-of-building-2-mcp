-- Spirit, skill-slot, Lineage, charm and multi-weapon-set telemetry for PoB2 builds.
local U = POBMCP.util
local M = {}

local function groupWeaponSets(group, wsCount)
	local sets = {}
	for s = 1, wsCount do
		if group["set" .. s] ~= false then table.insert(sets, s) end
	end
	return sets
end

local function nestedInGrant(group, gem, effect)
	local base = group.gemList[1]
	local owner = base.fromTree and group.sourceNode or base.fromItem and group.sourceItem
	if not owner or not group.source or not base.enabled or base == gem or group.noSupports then return false end
	local data = base.gemData
	local meta = base.grantedEffect or (data and data.grantedEffect)
	if not (meta and meta.skillTypes and meta.skillTypes[SkillType.Meta] and effect.skillTypes) then return false end
	for _, grant in ipairs(owner.grantedSkills or {}) do
		if grant.source == group.source and grant.skillId == meta.id then
			local target = { activeEffect = { grantedEffect = effect, gemData = gem.gemData }, actor = U.env().player,
				skillTypes = effect.skillTypes, minionSkillTypes = effect.minionSkillTypes }
			for _, support in ipairs(data and data.additionalGrantedEffects or {}) do
				if support.support and calcLib.canGrantedEffectSupportActiveSkill(support, target) then return true end
			end
		end
	end
	return false
end

local function classifyGroupSlot(group)
	if not group.enabled then return false, nil end
	local countGroup, excluded = false, nil
	for _, gemInst in ipairs(group.gemList or {}) do
		if gemInst.enabled and not countGroup then
			local eff = gemInst.grantedEffect or (gemInst.gemData and gemInst.gemData.grantedEffect)
			if eff and not eff.support then
				local provided = gemInst.fromItem or gemInst.fromTree or eff.fromItem or eff.fromTree
				if provided and not excluded then
					local src = group.source or ((gemInst.fromTree or eff.fromTree) and "Tree" or "Item")
					excluded = { skill = (gemInst.gemData and gemInst.gemData.name) or gemInst.nameSpec or eff.name, source = src }
				elseif not provided and not nestedInGrant(group, gemInst, eff) then
					countGroup = true
				end
			end
		end
	end
	return countGroup, not countGroup and excluded or nil
end

local function isMinionReservation(effect)
	local levels, minLvl = effect and effect.levels, nil
	if not levels or not levels[20] then return false end
	for k in pairs(levels) do
		if type(k) == "number" and (not minLvl or k < minLvl) then minLvl = k end
	end
	local low, high = minLvl and levels[minLvl] and levels[minLvl].spiritReservationFlat, levels[20].spiritReservationFlat
	return type(low) == "number" and type(high) == "number" and high < low
end

local function groupSpirit(build, group, activeSkills)
	local flat, pct, supFlat, mult, calcs = 0, 0, 0, 1, build.calcsTab and build.calcsTab.calcs
	if activeSkills and #activeSkills > 0 then
		for _, skill in ipairs(activeSkills) do
			if skill.skillTypes[SkillType.HasReservation] and not skill.skillTypes[SkillType.ReservationBecomesCost] then
				local modList, cfg = skill.skillModList, skill.skillCfg
				local rMult = U.round(modList:More(cfg, "ReservationMultiplier"), 4)
				local extra = modList:Sum("BASE", cfg, "ExtraSpirit")
				local baseFlat = (skill.skillData.spiritReservationFlat or skill.activeEffect.grantedEffectLevel.spiritReservationFlat or 0) + extra
				local basePct = skill.skillData.spiritReservationPercent or skill.activeEffect.grantedEffectLevel.spiritReservationPercent or 0
				local more, inc = modList:More(cfg, "SpiritReserved", "Reserved"), modList:Sum("INC", cfg, "SpiritReserved", "Reserved")
				local eff = math.max(modList:Sum("INC", cfg, "SpiritReservationEfficiency", "ReservationEfficiency"), -100)
				local effMore = modList:More(cfg, "SpiritReservationEfficiency", "ReservationEfficiency")
				local scale = (more > 0 and inc > -100) and ((100 + inc) / 100 * more / (1 + eff / 100) / effMore) or 0
				local resFlat = baseFlat ~= 0 and math.max(U.round(baseFlat * rMult * scale, 0), 0) or 0
				local resPct = basePct ~= 0 and math.max(U.round(basePct * rMult * scale, 2), 0) or 0
				if skill.skillTypes[SkillType.MultipleReservation] then
					local cnt = calcs and calcs.getActiveSkillCount and calcs.getActiveSkillCount(skill) or (group.groupCount or 1)
					resFlat = resFlat * math.max(cnt - modList:Sum("BASE", cfg, "MinionFreeSpiritCount"), 0)
				end
				flat, pct, supFlat, mult = flat + resFlat, pct + resPct, supFlat + extra, rMult
			end
		end
		return flat, pct, supFlat, mult
	end
	for _, gemInst in ipairs(group.gemList or {}) do
		local eff = gemInst.enabled and (gemInst.grantedEffect or (gemInst.gemData and gemInst.gemData.grantedEffect))
		local lv = eff and eff.levels and eff.levels[gemInst.level or 1]
		if lv and eff.support then
			supFlat = supFlat + (lv.spiritReservationFlat or 0)
			if lv.reservationMultiplier then mult = U.round(mult * (1 + lv.reservationMultiplier / 100), 4) end
		elseif lv then
			flat, pct = flat + (lv.spiritReservationFlat or 0), pct + (lv.spiritReservationPercent or 0)
		end
	end
	return flat + supFlat, pct, supFlat, mult
end

function M.audit_spirit_slots()
	local build, env, output = U.build(), U.env(), U.output()
	local tab, data, helpers = build.itemsTab, build.data, POBMCP.skillInspectHelpers
	local wsCount, activeByGroup = tab:GetWeaponSetCount(), {}
	for _, skill in ipairs(env.player.activeSkillList or {}) do
		if skill.socketGroup then
			activeByGroup[skill.socketGroup] = activeByGroup[skill.socketGroup] or {}
			table.insert(activeByGroup[skill.socketGroup], skill)
		end
	end
	local usedSlots, excludedFromCap, lineageMap, groups = 0, {}, {}, {}
	for index, group in ipairs(build.skillsTab.socketGroupList or {}) do
		local counts, excluded = classifyGroupSlot(group)
		if counts then usedSlots = usedSlots + 1 elseif excluded then table.insert(excludedFromCap, excluded) end
		local gems = {}
		for _, gemInst in ipairs(group.gemList or {}) do
			local gem = gemInst.gemData or {}
			local eff = gemInst.grantedEffect or gem.grantedEffect
			local name = gem.name or gemInst.nameSpec or (eff and eff.name) or ""
			local isLineage, lvl = eff ~= nil and eff.isLineage == true, gemInst.level or 1
			if group.enabled and gemInst.enabled and isLineage then
				lineageMap[name] = lineageMap[name] or { name = name, count = 0, groupIndices = {} }
				lineageMap[name].count = lineageMap[name].count + 1
				table.insert(lineageMap[name].groupIndices, index)
			end
			local lv = eff and eff.levels and eff.levels[lvl] or {}
			local cap = eff and helpers and helpers.targetLevelCap(eff, lvl) or nil
			table.insert(gems, {
				name = name, variantId = gem.variantId or U.null, support = not not (eff and eff.support),
				isLineage = isLineage, enabled = not not gemInst.enabled, level = lvl, quality = gemInst.quality or 0,
				reqStr = gemInst.reqStr or 0, reqDex = gemInst.reqDex or 0, reqInt = gemInst.reqInt or 0,
				spiritFlat = lv.spiritReservationFlat or 0, targetLevelCap = cap ~= nil and cap or U.null,
				isMinionReservation = isMinionReservation(eff),
				levelCurve = eff and helpers and helpers.buildLevelCurve(data, gem, eff, lvl) or {},
			})
		end
		local sFlat, sPct, supFlat, rMult = groupSpirit(build, group, activeByGroup[group])
		table.insert(groups, {
			index = index, main = index == build.mainSocketGroup, enabled = not not group.enabled,
			label = group.displayLabel or group.label or "", source = group.source or U.null,
			countsTowardSlotCap = counts, includeInFullDPS = not not group.includeInFullDPS,
			weaponSets = groupWeaponSets(group, wsCount), spiritFlat = sFlat, spiritPercent = sPct,
			supportSpiritFlat = supFlat, reservationMultiplier = rMult, gems = gems,
		})
	end
	local lineageSupports, duplicateLineage = {}, {}
	for _, name in ipairs(U.sortedKeys(lineageMap)) do
		local row = lineageMap[name]
		table.insert(lineageSupports, row)
		if row.count > 1 then table.insert(duplicateLineage, name) end
	end
	local charmLimit = output.CharmLimit or math.min(env.player.modDB:Override(nil, "CharmLimit") or env.player.modDB:Sum("BASE", nil, "CharmLimit"), 3)
	local equippedCharms = 0
	for _, slot in ipairs(tab.orderedSlots or {}) do
		if slot.slotName:match("^Charm ") and tab.items[slot.selItemId] then equippedCharms = equippedCharms + 1 end
	end
	local notableSet, allocatedNotables = {}, {}
	for _, node in pairs(build.spec.allocNodes or {}) do
		if (node.type == "Notable" or node.type == "Keystone") and node.dn and not notableSet[node.dn] then
			notableSet[node.dn] = true
			table.insert(allocatedNotables, node.dn)
		end
	end
	table.sort(allocatedNotables)
	-- INVARIANT: SkillSlots in PoB2 CalcSetup already includes the base 9 slots.
	return {
		className = build.spec.curClassName, ascendancy = build.spec.curAscendClassName, level = build.characterLevel,
		attributes = { Str = output.Str or 0, Dex = output.Dex or 0, Int = output.Int or 0,
			ReqStr = output.ReqStr or 0, ReqDex = output.ReqDex or 0, ReqInt = output.ReqInt or 0 },
		spirit = { total = output.Spirit or 0, reserved = output.SpiritReserved or 0, unreserved = output.SpiritUnreserved or 0 },
		slots = { used = usedSlots, max = env.player.modDB:Sum("BASE", nil, "SkillSlots"), excludedFromCap = excludedFromCap },
		lineageSupports = lineageSupports, duplicateLineage = duplicateLineage,
		charms = { limit = charmLimit, equipped = equippedCharms, nativeEmpty = output.EmptyCharms or U.null,
			empty = output.EmptyCharms or math.max(0, charmLimit - equippedCharms) },
		allocatedNotables = allocatedNotables, groups = groups,
	}
end

function M.calc_weapon_sets()
	local build, tab = U.build(), U.build().itemsTab
	local origSet, savedHistory, wsCount = tab.activeItemSet.weaponSet or 1, U.history, tab:GetWeaponSetCount()
	local _, _, _, _, ws1, ws2, ws3 = build.spec:CountAllocNodes()
	local wsCounts = { ws1 or 0, ws2 or 0, ws3 or 0 }
	local wsShared = -math.max(wsCounts[1], wsCounts[2], wsCounts[3])
	for s = 1, math.max(wsCount, (ws3 or 0) > 0 and 3 or 2) do wsShared = wsShared + wsCounts[s] end
	local out0 = U.output()
	local wsBudget = (build.maxWeaponSets or 24) + (out0.PassivePointsToWeaponSetPoints or 0) + (out0.WeaponSetPassivePoints or 0)
	local sets = {}
	local ok, err = pcall(function()
		for s = 1, wsCount do
			tab.activeItemSet.weaponSet = s
			U.recalc()
			local out, env = U.output(), U.env()
			if env.weaponSet ~= s then
				env = build.calcsTab.calcs.initEnv(build, "CALCULATOR", { weaponSet = s, skipWeaponSetContexts = true })
				build.calcsTab.calcs.perform(env)
				out = env.player.output
			end
			local w1Slot, w2Slot = weaponSetSlotName("Weapon 1", s), weaponSetSlotName("Weapon 2", s)
			local w1 = tab.items[(tab.activeItemSet[w1Slot] and tab.activeItemSet[w1Slot].selItemId) or (tab.slots[w1Slot] and tab.slots[w1Slot].selItemId) or 0]
			local w2 = tab.items[(tab.activeItemSet[w2Slot] and tab.activeItemSet[w2Slot].selItemId) or (tab.slots[w2Slot] and tab.slots[w2Slot].selItemId) or 0]
			local disMap, disabledSkills = {}, {}
			for _, skill in ipairs(env.weaponSetValidationSkillList or env.player.activeSkillList or {}) do
				local grp, ss = skill.socketGroup, skill.activeEffect and skill.activeEffect.statSet
				if not (grp and grp.source == "Default Attack" and grp["set" .. s] == false) and ss and ss.skillFlags and ss.skillFlags.disable then
					local name = skill.activeEffect.grantedEffect and skill.activeEffect.grantedEffect.name
					if name and not disMap[name] then disMap[name] = true table.insert(disabledSkills, name) end
				end
			end
			table.sort(disabledSkills)
			table.insert(sets, {
				set = s,
				weapons = { mainHand = w1 and w1.name or U.null, mainHandType = w1 and w1.type or U.null,
					offHand = w2 and w2.name or U.null, offHandType = w2 and w2.type or U.null },
				Str = out.Str or 0, Dex = out.Dex or 0, Int = out.Int or 0,
				ReqStr = out.ReqStr or 0, ReqDex = out.ReqDex or 0, ReqInt = out.ReqInt or 0,
				attrDeficits = { Str = math.max(0, (out.ReqStr or 0) - (out.Str or 0)),
					Dex = math.max(0, (out.ReqDex or 0) - (out.Dex or 0)), Int = math.max(0, (out.ReqInt or 0) - (out.Int or 0)) },
				Spirit = out.Spirit or 0, SpiritReserved = out.SpiritReserved or 0, SpiritUnreserved = out.SpiritUnreserved or 0,
				wsPassiveCount = wsCounts[s] or 0, disabledSkills = disabledSkills,
				warnings = U.warnings(), combinedDPS = out.CombinedDPS or 0,
			})
		end
	end)
	-- SAFETY: Always restore active weapon set and history even if recalculation errors.
	tab.activeItemSet.weaponSet = origSet
	U.recalc()
	U.history = savedHistory
	if not ok then error(err, 0) end
	return { weaponSetCount = wsCount, activeWeaponSet = origSet, wsPassiveBudget = wsBudget, wsPassiveShared = wsShared, sets = sets }
end

POBMCP.synergyAuditHelpers = { classifyGroupSlot = classifyGroupSlot, groupWeaponSets = groupWeaponSets }

return M
