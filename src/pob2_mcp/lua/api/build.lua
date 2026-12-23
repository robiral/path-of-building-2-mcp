-- Build lifecycle for PoE2: create, load, export, character settings, history and snapshots.
local U = POBMCP.util
local M = {}

local function findClass(tree, name)
	local lname = U.lower(name)
	for className, classId in pairs(tree.classNameMap) do
		if className:lower() == lname then
			return classId
		end
	end
	for ascName, value in pairs(tree.ascendNameMap) do
		if type(ascName) == "string" and ascName:lower() == lname then
			return value.classId, value
		end
	end
end

local function findAscendancy(spec, name)
	local lname = U.lower(name)
	if lname == "" or lname == "none" then
		return 0
	end
	local names = {}
	for id, ascendClass in pairs(spec.curClass.classes) do
		if U.lower(ascendClass.name) == lname or U.lower(ascendClass.id or "") == lname then
			return id
		end
		if id ~= 0 then
			table.insert(names, ascendClass.name)
		end
	end
	U.fail("Unknown ascendancy '%s' for %s. Options: %s", name, spec.curClassName, table.concat(names, ", "))
end

function M.build_info()
	local build = U.build()
	local spec = build.spec
	local raw, ascUsed, secondary, _, ws1, ws2, ws3 = spec:CountAllocNodes()
	local points = { used = raw, ascendancyUsed = ascUsed + secondary }
	if ws1 + ws2 + ws3 > 0 then
		points.rawUsed = raw
		points.sharedUsed = raw - ws1 - ws2 - ws3
		points.weaponSetUsed = { ws1, ws2, ws3 }
		points.used = points.sharedUsed + math.max(ws1, ws2, ws3)
	end
	local mainGroup = build.skillsTab.socketGroupList[build.mainSocketGroup]
	local mainSkill = U.env().player.mainSkill
	return {
		name = build.buildName,
		className = spec.curClassName,
		ascendancy = spec.curAscendClassName,
		level = build.characterLevel,
		levelAutoMode = build.characterLevelAutoMode,
		treeVersion = spec.treeVersion,
		passivePoints = points,
		mainSocketGroup = build.mainSocketGroup,
		mainSkillGroupLabel = mainGroup and (mainGroup.displayLabel or mainGroup.label) or nil,
		mainSkill = mainSkill and mainSkill.activeEffect and mainSkill.activeEffect.grantedEffect.name or nil,
		sidebar = U.sidebar(),
		warnings = U.warnings(),
		historyDepth = #U.history,
	}
end

function M.build_list_classes()
	local tree = U.build().spec.tree
	local out = {}
	for classId, class in pairs(tree.classes) do
		local ascendancies = {}
		for id, ascendClass in pairs(class.classes) do
			if id ~= 0 then
				table.insert(ascendancies, ascendClass.name)
			end
		end
		table.sort(ascendancies)
		table.insert(out, { classId = classId, name = class.name, base = { str = class.base_str, dex = class.base_dex, int = class.base_int }, ascendancies = ascendancies })
	end
	table.sort(out, function(a, b)
		return a.classId < b.classId
	end)
	return { classes = out }
end

local function applyCharacter(args)
	local build = U.build()
	local spec = build.spec
	local changed = {}
	if args.className then
		local classId, ascEntry = findClass(spec.tree, args.className)
		if not classId then
			U.fail("Unknown class '%s'", args.className)
		end
		if classId ~= spec.curClassId then
			if spec:CountAllocNodes() > 0 and not spec:IsClassConnected(classId) and not args.resetTree then
				U.fail("Changing class to %s would reset the passive tree. Pass resetTree=true to confirm.", args.className)
			end
			spec:SelectClass(classId)
			table.insert(changed, "class")
		end
		if ascEntry and not args.ascendancy then
			args.ascendancy = ascEntry.ascendClass.name
		end
	end
	if args.ascendancy then
		spec:SelectAscendClass(findAscendancy(spec, args.ascendancy))
		table.insert(changed, "ascendancy")
	end
	if args.level then
		build.characterLevel = math.min(math.max(math.floor(args.level), 1), 100)
		build.characterLevelAutoMode = false
		build.controls.characterLevel:SetText(build.characterLevel)
		if build.controls.levelScalingButton then
			build.controls.levelScalingButton.label = "Manual"
		end
		table.insert(changed, "level")
	end
	if args.levelAutoMode ~= nil then
		if type(args.levelAutoMode) ~= "boolean" then
			U.fail("levelAutoMode must be a boolean")
		end
		build.characterLevelAutoMode = args.levelAutoMode
		if build.controls.levelScalingButton then
			build.controls.levelScalingButton.label = args.levelAutoMode and "Auto" or "Manual"
		end
		table.insert(changed, "levelAutoMode")
	end
	build.configTab:BuildModList()
	return changed
end

