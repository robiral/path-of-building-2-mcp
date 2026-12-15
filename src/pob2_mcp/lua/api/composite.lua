-- Explains PoB's summed DPS stats (CombinedDPS, TotalDotDPS, FullDPS), which have no recorded breakdown.
local U = POBMCP.util
local function context(mode)
	local input = U.build().configTab.input
	local values = { mode = mode }
	for key, value in pairs(input) do
		if key:match("^enemy") or key:match("^condition") or key == "resistancePenalty" then
			values[key] = value
		end
	end
	return values
end

local function outputAt(output, path)
	for part in path:gmatch("[^%.]+") do
		if type(output) ~= "table" then
			return nil
		end
		output = output[part]
	end
	return output
end

local AILMENTS = { "Bleed", "Poison", "Ignite" }
local DOT_PARTS = { "TotalDot", "CausticGroundDPS", "BurningGroundDPS", "CorruptingBloodDPS", "DecayDPS" }

local function cappedDot(total, lines)
	if total > data.misc.DotDpsCap then
		table.insert(lines, string.format("DoT capped at %d", data.misc.DotDpsCap))
	end
	return math.min(total, data.misc.DotDpsCap)
end

local function dotTotal(output, lines)
	local total = 0
	local function add(key)
		local value = output[key] or 0
		if value ~= 0 then
			table.insert(lines, string.format("+ %.12g (%s)", value, key))
			total = total + value
		end
	end
	for _, key in ipairs(DOT_PARTS) do
		add(key)
	end
	for _, ailment in ipairs(AILMENTS) do
		local key = ailment .. "DPS"
		add(output["Total" .. key] and "Total" .. key or key)
	end
	return cappedDot(total, lines)
end

local FULL_DOT = {
	["Best Bleed DPS"] = true, ["Best Corr. Blood DPS"] = true, ["Best Ignite DPS"] = true,
	["Best Burning Ground DPS"] = true, ["Best Poison DPS"] = true, ["Best Caustic Ground DPS"] = true,
	["Full Decay DPS"] = true, ["Full DoT DPS"] = true,
}

local function fullTotal(rows, lines)
	local hits, dot, cull = 0, 0, 0
	local cullLine
	for _, row in ipairs(rows) do
		local value = row.dps * row.count
		local line = string.format("+ %.12g x %g (%s)", row.dps, row.count, U.clean(row.name))
		if row.name == "Full Culling DPS" then
			cull, cullLine = value, line
		elseif FULL_DOT[row.name] then
			dot = dot + value
			table.insert(lines, line)
		else
			hits = hits + value
			table.insert(lines, line)
		end
	end
	local total = hits + cappedDot(dot, lines)
	if cullLine then
		table.insert(lines, cullLine)
	end
	return total + cull
end

local GAIN = { ManaLeechGainRate = "Mana", LifeLeechGainRate = "Life", EnergyShieldLeechGainRate = "EnergyShield" }

local function combined(output, ref, skill)
	if type(output[ref]) ~= "number" then
		return nil
	end
	local lines, total = {}, 0
	local function add(key)
		local value = output[key] or 0
		table.insert(lines, string.format("+ %.12g (%s)", value, key))
		total = total + value
	end
	local function multiply(key, factor)
		if factor ~= 1 then
			table.insert(lines, string.format("x %.12g (%s)", factor, key))
			total = total * factor
		end
	end
	local average = skill and skill.skillData.showAverage
	local base = average and "AverageDamage" or "TotalDPS"
	local partial = ref:match("^With(%a+)DPS$")
	if GAIN[ref] then
		add(GAIN[ref] .. "LeechRateTotal")
		add(GAIN[ref] .. "OnHitRate")
	elseif ref == "FullDPS" then
		total = fullTotal(output.SkillDPS or {}, lines)
	elseif ref == "TotalDotDPS" then
		total = dotTotal(output, lines)
	elseif ref == "CombinedDPS" then
		add(base)
		if output.ImpaleDPS then add("ImpaleDPS") end
		if not average then
			total = total + dotTotal(output, lines)
		end
		multiply("CullMultiplier", math.max(1, output.CullMultiplier or 1))
		multiply("ReservationDpsMultiplier", output.ReservationDpsMultiplier or 1)
	elseif ref == "CombinedAvg" then
		add(base)
		if average then
			local flags = skill.activeEffect.statSet.skillFlags
			for _, ailment in ipairs(AILMENTS) do
				if flags[ailment:lower()] then
					if flags[ailment:lower() .. "CanStack"] then
						lines, total = {}, 0
						add(base)
					end
					add(ailment .. "Damage")
				end
			end
			if output.ImpaleDPS then add("ImpaleDPS") end
		end
	elseif partial == "Dot" or partial == "Impale" then
		add(base)
		add(partial == "Dot" and "TotalDot" or "ImpaleDPS")
	elseif partial == "Bleed" or partial == "Poison" or partial == "Ignite" then
		add(base)
		local flags = skill.activeEffect.statSet.skillFlags
		if flags[partial:lower()] then
			local prefix = flags[partial:lower() .. "CanStack"] and "Total" or ""
			add(average and partial .. "Damage" or prefix .. partial .. "DPS")
		end
	else
		return nil
	end
	table.insert(lines, string.format("= %.12g", total))
	return lines, total
