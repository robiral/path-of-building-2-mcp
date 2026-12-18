# PoE2 1.0 Cross-Skill Synergy, Interaction Graph & Combo Reasoning Engine

## 1. Goal

As a PoE2 build creator or AI agent using `path-of-building-2-mcp`, I want full mechanical skill inspection, cross-skill combo/interaction discovery across all 27 PoE2 1.0 ascendancies, Spirit/skill-slot/Lineage auditing with attribute-safe utility gem-level optimization, dual/triple weapon-set verification and role planning, explicit PoB2 v0.26.0 calculation blind-spot reporting, and enabler-preserving build optimization so the MCP reasons over multi-skill state machines rather than isolated single-skill DPS bars.

### Immutable Baseline Snapshot
- Branch: `feat/cross-skill-synergy-engine` at `152b7f0`
- Pinned engine: `vendor/PathOfBuilding-PoE2` at `3d6df1a` (`Release 0.26.0`, 10 classes, 27 ascendancies, 1,837 skills)
- Collected tests: `222` (`python -m pytest --collect-only -q`)
- Syntax check: `python -m compileall -q src` -> exit `0`
- Lint baseline: `.rehab-baseline.json` empty (`fingerprints: []`, `line_caps: {}`), `anti_slop_lint.py` -> `PASS (0 error(s))`
- Continuity check: `python -IB tools/rehab/check_continuity.py` -> `{"controls": 40, "routes": 22, "skills": 2, "version": "1.0.0"}`
- Hard constraints from `.rehab-lint.json`: `max_file_lines: 400`, `duplicate_window_lines: 10`, `protected_paths` untouched by workers, empty `.rehab-baseline.json` preserved, zero AI narration comments (only public docstrings and rare `WHY:`/`INVARIANT:`/`SAFETY:` comments).

### Acceptance Criteria (Binary, Machine-Checkable)
- **AC1 (`inspect_skill` & Blind-Spot Introspection):** `inspect_skill` returns live PoB2 0.26.0 `statSets` (labels, `baseFlags`, empty-flag indicators), `skillTypes`, `qualityStats`, multi-level attribute/cost/Spirit curves (including target-level cap stats on Curses, `Frost Bomb`, and `Thunderstorm`), programmatic mechanical `produces`/`consumes`/`triggers`/`role`, and PoB2 calculation `blindSpots` (`baseFlags = {}`, unmapped `statSet.statMap` stats). `damage_audit` and `combat_report` expose additive `blindSpots` (real `modLib.parseMod` unmapped passives/items + empty `baseFlags` skills) and `enablerGroups` without changing any existing numeric DPS or `excluded` semantics.
- **AC2 (`find_synergies` Hybrid Interaction Graph):** `find_synergies` combines live PoB2 catalog inspection + programmatic producer-consumer matching + structured PoE2 1.0 interaction packages covering all 27 ascendancies, validating every surfaced gem/support against the live PoB2 catalog. Returns clear/boss rotations, parallel enablers, protected non-DPS-bar enabler supports, Spirit aura stack, companion/ally unique kits, anti-synergies, and PoB2 blind spots. Proven across at least 7 diverse ascendancy archetypes (Duelist Knight Bleed/Stance/Frenzy/Squire, Mercenary Witchhunter Grenade/Detonator & Tactician Pin/Banner, Sorceress Stormweaver Spark/Orb/Flame Wall, Monk Invoker Bell/Resonance/Power Charge, Huntress Ritualist Rake/Blood Hunt & Amazon Lightning Spear, Warrior Titan Warcry/Slam, Witch Lich Contagion/ED/Dark Effigy & Infernalist Minions, Shadow Assassin/Infiltrator, Druid Oracle/Shaman) plus programmatic fallback on arbitrary unlisted skills.
- **AC3 (`audit_spirit_and_slots` Budget, Slot Cap, Lineage & Utility Gem-Level Optimizer):** Reports exact Spirit reservation breakdown (campaign + gear + ascendancy modifiers including Tactician `A Solid Plan` 0.5x, Smith `Tribute to Utula` +30%, Shaman `Sacred Flow` capped at +120 via `output.CharmLimit=3` / `output.EmptyCharms`), exact skill-slot cap (`env.player.modDB:Sum("BASE", nil, "SkillSlots")` which already includes base `9` + Unset Rings + Gemling `+2`, excluding `fromItem`/`fromTree` per `SkillsTab.lua:1901-1915`), 1-per-name Lineage Support enforcement (`gem.grantedEffect.isLineage`, `MaxLineageCount=1`), and all three utility gem-level rules: (1) attribute-safe low-level + 20% qual (`Combat Frenzy` L10-12 when Dex clashes with Lv20 `Berserk` 157 Str), (2) L18 + 20% qual floor for Curses/`Frost Bomb`/`Thunderstorm` against endgame `enemy_level >= 79`, and (3) max-level L20+ for persistent Skeletal Minions (60-67% Spirit savings).
- **AC4 (`suggest_weapon_swap` & Weapon-Set Assembly Support):** `suggest_weapon_swap` runs live PoB2 calculations across Weapon Sets `1..GetWeaponSetCount()` (2 sets, or 3 for Master at Arms), verifies attributes/Spirit/disabled skills on EVERY set, detects attribute-brick and Spirit-drop traps, reports exact `Build.lua:1027-1067` WS passive counts vs 24/30/100 WS passive budgets, and recommends WS1 vs WS2 roles. `assemble_build` supports optional per-gem `gemLevel`, `quality`, `weaponSets`, `label`, `preserveSecondary`, `addGroups` (with `Gems.skill` optional when `addGroups` is provided), passive `weaponSet`, and swap weapon slots without breaking existing schemas or stripping preserved enabler groups.
- **AC5 (End-to-End MCP Integration & Enabler-Safe Optimization):** `search_skills`, `inspect_loadout`, `gems_supports` (including `include_lineage` opt-in & `role` filter), `build_advice`, `what_if` (allowing `set_config` with null-clearing and `assemble_build`, while still rejecting `build_new`), `combat_options`, `generate_build`, `pob://guides/synergies`, `app.INSTRUCTIONS`, and `README.md` are upgraded for combo awareness. Default `generate_build` keeps 100% compatibility with all existing tests while attaching `synergyPlan`, `blindSpots`, and `spiritAudit`; `generate_build(..., include_synergies=True)` sockets and reload-verifies compatible enabler/aura packages (with snapshot/rollback guard against `sustainKnown=false` or DPS/Spirit regressions) without stripping them during support/gear/reservation optimization.
- **AC6 (Zero Regressions, Mutation Verification, Lint & Blind Stdio Evaluation):** All 222 existing tests + all new acceptance tests pass (`0` failures, `0` skips); every new AC has a verified 1-line fault mutation + failure + exact reversal + green rerun (6 mutations total); `compileall`, `anti_slop_lint` (empty baseline preserved, all files `<=400` lines), `python -IB tools/rehab/verify_changes.py` (use `--fix` ONLY if a real defect is fixed with a `.rehab/defects/<slug>.json` record per `DEFECTS.md`), `check_continuity.py`, and a clean-context Blind Evaluator running `mcp.client.stdio` all pass.

---

## 2. Read First (Dependency & Exemplar Mapping)

