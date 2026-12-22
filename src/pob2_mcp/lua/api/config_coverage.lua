--- Config coverage: the options PoB shows for the active build and what each unset one would change.
local U, H = POBMCP.util, POBMCP.handlers
local C = POBMCP.configOptions
local M = {}
local MAX_TRIALS = 80
local NUMERIC = { count = true, integer = true, countAllowZero = true, float = true }
-- WHY: enemy stat overrides and campaign rewards describe the encounter and the character, not a combat state.
local OMITTED = { ["Enemy Stats"] = true, ["Quest Rewards"] = true }
local IMPLIES = {
	{ gate = "ifCond", used = "conditionsUsed", keys = { "implyCond", "implyCondList" } },
	{ gate = "ifMinionCond", used = "minionConditionsUsed", keys = { "implyMinionCond" } },
	{ gate = "ifEnemyCond", used = "enemyConditionsUsed", keys = { "implyEnemyCond" } },
}

local options = {}
do
	local section, ungated = nil, {}
	for _, spec in ipairs(require("Modules.ConfigOptions")) do
		if spec.section then
			section = spec.section
		elseif spec.var and spec.apply and not OMITTED[section] then
			local gated = false
			for key in pairs(spec) do gated = gated or key:find("^if") ~= nil end
			table.insert(gated and options or ungated, { spec = spec, section = section })
		end
	end
	-- WHY: options PoB gates on the build are trialled before the always-shown ones when the cap bites.
	for _, option in ipairs(ungated) do table.insert(options, option) end
end

local function list(value)
	return type(value) == "table" and value or { value }
end

--- Runs fn on a throwaway copy of the active build, then puts the live build and its history back.
function POBMCP.onClone(fn)
	local build, history = U.build(), U.history
	local ok, result = pcall(function()
		H.build_load_xml(H.build_export())
		local clone = U.build()
		if clone.skillsTab then clone.skillsTab:UpdateGlobalGemCountAssignments() end
		return fn(clone)
	end)
	U.main().modes.BUILD, U.history = build, history
	if build.itemsTab then build.itemsTab:PopulateSlots() end
	if build.skillsTab then build.skillsTab:UpdateGlobalGemCountAssignments() end
	U.recalc()
	if not ok then error(result, 0) end
	return result
end

local function metric()
	local name, value = POBMCP.damageMetric(U.output(), U.env().player.mainSkill)
	return value or 0, name
end

local function percent(before, after)
	if before > 0 then return U.round((after - before) / before * 100, 2) end
	return after > 0 and 100 or 0
end

-- INVARIANT: mirrors implyCond in PoB's ConfigTab, which is local there: a set option whose implied condition the build uses.
local function impliedConditions(tab, env)
	local implied = {}
	for _, option in ipairs(options) do
		local spec = option.spec
		for _, rule in ipairs(tab.input[spec.var] and IMPLIES or {}) do
			for _, key in ipairs(rule.keys) do
				for _, condition in ipairs(list(spec[key])) do
					if env[rule.used][condition] then implied[rule.gate .. ":" .. condition] = spec.var end
				end
			end
		end
	end
	return implied
end

local function impliedBy(spec, implied)
	for _, rule in ipairs(IMPLIES) do
		for _, condition in ipairs(list(spec[rule.gate])) do
			local source = implied[rule.gate .. ":" .. condition]
			if source and source ~= spec.var then return source end
		end
	end
end

-- WHY: no option declares its ceiling. PoB reports one as Maximum<Stack> or <Charges>Max for the stat the option sets.
local function naturalCap(spec, output)
	local player, enemy = new("ModList"):ModList(), new("ModList"):ModList()
	if not pcall(spec.apply, 1, player, enemy, U.build()) then return nil end
	for _, mods in ipairs({ player, enemy }) do
		for _, mod in ipairs(mods) do
			local name = mod.name:gsub("^Multiplier:", "")
			local cap = output["Maximum" .. name:gsub("Stacks?$", "")] or output[name .. "Max"]
			if type(cap) == "number" and cap > 0 then return cap end
		end
	end
