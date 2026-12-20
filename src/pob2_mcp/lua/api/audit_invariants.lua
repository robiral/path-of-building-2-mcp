local U = POBMCP.util
local M = {}

local EXEMPT_NODES = { [20916] = true, [49340] = true }
local EXEMPT_NAMES = { ["Blinding Strike"] = true, ["Support Straps"] = true }
local AB_SUPPORTS = { SupportArmourDemolisherPlayer = true, SupportArmourDemolisherPlayerTwo = true, SupportUruksSmeltingPlayer = true }
local SAND_SKILLS = { GladiatorsProwessPlayer = true, ChannelledSandScourPlayer = true }
local BLIND_GRANT = { "chance to blind", "blind on hit", "blinds enemies", "blind enemies", "blinding enemies" }
local AB_GRANT = { "break armour", "breaks armour", "break target armour", "break enemy armour", "armour break on hit" }
local AB_IGNORE = { "cannot break armour", "armour break taken", "armour break duration", "effect of fully broken", "consumes fully broken", "consume fully broken", "armour break it inflicts" }
local LINE_RULES = {
	{ mech = "sand_stance", any = { "sand stance", "champion of sarn" } },
	{ mech = "blind", deny = { "cannot be blinded" }, any = { "blind effect", "blinded enem", "blinded by you", "per blinded", "against blinded", "vs blinded" } },
	{ mech = "armour_break", deny = { "armour break taken" }, any = { "broken armour", "armour break" } },
	{ mech = "ignite", deny = { "ignite on you", "cannot be ignited" }, any = { "when your hit ignites", "on ignite", "if you've ignited", "ignited by you", "ignite magnitude", "ignite duration", "flammability" } },
	{ mech = "shield", any = { "holding a shield", "equipped shield" } },
	{ mech = "block", any = { "block chance", "when you block", "damage blocked", "you've blocked" } },
	{ mech = "parry", any = { "parr" } },
}

local function hasAny(text, terms)
	for _, term in ipairs(terms or {}) do if text:find(term, 1, true) then return true end end
	return false