### Mandatory Repo Files to Read First
- `GEMINI.md:1-34` — verification commands, scope/ownership, comment rules, boundary rules.
- `tools/rehab/DEFECTS.md:1-116` — defect proof rules if any defect is fixed during execution.
- `.rehab-lint.json:1-74` — `max_file_lines: 400`, `duplicate_window_lines: 10`, `protected_paths`.
- `src/pob2_mcp/app.py:1-133` — `server`, `INSTRUCTIONS`, `run`, `run_text`, `to_text`.
- `src/pob2_mcp/server.py:1-71` — `TOOLSETS` tuple and resource registration.
- `src/pob2_mcp/lua/api/init.lua:1-80` — `MODULES` dynamic Lua loader and JSON RPC dispatch.
- `src/pob2_mcp/lua/api/util.lua:1-397` — shared Lua helpers (`U.build`, `U.output`, `U.env`, `U.recalc`, `U.fail`, `U.clean`, `U.round`, `U.sortedKeys`). **DO NOT add lines to `util.lua` (397/400 lines).**
- `src/pob2_mcp/lua/api/catalog.lua:1-150` — `catalog_skills`, `catalog_nodes`, `catalog_loadout`.
- `src/pob2_mcp/lua/api/gems.lua:1-370` — `gems_supports`, `gems_apply`, `skill_stats`, `skill_select`. **370/400 lines — extract new logic to `gem_helpers.lua`.**
- `src/pob2_mcp/lua/api/combat.lua:1-376` — `combat_options`, `combat_apply`, `combat_report`, `maintainedBuff`. **376/400 lines — keep edits minimal (<=15 lines) and delegate blind-spot/enabler inspection to `skill_inspect.lua`.**
- `src/pob2_mcp/lua/api/damage_audit.lua:1-121` — `damage_audit`.
- `src/pob2_mcp/lua/api/passives.lua:1-269` — `passives_search`, `passives_apply`.
- `src/pob2_mcp/lua/api/equipment.lua:1-298` — `equipment_slots`, `equipment_apply`, `equipment_candidates`.
- `src/pob2_mcp/lua/api/reservations.lua:1-166` — `reset`, `applySpirit`, `search`.
- `src/pob2_mcp/lua/api/calc.lua:331-370` — `WHAT_IF_METHODS`, `calc_what_if`.
- `src/pob2_mcp/toolset_catalog.py:1-34`, `toolset_assembly.py:1-142`, `toolset_advice.py:1-225`, `toolset_calc.py:1-107`, `toolset_generate.py:1-312`.
- `tests/test_combat.py:28-31` — **CRITICAL INVARIANT:** `combat_options(query="shock")` asserts exact dict `{"conditionEnemyShocked": "check", "conditionShockEffect": "count"}`. Never add a var/label containing `"shock"` to `combat.lua`.
- `tests/test_reservations.py:23-65` — **CRITICAL INVARIANT:** `Arctic Armour + Clarity I/II` selected; `Elemental Conflux` & `Mana Tempest` excluded with `"Unproven uptime"`.
- `tests/test_optimizer_stdio.py:54-89` — **CRITICAL INVARIANT:** default `generate_build` reload expects `actual == [[skill, *main_supports], *[[b.name, *b.supports] for b in reservationSearch.selected]]`. Keep auto-socketing extra synergy groups opt-in via `include_synergies: bool = False`.
- `tests/test_parity_b.py:145-160` — **CRITICAL INVARIANT:** `calc_what_if` MUST still reject `build_new`.
- `tests/test_advice.py:45,64` — **CRITICAL INVARIANT:** `"Deadeye" not in json.dumps(titan)` (so `knowledge/synergies.md` MUST NOT mention `"Deadeye"`) AND every `next_calls` step is executed LIVE on a fresh empty Deadeye build.
- `tests/test_equipment_stdio.py:28` — **CRITICAL INVARIANT:** `app.INSTRUCTIONS` MUST keep `"include_utilities=true"`, `"build_advice"`, `"wait"`, `"pob_versions"`, `"damage_audit"`.
- `tests/test_equipment.py:29-31` & `tests/test_loadouts.py:37` — **CRITICAL INVARIANT:** Equipping an `Iron Ring` into `"Weapon 1 Swap"` MUST still raise `PobError` matching `"slot|Invalid item"`; `catalog_loadout()` must remain deterministic across `create_loadout`.
- `tests/test_support_search.py:18` — **CRITICAL INVARIANT:** `POBMCP.supportCandidates` MUST remain restricted to `(gem.Tier or 0) > 0 and not gem.grantedEffect.isLineage` so `generate_stage` never picks drop-only Lineage supports.
- `tests/test_progression_options.py:48-53` & `tests/test_generate.py:115-127` — **CRITICAL INVARIANT:** Mocked engines only implement legacy Lua methods and `simulated_engine.assert_not_called()` runs on blocked budgets; never call `app.engines.get()` in `toolset_generate.py`, and catch `(KeyError, PobError)` cleanly when probing new Lua methods.

### Golden Exemplars to Copy
- Python MCP toolset module: `src/pob2_mcp/toolset_catalog.py:1-34` and `src/pob2_mcp/toolset_assembly.py:22-90` (Pydantic `Edit` models with `extra="forbid"`, `@server.tool()`, `run`/`run_text`/`to_text`).
- Lua API module: `src/pob2_mcp/lua/api/damage_audit.lua:1-121` (clean local helpers, state preservation on error via `pcall`, explicit `return M`).
- Engine pytest suite: `tests/test_catalog.py:1-79` and `tests/test_reservations.py:1-65` (`pytestmark = pytest.mark.engine`, `engine` fixture, reload round-trip verification).
- MCP stdio E2E test: `tests/test_client_stdio.py:17-55` (`StdioServerParameters`, isolated `POB2_MCP_HOME`/`POB_BUILDS_DIR`/`APPDATA` sibling paths).

### Environment Setup Command (PowerShell 5.1, Isolated Worktree)
```powershell
$root = Split-Path (git rev-parse --path-format=absolute --git-common-dir) -Parent
$env:PATH = "$root\.venv\Scripts;$env:PATH"
$env:PYTHONPATH = "$PWD\src"
$env:POB_PATH = "$PWD\vendor\PathOfBuilding-PoE2"
$env:POB2_MCP_HOME = Join-Path $env:TEMP ("pob2-mcp-" + [guid]::NewGuid().ToString("N").Substring(0,8))
$env:POB_BUILDS_DIR = "$env:POB2_MCP_HOME-builds"
$env:APPDATA = "$env:POB2_MCP_HOME-appdata"
```
*(Keep `POB2_MCP_HOME`, `POB_BUILDS_DIR`, and `APPDATA` as separate siblings so desktop isolation guards never trip.)*

---

### Inter-Checkpoint JSON Contract (Pinned Field Names Across CP1 -> CP2 -> CP3)
All workers MUST use these exact keys:
- **`skill_inspect` (Lua -> Python):** `{ name, variantId, gemId, grantedEffectId, tier, support, isLineage, gemFamily, weaponRequirements, description, tags, skillTypes, requireSkillTypes, addSkillTypes, statSets: [{ index, label, baseFlags, emptyBaseFlags, constantStats, stats }], qualityStats, levelCurve: [{ level, levelRequirement, reqStr, reqDex, reqInt, costs, spiritReservationFlat, spiritReservationPercent, cooldown, storedUses, targetLevelCap }], blindSpots: { emptyBaseFlags, unmappedSkillStats, multiStatSet } }`
- **`audit_spirit_slots` (Lua -> Python):** `{ className, ascendancy, level, attributes: { Str, Dex, Int, ReqStr, ReqDex, ReqInt }, spirit: { total, reserved, unreserved }, slots: { used, max, excludedFromCap: [{ skill, source }] }, lineageSupports: [{ name, count, groupIndices }], duplicateLineage: [str], charms: { limit, empty, equipped }, allocatedNotables: [str], groups: [{ index, main, enabled, label, source, countsTowardSlotCap, includeInFullDPS, weaponSets, spiritFlat, spiritPercent, supportSpiritFlat, reservationMultiplier, gems: [{ name, variantId, support, isLineage, enabled, level, quality, reqStr, reqDex, reqInt, spiritFlat, targetLevelCap, isMinionReservation, levelCurve }] }] }`
- **`calc_weapon_sets` (Lua -> Python):** `{ weaponSetCount, activeWeaponSet, wsPassiveBudget, wsPassiveShared, sets: [{ set, weapons, Str, Dex, Int, ReqStr, ReqDex, ReqInt, attrDeficits: { Str, Dex, Int }, Spirit, SpiritReserved, SpiritUnreserved, wsPassiveCount, disabledSkills: [str], warnings: [str], combinedDPS }] }`
- **`audit_blind_spots` (Lua -> Python):** `{ unmappedPassives: [{ id, name, lines }], unmappedItemMods: [{ slot, item, lines }], emptyBaseFlagSkills: [{ skill, statSetLabel }], unmappedSkillStats: [{ skill, stats }], multiStatSetSkills: [{ skill, labels }] }`
- **`query_synergies` (Python):** `{ query, activeContext, packages, producerConsumerChains, protectedEnablers, recommendedSpiritStack, companionAndUniqueKits, weaponSetHints, antiSynergies, blindSpots }`

---

## 3. Tasks (Adaptive Concurrency, File-Disjoint Ownership & Bounded Waves)

### Checkpoint 1 — Lua Runtime Introspection, Blind-Spot Detector & Multi-Skill/Weapon-Set Primitives
Parallel group: **Worker A** and **Worker B** (100% file-disjoint).

#### Task A (Worker A — Lua Skill Introspection, Spirit/Slot/Weapon-Set Telemetry & Catalog Enrichment)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/lua/api/skill_inspect.lua` (NEW, `<=240` lines)
   - `src/pob2_mcp/lua/api/synergy_audit.lua` (NEW, `<=220` lines)
   - `src/pob2_mcp/lua/api/init.lua`
   - `src/pob2_mcp/lua/api/catalog.lua`
   - `tests/test_skill_inspect.py` (NEW, `<=260` lines)
