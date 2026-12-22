-- Read-only mechanic telemetry for orphan, Meta-skill socket, and bare-skill auditing.
local U = POBMCP.util
local M, SKILL_TYPE_NAMES = {}, {}
for name, id in pairs(SkillType or {}) do SKILL_TYPE_NAMES[id] = name end

local BARE_CANDIDATES = {
	{ "Rage I", "Free Rage on melee hits" }, { "Rapid Attacks I", "Free attack speed boost" },
	{ "Life Leech I", "Free life leech sustain" }, { "Impaling Blade I", "Free Impale on hits" },
	{ "Maim", "Free Maim debuff on physical hits" }, { "Surprise Attack", "Free Blind on hits" },
	{ "Shattering Parry", "Breaks enemy Armour on Parry" }, { "Eroding Sands", "Breaks enemy Armour on hits" },
	{ "Breaking Pin", "Breaks enemy Armour on Pin" }, { "Pin", "Free Pin crowd control" },
	{ "Culling Strike I", "Free Culling Strike finisher" }, { "Armour Demolisher I", "Amplifies Armour Break" },
	{ "Prolonged Duration I", "Free skill duration increase" }, { "Magnified Area I", "Free area of effect increase" },
	{ "Rapid Casting I", "Free cast speed boost" }, { "Rage II", "Higher Rage on melee hits" },
	{ "Rapid Attacks II", "Higher attack speed boost" }, { "Life Leech II", "Higher life leech sustain" },
	{ "Prolonged Duration II", "Higher skill duration increase" }, { "Magnified Area II", "Higher area of effect increase" },
}

local function truthyKeys(tbl)
	local out = {}
	for k, v in pairs(tbl or {}) do if v then table.insert(out, k) end end
	table.sort(out); return out
end
local function skillTypeList(raw, ordered)
	local out = {}
	if not raw then return out end
	if ordered then for _, v in ipairs(raw) do table.insert(out, SKILL_TYPE_NAMES[v] or tostring(v)) end; return out end
	for k, v in pairs(raw) do if v then table.insert(out, SKILL_TYPE_NAMES[k] or tostring(k)) end end
	table.sort(out); return out
end
local function extractStatSets(eff, withEmptyFlag)
	local out = {}
	for _, ss in ipairs((eff and eff.statSets) or {}) do
		local consts, stats = {}, {}
		for _, p in ipairs(ss.constantStats or {}) do table.insert(consts, { stat = p[1], value = p[2] }) end
		for _, s in ipairs(ss.stats or {}) do table.insert(stats, s) end
		local row = { label = ss.label or (eff and eff.name) or "", stats = stats, constantStats = consts }
		if withEmptyFlag then row.emptyBaseFlags = not next(ss.baseFlags or {}) end
		table.insert(out, row)
	end
	return out
end
local function makeStub(act, player)
	return { activeEffect = { grantedEffect = act.eff, gemData = act.gd, srcInstance = act.gi },
		actor = player, skillTypes = act.eff.skillTypes, minionSkillTypes = act.eff.minionSkillTypes }
end
local function linkApplied(act, sup)
	if not act.supSet[sup.out.name] then act.supSet[sup.out.name] = true; table.insert(act.out.supportsApplied, sup.out.name) end
	if not sup.appliedSet[act.out.name] then sup.appliedSet[act.out.name] = true; table.insert(sup.out.appliedTo, act.out.name) end
end

