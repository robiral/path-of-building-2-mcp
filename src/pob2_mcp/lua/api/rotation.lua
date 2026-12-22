local U = POBMCP.util
local stats = dofile(POBMCP_API_DIR .. "/rotation_stats.lua")
local M = {}

local function configure(saved, config)
	POBMCP.handlers.build_load_xml(saved)
	local changes = {}
	for key, value in pairs(config or {}) do
		if key == "conditionReadied" then
			if type(value) ~= "boolean" then U.fail("conditionReadied requires a boolean") end
			U.build().configTab.input[key] = value
		else
			changes[key] = value
		end
	end
	if next(changes) then POBMCP.handlers.config_set({ changes = changes }) end
	local build = U.build()
	build.skillsTab:UpdateGlobalGemCountAssignments()
	build.configTab:BuildModList()
	return build
end

local function role(types)
	if types[SkillType.Banner] then return "banner" end
	if types[SkillType.CreatesCompanion] or types[SkillType.Companion] then return "companion" end
	if types[SkillType.Minion] or types[SkillType.CreatesMinion] then return "minion" end
	if types[SkillType.TriggersOtherSkill] or types[SkillType.Triggered] then return "trigger" end
	if types[SkillType.Persistent] then return "persistent" end
	return "skill"
end

local function omissions(actions)
	local planned, missing = {}, {}
	for _, action in ipairs(actions) do planned[action.group] = true end
	for index, group in ipairs(U.build().skillsTab.socketGroupList) do
		if group.enabled and not planned[index] then
			local gem = group.gemList[1] or {}
			local effect = data.skills[gem.skillId] or gem.grantedEffect or gem.gemData and gem.gemData.grantedEffect or {}
			table.insert(missing, { group = index, name = effect.name or group.displayLabel or gem.nameSpec or "Unknown",
				role = role(effect.skillTypes or {}) })
		end
	end
	return missing
end

local function measure(plan)
	local saved = POBMCP.handlers.build_export()
	local report = { snapshots = {}, omittedGroups = omissions(plan.actions), reasons = {
		"Unverified secondary effects, proc rates and overlapping hits require explicit events.",
	} }
	for _, warning in ipairs(U.warnings()) do table.insert(report.reasons, warning) end
	if #report.omittedGroups > 0 then
		table.insert(report.reasons, "Unscheduled groups may affect buffs but receive no independent damage.")
	end
	local windows = plan.windows or {}
	if #windows == 0 then windows = { {} } end
	for w, window in ipairs(windows) do
		local build = configure(saved, window.config)
		for i, action in ipairs(plan.actions) do
			local row = stats.snapshot(build, action)
			row.action, row.window = i, w
			table.insert(report.snapshots, row)
		end
	end
	return report
end

function M.rotation_snapshots(args)
	local build, history = U.build(), U.history
	local ok, result = pcall(measure, args.plan)
	U.main().modes.BUILD, U.history = build, history
	build.itemsTab:PopulateSlots()
	build.skillsTab:UpdateGlobalGemCountAssignments()
	U.recalc()
	if not ok then error(result, 0) end
	return result
end

return M
