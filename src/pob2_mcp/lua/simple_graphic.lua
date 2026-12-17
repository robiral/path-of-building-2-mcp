function SetCallback(name, func)
	__callbackTable__[name] = func
end
function GetCallback(name)
	return __callbackTable__[name]
end
function SetMainObject(object)
	__mainObject__ = object
end
local imageHandleClass = {}
imageHandleClass.__index = imageHandleClass
function NewImageHandle()
	return setmetatable({}, imageHandleClass)
end
function imageHandleClass:Load(fileName, ...)
	self.valid = true
end
local artHandleClass = {}
function artHandleClass:Size() end
function imageHandleClass:LoadArtRectangle(art, x1, y1, x2, y2, ...) end
function imageHandleClass:LoadArtArcBand(art, xC, yC, rMin, rMax, ...) end
function imageHandleClass:Unload()
	self.valid = false
end
function imageHandleClass:IsValid()
	return self.valid
end
function imageHandleClass:IsLoading()
	return false
end
function imageHandleClass:SetLoadingPriority(priority) end
function imageHandleClass:ImageSize()
	return 1, 1
end
function NewArtHandle(fileName) end
local texHandleClass = {}
Texture = {}
function Texture.new() end
function texHandleClass:Allocate(format, width, height, layerCount, mipCount) end
function texHandleClass:Load(fileName) end
function texHandleClass:Save(fileName) end
function texHandleClass:Info() end
function texHandleClass:IsValid() end
function texHandleClass:StackTextures(textures) end
function GetScreenSize()
	return 1920, 1080
end
function GetScreenScale()
	return 1
end
function SetClearColor(red, green, blue, alpha) end
function SetDrawLayer(layer, subLayer) end
function GetDrawLayer() end
function SetViewport(x, y, width, height) end
function SetBlendMode(mode) end
function SetDrawColor(escapeStr) end
function GetDrawColor() end
function SetDPIScaleOverridePercent(percent) end
function GetDPIScaleOverridePercent()
	return 1
end
function DrawImage(imgHandle, left, top, width, height, tcLeft, tcTop, tcRight, tcBottom, stackIdx, mask) end
function DrawImageQuad(imgHandle, x1, y1, x2, y2, x3, y3, x4, y4, stackIdx, mask) end
function DrawString(left, top, align, height, font, text) end
function DrawStringWidth(height, font, text)
	return 1
end
function DrawStringCursorIndex(height, font, text, cursorX, cursorY)
	return 0
end
function StripEscapes(text)
	local s, _ = text:gsub("%^%d", ""):gsub("%^x%x%x%x%x%x%x", "")
	return s
end
function GetAsyncCount()
	return 0
end
function RenderInit(flag1, ...) end
local fileSearchHandleClass = {}
function fileSearchHandleClass:NextFile() end
function fileSearchHandleClass:GetFileName() end
function fileSearchHandleClass:GetFileSize() end
function fileSearchHandleClass:GetFileModifiedTime() end
function NewFileSearch(spec, findDirectories) end
function GetCloudProvider(path)
	return nil, nil, nil
end
function SetWindowTitle(title) end
function GetCursorPos()
	return 0, 0
end
function SetCursorPos(x, y) end
function ShowCursor(doShow) end
function IsKeyDown(keyName) end
function Copy(text) end
function Paste() end
function Deflate(data, isGzip)
	return ""
end
function Inflate(data)
	return ""
end
function GetTime()
	return 0
end
function GetScriptPath()
	return ""
end
function GetRuntimePath()
	return ""
end
function GetUserPath()
	return ""
end
function MakeDir(path) end
function RemoveDir(path, recurse) end
function SetWorkDir(path) end
function GetWorkDir()
	return ""
end
function LaunchSubScript(scriptText, funcList, subList, ...) end
function AbortSubScript(ssID) end
function IsSubScriptRunning(ssID) end
function LoadModule(name, ...)
	if not name:match("%.lua") then
		name = name .. ".lua"
	end
	local func, err = loadfile(name)
	if func then
		return func(...)
	else
		error("LoadModule() error loading '" .. name .. "': " .. err)
	end
end
function PLoadModule(modName, ...)
	if not modName:match("%.lua") then
		modName = modName .. ".lua"
	end
	local func, err = loadfile(modName)
	if func then
		return PCall(func, ...)
	else
		error("PLoadModule() error loading '" .. modName .. "': " .. err)
	end
end
function PCall(func, ...)
	local ret = { pcall(func, ...) }
	if ret[1] then
		table.remove(ret, 1)
		return nil, unpack(ret)
	else
		return ret[2]
	end
end
function ConPrintf(fmt, ...)
	print(string.format(fmt, ...))
end
function ConPrintTable(tbl, noRecurse) end
function ConExecute(cmd) end
function ConClear() end
function SpawnProcess(cmdName, args) end
function OpenURL(url) end
function SetProfiling(isEnabled) end
function TakeScreenshot() end
function Restart() end
function Exit(msg) end
function SetForeground() end
