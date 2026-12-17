# MCP Tools and Workflows

`pob2-mcp` exposes 43 MCP tools across 14 toolsets, plus bundled guides under `pob://guides` and the active build summary at `pob://build/summary`.

## Tool Reference by Workflow

### Engine & Build Lifecycle (`toolset_build`)
- `pob_versions` — Check `engineVersion`, `clientVersion`, `engineSource`, `testedPobRef`, and `restartRequired`.
- `list_classes`, `new_build`, `load_build`, `export_build`, `import_planner`, `build_info`, `set_character`
- `get_config`, `set_config` — Inspect and patch named PoB configuration toggles/values (e.g. `{"conditionShockEffect": null}`).
- `item_slots`, `skill_stats`, `set_main_skill`
- `undo`, `snapshot`, `compare_snapshot` — Reversible editing checkpoints and state diffs.

### Calculations & Diagnostics (`toolset_calc`)
- `get_stats` — Read summary metrics (`MAIN` context).
- `calc_sections` — Inspect detailed calculation breakdowns (`CALCS` context).
- `explain_stat` — Trace stat computation and check `check.by` (matched PoB display vs. recomputed components).
- `mod_sources`, `parse_mod`, `what_if` (accepts `set_character` only and reverts by default).

### Discovery & Loadouts (`toolset_catalog`, `toolset_loadouts`)
- `search_skills`, `ascendancy_nodes`, `inspect_loadout`
- `list_loadouts`, `create_loadout`, `select_loadout`

### Staged Build Generation (`toolset_generate`)
- `generate_build(ascendancy="Deadeye", skill="Lightning Arrow", include_utilities=true)` — Runs in an isolated PoB instance without disturbing the active build or undo history.
- Covers Acts 1–6 and Endgame (default `target_level=90`; adjustable `1`–`100` with `progression`, `floors`, `trial_limit` `1`–`100`, `finalist_limit` `1`–`5`, and `budget_mode`).
- Validates survival floors (`Life >= 10 * level`, non-negative fire/cold/lightning resistances after penalties) and reports `search`, `supportSearch`, `reservationSearch`, `optimizations`, and `utilities`.

### Item Crafting, Mod Pools & Optimization (`toolset_pools`, `toolset_crafting`, `toolset_cost`, `toolset_optimize`)
- `get_mod_pool`, `get_implicits` — Inspect legal bases and normal modifier pools from PoB2 data.
- `validate_item`, `craft_item` — Validate item specs and produce raw PoB item text without mutating the build.
- `optimize_item` — Search a single equipment slot for sustained Boss DPS subject to survival floors.
- `estimate_crafting_cost` — Model ordered draws and resets (binary PoB eligibility or opt-in PoE2DB weights).

### Build Advice, Scoped Assembly & Boss Audits (`toolset_advice`, `toolset_assembly`)
- `build_advice(intent="create" | "improve", ...)` — Read-only creation or scoped improvement planning.
- `equipment_candidates`, `gems_supports`, `passives_search`, `combat_options` — Candidate discovery before editing.
- `damage_audit` — Compares configured damage, effects of clearing custom mods/selected conditions, and a clean Boss scenario without altering undo history.
- `combat_report` — Compares states (defaulting to a standard boss), reporting `burstDPS`, automatic `sustainedDPS`, `floorFailures`, `sustainKnown`, and warnings.
- `assemble_build` — Applies approved scoped changes atomically (`undo` reverts the full batch).

### Economy & Upgrade Ranking (`toolset_market`, `toolset_budget`, `toolset_upgrades`)
- `economy_leagues` — Resolve active league IDs for market queries.
- `lookup_price` — Query `poe.ninja` estimates by item name, category, and league.
- `check_budget` — Validate a purchase basket in `league_start`, `capped`, or `unlimited` mode.
- `rank_upgrades` — Compare candidate slot replacements paired with observed purchases against absolute stat floors.

## Bundled MCP Resources (`pob://guides`)

Read `pob://guides` for the index, or fetch any guide directly via `pob://guides/{topic}`:
- `combat`, `construction`, `crafting`, `damage-comparison`, `economy`, `progression`, `stages`.
