# Changelog

All notable changes to `pob2-mcp` are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-16

### Added
- Headless Path of Building Community (PoE2) calculation engine hosted in-process via LuaJIT (`lupa`) with `serve`, `setup`, `doctor`, and `selftest` CLI commands.
- Manifest-verified desktop PoB2 snapshot discovery (`%APPDATA%\Path of Building Community (PoE2)` / `POB2_DESKTOP_PATH`) alongside `POB_PATH` source checkout support and `pob_versions()` parity reporting.
- Full build lifecycle, inspection, and calculation tools (`new_build`, `load_build`, `export_build`, `import_planner`, `build_info`, `set_character`, `get_config`, `set_config`, `item_slots`, `skill_stats`, `set_main_skill`, `get_stats`, `explain_stat`, `calc_sections`, `mod_sources`, `parse_mod`, `what_if`, `undo`, `snapshot`, `compare_snapshot`).
- Multi-stage build generation (`generate_build`) with Act 1–6 and Endgame checkpoints, survival floor validation, support exchange trials, and Spirit reservation checks.
- Crafting, modifier pool, and item optimization tools (`get_mod_pool`, `get_implicits`, `validate_item`, `craft_item`, `optimize_item`, `estimate_crafting_cost`) plus opt-in PoE2DB normal modifier weight lookup.
- Build advice, loadout management, boss damage audit, sustained vs. burst DPS reporting, and live `poe.ninja` economy pricing (`build_advice`, `damage_audit`, `combat_report`, `assemble_build`, `list_loadouts`, `create_loadout`, `select_loadout`, `economy_leagues`, `lookup_price`, `check_budget`, `rank_upgrades`).
- Bundled mechanics guides exposed via `pob://guides` and `pob://guides/{topic}` MCP resources.
- Repository OSS documentation (`LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, GitHub issue/PR templates, and `wiki/`).
