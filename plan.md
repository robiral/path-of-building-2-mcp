# PoB2 parity increment
## 1 Goal
As a build author I need native PoB2 numbers and honest sustained boss estimates, separate burst and defensive constraints. Base b174118, 75 reported passes, zero baseline fingerprints. AC A native damage, resource and scenario parity for supported cases. B native stat explanations, defence and verification. C native build edits, skills and queries with rollback. D real packaged tools and generation preserve scope. Report exclusions explicitly.
## 2 Read first
GEMINI.md:1, tools/rehab/DEFECTS.md:1, planner and pstack verify. Read src/pob2_mcp/lua/api/init.lua:1 dispatch, util.lua:186 outputs, tests/conftest.py:35 raw engine, pyproject.toml:1 wheel, src/pob2_mcp/server.py:1 registration. Compare vendor src/Modules/Calcs.lua and CalcOffence, CalcDefence, CalcPerform, ConfigOptions directly. No changes to vendor, original checkout, existing tests or protected paths. No pushes.
## 3 Parallel ownership
Paths relative to src/pob2_mcp unless rooted with tests or .rehab. Audit equivalent paths, repair measured differences, extend native capabilities and add tests. Each owns .rehab/defects/<letter>-*.json for own causes (lowercase). Use tests/test_combat.py:13 XML fixture idiom and conftest.py:35 raw Lua. Run python -m pytest -q tests/test_parity_<letter>.py per group.
A lua/api/combat.lua, toolset_advice.py, knowledge/combat.md, tests/test_parity_a.py. Follow combat.lua:175. Check boss, uptime, costs, overlap, buffs, triggers, minions, DoTs, average vs Full DPS groups. Keep generation contract.
B lua/api/{calc,composite,verify,sections}.lua, toolset_calc.py, tests/test_parity_b.py. Follow calc.lua:35. Check native damage, defence, recovery, config context, explanations, what-if isolation.
C lua/api/{init,util,build,gems,equipment,passives}.lua, toolset_build.py, tests/test_parity_c.py. Follow build.lua:139. Check dispatch/config, skill stats, character, item slots, passive and scoped edits.
D after integration, README.md and tests/test_parity_d.py. Follow tests/test_generate.py:1. Document measured limitations and verify real MCP stdio, rollback, package and generation. Amend scope before dispatch if needed.
## 4 One checkpoint
PowerShell from checkout, set $env:POB_PATH='<primary>/vendor/PathOfBuilding-PoE2', $env:PYTHONPATH="$PWD/src", prepend <primary>/.venv/Scripts to PATH. Run separately
    python -m compileall -q src
    python -m pytest -q -rs
    python -m pip wheel . --no-deps -w $env:TEMP
    python -IB tools/rehab/test_verify_changes.py
    python -IB tools/rehab/test_defects.py
    python -IB tools/rehab/verify_changes.py --fix
    python -IB tools/rehab/verify_changes.py --audit-defects
    python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json
    python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json