local function collectGearAndBlock(build, env, output, wsCount)
	local tab, spec, weapons, itemMods, hasShield = build.itemsTab, build.spec, {}, {}, false
	for _, slot in ipairs(tab.orderedSlots or {}) do
		local item = not slot.inactive and not slot.parentSlot and (not slot.nodeId or spec.allocNodes[slot.nodeId] ~= nil) and tab.items[slot.selItemId]
		if item then
			if slot.slotName:match("^Weapon") and (slot.weaponSet or 1) <= wsCount then
				table.insert(weapons, { slot = slot.slotName, type = item.type or "", weaponSet = slot.weaponSet or 1 })
			end
			local lines = {}
			for _, kind in ipairs({ "enchant", "rune", "implicit", "explicit", "buff" }) do
				for _, mod in ipairs(item[kind .. "ModLines"] or {}) do
					if item:CheckModLineVariant(mod) then
						local clean = U.clean(itemLib.applyRange(mod.line:gsub("\n", " "), mod.range or 0.5, mod.valueScalar, mod.corruptedRange))
						if clean and clean ~= "" then table.insert(lines, clean) end
					end
				end
			end
			if #lines > 0 then table.insert(itemMods, { slot = slot.slotName, item = item.name, lines = lines }) end
		end
	end
	for _, k in ipairs({ "Weapon 2", "Weapon 3" }) do
		local it = env.player.itemList and env.player.itemList[k]
		if it and (it.type == "Shield" or (it.armourData and (it.armourData.BlockChance or 0) > 0)) then hasShield = true end
	end
	local modDB = env.player.modDB
	-- INVARIANT: Matches CalcDefence.lua passive base block before ActiveBlock/Parry.
	local baseBlock = (modDB:Override(nil, "ReplaceShieldBlock") or output.ShieldBlockChance or 0) + modDB:Sum("BASE", nil, "BlockChance")
	return weapons, hasShield, baseBlock, output.EffectiveBlockChance or output.BlockChance or 0, itemMods
end

local function collectPassives(spec)
	local ids, passives = {}, {}
	for id in pairs(spec.allocNodes or {}) do table.insert(ids, id) end
	table.sort(ids)
	local curAsc, curAscBase = U.lower(spec.curAscendClassName or ""), U.lower(spec.curAscendClassBaseName or "")
	for _, id in ipairs(ids) do
		local raw = spec.allocNodes[id]
		local node, stats = (spec.hashOverrides and spec.hashOverrides[id]) or raw, {}
		for _, line in ipairs(node.sd or {}) do table.insert(stats, U.clean(line)) end
		local row = { id = id, name = node.dn or "", type = node.type or "", allocMode = raw.allocMode or 0, stats = stats }
		local uc = node.unlockConstraint or raw.unlockConstraint
		if uc then
			local reqNodes, missing = {}, {}
			for _, reqId in ipairs(uc.nodes or {}) do
				table.insert(reqNodes, reqId)
				if not spec.allocNodes[reqId] then
					local rn = (spec.nodes and spec.nodes[reqId]) or (spec.tree and spec.tree.nodes and spec.tree.nodes[reqId])
					table.insert(missing, { id = reqId, name = rn and rn.dn or tostring(reqId) })
				end
			end
			local asc = uc.ascendancy
			local mismatch = type(asc) == "string" and asc ~= "" and U.lower(asc) ~= curAsc and U.lower(asc) ~= curAscBase
			row.unlockConstraint = { nodes = reqNodes, missingNodes = missing, ascendancy = asc or U.null, ascendancyMismatch = mismatch }
		end
		table.insert(passives, row)
	end
	return passives
end

local function suggestBareSupports(build, output, target, candGems, socketedLineage)
	local out, seenFam, charLvl = {}, {}, build.characterLevel or 1
	for _, entry in ipairs(BARE_CANDIDATES) do
		if #out >= 6 then break end
		local name, gem = entry[1], candGems[entry[1]]
		local eff = gem and gem.grantedEffect
		local lv1, fam = eff and eff.levels and eff.levels[1] or {}, gem and (gem.gemFamily or gem.id)
		local reqLvl = lv1.levelRequirement or 0
		if eff and not seenFam[fam] and (lv1.spiritReservationFlat or 0) == 0 and (lv1.reservationMultiplier or 0) == 0
			and not (eff.isLineage and socketedLineage[name]) and reqLvl <= charLvl
			and calcLib.getGemStatRequirement(reqLvl, gem.reqStr, true) <= (output.Str or 0)
			and calcLib.getGemStatRequirement(reqLvl, gem.reqDex, true) <= (output.Dex or 0)
			and calcLib.getGemStatRequirement(reqLvl, gem.reqInt, true) <= (output.Int or 0)
			and calcLib.canGrantedEffectSupportActiveSkill(eff, target) then
			seenFam[fam] = true
			table.insert(out, { name = name, spiritFlat = 0, reason = entry[2] })
		end
	end
	return out
