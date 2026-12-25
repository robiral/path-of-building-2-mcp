local U = POBMCP.util
local M = {}

local DEX_CLASSES = { Shadow = true, Ranger = true, Huntress = true }
local ATTR_DEF = { Strength = "Armour", Dexterity = "Evasion", Intelligence = "EnergyShield" }
local DEF_ORDER = { "Armour", "Evasion", "EnergyShield" }

local CLASS_PROFILE = {
	Warrior = { attr = "Strength", defences = { "Armour" } },
	Ranger = { attr = "Dexterity", defences = { "Evasion" } },
	Huntress = { attr = "Dexterity", defences = { "Evasion" } },
	Witch = { attr = "Intelligence", defences = { "EnergyShield" } },
	Sorceress = { attr = "Intelligence", defences = { "EnergyShield" } },
	Duelist = { attr = "Strength", secondaryAttr = "Dexterity", defences = { "Armour", "Evasion" } },
	Mercenary = { attr = "Strength", secondaryAttr = "Dexterity", defences = { "Armour", "Evasion" } },
	Shadow = { attr = "Dexterity", secondaryAttr = "Intelligence", defences = { "Evasion", "EnergyShield" } },
	Monk = { attr = "Dexterity", secondaryAttr = "Intelligence", defences = { "Evasion", "EnergyShield" } },
	Druid = { attr = "Strength", secondaryAttr = "Intelligence", defences = { "Armour", "EnergyShield" } },
}

local ASCENDANCY_CLASS = {
	["Titan"] = "Warrior", ["Warbringer"] = "Warrior", ["Smith of Kitava"] = "Warrior",
	["Deadeye"] = "Ranger", ["Pathfinder"] = "Ranger",
	["Amazon"] = "Huntress", ["Ritualist"] = "Huntress", ["Spirit Walker"] = "Huntress",
	["Infernalist"] = "Witch", ["Blood Mage"] = "Witch", ["Lich"] = "Witch", ["Abyssal Lich"] = "Witch",
	["Stormweaver"] = "Sorceress", ["Chronomancer"] = "Sorceress", ["Disciple of Varashta"] = "Sorceress",
	["Knight"] = "Duelist", ["Master at Arms"] = "Duelist",
	["Witchhunter"] = "Mercenary", ["Gemling Legionnaire"] = "Mercenary", ["Tactician"] = "Mercenary",
	["Assassin"] = "Shadow", ["Infiltrator"] = "Shadow",
	["Invoker"] = "Monk", ["Acolyte of Chayula"] = "Monk", ["Martial Artist"] = "Monk",
	["Oracle"] = "Druid", ["Shaman"] = "Druid",
}

local function classAttr(className, ascendancyName)
	local base = M.classProfile(className, ascendancyName)
	return base and base.attr or "Dexterity"
end

function M.classProfile(className, ascendancyName)
	local asc = type(ascendancyName) == "string" and ascendancyName ~= "" and ascendancyName ~= "None" and ascendancyName or nil
	local resolvedClass = (asc and ASCENDANCY_CLASS[asc]) or className
	local base = CLASS_PROFILE[resolvedClass]
	if not base then return nil end
	local defs = {}
	for i, d in ipairs(base.defences) do defs[i] = d end
	return { attr = base.attr, secondaryAttr = base.secondaryAttr, defences = defs, className = resolvedClass }
end

local function secondaryFromGem(gem, primary)
	if not gem then return nil end
	local bestAttr, bestReq = nil, 0
	for _, pair in ipairs({ { "Strength", gem.reqStr or 0 }, { "Dexterity", gem.reqDex or 0 }, { "Intelligence", gem.reqInt or 0 } }) do
		if pair[1] ~= primary and pair[2] > bestReq then
			bestAttr, bestReq = pair[1], pair[2]
		end
	end
	return bestAttr
end

