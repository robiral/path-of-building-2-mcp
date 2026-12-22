--- Quest passive points per campaign stage, as the passive budget counts them for the loaded PoB version.
local U = POBMCP.util
local Q = dofile(POBMCP_API_DIR .. "/quest_points.lua")
local M = {}

--- args.levels maps a stage number to the character level reached there. Returns the quest passive points earned
--- by each stage under the same keys, so a caller sizing stage budgets shares the table passives_apply reads.
function M.quest_budget(args)
	local build, earned = U.build(), {}
	for stage, level in pairs(type(args.levels) == "table" and args.levels or {}) do
		local index = tonumber(stage)
		if not index or type(level) ~= "number" then U.fail("levels maps a stage number to a character level") end
		earned[tostring(stage)] = Q.points(build, index, level)
	end
	return earned
end

return M
