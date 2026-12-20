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
- **Session 2 — Checkpoint 2 (CP2 Draft Built; Blocked at Independent Clean-Context Blind Audit — 7 Dispatches Used, Clean Handoff to Session 2B):**
  - **CP1 commit SHA:** `7ab5428`.
  - **19 CP2 files created on disk (uncommitted, zero stray/protected edits, `vendor/PathOfBuilding-PoE2` clean, `.rehab-baseline.json` unchanged):**
    - `CP2-A`: `docs/gauntlet/SCOREBOARD.md` (170L after CP2-F), `docs/gauntlet/ledger.json` (1,455L after CP2-F), `tests/test_gauntlet_builds.py` (356L; AC5 1-line mutation at `:136` failed `test_validator_rejects_warnings_and_low_resists` and restored byte-exact).
    - `CP2-B` (Duelist — Knight): `charged_slash_bastion.{xml,_report.md}`, `cyclone_vaal_honourbound.{xml,_report.md}`.
    - `CP2-C` (Duelist — Master at Arms): `perforate_blood_loss_bleed.{xml,_report.md}`, `brinerot_cyclone_charged_slash.{xml,_report.md}`.
    - `CP2-D` (Shadow — Assassin): `blade_of_night_crit_assassin.{xml,_report.md}`, `viper_strike_poison_assassin.{xml,_report.md}`.
    - `CP2-E` (Shadow — Infiltrator): `fire_trap_detonator_ward.{xml,_report.md}`, `cobra_lash_spectral_impale.{xml,_report.md}`.
    - `CP2-F`: Aggregated all 8 builds into `SCOREBOARD.md` & `ledger.json`.
    - Existing mechanical gates on disk: `pytest tests/test_gauntlet_builds.py` = `3 passed, 0 skipped`, `anti_slop_lint --changed-only` = `PASS (0 error(s))`, `check_continuity.py` = `PASS`.
  - **Independent Clean-Context Blind Evaluator Verdict (Dispatch 7 of 7): `FAIL` (3 Blocking Defects Caught — Commit Properly Held):**
    1. **[Blind-B1] Illegal Hand-Written Rare Items (Affix-Slot Overflows & Over-Max-T1 Rolls) in 6/8 Builds:** Only the 2 Infiltrator builds (`CP2-E`, using native `Crafted: true` affix IDs via `crafting.lua` / `POBMCP.pools`) had `0` illegal/OOR rare items. Affected builds: `perforate_blood_loss_bleed` (9 slot-illegal rares: 6x 7-affix/4P–5S gear + 3x 4P Jewels + OOR rolls), `brinerot_cyclone_charged_slash` (8 slot-illegal rares + 3x ~50%-over-T1 flat Lightning), `viper_strike_poison_assassin` (3 slot-illegal: 4P Buckler, 4S Helm, 3P Jewel), `cyclone_vaal_honourbound` (2 slot-illegal: 4S Gloves, 3P Jewel), `charged_slash_bastion` (1 illegal 3P Jewel), `blade_of_night_crit_assassin` (0 slot overflows; Belt `+140` Mana vs `124` T1 max).
    2. **[Blind-B2] Cooldown-Blind `Fire Trap` DPS Inflation (~2.2x) & Fake `Rapid Attacks II` Support (`fire_trap_detonator_ward`):** `FireTrapThrowPlayer` has `3.797s` effective CD (`0.263` throws/s), yet `FireTrapPlayer` (`cooldown=nil`) computes `TotalDPS` at `2.6425/s` (`10.03x` too fast); `Rapid Attacks II` adds `+16,692` fake `FullDPS` with `+0.0` `AverageDamage`. True cooldown-gated sustained DPS is `~93.5k` cursed / `~82k` uncursed (`AvgHit / effCD + IgniteDPS`), and `combat_report` returned `sustainedDPS = 0`, yet `ledger.json` recorded `sustainedDps: 178899`.
    3. **[Blind-B3] Metric Mislabelling, Grade Inflation (`> 0.75` Delta), & Report Drift:** `perforate_blood_loss_bleed`, `brinerot_cyclone_charged_slash`, and `blade_of_night_crit_assassin` recorded `combat_boss` DPS while labeling it `*(Pin)*`; `viper_strike_poison_assassin` mixed cursed+withered (`66.5k`) vs uncursed parity (`51.1k`); blind 6-axis audit flagged `> 0.75` inflation on `perforate_blood_loss_bleed` (overall delta `-1.13`, 4 axes) and `blade_of_night_crit_assassin` (`sustained_boss_dps` `-1.10`, `budget_progression` `-1.00`); Master at Arms reports embedded transient `vertexaisearch.cloud.google.com/grounding-api-redirect/...` URLs; `perforate` (`Brutality II` vs `Pure Brutality`) and `cobra_lash` (`Brutality II` chaos penalty) reports had minor wording drift.
  - **Dynamic Amendment — Session 2B (CP2 Remediation & Re-Audit, Fresh Isolated Lead, 7 Dispatches <= 8 Cap):**
    - **CP2-R1 (Serial #1, owns `tests/test_gauntlet_builds.py` ONLY, keep `<= 400L`):** Harden `validate_gauntlet_xml` & `validate_ledger_build_entry` to enforce: (a) every non-unique/non-normal/non-flask/non-charm rare/magic item in disk XMLs MUST be native `Crafted: true` with valid `POBMCP.pools` `modId`s (`<= 3P, <= 3S` on gear; `<= 2P, <= 2S` on jewels; valid `itemLevel`, roll in `[0, 1]`, no duplicate groups, `0` non-charm `mod.extra`/`mod.custom`, while permitting legal Quality `0..20` & legal socketed Runes/Soul Cores), (b) reject `vertexaisearch.cloud.google.com` redirect URLs in `researchLinks`, and (c) add synthetic illegal-7-affix-rare test + 1-line mutation proof.
    - **CP2-R2..R5 (Parallel #2–#5, Strictly File-Disjoint per Ascendancy Dir):**
      - `CP2-R2` (`docs/gauntlet/builds/duelist/knight/*`): Re-craft ALL rare items on both Knight builds to legal `Crafted: true` affixes (fixing the 1 Jewel + 2 rares), verify 0 warnings & exact metrics, recalibrate honest V3 cold grades.
      - `CP2-R3` (`docs/gauntlet/builds/duelist/master_at_arms/*`): Re-craft ALL rare items on both Master at Arms builds to legal `Crafted: true` affixes (fixing all 17 illegal/OOR rares), use exact `combat_pinnacle` DPS matching `*(Pin)*`, fix `Pure Brutality` wording, resolve canonical URLs (zero `vertexaisearch` redirects), recalibrate honest V3 cold grades.
      - `CP2-R4` (`docs/gauntlet/builds/shadow/assassin/*`): Re-craft ALL rare items on both Assassin builds to legal `Crafted: true` affixes (fixing 3 rares + Belt Mana), use exact `combat_pinnacle` DPS on `blade_of_night` and honest uncursed/cursed breakdown on `viper_strike`, recalibrate V3 grades eliminating `> 0.75` inflation.
      - `CP2-R5` (`docs/gauntlet/builds/shadow/infiltrator/*`): Replace fake `Rapid Attacks II` on `fire_trap_detonator_ward` with a genuine hit/ignite/CDR support (`Cooldown Recovery II` or real multiplier), compute & report honest cooldown-gated sustained DPS (`AvgHit / effCD + IgniteDPS`), fix `Thawing Charm` implicit & `cobra_lash` `Brutality II` wording, recalibrate honest V3 grades.
    - **CP2-R6 (Serial #6, owns `docs/gauntlet/SCOREBOARD.md` & `docs/gauntlet/ledger.json`):** Re-aggregate all 8 remediated builds with exact Boss vs Pinnacle parity and add the Cooldown-Blind Detonation Trap + Rare Affix Legality lessons to the Batch 2+ MCP queue.
    - **CP2-R7 (Serial #7, Read-Only Fresh Clean-Context Blind Evaluator):** Independently re-audit all 8 builds (expect **PASS**: 0 illegal rares, honest cooldown-gated Trap DPS, exact Boss/Pinnacle ledger parity, all blind 6-axis deltas `<= 0.75`), then run full CP2 verification gates and commit CP2 via path-scoped `git add -- <explicit-CP2-files>`.
- **Session 2B — CP2 Remediation & Second Blind Re-Audit (7/8 Dispatches Used; 4/4 Duelist Builds PASS; Shadow-Only Final Cleanup Handed Off Cleanly to Session 2C):**
  - **Dispatches Executed (100% file-disjoint, zero stray/protected edits, `vendor/PathOfBuilding-PoE2` clean, `.rehab-baseline.json` unchanged):**
    - `CP2-R1`: Hardened `tests/test_gauntlet_builds.py` (388L `<= 400L`, `anti_slop_lint: PASS (0 error(s))`) enforcing `Crafted: true` + `POBMCP.pools` + `POBMCP.crafting.make` explicit-line parity, raw `Prefix:`/`Suffix:` count parity, `Quality` `0..20`, valid runes/anoints, `0` non-charm `mod.extra`/`mod.custom`, `0` `vertexaisearch.cloud.google.com` URLs; 1-line mutation at `:187` failed `test_validator_rejects_illegal_rares_and_redirects` and restored byte-exact (SHA-256 `F9829E0C...68BD`).
    - `CP2-R2` (Duelist — Knight): Re-crafted all 133 rare/magic gear & jewel items (`charged_slash_bastion`: `39,782.6` Pin, `7.13`; `cyclone_vaal_honourbound`: `35,268.0` Pin, `6.95`).
    - `CP2-R3` (Duelist — Master at Arms): Re-crafted all 159 rare/magic gear & jewel items, replaced all `vertexaisearch` URLs with canonical sources, aligned `Pure Brutality` wording & exact Pinnacle parity (`perforate_blood_loss_bleed`: `197,173.7` Pin, `6.70`; `brinerot_cyclone_charged_slash`: `30,233.5` Pin, `6.50`).
    - `CP2-R4` (Shadow — Assassin): Re-crafted all 146 rare/magic gear & jewel items, aligned Pinnacle/uncursed-vs-cursed parity (`blade_of_night_crit_assassin`: `23,655.5` Pin, `7.23`; `viper_strike_poison_assassin`: `49,976.8` Unc / `65,091.9` Cur Pin, `7.32`).
    - `CP2-R5` (Shadow — Infiltrator): Replaced fake `Rapid Attacks II` & dead `Fire Penetration II` on `Fire Trap` with genuine `Searing Flame II` + `Swift Affliction II` + `Ignite III`, verified exact cooldown-gated DPS `AvgHit / 3.7975s + IgniteDPS = 83,696.5` Unc / `131,263.0` Cur Pin (`7.15`), restored `Implicits: 1` (`Used when you become Frozen`) on all 12 `Thawing Charm` items, fixed `cobra_lash` `Brutality II` wording & Pinnacle parity (`29,317.0` Pin, `6.87`).
    - `CP2-R6`: Re-aggregated `docs/gauntlet/SCOREBOARD.md` and `docs/gauntlet/ledger.json` (8/8 JSON parity, 24/24 exact grade means, `0` `vertexaisearch` URLs).
    - Mechanical gates on disk: `pytest tests/test_gauntlet_builds.py` = `4 passed, 0 skipped`; `anti_slop_lint --changed-only` = `PASS (0 error(s))`; `check_continuity.py` = `PASS`.
  - **Independent Clean-Context Blind Evaluator (`CP2-R7`, Dispatch 7 of 7) Verdict: `FAIL` (All 4 Duelist Builds Individually PASS; 3 Shadow-Only Blocking Defects Caught — Commit Properly Held):**
    - **Verified PASS across ALL 8 builds:** CP1 `damage_audit.engineGaps` (4/4 exact, native unaltered); `0` affix/pool/OOR/`mod.extra` errors across all 587 crafted rares & 97 charms; `56/56` exact `characterLevelAutoMode="true"` auto-levels; `0` warnings across all 94 weapon-set checks; `8/8` capped resists & `SpiritUnreserved >= 0`; `fire_trap_detonator_ward` Trap DPS & leave-one-out support integrity (`100%` exact parity); `0` `vertexaisearch` URLs; all 4 Duelist builds max blind grade `|delta| <= 0.60`.
    - **[Blind2-B1] 30 Illegal 2-Socket Non-Corrupted 1H Daggers (`Sockets: S S` > PoE2 1-socket 1H Artificer cap):** `blade_of_night_crit_assassin.xml` (14 items: `#46,#47,#61-#64,#80-#83,#99-#102`), `viper_strike_poison_assassin.xml` (10 items: `#46,#61,#63,#64,#80,#82,#83,#99,#101,#102`), `cobra_lash_spectral_impale.xml` (6 items: `#49,#50,#66,#67,#83,#84`). `_CHECK_ITEMS_LUA` in `tests/test_gauntlet_builds.py` missed per-item-type non-corrupted Artificer socket caps (`2` for 2H weapons & Body Armour; `1` for 1H weapons, Shields/Bucklers, Helmets, Gloves, Boots; `0` for Jewellery/Jewels).
    - **[Blind2-B2] Boss vs Pinnacle `maxHits` Drift on Both Infiltrator Builds:** `fire_trap_detonator_ward` and `cobra_lash_spectral_impale` left `enemyIsBoss="Boss"` on `L90 Endgame`, recording Standard Boss `maxHits` (`5881/22648/...` and `4877/19508/...`) instead of live Pinnacle `maxHits` (`5875/20221/...` and `4877/17418/...`, `+12.0%` Ele inflation).
    - **[Blind2-B3] Anti-Inflation Grade Gate Violations (`|delta| > 0.75`) on 3 Shadow Builds:** `blade_of_night_crit_assassin` `pob2_accuracy` (`7.0` vs Blind `6.0`, `-1.00`), `viper_strike_poison_assassin` `survivability_recovery` (`7.3` vs Blind `6.4`, `-0.90`) & `pob2_accuracy` (`6.4` vs Blind `5.5`, `-0.90`; also rename `"Cursed+Withered"` -> `"Cursed Pinnacle (Despair; Withered unconfigured = 0)"`), and `cobra_lash_spectral_impale` `budget_progression` (`6.9` vs Blind `5.9`, `-1.00`).
  - **Dynamic Amendment — Session 2C (Shadow-Only Final Polish, Blind Re-Audit & CP2 Commit, Fresh Isolated Lead, 5 Dispatches <= 8 Cap):**
    - *All 4 Duelist builds under `docs/gauntlet/builds/duelist/` are 100% PASS — do NOT touch them!*
    - **CP2-S1 (Serial #1, owns `tests/test_gauntlet_builds.py` ONLY, keep `<= 400L`):** Add non-corrupted Artificer per-item-type socket-cap check (`2` for 2H weapons/Body Armour, `1` for 1H weapons/Shields/Helmets/Gloves/Boots, `0` for Jewellery/Jewels) + `L90 Endgame` `enemyIsBoss == "Pinnacle"` check + synthetic 2-socket-1H-dagger rejection test + 1-line mutation proof.
    - **CP2-S2 & CP2-S3 (Parallel #2–#3, Strictly File-Disjoint — Shadow Only):**
      - `CP2-S2` (`docs/gauntlet/builds/shadow/assassin/*`): Strip all 24 illegal 2-socket 1H Daggers to legal `Sockets: S` (optionally add legal Amulet anoints `{enchant}Allocates ...`), verify `0` warnings & `100%` sustain, re-measure live L90 Pinnacle/Boss metrics, fix `viper_strike` `"Cursed+Withered"` wording, and recalibrate `blade_of_night` (`pob2_accuracy` ~`6.1–6.4`) & `viper_strike` (`survivability_recovery` ~`6.5–6.8`, `pob2_accuracy` ~`5.6–6.0`).
      - `CP2-S3` (`docs/gauntlet/builds/shadow/infiltrator/*`): Strip all 6 illegal 2-socket 1H Daggers on `cobra_lash_spectral_impale` to legal `Sockets: S` (optionally add legal Amulet anoints), set `enemyIsBoss="Pinnacle"` on `L90 Endgame` in BOTH Infiltrator XMLs (aligning `L1..L75` ConfigSets + restoring L1 `Basket Trap` `#1` implicit), update `v3.maxHits` to exact live Pinnacle MaxHits, and recalibrate `cobra_lash` `budget_progression` (~`6.0–6.3`) & `pob2_accuracy` (~`4.5–4.7`).
    - **CP2-S4 (Serial #4, owns `docs/gauntlet/SCOREBOARD.md` & `docs/gauntlet/ledger.json` ONLY):** Re-aggregate the 4 updated Shadow builds (preserving the 4 PASS Duelist builds verbatim) with exact live Pinnacle MaxHits, 1-socket dagger DPS, recalibrated Shadow grades, and the Artificer 1H Socket Cap rule in Hard Completion Gates.
    - **CP2-S5 (Serial #5, Read-Only Fresh Clean-Context Blind Evaluator):** Independently re-audit all 8 builds (expect **`VERDICT: PASS`**: 0 illegal items/sockets, 0 warnings across 56 loadouts, exact Pinnacle DPS & MaxHits parity, all 48 blind 6-axis deltas `<= 0.75`), then run full CP2 verification gates and commit CP2 via path-scoped `git add -- <explicit-CP2-files>`.
- **Session 2C — Shadow Final Polish, Master at Arms Direct-Load Cleanup & Final Blind Re-Audit (7/8 Dispatches Used; Checks 1–5 100% PASS Across All 8 XMLs; 3-Axis `map_clear_qol` Calibration Handed Off Cleanly to Session 2D):**
  - **Dispatches Executed (100% file-disjoint, zero stray/protected edits, `vendor/PathOfBuilding-PoE2` clean, `.rehab-baseline.json` unchanged):**
    - `CP2-S1` (`tests/test_gauntlet_builds.py`, 390L `<= 400L`, `anti_slop_lint: PASS (0 error(s))`): Added per-item-type non-corrupted Artificer socket caps (`2` for 2H weapons/Traps & Body Armour; `1` for 1H weapons/Shields/Focus/Helmets/Gloves/Boots; `0` for Jewellery/Jewels/Flasks/Charms/Quivers), `L90 Endgame` `enemyIsBoss == "Pinnacle"`, direct-initial-load & direct-`L90 Endgame` warning checks, synthetic 2-socket 1H Dagger + `endgame_boss="Boss"` + stale-granted-group regression tests, and two 1-line mutation + byte-exact reversal proofs (`:118` SHA-256 `BC95C323...09C6FE`; `:182` SHA-256 `FBC220FF...701FD40`).
    - `CP2-S2` (Shadow — Assassin): Stripped all 24 illegal 2-socket 1H Daggers to legal `Sockets: S`, re-measured exact live Pinnacle/Boss metrics (`blade_of_night_crit_assassin`: `23,127.0` Pin, `7.07`; `viper_strike_poison_assassin`: `45,643.2` Unc / `59,284.9` Cur Pin `Despair; Withered unconfigured = 0`, `7.05`).
    - `CP2-S3` (Shadow — Infiltrator): Stripped all 6 illegal 2-socket 1H Daggers on `cobra_lash_spectral_impale` (`28,067` Pin Unc / `31,514` Pin Cur, `6.65`), aligned `L1..L90` ConfigSets with `L90 Endgame` `enemyIsBoss="Pinnacle"` in both XMLs, restored `L1` `Basket Trap #1` implicit (`Grants Skill: Shrapnel Trap`), and updated both reports & JSON to exact live Pinnacle `maxHits` (`5875/20221/16568` and `4877/17418/14948`).
    - `CP2-S4`: Re-aggregated `docs/gauntlet/SCOREBOARD.md` & `docs/gauntlet/ledger.json` (8/8 exact report==ledger parity, 24/24 exact grade means, Artificer 1H Socket Cap + Pinnacle gate added to Hard Completion Gates, Duelist entries preserved verbatim).
    - `CP2-S5` (Read-Only Fresh Blind Evaluator): Caught direct-initial-load stale `<Skill source="...">` warnings in `SkillSet[@id="7"]` on the two untouched Master at Arms XMLs (`CP2-S5-B1..B3`), while passing all 4 Shadow builds 100%.
    - `CP2-S6` (Approved Option A, Master at Arms XMLs ONLY): Stripped ONLY the 7 stale `<Skill source="...">` groups from `SkillSet[@id="7"]` in `perforate_blood_loss_bleed.xml` and `brinerot_cyclone_charged_slash.xml` (`0.0` change across every WS1/WS2/WS3 stat; `pytest -q tests/test_gauntlet_builds.py` = `4 passed, 0 skipped`).
    - `CP2-S7` (Read-Only Fresh Blind Evaluator, Dispatch 7 of 8): **Checks 1–5 100% PASS** across ALL 8 XMLs (`0` warnings on direct initial load `8/8`, direct L90 WS `17/17`, sequential `56/56` loadouts & `94/94` WS checks; `0` legality errors across all `832` items / `587` crafted rares / `301` runes / `12` anoints / `46` Thawing Charms / `Basket Trap`; exact `0.0` Pinnacle DPS & `maxHits` parity; `fire_trap` CD-gated DPS & 5/5 LOO supports exact; `0` `vertexaisearch` URLs; `vendor` clean & baseline unchanged). **Check 6 Verdict: `FAIL`** solely on **3 of 48 axes** (all `map_clear_qol` cross-cohort drift; 45/48 axes within `[-0.70, +0.70]`): `fire_trap_detonator_ward` (`7.6` vs Blind `6.6`, `-1.00`), `viper_strike_poison_assassin` (`7.6` vs Blind `6.8`, `-0.80`), and `perforate_blood_loss_bleed` (`6.4` vs Blind `7.2`, `+0.80`). Commit properly held at `7/8` dispatches.
  - **Dynamic Amendment — Session 2D (3-Dispatch Unified `map_clear_qol` Calibration, Final Blind Audit & CP2 Commit, ZERO XML Edits, Fresh Isolated Lead):**
    - *All 8 XML builds and `tests/test_gauntlet_builds.py` already PASSED 100% of Checks 1–5 — do NOT touch ANY `.xml` file or `tests/test_gauntlet_builds.py`!*
    - **CP2-D1 (Serial #1, owns ONLY the 3 `*_report.md` files):** Unify Batch 1 `map_clear_qol` calibration across `fire_trap_detonator_ward_report.md` (`7.6 -> 7.0`, `overall 7.15 -> 7.05`), `viper_strike_poison_assassin_report.md` (`7.6 -> 7.1`, `overall 7.05 -> 6.97`), and `perforate_blood_loss_bleed_report.md` (`6.4 -> 6.8`, `overall 6.70 -> 6.77`), updating Section 4 table/rationale and Section 6 JSON cleanly.
    - **CP2-D2 (Serial #2, owns ONLY `docs/gauntlet/SCOREBOARD.md` & `docs/gauntlet/ledger.json`):** Sync those 3 calibrated `map_clear_qol` & `overall` scores into `ledger.json` and `SCOREBOARD.md` (updating `shadow/infiltrator` Best V3 to `7.05` and `duelist/master_at_arms` Best V3 to `6.77`), log the non-blocking `damage_audit()` -> `loadout_weapon_set` warning advisory in the Batch 2+ MCP queue, and verify 8/8 JSON parity & 24/24 exact means.
    - **CP2-D3 (Serial #3, Read-Only Fresh Clean-Context Blind Evaluator):** Verify **`VERDICT: PASS`** across Checks 1–6 (all 48 blind deltas `<= 0.75`), then run all 6 verification gates (`compileall`, 5-file `pytest`, both `anti_slop_lint` runs, `verify_changes.py --audit-defects`, `check_continuity.py`), update `plan.md`, and commit all 20 explicit CP2 files via path-scoped `git add -- <explicit-files>`.
- **Session 2D — Unified `map_clear_qol` Calibration & Blind Re-Audit (`CP2-D1..D3`; Checks 1–5 100% PASS; Docs-Only Accuracy & Rubric-Anchoring Handed Off to Session 2E):**
  - `CP2-D1` & `CP2-D2` synced calibrated `map_clear_qol` / `overall` across `fire_trap_detonator_ward` (`7.0` / `7.05`), `viper_strike_poison_assassin` (`7.1` / `6.97`), and `perforate_blood_loss_bleed` (`6.8` / `6.77`) into reports, `SCOREBOARD.md`, and `ledger.json`, and logged the non-blocking `damage_audit()` -> `loadout_weapon_set()` warning advisory.
  - `CP2-D3` confirmed **100% PASS on Checks 1, 2, 3, and 5** across all 8 frozen `.xml` builds & `tests/test_gauntlet_builds.py` (`4 passed, 0 skipped`), and flagged 5 docs-only accuracy/calibration items (1 remaining `blade_of_night` `map_clear_qol` calibration + 4 prose-vs-L90-XML attributions + quantitative 6-axis rubric anchors in `SCOREBOARD.md`).
  - **Dynamic Amendment — Session 2E (3-Dispatch Docs-Only Accuracy Fix, Rubric Anchoring, Blind Sign-Off & CP2 Commit, HARD FREEZE on all `.xml` files & `tests/test_gauntlet_builds.py`):**
    - **CP2-E1 (Serial #1, owns ONLY 5 `*_report.md` files):**
      1. `docs/gauntlet/builds/shadow/assassin/blade_of_night_crit_assassin_report.md`: lower V3 `map_clear_qol` `8.1 -> 7.3`, `overall` `7.07 -> 6.93` (exact mean `41.60 / 6`, noting melee dagger strike without Herald explosion vs Cyclone/screen-clear; update Section 6 JSON and V1->V2->V3 table cleanly).
      2. `docs/gauntlet/builds/shadow/assassin/viper_strike_poison_assassin_report.md`: remove inaccurate `Trained Deflection / Enduring Deflection` (`+9% Deflected Damage Prevented`) claims at L15/L54/L90 so prose matches live L90 XML (`DeflectEffect = 40%` base, 0% extra prevented).
      3. `docs/gauntlet/builds/duelist/master_at_arms/brinerot_cyclone_charged_slash_report.md`: remove inaccurate `The Quick Fox` claim at L19 and correct `3x 4-mod Emeralds` -> `2x active 4-mod Emeralds` (noting `Storm Emerald` is unallocated at L90) so prose matches live L90 XML 100%.
      4. `docs/gauntlet/builds/duelist/master_at_arms/perforate_blood_loss_bleed_report.md`: correct `3x 4-mod Rubies` -> `2x active 4-mod Rubies` (noting `Arena Ruby` is unallocated at L90) so prose matches live L90 XML 100%.
      5. `docs/gauntlet/builds/duelist/knight/cyclone_vaal_honourbound_report.md`: correct L8/L71/L94/L120 attribution so `39,123.8` Pinnacle / `40,008.7` Boss is attributed to WS2 `Cyclone` on the Greatsword, and cite `Worldcutter` separately with its live PoB2 stats (`39,329.2` AverageDamage, `1.93` hits/s, `76,015.4` TotalDPS).
    - **CP2-E2 (Serial #2, owns ONLY `docs/gauntlet/SCOREBOARD.md` & `docs/gauntlet/ledger.json`):** Sync `blade_of_night_crit_assassin` V3 `map_clear_qol = 7.3`, `overall = 6.93` (`shadow/assassin` Best V3 `7.07 -> 6.97`), align `cyclone_vaal_honourbound` WS2 `Cyclone` vs `Worldcutter` summary note in `SCOREBOARD.md`, verify 24/24 exact grade means & 8/8 Section 6 JSON == `ledger.json` == `SCOREBOARD.md`, and add the **Quantitative 6-Axis Cold-Grading Anchor Rubric** section to `SCOREBOARD.md`.
    - **CP2-E3 (Serial #3, Read-Only Fresh Clean-Context Blind Evaluator):** Independently verify 0 changes to `.xml` or `tests/test_gauntlet_builds.py` (`4 passed, 0 skipped`), 100% prose-vs-XML accuracy across all 8 reports, 8/8 JSON == `ledger.json` == `SCOREBOARD.md` parity & 24/24 exact means & 0 `vertexaisearch` URLs, and Check 6 strict rubric-anchored cold grades (`Reported - Blind <= 0.75` on 48/48 axes) -> **`VERDICT: PASS`**, followed by all 6 verification gates and path-scoped CP2 commit of all 20 explicit files.
- **Session 2E — Checkpoint 2 (CP2) COMPLETE & BLIND-VERIFIED (`VERDICT: PASS`; 3 Dispatches Used; Ready for Batch 2 Handoff):**
  - **Hard Freeze Preserved:** Zero edits to any of the 8 frozen `.xml` builds or `tests/test_gauntlet_builds.py`.
  - **Dispatches Executed (3 total, strictly file-disjoint, zero stray/protected edits):**
    - `CP2-E1` (5 `*_report.md` files only): Lowered `blade_of_night_crit_assassin` V3 `map_clear_qol` `8.1 -> 7.3` & `overall` `7.07 -> 6.93` (`41.60 / 6`); stripped inaccurate `Trained Deflection`/`Enduring Deflection` (`+9%`) claims in `viper_strike_poison_assassin_report.md` (`DeflectEffect = 40%` base); stripped inaccurate `The Quick Fox` and corrected `2x active 4-mod Emeralds` (unallocated `Storm Emerald`) in `brinerot_cyclone_charged_slash_report.md`; corrected `2x active 4-mod Rubies` (unallocated `Arena Ruby`), `+187/+176/+176/+119` Mana prefixes, and single active `6%` `Crimson Sovereign` Mana-to-Life conversion in `perforate_blood_loss_bleed_report.md`; accurately separated WS2 `Cyclone` (`39,123.8` Pin / `40,008.7` Boss) from WS2 `Worldcutter` (`39,329.2` AvgDmg, `1.93` hits/s, `76,015.4` TotalDPS) and aligned literal `12.5%` life leech implicit in `cyclone_vaal_honourbound_report.md`.
    - `CP2-E2` (`docs/gauntlet/SCOREBOARD.md` & `docs/gauntlet/ledger.json` only): Synced `blade_of_night` V3 (`7.3` / `6.93`), updated `shadow/assassin` Best V3 Overall (`7.07 -> 6.97`), aligned `cyclone_vaal` WS2 `Cyclone`/`Worldcutter` summary note, added **Quantitative 6-Axis Cold-Grading Anchor Rubric (Batches 1–8)** with `Reported - Blind <= 0.75` anti-inflation hard gate, and verified `24/24` exact means, `8/8` Report JSON == `ledger.json` == `SCOREBOARD.md`, and `0` `vertexaisearch` URLs.
    - `CP2-E3` (Read-Only Fresh Clean-Context Blind Evaluator): Returned **`VERDICT: PASS`** across all 6 checks (`4 passed, 0 skipped` on `tests/test_gauntlet_builds.py`; `8/8` JSON == `ledger.json` == `SCOREBOARD.md`; `24/24` exact means; `0` `vertexaisearch` URLs; `8/8` reports 100% live L90 XML-accurate with `0` factual prose drift; quantitative rubric audited; independent blind grading across all `48/48` axes passed with `0/48` inflated axes, max positive delta `Reported - Blind = +0.40 <= 0.75`, max `|delta| = 0.40`).
  - **Final Batch 1 V3 Scoreboard (8/8 Completed, 0 Warnings Across All Loadouts & Weapon Sets):**
    - `duelist/knight`: `charged_slash_bastion` (`7.13`, `39,782.6` Pin), `cyclone_vaal_honourbound` (`6.95`, `35,268.0` Pin) — Best V3 `7.13`
    - `duelist/master_at_arms`: `perforate_blood_loss_bleed` (`6.77`, `197,173.7` Pin), `brinerot_cyclone_charged_slash` (`6.50`, `30,233.5` Pin) — Best V3 `6.77`
    - `shadow/assassin`: `viper_strike_poison_assassin` (`6.97`, `45,643.2` Unc / `59,284.9` Cur Pin), `blade_of_night_crit_assassin` (`6.93`, `23,127.0` Pin) — Best V3 `6.97`
    - `shadow/infiltrator`: `fire_trap_detonator_ward` (`7.05`, `83,696` CD-gated Unc / `131,263` Cur Pin), `cobra_lash_spectral_impale` (`6.65`, `28,067` Pin) — Best V3 `7.05`
  - **CP2 Verification Gates (All Green):**
    - `python -m compileall -q src`: PASS (`exit 0`)
    - `python -m pytest -q tests/test_gauntlet_builds.py tests/test_engine_gaps.py tests/test_support_guard.py tests/test_weapon_profiles.py tests/test_level_auto_mode.py`: **13 passed, 0 failed, 0 skipped** (`140.89s`)
    - `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`: PASS (`0 error(s)`)
    - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`: PASS (`0 error(s)`)
    - `python -IB tools/rehab/verify_changes.py --audit-defects`: PASS (`20 changed paths, 0 failures`)
    - `python -IB tools/rehab/check_continuity.py`: PASS (`controls: 40, routes: 22, skills: 2`)
    - `vendor/PathOfBuilding-PoE2`: clean (`status --porcelain` empty); `.rehab-baseline.json`: unchanged (empty).
  - **CP2 Commit SHAs:** `0378757` (Batch 1 20-file path-scoped commit) + `305cfa7` (trailing-whitespace cleanup on 6 Batch 1 PoB2 XML exports; `verify_changes.py --base 152b7f0 --audit-defects`: `43 changed paths, 0 failures`, `235` total tests passing with 0 skips).

---

## 8. Phase 2 Amendment — CP3 (MCP Progression, Basetype/Attribute Realism & Audit Invariants) & CP4 (Batch 1 Retrofit + Batch 2 Warrior Gauntlet)

### 8.1 Updated Baseline Snapshot (at `305cfa7`)
- Branch `feat/ascendancy-build-gauntlet` at `305cfa7`, clean working tree, `vendor/PathOfBuilding-PoE2` clean at `v0.26.0`, `.rehab-baseline.json` empty.
- Collected & passing tests: **235 passed, 0 failed, 0 skipped** (222 original + 9 CP1 + 4 CP2).
- Critical `SLOP-002` (`<= 400L`) headroom map before CP3 edits:
  - **DO NOT TOUCH:** `src/pob2_mcp/lua/api/util.lua` (`398L`, 2L margin).
  - **SPLIT / EXTRACT REQUIRED:** `tests/test_gauntlet_builds.py` (`390L` -> extract helpers to `tests/gauntlet_checks.py`), `src/pob2_mcp/lua/api/gems.lua` (`381L` -> extract attribute/buff budgeting to `attribute_budget.lua`, keep `<= 395L`), `src/pob2_mcp/lua/api/combat.lua` (`376L` -> extract paired-trap / `showAverage` logic to `combat_skills.lua`, keep `<= 395L`).
  - Safe headroom: `toolset_generate.py` (312L), `equipment.lua` (312L), `optimize.lua` (291L), `passives.lua` (290L), `crafting.lua` (177L), `support_guard.lua` (170L), `generate.lua` (143L), `toolset_assembly.py` (142L), `weapon_profiles.lua` (139L), `progression.lua` (128L), `damage_audit.lua` (123L).

### 8.2 Phase 2 Binary Acceptance Criteria (AC7–AC12)
- **AC7 (Full Acts 1–6 + Multi-Endgame Stages & Opt-In Quest Passive Books — 100% Backwards-Compatible):**
  - Default `generate_build(..., endgame_tiers=False, include_quest_points=False)` and `passives_apply` (without `includeQuestPoints=true`) preserve ALL legacy 7-stage & `points <= level - 1` contracts (`test_generate.py`, `test_progression_options.py`, `test_passives.py:38`, `test_stage_affix_limits.py`, `test_campaign_spirit.py`, `test_full_progression.py`, `test_crafting_flow.py`).
  - Opt-in `endgame_tiers=True` extends `_schedule()` beyond Acts 1–6 (`levels = 12, 25, 38, 50, 60, 65`) with distinct Waystone/Endgame stages capped at `target_level` (all clamping `penalty = max(-60, 10 - 10 * stage)`):
    - Stage 7 `Early Maps` (L75, `itemLevel = 75`, `maxAffixes = 4`, Ele Res `>= 75`, Chaos Res `>= 0`)
    - Stage 8 `Mid Maps` (L82, `itemLevel = 79`, `maxAffixes = 5`, Ele Res `>= 75`, Chaos Res `>= 35`)
    - Stage 9 `T15 Pinnacle` (L90, `itemLevel = 82`, `maxAffixes = 6`, Ele Res `>= 75`, Chaos Res `>= 75`)
    - Stage 10 `Chase` (L95+, included only when `target_level >= 95`, `itemLevel = 84`, `maxAffixes = 6`, Ele/Chaos `>= 75`)
    - The final included endgame stage sets `level = target` (so `target_level = 92` ends at Stage 9 `T15 Pinnacle` L92; `target_level = 95..100` ends at Stage 10 `Chase` L95..100).
  - Opt-in `include_quest_points=True` (`includeQuestPoints=true` on `passives_apply`) adds earned PoE2 `QuestRewards.lua` passive book points using the exact 12 `(act, area_level, points)` tuples: `((1,10,2),(1,12,2),(2,25,2),(2,28,2),(3,34,2),(3,44,2),(4,51,2),(4,51,2),(5,61,2),(5,62,2),(5,64,2),(6,62,2))` (`sum(p for a, lvl, p in _QUEST_PASSIVES if a <= stage and level >= lvl)` in Python matching `quest.Act <= stage and level >= quest.AreaLevel` in `passives.lua` — totaling `24` by L64+, so L90 cap = `89 + 24 = 113` and L100 cap = `99 + 24 = 123`).
  - `_verify()` validates linked loadouts and resistance penalties against the cumulative `expectedPenalties = {r["name"]: r["penalty"] for r in route[:index]}` map, and uses `isEndgame = (index == len(route) and index >= 7)` for the `"Requested skill unavailable at Endgame"` gate (`test_generate.py:155`).
- **AC8 (Data-Driven Attribute/Defense Profiling, Post-Passive Base Upgrading, Strict Basetype Level/ilvl Curves & Gem/Support Attribute Budgeting):**
  - `weapon_profiles.lua` provides full class + optional ascendancy (`nil`-safe for 3-arg calls in `tests/test_weapon_profiles.py:130`) + weapon + skill attribute & defense profiling (`attr`, `secondaryAttr`, `defences` covering pure `Armour`/`Evasion`/`EnergyShield` and hybrid `AR/EV`, `EV/ES`, `AR/ES` across all 10 classes & 27 ascendancies).
  - `equipment.lua` & `optimize.lua` strictly enforce `base.req.level <= stage_level`, post-craft `item.requirements.level <= stage_level`, stage-appropriate `item_level` caps (`args.itemLevel or args.level`, preserving `test_slot_search.py:39-40` `math.min(level, item_level)` clamp at `generation=True`), and `mod.extra == nil` implicit screening (exempting Charm innate trigger).
  - `attribute_budget.lua` (new, `<= 260L`) implements:
    1. Cumulative support gem attribute budgeting (`+5` Str/Dex/Int per Red/Green/Blue support gem across all enabled groups, matching `CalcPerform.lua:2150-2175`).
    2. Travel attribute node flexing: resolves attribute indices via `spec:GetAttributeIndexForNodeId(nodeId, attrName)` (never hardcoding `1/2/3`), calls `spec:SwitchAttributeNode(nodeId, idx)`, immediately applies `if spec.hashOverrides[nodeId] then spec:ReplaceNode(spec.nodes[nodeId], spec.hashOverrides[nodeId]) end` (matching `ImportTab.lua:986-991` so live stats update immediately without XML reload), then calls `U.recalc()` (mirroring `ReplaceNode` on rollback).
    3. Off-attribute secondary/buff gem level capping (`args.includeInFullDPS == false` / `gem.tags.buff`) so utility/reservation gems stay wearable without creating attribute bottlenecks.
    4. Transactional post-passive basetype upgrade pass (`POBMCP.upgradeBases(args, gear)` invoked in `generate.lua` right after `passives_apply` and BEFORE `selectSupports`/`progress()` so `test_full_progression.py` `baselineDPS` chain and `len(optimizations) == 10` remain 100% intact), upgrading wearable core gear bases once stage passives unlock higher Str/Dex/Int while verifying `U.mainSkillProblem() == nil`, `SpiritUnreserved >= 0`, `args.floors` non-regression, and WS1/WS2 attribute legality (rollback-safe).
- **AC9 (Build-Audit Invariants, Trigger/Cooldown Support Guard & Paired Trap / Non-Channel `showAverage` Combat Support):**
  - `audit_invariants.lua` (new, `<= 280L`) wired into `damage_audit.lua` as `report.auditInvariants` (leaving `report.engineGaps` untouched so `test_engine_gaps.py::test_perforate_and_unparsed_passives` `clean_gaps == []` stays 100% green!) returns `{ code, severity, subject, summary, detail }` entries for:
    1. `unlock_constraint_violation`: any allocated passive whose `node.unlockConstraint` prerequisite `nodes` are not all allocated (`spec.allocNodes[id] == nil`) or whose `unlockConstraint.ascendancy` does not match `spec.curAscendClassBaseName`.
    2. `orphaned_mechanic`: dead passive/support/reservation investments lacking an active producer in the build — flagging a passive ONLY when ALL of its non-trivial stat lines depend on the missing mechanic (plus explicitly flagging `Knight of Chitus` when no Shield/Buckler/Parry is equipped, while explicitly exempting multi-purpose notables with active primary stats such as `Blinding Strike` [`20916`] and Smith of Kitava's `Support Straps`):
       - Sand Stance nodes (`Champion of Sarn`, `Master of the Arena`, or pure `while in Sand Stance` passives) without a Sand Stance producer (`Gladiator's Prowess` / `Sand Scour` / `Blood and Sand` — explicitly NOT `Sandblast`).
       - Pure Blind-dependent passives/supports (`Blistering Sandstorm`, small `Blind Effect` node `60`, `Damage vs Blinded`, `Blindside` which has `cannot_inflict_blind`) without a Blind producer.
       - Armour-Break-dependent skills/supports/passives (`Scavenged Plating`, `Armour Demolisher I/II`, `Uruk's Smelting`, `Material Solidification`, or `ConsumesFullyBrokenArmour` supports) without an Armour Break producer.
       - Ignite-dependent passives (`Rage on Ignite`) when main skill deals 0 Fire damage / uses `Pure Brutality` / `Brutality`.
       - Pure Block/Shield notables & `Knight of Chitus` without an equipped Shield/Buckler/Parry source.
    3. `meta_socket_limit_exceeded`: any enabled `SkillType.Meta` socket group (`Summon Squire`, `Cast on *`, `Invocation`, `Blasphemy`, `Spellslinger`, `Spell Totem`, etc.) whose enabled non-meta socketed gems (active skills + supports combined) exceed `5`.
    4. `unsupported_default_attack`: enabled `source == "Default Attack"` or weapon-slot `Item:` active attack/parry skill groups active on the current weapon set (`group["set" .. activeWeaponSet] ~= false`, excluding defensive-only `Raise Shield` / non-attack auras / flasks / charms) that have `>= 1` compatible support gem in PoB2 and `0` enabled supports socketed.
  - `damage_audit.lua` restores `U.main().modes.BUILD, U.history = build, history`, then unconditionally calls `if build.itemsTab then build.itemsTab:PopulateSlots() end; U.recalc()` before `if not ok then error(err, 0) end` so subsequent `loadout_weapon_set()` calls emit zero stale warnings while preserving `test_damage_audit.py` exact before==after state.
  - `support_guard.lua` additionally guards: (a) confirmed `FullDPS`-padding / `combat_report`-zeroing triggered-sub-skill supports (`Armour Implosion`, `Armour Explosion`, `Dismember I/II`, `Deadly Resolve`, `Living Lightning I/II`, verified via `build.data.skills[support.additionalGrantedEffectId1]` `skillTypes[SkillType.SkillGrantedBySupport]` / `Triggered` without false-flagging valid Poison support `Bursting Plague`), (b) unmapped `Elemental Confluence` (`SupportElementalArmamentPlayerThree`), and (c) pure Attack/Cast Speed supports (`Rapid Attacks I/II`, `Rapid Casting I/II`) on cooldown-gated `ThrowsTrap` / `TriggeredByTrap` skills where `(levels[1].cooldown or 0) > 0` (exempting cooldown-less `Weaver's Trap`).
  - `combat_skills.lua` (new, `<= 180L`) wired into `combat.lua` (`<= 395L`):
    - Paired trap handling intercepts **before** `if full <= 0` AND updates `uncertain()` to recognize same-`socketGroup` paired `ThrowsTrap` + `TriggeredByTrap` skills (`FireTrapThrowPlayer` + `FireTrapPlayer`). Retrieves `throwOut` safely via `GlobalCache.cachedData.MAIN[cacheSkillUUID(throwSkill, env)].Env.player.output` (calling `calcs.buildActiveSkill` if absent) or a `CALCULATOR` env pass — NEVER `throwSkill.output` (which is `nil` in PoB2!) — computing honest cooldown-gated sustained DPS `(detOut.AverageDamage or 0) / effCD + (detOut.TotalDotDPS or detOut.IgniteDPS or 0)` and throw Mana sustain (`throwOut.ManaCost / effCD`), while keeping `MetaCastOnCrit + Spark` locked to `"Trigger rate and costs unknown."` (`test_parity_a.py:92-101`).
    - Non-channel `showAverage` fallback: when `not skillTypes[SkillType.Channel]` and `not skillTypes[SkillType.GainsStages]` and `(flags.showAverage or skill.skillData.showAverage)` and `(output.Speed or 0) > 0` and `(output.TotalDPS or 0) > 0` (covering `ViperStrikePlayer`, whose `statSets[1].stats` directly sets `"base_skill_show_average_damage_instead_of_dps"` while `CalcOffence` still populates `TotalDPS` & `TotalDotDPS`), computes `(output.TotalDPS or 0) + (output.TotalDotDPS or 0)` instead of zeroing `combat_report`, while keeping `FlameblastPlayer` (`Channel` + `GainsStages`, `FullDPS == 0`) 100% locked to `metric = "unavailable"`, `averageMode = True`, `sustainedDPS = 0` (`test_damage_audit.py:72`, `test_parity_a.py:109-124`).
- **AC10 (`validate_item` Socket-Cap/Quality/Rune/Anoint Legality, Charm Implicit Fix & Refactored Gauntlet Verifier):**
  - `crafting.lua` exempts base-innate Charm implicit `mod.extra` (`parsed.base.charm and isImplicit and mod.line == parsed.base.implicit`) so `craft_item` and `validate_item` work on PoE2 Charms; `validate_item(raw=...)` enforces non-corrupted Artificer socket caps (`2` for 2H weapons/Traps/Body Armour, `1` for 1H weapons/Shields/Foci/Helmets/Gloves/Boots, `0` for Jewellery/Jewels/Flasks/Charms/Quivers), enforces `quality == 0` on Charms and `0..20` integer on gear, verifies raw `Prefix:`/`Suffix:` count parity, validates socketed `Rune`s (`GetValidRunesForItem`), and verifies Amulet `Allocates <notable>` via `U.build().spec.tree.notableMap[notable:lower()]`, while preserving `test_crafting.py:75-91` 100%.
  - `tests/test_gauntlet_builds.py` splits helper logic into `tests/gauntlet_checks.py` (both `<= 350L`) and adds checks for: (a) zero trailing whitespace `[ \t]` in `.xml` files, (b) `unlock_constraint_violation`, (c) `meta_socket_limit_exceeded`, (d) `orphaned_mechanic` & `unsupported_default_attack` (synthetic-tested in CP3-D; activated as hard fail `strict_audit=True` on all disk XMLs in CP4-E once CP4-A1/A2 retrofit Batch 1!).
- **AC11 (CP4-A1/A2 Batch 1 Retrofit):** All 5 confirmed Batch 1 **Invariant #2 (`orphaned_mechanic`)** & **Invariant #4 (`unsupported_default_attack`)** findings on disk are remediated:
  1. `duelist/knight/charged_slash_bastion.xml`: replace orphaned `Blistering Sandstorm` (0 Blind producers) + support `Sword Slash` default attack.
  2. `duelist/knight/cyclone_vaal_honourbound.xml`: replace orphaned `Knight of Chitus` (dual-2H Swords without Shield/Buckler/Parry) & `Material Solidification` (0 Armour Break) + support `Sword Slash` default attacks.
  3. `duelist/master_at_arms/brinerot_cyclone_charged_slash.xml`: resolve `Knight of Chitus` (no Shield/Buckler/Parry) + serialize & support weapon default attacks.
  4. `duelist/master_at_arms/perforate_blood_loss_bleed.xml`: replace orphaned `Rage on Ignite` (Pure Brutality = 0 Ignite) & `Scavenged Plating` (0 Armour Break) + serialize & support weapon default attacks.
  5. `shadow/infiltrator/cobra_lash_spectral_impale.xml`: fix orphaned Blind passives (`1894`/`27091`) & `Whirling Blades` `Blindside` (add genuine Blind producer or reallocate cleanly) + serialize & support weapon default attacks.
  6. Serialize & support usable weapon-granted default attacks across remaining Batch 1 XMLs (`blade_of_night_crit_assassin`, `viper_strike_poison_assassin`, `fire_trap_detonator_ward`), re-verify `0` warnings / `0` `auditInvariants` / `0` trailing whitespace, update affected reports, and flip `strict_audit=True` in `tests/gauntlet_checks.py` (updating synthetic clean fixture to support `Sword Slash`).
- **AC12 (CP4-B..F Batch 2 Warrior Gauntlet — 3 Ascendancies, 6 Consolidated L1->Endgame Builds):**
  - Deliver 2 distinct, video-researched, V1 -> V2 -> V3 builds for each Warrior ascendancy (`Titan`, `Warbringer`, `Smith of Kitava` — 6 builds total under `docs/gauntlet/builds/warrior/<ascendancy>/`), adhering to ALL gauntlet gates (`characterLevelAutoMode="true"`, quest-inclusive exact passive points, `0` warnings across all loadouts & weapon sets, 100% native `Crafted: true` [with `Smith of Kitava`'s `Smith's Masterwork` legally using `Rarity: NORMAL` Body Armour with `<= 2` non-corrupted sockets, legal runes, `0` `mod.extra`, and documenting PoB2's `Armour-to-Elemental` caveat via `damage_audit.engineGaps`], legal Artificer socket caps, `L90 Endgame` `enemyIsBoss="Pinnacle"`, capped `>= 75/75/75/75%` resists, `0` `auditInvariants` errors including supported default attacks & zero orphaned mechanics, `0` trailing whitespace, `0` `vertexaisearch` redirects, realistic basetype levels/attributes across Acts 1–6 + Early/Mid/Endgame), updated `SCOREBOARD.md`/`ledger.json`, and Independent Clean-Context Blind Evaluator **`VERDICT: PASS`** (`Reported - Blind <= 0.75` on every axis).

### 8.3 CP3 Tasks (Session 3 — Fresh Isolated Lead, 4 File-Disjoint Workers in Two 2-Worker Waves)

#### Cross-Worker Interface Contracts (Binding Across CP3 Wave 1 & Wave 2)
1. **Execution Waves (4 Dispatches <= 8 Cap, 100% File-Disjoint, Zero Race Conditions):**
   - **CP3 Wave 1 (parallel, zero peer deps):** `CP3-B` || `CP3-C`
   - **CP3 Wave 2 (parallel, after Wave 1 Lead diff audit):** `CP3-A` || `CP3-D` (now `equipment.lua`/`gems.lua` `1..10`, `POBMCP.attributeBudget`, `POBMCP.upgradeBases`, and `damage_audit()["auditInvariants"]` exist on disk so every Wave 2 proof command and 1-line mutation proof passes on the first try!).
2. **`POBMCP.attributeBudget` (`CP3-B` -> `CP3-A`):** Loaded via `POBMCP.attributeBudget = POBMCP.attributeBudget or dofile(POBMCP_API_DIR .. "/attribute_budget.lua")` (standalone `dofile`-safe for `test_equipment.py`/`test_gems.py`). `rebalance(args)` reads `args.level`/`args.stage`/`args.skill`/`args.attribute`, resolves node indices via `spec:GetAttributeIndexForNodeId(nodeId, attrName)`, calls `SwitchAttributeNode` + `ReplaceNode` + `U.recalc()`, and is idempotent when no deficit exists.
3. **`POBMCP.upgradeBases(args, gear)` (`CP3-B` -> `CP3-A`):** Exposed by `equipment.lua`, returns `{ items = <full describe() rows for all core slots>, warnings = gear.warnings }`, skips `args.lockedSlots`, only upgrades slots with strictly higher `base.req.level <= ctx.level`, and transactionally rolls back any slot upgrade breaking `U.mainSkillProblem() == nil`, `SpiritUnreserved >= 0`, WS1/WS2 attribute legality, or regressing any `args.floors` stat below `math.min(before, floor)`.
4. **`progression.lua` `itemLevel` (`CP3-A`):** Sets BOTH `row.itemLevel = args.itemLevel or args.level` (`progression.lua:20`) and `item_level = args.itemLevel or args.level` (`progression.lua:22`) so `test_crafting_flow.py:88` stays exact.
5. **`damage_audit()["auditInvariants"]` (`CP3-C` -> `CP3-D`):** Always returns a list of `{ code, severity, subject, summary, detail }` with exact `code` strings: `"unlock_constraint_violation"`, `"orphaned_mechanic"`, `"meta_socket_limit_exceeded"`, `"unsupported_default_attack"`.
6. **`SLOP-003` Duplication Guard:** Do NOT copy `addGap`/`eachSupport`/`visitMods` from `gaps.lua` into `audit_invariants.lua`, and do NOT duplicate `meets`/`eligible` from `equipment.lua` into `attribute_budget.lua` (pass helpers or write distinct concise logic).

#### CP3 Wave 1 (Parallel)

- **Task CP3-B (Data-Driven Attribute/Defense Profiling, Post-Passive Base Upgrading, Strict Basetype Level/ilvl Curves & Gem/Support Attribute Budgeting)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/lua/api/weapon_profiles.lua` (keep `<= 250L`)
     - `src/pob2_mcp/lua/api/attribute_budget.lua` (new, `<= 260L`)
     - `src/pob2_mcp/lua/api/equipment.lua` (keep `<= 390L`)
     - `src/pob2_mcp/lua/api/gems.lua` (currently `381L` — keep `<= 395L`!)
     - `src/pob2_mcp/lua/api/optimize.lua` (keep `<= 340L`)
     - `tests/test_attribute_realism.py` (new, `<= 350L`)
     - `.rehab/defects/attribute-basetype-realism.json` (new)
  2. **Change:**
     - `weapon_profiles.lua`: enrich `M.resolve(data, skill, className, ascendancyName)` (keeping `ascendancyName` optional/`nil`-safe for 3-arg calls in `tests/test_weapon_profiles.py:130`) with full PoE2 1.0 attribute & defense profile (`attr`, `secondaryAttr`, `defences` covering pure `Armour`/`Evasion`/`EnergyShield` and hybrid `AR/EV`, `EV/ES`, `AR/ES` across all 10 classes & 27 ascendancies). Keep all existing fields backwards-compatible.
     - `attribute_budget.lua` (new, registered at `POBMCP.attributeBudget`):
       - `supportAttrOverhead(build, extraSupport)`: computes PoB2's aggregated `+5` Str/Dex/Int per Red/Green/Blue support gem across all enabled groups (`CalcPerform.lua:2150-2175`).
       - `rebalance(args)`: flexes allocated `node.isAttribute` travel nodes via `spec:GetAttributeIndexForNodeId(nodeId, attrName)` + `spec:SwitchAttributeNode(nodeId, idx)` + `spec:ReplaceNode(spec.nodes[nodeId], spec.hashOverrides[nodeId])` + `U.recalc()` (with mirrored `ReplaceNode` rollback if any other attribute drops into deficit).
       - `validateWeaponSets(build, level)`: checks `ReqStr`/`ReqDex`/`ReqInt <= Str/Dex/Int` and `item.requirements.level <= level` across WS1 and populated WS2, restoring original `weaponSet` before returning.
       - `capBuffLevel(gem, limit, output, isSecondary)`: caps off-attribute secondary/buff gem levels (`isSecondary == true` and `gem.tags.buff`) so utility/reservation gems stay wearable without creating attribute bottlenecks.
     - `equipment.lua`: accept `stage` `1..10`, respect `args.itemLevel` (default `ctx.level`), rank armour bases using `spec.defences` (pure & hybrid `AR/EV`, `EV/ES`, `AR/ES`, still excluding `Golden Plate`), include secondary attribute suffix fallback on jewellery when hybrid, and expose `POBMCP.upgradeBases(args, gear)` honoring Contract #3 above.
     - `gems.lua` (`<= 395L`): accept `args.stage` `1..10` (clamping lookup index to `math.min(stage, 7)` and honoring optional `args.maxSockets`); wire `attribute_budget.lua` into `usableLevel` (support overhead + off-attribute buff capping) and `optimise` (check `ReqStr`/`ReqDex`/`ReqInt` after adding each support).
     - `optimize.lua`: fail cleanly if `(base.req.level or 0) > level`, reject bases with unparsed `mod.extra` implicits (exempting Charm trigger), keep `math.min(level, args.item_level or level)` clamp at `generation=True` (`test_slot_search.py:39-40`), and verify `item.requirements.level <= ctx.level`.
  3. **Exemplar:** `src/pob2_mcp/lua/api/weapon_profiles.lua:1-139`, `src/pob2_mcp/lua/api/equipment.lua:145-266`, `tests/test_weapon_profiles.py`.
  4. **Pitfalls:** `gems.lua` MUST stay `<= 395L`. Do NOT duplicate `equipment.lua` `meets`/`eligible` into `attribute_budget.lua` (`SLOP-003`). Preserve `test_equipment.py`, `test_slot_search.py`, `test_weapon_profiles.py`, `test_gems.py`, `test_support_guard.py`, `test_support_search.py:16`, `test_skill_matrix.py`. Test `POBMCP.upgradeBases` & `attributeBudget.rebalance` directly in `tests/test_attribute_realism.py`.
  5. **Proof command:** `python -m pytest -q tests/test_attribute_realism.py tests/test_weapon_profiles.py tests/test_equipment.py tests/test_gems.py tests/test_slot_search.py tests/test_support_search.py`
  6. **Concurrency:** CP3 Wave 1 (parallel with CP3-C).

- **Task CP3-C (Build-Audit Invariants, Trigger/Cooldown Support Guard & Paired Trap / Non-Channel `showAverage` Combat Support)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/lua/api/audit_invariants.lua` (new, `<= 280L`)
     - `src/pob2_mcp/lua/api/damage_audit.lua` (keep `<= 160L`)
     - `src/pob2_mcp/lua/api/support_guard.lua` (keep `<= 260L`)
     - `src/pob2_mcp/lua/api/combat_skills.lua` (new, `<= 180L`)
     - `src/pob2_mcp/lua/api/combat.lua` (currently `376L` — keep `<= 395L`!)
     - `tests/test_audit_invariants.py` (new, `<= 350L`)
     - `.rehab/defects/build-audit-invariants.json` (new)
  2. **Change:**
     - `audit_invariants.lua`: implement `M.inspect(build, env)` honoring Contract #5 (`unlock_constraint_violation`, `orphaned_mechanic` with all-lines-orphaned rule + explicit `Knight of Chitus` check + explicit exemption for multi-purpose notables `Blinding Strike` & Smith of Kitava's `Support Straps`, `meta_socket_limit_exceeded` across all `SkillType.Meta` groups, and `unsupported_default_attack` scoped to active weapon-set `Default Attack` / weapon-slot `Item:` attack/parry groups with `>= 1` compatible support and `0` enabled supports, excluding defensive-only `Raise Shield`).
     - `damage_audit.lua`: attach `report.auditInvariants = invariants.inspect(build, U.env())` BEFORE `pcall(compare, report)` (leaving `report.engineGaps` untouched!), and unconditionally sync `if build.itemsTab then build.itemsTab:PopulateSlots() end; U.recalc()` right after `U.main().modes.BUILD, U.history = build, history` (before `if not ok then error(err, 0) end`). Add regression test in `tests/test_audit_invariants.py` verifying `damage_audit()` -> `loadout_weapon_set(weaponSet=2)` emits `0` spurious warnings!
     - `support_guard.lua`: extend `checkTrap(active, support)` to inspect `build.data.skills[support.additionalGrantedEffectId1]` (`skillTypes[SkillType.SkillGrantedBySupport]` / `Triggered`) targeting confirmed `FullDPS`-padding / `combat_report`-zeroing supports (`Armour Implosion`, `Armour Explosion`, `Dismember I/II`, `Deadly Resolve`, `Living Lightning I/II`, keeping `Bursting Plague` unflagged), guard unmapped `Elemental Confluence`, and guard pure speed supports (`Rapid Attacks I/II`, `Rapid Casting I/II`) on cooldown-gated `ThrowsTrap`/`TriggeredByTrap` skills where `(levels[1].cooldown or 0) > 0` (exempting cooldown-less `Weaver's Trap`). Note: triggered supports (`tags.trigger == true`) are tested via `gems_supports` / `POBMCP.supportGuard.trapReason` / `gems_apply` warnings, while `Elemental Confluence` and trap speed supports are tested in both `supportCandidates` `excludedTraps` and `gems_supports`.
     - `combat_skills.lua` + `combat.lua` (`<= 395L`): implement paired `ThrowsTrap`/`TriggeredByTrap` handling (intercepting before `if full <= 0`, updating `uncertain()` for same-`socketGroup` trap pairs, fetching `throwOut` via `GlobalCache.cachedData.MAIN[cacheSkillUUID(throwSkill, env)].Env.player.output` or `CALCULATOR` env pass — NEVER `throwSkill.output`!) and non-channel, non-stage `showAverage` DPS fallback (`not Channel and not GainsStages and Speed > 0 and TotalDPS > 0` -> `TotalDPS + TotalDotDPS` for `ViperStrikePlayer`), preserving `FlameblastPlayer` (`test_damage_audit.py:72`, `test_parity_a.py:109-124`) and `MetaCastOnCrit + Spark` (`test_parity_a.py:92-101`).
  3. **Exemplar:** `src/pob2_mcp/lua/api/gaps.lua:1-219`, `src/pob2_mcp/lua/api/support_guard.lua:1-170`, `tests/test_engine_gaps.py`, `tests/test_parity_a.py`.
  4. **Pitfalls:** `combat.lua` MUST stay `<= 395L`! Do NOT duplicate helper blocks from `gaps.lua` (`SLOP-003`). NEVER add invariant entries into `report.engineGaps` (`test_engine_gaps.py:106`). Preserve `test_damage_audit.py`, `test_parity_a.py`, `test_support_guard.py`, `test_support_search.py`, `test_optimizer_stdio.py`.
  5. **Proof command:** `python -m pytest -q tests/test_audit_invariants.py tests/test_damage_audit.py tests/test_parity_a.py tests/test_engine_gaps.py tests/test_support_guard.py`
  6. **Concurrency:** CP3 Wave 1 (parallel with CP3-B).

#### CP3 Wave 2 (Parallel, After Wave 1 Diff Audit)

- **Task CP3-A (Multi-Endgame Progression, Opt-In Quest Passive Books & Post-Passive Base Upgrade Hook)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/toolset_generate.py` (keep `<= 390L`)
     - `src/pob2_mcp/toolset_assembly.py` (keep `<= 165L`)
     - `src/pob2_mcp/lua/api/generate.lua` (keep `<= 210L`)
     - `src/pob2_mcp/lua/api/progression.lua` (keep `<= 190L`)
     - `src/pob2_mcp/lua/api/passives.lua` (keep `<= 360L`)
     - `tests/test_endgame_stages.py` (new, `<= 350L`)
     - `.rehab/defects/multi-endgame-stages.json` (new)
  2. **Change:**
     - `toolset_assembly.py`: widen `Stage` to `Annotated[int, Field(ge=1, le=10)]`; add `includeQuestPoints: bool = False` to `Passives`.
     - `toolset_generate.py`:
       - Widen `Upgrade.stage` to `ge=1, le=10`, `Progression.points` to `le=123`, and `generate_build(..., endgame_tiers: bool = False, include_quest_points: bool = False, progression: max_length=10)`.
       - Keep `_schedule(target_level, progression, floors, endgame_tiers=False, include_quest_points=False)` 100% identical when both flags are `False`.
       - When `endgame_tiers=True`, append stages 7–10 (`Early Maps` L75 `ilvl=75` `maxAffixes=4`, `Mid Maps` L82 `ilvl=79` `maxAffixes=5`, `T15 Pinnacle` L90 `ilvl=82` `maxAffixes=6`, and `Chase` L95+ `ilvl=84` `maxAffixes=6` if `target >= 95`), setting the final included endgame stage to `level = target` (so `L92` ends at `T15 Pinnacle` L92), clamping `penalty = max(-60, 10 - 10 * index)`, injecting tier resist floors (`Early Maps`: 75/75/75/0, `Mid Maps`: 75/75/75/35, `T15 Pinnacle`/`Chase`: 75/75/75/75 — overridable via `floors`/`row.floors`), and passing cumulative `expectedPenalties = {r["name"]: r["penalty"] for r in route[:index]}`, `itemLevel`, `maxAffixes`, `isEndgame = (index == len(route) and index >= 7)`, and `includeQuestPoints`.
       - When `include_quest_points=True`, compute earned quest passive points from the exact 12 `QuestRewards.lua` `(act, area_level, points)` tuples (`sum(p for a, lvl, p in _QUEST_PASSIVES if a <= stage and level >= lvl)`) so Python and `passives.lua` match identically at every `(stage, level)`.
       - Update `_verify()` to check `penalties == args["expectedPenalties"]` (defaulting to legacy `_NAMES[:stage]` when omitted) and `args.get("isEndgame", args["stage"] == 7)`.
     - `passives.lua`: accept `stage` in `1..10` (`trials = { 0, 0, 2, 4, 4, 6, 8, 8, 8, 8 }`); when `args.includeQuestPoints == true`, sum `quest.questPoints` from `build.data.questRewards` for `quest.Act <= (stage or 7) and level >= quest.AreaLevel` into the `points` ceiling; when false/nil, keep exact `level - 1` cap (`test_passives.py:38`).
     - `progression.lua`: honor explicit `args.maxAffixes`, preserve exact `stage 1..7` legacy behavior (`[3,3,3,4,4,4, 4|6]`) for `test_stage_affix_limits.py` bare `LuaRuntime()`, default `stage >= 8` to `5`/`6`, and set BOTH `row.itemLevel = args.itemLevel or args.level` and `item_level = args.itemLevel or args.level` (`Contract #4`).
     - `generate.lua`: right after `H.passives_apply(args)` and BEFORE `selectSupports(args)`, call `if POBMCP.attributeBudget and POBMCP.attributeBudget.rebalance then POBMCP.attributeBudget.rebalance(args) end` and `if POBMCP.upgradeBases then gear = POBMCP.upgradeBases(args, gear) end`.
  3. **Exemplar:** `src/pob2_mcp/toolset_generate.py:34-55`, `tests/test_progression_options.py:67-98`, `tests/test_stage_affix_limits.py:1-41`.
  4. **Pitfalls:** `test_stage_affix_limits.py` loads `progression.lua` in bare `LuaRuntime()`. `test_passives.py:38` and `test_progression_options.py:88` lock default `points <= level - 1`. `loadouts.lua:64` rejects `resistancePenalty < -60`.
  5. **Proof command:** `python -m pytest -q tests/test_endgame_stages.py tests/test_progression_options.py tests/test_stage_affix_limits.py tests/test_passives.py tests/test_campaign_spirit.py tests/test_full_progression.py tests/test_melee_progression.py`
  6. **Concurrency:** CP3 Wave 2 (parallel with CP3-D, after Wave 1).

- **Task CP3-D (`validate_item` Socket-Cap/Quality/Rune/Anoint Legality, Charm Implicit Fix & Gauntlet Verifier Split)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/lua/api/crafting.lua` (keep `<= 260L`)
     - `tests/gauntlet_checks.py` (new, `<= 350L`)
     - `tests/test_gauntlet_builds.py` (refactor to import from `tests/gauntlet_checks.py`, shrink from `390L` to `<= 260L`)
     - `tests/test_crafting_legality.py` (new, `<= 260L`)
     - `.rehab/defects/crafting-legality-charms.json` (new)
  2. **Change:**
     - `crafting.lua`:
       - Exempt base-innate Charm implicit `mod.extra` in `roundtrip()` (`parsed.base.charm and isImplicit and mod.line == parsed.base.implicit`).
       - Add `socketCap(base)` (`2` for Body Armour/Trap/2H, `1` for 1H/Shield/Focus/Helmet/Gloves/Boots, `0` otherwise).
       - In `validate(args)` for `raw`: keep `status="unknown", valid=None` on uncrafted / `Corrupted` / `Mirrored` / `Sanctified` / `{custom}` / `fractured` / `desecrated` / `buffModLines` (`test_crafting.py:83-85`); enforce `quality == 0` on Charms and `0..20` integer on gear; enforce `#item.sockets <= socketCap(item.base)`; verify raw `Prefix:`/`Suffix:` count parity; validate legal `Rune:` entries via `GetValidRunesForItem` and Amulet `{enchant}Allocates <notable>` via `U.build().spec.tree.notableMap[notable:lower()]`; compare normalized `explicitModLines` & `implicitModLines` against `make(...)` (keeping exact `result.raw ~= raw` when `quality == 0 and #sockets == 0 and #runes == 0 and #enchants == 0`, preserving `test_crafting.py:75-91` 100%).
     - `tests/gauntlet_checks.py` + `tests/test_gauntlet_builds.py`:
       - Move helpers into `tests/gauntlet_checks.py` (`<= 350L`) and re-export in `tests/test_gauntlet_builds.py` (`<= 260L`).
       - Add zero-trailing-whitespace `[ \t]+$` check on `.xml` lines in `validate_gauntlet_xml` (all 8 Batch 1 XMLs already pass!).
       - Add `damage_audit()["auditInvariants"]` validation into `validate_gauntlet_xml`: ALWAYS hard-fail on `unlock_constraint_violation` and `meta_socket_limit_exceeded` (all 8 Batch 1 XMLs already pass!), and accept `strict_audit: bool = False` (default `False` until CP4-E flips to `True`) to hard-fail on `orphaned_mechanic` and `unsupported_default_attack` — with synthetic tests in `tests/test_gauntlet_builds.py` proving ALL 4 invariant rejections + trailing-whitespace rejection!
  3. **Exemplar:** `src/pob2_mcp/lua/api/crafting.lua:1-177`, `tests/test_crafting.py:1-91`, `tests/test_gauntlet_builds.py:1-390`.
  4. **Pitfalls:** NEVER touch `tests/test_crafting.py`! Keep `validate_item(**spec) == craft_item(**spec)` identical. Keep BOTH `tests/gauntlet_checks.py` and `tests/test_gauntlet_builds.py` `<= 350L`.
  5. **Proof command:** `python -m pytest -q tests/test_crafting_legality.py tests/test_crafting.py tests/test_gauntlet_builds.py`
  6. **Concurrency:** CP3 Wave 2 (parallel with CP3-A, after Wave 1).

### 8.4 CP3 Mutation Proof Matrix (AC7–AC10)
| AC | Test File & Case | Exact 1-Line Deliberate Mutation | Expected Failure on Mutation |
|---|---|---|---|
| **AC7** | `tests/test_endgame_stages.py::test_multi_endgame_and_quest_points` | In `toolset_generate.py`, bypass `endgame_tiers` branch (`if False and endgame_tiers:`) OR in `passives.lua`, ignore `args.includeQuestPoints`. | Multi-endgame stage count (`10` / `9` vs `7`) or L90 `113`-point quest budget assertion fails. |
| **AC8** | `tests/test_attribute_realism.py::test_post_passive_upgrade_and_attr_budget` | In `attribute_budget.lua`, bypass support `+5` overhead or travel-node `ReplaceNode` flex (`if false then`), OR in `optimize.lua`, remove `(base.req.level or 0) > level` check. | Attribute deficit/travel-flex test or over-level base rejection assertion fails. |
| **AC9** | `tests/test_audit_invariants.py::test_audit_invariants_and_trap_combat` | In `audit_invariants.lua`, bypass `meta_socket_limit_exceeded` or `unlock_constraint_violation` check (`if false then`), AND in `combat_skills.lua`, bypass paired trap cooldown check (`if false then`). | Meta 6-gem rejection / `Master of the Arena` violation / `Fire Trap` CD-gated DPS assertion fails. |
| **AC10** | `tests/test_crafting_legality.py::test_charm_craft_and_socket_cap_validation` | In `crafting.lua`, bypass `socketCap` check (`if false then`) OR remove Charm `mod.extra` exemption. | 2-socket 1H Dagger rejection (`status == "invalid"`) or `Thawing Charm` `craft_item` test fails. |

### 8.5 CP4 Tasks (Session 4 — Fresh Isolated Lead After CP3 Commit & Handoff; 7 Dispatches <= 8 Cap, 3 Disjoint Waves)
- **CP4 Wave 1 (5 Parallel, 100% File-Disjoint — ZERO touches to `SCOREBOARD.md`, `ledger.json`, or `tests/`):**
  - **CP4-A1 (`docs/gauntlet/builds/duelist/*` ONLY):** Remediate the 4 Duelist Batch 1 **Invariant #2 (`orphaned_mechanic`)** & **Invariant #4 (`unsupported_default_attack`)** findings (`charged_slash_bastion`: replace `Blistering Sandstorm` + support `Sword Slash`; `cyclone_vaal_honourbound`: replace `Knight of Chitus` & `Material Solidification` + support `Sword Slash`; `brinerot_cyclone_charged_slash`: resolve `Knight of Chitus` + support weapon default attacks; `perforate_blood_loss_bleed`: replace `Rage on Ignite` & `Scavenged Plating` + support weapon default attacks), re-verify `0` warnings / `0` `auditInvariants` / `0` trailing whitespace, update reports cleanly.
  - **CP4-A2 (`docs/gauntlet/builds/shadow/*` ONLY):** Remediate Shadow Batch 1 **Invariant #2** & **Invariant #4** (`cobra_lash_spectral_impale`: fix orphaned Blind passives & `Whirling Blades` `Blindside` + support weapon default attacks; `blade_of_night_crit_assassin`, `viper_strike_poison_assassin`, `fire_trap_detonator_ward`: serialize & support usable weapon-granted default attacks), re-verify `0` warnings / `0` `auditInvariants` / `0` trailing whitespace, update reports cleanly.
  - **CP4-B (`docs/gauntlet/builds/warrior/titan/*` ONLY):** 2 distinct L1->Endgame builds (e.g., Slam/Aftershock `Earthquake`/`Rolling Slam` Giant's Blood + Heavy-Stun / Ancestral Slam archetype — finalized via real YouTube/community research, V1->V2->V3, `0` warnings, `0` `auditInvariants`).
  - **CP4-C (`docs/gauntlet/builds/warrior/warbringer/*` ONLY):** 2 distinct L1->Endgame builds (e.g., `Ancestral Warrior Totem` / `Shockwave Totem` + Warcry / `Seismic Cry` Armour-Break Block archetype — finalized via real YouTube/community research, V1->V2->V3, `0` warnings, `0` `auditInvariants`).
  - **CP4-D (`docs/gauntlet/builds/warrior/smith_of_kitava/*` ONLY):** 2 distinct L1->Endgame builds (e.g., `Smith's Masterwork` `Rarity: NORMAL` Body Armour + `Armour-to-Elemental` / `Fire Spell on Hit` + `Manifest Weapon` / `Temper Weapon` archetype — finalized via real YouTube/community research, V1->V2->V3, `0` warnings, `0` `auditInvariants`, documenting PoB2's `Armour-to-Elemental` caveat via `damage_audit.engineGaps`).
- **CP4 Wave 2 (Serial — Dispatch 6 of 7):**
  - **CP4-E (`docs/gauntlet/SCOREBOARD.md`, `docs/gauntlet/ledger.json`, `tests/gauntlet_checks.py`, `tests/test_gauntlet_builds.py` ONLY — Dynamic Amendment):** Flip `strict_audit=True` as default in `tests/gauntlet_checks.py` (updating `_build_synthetic_xml` default `support_default: bool = True` so synthetic clean XML sockets a support into `Sword Slash` default attack), update `tests/test_gauntlet_builds.py:121-127` to pass explicit `strict_audit=False` on the opt-out assertion and `support_default=False` on the `unsupported_default_attack` rejection assertion (strengthening the suite to verify default `strict_audit=True` rejects both defects without weakening any check), aggregate Batch 1 retrofit + all 6 Batch 2 Warrior builds (14 builds total) into `SCOREBOARD.md` and `ledger.json`, verify `pytest -q tests/test_gauntlet_builds.py` passes `100%`.
- **CP4 Wave 3 (Serial Read-Only — Dispatch 7 of 7):**
  - **CP4-F (Independent Clean-Context Blind Evaluator):** Independently verify all 14 builds (`8` Batch 1 + `6` Batch 2), `0` warnings, `0` `auditInvariants`, `0` illegal items/sockets/trailing-whitespace, exact Pinnacle parity, and `Reported - Blind <= 0.75` on every axis -> **`VERDICT: PASS`** (if `FAIL`, hand off cleanly to Session 4B Lead rather than exceeding 8 dispatches!), then run full CP4 verification gates and path-scoped CP4 commit.

### 8.6 Phase 2 Checkpoints & Verification Commands (Run Separately in PowerShell)
- **Session 3 — CP3 (Wave 1 `CP3-B || CP3-C`, Wave 2 `CP3-A || CP3-D` -> audit diffs & mutation proofs -> verify -> commit CP3):**
  1. `python -m compileall -q src`
  2. Full disjoint-shard `pytest` across ALL test files (all 235 existing + all 4 new CP3 test suites, target `0` skips)
  3. `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`
  4. `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`
  5. `python -IB tools/rehab/verify_changes.py --fix --audit-defects`
  6. `python -IB tools/rehab/check_continuity.py`
  7. Path-scoped `git add -- <explicit-CP3-files>` + commit; log SHA & evidence in `plan.md`; hand off cleanly to Fresh Isolated Lead for Session 4 (CP4).
- **Session 4 — CP4 (Wave 1 `CP4-A1/A2/B/C/D`, Wave 2 `CP4-E`, Wave 3 `CP4-F` Blind Evaluator -> verify -> commit CP4):**
  1. Same 6 verification gates (`verify_changes.py --audit-defects`, without `--fix` unless a new defect record is added) + `tests/test_gauntlet_builds.py` covering all 14 builds with `strict_audit=True`.
  2. Path-scoped commit + handoff to Batch 3 (Witch: `Infernalist`, `Blood Mage`, `Lich`, `Abyssal Lich`).

### 8.7 Phase 2 Cold Plan Review Resolutions (Binding)
Independent cold review audited Section 8 against `src/pob2_mcp/*`, `tests/*`, `docs/gauntlet/*`, and `vendor/PathOfBuilding-PoE2` (`v0.26.0`) and returned **9 [BLOCKING]** + **5 [ADVISORY]** findings, ALL resolved directly in Sections 8.2–8.6 above:
1. **[B1 Resolved]** Fixed `ViperStrikePlayer` (`statSets[1].stats` sets `showAverage`, non-channel/non-stage `TotalDPS + TotalDotDPS` fallback), fixed paired trap `throwOut` retrieval (`GlobalCache.cachedData.MAIN[cacheSkillUUID(...)]` / `CALCULATOR` env pass — NEVER `throwSkill.output`), and intercepted paired traps before `if full <= 0` + inside `uncertain()`.
2. **[B2 Resolved]** Pinned exact 12 `(act, area_level, points)` tuples from `QuestRewards.lua` in both Python and Lua (fixing `L62=22` vs `L64=24`), ensured `90 < target_level < 95` lands on final endgame stage `level = target`, pinned cumulative `expectedPenalties` & `isEndgame`, and capped `Progression.points <= 123`.
3. **[B3 Resolved]** Required `spec:GetAttributeIndexForNodeId` + `SwitchAttributeNode` + immediate `ReplaceNode` (matching `ImportTab.lua:986-991`) so live `Str`/`Dex`/`Int` update immediately.
4. **[B4 Resolved]** Fixed `support_guard.lua` to inspect `build.data.skills[support.additionalGrantedEffectId1]` targeting verified padder/zeroer supports (preserving `Bursting Plague`), clarified `tags.trigger` pre-filter test surface (`gems_supports`/`trapReason`/`gems_apply`), and gated trap speed supports on `levels[1].cooldown > 0` (exempting `Weaver's Trap`).
5. **[B5 Resolved]** Scoped `orphaned_mechanic` to all-lines-orphaned passives + `Knight of Chitus` (explicitly exempting multi-purpose `Blinding Strike` and Smith of Kitava's `Support Straps`), scoped `unsupported_default_attack` to active weapon-set attack/parry groups with `>= 1` compatible support (excluding defensive-only `Raise Shield`), and noted synthetic fixture support update on `strict_audit=True`.
6. **[B6 Resolved]** Switched Amulet anoint verification to `U.build().spec.tree.notableMap[notable:lower()]`, added raw `Prefix:`/`Suffix:` count parity, and enforced `quality == 0` on Charms.
7. **[B7 Resolved]** Sequenced CP3 into **2 clean 2-worker waves** (Wave 1 `CP3-B || CP3-C`, Wave 2 `CP3-A || CP3-D`) so every Wave 2 proof command and 1-line mutation proof runs with all dependencies on disk.
8. **[B8 Resolved]** Added explicit **Cross-Worker Interface Contracts** pinning `POBMCP.attributeBudget`, `POBMCP.upgradeBases` rollback/schema guarantees, `progression.lua:20` `row.itemLevel`, and `damage_audit()["auditInvariants"]` schema/enum codes.
9. **[B9 Resolved]** Fixed mislabelled `"Invariant 1 & 3"` -> `"Invariant #2 (orphaned_mechanic) & Invariant #4 (unsupported_default_attack)"`, enumerated all 5 Batch 1 defects verbatim, and structured CP4 into 3 clean 100%-disjoint waves (`7` dispatches `<= 8` cap).
10. **[A1–A5 Resolved]** Added `SLOP-003` anti-duplication reminders, `Smith of Kitava` `NORMAL` Body Armour + `Armour-to-Elemental` caveat notes, strengthened `CP3-A`/`CP3-B` proof commands (`test_support_search.py`, `test_full_progression.py`, `test_melee_progression.py`), added `damage_audit()` unconditional restore + `loadout_weapon_set(weaponSet=2)` regression test, and clarified `CP4` `--audit-defects` flag & optional `ascendancyName`.

### 8.8 Session 3 — Checkpoint 3 (CP3) COMPLETE (Base `7e0bc44`, 4 Disjoint Workers + 1 Surgical Follow-Up = 5 Dispatches <= 8 Cap)
- **Files delivered (26 CP3 implementation/test/defect files + `plan.md`, ALL strictly `<= 400L`):**
  - `CP3-B`: `src/pob2_mcp/lua/api/weapon_profiles.lua` (209L), `src/pob2_mcp/lua/api/attribute_budget.lua` (256L), `src/pob2_mcp/lua/api/equipment.lua` (382L), `src/pob2_mcp/lua/api/gems.lua` (372L), `src/pob2_mcp/lua/api/optimize.lua` (315L), `tests/test_attribute_realism.py` (328L), `.rehab/defects/attribute-basetype-realism.json` (24L)
  - `CP3-C`: `src/pob2_mcp/lua/api/audit_invariants.lua` (279L), `src/pob2_mcp/lua/api/damage_audit.lua` (130L), `src/pob2_mcp/lua/api/support_guard.lua` (231L), `src/pob2_mcp/lua/api/combat_skills.lua` (96L), `src/pob2_mcp/lua/api/combat.lua` (384L), `tests/test_audit_invariants.py` (258L), `.rehab/defects/build-audit-invariants.json` (24L)
  - `CP3-A`: `src/pob2_mcp/toolset_generate.py` (370L), `src/pob2_mcp/toolset_assembly.py` (143L), `src/pob2_mcp/lua/api/generate.lua` (150L — defers `POBMCP.upgradeBases` when `args.deferOptimization == true` and runs it in `generate_finish` after `lockedSlots` are finalized), `src/pob2_mcp/lua/api/progression.lua` (133L), `src/pob2_mcp/lua/api/passives.lua` (301L), `tests/test_endgame_stages.py` (263L), `.rehab/defects/multi-endgame-stages.json` (24L)
  - `CP3-D`: `src/pob2_mcp/lua/api/crafting.lua` (250L), `tests/gauntlet_checks.py` (347L), `tests/test_gauntlet_builds.py` (139L), `tests/test_crafting_legality.py` (148L), `.rehab/defects/crafting-legality-charms.json` (22L)
- **Verification gates (all green):**
  - `python -m compileall -q src`: **PASS** (`exit 0`)
  - Full pytest suite (6 disjoint shards covering ALL 69 test files = 248 collected tests, plus post-fix `generate.lua` re-verification): **248 passed, 0 failed, 0 skipped** (Shard 1: 17, Shard 2: 58, Shard 3: 15, Shard 4: 31, Shard 5: 55, Shard 6 re-run: 72; plus 13/13 re-run on `test_endgame_stages.py` + `generate_finish` offer tests)
  - `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`: **PASS (`0 error(s)`)**
  - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`: **PASS (`0 error(s)`)**
  - `python -IB tools/rehab/verify_changes.py --fix --audit-defects`: **PASS (`26 changed paths, 0 failures`, all 4 CP3 defect records valid with distinct `root_cause` and verified LF `sha256`)**
  - `python -IB tools/rehab/check_continuity.py`: **PASS (`controls: 40, routes: 22, skills: 2`)**
  - `vendor/PathOfBuilding-PoE2`: **clean**; `.rehab-baseline.json`: **unchanged (empty)**; `src/pob2_mcp/lua/api/util.lua`: **untouched (398L)**.
- **One-line mutation proofs verified (all 7 deliberate 1-line faults failed target assertions and restored byte-exact):**
  - `AC7` (`toolset_generate.py:50` `endgame_tiers` bypass -> `7 == 9` fail; `passives.lua:33` `includeQuestPoints` bypass -> `PobError: points must be an integer from 0 to 11`)
  - `AC8` (`attribute_budget.lua:124` `ReplaceNode` bypass -> `assert False is True` on live travel-node flex)
  - `AC9` (`audit_invariants.lua:176` `unlock_constraint_violation` bypass -> `'Master of the Arena' in {}` fail; `combat_skills.lua:60` paired trap CD bypass -> `KeyError: 'cooldown'` / `sustainedDPS = 0`)
  - `AC10` (`crafting.lua:197` `socketCap` bypass -> `assert 'valid' == 'invalid'` on socketed Charm; `crafting.lua:5` `isCharmImplicit` bypass -> `PobError: Unsupported PoB modifier 'Used when you become Frozen'.`)
- **Handoff Notes for Session 4 (CP4 Fresh Isolated Lead):**
  - All 8 Batch 1 XMLs already pass `validate_gauntlet_xml(..., strict_audit=False)` (`0` trailing whitespace, `0` `unlock_constraint_violation`, `0` `meta_socket_limit_exceeded`, `0` `damage_audit() -> loadout_weapon_set(2)` warnings).
  - Exact Batch 1 `orphaned_mechanic` hits detected by `audit_invariants.lua` for `CP4-A1`/`CP4-A2`: `charged_slash_bastion` (`Blistering Sandstorm`), `cyclone_vaal_honourbound` (`Knight of Chitus` + anointed `Material Solidification`), `brinerot_cyclone_charged_slash` (`Knight of Chitus`), `perforate_blood_loss_bleed` (`Rage on Ignite` + `Scavenged Plating`), and `cobra_lash_spectral_impale` (Blind passives `1894`/`5988`/`27091`/`38459`/`61373` + `Blindside`), plus `unsupported_default_attack` across weapon default attacks (`Raise Shield` already excluded). Once `CP4-A1`/`CP4-A2` remediate Batch 1 and `CP4-B..D` deliver the 6 Batch 2 Warrior builds, `CP4-E` flips `strict_audit=True` default in `tests/gauntlet_checks.py` (updating its synthetic clean XML fixture to socket a support into `Sword Slash`).

### 8.9 Session 4 — Checkpoint 4 (CP4) COMPLETE & BLIND-VERIFIED (`VERDICT: PASS`; Base `424dc04`; 7 Dispatches Across 3 Waves `<= 8` Cap)
- **Dispatches Executed (100% file-disjoint, zero stray/protected edits, `vendor/PathOfBuilding-PoE2` clean, `.rehab-baseline.json` unchanged):**
  - **Wave 1 (5 parallel file-disjoint workers):**
    - `CP4-A1` (`docs/gauntlet/builds/duelist/*`, 8 files): Retrofitted all 4 Duelist builds (`51/51` loadout × populated WS combinations clean, `0` warnings, `0` `auditInvariants`, `0` trailing WS): `charged_slash_bastion` (`Blistering Sandstorm` -> `Armed to the Teeth` + `24912` socket + supported `Sword Slash`; `39,932.3` Pin, `7.13`, `7` gaps), `cyclone_vaal_honourbound` (`Knight of Chitus` -> `Sturdy Metal`, `Material Solidification` -> `Dangerous Blossom`, supported `Sword Slash`; `36,005.1` Pin, `6.95`, `7` gaps), `brinerot_cyclone_charged_slash` (`Knight of Chitus` -> `Emboldened Avatar`, supported `Sword Slash` & `Parry`; `30,882.7` Pin, `6.50`, `9` gaps), `perforate_blood_loss_bleed` (`Rage on Ignite` -> active `Arena Ruby` `24912`, `Scavenged Plating` -> `Defiance Banner`, supported `Sword Slash` & `Parry`; `213,583.9` Pin, `6.77`, `11` gaps).
    - `CP4-A2` (`docs/gauntlet/builds/shadow/*`, 8 files): Retrofitted all 4 Shadow builds (`43/43` loadout × populated WS combinations clean, `0` warnings, `0` `auditInvariants`, `0` trailing WS) using PoB2's native `removed="true"` `removedSocketGroupList` cache for 9-group-safe default attacks: `cobra_lash_spectral_impale` (`Dagger Stab` + `Surprise Attack` active Blind producer across WS1/WS2 L25..L90 resolving all 5 Blind passives & `Blindside`, supported `Parry`; `28,066.9` Pin, `6.65`), `blade_of_night_crit_assassin` (supported `Dagger Stab` & `Parry`; `23,127.0` Pin, `6.93`), `viper_strike_poison_assassin` (reallocated 3 WS2-orphaned Shield/Parry leaves to universal EV/Deflect nodes + supported `Dagger Stab` & `Parry`; `45,643.2` Unc / `59,284.9` Cur Pin, `6.97`), `fire_trap_detonator_ward` (supported `Shrapnel Trap`, `Dagger Stab`, `Parry`, preserving verified CD-gated DPS & all `Thawing Charm` implicits; `83,696` Unc / `131,263` Cur Pin, `7.05`).
    - `CP4-B` (`docs/gauntlet/builds/warrior/titan/*`, 4 files): Built 2 disjoint V1->V2->V3 Warrior — Titan builds: `sunder_earthbreaker_titan` (2H Blood Magic `Sunder`, `83,498.3` Pin, `4,592` Life, `7,041` Phys MaxHit, **`7.42`**) and `giants_blood_stampede_bastion` (Giant's Blood 2H Mace + `52%` Block Tower Shield `Stampede`, `91,196.3` Pin, `3,432` Life, `5,897` Phys MaxHit, **`7.42`**).
    - `CP4-C` (`docs/gauntlet/builds/warrior/warbringer/*`, 4 files): Built 2 distinct V1->V2->V3 Warrior — Warbringer builds: `ancestral_sunder_totem_warbringer` (`Ancestral Warrior Totem` `Sunder` `<= 5` non-meta gems + `Answered Call`/`Wooden Wall`, `188,931.1` 1-Totem Pin, `3,657` Life, **`7.23`**) and `shield_wall_fortress_warbringer` (`Shield Wall` + `75%` all-hit Block `Renly's Training`/`Turtle Charm` + zero-CD Warcries, `96,794.2` Pin, `3,828` Life, **`7.32`**).
    - `CP4-D` (`docs/gauntlet/builds/warrior/smith_of_kitava/*`, 4 files): Built 2 distinct V1->V2->V3 Warrior — Smith of Kitava builds with legal `Rarity: NORMAL` `Smith's Masterwork` Body Armours (`<= 2` sockets, valid runes, `0` custom mods, transparent `Armour-to-Elemental` gap): `sunder_tempered_forge` (2H Blood Magic `Sunder` + `Temper Weapon`, `155,648.7` Pin, `3,739` Life, `83/83/83/75%` res, **`7.50`**) and `shield_wall_forged_bastion` (1H+Shield `52%` Block `Shield Wall` + `Avatar of Fire` + `Fire Spell on Hit` `5/5` non-meta gems, `88,376.9` Pin, `3,293` Life, `86/86/86/75%` res, **`7.43`**).
  - **Wave 2 (`CP4-E`, 4 files):** Flipped `strict_audit: bool = True` and `_build_synthetic_xml(..., support_default: bool = True)` defaults in `tests/gauntlet_checks.py` (`347L`), updated opt-out/default assertions in `tests/test_gauntlet_builds.py` (`139L`), and aggregated all 14 builds (`7/27` ascendancies completed) into `docs/gauntlet/ledger.json` & `docs/gauntlet/SCOREBOARD.md` with `14/14` exact parity & `42/42` exact 6-axis means.
  - **Wave 3 (`CP4-F`, Read-Only Fresh Clean-Context Blind Evaluator):** Returned **`VERDICT: PASS`** across all 5 checks (`5 passed, 0 skipped` on `tests/test_gauntlet_builds.py`; `14/14` XMLs & `98/98` loadouts with `0` warnings, `0` `auditInvariants` across ALL loadouts/WS, `0` illegal items/sockets/req-levels/trailing-WS/redirects; `14/14` live Pinnacle parity & factual prose match; **`0/72` inflated axes** across all 6 Batch 2 Warrior builds [max delta `+0.30 <= 0.75`] and all 6 retrofitted Batch 1 builds [max delta `+0.40 <= 0.75`]; `vendor` clean & baseline unchanged).
- **CP4 Verification Gates (All Green):**
  - `python -m compileall -q src`: **PASS** (`exit 0`)
  - `python -m pytest -q tests/test_gauntlet_builds.py tests/test_audit_invariants.py tests/test_crafting_legality.py tests/test_endgame_stages.py tests/test_attribute_realism.py`: **17 passed, 0 failed, 0 skipped** (`340.88s`)
  - `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`: **PASS (`0 error(s)`)**
  - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`: **PASS (`0 error(s)`)**
  - `python -IB tools/rehab/verify_changes.py --audit-defects`: **PASS (`33 changed paths, 0 failures`)**
  - `python -IB tools/rehab/check_continuity.py`: **PASS (`controls: 40, routes: 22, skills: 2`)**
- **CP4 Commit SHA:** `91e5cf9` (`33` explicit path-scoped files committed, working tree clean, `7/27` ascendancies / `14` builds passing `strict_audit=True` default).

---

## 9. Phase 3 Amendment — CP5 (MCP Round 3: Witch/Minion/Caster Fixes) & CP6 (Batch 3 Witch Gauntlet: 4 Ascendancies, 8 Builds)

### 9.1 Updated Baseline Snapshot (at `91e5cf9`)
- Branch `feat/ascendancy-build-gauntlet` at `91e5cf9`, clean working tree, `vendor/PathOfBuilding-PoE2` clean at `v0.26.0`, `.rehab-baseline.json` empty.
- Passing tests: **248 passed, 0 failed, 0 skipped** (`strict_audit=True` active across all 14 Batch 1–2 disk XMLs).
- `SLOP-002` (`<= 400L`) headroom for CP5 targets:
  - `src/pob2_mcp/lua/api/passives.lua`: `301L` (`99L` margin)
  - `src/pob2_mcp/lua/api/gems.lua`: `372L` (`28L` margin -> extract `gem_compat.lua` `<= 90L`, keeping `gems.lua <= 370L`!)
  - `src/pob2_mcp/lua/api/gaps.lua`: `219L` (`181L` margin)
  - `src/pob2_mcp/lua/api/support_guard.lua`: `231L` (`169L` margin)

### 9.2 Phase 3 Binary Acceptance Criteria (AC13–AC15)
- **AC13 (Blood Mage `isFreeAllocate`, Abyssal Lich `replace` Ascendancy Routing, Secondary Granted Effects & Minion Support Ranking):**
  - `passives.lua`:
    - Fold tree-native free-allocate nodes (`node.isFreeAllocate and not node.isGrantedPassive`, e.g., Blood Mage `Sanguimancy [8415]`, Smith of Kitava `Smith's Masterwork [9988]`) directly into `ordinary(node)` so `route`, `passives_search`, `candidates`, `allocate`, `refund`, `nodes`, and `result.nodes` stay consistent while keeping item-granted `isGrantedPassive` nodes excluded.
    - Add `paidCost(path)` counting only `not step.isFreeAllocate` steps; use `paidCost(path)` in `passives_search`, `allocate`, and `candidates` (pre-filtering `node.pathDist <= math.min(available + 1, 8)` then checking `paidCost(path) <= math.min(available, 7)` so Stage-3 Blood Mage `available == 2` reaches 2-pt notables through `Sanguimancy [8415]` whose `pathDist == 3`!), and divide by `math.max(candidate.cost, 1)` in `bestPath()` to prevent `0/0 = NaN` on `0`-cost free nodes.
    - Add `sameAscendancy(spec, node)` checking `node.ascendancyName == spec.curAscendClassBaseName or (spec.curAscendClass and node.ascendancyName == spec.curAscendClass.replace)` at `passives.lua:51` so `Abyssal Lich` (`replace="Lich"`, whose `spec.nodes` retain `ascendancyName == "Lich"` after `ReplaceNode`) works cleanly in `passives_search`, `candidates`, and `passives_apply`.
  - `gem_compat.lua` (new `<= 90L`, loaded by `gems.lua` so `gems.lua` stays `<= 370L` under `SLOP-002`!):
    - `activeEffects(gem)` iterates `gem.grantedEffectList` with PoB2's exact guard (`CalcSetup.lua:2352`: `eff and not eff.support and not eff.hideFromSideBar and eff.statSets and eff.statSets[1]`), safely ignoring `nil` command-skill entries (all 6 `Skeletal *` gems) and `support = true` meta entries (`Blasphemy`, `Cast on Critical`, `Spell Totem`, `Ancestral Warrior Totem`, `Pounce`, `Weaver's Trap`) so `test_skill_matrix.py` never crashes.
    - `compatible(active, support, limit)` checks `calcLib.canGrantedEffectSupportActiveSkill` across every valid effect in `activeEffects(active)` (unlocking `Dark Effigy` -> `DarkEffigyProjectilePlayer` +107 supports, `Grim Feast`, `Blink`, `Convalescence`).
    - `supportsApplied(group, activeGem, supportGem)` / `describe()` / `optimise()` gather all `activeSkill` entries in `env.player.activeSkillList` matching `skill.socketGroup == group` whose `activeEffect.grantedEffect` is in `activeEffects(activeGem)`, verifying the primary isn't disabled and accepting a support if it attaches to *any* of those group active skills.
    - `priority(active, support)` maps lowercase `gem.tags` strings to `SkillType` integer constants (dynamic `SkillType` lower-key map + aliases `chaining = SkillType.Chains`, `channelling = SkillType.Channel`, `totem = SkillType.SummonsTotem`, `curse = SkillType.AppliesCurse`, `trap = SkillType.ThrowsTrap`) ONLY when `active.tags.minion` is true (matching against `active.grantedEffect.minionSkillTypes`) OR when `#activeEffects(active) > 1` (matching against secondary effects' `skillTypes`), unlocking 63–84 dropped Minion supports (`Skeletal Arsonist`/`Sniper`/`Frost Mage`/`Reaver`) and secondary-effect supports while keeping non-minion single-effect rankings (`Earthquake`, `Lightning Arrow`, `Spark`, `Perforate`) **100% identical**!
- **AC14 (Caster/Witch/Sorceress Engine-Gap Detectors & Redundant Penetration Guard):**
  - `gaps.lua` extends `M.inspect(build, env)` (preserving `clean_gaps == []` on Warrior `Earthquake` in `tests/test_engine_gaps.py:106` and Smith of Kitava node `49340` in `tests/test_audit_invariants.py:136`!) to detect:
    1. `defence_or_companion_caveat` (`kind = "phased_form_recoil"`): Chronomancer `Phased Form [28153]` parsed `30% less Damage Taken` without its delayed 30% recoil, inflating PoB2 Max Hits by `1.43x`.
    2. `defence_or_companion_caveat` (`kind = "phylactery_jewel_effect"`): Lich/Abyssal Lich `Crystalline Phylactery [17788]` `100% increased Effect of Socketed Jewel` fails to parse (`SocketedJewelEffect == 0`, jewel applies at `1x` instead of `2x`). *(Note: both `[28153]` and `[17788]` also fire existing `unparsed_passive`; tests filter by `code == "defence_or_companion_caveat"` and `detail["kind"]`.)*
    3. `unmapped_skill_stat` scan across enabled non-main tree-granted active skills (`group.source` starting with `"Tree:"`, e.g., `Pyromantic Pact`, `Covenant of Beidat` / `Covenant of Ghorr` / `Covenant of K'Tash`, `Abyssal Apparition`), skipping `*_display_*` AND an explicit `ENGINE_META_STATS` ignore set (`base_deal_no_damage`, `base_deal_no_damage_over_time`, `skill_desired_amount_override`, `skill_specific_stat_description_mode`, `is_area_damage`, `base_is_projectile`, `movement_speed_acceleration_+%_per_second_while_performing_action`, `movement_speed_while_performing_action_locked_duration_%`, `demon_transformation_cooldown_does_not_tick`) so working `Demon Form` & `Fire Spell on Hit` stay clean.
    4. `penetration_floor_caveat` (`severity = "medium"`): when an attached support on `mainSkill` grants `base_penetrate_elemental_resistances_%`, reads elemental hit averages from `out = output.Minion or output` via `eleHit(out, ele) = (out[ele.."HitAverage"] or 0) + (out.MainHand and out.MainHand[ele.."HitAverage"] or 0) + (out.OffHand and out.OffHand[ele.."HitAverage"] or 0)` (NEVER nonexistent `FireAverage`), and computes enemy elemental resistance from `env.enemyDB` (`CalcOffence.lua:829-841`) vs `minPen = skillModList:Sum("BASE", cfg, ele.."PenetrationMinimum", "ElementalPenetrationMinimum")` (default `0`). Fires ONLY when all 3 `eleHit == 0` OR every element with `eleHit > 0` has `enemyRes <= minPen`.
  - `support_guard.lua`: in `checkTrap(active, support)`, flags `Elemental Penetration` (`base_penetrate_elemental_resistances_%`) when `active.tags` has NO elemental tag (`not fire and not cold and not lightning and not elemental`, e.g., pure Chaos `Essence Drain`, pure Phys `Bone Cage`), verified via `gems_supports` (`trap` field) and `gems_apply` (non-blocking warning, preserving explicit `Avatar of Fire` conversion builds), while leaving elemental skills (`Spark`, `Fireball`, `Lightning Arrow`) unflagged.
- **AC15 (CP6 — Batch 3 Witch Gauntlet: 4 Ascendancies, 8 Consolidated L1->Endgame Builds):**
  - Deliver 2 genuinely distinct, video-researched, V1 -> V2 -> V3 builds for EVERY Witch ascendancy (**`Infernalist`**, **`Blood Mage`**, **`Lich`**, **`Abyssal Lich`** — 8 builds total under `docs/gauntlet/builds/witch/<ascendancy>/`), bringing gauntlet completion to **`11/27` ascendancies, `22` builds**:
    - All 8 XMLs pass `tests/test_gauntlet_builds.py` under `strict_audit=True` (`characterLevelAutoMode="true"`, exact `L1..L90` auto-levels, `0` warnings and `0` `auditInvariants` across ALL loadouts & populated weapon sets, `0` trailing whitespace, 100% native `Crafted: true` legal rare/magic items & jewels, non-corrupted Artificer socket caps, `L90 Endgame` `enemyIsBoss="Pinnacle"`, capped `>= 75/75/75/75%` resists, `0` non-charm `mod.extra` [AVOID `Dark Staff`!], `0` `vertexaisearch` URLs).
    - Respect verified Witch PoB2 `v0.26.0` ground truth:
      - **Infernalist:** `Demon Form` does NOT disable weapons (`10` max stacks default = `+30%` more Spell Dmg, `185.3 Life/s` degen at L20); `Beidat's Hand`/`Will`/`Gaze` reserve `33%` Life cleanly; `Loyal Hellhound` is a reviving demon minion (no `Companion` tag); if allocating `Infernal Covenant [18158]` (`isMultipleChoiceVariant=true`), emit `<VariantOverride nodeId="18158" effectId="..."/>` (`60556` Beidat / `14424` Ghorr / `10155` K'Tash) and document unmapped `Covenant of Beidat/Ghorr/K'Tash` & `Pyromantic Pact` honestly via `engineGaps`. For Minion builds (`Skeletal Arsonist`/`Sniper`/`Frost Mage`/`Reaver`), report honest native `Minion` `FullDPS` / `CombinedDPS` per minion and total count transparently alongside `combat_report`'s documented `sustainKnown=false` Minion survival caveat.
      - **Blood Mage:** `Sanguimancy [8415]` is `0` Asc pts (4 full 2-pt branches!), `Sunder the Flesh [26383]` (`15%` base Spell Crit) + `Crimson Power [31223]` (`100%` Body ES -> Max Life) + `Vitality Siphon [23416]` (`20%` Spell Life Leech) + `Grasping Wounds [56162]` (`25%` Hit Life Loss over 4s). Solve `LifePerSecondCost` honestly with real `NetLifeRegen` (for verified 100% passive `combat_report` sustain) while documenting Vitality Siphon leech & Life Remnants separately!
      - **Lich:** `Soulless Form [33570]` + `Eternal Life [28431]` (`1.111x` ES hit pool; **NEVER** add `LifeCost > 0` or PoB2 emits `EternalLifeWarning`!). `Necromantic Conduit [26085]` (`5%` Max Mana/s degen) + `Blackened Heart [2877]` (`Unholy Might`) pairs cleanly with `Soulless Form` (`6%` Max Life/s Mana Regen). On `Essence Drain`, ALWAYS select `statSetIndex="2"` (`Damage over Time`) and set `Contagion` `includeInFullDPS="false"`! If allocating `Crystalline Phylactery [17788]`, document PoB2's `1x`-vs-`2x` jewel-effect gap transparently.
      - **Abyssal Lich:** Uses `isSwitchable=true` options on Lich base node IDs — XML `<Spec nodes="...">` MUST ALWAYS use the **base Lich node IDs** (`26085` = `Umbral Well`, `2877` = `Unwilling Offering`, `23352` = `Rupture the Flesh`, `2516` = `Steward of Kulemak`, plus shared `33570` `Soulless Form`, `28431` `Eternal Life`, `17788` `Crystalline Phylactery`, `58932` `Eldritch Empowerment`, `59` `Incessant Cacophony`, start `23710`) — **NEVER** option IDs (`41162`, `36863`, `390`, `11705`), which silently fail in `ImportFromNodeList`!
      - **Wand/Staff `Item:` grants under `strict_audit=True`:** Either socket legal 0-Spirit utility supports into enabled Wand/Staff `Spell+Hit` grants (`Chaos Bolt`, `Bone Blast`, `Firebolt`, etc.) OR disable unused weapon-grant groups (`enabled="false"`), keeping explicit groups disciplined (`<= 5–6`) to avoid PoB2's 9-group limit!
    - Updated `docs/gauntlet/SCOREBOARD.md` & `docs/gauntlet/ledger.json` + Independent Clean-Context Blind Evaluator **`VERDICT: PASS`** (`Reported - Blind <= 0.75` on every axis).

### 9.3 CP5 Tasks (Session 5 — Fresh Isolated Lead, 2 Parallel File-Disjoint Workers)

- **Task CP5-A (Blood Mage `isFreeAllocate`, Abyssal Lich `replace`, Secondary Granted Effects & Minion Support Ranking)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/lua/api/passives.lua` (keep `<= 340L`)
     - `src/pob2_mcp/lua/api/gem_compat.lua` (new, `<= 90L`)
     - `src/pob2_mcp/lua/api/gems.lua` (keep `<= 370L` by delegating `activeEffects`/`compatible`/`priority`/`supportsApplied` to `gem_compat.lua`!)
     - `tests/test_witch_caster_support.py` (new, `<= 280L`)
     - `.rehab/defects/witch-minion-gem-passives.json` (new)
  2. **Change:**
     - `passives.lua`: fold `node.isFreeAllocate and not node.isGrantedPassive` into `ordinary(node)`; add `paidCost(path)` (`not step.isFreeAllocate`) used in `passives_search`, `allocate`, and `candidates` (`pathDist <= math.min(available + 1, 8)` + `paidCost(path) <= math.min(available, 7)`); divide by `math.max(candidate.cost, 1)` in `bestPath()`; add `sameAscendancy(spec, node)` checking `node.ascendancyName == spec.curAscendClassBaseName or (spec.curAscendClass and node.ascendancyName == spec.curAscendClass.replace)`. Verify Blood Mage allocates `Sanguimancy [8415]` at `0` Asc pts + `Sunder the Flesh [26383]` at `2` Asc pts (`stage=3, available=2`), AND Abyssal Lich allocates `Umbral Well [26085]` cleanly!
     - `gem_compat.lua` + `gems.lua`: implement `activeEffects(gem)` (`grantedEffectList` filtered by `eff and not eff.support and not eff.hideFromSideBar and eff.statSets and eff.statSets[1]`), multi-effect `compatible()`, multi-`activeSkill` `supportsApplied()` for `describe()` & `optimise()`, and `SkillType`-mapped `priority()` (active ONLY when `active.tags.minion` or `#activeEffects(active) > 1`).
  3. **Exemplar:** `src/pob2_mcp/lua/api/passives.lua:34-52`, `src/pob2_mcp/lua/api/gems.lua:70-105`, `tests/test_passives.py`.
  4. **Pitfalls:** `gems.lua` MUST stay `<= 370L` and `gem_compat.lua <= 90L` (`SLOP-002`)! Preserve `test_passives.py`, `test_support_search.py:16` (Titan Earthquake exact supports), `test_skill_matrix.py`, `test_gems.py`. Do NOT run `tests/test_support_guard.py` inside CP5-A while CP5-B edits `support_guard.lua` (Lead runs it post-wave!).
  5. **Proof command:** `python -m pytest -q tests/test_witch_caster_support.py tests/test_passives.py tests/test_gems.py tests/test_support_search.py tests/test_skill_matrix.py`
  6. **Concurrency:** Parallel with CP5-B.

- **Task CP5-B (Caster/Witch/Sorceress Engine-Gap Detectors & Redundant Penetration Guard)**
  1. **Owned files (EXCLUSIVE):**
     - `src/pob2_mcp/lua/api/gaps.lua` (keep `<= 310L`)
     - `src/pob2_mcp/lua/api/support_guard.lua` (keep `<= 270L`)
     - `tests/test_caster_gaps.py` (new, `<= 260L`)
     - `.rehab/defects/caster-gaps-penetration.json` (new)
  2. **Change:**
     - `gaps.lua`: add (a) `phased_form_recoil` (`defence_or_companion_caveat`, medium) for Chronomancer `Phased Form [28153]`, (b) `phylactery_jewel_effect` (`defence_or_companion_caveat`, medium) for Lich/Abyssal Lich `Crystalline Phylactery [17788]` (`SocketedJewelEffect == 0`), (c) `unmapped_skill_stat` scan on enabled non-main `"Tree:"`-granted active skills (`Pyromantic Pact`, `Covenant of Beidat/Ghorr/K'Tash`, `Abyssal Apparition`) with `ENGINE_META_STATS` ignore set so `Demon Form` & `Fire Spell on Hit` stay clean, and (d) `penetration_floor_caveat` (`severity = "medium"`) using `out = output.Minion or output`, `HitAverage` (`+ MainHand/OffHand`), and `env.enemyDB` resistance vs `minPen` (`ElementalPenetrationMinimum`).
     - `support_guard.lua`: guard `Elemental Penetration` (`base_penetrate_elemental_resistances_%`) in `checkTrap(active, support)` when `active.tags` lacks `fire`, `cold`, `lightning`, and `elemental` (tested via `gems_supports` `trap` field and `gems_apply` non-blocking warning, plus `damage_audit` `penetration_floor_caveat` in `tests/test_caster_gaps.py`).
  3. **Exemplar:** `src/pob2_mcp/lua/api/gaps.lua:161-219`, `src/pob2_mcp/lua/api/support_guard.lua:1-231`, `tests/test_engine_gaps.py`.
  4. **Pitfalls:** NEVER trigger any false gap on Warrior `Earthquake` (`tests/test_engine_gaps.py:106` `clean_gaps == []`) or Smith of Kitava node `49340` (`tests/test_audit_invariants.py:136`). Preserve `tests/test_engine_gaps.py`, `tests/test_support_guard.py`, `tests/test_damage_audit.py`.
  5. **Proof command:** `python -m pytest -q tests/test_caster_gaps.py tests/test_engine_gaps.py tests/test_support_guard.py tests/test_damage_audit.py`
  6. **Concurrency:** Parallel with CP5-A.

### 9.4 CP5 Mutation Proof Matrix (AC13–AC14 — Each 1-Line Fault Tested & Reverted Individually)
| AC | Test File & Case | Exact 1-Line Deliberate Mutation (Run Individually) | Expected Failure on Mutation |
|---|---|---|---|
| **AC13a** | `tests/test_witch_caster_support.py::test_blood_mage_and_abyssal_lich_passives` | In `passives.lua`, revert `sameAscendancy` or `paidCost` free-node handling (`if false then`). | Blood Mage `Sunder the Flesh` (`available=2`) or Abyssal Lich `Umbral Well [26085]` allocation fails. |
| **AC13b** | `tests/test_witch_caster_support.py::test_secondary_effect_and_minion_supports` | In `gem_compat.lua`, return only `{ gem.grantedEffect }` from `activeEffects` (or skip `minionSkillTypes`). | `Dark Effigy` (`Controlled Destruction` / `Chain I`) or `Skeletal Arsonist` (`Rapid Attacks I` / `Elemental Armament I`) assertion fails. |
| **AC14a** | `tests/test_caster_gaps.py::test_caster_gaps_and_penetration_floor` | In `gaps.lua`, bypass `Phased Form` / `Crystalline Phylactery` / `penetration_floor_caveat` check (`if false then`). | `phased_form_recoil` / `phylactery_jewel_effect` / `penetration_floor_caveat` gap assertion fails. |
| **AC14b** | `tests/test_caster_gaps.py::test_elemental_penetration_non_elemental_guard` | In `support_guard.lua`, bypass `base_penetrate_elemental_resistances_%` check (`if false then`). | `gems_supports(skill="Essence Drain")` `Elemental Penetration` `trap` assertion fails. |

### 9.5 CP6 Tasks (Session 6 — Fresh Isolated Lead After CP5 Commit; 6 Dispatches <= 8 Cap, 3 Disjoint Waves)
- **CP6 Wave 1 (4 Parallel File-Disjoint Batch 3 Witch Workers — ZERO touches to `SCOREBOARD.md`, `ledger.json`, or `tests/`):**
  - **CP6-A (`docs/gauntlet/builds/witch/infernalist/*`):** Real YouTube/web/community research (`search_web`, canonical URLs only) + 2 distinct L1->Endgame **Witch — Infernalist** builds (e.g., Sceptre Minion Army `Skeletal Arsonist`/`Sniper` + `Beidat's Will`/`Loyal Hellhound` AND `Demon Form`/`Altered Flesh` Spell Caster — finalized via real PoE2 1.0 video/community evidence!).
  - **CP6-B (`docs/gauntlet/builds/witch/blood_mage/*`):** Real YouTube/web/community research + 2 distinct L1->Endgame **Witch — Blood Mage** builds (e.g., `Sunder the Flesh [26383]` 15%-Base-Crit Spell Caster [`Spark`/`Bonestorm`/`Detonate Dead`/`Hexblast`] + `Crimson Power [31223]` / `Blood Barbs [26282]` Bleed/Life-Stacker — finalized via video/community evidence, honest passive regen vs leech sustain accounting!).
  - **CP6-C (`docs/gauntlet/builds/witch/lich/*`):** Real YouTube/web/community research + 2 distinct L1->Endgame **Witch — Lich** builds (e.g., `Essence Drain` [`statSetIndex="2"`] + `Contagion` [`includeInFullDPS="false"`] + `Dark Effigy` Chaos DoT `Soulless Form [33570]`/`Eternal Life [28431]` AND `Necromantic Conduit [26085]` + `Blackened Heart [2877]` Unholy Might Crit/Spell or Minion hybrid — zero `LifeCost` with `Eternal Life`!).
  - **CP6-D (`docs/gauntlet/builds/witch/abyssal_lich/*`):** Real YouTube/web/community research + 2 distinct L1->Endgame **Witch — Abyssal Lich** builds showcasing Abyssal Lich's switchable tree using exact base XML node IDs (`26085` `Umbral Well` Umbral Souls Spell/ES stacker + `2877` `Unwilling Offering` / `23352` `Rupture the Flesh` Physical/Chaos/Curse burst archetype — NEVER option IDs `41162`/`36863`/`390`!).
- **CP6 Wave 2 (Serial — Dispatch 5 of 6):**
  - **CP6-E (`docs/gauntlet/SCOREBOARD.md`, `docs/gauntlet/ledger.json` ONLY):** Aggregate all 8 new Batch 3 Witch builds (`11/27` ascendancies, `22` builds total) with exact Report Section 6 JSON == `ledger.json` == `SCOREBOARD.md` parity, 24/24 exact Batch 3 6-axis means, and `pytest -q tests/test_gauntlet_builds.py` passing `100%` under `strict_audit=True`!
- **CP6 Wave 3 (Serial Read-Only — Dispatch 6 of 6):**
  - **CP6-F (Independent Clean-Context Blind Evaluator):** Independently verify all 8 new Batch 3 Witch builds (+ confirm all 14 prior builds still pass `tests/test_gauntlet_builds.py`), `0` warnings, `0` `auditInvariants`, `0` illegal items/sockets/trailing-whitespace/`vertexaisearch` URLs, 100% prose-vs-live-L90-XML accuracy, exact Pinnacle parity, and strict rubric-anchored cold grades (`Reported - Blind <= 0.75` on all 48 new axes!) -> **`VERDICT: PASS`**, then run all 6 verification gates and path-scoped CP6 commit.

### 9.6 Phase 3 Verification Commands (Run Separately in PowerShell)
- **Session 5 — CP5 (2 parallel workers `CP5-A || CP5-B` -> audit diffs & mutations -> verify -> commit CP5):**
  1. `python -m compileall -q src`
  2. Full disjoint-shard `pytest` across ALL test files (248 prior + new CP5 tests, 0 skips)
  3. `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`
  4. `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`
  5. `python -IB tools/rehab/verify_changes.py --fix --audit-defects`
  6. `python -IB tools/rehab/check_continuity.py`
  7. Path-scoped commit + log SHA in `plan.md` -> hand off cleanly to Session 6 (CP6).
- **Session 6 — CP6 (Wave 1 `CP6-A..D`, Wave 2 `CP6-E`, Wave 3 `CP6-F` Blind Evaluator -> verify -> commit CP6):**
  1. Same 6 verification gates (`verify_changes.py --audit-defects`) + `pytest -q tests/test_gauntlet_builds.py` covering all 22 disk XMLs under `strict_audit=True`.
  2. Path-scoped commit + log SHA in `plan.md` -> ready for **Batch 4 (Sorceress: `Stormweaver`, `Chronomancer`, `Disciple of Varashta`)**.

### 9.7 Phase 3 Cold Plan Review Resolutions (Binding)
Independent cold review audited Section 9 against `src/pob2_mcp/lua/api/*`, `tests/*`, and `vendor/PathOfBuilding-PoE2` (`v0.26.0`) and returned **7 [BLOCKING]** + **5 [ADVISORY]** findings, ALL resolved directly in Sections 9.2–9.6 above:
1. **[B1 Resolved]** Fixed `passives.lua` `isFreeAllocate` (`paidCost(path)`, `math.max(candidate.cost, 1)` div-by-zero fix, folded into `ordinary`) AND fixed `Abyssal Lich` `replace="Lich"` lockout via `sameAscendancy(spec, node)`.
2. **[B2 Resolved]** Switched `gems.lua` to iterate `gem.grantedEffectList` (`eff and not eff.support and not eff.hideFromSideBar and eff.statSets and eff.statSets[1]`), fixed multi-`activeSkill` `describe()`/`optimise()`, and added explicit lowercase tag -> `SkillType` integer mapping in `priority()`.
3. **[B3 Resolved]** Added `ENGINE_META_STATS` ignore set for `"Tree:"` `unmapped_skill_stat` scanning (protecting `Demon Form` & `Fire Spell on Hit`) and corrected skill names to `Covenant of Beidat/Ghorr/K'Tash`.
4. **[B4 Resolved]** Replaced nonexistent `FireAverage` with `out = output.Minion or output` + `HitAverage` (`+ MainHand/OffHand`).
5. **[B5 Resolved]** Pinned exact `env.enemyDB` enemy resistance computation vs `minPen` (`ElementalPenetrationMinimum`) for `penetration_floor_caveat`.
6. **[B6 Resolved]** Corrected Abyssal Lich XML `<Spec nodes="...">` IDs to base Lich IDs (`26085`, `2877`, `23352`, `2516`) and explicitly banned option IDs (`41162`, `36863`, `390`, `11705`).
7. **[B7 Resolved]** Added `src/pob2_mcp/lua/api/gem_compat.lua` (`<= 90L`) to `CP5-A` owned files so `gems.lua` stays safely `<= 370L` under `SLOP-002`.
8. **[A1–A5 Resolved]** Removed `tests/test_support_guard.py` from `CP5-A`'s concurrent proof command, removed unused `damage_audit.lua` from `CP5-B`, cleaned draft Q&A prose, split CP5 mutation proofs to run individually, documented `Infernal Covenant [18158]` `<VariantOverride>`, and pinned `Elemental Penetration` test surface (`gems_supports`/`gems_apply`/`damage_audit`).

### 9.8 Session 5 — Checkpoint 5 (CP5) COMPLETE (Base `e05ac48`, 1 Parallel Wave / 2 Disjoint Workers `<= 8` Cap)
- **Files delivered (9 CP5 implementation/test/defect files + `plan.md`, ALL strictly under tighter CP5 caps & `<= 400L`):**
  - `CP5-A` (AC13): `src/pob2_mcp/lua/api/passives.lua` (`319L <= 340L`), `src/pob2_mcp/lua/api/gem_compat.lua` (`89L <= 90L`), `src/pob2_mcp/lua/api/gems.lua` (`344L <= 370L`, including `enableGlobal2 = true` in `instance()` matching PoB2 `SkillsTab.lua:767,866` so `DarkEffigyProjectilePlayer` activates), `tests/test_witch_caster_support.py` (`169L <= 280L`, LF sha256 `5c0cda078896b97b33dbb47fbe5d802b081a6ff16c9ea2583adaaa3b4fcb0797`), `.rehab/defects/witch-minion-gem-passives.json` (`22L`).
  - `CP5-B` (AC14): `src/pob2_mcp/lua/api/gaps.lua` (`308L <= 310L`), `src/pob2_mcp/lua/api/support_guard.lua` (`248L <= 270L`), `tests/test_caster_gaps.py` (`188L <= 260L`, LF sha256 `fbc79d31738f355f2a4a3dcddb70f7cba2aabcbb732a2465613aa03cb4f690a7`), `.rehab/defects/caster-gaps-penetration.json` (`21L`).
- **Verification gates (all green):**
  - `python -m compileall -q src`: **PASS** (`exit 0`)
  - Full pytest suite across ALL 71 test files (6 disjoint parallel shards): **252 passed, 0 failed, 0 skipped** (248 prior + 4 new CP5 engine tests: Shard 1 `test_gauntlet_builds.py` = 5, Shard 2 CP5/core = 49, Shard 3 = 29, Shard 4 = 41, Shard 5 = 44, Shard 6 = 84)
  - `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`: **PASS (`0 error(s)`)**
  - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`: **PASS (`0 error(s)`)**
  - `python -IB tools/rehab/verify_changes.py --fix --audit-defects`: **PASS (`0 failures`, both CP5 defect records valid with distinct `root_cause`, exact `paths`, and verified LF `sha256`)**
  - `python -IB tools/rehab/check_continuity.py`: **PASS (`controls: 40, routes: 22, skills: 2`)**
  - `vendor/PathOfBuilding-PoE2`: **clean** (`git -C vendor/PathOfBuilding-PoE2 status --porcelain` empty); `.rehab-baseline.json`: **unchanged (empty)**.
- **Individual 1-line mutation proofs verified (all 5 faults tested & restored byte-exact individually):**
  - `AC13a` (`passives.lua:58`, `paidCost` bypass -> `assert 1 == 0` on Blood Mage `Sanguimancy [8415]` cost; restored sha256 `fdad3d18efdaed53db592188f2e520e91bcf358666e3bd15bdd1acdbd3fbca17`)
  - `AC13b` (`gem_compat.lua:13`, `activeEffects` single-effect fallback -> `AssertionError` missing `Controlled Destruction`/`Withering Touch`/`Heavy Projectiles I`/`Concentrated Area` on `Dark Effigy`; restored sha256 `022ee26230fbcf9975df24f93ce32f28857e63ecab8f5b20730f89e78031372f`)
  - `AC14a-1` (`gaps.lua:260`, `phased_form_recoil` bypass -> `assert 'phased_form_recoil' in {}`; restored sha256 `70f2bef0d4037eda3331c704a57cf5ae0570717637676bed2b9a815bb93b5b1e`)
  - `AC14a-2` (`gaps.lua:229`, `penetration_floor_caveat` bypass -> `assert 0 == 1` on `Essence Drain` + `Elemental Penetration`; restored sha256 `70f2bef0d4037eda3331c704a57cf5ae0570717637676bed2b9a815bb93b5b1e`)
  - `AC14b` (`support_guard.lua:215`, non-elemental penetration guard bypass -> `assert None` on `Essence Drain` `Elemental Penetration` `trap`; restored sha256 `792df7106d8485d60098a5282429d28e065ed63b191bf49b23b44e5a8010d6f6`)
- **Handoff Notes for Session 6 (CP6 Fresh Isolated Lead — Batch 3 Witch Gauntlet):**
  - All Witch MCP blockers (`Blood Mage` free-allocate `8415`, `Abyssal Lich` `replace="Lich"` routing & `hashOverrides` search, `Dark Effigy` +107 secondary-effect supports with `enableGlobal2="true"`, `Skeletal *` `minionSkillTypes` support ranking, `Phased Form`/`Crystalline Phylactery`/`Tree:` unmapped skill stats/`penetration_floor_caveat`, and non-elemental `Elemental Penetration` guard) are now verified and green.
  - Note for Batch 3 XML authors: `DarkEffigyProjectilePlayer` (`act_int.lua:4865`) sets `SkillType.ProjectileNoCollision` (so PoB2 legitimately excludes `Chain I`; use `Controlled Destruction`, `Withering Touch`, `Heavy Projectiles I`, `Concentrated Area`, etc.) and requires `enableGlobal2="true"` on the `Dark Effigy` gem tag in XML. (Minor non-blocking backlog item: `planner.lua:79` still sets `enableGlobal2 = false`.)
  - Next checkpoint: **Session 6 — CP6** (`Wave 1: CP6-A..D` parallel Witch builds -> `Wave 2: CP6-E` ledger/scoreboard aggregation -> `Wave 3: CP6-F` independent clean-context Blind Evaluator).

### 9.9 Session 6 — Checkpoint 6 (CP6) HELD FOR SURGICAL SESSION 6B (`CP6-F` Check 2 Prose-Only `VERDICT: FAIL`; Base `a8543c6`; 6 Dispatches Across 3 Waves)
- **Dispatches Executed (6/6 planned, 100% file-disjoint, ZERO XML or `ledger.json` defects, commit HELD per Rule 3):**
  - **Wave 1 (4 parallel file-disjoint Batch 3 Witch workers — 16 files under `docs/gauntlet/builds/witch/*`):**
    - `CP6-A` (Infernalist): `skeletal_sniper_hellhound_infernalist` (`300,541.2` uncursed `28x` Sniper army Pin `FullDPS`, `sustainKnown=false` caveat, `4,336` Life / `5,293` ES, `80/75/75/75%`, `2` gaps, V3 **`7.52`**) & `demon_form_archmage_arc_infernalist` (`86,717.3` Human / `125,737.3` 10-stack `Demon Form` Pin DPS, `+106.2/s` net passive Life regen, `3,142` Life / `5,349` ES, `77/75/75/75%`, `0` gaps, V3 **`7.58`**).
    - `CP6-B` (Blood Mage): `arc_archmage_sunder_blood_mage` (`77,342.2` Pin DPS, `100%` dual-pool passive sustain, `3,472` Life / `7,434` ES, `75/75/75/75%`, `1` gap, V3 **`7.53`**) & `exsanguinate_blood_barbs_blood_mage` (`96,219.1` Pin DPS, `+385.9/s` net passive Life regen vs `7.5%` Life-percent cost, `4,103` Life / `6,695` ES, `75/75/75/75%`, `1` gap, V3 **`7.58`**).
    - `CP6-C` (Lich): `chaos_dot_ed_effigy_lich` (`69,024.2` uncursed ED DoT Pin DPS, `100%` passive sustain, `2,004` Life / `11,958` ES, `75/75/75/75%`, `1` gap, V3 **`7.57`**) & `bone_cage_unholy_crit_lich` (`249,352.9` Pin DPS, `100%` passive sustain, `1,794` Life / `7,357` ES, `75/75/75/75%`, `0` gaps, V3 **`7.65`**).
    - `CP6-D` (Abyssal Lich): `umbral_comet_sovereign_lich` (live base Lich IDs `26085` `Umbral Well` + `2877` `Unwilling Offering`, `118,339.7` Pin DPS, `2,453` Life / `9,856` ES, `75/75/75/75%`, `2` gaps, V3 **`7.48`**) & `bone_cage_rupture_lich` (live base Lich IDs `23352` `Rupture the Flesh` + `2516` `Steward of Kulemak`, `122,645.8` Pin DPS, `2,380` Life / `11,169` ES, `75/75/75/75%`, `2` gaps, V3 **`7.52`**).
  - **Wave 2 (`CP6-E` — `docs/gauntlet/SCOREBOARD.md`, `docs/gauntlet/ledger.json`):** Aggregated all 8 Witch builds (`11/27` ascendancies, `22` builds total), preserved all 14 Batch 1–2 entries verbatim, verified `22/22` Section 6 JSON == `ledger.json` parity & `66/66` exact 6-axis means.
  - **Wave 3 (`CP6-F` — Read-Only Clean-Context Blind Evaluator):**
    - **Check 1 (Full Pytest + Live Engine XML Verification + 22-Build Regression):** **PASS** (`5 passed, 0 skipped` on `tests/test_gauntlet_builds.py` across all 22 disk XMLs under `strict_audit=True`; `0` warnings, `0` `auditInvariants`, `0` item/base level violations across all 56 Witch loadouts, `0` non-charm `mod.extra`, `0` trailing whitespace, `0` redirects/`HYG-001` paths, exact Abyssal Lich base-ID resolution, `22/22` JSON parity, `66/66` exact means).
    - **Check 3 (Independent Cold 6-Axis Grading):** **PASS** (`0/48` inflated axes; max `Reported - Blind` = **`+0.30 <= 0.75`** across all 8 Witch builds × 6 axes; zero grade recalibration required).
    - **Check 4 (Repo Integrity & Boundaries):** **PASS** (`vendor/PathOfBuilding-PoE2` clean, `.rehab-baseline.json` untouched, exactly 18 expected CP6 files in working tree).
    - **Check 2 (100% Prose-vs-Live-L90-XML Factual Accuracy):** **FAIL (`VERDICT: FAIL`)** — 6 concrete prose/math/conflation discrepancies (+ 1 minor clarity note) across 5 Witch reports & 3 `SCOREBOARD.md` parenthetical cells (**ZERO XML or `ledger.json` edits required!**):
      1. `docs/gauntlet/builds/witch/lich/bone_cage_unholy_crit_lich_report.md` (Lines 7, 32, 60, 81, 106): Mislabeled post-degen `ManaRegenRecovery` (`502.45/s`) as gross Mana Regen and double-subtracted `-121.8/s` `Necromantic Conduit` degen (`+114.0/s` claimed). Live `L90 Endgame`: **`624.2/s` gross Mana Regen** - **`121.75/s` degen** = **`502.45/s` post-degen recovery** - **`266.6/s` cast cost** = **`+235.85/s` (`+235.9/s`) net passive surplus**.
      2. `docs/gauntlet/builds/witch/lich/bone_cage_unholy_crit_lich_report.md` (Lines 7, 33): Claimed Pinnacle Boss Elemental Resistance is `75%`; live PoB2 `v0.26.0` Pinnacle Elemental Resistance is **`50%`**.
      3. `docs/gauntlet/builds/witch/lich/bone_cage_unholy_crit_lich_report.md` (Lines 7, 34, 58, 59, 81, 107) & `docs/gauntlet/SCOREBOARD.md` (Line 134): Secondary `Bonestorm` (`103,190.4` Pin DPS / `30,957.1` AvgDmg) is **Cursed (`Despair`)** (live **Uncursed Pinnacle** = **`92,411.9` DPS / `27,723.6` AvgDmg**); `Bone Cage` hit split `26,956` Phys / `21,999` Chaos (`44.9%` Chaos) is **Cursed (`Despair`)** (live **Uncursed** = **`26,956.0` Phys / `16,417.5` Chaos [`37.85%` Chaos]**).
      4. `docs/gauntlet/builds/witch/blood_mage/arc_archmage_sunder_blood_mage_report.md` (Lines 34, 108) & `docs/gauntlet/SCOREBOARD.md` (Line 131): Claimed `Breath of Lightning` wheel (`20%`) + `Elemental Penetration` (`30%`) = exact `50%` Penetration with zero over-penetration; live `L90 Endgame` has **`27%` tree Lightning Penetration** (`Breath of Lightning` `15%` + `14363` `6%` + `4776` `6%`) + `30%` support = **`57%` total Lightning Penetration** (`7%` over Pinnacle's `50%` res).
      5. `docs/gauntlet/builds/witch/lich/chaos_dot_ed_effigy_lich_report.md` (Lines 39, 53, 67, 79, 89, 115) & `docs/gauntlet/SCOREBOARD.md` (Line 133): Presented `Dark Effigy` (`Vile Effusion`) `60,773.7` Pin DPS (`9,979.3` AvgDmg, `2.03/s`) as unlabeled `2 totems` DPS; live `L90 Endgame` is **`42,499.1` Uncursed (`6,978.5` AvgDmg) / `60,773.7` Cursed (`Despair`, `9,979.3` AvgDmg)** for **1 totem's 3-projectile burst** (`9,979.255 × 2.03 × 3 = 60,773.7`), with `Overabundance II` allowing `2` totems in live play.
      6. `docs/gauntlet/builds/witch/infernalist/demon_form_archmage_arc_infernalist_report.md` (Line 7): Claimed `Flowing Raiment` implicit is `50%` Mana Regen; live XML `Flowing Raiment` implicit is **`45%`**.
      7. *(Non-blocking clarity polish)* `docs/gauntlet/builds/witch/abyssal_lich/bone_cage_rupture_lich_report.md` (Line 37): Disambiguate `Bonestorm` AvgDmg (`16,261.3` Uncursed / `17,003.1` Cursed per spike).
- **Clean Handoff to Surgical Session 6B Lead (2 Dispatches Total, Zero XML/Ledger Rework):**
  1. All 18 CP6 files remain staged-ready in the clean worktree at base `a8543c6` (`0` XML or `ledger.json` changes needed).
  2. **Dispatch 1 (`CP6B-A`, surgical prose-only worker):** Owns ONLY the 5 markdown reports (`bone_cage_unholy_crit_lich_report.md`, `chaos_dot_ed_effigy_lich_report.md`, `arc_archmage_sunder_blood_mage_report.md`, `demon_form_archmage_arc_infernalist_report.md`, `bone_cage_rupture_lich_report.md`) + `docs/gauntlet/SCOREBOARD.md` to fix all 6 blocking findings + 1 minor clarity note verbatim without altering any `## Ledger Entry JSON` block, grade, or Batch 1–2 section.
  3. **Dispatch 2 (`CP6B-B`, Read-Only Clean-Context Blind Re-Evaluator):** Re-verify Check 2 (`100%` prose-vs-live-L90-XML accuracy across all 8 Witch reports & `SCOREBOARD.md`), confirm Check 1/3/4 intact (`tests/test_gauntlet_builds.py` `5 passed`, `0/48` inflated axes), and return **`VERDICT: PASS`**.
  4. On `VERDICT: PASS`, run the 6 final CP6 verification gates (`compileall`, `pytest` on `test_gauntlet_builds.py` + `test_witch_caster_support.py` + `test_caster_gaps.py`, `anti_slop_lint` changed + full, `verify_changes.py --audit-defects`, `check_continuity.py`), update `plan.md` Section `9.9` to COMPLETE, and create the path-scoped CP6 commit (`16` Witch files + `SCOREBOARD.md` + `ledger.json` + `plan.md`).

### 9.10 Session 6B — CP6 Prose Accuracy Fix & Blind Re-Audit HELD FOR SURGICAL SESSION 6C (`CP6B-B` `VERDICT: FAIL`; Base `a8543c6`; 2/2 Dispatches Used)
- **Dispatches Executed (2/2 budget used, ZERO XML/`ledger.json`/test edits, commit HELD on `VERDICT: FAIL`):**
  - **Dispatch 1 (`CP6B-A`, 6 owned markdown files only):** Fixed all 7 original Section `9.9` Check 2 items verbatim across `bone_cage_unholy_crit_lich_report.md`, `arc_archmage_sunder_blood_mage_report.md`, `chaos_dot_ed_effigy_lich_report.md`, `demon_form_archmage_arc_infernalist_report.md`, `bone_cage_rupture_lich_report.md` (correctly identifying `Blasphemy [Vulnerability]` instead of `Despair` via live XML/`PobEngine`), and `docs/gauntlet/SCOREBOARD.md`. Lead verified byte-identical SHA-256 hashes on all 8 Witch `.xml` files, `docs/gauntlet/ledger.json`, `.rehab-baseline.json`, and the 3 untouched Witch reports.
  - **Dispatch 2 (`CP6B-B`, 100% Read-Only Clean-Context Blind Re-Evaluator):**
    - **Check 1 (Pytest + 22-Build Parity + Hygiene):** **PASS** (`tests/test_gauntlet_builds.py`: `5 passed, 0 failed, 0 skipped` across all 22 disk XMLs under `strict_audit=True`; `22/22` Report Section 6 JSON == `ledger.json` == `SCOREBOARD.md`; `66/66` exact 6-axis means; `0` `vertexaisearch`, `0` `HYG-001`, `0` trailing whitespace).
    - **Check 3 (Cold 6-Axis Grading):** **PASS** (`0/48` inflated axes; max `Reported - Blind` = **`+0.20 <= 0.75`**).
    - **Check 4 (Repo Integrity & Boundaries):** **PASS** (`vendor/PathOfBuilding-PoE2` clean, `.rehab-baseline.json` untouched, exact 19 CP6 working-tree files).
    - **Check 2 (100% Live `PobEngine` `L90 Endgame` Prose-vs-XML Accuracy):** **ALL 7 original Section `9.9` items VERIFIED CLEAN**, but deeper blind audit across all 8 Witch reports surfaced **3 remaining concrete discrepancies + 1 minor phrasing note (`VERDICT: FAIL`)**:
      1. **`docs/gauntlet/builds/witch/blood_mage/arc_archmage_sunder_blood_mage_report.md:34`:** Claims `Elemental Weakness` drops Pinnacle res to `~14%` and rounds `59,553.49` to `59.5k`. Live `PobEngine`: effective L28 `Elemental Weakness` + `Heightened Curse` applies **`-42%`** Elemental Resistance (`50% - 42% = 8%`, verified empirically via zero-pen test `71,154.82 / 77,342.20 = 0.92`; `-34%` -> `16%` without `Heightened Curse`), and `59,553.49` rounds to **`59.6k`**.
      2. **Abyssal Lich 2-Charm Belt vs 3-Charm Equipped Mismatch (`docs/gauntlet/builds/witch/abyssal_lich/bone_cage_rupture_lich.xml` & `umbral_comet_sovereign_lich.xml` `Item id="86"` + `_report.md:8, 76, 87`):** Both `Bonebound Sash` and `Lichbound Sash` (`Fine Belt`, base implicit `Has (1-3) Charm Slot` in `belt.lua`) rolled `<ModRange id="1" range="0.5"/>` -> `Charm Slots: 2` / `Has 2 Charm Slot` (`CharmLimit = 2`) while `L90 Endgame` slots `Charm 3` (`itemId="91"`, `Cleansing Charm`) and reports claim `3 Charm Slots` / `3 Charms`. **Cleanest native fix:** roll `<ModRange id="1" range="1"/>` (`Charm Slots: 3` / `Has 3 Charm Slot`, 100% native `Crafted: true` legal on `Fine Belt`) on `Item id="86"` in BOTH Abyssal Lich XMLs so `CharmLimit = 3` matches `Charm 1..3` and reports (`0` DPS/Life/ES/Res/grade/ledger change; reload & re-verify via `PobEngine`!).
      3. **`docs/gauntlet/builds/witch/infernalist/skeletal_sniper_hellhound_infernalist_report.md:7`:** Claims `Conjurer Mantle` (`+30` Spirit implicit) and `Solar Amulet` (`+15` Spirit implicit); live XML `item#83` (`Infernal Commander's Mantle`) has **`+25 to Spirit`** implicit and `item#80` (`Beidat's Pact Talisman`) has **`+13 to Spirit`** implicit.
      4. *(Minor phrasing note)* **`docs/gauntlet/builds/witch/infernalist/demon_form_archmage_arc_infernalist_report.md:7`:** Claims flat Life Regeneration across `Mnemonic Rings` (plural); live XML has flat Life Regeneration only on `Ring 1` (`Gaze of Beidat Loop`, `17.5 Life Regeneration per second`), while `Ring 2` (`Demonflame Coil`) provides `68%` Mana Regeneration + resistances.
- **Clean Handoff to Surgical Session 6C Lead (2 Dispatches Total -> 6 Gates -> Path-Scoped CP6 Commit):**
  1. **Dispatch 1 (`CP6C-A`, owns ONLY these 5 files — ZERO `ledger.json`, `SCOREBOARD.md`, grade JSON, or other XML edits):**
     - `docs/gauntlet/builds/witch/abyssal_lich/bone_cage_rupture_lich.xml` (`Item id="86"` `Bonebound Sash`: `Charm Slots: 3` / `Has 3 Charm Slot` / `<ModRange id="1" range="1"/>`, verify via live `PobEngine` reload that `CharmLimit == 3` and all L90 stats/warnings/invariants remain identical!)
     - `docs/gauntlet/builds/witch/abyssal_lich/umbral_comet_sovereign_lich.xml` (`Item id="86"` `Lichbound Sash`: `Charm Slots: 3` / `Has 3 Charm Slot` / `<ModRange id="1" range="1"/>`, verify via live `PobEngine` reload!)
     - `docs/gauntlet/builds/witch/blood_mage/arc_archmage_sunder_blood_mage_report.md` (Line 34: `~14%` -> `8%` [`-42%` from effective L28 `Elemental Weakness` + `Heightened Curse`]; `59.5k` -> `59.6k`)
     - `docs/gauntlet/builds/witch/infernalist/skeletal_sniper_hellhound_infernalist_report.md` (Line 7: `Conjurer Mantle` `+25` Spirit implicit, `Solar Amulet` `+13` Spirit implicit; audit entire report for any other item implicit/roll discrepancies!)
     - `docs/gauntlet/builds/witch/infernalist/demon_form_archmage_arc_infernalist_report.md` (Line 7: clarify flat Life Regeneration on `Ring 1` [`Gaze of Beidat Loop`] rather than plural `Mnemonic Rings`; audit entire report for any other minor item phrasing issues!)
  2. **Dispatch 2 (`CP6C-B`, 100% Read-Only Clean-Context Blind Re-Evaluator):** Re-verify all 4 Session 6B findings (including live `CharmLimit == 3` on both Abyssal Lich XMLs and `pytest -q tests/test_gauntlet_builds.py` `5 passed, 0 skipped` across all 22 XMLs), spot-check ALL 8 Witch reports' prose item implicits & numbers against live `L90 Endgame` XMLs so zero further prose discrepancies remain, confirm Checks 1/3/4 intact -> **`VERDICT: PASS`**.
  3. On `VERDICT: PASS`, run the 6 final CP6 verification gates (`compileall`, `pytest` on `test_gauntlet_builds.py` + `test_witch_caster_support.py` + `test_caster_gaps.py`, `anti_slop_lint` changed + full, `verify_changes.py --audit-defects`, `check_continuity.py`), mark CP6 COMPLETE in `plan.md`, and execute the path-scoped CP6 commit (`16` Witch files + `SCOREBOARD.md` + `ledger.json` + `plan.md`).
- **Session 6C — CP6 COMPLETE & BLIND-VERIFIED (`VERDICT: PASS`; Base `a8543c6`; 2/2 Dispatches Used):**
  - **Dispatch 1 (`CP6C-A`, 5 owned files ONLY):** Updated `Item id="86"` (`Fine Belt`) to `<ModRange id="1" range="1" />` / `Charm Slots: 3` / `Has 3 Charm Slot` in both Abyssal Lich XMLs (`bone_cage_rupture_lich.xml`, `umbral_comet_sovereign_lich.xml`, verified live `CharmLimit == 3`, `14/14` loadouts `equipped_charms <= CharmLimit`, `0.0` stat drift on L90 Pinnacle DPS/Life/ES/Resists/MaxHits, `0` warnings, `0` `auditInvariants`), corrected `arc_archmage_sunder_blood_mage_report.md` (`Elemental Weakness` L28 + `Heightened Curse` `-42%` -> `8%` effective Pinnacle res, `-34%` -> `16%` without `Heightened Curse`, `59,553.49` -> `59.6k`), `skeletal_sniper_hellhound_infernalist_report.md` (`Conjurer Mantle` `+25` Spirit implicit, `Solar Amulet` `+13` Spirit implicit), and `demon_form_archmage_arc_infernalist_report.md` (`Ring 1` `Gaze of Beidat Loop` `17.5/s` Life Regen vs `Ring 2` `Demonflame Coil` `68%` Mana Regen + resistances). Lead verified byte-identical SHA-256 hashes on `SCOREBOARD.md`, `ledger.json`, `.rehab-baseline.json`, all 6 untouched Witch XMLs, and all 5 untouched Witch reports.
  - **Dispatch 2 (`CP6C-B`, 100% Read-Only Fresh Clean-Context Blind Evaluator):** Independently verified all 4 Session 6C fixes live in `PobEngine`, audited all 8 Witch reports end-to-end against live `L90 Endgame` XMLs (`0` remaining prose-vs-XML discrepancies), verified `tests/test_gauntlet_builds.py` (`5 passed, 0 skipped` across all 22 disk XMLs under `strict_audit=True`), `22/22` Report Section 6 JSON == `ledger.json` == `SCOREBOARD.md`, `66/66` exact 6-axis means, `0` `vertexaisearch` URLs, `0` `HYG-001` paths, `0` trailing whitespace, `vendor/PathOfBuilding-PoE2` clean, `.rehab-baseline.json` unchanged -> **`VERDICT: PASS`**.
  - **Final CP6 Verification Gates (all 6 green before path-scoped commit):**
    - `python -m compileall -q src`: **PASS** (`exit 0`)
    - `python -m pytest -q tests/test_gauntlet_builds.py tests/test_witch_caster_support.py tests/test_caster_gaps.py`: **PASS** (`9 passed, 0 failed, 0 skipped`)
    - `python tools/rehab/anti_slop_lint.py --repo . --changed-only --baseline .rehab-baseline.json`: **PASS** (`0 error(s)`)
    - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`: **PASS** (`0 error(s)`)
    - `python -IB tools/rehab/verify_changes.py --audit-defects`: **PASS** (`0 failures`)
    - `python -IB tools/rehab/check_continuity.py`: **PASS**
  - **Phase 4 / CP7 Non-Blocking Backlog Observations (Ready for Batch 4 — Sorceress: `Stormweaver`, `Chronomancer`, `Disciple of Varashta`):**
    - Add a `charm_slot_overflow` (`equipped_charms > CharmLimit`) check to `auditInvariants` in CP7 and retrofit the 5 prior untouched XMLs that rely on PoB2's silent extra-charm behavior (`blade_of_night_crit_assassin.xml`, `viper_strike_poison_assassin.xml`, `arc_archmage_sunder_blood_mage.xml`, `exsanguinate_blood_barbs_blood_mage.xml`, `demon_form_archmage_arc_infernalist.xml`).
    - Batch 4 Sorceress MCP focus: Infusions, Archmage/Mana, Cooldown Reset/Recoup (`Phased Form` already tracked in `gaps.lua`), and Disciple of Varashta Djinn Command Skills (`minion.lua` vs `other.lua` gap).