2. **Exact changes:**
   - Create `skill_inspect.lua` (`<=240` lines) exporting:
     - `M.skill_inspect(args)`: Resolves active or support gem by name, `variantId`, `gemId`, or `grantedEffect.id` (including untiered/Lineage/ascendancy/item-granted skills!). For duplicate entries like `Skeletal Sniper` (`Gems.lua:2505` & `2578`), deterministically prefer tiered, non-hidden, canonical `gameId` (`SkillGem*`) rather than failing or relying on hash order. Returns the pinned `skill_inspect` JSON contract above:
       - `isLineage = gem.grantedEffect.isLineage == true` (read from `grantedEffect`, NOT `gem`!).
       - `levelCurve`: sorted sample of min tier level, 10, 12, 18, 20, plus requested `gemLevel`, with `targetLevelCap` extracted from ALL THREE PoB2 target-level-cap stats: `skill_curses_cannot_apply_to_targets_above_level`, `frost_bomb_exposure_does_not_apply_to_enemies_of_level_higher_than_X`, and `thunderstorm_wet_debuff_cannot_apply_to_targets_above_level` (note: L18 encodes uncapped as `0` for Curses and `100` for `Frost Bomb` — return raw numeric cap so Python handles `0 < cap < enemy_level`).
       - `blindSpots.unmappedSkillStats`: check **`statSet.statMap[statName] == nil`** (NOT `data.skillStatMap` directly and NOT nonexistent global `ModCache` — `statSet.statMap` inherits `data.skillStatMap` via `data.skillStatMapMeta`!), filtering cosmetic/animation stats (`display_*`, `action_allowed_queue_time_*`, `precise_cursor_*`, `disable_visual_*`, `console_*`, `base_is_projectile`, `is_area_damage`, `base_skill_is_minions_only`, `quality_display_*`).
     - `M.audit_blind_spots(args)` and shared global `POBMCP.auditBlindSpots()`: Scans active build's allocated passives (`spec.allocNodes`), equipped items (`itemsTab`), and enabled socket groups (`skillsTab.socketGroupList`) using `modLib.parseMod(line)` (`mods == nil or extra ~= nil` for passive/item text lines) and `statSet.statMap[statName] == nil` / `baseFlags` for skills. Strictly read-only (never calls `U.recalc()` or touches `U.history`).
   - Create `synergy_audit.lua` (`<=220` lines) exporting:
     - `M.audit_spirit_slots(args)`: Follows the pinned `audit_spirit_slots` JSON contract:
       - `slots.max = env.player.modDB:Sum("BASE", nil, "SkillSlots")` (ALREADY includes base `9` per `CalcSetup.lua:1026` — do NOT add 9!).
       - `slots.used` counts enabled socket groups strictly per `SkillsTab.lua:1901-1915`: enabled group with >=1 enabled non-support gem where neither `gemInstance.fromItem`/`fromTree` nor `grantedEffect.fromItem`/`fromTree` is truthy. Lists `fromItem`/`fromTree` groups in `slots.excludedFromCap`.
       - Counts Lineage supports via `gem.grantedEffect.isLineage == true` per gem name (`duplicateLineage` when count > 1).
       - Reads `output.CharmLimit` (hard-capped at 3 in `CalcPerform.lua:1999`) and `output.EmptyCharms` (`CalcPerform.lua:2067`) for Shaman `Sacred Flow`, plus allocated notable names (`allocatedNotables`), per-group Spirit reservation (`spiritFlat`, `spiritPercent`, `supportSpiritFlat`, `reservationMultiplier`, `weaponSets`), and per-gem level/quality/req/targetLevelCap/`isMinionReservation` metadata (including L10/L12/L18/L20 curve points).
     - `M.calc_weapon_sets(args)`: Follows the pinned `calc_weapon_sets` JSON contract:
       - Iterates `set = 1 .. build.itemsTab:GetWeaponSetCount()`, saves/restores `activeItemSet.weaponSet` under `pcall` (and preserves `U.history`), recalculates each set (`U.recalc()`), and computes `wsPassiveCount` and `wsPassiveBudget` using exact `Build.lua:1027-1067` math (`wsMax = (build.maxWeaponSets or 24) + (output.PassivePointsToWeaponSetPoints or 0) + (output.WeaponSetPassivePoints or 0)`, `wsPassiveShared = (ws1 + ws2 + ws3) - max(ws1, ws2, ws3)`).
   - In `init.lua`:
     - Register `"skill_inspect"` and `"synergy_audit"` in `MODULES`.
     - Add `calc_what_if = true` to `POBMCP.keepNull` (so Task E's `calc.lua` can preserve `cjson.null` for `config_set` sub-ops inside `calc_what_if` while stripping nulls for all other sub-ops!).
   - In `catalog.lua`:
     - In `describeGem`: add additive `statSetCount`, `statSetLabels`, `hasEmptyBaseFlags` (preserving all existing keys).
     - In `catalog_loadout`: add additive `weaponSet`, `weaponSetCount`, per-group `includeInFullDPS`, `weaponSets`, per-node `allocMode`, and `slotUsage = { used = ..., max = ... }` (deterministic across `loadout_create` so `test_loadouts.py:37` stays 100% green!).
3. **Golden Exemplar:** `src/pob2_mcp/lua/api/damage_audit.lua:1-121`, `tests/test_catalog.py:1-79`.
4. **Known pitfalls:**
   - Do NOT touch `util.lua`, `gems.lua`, `combat.lua`, or `calc.lua`.
   - Always restore `activeItemSet.weaponSet` and recalculate inside `calc_weapon_sets` even on error (`pcall`), and preserve `U.history`!
   - Keep `skill_inspect.lua <= 240` lines and `synergy_audit.lua <= 220` lines.
5. **Verification command:** `python -m pytest -q tests/test_skill_inspect.py tests/test_catalog.py tests/test_loadouts.py`

#### Task B (Worker B — Enabler-Safe Gems, Weapon-Set Passives/Equipment, Combo Combat Options & Audit Blind Spots)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/lua/api/gem_helpers.lua` (NEW, `<=220` lines)
   - `src/pob2_mcp/lua/api/gems.lua` (stay `<=385` lines! Put ALL new helper/merge logic in `gem_helpers.lua`)
   - `src/pob2_mcp/lua/api/passives.lua` (stay `<=330` lines)
   - `src/pob2_mcp/lua/api/equipment.lua` (stay `<=340` lines)
   - `src/pob2_mcp/lua/api/combat.lua` (stay `<=395` lines!)
   - `src/pob2_mcp/lua/api/damage_audit.lua` (stay `<=180` lines)
   - `src/pob2_mcp/lua/api/reservations.lua` (stay `<=190` lines)
   - `tests/test_combo_primitives.py` (NEW, `<=260` lines)
2. **Exact changes:**
   - Create `gem_helpers.lua` (`<=220` lines, loaded via `dofile(POBMCP_API_DIR .. "/gem_helpers.lua")` inside `gems.lua`) housing ALL new helper logic so `gems.lua` grows by `<=15` net lines (`<=385/400`):
     - `applyGroupOptions(group, spec)` supporting optional `gemLevel` (clamped/validated against `grantedEffect.levels` and character level/attrs), `quality` (`0..23`), `weaponSets` (setting `group.set1`, `group.set2`, `group.set3`), and `label`.
     - `isLineage(gem)` reading `gem.grantedEffect and gem.grantedEffect.isLineage == true`.
     - `classifySupport(gem)` returning `{ tags, spiritReservationFlat, reservationMultiplier, isLineage, enablerRoles }` (derived programmatically from `gem.tags`, `grantedEffect.statSets`, `description`, `spiritReservationFlat`, `isLineage` — recognizing `pin_enabler`, `charge_enabler`, `armour_break_enabler`, `bleed_enabler`, `detonator_enabler`, `stance_enabler`, `parry_enabler`, `warcry_enabler`, `spirit_aura_support`, `companion_enabler`, `remnant_enabler`, `curse_mark_enabler`).
     - `enablerSummary(build)` exported as `POBMCP.enablerSummary` inside `gems.lua`, identifying non-main enabled socket groups that serve as charge/stance/ailment/parry/warcry/curse/mark/companion/aura enablers.
     - `mergeGroups(list, mainIndex, mainGroup, specs, addGroups, preserveSecondary)` implementing exact `gems_apply` semantics:
       - If `args.addGroups` is provided and `args.skill == nil`: leave `mainSocketGroup` and all existing groups untouched; append each `addGroups` entry (updating in place if a non-source secondary group already matches by active skill or non-empty `label`).
       - If `args.skill` is provided with `preserveSecondary = true`: replace only `mainSocketGroup` (keep all non-main secondary groups) and append/update any `args.addGroups`.
       - If `args.groups` is provided without `preserveSecondary`: preserve legacy behavior (replace ordinary groups so `test_gems.py` & `test_assembly.py` stay 100% green).
       - Treat explicit `quality = 0` / `preserveSecondary = false` identically to `nil`.
   - In `gems.lua` (`<=385` lines):
     - Keep `POBMCP.supportCandidates` strictly gated to `(gem.Tier or 0) > 0 and not helpers.isLineage(gem)` (NEVER let Lineage supports enter `support_search.lua`!).
     - In `gems_supports`: add optional `includeLineage` (`boolean`, default `false`) and `role` filter; enrich returned rows with additive `tags`, `spiritReservationFlat`, `reservationMultiplier`, `isLineage`, `enablerRoles`.
     - In `resolve(name, wantSupport)`: allow explicitly named `helpers.isLineage(gem)` supports (`Tier == 0`) to resolve when `wantSupport == true`, while STILL rejecting non-lineage tier-0 / unknown gems (`"Unknown or untiered gem"`).
     - Wire `gem_helpers.lua` into `prepare`/`gems_apply`/`describe` and bind `POBMCP.enablerSummary = helpers.enablerSummary`.
   - In `passives.lua` (`<=330` lines):
     - Support optional `weaponSet` (`0`, `1`, `2`, `3`; default `0`) on `passives_apply`:
       - Compute remaining normal points using exact `Build.lua:1027-1067` shared-point formula: `wsShared = (ws1 + ws2 + ws3) - max(ws1, ws2, ws3)`, `normalUsed = used - wsShared` (preventing WS1+WS2 double-counting!).
       - When `weaponSet > 0`, reject `Keystone`, `Socket`, and ascendancy nodes (which PoB2 forces to `allocMode = 0`), validate `wsCount[weaponSet] + added <= (build.maxWeaponSets or 24) + (U.output().PassivePointsToWeaponSetPoints or 0) + (U.output().WeaponSetPassivePoints or 0)`, and route via `spec:GetAllocationPath(node, weaponSet)` / `spec:CanPathThroughAllocMode(weaponSet, ...)`, setting `spec.allocMode = weaponSet` during allocation and restoring `spec.allocMode = 0` on return/error.
       - Include `allocMode` in `describe()`.
   - In `equipment.lua` (`<=340` lines):
     - Keep `usable(slot)` completely untouched for `equipment_slots().slots` (add optional `swapSlots` key separately so `len(slots)` stays identical for `progression.lua` & `test_generate.py`).
     - Add `editableSlot(tab, name)` permitting `slot.weaponSet ~= nil and slot.weaponSet <= tab:GetWeaponSetCount()` inside `equipment_apply` (so `"Weapon 1 Swap"` / `"Weapon 2 Swap"` / Set 3 swap slots are editable even when Set 1 is active, while still rejecting invalid item classes like an `Iron Ring` in `"Weapon 1 Swap"` with `"Invalid item"` per `test_equipment.py:29-31`!).
     - Run `validatePair` on EVERY weapon set `1..tab:GetWeaponSetCount()` touched in `pending`.
     - Explicit `args.weaponSet` contract: when supplied (`1..GetWeaponSetCount()`), switches `tab.activeItemSet.weaponSet = args.weaponSet` before recalc so callers can equip & inspect any set unambiguously.
   - In `combat.lua` (`<=395` lines):
     - Add safe non-`"shock"` PoE2 1.0 combo vars to `allowed`: `multiplierCombo`, `companionInPresence`, `conditionUsedSkillFromReadyStanceRecently`, `changedStance`, `parryActive`, `bannerPlanted`, `bannerValour`, `conditionBleedAggravated`, `multiplierWitheredStackCount`, `conditionEnemyPinned`, `conditionPinnedEnemyRecently`, `conditionEnemyImmobilised`, `conditionEnemyElectrocuted`, `conditionImpaledRecently`, `multiplierImpalesOnEnemy`, `conditionOpenWeaknessEnemyPresence`.
     - Attach additive `result.blindSpots = POBMCP.auditBlindSpots and POBMCP.auditBlindSpots() or nil` strictly **AFTER line 372** (post-restore, post-`calculate(tab)`, read-only).
   - In `damage_audit.lua` (`<=180` lines):
     - Attach additive `report.blindSpots = POBMCP.auditBlindSpots and POBMCP.auditBlindSpots() or nil` and `report.enablerGroups = POBMCP.enablerSummary and POBMCP.enablerSummary(build) or {}`.
   - In `reservations.lua` (`<=190` lines):
     - Verify `M.reset()` ONLY deletes `list[i].label == label` (`"PoB2 MCP sustained reservation"`) and NEVER removes custom/synergy enabler groups; guard `candidates()` so it respects already-socketed custom enabler groups and available Spirit after enabler reservations (without changing `Elemental Conflux`/`Mana Tempest`/`Arctic Armour` behavior in `test_reservations.py`!).
3. **Golden Exemplar:** `src/pob2_mcp/lua/api/gems.lua:195-215`, `src/pob2_mcp/lua/api/damage_audit.lua:83-121`.
4. **Known pitfalls:**
   - **CRITICAL:** Keep `gems.lua <= 385` and `combat.lua <= 395` (`max_file_lines: 400`).
   - **CRITICAL:** Do NOT add any `allowed` variable in `combat.lua` whose `var` or `label` contains `"shock"` (`tests/test_combat.py:29`).
   - **CRITICAL:** Because Task A runs in parallel, `test_combo_primitives.py` must NOT require `skill_inspect.lua` to be loaded yet (non-nil `blindSpots` integration is tested in CP3 `test_synergy_tools.py` after CP1 merges).
   - **CRITICAL:** Verify `tests/test_support_search.py` and `tests/test_equipment.py` pass unchanged.
5. **Verification command:** `python -m pytest -q tests/test_combo_primitives.py tests/test_gems.py tests/test_combat.py tests/test_damage_audit.py tests/test_reservations.py tests/test_passives.py tests/test_equipment.py tests/test_support_search.py tests/test_herald_uptime.py tests/test_enemy_level.py`

---

### Checkpoint 2 — Python Cross-Skill Synergy Graph Engine, Spirit/Slot/Gem-Level Optimizer & Weapon-Swap Planner
Parallel group: **Worker C** and **Worker D** (100% file-disjoint; depends on CP1 Lua methods).

#### Task C (Worker C — Programmatic Mechanics Extractor & Hybrid 27-Ascendancy Interaction Graph)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/synergy/__init__.py` (NEW, docstring-only `<=10` lines — **NO eager sibling imports** so parallel Worker D never races with `__init__.py`!)
   - `src/pob2_mcp/synergy/mechanics.py` (NEW, `<=340` lines)
   - `src/pob2_mcp/synergy/rules_martial.py` (NEW, `<=360` lines)
   - `src/pob2_mcp/synergy/rules_caster.py` (NEW, `<=360` lines)
   - `src/pob2_mcp/synergy/graph.py` (NEW, `<=340` lines)
   - `tests/test_synergy_graph.py` (NEW, `<=280` lines)
2. **Exact changes:**
   - `mechanics.py`: Pure, deterministic mechanical classifier turning any live `skill_inspect` payload into `{ role, produces, consumes, triggers, scalesWith, protectedEnabler, enablerReason }` across PoE2 1.0 states (`frenzy_charge`, `power_charge`, `endurance_charge`, `rage`, `glory`, `valour`, `combo`, `darkness`, `ready_stance`, `blood_stance`, `sand_stance`, `parried`, `pin`, `heavy_stun`, `primed_stun`, `freeze`, `shock`, `electrocute`, `ignite`, `bleed`, `poison`, `necrotic_poison`, `armour_break`, `impale`, `wither`, `decay`, `exposure`, `curse`, `mark`, `fire_infusion`, `cold_infusion`, `lightning_infusion`, `remnant`, `chilled_ground`, `shocked_ground`, `ignited_ground`, `jagged_ground`, `fissure`, `gas_cloud`, `bell`, `orb_lightning`, `flame_wall_proj`, `companion_ally`, `minion_offering`, `corpse`, `stealth`, `trap_hazard`). Also provides `match_producer_consumer(profile, candidate_profiles)` for programmatic synergy discovery on ANY skill in PoB2 0.26.0!
   - `rules_martial.py`: Structured PoE2 1.0 combo packages (compact typed dicts/dataclasses, zero duplication!) for **Duelist** (`Knight`, `Master at Arms`), **Huntress** (`Amazon`, `Ritualist`, `Spirit Walker`), **Warrior** (`Titan`, `Warbringer`, `Smith of Kitava`), **Mercenary** (`Witchhunter`, `Gemling Legionnaire`, `Tactician`), and **Ranger** (`Deadeye`, `Pathfinder`) — explicitly encoding exact PoB2 v0.26.0 names:
     - Duelist Knight `Perforate` / `Bloodied Blade` (`Rending Dash` + `Pin` -> `Combat Frenzy` [L10-12 20q] + `Charge Profusion II` -> Blood Stance -> `Perforate` [`Ancestral Crescendo`] + `Sandblast` [`Haemocrystals`] -> `Master of the Arena`; `Parry` + `Shattering Parry` -> `Exploit Weakness`; `Berserk` + `Bloodthirst`; `War Banner`; `Herald of Blood`; `Summon Squire` + `Beetlebite`/`Perfidy`/`Fixation of Yix`/`Dreadfist`/`Blood Price`/`Sandstorm Visage`/`Leer Cast` + `Uruk's Smelting`/`Open Wound II`/`Romira's Requital`).
     - Master at Arms `Perforate` Bleed + 3-Set `Manifold Master` / notable `Redblade` (`Forge of the Molten One`); Amazon `Lightning Spear` + `Storm Lance` + `Sniper's Mark` + `Barrage` + `Combat Frenzy`/`Kitoko's`; Ritualist `Rake` + `Blood Hunt` + `Blood Boil` + 3-Ring `Wildwood Persistence`; Spirit Walker `Whirling Slash` + `Twister` + `Vivid Stampede`/`Primal Bounty` & `Tame Beast` Zoo; Titan Slams/Warcries/`Hammer of the Gods` & `Brink I`/`Brink II` -> `Boneshatter`; Warbringer `Shield Wall` (`Ahn's Citadel` + `Kaom's Madness`) + 0-CD Warcries + `Imploding Impacts` & `Ancestral Warrior`/`Shockwave Totem`; Smith of Kitava `Fire Spell on Melee Hit` + `Temper Weapon` + `Manifest Weapon`; Witchhunter `Permafrost`->`Fragmentation`, `Galvanic Rounds`->`Shockburst Shards`, `Gas`/`Oil`/`Explosive Grenade`->`Explosive Shot`, `Armour Piercing`->`High Velocity Rounds`; Gemling `Gem Studded` + `Advanced Thaumaturgy`; Tactician `Siege Cascade` Pin + `A Solid Plan` multi-Banner & `Mortar Cannon` (`Cannons, Ready!`); Deadeye `Lightning Arrow` + `Lightning Rod` + `Called Shots`; Pathfinder `Poisonburst Arrow` + `Toxic Growth` + `Gas Arrow`/`Acidic Concoction`.
   - `rules_caster.py`: Structured PoE2 1.0 combo packages for **Sorceress** (`Stormweaver`, `Chronomancer`, `Disciple of Varashta`), **Witch** (`Infernalist`, `Blood Mage`, `Lich`, `Abyssal Lich`), **Shadow** (`Assassin`, `Infiltrator`), **Monk** (`Invoker`, `Acolyte of Chayula`, `Martial Artist`), and **Druid** (`Oracle`, `Shaman`), PLUS shared cross-tag mechanical chains (Projectile+`Flame Wall`, Lightning+`Orb of Storms`/`Lightning Rod`, Cold+`Frost Bomb`/`Frost Wall`, `Tempest Bell`+Strikes, `Combat Frenzy`+`Resonance`->Power Charges, `Contagion`+`Essence Drain`+`Dark Effigy`+`Wither`, `Warcry`+Slam, `Armour Break`+Payoffs, `Companion`/`Squire` aura kits).
   - `graph.py`: Exposes `query_synergies(engine_call, skill=None, ascendancy=None, tag=None, include_active_build=True)` and `enrich_skill_inspect(raw_inspect)`:
     - Enriches `skill_inspect` output with `mechanics` from `mechanics.py`.
     - Matches curated packages by skill, ascendancy, tag, or active build loadout AND merges live programmatic producer↔consumer edges + live `gems_supports` enabler recommendations.
     - Validates recommended gems against live PoB2 catalog (flagging any unavailable/item-granted/ascendancy-granted skill accurately — never hallucinating nonexistent gems!).
     - Returns structured `{ query, activeContext, packages, producerConsumerChains, protectedEnablers, recommendedSpiritStack, companionAndUniqueKits, weaponSetHints, antiSynergies, blindSpots }`.
3. **Golden Exemplar:** `src/pob2_mcp/toolset_advice.py:9-90` (clean concise Python dict/helper style), `tests/test_catalog.py:1-79`.
4. **Known pitfalls:**
   - **CRITICAL:** Keep EVERY file strictly `<= 360` lines (well below the 400-line limit) and avoid repeating identical 10-line structures across `rules_martial.py` and `rules_caster.py` (use a compact shared schema builder helper `pkg(...)` in `mechanics.py` so every package entry is 5–8 terse lines!).
   - Verify exact PoB2 0.26.0 gem/node names (`Galvanic Rounds`, `Shockburst Shards`, `Cast on Elemental Ailment`, `Cast on Critical`, `Charge Profusion I`/`Charge Profusion II`, `Pin` [Tier 1 — NOT `Pin II` which is Tier 0!], `Brink I`/`Brink II`, `Ancestral Crescendo`, `Haemocrystals`, `Shattering Parry`, `Exploit Weakness`, `Uruk's Smelting`, `Open Wound II`, `Romira's Requital`, `Lead me through Grace...`, `Redblade` -> `Forge of the Molten One`).
5. **Verification command:** `python -m pytest -q tests/test_synergy_graph.py`

#### Task D (Worker D — Spirit/Skill-Slot/Lineage Auditor, Utility Gem-Level Optimizer & Weapon-Swap Planner)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/synergy/spirit_slots.py` (NEW, `<=320` lines)
   - `src/pob2_mcp/synergy/weapon_swap.py` (NEW, `<=280` lines)
   - `tests/test_spirit_and_swap.py` (NEW, `<=260` lines)
2. **Exact changes:**
   - `spirit_slots.py`: Exposes `analyze_spirit_and_slots(raw_audit, target_level=None, enemy_level=82)`:
     - Validates Spirit budget (`spiritTotal`, `spiritReserved`, `spiritUnreserved`, `deficit`), campaign Spirit note (100 total: Act 1 +30, Act 3 +30, Interlude 3 +40), ascendancy Spirit rules (`A Solid Plan` 50% less persistent reservation, `Tribute to Utula` +30% Spirit, `Sacred Flow` capped at +120 via `charms.limit=3` & `charms.empty`, `Lead me through Grace...`, `Beidat's Will`).
     - Validates Skill-Slot cap (`slots.used` vs `slots.max`: base 9 + Unset Ring +1 each + Gemling +2; explicitly lists `excludedFromCap` for `fromItem`/`fromTree` skills like `Sigil of Power`, `Summon Squire`, `Called Shots`, `Life Remnants`).
     - Validates Lineage Support 1-per-name cap (`MaxLineageCount = 1`) and flags duplicates.
     - Computes **Utility Gem Level & Quality Recommendations** for every socketed gem:
       1. **Attribute-safe low-level + 20% quality:** Detects off-attribute utility/buff gems (`Combat Frenzy`, `Wind Dancer`, `Blink`, `Orb of Storms`, `Profane Ritual`, `Flame Wall`, utility Marks, Heralds on off-attr builds) whose current/max-level `reqDex`/`reqInt`/`reqStr` causes or tightens attribute pressure against primary gems (e.g. Lv20 `Berserk` 157 Str vs `Combat Frenzy` Dex req); recommends the exact highest attribute-safe low level (e.g. L10–12) + 20% quality with exact attribute savings & quality rationale!
       2. **Endgame target-level cap floor (`enemy_level >= 79`):** Checks `targetLevelCap` from `audit_spirit_slots` on Curses, `Frost Bomb`, and `Thunderstorm`; if current level has `0 < cap < enemy_level`, emits a `critical` warning and recommends **Level 18 + 20% quality** (exact breakpoint removing the cap — `0` uncapped on Curses, `100` on `Frost Bomb` — without L19-20 cost/INT spike).
       3. **Minion reservation max-level rule:** Detects persistent Skeletal Minions (`isMinionReservation` where L20 Spirit < L1 Spirit); if below max usable level, warns NEVER to down-level because Spirit drops 60–67% at L20 (critical for summoner & Abyssal Lich `Umbral Well`).
   - `weapon_swap.py`: Exposes `analyze_weapon_swap(raw_sets, loadout, synergy_hint=None)`:
     - Inspects live `calc_weapon_sets` data across Set 1, Set 2 (and Set 3 for Master at Arms).
     - Reports `allSetsZeroWarnings` boolean, per-set `attrDeficits`, `spiritUnreserved`, `disabledSkills`, `warnings`, `wsPassiveCount` vs `wsPassiveBudget` (24 / 30 Master at Arms / 100 Witchhunter).
     - Detects **Attribute Brick Traps** (a gem/item passes on Set 1 but fails Str/Dex/Int on Set 2, or weapon-set travel nodes break shared requirements) and **Spirit Drop Traps** (Spirit pool drops on Set 2 causing `SpiritUnreserved < 0` or despawning persistent buffs/minions).
     - Produces concrete **WS1 (clear/setup/mobility/parry) vs WS2 (bossing/payoff/curse/Sigil of Power/banner/warcry)** role plan tailored to the build's class/ascendancy/main skill (including Master at Arms 3rd set and Witchhunter 100-pt split).
3. **Golden Exemplar:** `src/pob2_mcp/toolset_budget.py:1-120` (clean pure-Python analyzer over structured engine JSON).
4. **Known pitfalls:**
   - Do NOT import `rules_martial.py` / `rules_caster.py` in a circular way; keep `spirit_slots.py` and `weapon_swap.py` cleanly parameterized on `raw_audit` / `raw_sets` / optional `synergy_hint` dict so C and D stay completely decoupled!
   - Keep `spirit_slots.py <= 320` lines and `weapon_swap.py <= 280` lines.
5. **Verification command:** `python -m pytest -q tests/test_spirit_and_swap.py`

---

### Checkpoint 3 — Full MCP Toolset Wiring, Optimizer/Generator Combo Integration & Real-Build E2E Validation
Serial inside CP3: **Task E** (MCP toolsets, `server.py`, `app.py`, `knowledge/synergies.md`), then **Task F** (`toolset_generate.py`, `README.md`, `tests/test_synergy_e2e.py`) so F tests the complete wired MCP server.

#### Task E (Worker E — New Synergy MCP Tools & Upgrades to Advice, Assembly, Calc, Server & Knowledge)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/toolset_synergy.py` (NEW, `<=160` lines)
   - `src/pob2_mcp/toolset_assembly.py` (stay `<=210` lines)
   - `src/pob2_mcp/toolset_advice.py` (stay `<=290` lines)
   - `src/pob2_mcp/toolset_calc.py` (stay `<=130` lines)
   - `src/pob2_mcp/lua/api/calc.lua` (stay `<=385` lines — add `config_set` and `assembly_apply` to `WHAT_IF_METHODS`, keeping `build_new` rejected!)
   - `src/pob2_mcp/server.py` (register `toolset_synergy`)
   - `src/pob2_mcp/app.py` (concise `INSTRUCTIONS` update referencing `inspect_skill`, `find_synergies`, `audit_spirit_and_slots`, `suggest_weapon_swap`, `pob://guides/synergies`, and never stripping enabler links!)
   - `src/pob2_mcp/knowledge/synergies.md` (NEW, `<=120` lines)
   - `tests/test_synergy_tools.py` (NEW, `<=220` lines)
2. **Exact changes:**
   - `toolset_synergy.py`: Registers 4 MCP tools:
     1. `inspect_skill(skill: str, gem_level: int | None = None, include_level_curve: bool = True)` -> calls `skill_inspect` + `synergy.graph.enrich_skill_inspect`.
     2. `find_synergies(skill: str | None = None, ascendancy: str | None = None, tag: str | None = None, include_active_build: bool = True)` -> calls `synergy.graph.query_synergies`.
     3. `audit_spirit_and_slots(target_level: int | None = None, enemy_level: int = 82)` -> calls `audit_spirit_slots` + `synergy.spirit_slots.analyze_spirit_and_slots`.
     4. `suggest_weapon_swap(archetype: str | None = None, verify_sets: bool = True)` -> calls `calc_weapon_sets`, `catalog_loadout`, `synergy.graph.query_synergies` (lightweight hint), and `synergy.weapon_swap.analyze_weapon_swap`.
   - `toolset_assembly.py`:
     - Extend `Group` with optional `gemLevel: Level | None = None`, `quality: Annotated[int, Field(ge=0, le=23)] = 0`, `weaponSets: list[Annotated[int, Field(ge=1, le=3)]] | None = None`, `label: Label | None = None`.
     - Extend `Gems` with `skill: Label | None = None` (requiring at least one of `skill` or `addGroups` via Pydantic `@model_validator`), `preserveSecondary: bool = False`, and `addGroups: list[Group] | None = None`.
     - Extend `Passives` with optional `weaponSet: Literal[0, 1, 2, 3] = 0`.
     - Extend `Equipment` with optional `weaponSet: Literal[1, 2, 3] | None = None`.
     - Extend `gems_supports` with optional `role: str | None = None` and `include_lineage: bool = False` passed to Lua (`includeLineage`).
   - `toolset_advice.py`:
     - Integrate `synergy.graph.query_synergies` for ALL ascendancies/skills (`evidence["synergies"]`), add `find_synergies` / `audit_spirit_and_slots` / `suggest_weapon_swap` to `next_calls` when relevant (every `next_calls` entry MUST use exact valid tool argument names and succeed when executed live on a fresh empty build per `test_advice.py:64`!), and include `guides["synergies"] = knowledge.read("synergies")`.
     - **CRITICAL:** Preserve all existing assertions in `tests/test_advice.py` (`Deadeye` MUST NOT appear in `Titan` advice JSON, `progression` guide remains Deadeye Lightning Arrow only, `clarify` / `discover_league` untouched!).
   - `toolset_calc.py` & `calc.lua`:
     - Allow `set_config` -> `config_set` and `assemble_build` -> `assembly_apply` in `WHAT_IF_TOOLS` / `WHAT_IF_METHODS` (still rejecting `build_new` per `test_parity_b.py:154`!).
     - Inside `calc.lua` `calc_what_if`: strip `cjson.null` from `op.args` ONLY when `op.method ~= "config_set"` (relying on `POBMCP.keepNull.calc_what_if = true` from Task A so `what_if` with `set_config` null-clearing works!).
   - `server.py` & `app.py`: Register `toolset_synergy` in `TOOLSETS` and update `INSTRUCTIONS` concisely (preserve ALL required substrings: `build_advice`, `wait`, `pob_versions`, `damage_audit`, AND **`include_utilities=true`**!).
   - `knowledge/synergies.md`: Starts with `# PoE2 Cross-Skill Synergies & Combo Engine\n` (required by `knowledge.topics()` / `test_guides.py`). Concise mechanics guide covering multi-skill state machines, Spirit/9-slot/Lineage rules, low-level utility gem tech (and L18 Curse/Frost Bomb/Thunderstorm cap + max-level Minion rule), Weapon Set 1 vs 2 swaps, and PoB2 0.26.0 blind spots. **CRITICAL: MUST NOT contain the word `"Deadeye"`** (would break `test_advice.py:45`!).
3. **Golden Exemplar:** `src/pob2_mcp/toolset_catalog.py:1-34`, `src/pob2_mcp/toolset_advice.py:147-225`, `tests/test_advice.py:1-89`.
4. **Known pitfalls:**
   - Ensure `test_advice.py::test_clarify` assertion `"Deadeye" not in json.dumps(titan)` AND `test_advice.py::test_journey` live `next_calls` execution pass!
   - Ensure `test_synergy_tools.py` explicitly verifies non-nil `damage_audit["blindSpots"]` and `combat_report["blindSpots"]` (bridging CP1 A + B).
5. **Verification command:** `python -m pytest -q tests/test_synergy_tools.py tests/test_advice.py tests/test_assembly.py tests/test_parity_b.py tests/test_guides.py tests/test_client_stdio.py tests/test_equipment_stdio.py tests/test_engine_calc.py`

#### Task F (Worker F — Combo-Aware `generate_build`, Documentation & Real-Build Multi-Ascendancy E2E Suite)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/toolset_generate.py` (stay `<=390` lines!)
   - `src/pob2_mcp/synergy/build_package.py` (NEW, `<=200` lines — helper invoked by `toolset_generate.py` to keep `toolset_generate.py <= 390` lines!)
   - `README.md` (document `inspect_skill`, `find_synergies`, `audit_spirit_and_slots`, `suggest_weapon_swap`, `include_synergies`, PoB2 0.26.0 blind-spot reporting, AND update line 160 `what_if` docs to include `set_config` and `assemble_build`)
   - `tests/test_synergy_e2e.py` (NEW, `<=260` lines)
2. **Exact changes:**
   - `synergy/build_package.py`:
     - `attach_stage_intelligence(engine, stage, ascendancy, skill)`: Non-destructively probes `audit_blind_spots` + `audit_spirit_slots` on the stage's loaded state (catching `(KeyError, PobError)` cleanly on mocked/simulated engines that don't implement those methods!) and attaches additive `stage["blindSpots"]` and `stage["spiritAudit"]`.
     - `apply_synergy_package(engine, stage, ascendancy, skill, level)`: Executed ONLY when `include_synergies=True`, `not stage["failures"]`, and `stage["skillStatus"] != "gated"`, **strictly BEFORE `_verify` and `_compact`** in `_construct`:
       - Queries `query_synergies` against the isolated `engine` (NEVER `app.engines.get()`), selects compatible enabler skills/supports and attribute-safe utility Spirit buffs (honoring campaign+gear Spirit budget, 9-slot cap, Lineage limit, and low-level utility gem tech like L10-12 `Combat Frenzy` + 20% qual).
       - Forces `includeInFullDPS = False` on all added enabler/buff groups, skips minion-spawning enablers (recording them in `skipped` with reason `"Minion active skill sets sustainKnown=false in PoB2 boss sustain model"`), and validates each candidate addition via `build_export` snapshot -> `gems_apply(addGroups=[...])` -> `generate_measure`, rolling back cleanly via `build_load_xml` if any candidate introduces `failures`, drops `sustainedDPS`, or makes `SpiritUnreserved < 0`!
       - Refreshes `stage` (`stats`, `combat`, `failures`) from `generate_measure` and records `stage["synergyPackage"]` (`applied`, `skipped`, `preservedEnablers`) so `_verify` round-trips the final share code and `_groups_match` matches `[main, *reservationSearch.selected, *synergyPackage.applied]`.
   - `toolset_generate.py`:
     - Add optional `include_synergies: bool = False` parameter to `generate_build`.
     - NEVER call `app.engines.get()`; compute top-level `synergyPlan` from pure-Python curated lookup when budget is blocked (keeping `simulated_engine.assert_not_called()` 100% green in `test_generate.py:127`!), or enriched via the isolated `engine` inside the valid-budget block.
     - Attach additive `blindSpots` / `spiritAudit` on stages via `attach_stage_intelligence`, and run `apply_synergy_package` before `_verify` when `include_synergies=True` while keeping `test_generate.py`, `test_progression_options.py`, and `test_optimizer_stdio.py` 100% green when `include_synergies=False`!
   - `tests/test_synergy_e2e.py`:
     - Keep MCP stdio setup compact in a small helper (`<10` lines identical to `test_client_stdio.py` / `test_optimizer_stdio.py` so `SLOP-003` never trips!).
     - Real MCP `mcp.client.stdio` end-to-end acceptance test exercising:
       1. `inspect_skill` on `Perforate`, `Combat Frenzy`, `Elemental Weakness`, `Skeletal Reaver`, `Gas Grenade`, `Tempest Bell`
       2. `find_synergies` across **7+ distinct ascendancy archetypes** (Duelist Knight `Perforate`/`Bloodied Blade`, Mercenary Witchhunter `Gas Grenade` & Tactician `Siege Cascade`, Sorceress Stormweaver `Spark`, Monk Invoker `Ice Strike`/`Tempest Bell`, Huntress Ritualist `Rake` & Amazon `Lightning Spear`, Warrior Titan `Hammer of the Gods`, Witch Lich `Essence Drain`)
       3. Building a real multi-skill Duelist Knight (`Perforate` + `Rending Dash`/`Pin` + `Combat Frenzy` Lv10 20% qual + `Charge Profusion II` + `Berserk` + `Sandblast`/`Haemocrystals`), running `audit_spirit_and_slots`, `suggest_weapon_swap`, `damage_audit`, `combat_report`, and verifying `assemble_build(..., preserveSecondary=True)` does NOT strip enabler groups!
       4. `generate_build(..., include_synergies=True, target_level=38, trial_limit=1)` on a real build verifying that synergy enablers are socketed, reloaded, Spirit/slot-compliant, and preserved alongside `synergyPlan`/`blindSpots`/`spiritAudit`.