No separate type checker configured. Inspect wheel and run stdio outside source. Record SHA after named commit.
## Part 5 — How It Runs (Fresh Lead Orchestration Contract)
Copy these exact rules into `plan.md` for the fresh Lead session:
- Read `plan.md` in full before acting; confirm dedicated working branch (never `main`/`master`/`develop`/`release/*`) and clean tree.
- **Zero Product Edits by Lead & Protected-Path Unlock Rule:** Lead writes **NO** product, test, linter, or skill code. Lead ONLY updates `plan.md`, runs verification/git inspection commands, and creates commits. Because `.rehab-lint.json`, `.rehab-baseline.json`, `.claude/settings.json`, `.pre-commit-config.yaml`, `tools/rehab`, locked tests/specs, and canonical `AGENTS.md`/`GEMINI.md` are locked in `protected_paths` against workers — and Claude Code `PreToolUse` hooks inherit session startup env rather than in-session `export` — perform Lead-only protected-path actions (`AGENTS.md`/`GEMINI.md` exemplar updates, commit-time `--ratchet-baseline`, or reverting rogue protected-file diffs) in a **separate Lead/human terminal outside Claude Code's worker hook** (never launch a worker-spawning session with `REHAB_ROLE=lead`). Workers MUST NEVER set `REHAB_ROLE=lead`.
- At each checkpoint, dispatch parallel tasks simultaneously with strict briefs naming: scope, **owned files and ONLY those**, exemplar `file:line`, zero-slop comment rule, active Engine Non-Destruction rules, proof command, report format, and **explicit ban on setting `REHAB_ROLE=lead`, writing to Git (read-only inspection is allowed), editing `plan.md`, touching `protected_paths`, or weakening existing tests**.
- **Primary Cross-Harness Read-Write Guard:** After EVERY worker returns, Lead runs `git status --porcelain` and `git diff --name-only`. Immediately reject/revert (with `REHAB_ROLE=lead` when reverting a protected path) any edit outside the worker's owned files or inside protected paths (`.rehab-lint.json`, `.rehab-baseline.json`, `.claude/settings.json`, `.pre-commit-config.yaml`, `tools/rehab`, locked tests, specs, canonical `AGENTS.md`/`GEMINI.md`).
- **Sole Committer (Path-Scoped Only) & Explicit Baseline Ratchet:** After all checkpoint tests and read-only full-repo lint checks pass, run `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json --ratchet-baseline` (`python3` on macOS/Linux; in a separate Lead/human terminal when Claude Code `PreToolUse` locks `.rehab-baseline.json`) **ONLY at checkpoint commit time** (NEVER inside worker hooks!) to shrink `.rehab-baseline.json` strictly downward, then commit ONLY via `git add -- <explicit-owned-files>` — NEVER `git add -A` or `git add .`.
- **Dynamic Amendment:** If anything unplanned surfaces, record it in `plan.md` BEFORE dispatching a worker.
- **Concrete Handoff Cap:** Stop and hand off to a fresh Lead session when harness context reaches **~50% OR after at most 2 checkpoints / 8 worker dispatches (whichever comes first)**. Write exact next checkpoint and state into `plan.md` before stopping.

## 6 Proof
Use independent native references, actual fixture builds, named pytest above. Workers individually mutate each new test's production dependency one line, verify intended red, reverse exactly, verify green and return logs. A replace measured dps with 0, B return zero for requested stat, C drop requested edit, D omit combat_report registration. Adapt to actual regression and document. Blind evaluator independently run wheel stdio and tests. Never overwrite user builds.
## 7 Cold review and handoff
Cold review corrections
1 Goal partial. Use Spark, Flame Wall, native minion and trigger fixtures. Compare FullDPS, SkillDPS, CombinedDPS, AverageDamage, DoT, costs, recovery, life and mitigations where present against native outputs at rel/abs 1e-6. Distinguish modeled resource-limited uptime from native rates, flag unknown costs or overlap, never invent live uptime.
2 Completeness failed. A also owns toolset_assembly.py:101, lua/api/generate.lua and toolset_generate.py for downstream integration. Trace all consumers. Tests test_parity_a through test_parity_d in corresponding modules, log exact applied fault lines per test.
3 Isolation partial. Freeze dispatch and utility contract until C complete, then integrate A/B. D alone may temporarily disable combat_report registration after A completes.
4 Safety partial. Verify git describe --exact-match --tags against v0.26.0, set pob2_mcp_HOME and POB_BUILDS_DIR under disposable temp directories.
5 Buildability failed. Discover primary checkout via git worktree list, use its venv and vendor or environment overrides. Install wheel into fresh temp venv with pip install, remove PYTHONPATH, change to temp, assert import path inside venv, run stdio there. Engine acceptance skips fail. Fresh worktree lead may delegate A-D and blind evaluation. Return commit for integration on feat/poe2-mcp-parity.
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
    python -IB tools/rehab/verify_changes.py
    python -m pip wheel . --no-deps -w dist

Proof correction before dispatch. The verifier requires a new defect record with --fix. Use that flag only for actual defects and plain verification for this feature.

Blind evaluator checks real MCP tools/resources, no mutation, wheel contents and regressions. No configured standalone typechecker.
### 7. Cold audit and research
PoB2 v0.26.0 models Acts 1–6 then Endgame, elemental penalty 0 to -60 in tens. QuestRewards late Interlude labels conflict with WorldAreas. Never infer trial points or quest bonuses from level. Check PoB defaults. Compare Lightning Arrow projectile vs beams, Earthquake delay, Gas Grenade fuse, Essence Drain debuff, Skeletal Arsonist reservation and command in Data/Skills/act_*.lua. Cite GGG developer docs and reference#currencyexchange (hourly historical only), trade2 manual listings, poe.ninja/docs/api economy only. No verified live prices. Preserve port roadmap above.

