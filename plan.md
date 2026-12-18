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
  - **Next Handoff:** Ready for **Batch 2 (Warrior — Titan, Warbringer, Smith of Kitava)** in a fresh Lead session after path-scoped CP2 commit of all 20 explicit CP2 files.