end
local function sortedIds(map)
	local ids = {}
	for k in pairs(map or {}) do if type(k) == "number" then ids[#ids + 1] = k end end
	table.sort(ids)
	return ids
end
local function emit(out, code, severity, subject, summary, detail)
	out[#out + 1] = { code = code, severity = severity, subject = subject, summary = summary, detail = detail }
end
local function gemEffect(build, gem)
	return (gem.gemData and gem.gemData.grantedEffect) or (gem.skillId and build and build.data and build.data.skills and build.data.skills[gem.skillId])
end
local function groupActive(grp, ws) return grp ~= nil and grp.enabled ~= false and grp["set" .. ws] ~= false end
local function enabledSupports(build, grp)
	local n = 0
	for _, gem in ipairs(grp and grp.gemList or {}) do
		local ge = gem.enabled ~= false and gemEffect(build, gem)
		if ge and ge.support then n = n + 1 end
	end
	return n
end
local function grantsBlind(low)
	local body = low:gsub("cannot support.*$", "")
	return not (body:find("cannot inflict blind", 1, true) or body:find("cannot be blinded", 1, true) or body:find("blind effect", 1, true) or body:find("blinded", 1, true)) and hasAny(body, BLIND_GRANT)
end
local function grantsArmourBreak(low)
	local body = low:gsub("cannot support.*$", "")
	return not hasAny(body, AB_IGNORE) and (hasAny(body, AB_GRANT) or body:find("break %d+%% of armour") ~= nil)
end
local function hasStat(ge, pred)
	for _, set in ipairs(ge and ge.statSets or {}) do
		for _, stat in ipairs(set.stats or {}) do if pred(stat, 1) then return true end end
		for _, pair in ipairs(set.constantStats or {}) do if pred(pair[1], pair[2]) then return true end end
	end
	return false
end
local function consumesBrokenArmour(build, gemData)
	local ge = gemData and gemData.grantedEffect
	if hasStat(ge, function(k) return k:find("consume_enemy_fully_broken_armour", 1, true) ~= nil end) then return true end
	local addGe = gemData and gemData.additionalGrantedEffectId1 and build and build.data and build.data.skills and build.data.skills[gemData.additionalGrantedEffectId1]
	return addGe ~= nil and addGe.skillTypes ~= nil and addGe.skillTypes[SkillType.ConsumesFullyBrokenArmour] == true
end

local function scanSkillProducers(build, player, out, ws, prod)
	for _, sk in ipairs(player and player.activeSkillList or {}) do
		local grp, eff = sk.socketGroup, sk.activeEffect
		local ge = eff and eff.grantedEffect
		local disabled = eff and eff.statSet and eff.statSet.skillFlags and eff.statSet.skillFlags.disable
		if ge and not disabled and (not grp or groupActive(grp, ws)) then
			local st, sml, cfg = ge.skillTypes or {}, sk.skillModList, sk.skillCfg
			if (SAND_SKILLS[ge.id] or ge.name == "Blood and Sand" or st[SkillType.EntersReadiedStance]) and ge.id ~= "SandblastPlayer" then prod.sand_stance = true end
			if st[SkillType.AppliesParried] and (not grp or grp.source ~= "Default Attack" or enabledSupports(build, grp) > 0 or st[SkillType.ShieldSkill]) then prod.parry = true end
			local noBlind, noAB, noEle = false, false, false
			for _, e in ipairs(sk.effectList or {}) do
				local ege = e.grantedEffect
				if ege then
					if hasStat(ege, function(k) return k == "cannot_inflict_blind" end) then noBlind = true end
					if hasStat(ege, function(k) return k == "cannot_break_armour" end) then noAB = true end
					if hasStat(ege, function(k) return k == "deal_no_elemental_damage" or k == "cannot_inflict_elemental_ailments" end) then noEle = true end
				end
			end
			if not noBlind then
				if sml and (sml:Sum("BASE", cfg, "BlindChance") > 0 or sml:Flag(cfg, "BlindOnHit")) then prod.blind = true end
				for _, e in ipairs(sk.effectList or {}) do
					local ege = e.grantedEffect
					if ege and (grantsBlind(U.clean(ege.description or ""):lower()) or hasStat(ege, function(k, v)
						return (k:find("blind_on_hit", 1, true) or k:find("chance_to_blind", 1, true) or k:find("blind_aura", 1, true)) and (type(v) ~= "number" or v > 0)
					end)) then prod.blind = true end
				end
			end
			if not noAB and ge.id ~= "ScavengedPlatingPlayer" then
				if sml and (sml:Flag(cfg, "Condition:CanArmourBreak") or sml:Sum("BASE", cfg, "ArmourBreakPerHit") > 0) then prod.armour_break = true end
				for _, e in ipairs(sk.effectList or {}) do
					local ege = e.grantedEffect
					if ege and not AB_SUPPORTS[ege.id] and not consumesBrokenArmour(build, e.gemData) and (grantsArmourBreak(U.clean(ege.description or ""):lower())
						or hasStat(ege, function(k, v) return (k:find("break_armour_on_hit", 1, true) or k:find("armour_break_amount", 1, true)) and not k:find("increased_armour_break", 1, true) and (type(v) ~= "number" or v > 0) end)) then
						prod.armour_break = true
					end
				end
			end
			local cannotIgn = noEle or (sml and (sml:Flag(cfg, "CannotIgnite") or sml:Flag(cfg, "DealNoFire") or sml:Flag(cfg, "DealNoElemental")))
			if not cannotIgn and not hasStat(ge, function(k) return k == "base_deal_no_damage" end) then
				if sk == player.mainSkill and out then
					if (out.IgniteDPS or 0) > 0 or (out.TotalIgniteDPS or 0) > 0 or ((out.FireMin or 0) + (out.FireMax or 0) > 0) then prod.ignite = true end
				elseif st[SkillType.Fire] and st[SkillType.Hit] then prod.ignite = true end
			end
		end
	end
end

local function scanTextLines(lines, prod)
	for _, raw in ipairs(lines or {}) do
		local str = type(raw) == "table" and raw.line or raw
		if type(str) == "string" then
			local low = U.clean(str):lower()
			if grantsBlind(low) then prod.blind = true end
			if grantsArmourBreak(low) then prod.armour_break = true end
		end
	end
end

local function scanProducers(build, env, ws)
	local prod = { sand_stance = false, blind = false, armour_break = false, ignite = false, shield = false, block = false, parry = false }
	local player = env and env.player
	local db, out = player and player.modDB, player and player.output
	if out and (out.BlockChance or 0) > 0 then prod.block = true end
	local suffix, tab = ws == 1 and "" or (ws == 2 and " Swap" or (" Set " .. ws)), build and build.itemsTab
	if tab and tab.slots and tab.items then
		local off = tab.slots["Weapon 2" .. suffix]
		local offItem = off and tab.items[off.selItemId]
		if offItem and offItem.base and offItem.base.type == "Shield" then
			prod.shield, prod.block = true, true
			if offItem.base.tags and offItem.base.tags.buckler then prod.parry = true end
		end
		for slotName, slot in pairs(tab.slots) do
			local active = slotName:sub(1, 6) ~= "Weapon" or slotName == ("Weapon 1" .. suffix) or slotName == ("Weapon 2" .. suffix)
			local item = active and tab.items[slot.selItemId]
			for _, f in ipairs(item and { "implicitModLines", "explicitModLines", "enchantModLines", "runeModLines" } or {}) do scanTextLines(item[f], prod) end
		end
	end
	if db then
		if db:Sum("BASE", nil, "BlindChance") > 0 or db:Flag(nil, "BlindOnHit") then prod.blind = true end
		if db:Flag(nil, "Condition:CanArmourBreak") or db:Sum("BASE", nil, "ArmourBreakPerHit") > 0 then prod.armour_break = true end
	end
	scanSkillProducers(build, player, out, ws, prod)
	for _, id in ipairs(sortedIds(env and env.allocNodes)) do scanTextLines(env.allocNodes[id] and env.allocNodes[id].sd, prod) end
	return prod
end

local function lineDependency(low)
	for _, rule in ipairs(LINE_RULES) do
		if (not rule.deny or not hasAny(low, rule.deny)) and hasAny(low, rule.any) and (rule.mech ~= "armour_break" or not grantsArmourBreak(low)) then return rule.mech end
	end
end

local function checkUnlockConstraints(build, out)
	local spec = build and build.spec
	local alloc = spec and spec.allocNodes
	if not alloc then return end
	local curAsc = spec.curAscendClassBaseName or ""
	for _, id in ipairs(sortedIds(alloc)) do
		local node = (spec.hashOverrides and spec.hashOverrides[id]) or alloc[id]
		local uc = node and node.unlockConstraint
		if uc then
			local missing = {}
			for _, reqId in ipairs(uc.nodes or {}) do
				if type(reqId) == "number" and alloc[reqId] == nil then
					local req = spec.tree and spec.tree.nodes and spec.tree.nodes[reqId]
					missing[#missing + 1] = { id = reqId, name = req and req.dn or tostring(reqId) }
				end
			end
			local reqAsc = type(uc.ascendancy) == "string" and uc.ascendancy ~= "" and uc.ascendancy or nil
			if #missing > 0 or (reqAsc ~= nil and reqAsc ~= curAsc) then
				local name = node.dn or tostring(id)
				emit(out, "unlock_constraint_violation", "high", name, name .. " violates passive unlockConstraint prerequisites",
					{ nodeId = id, missingNodes = missing, requiredAscendancy = reqAsc, currentAscendancy = curAsc })
			end
		end
	end
end

local function checkOrphaned(build, env, ws, prod, out)
	local nodes = env and env.allocNodes or (build and build.spec and build.spec.allocNodes)
	for _, id in ipairs(sortedIds(nodes)) do
		local node = nodes[id]
		local dn = node and node.dn or tostring(id)
		if node and node.type ~= "ClassStart" and node.type ~= "AscendClassStart" and not EXEMPT_NODES[id] and not EXEMPT_NAMES[dn] then
			if (id == 24736 or dn == "Knight of Chitus") and not prod.block and not prod.parry then
				emit(out, "orphaned_mechanic", "medium", dn, dn .. " invests in Block/Parry without Block, Shield, Buckler, or Parry", { kind = "passive", nodeId = id, mechanic = "shield_or_parry" })
			elseif (id == 27513 or dn == "Material Solidification") and not prod.armour_break then
				emit(out, "orphaned_mechanic", "medium", dn, dn .. " invests in Fully Broken Armour without an Armour Break producer", { kind = "passive", nodeId = id, mechanic = "armour_break" })
			else
				local total, orphaned, mech = 0, 0, nil
				for _, rawLine in ipairs(node.sd or {}) do
					local clean = U.clean(rawLine)
					if clean ~= "" and not clean:match("^%(.*%)$") then
						total = total + 1
						local dep = lineDependency(clean:lower())
						if dep and not prod[dep] then orphaned, mech = orphaned + 1, mech or dep end
					end
				end
				if total > 0 and orphaned == total then
					emit(out, "orphaned_mechanic", "medium", dn, dn .. " depends on missing mechanic '" .. mech .. "'", { kind = "passive", nodeId = id, mechanic = mech })
				end
			end
		end
	end
	for idx, grp in ipairs(build and build.skillsTab and build.skillsTab.socketGroupList or {}) do
		if groupActive(grp, ws) then
			for _, gem in ipairs(grp.gemList or {}) do
				local ge = gem.enabled ~= false and gemEffect(build, gem)
				if ge and ge.id == "ScavengedPlatingPlayer" and not prod.armour_break then
					emit(out, "orphaned_mechanic", "medium", ge.name, ge.name .. " requires an Armour Break producer", { kind = "skill", groupIndex = idx, skillId = ge.id, mechanic = "armour_break" })
				elseif ge and ge.support and (AB_SUPPORTS[ge.id] or consumesBrokenArmour(build, gem.gemData)) and not prod.armour_break then
					emit(out, "orphaned_mechanic", "medium", ge.name, ge.name .. " requires an Armour Break producer", { kind = "support", groupIndex = idx, skillId = ge.id, mechanic = "armour_break" })
				elseif ge and ge.support and ge.id == "SupportBlindsidePlayer" and not prod.blind then
					emit(out, "orphaned_mechanic", "medium", ge.name, ge.name .. " requires a Blind producer (cannot inflict Blind)", { kind = "support", groupIndex = idx, skillId = ge.id, mechanic = "blind" })
				end
			end
		end
	end
end

local function checkMetaAndDefaults(build, env, ws, out)
	for idx, grp in ipairs(build and build.skillsTab and build.skillsTab.socketGroupList or {}) do
		if grp.enabled ~= false then
			local metaName, socketed, names = nil, 0, {}
			for _, gem in ipairs(grp.gemList or {}) do
				if gem.enabled ~= false then
					local ge = gemEffect(build, gem)
					if ge and ge.skillTypes and ge.skillTypes[SkillType.Meta] then metaName = metaName or ge.name or gem.nameSpec
					else socketed, names[#names + 1] = socketed + 1, (ge and ge.name) or gem.nameSpec or gem.skillId or "?" end
				end
			end
			if metaName and socketed > 5 then
				emit(out, "meta_socket_limit_exceeded", "high", metaName, metaName .. " has " .. socketed .. " enabled socketed gems (max 5)",
					{ groupIndex = idx, metaSkill = metaName, socketedCount = socketed, maxAllowed = 5, gems = names })
			end
		end
		local isDef = grp.source == "Default Attack" or (type(grp.source) == "string" and grp.source:sub(1, 5) == "Item:" and type(grp.slot) == "string" and grp.slot:sub(1, 6) == "Weapon")
		if isDef and groupActive(grp, ws) and enabledSupports(build, grp) == 0 then
			local first, ge
			for _, gem in ipairs(grp.gemList or {}) do
				local g = gem.enabled ~= false and gemEffect(build, gem)
				if g and not g.support then first, ge = gem, g break end
			end
			local st = ge and ge.skillTypes or {}
			if ge and ge.id ~= "ShieldBlockPlayer" and ge.name ~= "Raise Shield"
				and (st[SkillType.Attack] or st[SkillType.AppliesParried] or st[SkillType.ThrowsTrap] or (st[SkillType.Spell] and st[SkillType.Hit]))
				and not st[SkillType.Persistent] and not st[SkillType.Aura] and not st[SkillType.HasReservation] then
				local stub = { activeEffect = { grantedEffect = ge, gemData = first.gemData }, actor = env and env.player, skillTypes = st, minionSkillTypes = ge.minionSkillTypes }
				for _, cand in pairs(build and build.data and build.data.gems or {}) do
					local cge = cand.grantedEffect
					if (cand.Tier or 0) > 0 and cge and cge.support and not cge.hideFromSideBar and calcLib.canGrantedEffectSupportActiveSkill(cge, stub) then
						emit(out, "unsupported_default_attack", "medium", ge.name or grp.displayLabel or "Default Attack",
							(ge.name or "Default Attack") .. " on weapon set " .. ws .. " has 0 enabled supports",
							{ groupIndex = idx, skillId = ge.id, source = grp.source, slot = grp.slot, weaponSet = ws })
						break
					end
				end
			end
		end
	end
end

local function checkCharms(build, env, out)
	local tab = build and build.itemsTab
	if not (tab and tab.slots and tab.items) then return end
	local db = env and env.player and env.player.modDB
	local limit = db and math.max(0, math.min(3, db:Override(nil, "CharmLimit") or db:Sum("BASE", nil, "CharmLimit"))) or 0
	local slots, maxSlot = {}, 0
	for i = 1, 3 do
		local name = "Charm " .. i
		local slot = tab.slots[name]
		if slot and slot.selItemId and slot.selItemId > 0 and tab.items[slot.selItemId] then
			slots[#slots + 1] = name
			maxSlot = i
		end
	end
	if #slots > limit or maxSlot > limit then
		emit(out, "charm_slot_overflow", "high", "Charms",
			string.format("Equipped %d charm(s) (max slot Charm %d) exceeds belt CharmLimit %d.", #slots, maxSlot, limit),
			{ charmLimit = limit, equippedCount = #slots, maxSlot = maxSlot, slots = slots })
	end
end

local function checkUnresolvedGems(build, out)
	for idx, grp in ipairs(build and build.skillsTab and build.skillsTab.socketGroupList or {}) do
		if grp.enabled ~= false then
			local label = (grp.displayLabel and grp.displayLabel ~= "" and grp.displayLabel)
				or (grp.label and grp.label ~= "" and grp.label)
				or ("Socket Group " .. idx)
			for slotIdx, gem in ipairs(grp.gemList or {}) do
				if gem.enabled ~= false and gemEffect(build, gem) == nil then
					local spec, sid = tostring(gem.nameSpec or ""), gem.skillId
					emit(out, "unresolved_gem_slot", "high", label,
						string.format("Enabled gem slot %d in group %d (%s) could not be resolved (nameSpec=%q, skillId=%s).",
							slotIdx, idx, label, spec, tostring(sid or "nil")),
						{ groupIndex = idx, groupLabel = label, slotIndex = slotIdx, nameSpec = spec, skillId = sid, gemId = gem.gemId })
				end
			end
		end
	end
end

function M.inspect(build, env)
	local findings = {}
	local ws = (build and build.itemsTab and build.itemsTab.activeItemSet and build.itemsTab.activeItemSet.weaponSet) or 1
	local prod = scanProducers(build, env, ws)
	checkUnlockConstraints(build, findings)
	checkUnresolvedGems(build, findings)
	checkOrphaned(build, env, ws, prod, findings)
	checkMetaAndDefaults(build, env, ws, findings)
	checkCharms(build, env, findings)
	return findings
end

return M
