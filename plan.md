# PoE2 1.0 Full-Ascendancy Build Gauntlet & MCP Self-Improvement

## 1. Goal

As a Path of Exile 2 (1.0 / Conquerors of Wraeclast) builder and MCP maintainer, I want to systematically construct, video-research, audit, cold-grade (V1 -> V2 -> V3), and verify **1–2 distinct Level 1 -> Endgame consolidated multi-loadout builds for all 27 ascendancies in PoB2 v0.26.0**, while feeding every discovered PoB2 calculation gap, support trap, weapon/passive blind spot, and gameplay QoL lesson directly back into `src/pob2_mcp/` with regression tests and one-line mutation proofs.

### Immutable Baseline Snapshot
- Base commit: `152b7f0` on branch `feat/ascendancy-build-gauntlet`
- Pinned PoB2 engine: `vendor/PathOfBuilding-PoE2` at `v0.26.0` (tree version `1_0`, 10 classes, **27 ascendancies**, 586 active skills)
- Collected tests: `222` (`210 passed, 0 skips` verified on non-generator tests; full suite runs across disjoint shards)
- Linter baseline: `.rehab-baseline.json` empty (`fingerprints: []`, `line_caps: {}`), `anti_slop_lint: PASS (0 error(s))`, `verify_changes.py --audit-defects: 0 failures`, `check_continuity.py: PASS`
- Hard invariants: NEVER edit `vendor/PathOfBuilding-PoE2`, NEVER push to remote, NEVER modify personal desktop builds, NEVER weaken existing tests, NEVER expand `.rehab-baseline.json`, NEVER commit personal workstation paths (`HYG-001`), keep every `.py`/`.lua` file `<= 400` lines (`SLOP-002`).

### Master 27-Ascendancy Batch Roadmap (8 Batches)
| Batch | Classes | Ascendancies (Count) | Core 1.0 Mechanics & MCP Focus |
|---|---|---|---|
| **Batch 1** | Duelist, Shadow | Knight, Master at Arms, Assassin, Infiltrator (4) | Empty `baseFlags`, `is_final_strike` / `Ancestral Crescendo`, flask-drain traps (`Concoct II`/`Ambrosia II`), unparsed passives (`Champion of Theopolis`, `Spirit of Daresso`), Squire/Companion presence, Blood Loss/Haemocrystals, Swords/Dual Swords/Daggers/Traps, Active Parry, Deflection, `characterLevelAutoMode="true"` |
| **Batch 2** | Warrior | Titan, Warbringer, Smith of Kitava (3) | Slams/Aftershocks, Giant's Blood, Warcries/Armour Break, Totems, Armour-to-Elemental caveat, Normal Body Armour Smithing |
| **Batch 3** | Witch | Infernalist, Blood Mage, Lich, Abyssal Lich (4) | Minions/Sceptre Spirit, Infernal Hound, Life-cost Crit/Bleed spells, Chaos DoT/Curses, Power Charges, Offerings |
| **Batch 4** | Sorceress | Stormweaver, Chronomancer, Disciple of Varashta (3) | Infusions, Archmage/Mana, Cooldown Reset/Recoup, Djinn Command Skills (`minion.lua` vs `other.lua` gap) |
| **Batch 5** | Huntress | Amazon, Ritualist, Spirit Walker (3) | Accuracy-to-Crit Spear/Bow, Elemental Surge, Buckler Parry, 3-Ring/Amulet & Charm scaling, Primal Companions/Tamed Beast |
| **Batch 6** | Mercenary | Witchhunter, Gemling Legionnaire, Tactician (3) | Crossbow/Grenades, Sorcery Ward/Concentration gap, Attribute/Gem Quality stacking, Pin/Ballista Totems/Banners |
| **Batch 7** | Monk | Invoker, Acolyte of Chayula, Martial Artist (3) | Quarterstaff Crit/Meta Triggers, Spirit-from-ES/EV, Darkness/Chaos Ignite, Unarmed/Hollow Palm/Combo |
| **Batch 8** | Ranger, Druid | Deadeye, Pathfinder, Oracle, Shaman (4) | Projectiles/Tailwind/Mirage, Poison/Flask sustain, MoM/Harmony/Unlucky-Enemy/Totems, Talisman Shapeshift/Rage/Adaptation |

### Batch 1 Binary Acceptance Criteria (ACs)
- **AC1 (Engine Gap Detector):** `damage_audit` returns structured `engineGaps` dynamically derived from PoB2 v0.26.0 runtime data (inspected BEFORE `compare()` modifies config) covering: (a) empty `baseFlags` mismatch vs `skillTypes` (and affected supports like `Heavy Swing` / `Concentrated Area`), (b) `SkillType.PerformsFinalStrike` without `is_final_strike` (e.g., `Perforate` blocking `Ancestral Crescendo`), (c) unparsed/partial (`node.mods` with `mod.extra`) allocated passives & ascendancy notables (e.g., `Champion of Theopolis`, `Spirit of Daresso`), (d) unmapped gem quality or support stats (`Haemocrystals`, `Find Weakness`, skipping pure `*_display_*` stats), and (e) known PoB2 v0.26.0 defense/companion caveats (Armour-to-Elemental pre-res scaling, Deflection flat-base/max-hit cap, Squire/Companion presence split). Native PoB2 output numbers remain 100% faithful.
- **AC2 (Support Trap Guard & QoL Search):** Automatic support candidate generation (`POBMCP.supportCandidates` returning `candidates, excludedTraps` as two Lua values to preserve `test_skill_matrix.py:34`) excludes unmodeled consumable-cost & lockout trap supports (`Concoct I/II`, `Ambrosia I/II`, `Extraction`, `Rageforged I/II`, `Hourglass`) and empty-`baseFlags` broken supports (`Heavy Swing` / `Concentrated Area` ONLY when the active skill actually lacks `ModFlag.Melee`/`ModFlag.Area`), while preserving `Concentrated Area` on valid skills (`Earthquake`), allowing explicit user-requested supports with warnings, and surfacing QoL/clear support metadata (`Ancestral Crescendo`, `Ancestral Call`, `Multishot`, etc.) in `gems_supports` / `supportSearch`.
- **AC3 (PoE2 1.0 Weapon Profiles, Scaling & Passive Relevance):** `equipment.lua`, `passives.lua`, and `scaling.lua` (via shared `weapon_profiles.lua`) legally equip and score ALL 27 PoE2 1.0 `weaponRequirements` strings plus `minion` (`Sceptre`) and `trap` (`Trap` tool / `Dagger`) skills, including `One Hand Sword`, `Two Hand Sword`, `Dual Swords`, `Dagger`, `Dagger & Parrying Shield` (Buckler), `Armoured Shield`, `Any Shield`, `One Hand Mace, Two Hand Mace`, `Crossbow`, `Spear`, `Quarterstaff`, `Talisman` (allowing non-`/Four` Talisman base IDs), `Unarmed` (clearing Weapon 1/2), and `The Unborn Lich`, while preserving `Bow+Quiver` (Ranger), `Wand+Focus` (Sorceress), `passives.lua:24` budget cap, and all existing tests.
- **AC4 (Multi-Loadout `characterLevelAutoMode`, Weapon-Set Switch & Knowledge):** `set_character` supports `level_auto_mode: bool | None = None`; `util.lua:U.frame()` re-runs `OnFrame` once if `build.characterLevel` changed during `EstimatePlayerProgress()`; `loadouts.lua:loadout_select` recalculates before returning `loadout_list()` and supports optional `weaponSet` (`1` or `2`) switching; consolidated multi-loadout XML exports preserve `characterLevelAutoMode="true"` and accurately update `characterLevel` and `mainOutput` when switching loadouts. `combat.md` and `damage-comparison.md` document verified PoE2 1.0 PoB2 v0.26.0 gaps while preserving all `tests/test_guides.py` markers.
- **AC5 (Durable Scoreboard & Batch 1 Gauntlet Builds V1 -> V2 -> V3):** `docs/gauntlet/SCOREBOARD.md` and `docs/gauntlet/ledger.json` track all 27 ascendancies; Batch 1 delivers **8 consolidated Level 1 -> Endgame builds** (2 distinct archetypes each for **Knight**, **Master at Arms**, **Assassin**, **Infiltrator**) under `docs/gauntlet/builds/<class>/<ascendancy>/`:
  - Each build XML has `characterLevelAutoMode="true"` with exact quest-inclusive passive point counts matching `Build.lua:1040-1043` (`L1`=0, `L25`=32 [Act 2, 8 quest pts], `L45`=56 [Act 3, 12 quest pts], `L65`=88 [Act 6, 24 quest pts], `L75`=98, `L80`=103, `L90`=113) so PoB2 auto-scales each loadout to its exact target level!
  - **0 PoB2 warnings** on EVERY loadout AND EVERY populated weapon set (`weaponSet = 1` and `2`) when verified via native PoB2 v0.26.0 engine reload; Endgame loadouts reach `>= 75/75/75/75%` Fire/Cold/Lightning/Chaos resistance with genuine sustain and realistic budget.
  - Real video & web/community research recorded with concrete sources, skill/support reconsideration, cold 6-axis grades (0–10, no inflation), and explicit V1 -> V2 -> V3 before/after deltas.