end

local DOT_TYPES = { "Physical", "Lightning", "Cold", "Fire", "Chaos" }

-- Non-stacking skill DoT: PoB keeps a breakdown per damage type but none for their sum.
local function totalDot(output)
	local lines, keys = {}, {}
	for _, damageType in ipairs(DOT_TYPES) do
		local value = tonumber(output[damageType .. "Dot"]) or 0
		if value > 0 then
			table.insert(lines, string.format("+ %.1f %s damage over time (%sDot)", value, U.lower(damageType), damageType))
			table.insert(keys, damageType .. "Dot")
		end
	end
	if #keys == 0 then
		return nil
	end
	local instance = tonumber(output.TotalDotInstance) or 0
	local total = tonumber(output.TotalDot) or 0
	if instance > 0 and math.abs(total - instance) > 0.05 then
		table.insert(lines, string.format("x %.2f (attached brands / stacking multiplier)", total / instance))
	end
	table.insert(lines, string.format("= %.1f", total))
	return lines, keys
end

local GROUND = { BurningGroundDPS = "burning ground", CausticGroundDPS = "caustic ground", CorruptingBloodDPS = "corrupting blood" }
local function hitAverage(output, key)
	local src, prefix = output, ""
	if output.PhysicalHitAverage == nil and type(output.MainHand) == "table" then
		src, prefix = output.MainHand, "MainHand."
	end
	local lines, parts = {}, {}
	for _, damageType in ipairs(DOT_TYPES) do
		local value = tonumber(src[damageType .. "HitAverage"]) or 0
		if value > 0 then
			table.insert(lines, string.format("+ %.1f %s damage per hit (%sHitAverage)", value, U.lower(damageType), damageType))
			table.insert(parts, { breakdown = prefix .. damageType })
		end
	end
	if #lines == 0 then
		return nil
	end
	table.insert(lines, string.format("= %.1f average hit (no critical strike effect to average in)", tonumber(src.AverageHit) or 0))
	if key == "AverageDamage" then
		table.insert(lines, string.format("x %s%% hit chance = %.1f average damage", U.fmt(src.HitChance or 100), tonumber(src.AverageDamage) or 0))
	end
	return lines, parts
end

-- WHY: these values are recorded without a breakdown on some code paths (no crit, non-stacking ignite, skill-made ground effects).
local function derived(output, key, actor)
	local function num(name)
		return tonumber(output[name]) or 0
	end
	if key == "AverageHit" or key == "AverageDamage" then
		return hitAverage(output, key)
	end
	if GROUND[key] and num(key) > 0 and math.abs(num(key) - num("TotalDotInstance")) < 0.05 then
		local _, keys = totalDot(output)
		local parts = {}
		for _, dotKey in ipairs(keys or {}) do
			table.insert(parts, { breakdown = dotKey })
		end
		return { string.format("The skill's own damage over time is dealt as %s:", GROUND[key]),
			string.format("= %.1f per second (TotalDotInstance)", num(key)) }, parts
	end
	local minion = actor and actor.mainSkill and actor.mainSkill.minion
	if key == "ActiveMinionLimit" and minion and minion.minionData and minion.minionData.limit then
		local limit = minion.minionData.limit
		return { string.format("%s (%s, from the skill and modifiers) x more multipliers, rounded down = %d", limit, U.clean(actor.mainSkill.activeEffect.grantedEffect.name), num(key)) },
			{ { label = limit, modName = limit, cfg = "skill" }, { label = "More minion limit", modName = "ActiveMinionLimit", cfg = "skill" } }
	end
	if key == "TotalDot" or key == "TotalDotInstance" then
		local lines, keys = totalDot(output)
		local parts = {}
		for _, dotKey in ipairs(keys or {}) do
			table.insert(parts, { breakdown = dotKey })
		end
		return lines, parts
	end
	if key == "IgniteDamage" and num("IgniteDPS") > 0 then
		return {
			string.format("%.1f ignite DPS (IgniteDPS)", num("IgniteDPS")),
			string.format("x %.2fs ignite duration (IgniteDuration)", num("IgniteDuration")),
			string.format("= %.1f damage per ignite", num("IgniteDamage")),
		}, { { breakdown = "IgniteDPS" }, { breakdown = "IgniteDuration" } }
	end
	if key == "BurningGroundDPS" and num(key) > 0 then
		if math.abs(num(key) - num("TotalDotInstance")) < 0.05 then
			return {
				"The skill's own damage over time is dealt as burning ground:",
				string.format("= %.1f per second (TotalDotInstance)", num(key)),
			}, { { breakdown = "FireDot" } }
		end
		return {
			"base burning ground DPS (DropsBurningGround)",
			"x (1 + increased fire/elemental damage) x more multipliers x (1 + fire damage over time multiplier)",
			"x enemy fire resistance and damage taken",
			string.format("= %.1f per second", num(key)),
		}, {
			{ label = "Base burning ground", modName = "DropsBurningGround" },
			{ label = "Fire damage over time", modName = { "Damage", "FireDamage", "ElementalDamage", "DotMultiplier", "FireDotMultiplier" }, cfg = "dot" },
		}
	end
end

return { combined = combined, derived = derived, context = context, outputAt = outputAt }
