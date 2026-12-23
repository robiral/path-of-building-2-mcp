--- Actionable socket room/fit counts and copy-trialled gem level upgrades for build_readiness.
local U, H = POBMCP.util, POBMCP.handlers
local M = {}
local ATTRS = { { "Str", "R" }, { "Dex", "G" }, { "Int", "B" } }
local ATTR_KEYS = { "Str", "Dex", "Int" }

local function message(err)
	return U.clean(type(err) == "table" and err.message or tostring(err))
end

local function gapMap(output)
	local gaps = {}
	for _, key in ipairs(ATTR_KEYS) do
		gaps[key] = math.max(0, (output["Req" .. key] or 0) - (output[key] or 0))
	end
	return gaps
end

local function unmetMap(beforeGaps, output)
	local unmet = {}
	for _, key in ipairs(ATTR_KEYS) do
		local req, actual = output["Req" .. key] or 0, output[key] or 0
		if math.max(0, req - actual) > beforeGaps[key] then
			unmet[key] = { required = req, actual = actual }
		end
	end
	return unmet
end

--- Free support counts per colour from the 5-per-support attribute rule plus minimum free Spirit.
function M.room(build)
	local output = U.output()
	local overhead = POBMCP.attributeBudget.supportAttrOverhead(build)
	local room = {}
	for _, pair in ipairs(ATTRS) do
		room[pair[1]] = math.max(0, math.floor((output[pair[1]] or 0) / 5) - (overhead.counts[pair[2]] or 0))
	end
	local spirit = POBMCP.readinessStructure.spirit()
	if spirit.minimum ~= nil then room.spirit = spirit.minimum end
	return room
end

local function spiritFits(gem, freeSpirit)
	local first = gem.grantedEffect and gem.grantedEffect.levels and gem.grantedEffect.levels[1]
	local cost = first and first.spiritReservationFlat or 0
	return cost <= 0 or (freeSpirit ~= nil and cost <= freeSpirit)
end

local function countFits(build, entry, audit, room)
	local ctx = { index = entry.group, skill = entry.skill, meta = entry.meta, weaponSets = audit.weaponSets }
	local ok, err = pcall(POBMCP.groupSpec.describe, build, ctx)
	if not ok then return nil, nil, nil, message(err) end
	local limits = POBMCP.gemSockets.bounds({ maxSockets = entry.limit })
	local output, seen, total, attrPass, fits, failure = U.output(), {}, 0, 0, 0, nil
	for _, active in ipairs({ ctx.spec.skill, unpack(ctx.spec.socketedSkills or {}) }) do
		local okList, list = pcall(POBMCP.supportCandidates, { variantId = active, supports = ctx.spec.supports }, limits)
		if not okList then failure = failure or message(list) end
		for _, candidate in ipairs(okList and list or {}) do
			local gem = candidate.gem
			if not seen[gem.id] and not candidate.slot then
				seen[gem.id], total = true, total + 1
				if POBMCP.attributeBudget.fitsSupport(build, gem, output) then
					attrPass = attrPass + 1
					if spiritFits(gem, room.spirit) then fits = fits + 1 end
				end
			end
		end
	end
	if total == 0 and failure then return nil, nil, nil, failure end
	return total, attrPass, fits, nil
end

--- Attaches room, fits and limit to an open socket entry without running calculation trials and returns its severity.
function M.socketRoom(entry, build, audit, room)
	entry.room = { Str = room.Str, Dex = room.Dex, Int = room.Int, spirit = room.spirit }
	local total, attrPass, fits, reason = countFits(build, entry, audit, room)
	if fits ~= nil then
		entry.fits = fits
	else
		entry.fitsReason = reason
	end
	if fits == 0 then
		if total > 0 and attrPass == 0 then
			entry.limitReason = "attributes"
		elseif attrPass > 0 then
			entry.limitReason = "spirit"
		end
	elseif entry.value <= 0 then
		entry.limitReason = "no_damage_figure"
	elseif entry.estimated then
		entry.limitReason = "estimated"
	end
	return (entry.estimated or entry.value <= 0 or fits == 0) and "medium" or "high"
end