end

local function resolveApplied(group, actives, supports, liveSkills, player)
	local firstLive
	for idx, act in ipairs(actives) do
		local matched = {}
		for _, sk in ipairs(liveSkills) do
			if sk.activeEffect and (sk.activeEffect.srcInstance == act.gi or sk.activeEffect.grantedEffect == act.eff) then table.insert(matched, sk) end
		end
		if idx == 1 then firstLive = matched[1] end
		if #matched > 0 then
			local liveSups = {}
			for _, sk in ipairs(matched) do
				for _, e in ipairs(sk.effectList or {}) do
					if e.grantedEffect and e.grantedEffect.support and e.grantedEffect.hidden ~= true then
						liveSups[e.grantedEffect] = (e.gemData and e.gemData.name) or e.grantedEffect.name
					end
				end
			end
			for _, sup in ipairs(supports) do if liveSups[sup.eff] then linkApplied(act, sup) end end
			for _, sName in pairs(liveSups) do if not act.supSet[sName] then act.supSet[sName] = true; table.insert(act.out.supportsApplied, sName) end end
		elseif group.noSupports ~= true and not act.out.cannotBeSupported then
			local stub = makeStub(act, player)
			for _, sup in ipairs(supports) do if calcLib.canGrantedEffectSupportActiveSkill(sup.eff, stub) then linkApplied(act, sup) end end
		end
	end
	return firstLive
end