- **AC6 (Zero Regressions & Rehab Gates):** All existing 222 tests + new Batch 1 tests pass with 0 skips; every CP1 defect fix has a valid `.rehab/defects/<slug>.json` native proof with distinct `root_cause`, exact changed `paths` (outside `.rehab/defects/`), verified 1-line mutation + reversal, and final LF-normalized `sha256`; `compileall`, `anti_slop_lint`, `verify_changes.py` (`--fix --audit-defects` on CP1, `--audit-defects` on CP2), and `check_continuity.py` all pass with unchanged empty `.rehab-baseline.json`.

## 2. Read First (Dependency & Exemplar Mapping)

Read these exact files before editing:
- `GEMINI.md:1-35` — canonical repo rules, verification commands, ownership, and handoff caps.
- `tools/rehab/DEFECTS.md:1-116` — mandatory append-only `.rehab/defects/<slug>.json` schema & SHA-256 native proof rules.
- `.agents/skills/planner/SKILL.md:1-76` — Lead zero-edit, file-disjoint ownership, mutation proof, and cold review protocol.
- `src/pob2_mcp/lua/api/util.lua:137-156` — `U.frame()` / `U.recalc()` (**397L — ONLY 3L headroom under 400L `SLOP-002` cap; keep CP1-D edit <= 2 lines!**).
- `src/pob2_mcp/lua/api/damage_audit.lua:1-121` — audit pipeline (`measure` `:51`, `compare` `:83`, `M.damage_audit` `:104`; call `gaps.inspect` BEFORE `pcall(compare, report)`!).
- `src/pob2_mcp/lua/api/gems.lua:77-174,230-289,324-368` — `compatible`, `priority`, `POBMCP.supportCandidates`, `starterFor`, `optimise`, `describe`, `M.gems_apply` (**370L — only 30L headroom; extract new logic to `support_guard.lua`!**).
- `src/pob2_mcp/lua/api/support_search.lua:1-38` — bounded 1-for-1 support exchange loop.
- `src/pob2_mcp/lua/api/equipment.lua:129-266` — `craft`, `profile` (`:145-160`), `choose` (`:167-192`), `validatePair` (`:205-222`), `M.equipment_apply` (`:224-266`).
- `src/pob2_mcp/lua/api/passives.lua:13-27,89-203` — `budget` (`:24` LOCKED by `tests/test_passives.py:38`), `profile`, `relevance` (`:126-137`), `candidates`, `bestPath` (`:172-202`).
- `src/pob2_mcp/lua/api/scaling.lua:1-74` — `priorities` (`:1-60`) skill-aware affix pair generator.
- `src/pob2_mcp/lua/api/build.lua:78-113,161-165` — `applyCharacter` (`levelAutoMode` at `:108-110`) and `M.build_set_character`.
- `src/pob2_mcp/lua/api/loadouts.lua:82-122` — `selectLoadout` and `M.loadout_select` (must `U.recalc()` before returning `M.loadout_list()` and support weapon-set toggle).
- `src/pob2_mcp/toolset_build.py:146-152` — `set_character` MCP endpoint.
- `src/pob2_mcp/knowledge/combat.md:1-75` and `src/pob2_mcp/knowledge/damage-comparison.md:1-61` — knowledge guides (`tests/test_guides.py` enforces required header & anchor strings!).
- Read-only PoB2 v0.26.0 truth references (NEVER edit):
  - `vendor/PathOfBuilding-PoE2/src/Modules/Build.lua:84-103,1025-1065,1396-1409,2585` (`EstimatePlayerProgress`, quest points = 24, `RefreshStatList` ordering)
  - `vendor/PathOfBuilding-PoE2/src/Data/QuestRewards.lua` (24 total quest points: Act 1=4, Act 2=8, Act 3=12, Act 4=16, Act 5=22, Act 6=24)
  - `vendor/PathOfBuilding-PoE2/src/Classes/PassiveTree.lua:482-541` (`node.mods` & `mod.extra` unparsed line handling)
  - `vendor/PathOfBuilding-PoE2/src/Modules/CalcActiveSkill.lua:179-192,603-676` (empty `baseFlags` root cause)
  - `vendor/PathOfBuilding-PoE2/src/Modules/CalcDefence.lua:428,1564-1570,2561,2619,3697` (Armour-to-Ele & Deflection bugs)
  - `vendor/PathOfBuilding-PoE2/src/Modules/CalcPerform.lua:1631-1632,3676` (Companion presence & Squire life)
  - `vendor/PathOfBuilding-PoE2/src/Data/Bases/talisman.lua` & `traptool.lua` & `shield.lua` (Talisman IDs lack `/Four`; Trap tool bases; Buckler vs Armoured Shield tags)
  - `vendor/PathOfBuilding-PoE2/src/Data/Skills/act_str.lua:26054-26385` (`PerforatePlayer`), `sup_str.lua:1818-1905,4358-4535,6162-6228` (`Concoct`, `Haemocrystals`, `Heavy Swing`, `Rageforged`), `sup_int.lua:442-560,2029-2065,2638-2665,4675-4705,5607-5640` (`Ambrosia`, `Find Weakness`, `Concentrated Area`, `Ancestral Crescendo`, `Extraction`, `Hourglass`)

