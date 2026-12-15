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

## Generate a build

Call `generate_build(ascendancy="Deadeye", skill="Lightning Arrow")` or
`generate_build(ascendancy="Stormweaver", skill="Spark")`. Generation runs in a
separate PoB instance. It leaves the active build and undo history intact.

Check `status` and `failures`. For a complete route, import the last entry's
`code` in `stages` for all seven linked sets. Import an earlier code to restore
that stage's level. Compare `combat.sustainedDPS` with `combat.burstDPS` and
check the resource limits before assuming continuous use. Equipment is modeled.
See `pob://guides/construction` for survival floors, purchases and verification.

## Build advice

Start with `build_advice(intent="create", ascendancy="Deadeye", archetype="Lightning Arrow")`
for a league starter. For a loaded build, use `intent="improve"` and specify a goal
and scope, such as faster boss kills with quiver changes only. Answer any
clarification questions before making changes. Advice leaves the build intact.

- `search_skills` checks gem variants, tags, tiers and requirements.
  `ascendancy_nodes` reads node text. Confirm actual gem access and trial rewards in game.
- `inspect_loadout` reads equipped items, allocated passives and skill groups.
  Discover options with `equipment_candidates`, `passives_search`, `gems_supports`
  and `combat_options`. After approval, apply scoped edits with `assemble_build`
  and compare `combat_report` before and after. One `undo` reverts the batch.
- `check_budget` checks a complete basket in `league_start`, `capped` or
  `unlimited` mode. Supply same-league, same-currency quotes observed within
  24 hours. Advice works offline. For `discover_league`, call `economy_leagues()`
  and retry with its `current` ID. Keep an explicit league. If offline, supply
  the league and dated offers or leave affordability unknown.
- `lookup_price(name="Runeseeker's Call", category="UniqueWeapons", league=...)`
  returns poe.ninja estimates. Choose the matching variant's `purchase`.
  Verify availability and rare rolls manually on PoE2 trade.
- `rank_upgrades` compares one slot using raw PoB items paired with purchases,
  prior purchases, a cap and absolute stat floors. Apply an approved choice and remeasure before ranking another slot. See the economy guide for arguments.

For any create route, read `evidence.route` alongside `pob://guides/stages`.
Check `list_loadouts()`. After approval, `create_loadout(name="Act 2", resistance_penalty=-10)`
copies and activates the current tree, equipment selection, skills and config.
`select_loadout(name="Act 2")` switches back to those sets. Level and item inventory
are shared. Import `export_build` into a separate desktop PoB copy for edits.
With approval, reload its code via `load_build(source=...)` and verify `get_stats`.

Read the resource index at `pob://guides`. The bundled PoB2 v0.26.0 guides cover
the Deadeye starter and endgame transitions (`pob://guides/progression`),
damage and skill feel (`pob://guides/combat`) and pricing (`pob://guides/economy`).

## Build and calculation tools

`list_classes`, `new_build`, `load_build` (share code, XML, saved file), `export_build`, `build_info`,
`set_character`, `undo`, `snapshot`, `compare_snapshot`.

Use `get_stats`, `explain_stat`, `calc_sections`, `mod_sources` and `parse_mod`
to investigate calculations. `what_if` currently accepts `set_character` only
and reverts by default. See `plan.md` for the porting roadmap.