Cold audit fixes (supersede wave order above)
1. Goal fit partial. Add test_journey in test_advice.py for a specific ascendancy/archetype starter, affordable transitions, fallback, feel and scoped upgrade. Add catalog worker tool inspect_loadout() with equipped item names/mods, allocated passive names/IDs and socket groups from active build for concrete advice. See Classes/ItemsTab.lua:215 and PassiveSpec.lua:89.
2. Completeness. check_budget(mode, purchases, league, currency, cap=None) returns status, known subtotal and unknowns. Use league_start/capped/unlimited, positive quantity, nonnegative unit_price, name, source, league, currency, observed_at UTC within past 24h inclusive (chosen policy, not guarantee). Freeze clock for boundary tests. Test exact cap and stale evidence.
3. Isolation. Parallel catalog, budget, guides first. Then advice integrates registration. Handoff cap restored. Independent verification worker runs reversible faults or temporary in-memory injection. Tests test_clarify, test_journey, test_skills, test_nodes, test_loadout, test_cap, test_stale, test_guides respectively replace one production line with inverted missing-goal branch, empty progression content, maxTier=0, blank node name, empty equipment, strict < cap, 25h freshness and empty combat guide. Log exact edits and red/green evidence.
4. Engine/ratchet passed. No vendor edits.
5. Buildability. Zero skips. build_advice(intent, ascendancy=None, archetype=None, goal=None, scope=None, budget_mode="league_start", cap=None, currency=None, league=None) returns status clarify with questions or ready with evidence, steps and guide text. search_skills(query="", tag=None, max_tier=None, gem_level=None, limit=20) returns skills. ascendancy_nodes(ascendancy) returns nodes. inspect_loadout returns items, passives, skills. Tools return JSON via app helpers. Extra optional args allowed. Use PYTHONPATH pointing at local src.

### Checkpoint evidence
Baseline reproduced with 40 passes. Each worker reversed deliberate faults. Lead independently injected the following transient faults and confirmed clean reruns.
- AC2. Replaced local maxTier = args.maxTier with local maxTier = 0, name = node.dn with name = "", and items = equipment(build.itemsTab) with items = {}. test_skills and test_loadout raised IndexError and test_nodes raised KeyError. All three passed restored. Worker also verified local selected = node breaks Abyssal Lich selection. All 27 ascendancies returned nonempty nodes for the expected class and lookups preserved the Lich export.
- AC3. Replaced subtotal <= cap with subtotal < cap and hours=24 with hours=25. test_cap reported over_budget and test_stale reported within_budget. Both passed restored.
- AC4. Returned empty combat Markdown. test_guides failed the resource heading check and passed restored. Verified all 13 pinned source anchors. The poe.ninja docs returned 403 to the guide worker. No live price claims.
- Review amendment before dispatch 5. Two corrupted range separators in generated advice (Acts 2?3 and 4?6) require ASCII labels, test_journey assertions and a native .rehab/defects/advice-act-ranges.json record. Advice repair owns only that record, toolset_advice.py and test_advice.py. Run verify_changes.py --fix. Rebuild wheel before blind evaluation.
- AC1. Inverting if not goal to if goal reduced two clarification questions to one. Returning empty progression text broke the journey stage assertion. Both independently reproduced. The first malformed range failed the new step assertion and reverting just Acts 4-6 to Acts 4?6 failed the second. Restored both labels.
- Lead verification on v0.26.0. Compile passed, 48 tests passed with zero skips, both lint modes passed, verifier normal, --fix and --audit-defects passed on 17 paths, 9 guard tests passed. Built wheel SHA256 edfe4cd69f72bdfde8e0664aeca8e0d66bbb2a7591c2473feed2eb323f9dcbd8.
- Blind stdio evaluation passed both starters, clarification and scope, loadout, budgets, guides, unchanged export and undo (Life 798 to 533). Fixture lacked a bow for TotalDPS. Amendment before dispatch 7. Replace one awkward "Change only quiver only" template with neutral scope wording. Own toolset_advice.py, test_advice.py, new .rehab/defects/advice-scope-wording.json and refresh only the test hash in advice-act-ranges.json. Recheck the packaged response after rebuilding.
- Final wheel 7c4d093fcc3a0ca09298b670a139496c3bde4c08f5e68b104e09dbd000cdd4fe passed scoped advice over stdio with unchanged export. Separate Crude Bow fixture reported Lightning Arrow TotalDPS 2.0225. Suite passed 48/48. Amendment before dispatch 8. The new advice-scope-wording.json was zero-filled on disk at lead readback, blocking verification. Reconstruct only that record from fresh evidence and validate. Next handoff at dispatch cap is final verification and named commit of the 18 paths on feat/build-advice-milestone, then parent integrates and handles cleanup.
- Closure. Recovered UTF-8 evidence matched SHA256 a4a99ba950452b56a2aa83a965897b69e31096811a1c5520bf9a6c5b3e961550. Lead also reproduced the original scope wording failure at test_advice.py line 80. All 18 paths passed defect verification. Handoff to parent for integration and cleanup. Identify the atomic checkpoint SHA with git log -1 --format=%H -- .rehab/defects/advice-scope-wording.json.