### Golden Exemplars (Copy Idioms Exactly)
- Lua handler module: `src/pob2_mcp/lua/api/loadouts.lua:1-122` (122L, single `WHY:` comment, strict `U.fail`, transactional `U.mutate`, zero narration comments).
- Lua sub-module: `src/pob2_mcp/lua/api/support_search.lua:1-38` (38L, loaded via `dofile(POBMCP_API_DIR .. "/...")`).
- Pytest engine test: `tests/test_support_search.py:1-30` (uses `engine` fixture, `@pytest.mark.engine`, XML reload check, `pytest.raises(PobError)`).
- Defect evidence record: `.rehab/defects/campaign-spirit.json:1-20` (exact 8 keys, native proof with exact 6 keys + normalized LF `sha256`).

## 3. Tasks (File-Disjoint Ownership & Bounded Checkpoints)

All relative paths are from repo root. Workers MUST NEVER edit outside their owned paths, MUST NEVER touch `protected_paths` or existing tests, MUST NEVER write Git commits, MUST NEVER set `REHAB_ROLE=lead`, and MUST keep every code file `<= 400` lines with zero narration comments (`SLOP-001`, `SLOP-002`, `SLOP-003`, `HYG-001`).

### Session 1 — Checkpoint 1 (CP1: Parallel MCP Self-Improvement Wave, 4 Disjoint Workers)
All 4 tasks have **100% disjoint file ownership** and run simultaneously (4 worker dispatches -> verify -> commit CP1 -> mandatory Lead handoff before Session 2!):

- **Task CP1-A (PoB2 v0.26.0 Engine Gap Detector)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/lua/api/gaps.lua` (new, <= 220L)
     - `src/pob2_mcp/lua/api/damage_audit.lua` (wire `gaps.inspect(build, U.env())` BEFORE `pcall(compare, report)`, keep <= 145L)
     - `tests/test_engine_gaps.py` (new)
     - `.rehab/defects/pob2-engine-gaps.json` (new)
  2. **Change:** Implement `gaps.inspect(build, env)` inspecting live computed `env.player.mainSkill` (`skillFlags`, `skillModFlags`, `effectList`), `build.spec.allocNodes`, and `env.player.output` (distinct from `support_guard.lua`'s static gem inspection to avoid `SLOP-003` duplication) returning structured `engineGaps` (`{ code, severity, subject, summary, detail }`):
     - `empty_base_flags`: live `mainSkill.activeEffect.statSet.baseFlags` is empty while `grantedEffect.skillTypes` declares `Melee`/`Area`/`Projectile`/`Spell`/`Trap`/`Totem`/`Channelling`; inspects attached `effectList` supports whose `ModFlag` is missing from `mainSkill.skillModFlags` (e.g., `Heavy Swing` -> missing `ModFlag.Melee`, `Concentrated Area` -> missing `ModFlag.Area`).
     - `missing_final_strike`: `mainSkill` has `SkillType.PerformsFinalStrike` while none of `grantedEffect.statSets` sets `is_final_strike` (e.g., `Perforate` leaving `Ancestral Crescendo` at 0% Empowered/Ancestrally Boosted uptime).
     - `unparsed_passive`: iterates `build.spec.allocNodes`, checking PoB2's native `node.mods` (`mod.extra` per `PassiveTree.lua:518,524`, avoiding false positives on 2-line combined mods or reminder text) to flag unmodeled notables (`Champion of Theopolis`, `Spirit of Daresso`, `Lead the Crusade`, `Target: Cadigan's Forge`, etc.).
     - `unmapped_skill_stat`: inspects `mainSkill` `qualityStats` (when quality > 0) and attached support `constantStats`/`stats` (skipping pure display stats `*_display_*`) for stats absent from `SkillStatMap` and inline `statMap` (e.g., `Haemocrystals`, `Find Weakness`).
     - `defence_or_companion_caveat`: flags when `ArmourAppliesToElementalDamageTaken` is active (pre-res scaling bug in PoB2 v0.26.0), `DeflectionRating > 0` (flat base & max-hit cap caveat), or Companion/Squire (`HaveCompanion` without `multiplierNearbyAlly` or zero companion life).
     Attach `report.engineGaps = gaps.inspect(build, U.env())` in `damage_audit.lua` BEFORE `pcall(compare, report)`.
  3. **Exemplar:** `src/pob2_mcp/lua/api/loadouts.lua:1-122`, `tests/test_damage_audit.py:70-107`, `.rehab/defects/campaign-spirit.json:1-20`.
  4. **Pitfalls:** Do NOT mutate `build` or `env` during inspection. Preserve `test_damage_audit.py::test_native_damage` and `test_restore_on_error`. Compute `proof.sha256` after final test bytes (LF-normalized).
  5. **Proof command:** `python -m pytest -q tests/test_engine_gaps.py tests/test_damage_audit.py`
  6. **Concurrency:** Parallel group CP1.