3. **Golden Exemplar:** `tests/test_client_stdio.py:17-55`, `tests/test_optimizer_stdio.py:33-89`.
4. **Known pitfalls:**
   - **CRITICAL:** Both `tests/test_generate.py` (`simulated_engine`) AND `tests/test_progression_options.py` (`Simulation`) mock `acall` with strict dict dispatch! Catch `(KeyError, PobError)` cleanly when probing optional Lua methods.
   - **CRITICAL:** Keep `toolset_generate.py <= 390` lines (currently 312).
5. **Verification command:** `python -m pytest -q tests/test_synergy_e2e.py tests/test_generate.py tests/test_progression_options.py tests/test_optimizer_stdio.py tests/test_equipment_stdio.py`

---

## 4. Checkpoints

Run commands individually (never chain with bare `&&` so PowerShell 5.1 works identically):
- **CP1 (Tasks A + B parallel):**
  - Workers finish -> Lead runs `git status --porcelain` & `git diff --name-only` to enforce strict ownership -> inspect actual diffs & line counts -> run:
    - `python -m compileall -q src`
    - `python -m pytest -q tests/test_skill_inspect.py tests/test_combo_primitives.py tests/test_catalog.py tests/test_loadouts.py tests/test_gems.py tests/test_combat.py tests/test_damage_audit.py tests/test_reservations.py tests/test_passives.py tests/test_equipment.py tests/test_support_search.py tests/test_herald_uptime.py tests/test_enemy_level.py`
    - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`
  - Path-scoped commit (`git add -- <explicit CP1 files>`) -> log commit SHA & evidence in `plan.md`.
- **CP2 (Tasks C + D parallel):**
  - Workers finish -> Lead audits ownership & diffs -> run:
    - `python -m compileall -q src`
    - `python -m pytest -q tests/test_synergy_graph.py tests/test_spirit_and_swap.py`
    - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`
  - Path-scoped commit -> log SHA & evidence in `plan.md`.
  - **Fresh Lead Handoff Gate (`SKILL.md:54` / `GEMINI.md:19`):** After CP2 completes (2 checkpoints / 4 worker dispatches), hand off CP3 + Proof + Blind Evaluation to a fresh isolated Lead context (reading `plan.md` cold) so no single Lead exceeds 2 checkpoints or 8 dispatches.
