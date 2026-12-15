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

## Build advice milestone
### 1. Goal
Given ascendancy and damage archetype, guide the agent from a playable start to optimised endgame. For existing builds clarify goals and scope before advising. Baseline 66aa204, 40 tests passed, no lint fingerprints. AC1 clarify/read current build without mutation and route new builds. AC2 find real skills and ascendancy mechanics. AC3 check cumulative budgets. AC4 ship cited actionable guides through MCP. Advisory scope, no live trade scraping or unsupported editing.

### 2. Read first
Read GEMINI.md:1, planner and pstack design. Under src/pob2_mcp read app.py:22 (instructions), server.py:6 (registration and guide resources), knowledge.py:12, paths.py:10, toolset_build.py:10 and toolset_calc.py:25 (tool exemplars), lua/api/init.lua:11 (dispatch), build.lua:34 (summary, class list), util.lua:9. Copy tests/test_engine_calc.py:10 with tests/conftest.py:25. Wheel includes package per pyproject.toml:21. Read pinned PoB src/Modules/Data.lua:1024, Classes/GemTooltip.lua:207, Modules/ConfigOptions.lua:113, Data/QuestRewards.lua:230. Preserve vendor and dynamic loaders.

### 3. One parallel wave with fixed interfaces
All package paths relative to src/pob2_mcp. Each worker owns only listed files plus its new test. Run python -m pytest -q tests/test_NAME.py for own NAME.
- advice: app.py, server.py, toolset_advice.py, tests/test_advice.py. Register all tools via imports and TOOLSETS. Server instructions route natural language to build_advice before mutations, ask only missing questions and wait on vague improve. Use explicit create/improve, ascendancy/archetype, goal and scope incl custom, budget mode and context. Resolve class from build_list_classes. Use build_info for improve. Return relevant guide content via knowledge.read, focused evidence steps, proposal format and next tool calls. No overwriting. Test real registration and branching. Follow toolset_build.py:10.
- catalog: lua/api/init.lua, lua/api/catalog.lua, toolset_catalog.py, tests/test_catalog.py. search_skills and ascendancy_nodes read-only tools via run_text. Bounded deterministic literal name/tag and tier discovery with variant, level requirement, equipment, timing, descriptions, costs as supported. Distinguish unknowns and acquisition. Actual ascendancy node text by name. Follow build.lua:54, toolset_calc.py:25. Test on real engine including empty and gated results.
- budget: toolset_budget.py, tests/test_budget.py. check_budget tool per toolset_calc.py:25. Decimal cumulative required basket, quantities, explicit same league/denomination and recent dated source evidence, unknown/stale/mixed never certify, exact cap and overrun, starter dependency and unlimited availability caveats. Reject malformed amounts. No network. Test via registered tool.
- guides: knowledge/progression.md, knowledge/combat.md, knowledge/economy.md, README.md, tests/test_guides.py. Follow knowledge.py:12 and README.md:26. Write deep-research synthesis with inline source URLs, version, unresolved gaps, concrete worked progression, archetype scaling and skill feel, defence and item/passive upgrade reasoning, budgets and trade evidence. Test real resources and examples. Document tools and limits.
### 4. Checkpoint
One atomic increment. Set POB_PATH to existing pinned vendor root and prepend original checkout .venv/Scripts to PATH for isolated checkout. Verify section 6 before named commit. Record SHA/evidence.
### 5. Lead contract
- Read `plan.md` in full before acting; confirm dedicated working branch (never `main`/`master`/`develop`/`release/*`) and clean tree.
- **Zero Product Edits by Lead & Protected-Path Unlock Rule:** Lead writes **NO** product, test, linter, or skill code. Lead ONLY updates `plan.md`, runs verification/git inspection commands, and creates commits. Because `.rehab-lint.json`, `.rehab-baseline.json`, `.claude/settings.json`, `.pre-commit-config.yaml`, `tools/rehab`, locked tests/specs, and canonical `AGENTS.md`/`GEMINI.md` are locked in `protected_paths` against workers — and Claude Code `PreToolUse` hooks inherit session startup env rather than in-session `export` — perform Lead-only protected-path actions (`AGENTS.md`/`GEMINI.md` exemplar updates, commit-time `--ratchet-baseline`, or reverting rogue protected-file diffs) in a **separate Lead/human terminal outside Claude Code's worker hook** (never launch a worker-spawning session with `REHAB_ROLE=lead`). Workers MUST NEVER set `REHAB_ROLE=lead`.
- At each checkpoint, dispatch parallel tasks simultaneously with strict briefs naming: scope, **owned files and ONLY those**, exemplar `file:line`, zero-slop comment rule, active Engine Non-Destruction rules, proof command, report format, and **explicit ban on setting `REHAB_ROLE=lead`, writing to Git (read-only inspection is allowed), editing `plan.md`, touching `protected_paths`, or weakening existing tests**.
- **Primary Cross-Harness Read-Write Guard:** After EVERY worker returns, Lead runs `git status --porcelain` and `git diff --name-only`. Immediately reject/revert (with `REHAB_ROLE=lead` when reverting a protected path) any edit outside the worker's owned files or inside protected paths (`.rehab-lint.json`, `.rehab-baseline.json`, `.claude/settings.json`, `.pre-commit-config.yaml`, `tools/rehab`, locked tests, specs, canonical `AGENTS.md`/`GEMINI.md`).
- **Sole Committer (Path-Scoped Only) & Explicit Baseline Ratchet:** After all checkpoint tests and read-only full-repo lint checks pass, run `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json --ratchet-baseline` (`python3` on macOS/Linux; in a separate Lead/human terminal when Claude Code `PreToolUse` locks `.rehab-baseline.json`) **ONLY at checkpoint commit time** (NEVER inside worker hooks!) to shrink `.rehab-baseline.json` strictly downward, then commit ONLY via `git add -- <explicit-owned-files>` — NEVER `git add -A` or `git add .`.
- **Dynamic Amendment:** If anything unplanned surfaces, record it in `plan.md` BEFORE dispatching a worker.
- **Concrete Handoff Cap:** Stop and hand off to a fresh Lead session when harness context reaches **~50% OR after at most 2 checkpoints / 8 worker dispatches (whichever comes first)**. Write exact next checkpoint and state into `plan.md` before stopping.
### 6. Proof
For each new acceptance test worker temporarily changes one line, proves failure, reverses exactly and reruns green. AC1 bypass clarification or remove registration. AC2 drop tier filter or node text. AC3 replace <= with < or count missing as zero. AC4 remove stage, citation or example. Lead independently verify via transient mutation harness. Run separately:
    python -m compileall -q src
    python -m pytest -q
    python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json
    python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json
    python -IB tools/rehab/verify_changes.py --fix
    python -m pip wheel . --no-deps -w dist