- **Task CP1-B (Support Trap Guard & QoL-Aware Support Search)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/lua/api/support_guard.lua` (new, <= 180L)
     - `src/pob2_mcp/lua/api/gems.lua` (wire `support_guard`; currently 370L — keep total `<= 390L`!)
     - `src/pob2_mcp/lua/api/support_search.lua` (surface `excludedTraps` / `qolSupports`, keep <= 65L)
     - `tests/test_support_guard.py` (new)
     - `.rehab/defects/support-trap-guard.json` (new)
  2. **Change:** Implement `support_guard.lua` inspecting static `gem.grantedEffect` (`statSets[1]`, `levels[1]`, `addSkillTypes`, `baseMods`, `statMap`, `constantStats`):
     - `trapReason(active, support)` returns non-nil reason string for:
       - Unmodeled Life/Mana Flask charge drain: `constantStats` key matching `consume_%_of_maximum_life_flask_charges_on_skill_use` (`Concoct I/II`) or `consume_%_of_maximum_mana_flask_charges_on_skill_use` (`Ambrosia I/II`).
       - Unmodeled Life sacrifice: `constantStats` key `sacrifice_%_life_on_skill_use` (`Extraction`).
       - Unmodeled Rage consumption: `addSkillTypes[SkillType.ConsumesRage]` or `constantStats` key `support_rageforged_consumes_X_rage_to_enrage_skill_use` (`Rageforged I/II`).
       - Heavy cooldown lockout: `levels[1].cooldown >= 5` or `constantStats` key `support_hourglass_display_cooldown_time_ms` (`Hourglass`).
       - Empty-`baseFlags` ModFlag mismatch: when `active.grantedEffect.statSets[1].baseFlags` is empty (`not next(baseFlags)`) and `support` damage modifiers require `ModFlag.Melee` / `ModFlag.Area` / `ModFlag.Projectile` / `ModFlag.Spell` (`Heavy Swing` / `Concentrated Area` on `Perforate`, while NOT flagging `Concentrated Area` on `Earthquake` whose `baseFlags.area` is true!).
     - `qolTag(support)`: identifies clear/QoL supports (additional strike targets / ancestral boost, extra projectiles/fork/chain/pierce, AoE coverage, shockwave/splash) and attaches optional `qol` / `trap` metadata in `gems_supports`.
     - In `POBMCP.supportCandidates()` (`gems.lua:104-126`), filter out trapped supports and return `candidates, excludedTraps` as **two Lua return values** (preserving `local choices = POBMCP.supportCandidates(...)` in `tests/test_skill_matrix.py:34`!). Keep explicit user-requested `args.supports` legal with a warning in `gems_apply`. Record `supportSearch.excludedTraps` in `support_search.lua`.
  3. **Exemplar:** `src/pob2_mcp/lua/api/support_search.lua:1-38`, `tests/test_support_search.py:1-30`.
  4. **Pitfalls:** `gems.lua` MUST remain `<= 400L`. Must preserve `tests/test_support_search.py::test_exchange` (`Earthquake` + `Concentrated Area`) and `tests/test_skill_matrix.py::test_catalog`.
  5. **Proof command:** `python -m pytest -q tests/test_support_guard.py tests/test_support_search.py tests/test_optional_supports.py`
  6. **Concurrency:** Parallel group CP1.

- **Task CP1-C (PoE2 1.0 Weapon Profiles, Archetype Gear, Scaling & Passive Relevance)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/lua/api/weapon_profiles.lua` (new, <= 190L)
     - `src/pob2_mcp/lua/api/equipment.lua` (delegate `profile()`, allow Talisman IDs in `choose()`, weapon affixes on dual-wield Weapon 2, Sceptre minion/Spirit affixes, Buckler vs Armoured Shield filter, clear Weapon 1/2 for `Unarmed`; keep <= 325L)
     - `src/pob2_mcp/lua/api/passives.lua` (expand `relevance()` keywords for 1.0 archetypes; keep `budget()` `:24` untouched and non-melee candidate budget conservative; keep <= 290L)
     - `src/pob2_mcp/lua/api/scaling.lua` (add `skillTypes` fallback when `baseFlags` is empty + Bleed/Ailment/Physical-Attack/Accuracy/Crit scaling groups; keep <= 115L)
     - `tests/test_weapon_profiles.py` (new)
     - `.rehab/defects/weapon-profiles-1-0.json` (new)
  2. **Change:**
     - Create `weapon_profiles.lua` resolving ALL 27 PoB2 v0.26.0 `weaponRequirements` strings (preferring tiered non-hidden gem entries in `data.gems`, e.g., `Skeletal Sniper`):
       - `Dual Swords` / `Dual Swords, Two Hand Sword` -> `main="One Hand Sword"`, `off="One Hand Sword"`, `attr="Dexterity"`
       - `Dagger & Parrying Shield, Dual Daggers` -> `main="Dagger"`, `off="Shield"`, `offTag="buckler"`, `attr="Dexterity"`
       - `Dagger` -> `main="Dagger"`, `off="Dagger"`, `attr="Dexterity"`
       - `One Hand Sword` / `One Hand Sword, Two Hand Sword` -> `main="One Hand Sword"`, `off="Shield"`, `attr="Strength"` (or `"Dexterity"` for Shadow/Ranger/Huntress)
       - `One Hand Mace` / `One Hand Mace, Two Hand Mace` -> `main="One Hand Mace"`, `off="Shield"`, `attr="Strength"`
       - `Armoured Shield` -> `main="One Hand Mace"`, `off="Shield"`, `offNotTag="buckler"`, `attr="Strength"`
       - `Any Shield` -> `main="One Hand Mace"`, `off="Shield"`, `attr="Strength"`
       - `Two Hand Sword`, `Two Hand Mace`, `Quarterstaff`, `Crossbow`, `Talisman` -> exact two-handed `main`, `off=nil`
       - `Spear` / `Spear, Bow` / `Spear, Bow, Crossbow` -> `main="Spear"`, `off="Shield"`, `offTag="buckler"`, `attr="Dexterity"`
       - `Unarmed` -> `main=nil`, `off=nil`, `unarmed=true` (clears Weapon 1/2!)
       - `Any Martial Weapon*` / `Any Melee Martial Weapon*` / `Any non-Talisman*` -> class-aware default (Duelist -> `One Hand Sword`+`Shield`, Shadow -> `Dagger`+`Shield`, Huntress -> `Spear`+`Shield`, Ranger -> `Bow`+`Quiver`, Monk -> `Quarterstaff`, Warrior -> `One Hand Mace`+`Shield`, Mercenary -> `Crossbow`, Druid -> `Talisman`, default -> `One Hand Mace`+`Shield`)
       - `The Unborn Lich` -> `main="Staff"`, `off=nil`, `attr="Intelligence"`
       - Minion skills (`gem.tags.minion`, nil `weaponRequirements`) -> `main="Sceptre"`, `off="Focus"`, `attr="Intelligence"` (grants +100 base Spirit!)
       - Trap skills (`gem.tags.trap`, nil `weaponRequirements`) -> `main="Trap"`, `off=nil`, `attr="Intelligence"` (two-handed `Trap` tool from `Data/Bases/traptool.lua`)
       - Exact preservation for `Bow->Quiver`, `Wand->Focus` (non-minion spells).
     - Update `equipment.lua`: allow `base.type == "Talisman"` alongside `base.id:find("/Four")`; support `offTag`/`offNotTag` filter in `choose()`; use weapon affix groups for Weapon 2 when dual-wielding and Sceptre/Minion/Spirit affix groups for `Sceptre`; clear Weapon 1/2 slots when `unarmed=true`.
     - Update `passives.lua:relevance()` with PoE2 1.0 keywords (`physical`, `bleed`, `poison`, `ignite`, `ailment`, `area`, `sword`, `axe`, `dagger`, `spear`, `crossbow`, `quarterstaff`, `unarmed`, `trap`, `totem`, `banner`, `warcry`, `companion`, `ally`, `presence`, `block`, `deflection`, `recoup`, `rage`, `critical`, `stance`, `spirit`) WITHOUT changing `passives.lua:24` or starting-node behavior (`tests/test_passives.py:59-79`).
     - Update `scaling.lua:priorities()` with `skillTypes` fallback when `flags` is empty + Bleed/Ailment/Accuracy/Crit scaling groups.
  3. **Exemplar:** `src/pob2_mcp/lua/api/scaling.lua:1-74`, `tests/test_equipment.py:56-80`, `tests/test_scaling.py`.
  4. **Pitfalls:** Preserve `test_equipment.py::test_automatic_gear`, `test_passives.py` (`:38` cap + `:59-79` starting nodes `56651`/`4739`), `test_ascendancy_scaling.py`, `test_melee_progression.py` (Titan Rolling Slam DPS > `1524.51`), and `test_optimizer_stdio.py::test_reload`.
  5. **Proof command:** `python -m pytest -q tests/test_weapon_profiles.py tests/test_equipment.py tests/test_scaling.py tests/test_passives.py tests/test_ascendancy_scaling.py`
  6. **Concurrency:** Parallel group CP1.

