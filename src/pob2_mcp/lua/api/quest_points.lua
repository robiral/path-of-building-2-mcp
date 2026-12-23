--- Campaign quest rewards across PoB versions: data.questRewards rows through 0.26, cumulative build.acts rows from 0.27.
local Q = {}
local LAST_STAGE = 7

--- The per-quest reward rows, empty on a PoB version that no longer ships them.
function Q.rewards(build)
	return build.data and build.data.questRewards or {}
end

--- Passive points from the quests completed by this stage (default every act) and character level.
function Q.points(build, stage, level)
	local rewards, total = Q.rewards(build), 0
	for _, quest in ipairs(rewards) do
		if quest.questPoints and quest.Act <= (stage or LAST_STAGE) and level >= quest.AreaLevel then
			total = total + quest.questPoints
		end
	end
	-- INVARIANT: build.acts row n + 1 holds the cumulative points through act n, so stage n reaches row n + 1.
	for index, act in ipairs(not rewards[1] and build.acts or {}) do
		if index - 1 <= (stage or LAST_STAGE) and level >= act.level then total = math.max(total, act.questPoints) end
	end
	return total
end

--- True once the stage and level reach the last build.acts row, when every campaign reward is earned.
function Q.complete(build, stage, level)
	local last = build.acts and build.acts[#build.acts]
	return last ~= nil and stage >= #build.acts - 1 and level >= last.level
end

return Q