- **CP3 (Task E, then Task F serial — executed by Fresh Lead):**
  - E finishes -> audit & verify E tests -> F finishes -> audit & verify F tests + full regression suite + 6-mutation proof + Blind Evaluator + `python -IB tools/rehab/verify_changes.py` + `check_continuity.py` -> path-scoped commit -> log final SHA & evidence in `plan.md`.

---

## 5. How It Runs (Fresh Lead Orchestration Contract)

- Read `plan.md` in full before acting; confirm dedicated working branch (`feat/cross-skill-synergy-engine`, never `main`/`master`/`develop`/`release/*`) and clean tree.
- **Zero Product Edits by Lead & Protected-Path Unlock Rule:** Lead writes **NO** product, test, linter, or skill code. Lead ONLY updates `plan.md`, runs verification/git inspection commands, and creates commits. Because `.rehab-lint.json`, `.rehab-baseline.json`, `.claude/settings.json`, `.pre-commit-config.yaml`, `tools/rehab`, locked tests/specs, and canonical `AGENTS.md`/`GEMINI.md` are locked in `protected_paths` against workers — and Claude Code `PreToolUse` hooks inherit session startup env rather than in-session `export` — perform Lead-only protected-path actions (`AGENTS.md`/`GEMINI.md` exemplar updates, commit-time `--ratchet-baseline`, or reverting rogue protected-file diffs) in a separate Lead/human terminal outside Claude Code's worker hook (never launch a worker-spawning session with `REHAB_ROLE=lead`). Workers MUST NEVER set `REHAB_ROLE=lead`.
- At each checkpoint, dispatch parallel tasks simultaneously with strict briefs naming: scope, **owned files and ONLY those**, exemplar `file:line`, zero-slop comment rule, active Engine Non-Destruction rules, proof command, report format, and **explicit ban on setting `REHAB_ROLE=lead`, writing to Git (read-only inspection is allowed), editing `plan.md`, touching `protected_paths`, or weakening existing tests**.
- **Primary Cross-Harness Read-Write Guard:** After EVERY worker returns, Lead runs `git status --porcelain` and `git diff --name-only`. Immediately reject/revert any edit outside the worker's owned files or inside protected paths.
- **Sole Committer (Path-Scoped Only) & Explicit Baseline Ratchet:** After all checkpoint tests and read-only full-repo lint checks pass, verify `.rehab-baseline.json` stays empty (`0` errors; no baseline expansion), then commit ONLY via `git add -- <explicit-owned-files>` — NEVER `git add -A` or `git add .`.
- **Dynamic Amendment:** If anything unplanned surfaces, record it in `plan.md` BEFORE dispatching a worker.
- **Concrete Handoff Cap:** Stop and hand off to a fresh Lead at ~50% context OR after at most 2 checkpoints / 8 worker dispatches (whichever comes first). Log exact checkpoint SHAs and evidence into `plan.md` before every handoff.

