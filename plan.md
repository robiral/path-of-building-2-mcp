# Plan: port the PoE1 toolsets to PoB-PoE2

## Goal
Reach parity with `robiral/path-of-building-mcp` for Path of Exile 2, driving PoB-PoE2 (pinned `v0.26.0`).

## Done (bootstrap)
- Engine host, sandbox, share codes, allow-listed net client and MCP app shell copied from the PoE1 repo.
- `luasyntax.downlevel` extended for the PoE2 fork's `continue` and `|a, b| -> expr` lambdas.
- Build lifecycle (`build.lua`, `toolset_build.py`): classes, new/load/export, character, undo, snapshots.
- Tests: syntax down-levelling, sandbox, build round trip and undo against the real engine.

## Done (milestone 1: stats and math)
- `calc`, `sections`, `verify`, `composite` Lua modules; `toolset_calc.py`: get_stats, explain_stat, calc_sections, mod_sources, parse_mod, what_if (allow-list: set_character until later milestones add mutators).
- Deferred: `rank_passives` (milestone 2), `compare_items` (milestone 4), `reflect` (milestone 6, plugs into estimates).

## Porting order (one milestone each; source = PoE1 `src/pob_mcp/lua/api/*.lua` + `toolset_*.py`)
| # | Area | PoE1 modules | PoE2 differences to handle |
|---|---|---|---|
| 1 | Stats and math | `calc`, `sections`, `verify`, `reflect` | Output keys differ (spirit, crit multiplier, energy shield recharge rules). |
| 2 | Passive tree | `tree`, `cluster` | Attribute nodes choose str/dex/int, weapon-set passives, no masteries or cluster jewels; points per level differ. |
| 3 | Skills | `skills`, `supports`, `counts`, `uptime` | Skill gems own their supports (no item sockets), spirit reservation, meta gems. |
| 4 | Items | `items`, `craft`, `rare`, `matcher` | Rune and soul-core sockets, charms, new base groups, no influences or eldritch mods. |
| 5 | Configuration | `config`, `selfstate`, `events`, `hits` | Option list differs; drop bandit and pantheon. |
| 6 | Coverage and audit | `coverage`, `audit`, `reasons`, `rules`, `modelling`, `estimates` | PoE2 resist caps and penalty, unsupported-line scan over the PoE2 data. |
| 7 | Imports and knowledge | PoE1 `toolset_build` URL loaders, `poedb.py`, `knowledge/*.md` | poe2.ninja / pobb.in PoE2 hosts, poe2db.tw, rewrite guides for PoE2 mechanics. |

## Rules per milestone
- Port a module only after reading its PoB-PoE2 counterpart (`src/Classes`, `src/Modules`); never assume PoE1 fields exist.
- Each new tool gets an engine test; prove it by introducing and reverting a one-line fault.
- Run `python -m pytest -q`, the anti-slop lint and `python -IB tools/rehab/verify_changes.py` before each commit.
