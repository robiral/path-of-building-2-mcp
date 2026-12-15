# pob2-mcp

An MCP server that runs the real [Path of Building Community for Path of Exile 2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2)
calculation engine headlessly, so an LLM can inspect and create PoE2 builds with exact numbers.

PoB2's Lua code runs in-process (LuaJIT via [lupa](https://github.com/scoder/lupa)); the server calls the same
functions the desktop app uses. The engine host, sandbox and Lua dispatch layer come from
[path-of-building-mcp](https://github.com/robiral/path-of-building-mcp) (PoE1).

## Install

```sh
pip install -e ".[dev]"
pob2-mcp setup      # shallow-clones PoB-PoE2 v0.26.0 into ~/.pob2-mcp/PathOfBuilding
pob2-mcp doctor
pob2-mcp selftest
```

Source lookup order: `POB_PATH`, `vendor/PathOfBuilding-PoE2` in this repo, then `~/.pob2-mcp/PathOfBuilding`.
`POB2_MCP_HOME` sets the data folder (the only folder the Lua engine may write to).

## Connect a client

```json
{ "mcpServers": { "path-of-building-2": { "command": "pob2-mcp", "args": ["serve"] } } }
```

## Tools (initial)

`list_classes`, `new_build`, `load_build` (share code, XML, saved file), `export_build`, `build_info`,
`set_character`, `undo`, `snapshot`, `compare_snapshot`. The porting roadmap for the remaining PoE1 toolsets
(tree, items, skills, config, calcs, coverage) is in `plan.md`.