---

## 6. The Proof (Zero-Trust + Worker Mutation Testing + Blind E2E)

### One-Line Deliberate Mutation Matrix (6 Mutations Covering AC1-AC5)
A dedicated verification worker executes each 1-line fault in isolation, captures the failing pytest assertion & non-zero exit code, applies the **exact reverse edit** (never `git reset`), and confirms green rerun:
1. **AC1 (`tests/test_skill_inspect.py::test_perforate_and_blindspots`):** In `src/pob2_mcp/lua/api/skill_inspect.lua`, mutate empty `baseFlags` detection (`emptyBaseFlags = false`) -> assert test fails expecting `Perforate` / `Bloodied Blade` empty `baseFlags` blind spot -> reverse -> green.
2. **AC2 (`tests/test_synergy_graph.py::test_multi_ascendancy_synergies`):** In `src/pob2_mcp/synergy/graph.py`, mutate package lookup to return `[]` -> assert test fails expecting `Combat Frenzy` + `Pin` + `Haemocrystals` for Duelist Knight `Perforate` -> reverse -> green.
3. **AC3 (`tests/test_spirit_and_swap.py::test_curse_level18_and_minion_max`):** In `src/pob2_mcp/synergy/spirit_slots.py`, mutate target-level cap guard (`if False:`) -> assert test fails expecting L18 recommendation for L10 `Elemental Weakness` at `enemy_level=82` -> reverse -> green.
4. **AC4 (`tests/test_spirit_and_swap.py::test_weapon_swap_attribute_brick`):** In `src/pob2_mcp/synergy/weapon_swap.py`, mutate attribute-deficit check to ignore Set 2 deficits -> assert test fails expecting attribute-brick detection -> reverse -> green.
5. **AC5a (`tests/test_synergy_e2e.py::test_enabler_preservation_and_generate`):** In `src/pob2_mcp/lua/api/gem_helpers.lua`, mutate `preserveSecondary` branch to wipe non-main groups -> assert test fails expecting `Combat Frenzy` / `Rending Dash` preserved -> reverse -> green.
6. **AC5b (`tests/test_synergy_e2e.py::test_enabler_preservation_and_generate`):** In `src/pob2_mcp/synergy/build_package.py`, short-circuit `apply_synergy_package` to return early without applying -> assert test fails expecting `include_synergies=True` applied synergy enablers -> reverse -> green.

