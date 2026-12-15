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

## Build advice

Start with `build_advice(intent="create", ascendancy="Deadeye", archetype="Lightning Arrow")`
for a league starter. For a loaded build, use `intent="improve"` and specify a goal
and scope, such as faster boss kills with quiver changes only. Answer any
clarification questions before making changes. Advice leaves the build intact.

- `search_skills` checks gem variants, tags, tiers and requirements.
  `ascendancy_nodes` reads node text. Confirm actual gem access and trial rewards in game.
- `inspect_loadout` reads equipped items, allocated passives and skill groups.
  Test proposed gear, passive and skill edits in a separate desktop PoB copy.
- `check_budget` checks a complete basket in `league_start`, `capped` or
  `unlimited` mode. Supply same-league, same-currency quotes observed within
  24 hours. The server cannot fetch live prices or guarantee availability.

Read the resource index at `pob://guides`. The bundled PoB2 v0.26.0 guides cover
the Deadeye starter and endgame transitions (`pob://guides/progression`),
damage and skill feel (`pob://guides/combat`) and pricing (`pob://guides/economy`).

## Build and calculation tools

`list_classes`, `new_build`, `load_build` (share code, XML, saved file), `export_build`, `build_info`,
`set_character`, `undo`, `snapshot`, `compare_snapshot`.

Use `get_stats`, `explain_stat`, `calc_sections`, `mod_sources` and `parse_mod`
to investigate calculations. `what_if` currently accepts `set_character` only
and reverts by default. See `plan.md` for the porting roadmap.
