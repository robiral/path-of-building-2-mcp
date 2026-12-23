-- JSON dispatch layer between the Python MCP server and the PoB build object.
local json = require("dkjson")

POBMCP = { handlers = {}, keepNull = { config_set = true, calc_what_if = true } }

local dir = POBMCP_API_DIR
POBMCP.util = dofile(dir .. "/util.lua")
local U = POBMCP.util
U.null = json.null

local MODULES = { "build", "calc", "sections", "verify", "catalog", "loadouts", "upgrades",
	"equipment", "gems", "passives", "combat", "damage_audit", "assembly", "pools", "crafting", "optimize", "generate",
	"planner", "skill_inspect", "synergy_audit", "mechanic_audit", "bleed", "rotation", "config_coverage", "readiness",
	"passive_rebalance", "support_rank", "quest_budget" }

for _, name in ipairs(MODULES) do
	local module = dofile(dir .. "/" .. name .. ".lua")
	for method, handler in pairs(module) do
		POBMCP.handlers[method] = handler
	end
end

local function stripNulls(value)
	if type(value) ~= "table" then
		return value
	end
	for k, v in pairs(value) do
		if v == json.null then
			value[k] = nil
		else
			stripNulls(v)
		end
	end
	return value
end

local function encodeException(reason, value)
	if type(value) == "function" or type(value) == "userdata" or type(value) == "thread" then
		return json.quotestring(tostring(value))
	end
	return json.quotestring("<" .. tostring(reason) .. ">")
end

local function encode(value)
	return json.encode(value, { exception = encodeException })
end

function POBMCP.call(method, argsJson)
	local handler = POBMCP.handlers[method]
	if not handler then
		return encode({ ok = false, error = "Unknown method '" .. tostring(method) .. "'" })
	end
	local args = {}
	if argsJson and argsJson ~= "" then
		local decoded, _, err = json.decode(argsJson, 1, json.null)
		if err then
			return encode({ ok = false, error = "Bad arguments: " .. err })
		end
		args = type(decoded) == "table" and decoded or {}
		if not POBMCP.keepNull[method] then
			stripNulls(args)
		end
	end
	U.takePrompt()
	local ok, result = xpcall(function()
		return handler(args)
	end, function(err)
		if type(err) == "table" and err.pobmcp then
			return err
		end
		return { message = tostring(err), trace = debug.traceback() }
	end)
	if not ok then
		local message = result.message or tostring(result)
		if not result.pobmcp and result.trace then
			message = message .. "\n" .. result.trace
		end
		return encode({ ok = false, error = U.clean(message) })
	end
	return encode({ ok = true, result = result })
end