Blind evaluator checks real MCP tools/resources, no mutation, wheel contents and regressions. No configured standalone typechecker.
### 7. Cold audit and research
PoB2 v0.26.0 models Acts 1–6 then Endgame, elemental penalty 0 to -60 in tens. QuestRewards late Interlude labels conflict with WorldAreas. Never infer trial points or quest bonuses from level. Check PoB defaults. Compare Lightning Arrow projectile vs beams, Earthquake delay, Gas Grenade fuse, Essence Drain debuff, Skeletal Arsonist reservation and command in Data/Skills/act_*.lua. Cite GGG developer docs and reference#currencyexchange (hourly historical only), trade2 manual listings, poe.ninja/docs/api economy only. No verified live prices. Preserve port roadmap above.

Cold audit fixes (supersede wave order above)
1. Goal fit partial. Add test_journey in test_advice.py for a specific ascendancy/archetype starter, affordable transitions, fallback, feel and scoped upgrade. Add catalog worker tool inspect_loadout() with equipped item names/mods, allocated passive names/IDs and socket groups from active build for concrete advice. See Classes/ItemsTab.lua:215 and PassiveSpec.lua:89.
2. Completeness. check_budget(mode, purchases, league, currency, cap=None) returns status, known subtotal and unknowns. Use league_start/capped/unlimited, positive quantity, nonnegative unit_price, name, source, league, currency, observed_at UTC within past 24h inclusive (chosen policy, not guarantee). Freeze clock for boundary tests. Test exact cap and stale evidence. 
3. Isolation. Parallel catalog, budget, guides first. Then advice integrates registration. Handoff cap restored. Independent verification worker runs reversible faults or temporary in-memory injection. Tests test_clarify, test_journey, test_skills, test_nodes, test_loadout, test_cap, test_stale, test_guides respectively replace one production line with inverted missing-goal branch, empty progression content, maxTier=0, blank node name, empty equipment, strict < cap, 25h freshness and empty combat guide. Log exact edits and red/green evidence.
4. Engine/ratchet passed. No vendor edits.
5. Buildability. Zero skips. build_advice(intent, ascendancy=None, archetype=None, goal=None, scope=None, budget_mode="league_start", cap=None, currency=None, league=None) returns status clarify with questions or ready with evidence, steps and guide text. search_skills(query="", tag=None, max_tier=None, gem_level=None, limit=20) returns skills. ascendancy_nodes(ascendancy) returns nodes. inspect_loadout returns items, passives, skills. Tools return JSON via app helpers. Extra optional args allowed. Use PYTHONPATH pointing at local src.