### Full Verification Suite (Run Separately)
```powershell
python -m compileall -q src
python -m pytest -q
python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json
python -IB tools/rehab/verify_changes.py
python -IB tools/rehab/check_continuity.py
```
*(Run full `pytest` across disjoint file shards if needed for speed, ensuring every single collected test executes with 0 failures and 0 skips. Use `--fix` on `verify_changes.py` ONLY if a real defect is fixed with a `.rehab/defects/<slug>.json` record per `tools/rehab/DEFECTS.md`.)*

### Clean-Context Blind Evaluator
After CP3 passes, launch ONE fresh subagent with zero worker traces to run real MCP `stdio` calls (`python -m pob2_mcp serve` and `python -m pob2_mcp doctor`) across real build workflows (Duelist Knight `Perforate`+`Combat Frenzy`+`Pin`+`Berserk`+`Sandblast`/`Haemocrystals`, Mercenary `Gas Grenade`+`Explosive Shot`, Sorceress `Spark`+`Orb of Storms`+`Flame Wall`, Monk `Ice Strike`+`Tempest Bell`+`Resonance`, Witch `Essence Drain`+`Contagion`+`Dark Effigy`, Warrior `Hammer of the Gods`+`Infernal Cry`), verify all 6 ACs + full lint/test checks independently, and report observed numbers and any gaps.

---

## 7. Cold Review & Hand Over

### Cold Plan Audit Findings & Binding Amendments (Auditor `1ef2101b`, 2026-12-17)
All 17 blocking findings from the independent read-only Cold Plan Auditor have been incorporated directly into Sections 1–6 above:
1. **Lineage supports (`Tier=0`, `gem.grantedEffect.isLineage`)**: Added opt-in `include_lineage: bool = False` on `gems_supports` and explicit-name Lineage support resolution in `gems_apply`, while keeping `POBMCP.supportCandidates` gated to `Tier > 0 and not isLineage` so `support_search.lua` stays untouched (`test_support_search.py:18`).
2. **Exact PoB2 v0.26.0 names & duplicate `Skeletal Sniper`**: Corrected `Brink I`/`II`, `Charge Profusion I`/`II`, `Pin` (Tier 1), `Lead me through Grace...`, `Redblade` (`Forge of the Molten One`), `Assassin`/`Infiltrator`; added `thunderstorm_wet_debuff_cannot_apply_to_targets_above_level`; specified deterministic canonical resolution for duplicate `Skeletal Sniper`.
3. **Feature-branch `verify_changes.py`**: Removed `--fix` from feature-branch verification (`defect_guard.py:168-169` reserves `--fix` for recorded defect fixes under `.rehab/defects/`).
4. **Locked test invariants**: Documented `"Deadeye"` ban in `knowledge/synergies.md` (`test_advice.py:45`), `# Title` line 1 (`test_guides.py`), live-executable `next_calls` on empty build (`test_advice.py:64`), `"include_utilities=true"` in `app.INSTRUCTIONS` (`test_equipment_stdio.py:28`), `README.md:160` `what_if` update, and added all affected existing tests (`test_equipment.py`, `test_herald_uptime.py`, `test_enemy_level.py`, `test_support_search.py`, `test_loadouts.py`, `test_progression_options.py`, `test_client_stdio.py`, `test_equipment_stdio.py`, `test_engine_calc.py`) to checkpoint verification shards.
5. **Exact `SKILL.md:54` Handoff Cap**: Restored ~50% context OR `<=2` checkpoints / `8` worker dispatches; scheduled Fresh Lead handoff after CP2.
6. **File-length & parallelism safety**: Split Task A into `skill_inspect.lua` (`<=240`) + `synergy_audit.lua` (`<=220`); moved all new `gems.lua` helpers into `gem_helpers.lua` (`gems.lua <= 385`); kept `synergy/__init__.py` empty/docstring-only for CP2 parallelism; deferred CP1 A+B `blindSpots` integration test to CP3 `test_synergy_tools.py`; guarded `test_synergy_e2e.py` against `SLOP-003`.
7. **PoB2 engine & inter-checkpoint contracts**: Pinned exact JSON keys for `skill_inspect`, `audit_spirit_slots`, `calc_weapon_sets`, `audit_blind_spots`, `query_synergies`; switched skill stat check to `statSet.statMap[stat] == nil` + `modLib.parseMod`; fixed `SkillSlots` (already includes base 9), `SkillsTab.lua:1901-1915` slot counting, `output.CharmLimit`/`output.EmptyCharms`, `Build.lua:1027-1067` weapon-set passive math + `GetAllocationPath`, `equipment.lua` swap-slot editing + per-set `validatePair`, `POBMCP.keepNull.calc_what_if = true` + per-op null stripping in `calc.lua`, post-restore `combat_report.blindSpots`, optional `Gems.skill` when `addGroups` is passed, pre-`_verify` `apply_synergy_package` with minion/sustain rollback guard, and 6th mutation proof on `synergy/build_package.py`.