## League-aware progression milestone (active)
### 1. Goal
User confirmed advisor + explicit handoffs. Add live PoE2 prices and current league, editable named PoB loadouts, independent progression for arbitrary ascendancy + skill, and measurable gear ranking. Prior 48 tests green, no lint baseline entries. Only explicit loadout creation/selection mutates. No creator APIs or scraping.
### 2. Read first
Apply planner and pstack design. Reuse section 2 above, app.py:22, toolset_advice.py:30, toolset_budget.py:23 Purchase, net.py:49, tests/test_advice.py:47. PoB2 v0.26.0 Modules/Build.lua:637,779,899 (sync, copy, match), Classes/ItemsTab.lua:116,302 and Modules/CalcSetup.lua:1241 (PoB replacement calculator). Verify https://poe.ninja/docs/api via urllib. PoE2 first league id is current per docs. Never freeze a name.
### 3. Tasks and file ownership
Parallel A/B/C then D integration, then blind check. Relative package paths as above. Every worker runs python -m pytest -q tests/test_NAME.py for owned NAME. Use toolset_catalog.py:10, lua/api/build.lua:139, test_advice.py:47 exemplars. Direct module tests before registration. No protected or vendor edits.
- A market owns market.py, toolset_market.py, tests/test_market.py. economy_leagues() returns current, leagues, source, observed_at. lookup_price(name, category, league=None) uses live default or validated explicit league ID. PoE2-only https://poe.ninja/poe2/api/economy/leagues and stash/current/item/overview (UniqueWeapons etc), exchange/current/overview (Currency etc), encode league/type. Return variants, units, freshness, liquidity where available, check_budget Purchase per quote. Unknowns, rare/crafted -> manual https://www.pathofexile.com/trade2/search/poe2/ encoded league and filters, never invented. Restrict redirects, timeout/bytes, cache by URL with ETag/backoff and repo contact UA. Mock HTTP tests, live smoke separately.
- B loadouts owns lua/api/loadouts.lua, toolset_loadouts.py, tests/test_loadouts.py. list_loadouts(), create_loadout(name) copies current including unnamed starting state, select_loadout(name) switches. Real PoB linked tree, item, skill and config sets. Preserve source and class, collision-safe, reject ambiguous/incomplete, no deletion. Verify undo, invalid no-op, save/reload two acts, shared level caveat.
- C upgrades owns lua/api/upgrades.lua, toolset_upgrades.py, tests/test_upgrades.py. rank_upgrades(slot, candidates, league, currency, cap=None, prior_purchases=[], damage_stat=..., defence_stat=..., floors=...) evaluates supplied raw PoB items one at a time via GetMiscCalculator repItem, without equipping. Reuse check_budget on candidate purchase plus prior spend. Compare baseline, flag unsupported/invalid, exclude budget failures and unmet floors, return non-dominated damage and survival choices with costs and deltas, no global optimum claim. Test real fixture, unchanged export and overcap.
- Lead records interfaces then registration worker owns only lua/api/init.lua and server.py (copy existing lists). Register B/C Lua modules first before worker engine tests, Python after A/B/C exist.
- D integration owns app.py, toolset_advice.py, knowledge/stages.md, knowledge/economy.md, README.md, tests/test_stages.py. Add per-act 1-6 and endgame guidance for all create routes using skill, starter options, mechanics, ascendancy nodes, gear priorities, defensive targets, switch checks, fallback and budget gates. Keep worked example restricted. Route league discovery for missing league before capped advice, respect explicit user league, offline honest. Ask only missing fields. Explain exact tool flow for price, ranking and loadouts, desktop handoffs. No automatic network dependency for offline advice. Test non-Deadeye late skill, vague improve and routing. Preserve existing tests.
### 4. Checkpoint
Single named commit after section 6 checks. Same environment as prior milestone. Keep root plan <=120 lines, put lengthy evidence in docs/progression-verification.md.
### 5. Lead contract
Apply all section 5 rules above verbatim. Never weaken tests or baseline. Fresh isolated lead delegates all edits with disjoint ownership and verifies independently.
### 6. Proof
Use previous section 6 commands (plain verify_changes.py for features, --fix with defect record for observed defects). Zero skips. Worker and independent temporary one-line faults: test_market choose last league or replace price with zero, test_loadouts omit selection, test_upgrades invert floor/cap gate, test_stages remove Act 6. Prove each new test fails then restore green. Real stdio blind evaluation including wheel, export round trip, nonmutating ranking and offline failure.
### 7. Cold review
1. Goal partial. D proves non-example starter journey using skill-specific fallback, concrete slot priorities, league evidence via mocks and ranking geared fixture within cumulative cap. B tests distinct persisted Act 1 and Act 2 sets after reload and actual independent contents. Allow optional stage configuration e.g. elemental penalty via PoB config on clone, never fake per-loadout level. Iterate slot proposals against rechecked builds, never sum independent deltas.
2. Completeness partial. Also mutate primaryValue to 0, trade2 to trade, omit prior_purchases, reuse original itemSetId and call build_new before advisory return, individually. Reverse and confirm.
3. Isolation partial. Lead records evidence in plan only or assigns docs/progression-verification.md to independent verification worker.
4. Engine safety passed.
5. Buildability partial. Candidate {raw: str, purchase: Purchase}, damage_stat TotalDPS, defence_stat Life, floors mapping output key to minimum. Handle absent stats explicitly. A/B/C write modules first. Register both lists only after files exist, then run all engine tests and mutations. D after registration. Run python -m pytest -q and live python -c "import asyncio; from pob2_mcp.toolset_market import lookup_price; print(asyncio.run(lookup_price(name="Runeseeker's Call",category='UniqueWeapons')))" (pass Python via PowerShell here-string for quoting). Observed PoE2 primaryValue plus core.primary metadata, listingCount, variant. Independent lead may consolidate registration with D.
Execution. Baseline f0db033, 48 passed on v0.26.0. A/B/C use the signatures in section 3 and Candidate and defaults in section 7. Before registration B/C can test in temporary copies with only their own Lua module added to dispatch. Registration follows all three modules, then D and independent mutation and blind evaluation.
Lead smoke on 2026-12-15. Live first league, Runeseeker's Call and Divine Orb quotes passed exact-cap check_budget. In isolated copies, last league returned Standard, zero primaryValue returned manual, wrong trade URL failed equality, reversed floor chose Frail, omitted prior spend chose Expensive, omitted selection kept Act 2 and reused itemSetId lost active. All seven failed individually, then three original tests passed.
Inverting the budget gate admitted Unknown. Omitting Act 6 failed the sequence check and invoking build_new failed export equality. Restored suite passed 52/52, both lint modes and verifier passed on 18 paths. All 27 ascendancies produced seven stages with unchanged export across seven rotating skill or archetype inputs. Wheel SHA256 f9b1cf9d705d10cbcfaa18555230e3612f58f8149c8353f629e26ab7cee007d6.
Blind wheel evaluation passed via MCP stdio with 26 tools and four guides. Infernalist Firestorm, offline backoff, manual trade, Act 1 and 2 XML and share-code round trips, undo and exact-cap ranking with unchanged export passed. Desktop GUI was outside scope. Identify this checkpoint with git log -1 --format=%H -- tests/test_stages.py.

## Autonomous construction (active)
Use [the construction plan](docs/autonomous/plan.md) for the next two checkpoints.