- **Task CP1-D (`characterLevelAutoMode` Sync, Weapon-Set Switch & PoE2 1.0 Knowledge Guides)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/toolset_build.py` (add `level_auto_mode: bool | None = None` to `set_character` `:147-151`)
     - `src/pob2_mcp/lua/api/build.lua` (verify `applyCharacter` `:102-110` triggers `U.recalc()` cleanly when `levelAutoMode` is set)
     - `src/pob2_mcp/lua/api/util.lua` (**397L — add AT MOST 2 lines!** In `U.frame()` `:137-150`, re-run `OnFrame` once if `build.characterLevel` changed during `EstimatePlayerProgress()` so `mainOutput` and `U.warnings()` reflect the auto-scaled level!)
     - `src/pob2_mcp/lua/api/loadouts.lua` (in `loadout_select` `:110-120`, run `U.recalc()` before returning `M.loadout_list()` so `sharedLevel` is fresh; support optional `weaponSet` (`1` or `2`) switching on `loadout_select` or add `M.loadout_weapon_set` if needed, calling `itemsTab:PopulateSlots(); U.recalc()`)
     - `src/pob2_mcp/knowledge/combat.md` (document PoE2 1.0 empty-`baseFlags`, `is_final_strike`, flask/life-drain trap supports, Armour-to-Ele/Deflection/Companion caveats — preserve ALL `tests/test_guides.py` required header & keywords!)
     - `src/pob2_mcp/knowledge/damage-comparison.md` (document `damage_audit.engineGaps`)
     - `tests/test_level_auto_mode.py` (new)
     - `.rehab/defects/level-auto-mode.json` (new)
  2. **Change:** Fix stale `characterLevelAutoMode` recalculation (`util.lua`, `loadouts.lua`), expose `level_auto_mode` in `set_character` (`toolset_build.py`, `build.lua`), support weapon-set toggling (`loadouts.lua`), and update knowledge guides.
  3. **Exemplar:** `src/pob2_mcp/lua/api/loadouts.lua:82-122`, `tests/test_loadouts.py`.
  4. **Pitfalls:** `util.lua` MUST stay `<= 400L` (currently 397L!). Setting `level` explicitly without `levelAutoMode=true` must continue setting `characterLevelAutoMode = false`. Preserve `tests/test_guides.py` anchors in `combat.md` (`# How to compare damage and skill feel`, `v0.26.0`, `](https://`, `Projectile`, `Beam`, `Earthquake`, `Gas Grenade`, `Essence Drain`, `Skeletal Arsonist`).
  5. **Proof command:** `python -m pytest -q tests/test_level_auto_mode.py tests/test_loadouts.py tests/test_engine_build.py tests/test_guides.py`
  6. **Concurrency:** Parallel group CP1.

---

### Session 2 — Checkpoint 2 (CP2: Fresh Isolated Lead After CP1 Handoff; 7 Dispatches Including Blind Evaluator)
Runs in a **fresh isolated Lead session** after CP1 is committed (respecting the `<= 8` dispatches / `<= 2` checkpoints cap!):