local function gemSnapshot(index)
	local output = U.output()
	local stats = POBMCP.handlers.skill_stats({ group = index, stats = { "ManaCost" } })
	local _, main = POBMCP.damageMetric(output, U.env().player.mainSkill)
	local attrs = {}
	for _, key in ipairs(ATTR_KEYS) do
		attrs[key] = { required = output["Req" .. key] or 0, actual = output[key] or 0 }
	end
	return { group = POBMCP.groupSockets.metric(index).value, main = main or 0,
		mana = stats.values and stats.values.ManaCost or 0, spirit = output.SpiritUnreserved or 0,
		gaps = gapMap(output), attrs = attrs }
end

local function findGemInstance(group, entry)
	for _, gem in ipairs(group.gemList) do
		local data = gem.enabled ~= false and gem.gemData
		if data and not data.grantedEffect.support and data.name == entry.gem and gem.level == entry.level then
			return gem
		end
	end
end

local function checkRawLevel(clone, group, entry, before)
	local gem = findGemInstance(group, entry)
	if not gem then return false, {} end
	local saved = gem.level
	gem.level = entry.attainable
	clone.skillsTab:ProcessSocketGroup(group)
	U.recalc()
	local unmet = unmetMap(before.gaps, U.output())
	gem.level = saved
	clone.skillsTab:ProcessSocketGroup(group)
	U.recalc()
	return not next(unmet), unmet
end

local function trialGem(clone, entry)
	local index = entry.group
	local group = clone.skillsTab.socketGroupList[index]
	local before = gemSnapshot(index)
	local ctx = { index = index, skill = entry.gem, meta = group.gemList and #group.gemList > 0 and group.gemList[1].gemData
		and group.gemList[1].gemData.grantedEffect and group.gemList[1].gemData.grantedEffect.skillTypes
		and group.gemList[1].gemData.grantedEffect.skillTypes[SkillType.Trigger] or false,
		weaponSets = { group.set1 ~= false and 1 or nil } }
	local okDesc, descErr = pcall(POBMCP.groupSpec.describe, clone, ctx)
	local targetGem = findGemInstance(group, entry)
	if not okDesc or not targetGem or ctx.spec.skill ~= targetGem.gemData.id then
		local usable, unmet = checkRawLevel(clone, group, entry, before)
		entry.usable = usable
		if not usable then entry.unmet = unmet end
		entry.applyReason = not okDesc and message(descErr) or "Gem is not the group's first active skill gem"
		return
	end
	local args = POBMCP.groupSpec.applyArgs(ctx)
	if ctx.main then args.gemLevel = entry.attainable else args.addGroups[1].gemLevel = entry.attainable end
	local list, main = clone.skillsTab.socketGroupList, clone.mainSocketGroup
	local saved = { unpack(list) }
	local ok, after = pcall(function()
		H.gems_apply(args)
		return gemSnapshot(index)
	end)
	for pos = math.max(#list, #saved), 1, -1 do list[pos] = saved[pos] end
	clone.mainSocketGroup, clone.calcsTab.input.skill_number = main, main
	U.recalc()
	if not ok then
		local usable, unmet = checkRawLevel(clone, group, entry, before)
		entry.usable = usable
		if not usable then entry.unmet = unmet end
		entry.applyReason = message(after)
		return
	end
	local unmet = {}
	for _, key in ipairs(ATTR_KEYS) do
		if after.gaps[key] > before.gaps[key] then unmet[key] = after.attrs[key] end
	end
	if next(unmet) then
		entry.usable, entry.unmet = false, unmet
		return
	end
	entry.usable = true
	entry.apply = args
	entry.groupDelta = after.group - before.group
	entry.mainDelta = after.main - before.main
	entry.costDelta = { mana = after.mana - before.mana, spirit = after.spirit - before.spirit }
	entry.raises = entry.groupDelta > 0 or entry.mainDelta > 0
end

--- Runs copy-based usability, apply payload and delta trials for every underleveled gem entry.
function M.trialGems(entries)
	local pending = {}
	for _, entry in ipairs(entries) do
		if entry.level < entry.attainable then pending[#pending + 1] = entry end
	end
	if not pending[1] then return end
	POBMCP.onClone(function(clone)
		for _, entry in ipairs(pending) do
			trialGem(clone, entry)
		end
	end)
end

return M