end

local function trialValues(tab, spec, current, output)
	if spec.type == "check" then return { true } end
	if NUMERIC[spec.type] then
		local cap = naturalCap(spec, output)
		if cap and cap ~= current then return { cap } end
		return nil, "no natural maximum"
	end
	if spec.type ~= "list" then return nil, "no trial value" end
	local values, default = {}, tab:GetDefaultState(spec.var, type(current))
	for _, choice in ipairs(spec.list) do
		if choice.val ~= current and choice.val ~= default then table.insert(values, choice.val) end
	end
	if not values[1] then return nil, "no alternative choice" end
	return values
end

local function isSet(tab, spec, current)
	if spec.type == "check" then return current == true end
	return current ~= nil and current ~= tab:GetDefaultState(spec.var, type(current))
end

local function collect(tab, result)
	local env, output = U.env(), U.output()
	local implied = impliedConditions(tab, env)
	for _, option in ipairs(options) do
		local spec = option.spec
		if POBMCP.configRelevant(spec.var) then
			local current = tab.input[spec.var]
			local row = { var = spec.var, label = U.clean(spec.label), type = spec.type, section = option.section,
				current = current == nil and U.null or current }
			if isSet(tab, spec, current) then
				table.insert(result.set, row)
			else
				local source = impliedBy(spec, implied)
				if source then
					row.reason = "already implied by " .. source
				else
					row.values, row.reason = trialValues(tab, spec, current, output)
				end
				table.insert(result.unset, row)
			end
		end
	end
end

local function trial(tab, var, value)
	local saved = tab.input[var]
	tab.input[var] = value
	local ok, after = pcall(function()
		C.calculate(tab)
		return (metric())
	end)
	tab.input[var] = saved
	if not ok then error(after, 0) end
	return after
end

local function measure(tab, result, cap)
	for _, row in ipairs(result.unset) do
		local values = row.values or {}
		row.values = nil
		if result.tested + #values > cap then values, row.reason = {}, "trial cap reached" end
		for _, value in ipairs(values) do
			local ok, after = pcall(trial, tab, row.var, value)
			result.tested = result.tested + 1
			if not ok then
				row.reason = "trial failed"
			elseif not row.metricAfter or after > row.metricAfter then
				row.trial, row.metricAfter = value, after
			end
		end
		if row.metricAfter then
			row.metricBefore, row.deltaPercent = result.metricBefore, percent(result.metricBefore, row.metricAfter)
		else
			row.trial, result.skipped = U.null, result.skipped + 1
		end
	end
	table.sort(result.unset, function(a, b)
		local da, db = a.deltaPercent or -math.huge, b.deltaPercent or -math.huge
		if da ~= db then return da > db end
		return a.var < b.var
	end)
end

--- Lists shown config options as set and unset and trials each unset one on a copy of the build.
--- A row without a trial value carries trial = null and a reason. args.group measures another socket group.
function M.config_coverage(args)
	local cap, index = args.cap or MAX_TRIALS, args.group
	if type(cap) ~= "number" or cap % 1 ~= 0 or cap < 0 or cap > MAX_TRIALS then
		U.fail("Expected cap 0 through %d", MAX_TRIALS)
	end
	local group = index ~= nil and U.build().skillsTab.socketGroupList[index]
	if index ~= nil and not (group and group.enabled) then
		U.fail("Unknown or disabled socket group %s", tostring(index))
	end
	return POBMCP.onClone(function(clone)
		if index then
			clone.mainSocketGroup, clone.calcsTab.input.skill_number = index, index
		end
		U.recalc()
		local before, name = metric()
		local result = { group = clone.mainSocketGroup, skill = U.env().player.mainSkill.activeEffect.grantedEffect.name,
			metric = name, metricBefore = before, set = {}, unset = {}, tested = 0, skipped = 0, cap = cap }
		collect(clone.configTab, result)
		measure(clone.configTab, result, cap)
		return result
	end)
end

return M