function U.transaction(label, fn, copy)
	local history, build = U.history, U.build()
	U.history = { unpack(history) }
	local ok, result = pcall(function()
		if label then U.checkpoint(label) end
		U.main().modes.BUILD = LoadModule("Modules/Build")
		if copy then
			U.loadXML(U.history[#U.history].xml, build.buildName)
			U.recalc()
		end
		return fn()
	end)
	if not ok then
		U.history = history
		U.main().modes.BUILD = build
		error(result, 0)
	end
	return result
end

function M.build_new(args)
	return U.transaction("new build", function()
		U.main():SetMode("BUILD", false, args.name or "New build")
		U.frame()
		U.frame()
		applyCharacter({ className = args.className, ascendancy = args.ascendancy, level = args.level or 1, resetTree = true })
		U.recalc()
		return M.build_info()
	end)
end

function M.build_load_xml(args)
	if not args.xml or not args.xml:find("<PathOfBuilding", 1, true) then
		U.fail("Expected Path of Building XML (root element <PathOfBuilding2> or <PathOfBuilding>)")
	end
	return U.transaction("load build", function()
		U.loadXML(args.xml, args.name)
		U.recalc()
		return M.build_info()
	end)
end

function M.build_export()
	return { xml = U.saveXML(), name = U.build().buildName }
end

function M.build_set_character(args)
	return U.mutate("set character", function()
		return { changed = applyCharacter(args) }
	end, true)
end

local lists = {}
for _, option in ipairs(require("Modules.ConfigOptions")) do
	if option.var == "enemyIsBoss" or option.var == "resistancePenalty" then
		lists[option.var] = option
	end
end

function M.config_get()
	local tab = U.build().configTab
	local result = POBMCP.handlers.combat_options({})
	for _, key in ipairs(U.sortedKeys(lists)) do
		local spec, choices = lists[key], {}
		for _, choice in ipairs(spec.list) do table.insert(choices, choice.val) end
		table.insert(result.options, { var = key, type = spec.type, label = U.clean(spec.label),
			current = tab.input[key], choices = choices, default = choices[spec.defaultIndex], shown = true })
	end
	result.configSetId = tab.activeConfigSetId
	return result
end

local function listValue(spec, value)
	if value == U.null then return spec.list[spec.defaultIndex].val end
	for _, choice in ipairs(spec.list) do
		if choice.val == value then return value end
	end
	U.fail("Invalid value for %s", spec.var)
end

function M.config_set(args)
	local changes = args.changes
	if type(changes) ~= "table" or not next(changes) then U.fail("Supply config changes") end
	return U.mutate("set config", function()
		local tab, options = U.build().configTab, POBMCP.configOptions
		local config, resets, combat = {}, {}, false
		for key in pairs(options.static) do config[key] = tab.input[key] end
		for key, value in pairs(changes) do
			if lists[key] then
				tab.input[key] = listValue(lists[key], value)
			else
				combat = true
				if value == U.null then
					config[key] = nil
					table.insert(resets, key)
				else
					config[key] = value
				end
			end
		end
		if combat then
			local specs, missing = options.resolve(config, resets)
			if missing[1] then U.fail("Unsupported config option '%s'", tostring(missing[1])) end
			for _, key in ipairs(resets) do tab.input[key] = options.default(specs[key]) end
			local enemies = { None = "mapping", Boss = "boss", Pinnacle = "pinnacle" }
			local enemy = enemies[tab.input.enemyIsBoss]
			if not enemy then U.fail("Combat edits require mapping, boss or pinnacle") end
			POBMCP.handlers.combat_apply({ enemy = enemy, config = config })
		end
		tab:UpdateControls()
		tab:BuildModList()
		local notShown = {}
		for _, key in ipairs(U.sortedKeys(changes)) do
			if not lists[key] and options.static[key] and not POBMCP.configEligible(key) then
				table.insert(notShown, key)
			end
		end
		local result = M.config_get()
		if notShown[1] then result.notShown = notShown end
		return result
	end, true)
end

function M.build_undo(args)
	local steps = math.max(args.steps or 1, 1)
	if #U.history == 0 then
		U.fail("Nothing to undo")
	end
	return U.transaction(nil, function()
		local entry
		for _ = 1, math.min(steps, #U.history) do
			entry = table.remove(U.history)
		end
		U.loadXML(entry.xml, entry.name)
		U.recalc()
		return { undone = entry.label, remaining = #U.history, info = M.build_info() }
	end)
end

function M.build_snapshot(args)
	local name = args.name or ("snapshot " .. tostring(#U.sortedKeys(U.snapshots) + 1))
	U.snapshots[name] = { xml = U.saveXML(), stats = U.statSnapshot() }
	return { saved = name, snapshots = U.sortedKeys(U.snapshots) }
end

function M.build_compare(args)
	local snap = U.snapshots[args.name or ""]
	if not snap then
		U.fail("No snapshot named '%s'", tostring(args.name))
	end
	return { from = args.name, to = "current build", changes = U.statDiff(snap.stats, U.statSnapshot(), args.limit or 80) }
end

return M
