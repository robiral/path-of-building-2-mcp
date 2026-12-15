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
	local used, ascUsed = spec:CountAllocNodes()
	local mainGroup = build.skillsTab.socketGroupList[build.mainSocketGroup]
	local mainSkill = U.env().player.mainSkill
	return {
		name = build.buildName,
		className = spec.curClassName,
		ascendancy = spec.curAscendClassName,
		level = build.characterLevel,
		levelAutoMode = build.characterLevelAutoMode,
		treeVersion = spec.treeVersion,
		passivePoints = { used = used, ascendancyUsed = ascUsed },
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
		table.insert(changed, "level")
	end
	if args.levelAutoMode ~= nil then
		build.characterLevelAutoMode = args.levelAutoMode and true or false
	end
	build.configTab:BuildModList()
	return changed
end

function M.build_new(args)
	U.checkpoint("new build")
	U.main():SetMode("BUILD", false, args.name or "New build")
	U.frame()
	U.frame()
	applyCharacter({ className = args.className, ascendancy = args.ascendancy, level = args.level or 1, resetTree = true })
	U.recalc()
	return M.build_info()
end

function M.build_load_xml(args)
	if not args.xml or not args.xml:find("<PathOfBuilding", 1, true) then
		U.fail("Expected Path of Building XML (root element <PathOfBuilding2> or <PathOfBuilding>)")
	end
	U.checkpoint("load build")
	U.loadXML(args.xml, args.name)
	U.recalc()
	return M.build_info()
end

function M.build_export()
	return { xml = U.saveXML(), name = U.build().buildName }
end

function M.build_set_character(args)
	return U.mutate("set character", function()
		return { changed = applyCharacter(args) }
	end)
end

function M.build_undo(args)
	local steps = math.max(args.steps or 1, 1)
	if #U.history == 0 then
		U.fail("Nothing to undo")
	end
	local entry
	for _ = 1, math.min(steps, #U.history) do
		entry = table.remove(U.history)
	end
	U.loadXML(entry.xml, U.build().buildName)
	U.recalc()
	return { undone = entry.label, remaining = #U.history, info = M.build_info() }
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