local function applyProfile(spec, className, ascendancyName, gem)
	local base = M.classProfile(className, ascendancyName)
	local secondary = secondaryFromGem(gem, spec.attr)
	if not secondary and base then
		if base.secondaryAttr and base.secondaryAttr ~= spec.attr then
			secondary = base.secondaryAttr
		elseif base.attr and base.attr ~= spec.attr then
			secondary = base.attr
		end
	end
	spec.secondaryAttr = secondary
	local want = {}
	if ATTR_DEF[spec.attr] then want[ATTR_DEF[spec.attr]] = true end
	if secondary and ATTR_DEF[secondary] then want[ATTR_DEF[secondary]] = true end
	local defences = {}
	for _, key in ipairs(DEF_ORDER) do
		if want[key] then table.insert(defences, key) end
	end
	spec.defences = defences
	return spec
end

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
		mainTag = spec.mainTag, mainNotTag = spec.mainNotTag,
		offTag = spec.offTag, offNotTag = spec.offNotTag, unarmed = spec.unarmed or false,
	}
end

local function hollowPalm()
	local build = U and U.build and U.build()
	return build and build.spec and build.spec.allocNodes and build.spec.allocNodes[64601] ~= nil or false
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

function M.fromRequirement(req, className, tags, ascendancyName)
	tags = tags or {}
	local base = M.classProfile(className, ascendancyName)
	local resolvedClass = (base and base.className) or className
	className = resolvedClass or className
	local out
	if not req or req == "" then
		if tags.minion then
			out = { main = "Sceptre", off = "Focus", attr = "Intelligence", unarmed = false }
		elseif tags.trap then
			out = { main = "Trap", attr = "Intelligence", unarmed = false }
		elseif tags.attack then
			out = martialForClass(className, false, false)
		else
			out = { main = "Wand", off = "Focus", attr = "Intelligence", unarmed = false }
		end
	elseif req == "Quarterstaff" and hollowPalm() then
		out = { attr = "Dexterity", unarmed = true }
	elseif (req == "Spear, Bow" or req == "Spear, Bow, Crossbow") and resolvedClass == "Ranger" then
		out = clone(EXACT["Bow"])
	elseif EXACT[req] then
		out = clone(EXACT[req])
	elseif req == "One Hand Sword" or req == "One Hand Sword, Two Hand Sword" then
		out = {
			main = "One Hand Sword", off = "Shield",
			attr = DEX_CLASSES[className] and "Dexterity" or "Strength", unarmed = false,
		}
	elseif req == "Unarmed" then
		out = { attr = classAttr(className, ascendancyName), unarmed = true }
	elseif req:match("^Any ") then
		out = martialForClass(className, req:find("Melee", 1, true) ~= nil, req:find("non-Talisman", 1, true) ~= nil)
	else
		out = martialForClass(className, false, false)
	end
	if out.main == "Crossbow" and (tags.ammunition or (not tags.grenade and not tags.totem)) then
		out.mainNotTag = "cannon"
	end
	return applyProfile(out, className, ascendancyName, nil)
end

function M.resolve(data, skill, className, ascendancyName)
	local gem = M.findGem(data, skill)
	if not gem then
		U.fail("Unknown equipment skill '%s'", tostring(skill))
	end
	local out = M.fromRequirement(gem.weaponRequirements, className, gem.tags, ascendancyName)
	applyProfile(out, className, ascendancyName, gem)
	out.req = gem.weaponRequirements
	return out
end

function M.matchesKind(base, kind)
	if kind == "Quarterstaff" then return base.tags.warstaff == true end
	if kind == "Staff" then return base.type == "Staff" and base.tags.staff == true end
	return base.type == kind
end

function M.defScore(base, defences)
	if not base.armour or not defences or #defences == 0 then return 0 end
	local want, matched, present = {}, 0, 0
	for _, key in ipairs(defences) do want[key] = true end
	for _, key in ipairs(DEF_ORDER) do
		if (base.armour[key] or 0) > 0 then
			present = present + 1
			if want[key] then matched = matched + 1 end
		end
	end
	if matched == #defences and present == #defences then return 8 end
	if matched > 0 then return 2 * matched / math.max(1, present) end
	return 0
end

return M
