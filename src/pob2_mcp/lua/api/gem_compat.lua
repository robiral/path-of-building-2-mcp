local U = POBMCP.util
local M = {}

local tagToSkillType = {}
for name, id in pairs(SkillType or {}) do tagToSkillType[name:lower()] = id end
for tag, id in pairs({
	chaining = SkillType and SkillType.Chains, channelling = SkillType and SkillType.Channel,
	totem = SkillType and SkillType.SummonsTotem, curse = SkillType and SkillType.AppliesCurse,
	trap = SkillType and SkillType.ThrowsTrap,
}) do tagToSkillType[tag] = id end

function M.activeEffects(gem)
	local out, list = {}, gem and (gem.grantedEffectList or { gem.grantedEffect }) or {}
	for i = 1, #list do
		local eff = list[i]
		if eff and not eff.support and not eff.hideFromSideBar and eff.statSets and eff.statSets[1] then
			table.insert(out, eff)
		end
	end
	return out
end

function M.compatible(active, support, limit)
	if support.Tier > limit.maxTier or support.grantedEffect.levels[1].levelRequirement > limit.level then
		return false
	end
	local player = U.env().player
	for _, eff in ipairs(M.activeEffects(active)) do
		if calcLib.canGrantedEffectSupportActiveSkill(support.grantedEffect, {
			activeEffect = { grantedEffect = eff, gemData = active }, actor = player,
			skillTypes = eff.skillTypes, minionSkillTypes = eff.minionSkillTypes,
		}) then return true end
	end
	return false
end

function M.groupSkills(group, activeGem)
	local allowed, skills = {}, {}
	for _, eff in ipairs(M.activeEffects(activeGem)) do allowed[eff] = true end
	for _, skill in ipairs(U.env().player.activeSkillList) do
		if skill.socketGroup == group and allowed[skill.activeEffect.grantedEffect] then
			table.insert(skills, skill)
		end
	end
	return skills
end

function M.supportsApplied(group, activeGem, supportGem, skills)
	for _, skill in ipairs(skills or M.groupSkills(group, activeGem)) do
		for _, effect in ipairs(skill.effectList) do
			if effect.grantedEffect == supportGem.grantedEffect then return true end
		end
	end
	return false
end

local function collectTypes(target, source)
	for st, enabled in pairs(source or {}) do
		if enabled then target[st] = true end
	end
end

function M.priority(active, support)
	local effects, extra = M.activeEffects(active), nil
	if active.tags.minion or #effects > 1 then
		extra = {}
		for _, eff in ipairs(effects) do
			if active.tags.minion then collectTypes(extra, eff.minionSkillTypes) end
			if #effects > 1 and eff ~= active.grantedEffect then collectTypes(extra, eff.skillTypes) end
		end
	end
	local matches, generic = 0, true
	for tag in pairs(support.tags) do
		if tag ~= "support" then
			generic = false
			local st = extra and tagToSkillType[tag]
			if active.tags[tag] or (st and extra[st]) then matches = matches + 1 end
		end
	end
	if not generic and matches == 0 then return end
	for _, stat in ipairs(support.grantedEffect.statSets[1].constantStats or {}) do
		if stat[1]:find("cost") and stat[2] < 0 or stat[1]:find("damage") and stat[2] > 0 then
			return matches + 4
		end
	end
	return matches
end

return M
