local U = POBMCP.util
local M = {}

local DEX_CLASSES = { Shadow = true, Ranger = true, Huntress = true }
local CLASS_ATTR = {
	Warrior = "Strength", Duelist = "Strength", Mercenary = "Strength", Druid = "Strength",
	Ranger = "Dexterity", Huntress = "Dexterity", Shadow = "Dexterity", Monk = "Dexterity",
	Witch = "Intelligence", Sorceress = "Intelligence",
}

local EXACT = {
	["Dual Swords"] = { main = "One Hand Sword", off = "One Hand Sword", attr = "Dexterity" },
	["Dual Swords, Two Hand Sword"] = { main = "One Hand Sword", off = "One Hand Sword", attr = "Dexterity" },
	["Dagger & Parrying Shield, Dual Daggers"] = { main = "Dagger", off = "Shield", offTag = "buckler", attr = "Dexterity" },
	["Dagger"] = { main = "Dagger", off = "Dagger", attr = "Dexterity" },
	["One Hand Mace"] = { main = "One Hand Mace", off = "Shield", attr = "Strength" },
	["One Hand Mace, Two Hand Mace"] = { main = "One Hand Mace", off = "Shield", attr = "Strength" },
	["Armoured Shield"] = { main = "One Hand Mace", off = "Shield", offNotTag = "buckler", attr = "Strength" },
	["Any Shield"] = { main = "One Hand Mace", off = "Shield", attr = "Strength" },
	["Two Hand Sword"] = { main = "Two Hand Sword", attr = "Strength" },
	["Two Hand Mace"] = { main = "Two Hand Mace", attr = "Strength" },
	["Quarterstaff"] = { main = "Quarterstaff", attr = "Dexterity" },
	["Crossbow"] = { main = "Crossbow", attr = "Dexterity" },
	["Talisman"] = { main = "Talisman", attr = "Strength" },
	["Bow"] = { main = "Bow", off = "Quiver", attr = "Dexterity" },
	["Spear"] = { main = "Spear", off = "Shield", offTag = "buckler", attr = "Dexterity" },
	["Spear, Bow"] = { main = "Spear", off = "Shield", offTag = "buckler", attr = "Dexterity" },
	["Spear, Bow, Crossbow"] = { main = "Spear", off = "Shield", offTag = "buckler", attr = "Dexterity" },
	["The Unborn Lich"] = { main = "Staff", attr = "Intelligence" },
}

local CLASS_MARTIAL = {
	Duelist = { main = "One Hand Sword", off = "Shield", attr = "Strength" },
	Shadow = { main = "Dagger", off = "Shield", offTag = "buckler", attr = "Dexterity" },
	Huntress = { main = "Spear", off = "Shield", offTag = "buckler", attr = "Dexterity" },
	Ranger = { main = "Bow", off = "Quiver", attr = "Dexterity" },
	Monk = { main = "Quarterstaff", attr = "Dexterity" },
	Warrior = { main = "One Hand Mace", off = "Shield", attr = "Strength" },
	Mercenary = { main = "Crossbow", attr = "Dexterity" },
	Druid = { main = "Talisman", attr = "Strength" },
}

local DEFAULT_MARTIAL = { main = "One Hand Mace", off = "Shield", attr = "Strength" }
local RANGED_TYPES = { Bow = true, Crossbow = true }

local function clone(spec)
	return {
		main = spec.main, off = spec.off, attr = spec.attr,
		offTag = spec.offTag, offNotTag = spec.offNotTag, unarmed = spec.unarmed or false,
	}
end

local function gemRank(gem)
	local tiered = (gem.Tier or 0) > 0
	local visible = not (gem.grantedEffect and gem.grantedEffect.hideFromSideBar)
	if tiered and visible then return 4 end
	if tiered then return 3 end
	if visible then return 2 end
	return 1
end

function M.findGem(data, skill)
	if type(skill) ~= "string" or skill == "" then return nil end
	local needle = U.lower(skill)
	local best, bestRank
	for _, gem in pairs(data.gems) do
		if not gem.grantedEffect.support then
			if gem.variantId == skill or gem.id == skill then
				return gem
			end
			if U.lower(gem.name) == needle then
				local rank = gemRank(gem)
				if not best or rank > bestRank or (rank == bestRank and gem.id < best.id) then
					best, bestRank = gem, rank
				end
			end
		end
	end
	return best
end

local function martialForClass(className, meleeOnly, nonTalisman)
	local spec = CLASS_MARTIAL[className] or DEFAULT_MARTIAL
	if meleeOnly and RANGED_TYPES[spec.main] then
		if className == "Ranger" then
			return clone(CLASS_MARTIAL.Huntress)
		end
		return clone(DEFAULT_MARTIAL)
	end
	if nonTalisman and spec.main == "Talisman" then
		return clone(DEFAULT_MARTIAL)
	end
	return clone(spec)
end

function M.fromRequirement(req, className, tags)
	tags = tags or {}
	if not req or req == "" then
		if tags.minion then
			return { main = "Sceptre", off = "Focus", attr = "Intelligence", unarmed = false }
		end
		if tags.trap then
			return { main = "Trap", attr = "Intelligence", unarmed = false }
		end
		if tags.attack then
			return martialForClass(className, false, false)
		end
		return { main = "Wand", off = "Focus", attr = "Intelligence", unarmed = false }
	end
	local exact = EXACT[req]
	if exact then
		return clone(exact)
	end
	if req == "One Hand Sword" or req == "One Hand Sword, Two Hand Sword" then
		return {
			main = "One Hand Sword", off = "Shield",
			attr = DEX_CLASSES[className] and "Dexterity" or "Strength", unarmed = false,
		}
	end
	if req == "Unarmed" then
		return { attr = CLASS_ATTR[className] or "Dexterity", unarmed = true }
	end
	if req:match("^Any ") then
		return martialForClass(className, req:find("Melee", 1, true) ~= nil, req:find("non-Talisman", 1, true) ~= nil)
	end
	return martialForClass(className, false, false)
end

function M.resolve(data, skill, className)
	local gem = M.findGem(data, skill)
	if not gem then
		U.fail("Unknown equipment skill '%s'", tostring(skill))
	end
	local out = M.fromRequirement(gem.weaponRequirements, className, gem.tags)
	out.req = gem.weaponRequirements
	return out
end

return M
