local U = POBMCP.util
local M = {}
local steps = { "passives", "equipment", "gems", "combat" }
local stats = { "Life", "EnergyShield", "FireResist", "ColdResist", "LightningResist", "ChaosResist",
	"Str", "Dex", "Int", "ReqStr", "ReqDex", "ReqInt", "SpiritUnreserved", "ManaUnreserved", "CombinedDPS", "FullDPS" }

local function validate()
	local output = U.output()
	local problem = U.mainSkillProblem()
	if problem then U.fail(problem) end
	local build = U.build()
	local group = build.skillsTab.socketGroupList[build.mainSocketGroup]
	if group and not group.enabled then U.fail("Main skill group is disabled") end
	for _, key in ipairs({ "Str", "Dex", "Int" }) do
		if output[key] < (output["Req" .. key] or 0) then
			U.fail("Insufficient %s after assembly", key)
		end
	end
	if output.SpiritUnreserved < 0 then U.fail("Insufficient spirit after assembly") end
end

local function apply(args)
	local result, warnings = {}, {}
	for _, step in ipairs(steps) do
		if args[step] then
			local change = POBMCP.handlers[step .. "_apply"](args[step])
			result[step] = change
			for _, warning in ipairs(change.warnings) do
				warnings[warning] = true
			end
		end
	end
	validate()
	for _, warning in ipairs(U.warnings()) do warnings[warning] = true end
	if args.gems and (U.output().CombinedDPS or 0) <= 0 then
		warnings["No positive main skill CombinedDPS measured. Check combat_report before using this build."] = true
	end
	result.warnings = U.sortedKeys(warnings)
	result.stats = POBMCP.handlers.calc_stats({ stats = stats }).values
	result.info = POBMCP.handlers.build_info()
	return result
end

local function stage(args, build)
	U.checkpoint("assemble build")
	U.main().modes.BUILD = LoadModule("Modules/Build")
	U.loadXML(U.history[#U.history].xml, build.buildName)
	U.recalc()
	return apply(args)
end

function M.assembly_apply(args)
	if not next(args) then U.fail("Specify at least one build edit") end
	local history, build = U.history, U.build()
	U.history = { unpack(history) }
	local ok, result = pcall(stage, args, build)
	if not ok then
		U.history = history
		U.main().modes.BUILD = build
		error(result, 0)
	end
	return result
end

return M