local function collectGroups(build, env, output, wsCount)
	local data, synHelpers = build.data, POBMCP.synergyAuditHelpers
	local activeByGroup, socketedLineage, wanted, candGems, groups = {}, {}, {}, {}, {}
	for _, e in ipairs(BARE_CANDIDATES) do wanted[e[1]] = true end
	for _, g in pairs(data.gems or {}) do if wanted[g.name] and g.grantedEffect and g.grantedEffect.support and not g.grantedEffect.hideFromSideBar then candGems[g.name] = g end end
	for _, sk in ipairs(env.player.activeSkillList or {}) do if sk.socketGroup then activeByGroup[sk.socketGroup] = activeByGroup[sk.socketGroup] or {}; table.insert(activeByGroup[sk.socketGroup], sk) end end
	for _, group in ipairs(build.skillsTab.socketGroupList or {}) do
		for _, gi in ipairs(group.enabled ~= false and group.gemList or {}) do
			local eff = gi.enabled ~= false and (gi.grantedEffect or (gi.gemData and gi.gemData.grantedEffect))
			if eff and eff.support and eff.isLineage then socketedLineage[(gi.gemData and gi.gemData.name) or gi.nameSpec or eff.name] = true end
		end
	end
	for index, group in ipairs(build.skillsTab.socketGroupList or {}) do
		local ws, actives, supports, enabledGems, isMeta, metaReqs = synHelpers.groupWeaponSets(group, wsCount), {}, {}, 0, false, {}
		for _, gi in ipairs(group.gemList or {}) do
			local eff = gi.enabled ~= false and (gi.grantedEffect or (gi.gemData and gi.gemData.grantedEffect))
			if eff then
				enabledGems = enabledGems + 1
				local gd = gi.gemData or (data.gemForSkill and data.gemForSkill[eff] and data.gems[data.gemForSkill[eff]]) or nil
				local gName = (gd and gd.name) or (gi.nameSpec ~= "" and gi.nameSpec) or eff.name or ""
				if eff.support then
					table.insert(supports, { eff = eff, appliedSet = {}, out = {
						name = gName, variantId = (gd and gd.variantId) or U.null, support = true, isLineage = eff.isLineage == true,
						tags = truthyKeys(gd and gd.tags), skillTypes = skillTypeList(eff.skillTypes, false),
						requireSkillTypes = skillTypeList(eff.requireSkillTypes, true),
						description = eff.description and U.clean(eff.description) or U.null, statSets = extractStatSets(eff, false), appliedTo = {},
					} })
				else
					local gemMeta = (eff.skillTypes and eff.skillTypes[SkillType.Meta] == true) or (gd and gd.tags and gd.tags.meta == true) or false
					if gemMeta then
						isMeta = true
						for _, add in ipairs((gd and gd.additionalGrantedEffects) or {}) do
							if add.support == true then for _, st in ipairs(skillTypeList(add.requireSkillTypes, true)) do table.insert(metaReqs, st) end end
						end
					end
					table.insert(actives, { gi = gi, gd = gd, eff = eff, supSet = {}, out = {
						name = gName, grantedEffectId = eff.id or (gd and gd.grantedEffectId) or U.null, support = false,
						fromItem = gi.fromItem == true or eff.fromItem == true, fromTree = gi.fromTree == true or eff.fromTree == true,
						cannotBeSupported = eff.cannotBeSupported == true, isMeta = gemMeta, tags = truthyKeys(gd and gd.tags),
						skillTypes = skillTypeList(eff.skillTypes, false), description = eff.description and U.clean(eff.description) or U.null,
						statSets = extractStatSets(eff, true), supportsApplied = {},
					} })
				end
			end
		end
		local firstLive = resolveApplied(group, actives, supports, activeByGroup[group] or {}, env.player)
		local outActives, outSupports, unapplied = {}, {}, {}
		for _, act in ipairs(actives) do table.insert(outActives, act.out) end
		for _, sup in ipairs(supports) do table.insert(outSupports, sup.out); if #sup.out.appliedTo == 0 then table.insert(unapplied, sup.out.name) end end
		local isBareUsable = group.enabled ~= false and group.source ~= nil and group.source ~= "Explode" and group.source ~= "Thorns"
			and group.noSupports ~= true and not isMeta and #actives > 0 and not actives[1].out.cannotBeSupported and #supports == 0 and #ws > 0
		table.insert(groups, {
			index = index, main = index == build.mainSocketGroup, enabled = not not group.enabled,
			label = group.displayLabel or group.label or "", source = group.source or U.null, slot = group.slot or U.null,
			noSupports = group.noSupports == true, includeInFullDPS = not not group.includeInFullDPS, weaponSets = ws,
			isMeta = isMeta, metaReqSkillTypes = metaReqs, nonBaseGemCount = math.max(0, enabledGems - 1),
			socketedActives = outActives, socketedSupports = outSupports, unappliedSupports = unapplied, isBareUsable = isBareUsable,
			bareSuggestions = isBareUsable and suggestBareSupports(build, output, firstLive or makeStub(actives[1], env.player), candGems, socketedLineage) or {},
		})
	end
	return groups
end

function M.audit_mechanics()
	local build, env, output = U.build(), U.env(), U.output()
	local spec, tab, wsCount = build.spec, build.itemsTab, build.itemsTab:GetWeaponSetCount()
	local configInput = setmetatable({}, { __jsontype = "object" })
	local weapons, hasShield, baseBlock, effBlock, itemMods = collectGearAndBlock(build, env, output, wsCount)
	local configTab = build.configTab
	for k, v in pairs((configTab and configTab.input) or {}) do
		if (type(v) == "boolean" or type(v) == "number")
			and (not configTab.GetDefaultState or v ~= configTab:GetDefaultState(k, type(v))) then
			configInput[k] = v
		end
	end
	return {
		className = spec.curClassName, ascendancy = spec.curAscendClassName, level = build.characterLevel,
		activeWeaponSet = tab.activeItemSet.weaponSet or 1, weaponSetCount = wsCount, weapons = weapons,
		hasShield = hasShield, baseBlockChance = baseBlock, effectiveBlockChance = effBlock, itemMods = itemMods,
		allocatedPassives = collectPassives(spec), groups = collectGroups(build, env, output, wsCount), configInput = configInput,
	}
end

POBMCP.auditMechanics = M.audit_mechanics
return M