- **Task CP2-A (Master Gauntlet Scoreboard, Ledger Schema & Verification Harness — Serial #1)**
  1. **Owned files (EXCLUSIVE):**
     - `docs/gauntlet/SCOREBOARD.md` (new — durable tracker for all 27 ascendancies across Batches 1–8)
     - `docs/gauntlet/ledger.json` (new — machine-readable scoreboard schema initialized with all 27 ascendancies)
     - `tests/test_gauntlet_builds.py` (new)
  2. **Change:** Create the durable tracker and automated verification harness that:
     - Validates `docs/gauntlet/ledger.json` schema (27 ascendancies, valid 0–10 6-axis grades, V1/V2/V3 records).
     - Runs a self-test on an inline synthetic clean vs warning-injected multi-loadout XML fixture (proving the verifier non-vacuously even before CP2-B..E write XMLs!).
     - Loads EVERY `.xml` under `docs/gauntlet/builds/` (and asserts every `completed` build in `ledger.json` exists on disk), verifies `characterLevelAutoMode == True`, iterates EVERY loadout via `loadout_list` + `loadout_select`, verifies `len(warnings) == 0` on EVERY loadout AND EVERY populated weapon set (`weaponSet = 1` and `2`), verifies `damage_audit` runs cleanly with `engineGaps` logged, and verifies Endgame loadouts satisfy `FireResist/ColdResist/LightningResist/ChaosResist >= 75`, `SpiritUnreserved >= 0`, and attribute legality.
  3. **Proof command:** `python -m pytest -q tests/test_gauntlet_builds.py`
  4. **Concurrency:** Serial before CP2-B..E (Dispatch 1 of Session 2).

- **Tasks CP2-B, CP2-C, CP2-D, CP2-E (4 Parallel Disjoint Batch 1 Build Workers — Dispatches 2–5 of Session 2)**
  Each worker owns ONLY its ascendancy directory under `docs/gauntlet/builds/<class>/<ascendancy>/` (ZERO shared files!). Each worker:
  - Performs **real YouTube / web / community research** (YouTube showcases/guides, PoE2DB, poe.ninja, Maxroll, Mobalytics) on actual PoE2 1.0 skill performance, clear feel, targeting, survival, and bossing.
  - Selects **2 genuinely distinct, viable archetypes** (reconsidering skill/support/weapon-swap/unique/tree choices based on real footage & community data).
  - Builds each as a single consolidated PoB2 multi-loadout XML (`characterLevelAutoMode="true"`, quest-inclusive passive counts: `L1 Act 1`=0, `L25 Act 2`=32, `L45 Act 4`=56, `L65 Act 6`=88, `L75 Early Maps`=98, `L80 Mid Maps`=103, `L90 Endgame`=113) with **0 warnings on every loadout & populated weapon set**, legal validated items, realistic budgets, capped 75/75/75/75% Endgame resists, and genuine resource sustain.
  - Runs **V1 -> V2 -> V3** iterative improvement passes with cold 6-axis grades (Leveling Curve, Map Clear/QoL, Sustained Boss DPS & Uptime Realism, Survivability & Recovery, Budget Progression & Item Realism, PoB2 Mechanical Accuracy) and writes `<archetype>.xml` (V3 final) + `<archetype>_report.md` (video research links, V1->V2->V3 concrete deltas, PoB2 0.26.0 gaps via `damage_audit.engineGaps`, and cold grades).
  - **CP2-B (Duelist — Knight):** owns `docs/gauntlet/builds/duelist/knight/*` (2 distinct builds: e.g., Sword `Perforate` / `Ancestral Crescendo` Squire & Banners + `Wave of Justice` / `Liberator's Chariot` Block & Armour-to-Ele — finalized via video research).
  - **CP2-C (Duelist — Master at Arms):** owns `docs/gauntlet/builds/duelist/master_at_arms/*` (2 distinct builds: e.g., `Bloodied Blade` / `Rending Dash` Bleed & Blood Loss Ready Stance + Elemental Warband Dual Swords / 2H Sword Weapon Swap — finalized via video research).
  - **CP2-D (Shadow — Assassin):** owns `docs/gauntlet/builds/shadow/assassin/*` (2 distinct builds: e.g., Dagger Crit/Ambush `Blade of Night` / `Shadow Assault` + Poison/Darkness `Viper Strike` / `Cobra Lash` with Deflection & Dagger Parry — finalized via video research).
  - **CP2-E (Shadow — Infiltrator):** owns `docs/gauntlet/builds/shadow/infiltrator/*` (2 distinct builds: e.g., Trap/Detonator `Fire Trap` / `Cluster Trap` Runic Ward + Impale `Whirling Blades` / `Shrapnel Trap` — finalized via video research).

- **Task CP2-F (Ledger Aggregation & Verification — Serial #6 of Session 2)**
  1. **Owned files (EXCLUSIVE):**
     - `docs/gauntlet/SCOREBOARD.md`
     - `docs/gauntlet/ledger.json`
  2. **Change:** Aggregate all 8 Batch 1 verified builds from `docs/gauntlet/builds/*/*/*_report.md` and `.xml` into `SCOREBOARD.md` and `ledger.json` (recording V1/V2/V3 6-axis grades, DPS, EHP, resists, video research links, `engineGaps`, and CP1 commit SHA).
  3. **Proof command:** `python -m pytest -q tests/test_gauntlet_builds.py`
  4. **Concurrency:** Serial after CP2-B..E return (Dispatch 6 of Session 2).
  *(Note: If CP2-B..E uncover an additional MCP defect requiring code fixes, record a Dynamic Amendment in `plan.md` and either run CP2-G as Dispatch 7 — handing Blind Evaluation to a fresh session if >8 dispatches — or run Blind Evaluation as Dispatch 7 when no CP2-G is needed!)*

## 4. Checkpoints

Execute **one checkpoint per isolated Lead session** in PowerShell (run commands separately, NEVER chained with `&&`):

Environment bootstrap in isolated worktree PowerShell:
```powershell
$root = Split-Path (git rev-parse --path-format=absolute --git-common-dir) -Parent
$env:PATH = "$root\.venv\Scripts;$env:PATH"
$env:PYTHONPATH = "$PWD\src"
$env:POB_PATH = "$PWD\vendor\PathOfBuilding-PoE2"
$env:POB2_MCP_HOME = Join-Path $env:TEMP ("pob2-gauntlet-" + [guid]::NewGuid().ToString().Substring(0,8))
$env:POB_BUILDS_DIR = "$env:POB2_MCP_HOME\builds"
$env:APPDATA = "$env:POB2_MCP_HOME-appdata"
python -c "import pob2_mcp; print(pob2_mcp.__file__)"
```

- **Session 1 — CP1 (MCP Self-Improvement: CP1-A, CP1-B, CP1-C, CP1-D — 4 dispatches):**
  1. Dispatch CP1-A..D in parallel with strict file-ownership briefs.
  2. Audit `git status --porcelain`, `git diff --name-only`, actual file diffs, line counts (`<= 400L`), zero narration comments, and mutation proof logs (plus LF-normalized `sha256` & distinct `root_cause` in all 4 `.rehab/defects/*.json`).
  3. Run verification commands separately:
     - `python -m compileall -q src`
     - `python -m pytest -q` (disjoint parallel shards permitted; report any skips — target 0 skips)
     - `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`
     - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`
     - `python -IB tools/rehab/verify_changes.py --fix --audit-defects`
     - `python -IB tools/rehab/check_continuity.py`
  4. Commit CP1 via path-scoped `git add -- <explicit-CP1-files>`, log SHA + evidence in `plan.md`, and hand off cleanly to Session 2 fresh isolated Lead.
- **Session 2 — CP2 (Batch 1 Gauntlet Ledger & 8 Builds: CP2-A, CP2-B..E, CP2-F + Blind Evaluator — 7 dispatches):**
  1. Run CP2-A -> parallel CP2-B..E -> CP2-F -> Clean-Context Blind Evaluator (Dispatch 7).
  2. Run verification commands separately:
     - `python -m compileall -q src`
     - `python -m pytest -q tests/test_gauntlet_builds.py` (plus targeted regression check / full suite if any code changed)
     - `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`
     - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`
     - `python -IB tools/rehab/verify_changes.py --audit-defects` *(add `--fix` ONLY if optional CP2-G added a defect record)*
     - `python -IB tools/rehab/check_continuity.py`
  3. Commit CP2 via path-scoped `git add -- <explicit-CP2-files>`, log SHA + scoreboard summary in `plan.md`, and hand off cleanly to Batch 2 (Warrior: Titan, Warbringer, Smith of Kitava).

## 5. How It Runs (Fresh Lead Orchestration Contract)

- Read `plan.md` in full before acting; confirm dedicated working branch (`feat/ascendancy-build-gauntlet`, never `main`/`master`/`develop`/`release/*`) and clean tree.
- **Zero Product Edits by Lead & Protected-Path Unlock Rule:** Lead writes **NO** product, test, linter, or skill code. Lead ONLY updates `plan.md`, runs verification/git inspection commands, and creates commits. Because `.rehab-lint.json`, `.rehab-baseline.json`, `.claude/settings.json`, `.gemini/settings.json`, `.pre-commit-config.yaml`, `tools/rehab`, locked tests/specs, and canonical `AGENTS.md`/`GEMINI.md` are locked in `protected_paths` against workers — and Claude Code `PreToolUse` hooks inherit session startup env rather than in-session `export` — perform Lead-only protected-path actions (`AGENTS.md`/`GEMINI.md` exemplar updates, commit-time `--ratchet-baseline`, or reverting rogue protected-file diffs) in a **separate Lead/human terminal outside Claude Code's worker hook** (never launch a worker-spawning session with `REHAB_ROLE=lead`). Workers MUST NEVER set `REHAB_ROLE=lead`.
- At each checkpoint, dispatch parallel tasks simultaneously with strict briefs naming: scope, **owned files and ONLY those**, exemplar `file:line`, zero-slop comment rule, active Engine Non-Destruction rules, proof command, report format, and **explicit ban on setting `REHAB_ROLE=lead`, writing to Git (read-only inspection is allowed), editing `plan.md`, touching `protected_paths`, or weakening existing tests**.
- **Primary Cross-Harness Read-Write Guard:** After EVERY worker returns, Lead runs `git status --porcelain` and `git diff --name-only`. Immediately reject/revert (with `REHAB_ROLE=lead` when reverting a protected path) any edit outside the worker's owned files or inside protected paths (`.rehab-lint.json`, `.rehab-baseline.json`, `.claude/settings.json`, `.gemini/settings.json`, `.pre-commit-config.yaml`, `tools/rehab`, locked tests, specs, canonical `AGENTS.md`/`GEMINI.md`).
- **Sole Committer (Path-Scoped Only) & Explicit Baseline Ratchet:** After all checkpoint tests and read-only full-repo lint checks pass, run `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json --ratchet-baseline` **ONLY at checkpoint commit time** (NEVER inside worker hooks!) to shrink `.rehab-baseline.json` strictly downward, then commit ONLY via `git add -- <explicit-owned-files>` — NEVER `git add -A` or `git add .`.
- **Dynamic Amendment:** If anything unplanned surfaces, record it in `plan.md` BEFORE dispatching a worker.
- **Concrete Handoff Cap:** Stop and hand off to a fresh Lead session when harness context reaches **~50% OR after at most 2 checkpoints / 8 worker dispatches (whichever comes first)**. Write exact next checkpoint and state into `plan.md` before stopping.

## 6. The Proof (Zero-Trust + One-Line Mutation Testing + Blind E2E)

Every AC maps to automated tests AND an exact 1-line deliberate mutation that must fail the test, followed by exact byte reversal (never `git reset`) and green re-run:

| AC | Test File & Case | Exact 1-Line Deliberate Mutation | Expected Failure on Mutation |
|---|---|---|---|
| **AC1** | `tests/test_engine_gaps.py::test_perforate_and_unparsed_passives` | In `gaps.lua`, bypass empty-`baseFlags` insert (`if false then`). | Assertion for `empty_base_flags` on `Perforate` + `Heavy Swing` fails. |
| **AC1** | `tests/test_engine_gaps.py::test_unparsed_ascendancy_and_defence_caveats` | In `gaps.lua`, bypass `unparsed_passive` check (`if false then`). | Assertion for `Champion of Theopolis` / `Spirit of Daresso` unparsed passive gap fails. |
| **AC2** | `tests/test_support_guard.py::test_excludes_flask_and_broken_flag_traps` | In `support_guard.lua`, change `trapReason` body to `return nil`. | `Concoct II` / `Ambrosia II` / `Extraction` / `Rageforged` / `Hourglass` / broken `Heavy Swing` on `Perforate` re-enter `POBMCP.supportCandidates` and fail exclusion assertion. |
| **AC3** | `tests/test_weapon_profiles.py::test_1_0_weapon_profiles` | In `weapon_profiles.lua`, bypass `Dual Swords`/`Sceptre`/`Talisman` branch so it falls back to `"One Hand Mace"`/`"Wand"`. | Slot/type assertion for `Dual Swords`, `Talisman`, `Unarmed`, or Minion `Sceptre` fails. |
| **AC4** | `tests/test_level_auto_mode.py::test_level_auto_mode_persists_and_scales` | In `util.lua`, remove the auto-level second `OnFrame` check (or in `toolset_build.py`, drop `levelAutoMode=level_auto_mode`). | Reloaded XML has stale `characterLevel` or `characterLevelAutoMode="false"` and fails assertion. |
| **AC5** | `tests/test_gauntlet_builds.py::test_validator_rejects_warnings_and_low_resists` | In `tests/test_gauntlet_builds.py` synthetic helper, disable the `len(warnings) == 0` check (`if False:`). | Synthetic warning-injected XML test fails to raise expected validation failure. |

### Independent Clean-Context Blind Evaluator (Session 2, Dispatch 7)
After CP2-F passes, invoke a clean-context Blind Evaluator (no worker reasoning traces) that:
1. Loads the worktree `pob2_mcp` package in a fresh `PobEngine` pointed at `vendor/PathOfBuilding-PoE2` (`v0.26.0`).
2. Verifies `damage_audit` on `Perforate` + `Heavy Swing` + `Ancestral Crescendo` + `Champion of Theopolis` reports `engineGaps` accurately while keeping native PoB2 numbers unaltered.
3. Loads ALL 8 Batch 1 XML builds from `docs/gauntlet/builds/`, switches across every loadout (`L1` -> `L90`) and populated weapon set (`1` & `2`), independently confirms `0 warnings`, `characterLevelAutoMode="true"`, capped `>= 75/75/75/75%` endgame resistances, realistic sustain, and independently cold-grades a sample build to audit for grade inflation.
4. Confirms `vendor/PathOfBuilding-PoE2` is clean (`git -C vendor/PathOfBuilding-PoE2 status --porcelain` empty) and `.rehab-baseline.json` is unchanged.

## 7. Cold Review & Hand Over

### Independent Cold Review Findings & Resolutions (Binding)
Cold read-only review verified `plan.md` across all 5 planner checks and returned **8 Blocking** + **6 Advisory** findings, ALL resolved directly in Sections 1–6 above:
1. **[B1 Resolved]** `EstimatePlayerProgress()` runs after `calcsTab:BuildOutput()` in PoB2 `Build.lua:1396-1409` without setting `buildFlag`, and `loadouts.lua:loadout_select` returned `loadout_list()` before `U.recalc()`. Added `util.lua` (<= 2 lines added to stay <= 400L) and `loadouts.lua` to CP1-D exclusive ownership.
2. **[B2 Resolved]** PoE2 1.0 grants 24 quest passive points (`QuestRewards.lua`: Act 1=4, Act 2=8, Act 3=12, Act 4=16, Act 5=22, Act 6=24). Documented exact quest-inclusive point counts per loadout XML (`L1`=0, `L25`=32, `L45`=56, `L65`=88, `L75`=98, `L80`=103, `L90`=113) for AC5 and locked `passives.lua:24` so `tests/test_passives.py:38` stays intact.
3. **[B3 Resolved]** Added weapon-set switching support (`1` vs `2` with `PopulateSlots(); U.recalc()`) in CP1-D `loadouts.lua` and mandated per-weapon-set warning checks in CP2-A `tests/test_gauntlet_builds.py`.
4. **[B4 Resolved]** Fixed nonexistent `tests/test_build.py` to `tests/test_engine_build.py` in CP1-D proof command.
5. **[B5 Resolved]** Scoped `verify_changes.py --fix --audit-defects` to CP1 (and optional CP2-G), and `--audit-defects` (without `--fix`) to CP2 when no new defect records are added.
6. **[B6 Resolved]** Fixed PoB2 v0.26.0 runtime keys & `equipment.lua` edge cases: `Hourglass` (`levels[1].cooldown >= 5` / `support_hourglass_display_cooldown_time_ms`), `Rageforged I/II` (`addSkillTypes[SkillType.ConsumesRage]` / `support_rageforged_consumes_X_rage_to_enrage_skill_use`), `Talisman` base IDs lacking `/Four`, dual-wield Weapon 2 weapon affixes, `Sceptre` Spirit/Minion affixes, `Unarmed` slot clearing, `Buckler` vs `Armoured Shield` tag filter, all 27 `weaponRequirements` including `Any Shield` / `One Hand Mace, Two Hand Mace` / `The Unborn Lich`, and `Trap` tool mapping.
7. **[B7 Resolved]** Made `tests/test_gauntlet_builds.py` non-vacuous at CP2-A via `ledger.json` schema checks + inline clean/warning synthetic XML fixture alongside disk XML validation.
8. **[B8 Resolved]** Split execution across two fresh isolated Lead sessions (Session 1 = CP1, 4 dispatches; Session 2 = CP2, 7 dispatches including Blind Evaluator) to stay strictly within the 8-dispatch / 2-checkpoint cap, and added explicit task spec for CP2-F.
9. **[A1–A6 Resolved]** Separated live vs static inspection between `gaps.lua` and `support_guard.lua` (`SLOP-003`), preserved two-return-value `POBMCP.supportCandidates` (`test_skill_matrix.py:34`), added `.gemini/settings.json` to Section 5 `protected_paths`, called `gaps.inspect` before `compare()` using `node.mods` (`mod.extra`) and skipping `*_display_*`, locked `tests/test_passives.py:59-79` & `tests/test_guides.py` anchors, and reminded workers of distinct `root_cause` + post-reversal LF `sha256` defect-record rules.

### Plan Status & Execution Handoff
- **Session 1 — Checkpoint 1 (CP1) COMPLETE** (branched from `107c332`, 4 parallel file-disjoint worker dispatches: `CP1-A`, `CP1-B`, `CP1-C`, `CP1-D`):
  - **Files delivered (23 implementation/test/defect files + `plan.md`, all `<= 400L`):**
    - `CP1-A`: `src/pob2_mcp/lua/api/gaps.lua` (219L), `src/pob2_mcp/lua/api/damage_audit.lua` (123L), `tests/test_engine_gaps.py` (173L), `.rehab/defects/pob2-engine-gaps.json`
    - `CP1-B`: `src/pob2_mcp/lua/api/support_guard.lua` (170L), `src/pob2_mcp/lua/api/gems.lua` (381L), `src/pob2_mcp/lua/api/support_search.lua` (55L), `tests/test_support_guard.py` (137L), `.rehab/defects/support-trap-guard.json`
    - `CP1-C`: `src/pob2_mcp/lua/api/weapon_profiles.lua` (139L), `src/pob2_mcp/lua/api/equipment.lua` (312L), `src/pob2_mcp/lua/api/passives.lua` (290L; `budget()` `:24` unchanged), `src/pob2_mcp/lua/api/scaling.lua` (112L), `tests/test_weapon_profiles.py` (230L), `.rehab/defects/weapon-profiles-1-0.json`
    - `CP1-D`: `src/pob2_mcp/toolset_build.py` (210L), `src/pob2_mcp/lua/api/build.lua` (266L), `src/pob2_mcp/lua/api/util.lua` (398L), `src/pob2_mcp/lua/api/loadouts.lua` (157L), `src/pob2_mcp/knowledge/combat.md` (108L), `src/pob2_mcp/knowledge/damage-comparison.md` (70L), `tests/test_level_auto_mode.py` (132L), `.rehab/defects/level-auto-mode.json`
  - **Verification gates (all green):**
    - `python -m compileall -q src`: PASS
    - Full pytest suite (5 disjoint parallel shards, 64 files): **231 passed, 0 failed, 0 skipped** (222 existing + 9 new CP1 tests: Shard 1 = 27, Shard 2 = 35, Shard 3 = 73, Shard 4 = 53, Shard 5 = 43)
    - `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`: PASS (`0 error(s)`)
    - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`: PASS (`0 error(s)`)
    - `python -IB tools/rehab/verify_changes.py --fix --audit-defects`: PASS (`0 failures`; 4 distinct `root_cause` defect records with verified LF-normalized `sha256` and exact changed `paths`)
    - `python -IB tools/rehab/check_continuity.py`: PASS (`controls: 40, routes: 22, skills: 2`)
    - `vendor/PathOfBuilding-PoE2`: clean (`git -C vendor/PathOfBuilding-PoE2 status --porcelain` empty); `.rehab-baseline.json`: unchanged (empty).
  - **Mutation proofs verified (all 5 deliberate 1-line faults failed intended assertions and restored byte-exact):**
    - `AC1` (`gaps.lua:73` & `gaps.lua:118`): bypassing `empty_base_flags` and `unparsed_passive` failed `test_perforate_and_unparsed_passives` (`assert 0 == 1`) and `test_unparsed_ascendancy_and_defence_caveats` (`'Champion of Theopolis' in {}`).
    - `AC2` (`support_guard.lua:150`): returning `nil` from `M.trapReason` failed `test_excludes_flask_and_broken_flag_traps` (`Concoct I should be excluded for Perforate`).
    - `AC3` (`weapon_profiles.lua:111`): bypassing `exact` lookup failed `test_1_0_weapon_profiles` (`assert 'Shield' == 'One Hand Sword'` on `Gladiator's Prowess`).
    - `AC4` (`util.lua:144`): gating the auto-level follow-up `OnFrame` with `false and` failed `test_level_auto_mode_persists_and_scales` (`assert 683 == 65` stale Life).
  - **PoB2 v0.26.0 Implementation Notes for Session 2 (CP2):**
    - Weapon-set switching in PoB2 v0.26.0 uses `activeItemSet.weaponSet` (`1`, `2`, or `3` with `AdditionalWeaponSet`), exposed via `loadout_select(name=..., weaponSet=...)` and `loadout_weapon_set(weaponSet=...)` plus `activeWeaponSet` on `loadout_list()`.
    - In `Build.lua:1040-1043` + `QuestRewards.lua:78`, Act 2's Deshar quest sets `AreaLevel = 28`, so `32` passive points with Act 2 quests auto-scales to `max(32 + 1 - 8, 28) = 28` (keep this exact PoB2 v0.26.0 behavior in mind when checking Act 2 loadout levels).
- **Next action:** Hand off cleanly to **Fresh Isolated Lead — Session 2 (CP2: Tasks CP2-A, parallel CP2-B..E, CP2-F, and Clean-Context Blind Evaluator)**. Record this CP1 commit SHA in `docs/gauntlet/ledger.json` and `SCOREBOARD.md` during CP2-F.
