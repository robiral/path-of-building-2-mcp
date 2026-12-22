--- Combat config options: a static baseline plus every option PoB shows for the active build.
local U = POBMCP.util
local C = { static = {} }
local allowed, applied = {}, {}
for key in ([[
conditionMoving conditionStationary conditionFullLife conditionLowLife conditionFullMana conditionLowMana
conditionEnemyFullLife conditionEnemyLowLife conditionEnemyMoving conditionEnemyFrozen conditionEnemyBleeding
conditionEnemyShocked conditionShockEffect conditionEnemyChilled conditionEnemyChilledEffect conditionEnemyIgnited
conditionEnemyPoisoned conditionEnemyFireExposure conditionEnemyColdExposure conditionEnemyLightningExposure
conditionEnemyCursed conditionEnemyArmourBroken conditionEnemyStunned conditionEnemyHeavyStunned
conditionEnemyIntimidated conditionEnemyUnnerved conditionEnemyDazed conditionEnemyBlinded
usePowerCharges useFrenzyCharges useEnduranceCharges overridePowerCharges overrideFrenzyCharges overrideEnduranceCharges
buffOnslaught buffArcaneSurge buffAdrenaline buffUnholyMight multiplierRage multiplierTailwind
conditionLeeching conditionHitRecently conditionCritRecently conditionKilledRecently conditionUsingFlask
enemyDistance enemyLevel enemyFireResist enemyColdResist enemyLightningResist enemyChaosResist
multiplierCombo companionInPresence conditionUsedSkillFromReadyStanceRecently changedStance parryActive
bannerPlanted bannerValour conditionBleedAggravated multiplierWitheredStackCount conditionEnemyPinned
conditionPinnedEnemyRecently conditionEnemyImmobilised conditionEnemyElectrocuted conditionImpaledRecently
multiplierImpalesOnEnemy conditionOpenWeaknessEnemyPresence
multiplierNearbyAlly TotalCompanionLife summonCompanionEnableBuffs summonCompanionEnableCurses
conditionEnemyHasOpenWeakness conditionParriedRecently
conditionUsingCharm conditionGainedFrenzyChargeRecently windDancerStacks
]]):gmatch("%S+") do
	allowed[key] = true
end

local numeric = { count = true, integer = true, countAllowZero = true, float = true }
-- WHY: the enemy argument and config_set's own list branch set these two.
local reserved = { enemyIsBoss = true, resistancePenalty = true }
local names = {}

for _, spec in ipairs(require("Modules.ConfigOptions")) do
	if spec.var then
		names[spec.var] = true
		applied[spec.var] = spec.apply and spec or nil
		if allowed[spec.var] and (spec.apply or spec.var == "enemyLevel") then
			C.static[spec.var] = spec
		end
	end
end
names = U.sortedKeys(names)

--- True when PoB shows the option's control for the active build.
--- INVARIANT: reads PoB's last calculation, so callers run U.recalc() first.
function POBMCP.configRelevant(var)
	local control = applied[var] and U.build().configTab.varControls[var]
	local shown = control and control.shown
	if type(shown) == "function" then shown = shown() end
	return not not shown
end

local function dynamic(var)
	local spec = applied[var]
	if spec and not reserved[var] and (numeric[spec.type] or spec.type == "check" or spec.type == "list")
		and POBMCP.configRelevant(var) then
		return spec
	end
end

local function parents(spec)
	local option = spec and spec.ifOption
	return type(option) == "table" and option or { option }
end

function C.calculate(tab)
	tab:BuildModList()
	U.recalc()
end

--- The input PoB holds for an option nobody has set.
function C.default(spec)
	if spec.type == "list" and spec.defaultIndex then return spec.list[spec.defaultIndex].val end
	return spec.defaultState
end

--- Rows for the static options and the ones PoB shows, the latter marked relevant.
function C.rows(query)
	local tab, rows = U.build().configTab, {}
	U.recalc()
	for _, key in ipairs(names) do
		local relevant = dynamic(key)
		local spec = C.static[key] or relevant
		if spec and U.matches(key .. " " .. (spec.label or ""), query) then
			local row = { var = key, label = U.clean(spec.label), type = spec.type, requires = spec.ifOption,
				current = tab.input[key], relevant = relevant and true or nil }
			if spec.type == "list" then
				row.choices, row.default = {}, spec.list[spec.defaultIndex or 1].val
				for _, choice in ipairs(spec.list) do table.insert(row.choices, choice.val) end
			end
			table.insert(rows, row)
		end
	end
	return rows
end

--- Maps every key of config and extra to its spec and returns the sorted keys PoB does not show.
--- SAFETY: parents are set only to reveal their ifOption children and are restored even when PoB throws.
function C.resolve(config, extra)
	local specs, pending, saved = {}, {}, {}
	for key in pairs(config) do pending[key] = true end
	for _, key in ipairs(extra or {}) do pending[key] = true end
	for key in pairs(pending) do
		if C.static[key] then specs[key], pending[key] = C.static[key], nil end
	end
	if not next(pending) then return specs, {} end
	local tab = U.build().configTab
	local ok, err = pcall(function()
		local changed
		repeat
			C.calculate(tab)
			changed = false
			for key in pairs(pending) do
				local spec = dynamic(key)
				if spec then specs[key], pending[key] = spec, nil end
			end
			for key in pairs(pending) do
				for _, parent in ipairs(parents(applied[key])) do
					if specs[parent] and config[parent] ~= nil and not saved[parent] then
						saved[parent], changed = { tab.input[parent] }, true
						tab.input[parent] = config[parent]
					end
				end
			end
		until not changed
	end)
	if next(saved) then
		for parent, old in pairs(saved) do tab.input[parent] = old[1] end
		C.calculate(tab)
	end
	if not ok then error(err, 0) end
	return specs, U.sortedKeys(pending)
end

--- Fails unless the value suits the option and its ifOption parent holds in config or, failing that, in live.
function C.check(spec, key, value, config, live)
	if spec.type == "check" then
		if type(value) ~= "boolean" then U.fail("%s requires a boolean.", key) end
	elseif spec.type == "list" then
		local found = false
		for _, choice in ipairs(spec.list) do found = found or choice.val == value end
		if not found then U.fail("Invalid %s value for %s.", spec.type, key) end
	elseif type(value) ~= "number" or math.abs(value) > 999999 or value ~= value
		or spec.type ~= "float" and value % 1 ~= 0
		or value < 0 and spec.type ~= "integer" and spec.type ~= "countAllowZero"
		or key == "enemyLevel" and (value < 1 or value > U.build().data.misc.MaxEnemyLevel) then
		U.fail("Invalid %s value for %s.", spec.type, key)
	end
	if not spec.ifOption or not value or value == 0 then return end
	local required = parents(spec)
	for _, parent in ipairs(required) do
		local set = config[parent]
		if set == nil and live and not C.static[parent] then set = live[parent] end
		if set then return end
	end
	U.fail("%s requires %s.", key, table.concat(required, " or "))
end

POBMCP.configOptions = C
return C