### Checkpoint Ledger
- **CP1 (`7098b8f`):** DONE — 13 files (`skill_inspect.lua` 248L, `synergy_audit.lua` 212L, `init.lua` 80L, `catalog.lua` 177L, `test_skill_inspect.py` 212L, `gem_helpers.lua` 211L, `gems.lua` 369L, `passives.lua` 322L, `equipment.lua` 322L, `combat.lua` 381L, `damage_audit.lua` 123L, `reservations.lua` 170L, `test_combo_primitives.py` 247L). Verified: `compileall` exit 0, `anti_slop_lint` PASS (0 errors), 36 passed in 49.57s (0 failures, 0 skips).
- **Dynamic Amendment (2026-12-17, included in `e3baa5f`):** Guarded `if skill.socketGroup then` in `synergy_audit.lua:85-88` (and `grantedEffect` check at line 185) so empty builds with zero socket groups never throw `table index is nil`, with empty-build assertions added to `tests/test_skill_inspect.py`.
- **CP2 (`e3baa5f`):** DONE — 11 files (`synergy_audit.lua` 214L, `test_skill_inspect.py` 218L, `synergy/__init__.py` 1L, `synergy/mechanics.py` 335L, `synergy/rules_martial.py` 241L, `synergy/rules_caster.py` 289L, `synergy/graph.py` 339L, `tests/test_synergy_graph.py` 147L, `synergy/spirit_slots.py` 307L, `synergy/weapon_swap.py` 244L, `tests/test_spirit_and_swap.py` 212L). Verified: `compileall` exit 0, full-repo `anti_slop_lint` PASS (0 errors), 12 passed in 13.21s (0 failures, 0 skips), 27/27 ascendancies and 323/323 gem/support references validated live against PoB2 v0.26.0 (0 unverified).
- **Fresh Lead Handoff (post-CP2, 2 checkpoints / 4 workers complete):** Handing off CP3 (Tasks E -> F serial, 6-Mutation Proof, Full Regression Suite across all tests with 0 failures/0 skips, `anti_slop_lint`, `verify_changes.py`, `check_continuity.py`, Clean-Context Blind Evaluator, and final path-scoped commit including `plan.md`) to a Fresh Isolated Lead reading `plan.md` cold.
- **CP3 — Task E (`72d68d9`):** DONE — 9 files (`toolset_synergy.py` 102L, `toolset_assembly.py` 175L, `toolset_advice.py` 248L, `toolset_calc.py` 109L, `calc.lua` 385L, `server.py` 73L, `app.py` 137L, `knowledge/synergies.md` 74L, `tests/test_synergy_tools.py` 208L). Verified: `compileall` exit 0, `anti_slop_lint` PASS (0 errors), 24 passed in 71.67s (0 failed, 0 skipped).
- **CP3 — Task F (`9540067`):** DONE — 4 files (`toolset_generate.py` 337L, `synergy/build_package.py` 198L, `README.md` 240L, `tests/test_synergy_e2e.py` 201L). Verified: `compileall` exit 0, `anti_slop_lint` PASS (0 errors), 38 passed across 2 shards (35 in 607.51s + 3 in 267.26s; 0 failed, 0 skipped).
- **6-Mutation Verification Proof (Dedicated Worker `926a25e2`):** 6/6 verified sequentially with exact `edit_file` reversals (`git diff` empty afterward):
  1. AC1 `skill_inspect.lua:157` (`emptyBaseFlags = false`) -> `test_perforate_and_blindspots` FAIL (exit 1) -> reverse -> PASS (10.23s).
  2. AC2 `synergy/graph.py:97` (`return []`) -> `test_multi_ascendancy_synergies` FAIL (exit 1) -> reverse -> PASS (10.12s).
  3. AC3 `synergy/spirit_slots.py:112` (`if False:`) -> `test_curse_level18_and_minion_max` FAIL (exit 1) -> reverse -> PASS (9.30s).
  4. AC4 `synergy/weapon_swap.py:193` (`if failing_attrs and set_num == 1:`) -> `test_weapon_swap_attribute_brick` FAIL (exit 1) -> reverse -> PASS (9.67s).
  5. AC5a `gem_helpers.lua:198` (wipe secondary groups) -> `test_enabler_preservation_and_generate` FAIL (exit 1, `KeyError: 'Rending Dash'`) -> reverse -> PASS (81.25s).
  6. AC5b `synergy/build_package.py:161` (`if True:` early return) -> `test_enabler_preservation_and_generate` FAIL (exit 1, empty `applied`) -> reverse -> PASS (76.17s).
- **Full Independent Regression Suite (at `9540067`):** `246 passed, 0 failed, 0 skipped` across 4 disjoint shards covering 100% of 66 test files (`246 tests collected`): Shard 1 `46 passed` (1063.95s), Shard 2 `50 passed` (573.29s), Shard 3 `57 passed` (129.41s), Shard 4 `93 passed` (276.32s). Static checks: `compileall` exit 0, `anti_slop_lint` PASS (0 errors, empty `.rehab-baseline.json`), `verify_changes.py` 0 failures, `check_continuity.py` `{"controls": 40, "routes": 22, "skills": 2, "version": "1.0.0"}`.
- **Dynamic Amendment (`5572380`, Blind Evaluator Findings):** Independent clean-context Blind Evaluator (`13dbbe38`) passed AC2/AC3/AC4 and surfaced 4 genuine fixes, all resolved and committed in `5572380` (7 files: `combat.lua` 382L, `gem_helpers.lua` 211L, `synergy/build_package.py` 198L, `synergy/mechanics.py` 340L, `tests/test_synergy_tools.py` 215L, `tests/test_synergy_graph.py` 148L, `tests/test_synergy_e2e.py` 206L):
  1. `combat.lua`: added `report.enablerGroups` alongside `report.blindSpots` (closing AC1).
  2. `synergy/build_package.py`: passed `enemy_level=int(stage.get("level") or 82)` into `analyze_spirit_and_slots` so Act 1–6 campaign stages report `spiritAudit.ok = True` (while Endgame lv 90 >= 79 still enforces L18).
  3. `gem_helpers.lua`: replaced bare `"stance"` substring with exact stance phrases (eliminating false `stance_enabler` on `Elemental Penetration`, `Close Combat I`, `Crossbow Shot`, `Gas Grenade`).
  4. `synergy/mechanics.py`: stripped consumed trigger-only ailments (`freeze`/`electrocute`/`pin`) from `produces` on persistent non-attack/non-spell buffs (`Combat Frenzy` -> `produces: ["frenzy_charge"]`).
  5. Verified post-amendment: `68 passed` in 842.98s (0 failed, 0 skipped), `compileall` exit 0, `anti_slop_lint` PASS (0 errors), `verify_changes.py --base 152b7f0` (`36 changed paths, 0 failures`), `check_continuity.py` PASS.
- **Clean-Context Blind Evaluator Sign-Off (`13dbbe38`, live `doctor` + MCP `stdio` at `5572380`):** **AC1–AC6 ALL PASS** across real PoE2 builds (Duelist Knight `Perforate`+`Rending Dash`/`Pin`+`Combat Frenzy` L10 20q+`Berserk`+`Sandblast`/`Haemocrystals`, Mercenary Witchhunter `Gas Grenade`+`Explosive Shot` & `Weapon Master` 124 WS pts, Sorceress Stormweaver `Spark` `generate_build(..., include_synergies=True)` 6 applied enablers reloaded & `spiritAudit.ok == True` at Act 1–3, Monk Invoker `Ice Strike`+`Tempest Bell`+`Resonance`, Witch Lich `Essence Drain`+`Contagion`+`Dark Effigy`+L10 Curse/L1 Minion audit, Warrior Titan `Hammer of the Gods`+`Infernal Cry` zero `Deadeye` leak, Master at Arms 3-set, Tactician 0.5x Spirit, Shaman `Sacred Flow` +120 Spirit, Set 2 attribute-brick & Spirit-drop traps, `what_if` null-clear/revert + `build_new` rejection, and unlisted skill fallbacks).
