return function(lines, base)
	table.insert(lines, "Implicits: " .. #base.implicitLines)
	for _, line in ipairs(base.implicitLines) do
		table.insert(lines, itemLib.applyRange(line, line:find("Grants Skill") and 0 or 0.5))
	end
end
