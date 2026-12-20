# Milestone 2: Post-Edit Orphaned-Mechanic Audit, Meta-Skill Shared Sockets, Bare Weapon-Granted Skills & Ground-Truth Producers

## 1. Goal & Baseline

Extend `feat/cross-skill-synergy-engine` (building on Milestone 1 commits `7098b8f`..`082d61c`: `246 passed, 0 failed, 0 skipped`, `51` MCP tools, `anti_slop_lint` PASS with empty `.rehab-baseline.json`) to eliminate four concrete real-world build-iteration failure modes discovered against PoB2 v0.26.0 (`vendor/PathOfBuilding-PoE2` at `3d6df1a`):
1. **Orphaned mechanics / dead investments** after edits (unmet `unlockConstraint` prerequisites like `Master of the Arena` `[23537, 43370]`, dead passives/travel smalls like `Champion of Sarn`, `49326`/`60831` `Blind Effect %`, `52684` `Blistering Sandstorm`, `Untouchable` Block passives with 0% base block, orphaned mechanic-scaler/consumer supports like `Armour Demolisher I/II`, `Uruk's Smelting`, `Breaking Pin`, `Blinding Potency`, `Haemocrystals`, `Exploit Weakness`, unapplied incompatible supports, dead combat config flags, and before-vs-after edit-impact diffing).
2. **Meta-skill / companion shared 5-socket ceiling** across all 36 PoB2 Meta skills (`Summon Squire` `Tree:52006`, `Cast on *`, `Elemental/Barrier/Reaper's/Feral Invocation`, `Blasphemy`, `Spellslinger`, `Called Shots`, `Mortar Cannon`, `Hand of Chayula`, etc.): enforce `len(socketed_actives) + len(socketed_supports) <= 5` (total `<= 6` gems including the base Meta gem), enable socketing active skills inside Meta groups via `assemble_build`, and detect split companion active groups burning extra character gem slots.
3. **Bare weapon/item-granted usable skills** (`source="Default Attack"` like `Sword Slash`, `Parry`, `Mace Strike`, `Bow Shot`, `Crossbow Shot`, `Spear Stab`, `Quarterstaff Strike`, `Raise Shield`, and supportable `"Item:..."`/`"Tree:..."` active skills like `Sigil of Power`, `Manifest Weapon`) left with `0` supports: flag them with live PoB2-compatible free support recommendations while skipping `"Explode"`, `"Thorns"`, disabled/inactive groups, `noSupports`/`cannotBeSupported`, and pure Spirit-costing Sceptre/tree auras (`Discipline`, `Purity of *`, `Malice`, `Life Remnants`, `Sorcery Ward`).
4. **Ground-truth producer classification & 100% PoB2-legal curated packages**: eliminate name-guessing errors in `mechanics.py`, `rules_martial.py`, and `rules_caster.py` (`Sandblast` is Glory Sand Disks ONLY — NOT Sand Stance/Bleed; `Gladiator's Prowess` enters Blood+Sand Stance on Frenzy Charge; `Sand Scour` Blinds 100% + enters Sand Stance; `Perforate`/`Sword Slash` consume stances rather than entering them; `War Banner` uses Glory not Valour; `Bloodthirst` cannot support `Berserk`; `Open Wound II` needs Attack+Hit inside Squire; `Exploit Weakness` consumes ONLY Broken Armour and cannot support `Sunder`; fix nonexistent `Splinter`/`Combust`/Djinn names).

### Acceptance Criteria (Binary, Machine-Checkable)
- **AC7 (Ground-Truth Mechanics & Legal Curated Packages):** `mechanics.py` uses exact PoB2 `skillTypes` (`SkillConsumesBleeding`, `ConsumesFullyBrokenArmour`, `ThrowsTrap`/`TriggeredByTrap`, `TriggersOtherSkill`/`Meta`, `AppliesParried`, `CanGainGlory`, `ConsumesRage`, `CreatesSandDisk`, `EntersReadiedStance`), per-`statSet` negative guards (`cannot_cause_bleeding`, `cannot_inflict_blind`, `never_shock`), separate `sand_disk` vs `sand_stance`, a `blind` state, `glory` vs `valour`, fixed `_classify_role` precedence, and accurate `_PROTECTED_HINTS`. `Sandblast` produces `sand_disk`/`glory` and NEVER `sand_stance`/`bleed`; `Gladiator's Prowess` produces `blood_stance`/`sand_stance`/`ready_stance`/`sand_disk`/`heavy_stun`/`bleed`; `Sand Scour` produces `blind`/`sand_stance`/`ready_stance`/`sand_disk`/`heavy_stun`; `Perforate` & `Sword Slash` consume stances and NEVER produce them. Every support pairing in `rules_martial.py` and `rules_caster.py` passes live PoB2 `canGrantedEffectSupportActiveSkill` compatibility checks.
- **AC8 (Orphaned Mechanics & Edit-Impact Diffs):** `mechanic_audit.lua` (`audit_mechanics` + `POBMCP.auditMechanics`, strictly read-only) + `synergy/consistency.py` detect `orphanedPassives` (unmet `unlockConstraint` `missingNodes` OR `ascendancyMismatch` across all 213 constrained nodes as `critical`, dead single-mechanic passives/smalls like `Champion of Sarn`/`49326`/`60831`/`52684` as `high`, dead hybrid Block like Duelist `Untouchable` on `56910` whenever passive `baseBlockChance == 0 and effectiveBlockChance == 0` regardless of Dual-Sword `Parry`/`ActiveBlock` as `medium`), `orphanedSupports` (PoB2-unapplied supports as `critical`, local-link scalers like `Armour Demolisher II`/`Uruk's Smelting`/`Breaking Pin`/`Blinding Potency`/`Charge Profusion` missing local producer as `high`, cross-skill consumers like `Haemocrystals`/`Exploit Weakness`/`Blindside` missing build-wide producer as `high`), `orphanedSkillsAndConfig` (active consumers or combat config flags without producer), and `diff_mechanic_consistency(before, after)` (`orphanedMechanicsOnDiff`: `lostProducers`, `newlyOrphanedPassives`, `newlyOrphanedSupports`, `newlyOrphanedConsumers`, `resolvedOrphans`, `warnings`).
- **AC9 (Meta-Skill Shared 5-Socket Cap & Bare Granted Skills):** `synergy/meta_and_bare.py` enforces `nonBaseGemCount <= 5` (`socketedActives + socketedSupports <= 5`) across all 36 PoB2 Meta skills (`meta_socket_cap_exceeded` as `critical`, `bare_meta_skill` as `high` — or `medium` for standalone Attack Meta skills like `Pounce`/`Hand of Chayula` — and `split_companion_meta_group` as `high`), detects bare usable non-Meta `"Default Attack"` / `"Item:..."` / `"Tree:..."` skills (`0` supports, excluding `isMeta == true` to prevent double-reporting, and skipping `"Explode"`, `"Thorns"`, disabled, `noSupports`/`cannotBeSupported`, pure passive Sceptre/tree auras) with live PoB2-compatible free support suggestions. `gems.lua` / `gem_helpers.lua` / `toolset_assembly.py` add `Group.socketedSkills` (allowing legal Meta builds + staged in-place updates of `Tree:`/`Item:`/`Default Attack` groups without mutating weapon-set locks) and reject `> 5` shared sockets in `gems_apply` by construction.
- **AC10 (Full MCP Wiring, Defect Records, Mutation Proofs & Zero Regressions):** New `audit_mechanics` MCP tool in `toolset_synergy.py`; additive integration into `audit_spirit_and_slots`, `damage_audit`, `combat_report`, `build_advice` (`intent="improve"`), `assemble_build` (`editImpact` + `mechanicAudit`), and `what_if` (atomic `calc_what_if(includeMechanicDiff=true)` -> `editImpact` + `mechanicAudit`, keeping direct Lua `calc_what_if` unchanged). Hard `audit_spirit_and_slots["ok"]` only fails on hard/critical violations (preserving `tests/test_synergy_e2e.py:130`). Defect records under `.rehab/defects/` satisfy `tools/rehab/DEFECTS.md` and `verify_changes.py --fix --base 082d61c`; all 4 new 1-line fault mutations fail then pass on exact reversal; full `pytest` (`0` failures, `0` skips), `compileall`, `anti_slop_lint` (empty baseline, all files `<= 400` lines), `test_verify_changes.py`, `test_defects.py`, `verify_changes.py --audit-defects`, `check_continuity.py`, and Clean-Context Blind Evaluator all pass.

---

## 2. Read First & Inter-Checkpoint JSON Contracts

### Mandatory Repo Files & Locked Invariants
- `GEMINI.md`, `tools/rehab/DEFECTS.md`, `.rehab-lint.json` (`max_file_lines: 400`, `duplicate_window_lines: 10`, empty `.rehab-baseline.json`).
- **Tight line budgets:** `calc.lua` (385L -> stay `<= 395`), `combat.lua` (382L -> DO NOT EDIT), `gems.lua` (369L -> stay `<= 385`, put new logic in `gem_helpers.lua`), `mechanics.py` (340L -> stay `<= 380`), `spirit_slots.py` (307L -> stay `<= 355`).
- **Locked test invariants:**
  - `tests/test_advice.py:45,64`: ZERO `"Deadeye"` in `knowledge/synergies.md` or Titan `create` advice; all `next_calls` succeed live on an empty build.
  - `tests/test_equipment_stdio.py:28`: `app.INSTRUCTIONS` keeps `"include_utilities=true"`, `"build_advice"`, `"wait"`, `"pob_versions"`, `"damage_audit"`.
  - `tests/test_parity_b.py:145-162`: `calc_what_if` rejects `build_new` and reverts `build_export`/`historyDepth` identically when `keep=false`.
  - `tests/test_synergy_e2e.py:130`: `audit_spirit_and_slots["ok"]` remains `True` when only non-critical advisories (`bareGrantedSkills`, medium orphans) exist.
  - `tests/test_synergy_graph.py:114`: Update Milestone 1's mistaken `Perforate` stance-producer assertion to PoB2 ground truth (`sand_disk` in `produces`, stances in `consumes` and NOT `produces`) — the ONLY existing test edit allowed!
- **PoB2 v0.26.0 verified facts (do not re-invent):**
  - `unlockConstraint` schema: `{ nodes = { id1, id2, ... }, ascendancy = "<Name>" (optional) }`; `ImportFromNodeList` does NOT prune unmet constraints.
  - `56910` is switchable (`Battle-hardened` default -> Duelist `Untouchable` via `spec.hashOverrides[id] or node`).
  - All 36 Meta skills have `skillTypes[SkillType.Meta] == true` AND a `hidden=true, support=true` `additionalGrantedEffect` defining accepted active skills; PoB2's own `socketedSupportGems > 5` omits socketed active gems, so our audit counts `nonBaseGemCount = enabledGems - 1`.
  - Supportability gates: `group.noSupports == true` or `grantedEffect.cannotBeSupported == true`.

### Pinned Inter-Checkpoint JSON Contracts
- **`audit_mechanics` (Lua `mechanic_audit.lua` -> Python):**
  ```json
  {
    "className": "Duelist", "ascendancy": "Knight", "level": 90,
    "activeWeaponSet": 1, "weaponSetCount": 2,
    "weapons": [{"slot": "Weapon 1", "type": "One Handed Sword", "weaponSet": 1}],
    "hasShield": false, "baseBlockChance": 0, "effectiveBlockChance": 0,
    "itemMods": [{"slot": "Ring 1", "item": "Omni Band", "lines": ["..."]}],
    "allocatedPassives": [{
      "id": 55483, "name": "Master of the Arena", "type": "Notable", "allocMode": 0,
      "stats": ["..."],
      "unlockConstraint": {"nodes": [23537, 43370], "missingNodes": [{"id": 43370, "name": "Champion of Sarn"}], "ascendancy": null, "ascendancyMismatch": false}
    }],
    "groups": [{
      "index": 1, "main": true, "enabled": true, "label": "...", "source": null, "slot": null,
      "noSupports": false, "includeInFullDPS": false, "weaponSets": [1],
      "isMeta": false, "metaReqSkillTypes": [], "nonBaseGemCount": 1,
      "socketedActives": [{"name": "Perforate", "grantedEffectId": "PerforatePlayer", "support": false, "fromItem": false, "fromTree": false, "cannotBeSupported": false, "isMeta": false, "tags": [], "skillTypes": [], "description": "...", "statSets": [{"label": "Strikes", "stats": [], "constantStats": [{"stat": "...", "value": 0}], "emptyBaseFlags": true}], "supportsApplied": ["Ancestral Crescendo"]}],
      "socketedSupports": [{"name": "Ancestral Crescendo", "variantId": "...", "support": true, "isLineage": false, "tags": [], "skillTypes": [], "requireSkillTypes": [], "description": "...", "statSets": [{"label": "", "stats": [], "constantStats": [{"stat": "...", "value": 0}]}], "appliedTo": ["Perforate"]}],
      "unappliedSupports": [],
      "isBareUsable": false,
      "bareSuggestions": [{"name": "Rage I", "spiritFlat": 0, "reason": "..."}]
    }],
    "configInput": {"conditionEnemyBlinded": true}
  }
  ```
- **`analyze_build_mechanics(raw_mech)` (Python `consistency.py`):**
  `{ ok, activeProducers: { buildWide: [str], byGroup: { str: [str] }, fromGearAndPassives: [str] }, orphanedPassives: [...], orphanedSupports: [...], orphanedSkillsAndConfig: [...], metaSocketAudit: {...}, bareGrantedSkills: [...], warnings: [str] }`
- **`diff_mechanic_consistency(before_raw, after_raw)` (Python `consistency.py`):**
  `{ hasRegressions: bool, lostProducers: [str], gainedProducers: [str], newlyOrphanedPassives: [...], newlyOrphanedSupports: [...], newlyOrphanedConsumers: [...], resolvedOrphans: [...], warnings: [str] }`

### Environment Setup Command (PowerShell 5.1)
```powershell
$root = Split-Path (git rev-parse --path-format=absolute --git-common-dir) -Parent
$env:PATH = "$root\.venv\Scripts;$env:PATH"
$env:PYTHONPATH = "$PWD\src"
$env:POB_PATH = "$PWD\vendor\PathOfBuilding-PoE2"
$env:POB2_MCP_HOME = Join-Path $env:TEMP ("pob2-mcp-" + [guid]::NewGuid().ToString("N").Substring(0,8))
$env:POB_BUILDS_DIR = "$env:POB2_MCP_HOME-builds"
$env:APPDATA = "$env:POB2_MCP_HOME-appdata"
```

---

## 3. Tasks & File-Disjoint Ownership (2 Checkpoints)

### Checkpoint 1 — Lua Mechanic Telemetry/Meta Enforcement + Ground-Truth Synergy Rules (Parallel G & H)

#### Task G (Worker G — Lua `mechanic_audit.lua`, Meta 5-Socket Enforcement & Atomic `what_if` Snapshot)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/lua/api/mechanic_audit.lua` (NEW, `<= 240` lines)
   - `src/pob2_mcp/lua/api/init.lua` (stay `<= 85` lines)
   - `src/pob2_mcp/lua/api/gem_helpers.lua` (stay `<= 290` lines)
   - `src/pob2_mcp/lua/api/gems.lua` (stay `<= 385` lines)
   - `src/pob2_mcp/lua/api/calc.lua` (stay `<= 395` lines)
   - `tests/test_mechanic_audit_lua.py` (NEW, `<= 250` lines)
2. **Exact changes (Golden Exemplars: `skill_inspect.lua:149-185`, `synergy_audit.lua:88-163`):**
   - Create `mechanic_audit.lua` reusing `POBMCP.synergyAuditHelpers` & `POBMCP.skillInspectHelpers` (no `SLOP-003` duplication!), exporting strictly read-only `M.audit_mechanics()` and `POBMCP.auditMechanics()` matching the pinned JSON contract:
     - Resolve passives via `spec.hashOverrides[id] or node`, checking EVERY node's `unlockConstraint` (`nodes`, `missingNodes`, `ascendancy`, and `ascendancyMismatch` comparing `uc.ascendancy` against `spec.curAscendClassName`/`spec.curAscendClassBaseName`).
     - Capture equipped weapons, `hasShield`, exact passive `baseBlockChance = (modDB:Override(nil, "ReplaceShieldBlock") or output.ShieldBlockChance or 0) + modDB:Sum("BASE", nil, "BlockChance")` (`CalcDefence.lua:933-951`), `effectiveBlockChance = output.EffectiveBlockChance or output.BlockChance or 0`, and equipped item mod lines.
     - Inspect every enabled socket group: detect `isMeta` (`SkillType.Meta` or `tags.meta`), extract `metaReqSkillTypes` by iterating ALL `additionalGrantedEffects` where `add.support == true` (never hardcoding `[1]`), compute `nonBaseGemCount = enabledGems - 1`. Emit `support = false` on `socketedActives`, `support = true` on `socketedSupports`, and `statSets` matching `skill_inspect.lua:152-160` (`label`, `stats`, `constantStats = [{stat, value}]`). Derive `supportsApplied`/`appliedTo`/`unappliedSupports` from live `activeSkill.effectList` across all `activeSkill`s belonging to `group` (skipping `eff.grantedEffect.hidden == true`, with `canGrantedEffectSupportActiveSkill` fallback when `group` has no `activeSkill`).
     - For bare (`0`-support) usable **non-Meta** (`not isMeta`) `"Default Attack"` / `"Item:..."` / `"Tree:..."` skills (`not noSupports`, `not cannotBeSupported`, active on a weapon set, not `"Explode"`/`"Thorns"`), compute up to 6 live PoB2-compatible zero-Spirit utility/damage support suggestions using REAL PoB2 v0.26.0 names: `Rage I/II`, `Rapid Attacks I/II`, `Life Leech I/II`, `Impaling Blade I`, `Maim`, `Surprise Attack`, `Shattering Parry`, `Eroding Sands`, `Breaking Pin`, `Pin`, `Culling Strike I`, `Armour Demolisher I`, `Prolonged Duration I/II`, `Magnified Area I/II`, `Rapid Casting I` (filtered against already-socketed Lineage supports & character level/attributes).
     - Capture active `build.configTab.input` boolean/numeric condition values.
   - Register `"mechanic_audit"` in `init.lua`.
   - In `gem_helpers.lua` & `gems.lua`:
     - Support optional `socketedSkills` (list of active gem names) on a group spec when the base gem is a Meta skill (`isMeta`); reject `socketedSkills` on non-Meta skills! Check `(#socketedSkills + #supports) > 5` BEFORE `limit.slots` stage checks, failing with `"Meta skill '<name>' exceeds 5 shared sockets (got %d)"`, and enforce `#supports <= 5` on non-Meta skills.
     - Validate each `socketedSkills` gem against the Meta skill's hidden `support == true` `additionalGrantedEffect` via `calcLib.canGrantedEffectSupportActiveSkill`, and validate each `supports` gem in a Meta group against `baseGem` **OR** any gem in `socketedSkills` (so `Open Wound II` passes on `Perforate` inside `Summon Squire`!).
     - Allow `gems_apply` (`addGroups`) to resolve and update existing `Tree:`/`Item:`/`Default Attack` groups in place when `spec.skill` matches an existing `source` group's base skill: disambiguate dual-set `"Default Attack"` groups (`Weapon 1` WS1 vs `Weapon 1 Swap` WS2) by `spec.weaponSets` (default active weapon set) / `spec.label`, NEVER overwrite `set1`/`set2`/`set3` on weapon-locked `Default Attack`/`Item:` groups, preserve `group.source`/`slot`/`sourceNode`/`sourceItem`/`gemList[1]` (`skillId`, `fromTree`, `fromItem`, `level`), and **stage edits** so errors never partially mutate existing groups! Keep unknown/untiered non-present gems rejected (`"Unknown or untiered gem"`).
     - Update `describe(group)` in `gems.lua`/`gem_helpers.lua` to collect ALL `activeSkill` entries for `group`, return `socketedSkills` (active gems in `gemList[2..N]`) separately from `supports` (verified applied to >=1 `activeSkill` in `group`), and skip `reqAttr` failure checks when `first.fromTree` or `first.fromItem` (`CalcSetup.lua:2415`, defaulting nil reqs to `0`).
   - In `calc.lua` (`<= 395` lines): Inside `M.calc_what_if`'s `pcall` block, when `args.includeMechanicDiff == true`, capture `beforeMech` before ops and `afterMech` right after `sidebar = U.sidebar()` (BEFORE revert!), returning `mechanicSnapshot = { before = beforeMech, after = afterMech }`. Leave default `calc_what_if` (when `includeMechanicDiff` omitted) 100% unchanged!
   - Create `tests/test_mechanic_audit_lua.py` (including `test_meta_socket_cap_and_unlock_constraint` as Mutation #3 target!): tests `Master of the Arena` (`55483`) missing `43370` `unlockConstraint` + Oracle `ascendancyMismatch` via XML import, Duelist `Untouchable` (`56910`) resolved stats + `baseBlockChance == 0` even with Dual Swords `Parry`, `Summon Squire` (`Tree:52006`) legal 5-socket config (`Perforate` + `Romira's Requital` + `Open Wound II` + `Uruk's Smelting` persisted across XML reload!) vs illegal 6-socket rejection (`"exceeds 5 shared sockets"`), unapplied `Open Wound II` on bare `Summon Squire`, bare `Sword Slash` & `Sigil of Power` live free support suggestions (`Prolonged Duration I`/`Magnified Area I`), and `calc_what_if(includeMechanicDiff=true)` capturing before/after snapshot and reverting cleanly.
3. **Verification:** `python -m pytest -q tests/test_mechanic_audit_lua.py tests/test_gems.py tests/test_combo_primitives.py tests/test_parity_b.py tests/test_skill_inspect.py`

#### Task H (Worker H — Ground-Truth `mechanics.py` & 100% PoB2-Legal `rules_martial.py` / `rules_caster.py`)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/synergy/mechanics.py` (stay `<= 380` lines)
   - `src/pob2_mcp/synergy/rules_martial.py` (stay `<= 310` lines)
   - `src/pob2_mcp/synergy/rules_caster.py` (stay `<= 320` lines)
   - `tests/test_synergy_graph.py` (ONLY update line 114 mistaken `Perforate` stance-producer assertion to ground truth!)
   - `tests/test_ground_truth_mechanics.py` (NEW, `<= 250` lines)
2. **Exact changes (Golden Exemplar: `mechanics.py:259-299`):**
   - In `mechanics.py`:
     - Replace dead SkillTypes (`SkillConsumesBleed` -> `SkillConsumesBleeding`, `SkillConsumesFullyBrokenArmour` -> `ConsumesFullyBrokenArmour`, remove `CreatesBell`, `Trap` -> `ThrowsTrap`/`TriggeredByTrap`, `Triggers` -> `TriggersOtherSkill`/`Meta`, add `AppliesParried`, `CanGainGlory`, `ConsumesRage`, `CreatesSandDisk`).
     - Fix negative stat guard (`cannot_cause_bleeding`, `cannot_inflict_blind`, `never_shock`, `cannot_break_armour`, `cannot_stun`) evaluated per-`statSet` (only strip a state if ALL active/damaging statSets carry the negative stat, so `Charged Slash` StatSet 1 still produces `shock` while `Glacial Cascade` still strips `freeze`!).
     - Separate `sand_disk` (`CreatesSandDisk`) from `sand_stance`; ONLY `EntersReadiedStance` skills (`Bloodied Blade`, `Sand Scour`, `Gladiator's Prowess`) produce stances! Add `blind` state (`Sand Scour`, `Surprise Attack`, `Blinding Potency`, `Blindside`, `Sand and Death`, `Flash Grenade`).
     - Fix `glory` (`CanGainGlory`, `active_skill_requires_X_glory` — `Sandblast`, Banners, `Hammer of the Gods`, `Liberator's Chariot`), `valour` (`Honourbound` only, NOT Banners), `rage` (remove `berserk` producer; fix `Blood Rage` consumer), `combo` (remove `combo_index` false match on `Perforate`), `parried` (`Shattering Parry` consumes `parried` -> produces `armour_break`; `Exploit Weakness` consumes ONLY `armour_break`), `pin` (`Breaking Pin` consumes `pin` -> produces `armour_break`), `heavy_stun`/`primed_stun` (`Gladiator's Prowess`/`Sand Scour` consume `primed_stun` -> produce `heavy_stun`; stop `Parry` self-stun matching), `armour_break` (`Armour Demolisher I/II`/`Uruk's Smelting` scale `armour_break` via `scalesWith`, NOT `produces`; remove `Splinter`), `fissure` (remove `Shield Wall`).
     - Fix `_classify_role` precedence (`companion_minion`/`warcry`/`curse_mark`/`aura_buff` before `meta_trigger`!) and fix `_PROTECTED_HINTS` (`Ancestral Crescendo`, `Exploit Weakness`, `Uruk's Smelting`, `War Banner`, plus add `Eroding Sands`, `Breaking Pin`, `Blinding Potency`, `Surprise Attack`, `Blindside`, `Armour Demolisher`, `Rending Apex`, `Crescendo`).
   - In `rules_martial.py` & `rules_caster.py`:
     - Fix ALL inaccuracies uncovered by research & Cold Audit:
       - `duelist_knight_bleed_stance_squire`: model `Gladiator's Prowess` (dual swords -> Blood+Sand Stance), `Sand Scour` (100% Blind + Sand Stance + `CanCancelActions`), `Sandblast` (Glory Sand Disks + `Eroding Sands`), `Bloodthirst` on Melee Hit skill (`Perforate`/`Sword Slash`, NOT `Berserk`!), `Summon Squire` 5-socket Meta kit (`Perforate` + `Romira's Requital` + `Open Wound II` + `Uruk's Smelting` = 4 shared sockets `<= 5`, with `Open Wound II` `onSkill="Perforate"` NOT `"Summon Squire"`!), Dual/2H Sword `Parry` + `Shattering Parry`, `Breaking Pin` + `Pin`, `Ancestral Crescendo` (Ancestrally Boosts Final Strike), `Exploit Weakness` (Broken Armour ONLY, drop `"/ Stun"`), `War Banner` Glory. Keep `Combat Frenzy`, `Pin`, `Charge Profusion II`, `Haemocrystals`, `Ancestral Crescendo`, `Shattering Parry`, `Berserk`, `Summon Squire` present so existing Knight tests stay green!
       - `duelist_master_at_arms_bleed_manifold`: remove active skill `Haemorrhage` from supports list, fix `Sandblast`/`Ancestral Crescendo`.
       - `warrior_warbringer_shield_wall_totems`: remove illegal `Branching Fissures I` on `Shield Wall`.
       - `warrior_smith_kitava_forge_trigger`: replace non-existent support `"Combust"` with `Combustion`, note `Fire Spell on Hit` / `Fire Spell on Melee Hit`.
       - `sorceress_disciple_varashta_djinn`: replace Djinn names with real PoB2 summon gems (`Navira, the Last Mirage`, `Kelari, the Tainted Sands`, `Kelari's Malediction`, `Ruzhan, the Blazing Sword`); pair `Commandment` ONLY with the 3 `CommandableMinion` Djinn gems (NOT `Kelari's Malediction`!).
       - `cross_armour_break_payoffs` & `cross_companion_aura_kits`: remove illegal `Exploit Weakness` on `Sunder`, remove `Splinter`, clarify `Uruk's Smelting` amplifies Armour Break & `Open Wound II` attaches to Attack+Hit skills (including inside Squire).
   - Create `tests/test_ground_truth_mechanics.py` (including `test_ground_truth_producers_and_legal_supports` as Mutation #1 target!): proves exact ground-truth classification of `Sandblast`, `Gladiator's Prowess`, `Sand Scour`, `Bloodied Blade`, `Perforate`, `Sword Slash`, `Eroding Sands`, `Breaking Pin`, `Shattering Parry`, `Armour Demolisher II`, `Uruk's Smelting`, `Exploit Weakness`, `Blinding Potency`, `Blindside`, `Surprise Attack`, `War Banner`, `Charged Slash`, `Summon Squire`, AND runs a live PoB2 `canGrantedEffectSupportActiveSkill` legality sweep over EVERY curated support pairing in `rules_martial.py` and `rules_caster.py` covering all 3 PoB2 semantics: (a) direct support -> active `grantedEffect`, (b) support -> active's non-support `additionalGrantedEffects` (`Temper Weapon` + `Combustion`), and (c) Meta group -> socketed active checked against Meta's hidden `support=true` `additionalGrantedEffect` + supports checked against the Meta skill OR any socketed active in that group!
3. **Verification:** `python -m pytest -q tests/test_ground_truth_mechanics.py tests/test_synergy_graph.py`

---

### Checkpoint 2 — Python Orphan/Meta/Bare Engine & Full MCP Toolset Wiring (Serial I -> J)

#### Task I (Worker I — Orphaned-Mechanic Consistency Engine & Meta/Bare Auditor)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/synergy/meta_and_bare.py` (NEW, `<= 250` lines)
   - `src/pob2_mcp/synergy/consistency.py` (NEW, `<= 340` lines)
   - `tests/test_orphan_meta_bare.py` (NEW, `<= 280` lines)
2. **Exact changes (Golden Exemplar: `spirit_slots.py:224-307`):**
   - `meta_and_bare.py`:
     - `audit_meta_skills(raw_mech)`: enforces `nonBaseGemCount <= 5` on all 36 PoB2 Meta skills (`meta_socket_cap_exceeded` critical), detects `bare_meta_skill` (0 socketed active skills -> `high`, or `medium` for standalone Attack Meta skills like `Pounce`/`Hand of Chayula`), and detects `split_companion_meta_group` (separate player-socketed group duplicating/splitting a companion skill while a Meta companion like `Summon Squire` is present -> `high`). Returns `{ ok, totalMetaSkills, groups, issues }`.
     - `audit_bare_granted_skills(raw_mech)`: inspects bare (`0`-support) usable **non-Meta** (`not isMeta`) `"Default Attack"` / `"Item:..."` / `"Tree:..."` skills (`isBareUsable == True`), skipping `"Explode"`, `"Thorns"`, disabled, `noSupports`/`cannotBeSupported`, and pure Spirit-costing passive Sceptre/tree auras (`Discipline`, `Purity of *`, `Malice`, `Impurity`, `Transience`, `Life Remnants`, `Sorcery Ward`, `Blood of the Arena`), returning actionable recommendations with `skill`, `source`, `slot`, `weaponSets`, `severity` (`high` for active Parry on Parry-consumer builds, `medium` for usable `Sword Slash`/`Sigil of Power`/etc.), and live PoB2-verified `suggestedSupports`.
   - `consistency.py`:
     - `analyze_build_mechanics(raw_mech)`: derives ground-truth build-wide AND per-group producers (from live active skills via `classify_skill_mechanics`, support producer grants like `Shattering Parry`/`Eroding Sands`/`Breaking Pin`/`Pin`/`Surprise Attack`/`Rending Apex`/`Corrosion`/`Rage`/`Bloodthirst`/`Maim`, and equipped item/passive producers), then runs:
       1. `orphanedPassives`: unmet `unlockConstraint` (`missingNodes` OR `ascendancyMismatch` -> `critical`), dead single-mechanic passives/travel smalls (`Champion of Sarn`, `Champion of Theopolis`, `Master of the Arena`, `Blind Effect %` `49326`/`60831`, `Blistering Sandstorm` `52684`, Poison/Ignite/Chill/Freeze/Shock/Pin/Armour Break/Impale/Bleed/Curse/Mark/Banner/Companion/Totem/Minion/Warcry/Parry/Charge passives with 0 producer -> `high`), hybrid dead-mechanic passives (`Untouchable` / Block passives whenever passive `baseBlockChance == 0 and effectiveBlockChance == 0`, regardless of Dual-Sword `Parry`/`ActiveBlock` -> `medium`). Never false-positive on generic Life/Armour/Resist/Attribute/Attack/Spell/Crit/Speed nodes!
       2. `orphanedSupports`: PoB2-rejected `unappliedSupports` (`critical`), local-link mechanic scalers missing a producer on THAT group (`Armour Demolisher I/II`, `Uruk's Smelting`, `Breaking Pin`, `Blinding Potency`, `Charge Profusion I/II` -> `high`), cross-skill consumers missing build-wide producer (`Haemocrystals`, `Exploit Weakness`, `Blindside` -> `high`), and `Open Wound`/`Open Wound II` on a skill with `cannot_cause_bleeding`.
       3. `orphanedSkillsAndConfig`: active consumers missing build-wide producer + combat config flags (`conditionEnemyBlinded`, `conditionEnemyPinned`, `conditionEnemyArmourBroken`, `conditionEnemyBleeding`, `conditionEnemyPoisoned`, `bannerPlanted`, etc.) enabled with 0 producer (`medium`).
       4. Merges `metaSocketAudit` and `bareGrantedSkills`, sets `ok = (no critical issues and no high orphanedPassives/orphanedSupports)` and exposes `hasCriticalIssues: bool` (so `audit_spirit_and_slots["ok"]` only fails on critical issues!).
     - `diff_mechanic_consistency(before_raw, after_raw)`: compares before vs after `activeProducers` and orphan sets, returning `{ hasRegressions, lostProducers, gainedProducers, newlyOrphanedPassives, newlyOrphanedSupports, newlyOrphanedConsumers, resolvedOrphans, warnings }`.
   - Create `tests/test_orphan_meta_bare.py` (including `test_duelist_knight_orphans_meta_and_bare` as Mutation #2 target!): tests the EXACT user Duelist Knight scenario (`Sandblast` + `Champion of Theopolis` + `Champion of Sarn` + `Master of the Arena` + `49326`/`60831`/`52684` + Dual-Sword `Untouchable` with `baseBlockChance == 0` + `Armour Demolisher II` without Armour Break producer -> flags all dead passives & support; then swapping in `Sand Scour` + `Eroding Sands` resolves Sand Stance, Blind, and Armour Break orphans cleanly!), tests `Master of the Arena` unmet `unlockConstraint` + Oracle `ascendancyMismatch`, tests `Summon Squire` 6-socket over-cap & split-group detection (and verifies bare `Summon Squire` is NOT duplicated in `bareGrantedSkills`), tests bare `Sword Slash` recommendations, tests XML-loaded untiered `Blindside` orphan detection, and tests `diff_mechanic_consistency` catching newly stranded passives/supports when removing `Sand Scour` or `Pin`!
3. **Verification:** `python -m pytest -q tests/test_orphan_meta_bare.py`

#### Task J (Worker J — MCP Toolset Wiring, Docs & Stdio E2E)
1. **Owned files (EXACT):**
   - `src/pob2_mcp/synergy/spirit_slots.py` (stay `<= 355` lines)
   - `src/pob2_mcp/toolset_synergy.py` (stay `<= 150` lines)
   - `src/pob2_mcp/toolset_assembly.py` (stay `<= 235` lines)
   - `src/pob2_mcp/toolset_calc.py` (stay `<= 145` lines)
   - `src/pob2_mcp/toolset_advice.py` (stay `<= 270` lines)
   - `src/pob2_mcp/app.py` (stay `<= 148` lines)
   - `src/pob2_mcp/knowledge/synergies.md` (stay `<= 115` lines — ZERO `"Deadeye"`!)
   - `README.md` (stay `<= 285` lines)
   - `tests/test_orphan_mcp_e2e.py` (NEW, `<= 260` lines)
2. **Exact changes (Golden Exemplar: `toolset_synergy.py:67-102`):**
   - `spirit_slots.py`: accept optional `mech_audit: dict | None = None` in `analyze_spirit_and_slots`; attach `metaSocketAudit`, `bareGrantedSkills`, and `mechanicConsistency` cleanly, flipping `ok = False` ONLY when `metaSocketAudit["ok"] is False` or `mechanicConsistency["hasCriticalIssues"] is True` (preserving `tests/test_synergy_e2e.py:130`!).
   - `toolset_synergy.py`: register `@server.tool() async def audit_mechanics() -> str`, and fetch `audit_mechanics` inside `audit_spirit_and_slots` to pass `mech_audit`.
   - `toolset_assembly.py`: add optional `socketedSkills: list[Label] | None = None` on `Group`; attach `mechanicAudit` to `damage_audit` and `combat_report`; capture before/after `audit_mechanics` around `assembly_apply` inside `assemble_build` to attach `editImpact` (`diff_mechanic_consistency`) and `mechanicAudit`!
   - `toolset_calc.py`: pass `includeMechanicDiff=True` into `calc_what_if`, pop `mechanicSnapshot`, attach `editImpact` and `mechanicAudit` cleanly.
   - `toolset_advice.py`: when `current` is truthy (`intent="improve"`), attach `evidence["mechanicAudit"] = analyze_build_mechanics(await run("audit_mechanics"))` and append `{"tool": "audit_mechanics", "args": {}}` to `next_calls` (succeeds cleanly on empty builds!).
   - `app.py`, `knowledge/synergies.md` (keep `# PoE2 Cross-Skill Synergies & Combo Engine`, ZERO `"Deadeye"`!), `README.md`: document `audit_mechanics`, `socketedSkills`, Meta 5-socket ceiling, bare granted skills, and `editImpact`.
   - `tests/test_orphan_mcp_e2e.py` (including `test_edit_impact_and_meta_stdio_e2e` as Mutation #4 target!): live `mcp.client.stdio` E2E test proving `audit_mechanics`, `audit_spirit_and_slots`, `damage_audit`, `combat_report`, `build_advice(intent="improve")`, `assemble_build` (`socketedSkills` + 5-socket rejection + `editImpact`), and `what_if` (`editImpact` catching newly orphaned passives/supports when removing `Sand Scour` while reverting cleanly!).
3. **Verification:** `python -m pytest -q tests/test_orphan_mcp_e2e.py tests/test_synergy_tools.py tests/test_synergy_e2e.py tests/test_advice.py tests/test_assembly.py tests/test_parity_b.py tests/test_guides.py tests/test_client_stdio.py tests/test_equipment_stdio.py`

---

## 4. Checkpoints & Fresh Lead Contract

- **CP1 (Parallel Workers G & H):** Audit ownership/diffs/line counts (`<= 400`), run `compileall`, CP1 pytest shard, full-repo `anti_slop_lint`, path-scoped commit, log SHA in `plan.md`.
- **CP2 (Serial Workers I -> J):** Audit ownership/diffs/line counts, run `compileall`, CP2 pytest shard, full-repo `anti_slop_lint`, path-scoped commits.
- **Proof, Defect Records & Blind QA (Post-CP2):**
  1. Dedicated Mutation Verification Worker executes all 4 one-line fault mutations below (fail -> exact reverse edit -> green) AND writes `.rehab/defects/<slug>.json` records per `tools/rehab/DEFECTS.md` with exact LF-normalized `sha256` digests.
  2. Lead independently runs:
     - `python -m compileall -q src`
     - Full `python -m pytest -q` across ALL tests (`0` failures, `0` skips)
     - `python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json`
     - `python -IB tools/rehab/test_verify_changes.py`
     - `python -IB tools/rehab/test_defects.py`
     - `python -IB tools/rehab/verify_changes.py --fix --base 082d61c` *(ALWAYS pass `--base 082d61c` after CP1/CP2 commits so `defect_guard.py:139` validates all Milestone 2 paths; recompute LF-normalized `sha256` if any proof test file changes after Blind Evaluation!)*
     - `python -IB tools/rehab/verify_changes.py --audit-defects`
     - `python -IB tools/rehab/check_continuity.py`
  3. Clean-Context Blind Evaluator runs live `mcp.client.stdio` against all 4 real-world failure scenarios.
  4. Lead commits `.rehab/defects/*.json` + `plan.md` cleanly via path-scoped `git add -- ...`. Do NOT push.

### Lead Rules
- Lead writes **NO** product, test, linter, or skill code — ONLY updates `plan.md`, inspects git/diffs, runs verification, dispatches workers, and commits named paths.
- Workers NEVER set `REHAB_ROLE=lead`, NEVER write to Git, NEVER edit `plan.md` or `protected_paths`, NEVER weaken existing tests (except the single explicitly authorized ground-truth correction at `tests/test_synergy_graph.py:114`).
- Concrete Handoff Cap: stop/hand off at ~50% context OR `<= 2` checkpoints / `8` dispatches.

---

## 5. One-Line Fault Mutation Matrix (AC7–AC10)
1. **Mutation #1 / AC7 (`tests/test_ground_truth_mechanics.py::test_ground_truth_producers_and_legal_supports`):** In `src/pob2_mcp/synergy/mechanics.py`, mutate `EntersReadiedStance` guard to allow `CreatesSandDisk` as `sand_stance` producer -> assert `Sandblast` test fails -> reverse -> green.
2. **Mutation #2 / AC8 (`tests/test_orphan_meta_bare.py::test_duelist_knight_orphans_meta_and_bare`):** In `src/pob2_mcp/synergy/consistency.py`, mutate `orphanedPassives` check to skip `blind` / `sand_stance` check -> assert Duelist Knight orphan test fails -> reverse -> green.
3. **Mutation #3 / AC9 (`tests/test_mechanic_audit_lua.py::test_meta_socket_cap_and_unlock_constraint`):** In `src/pob2_mcp/lua/api/gem_helpers.lua`, mutate Meta 5-socket check (`> 5` -> `> 9`) -> assert 6-socket `Summon Squire` rejection test fails -> reverse -> green.
4. **Mutation #4 / AC10 (`tests/test_orphan_mcp_e2e.py::test_edit_impact_and_meta_stdio_e2e`):** In `src/pob2_mcp/toolset_calc.py`, mutate `what_if` to omit `includeMechanicDiff` -> assert `what_if` `editImpact` test fails -> reverse -> green.

---

## 6. Milestone History & Cold Review Ledger

### Milestone 1 Summary (`152b7f0..082d61c`, Completed)
- `7098b8f` (CP1 Lua), `e3baa5f` (CP2 27-Ascendancy Graph + Spirit/Swap), `72d68d9` (CP3 Task E MCP tools), `9540067` (CP3 Task F `generate_build` + E2E), `5572380` (Blind Evaluator amendment), `082d61c` (Final ledger). Verified: `246 passed, 0 failed, 0 skipped`, 6/6 mutations, `anti_slop_lint` 0 errors, Blind Evaluator PASS AC1–AC6.

### Milestone 2 Cold Review & Checkpoint Ledger
- **Cold Plan Audit (`faa8ecb0`, 2026-12-20):** Incorporated all 7 blocking findings + 5 recommendations directly into Sections 1–5 above (Meta support validation against `baseGem` OR `socketedSkills`, `describe(group)` multi-active/fromTree handling, staged in-place source-group updates preserving weapon-set locks, real PoB2 bare support names `Prolonged Duration I/II`/`Magnified Area I/II`/`Rapid Casting I`, pinned `support` + `statSets` element contract in `audit_mechanics`, `CalcDefence.lua:933-951` passive `baseBlockChance` for `Untouchable` ignoring `ActiveBlock`/`Parry`, 3-semantic curated support legality sweep + `Open Wound II`/`Commandment` fixes, excluding `isMeta` from `isBareUsable`, `unlockConstraint.ascendancyMismatch`, live `activeSkill.effectList`, `Pounce`/`Hand of Chayula` severity, XML fixtures for untiered `Blindside`/`Rending Apex`, `--base 082d61c` for `verify_changes.py --fix`, and `calc.lua` snapshot inside `pcall`).
- **CP1 (`663feed`):** DONE — 11 files (`mechanic_audit.lua` 238L, `init.lua` 80L, `gem_helpers.lua` 284L, `gems.lua` 376L, `calc.lua` 390L, `test_mechanic_audit_lua.py` 221L, `mechanics.py` 375L, `rules_martial.py` 246L, `rules_caster.py` 289L, `test_synergy_graph.py` 149L, `test_ground_truth_mechanics.py` 230L). Verified: `compileall` exit 0, full-repo `anti_slop_lint` PASS (0 errors), 30 passed in 52.83s (0 failures, 0 skips), 105/105 curated pairings legal against live PoB2 v0.26.0.
- **CP2 (`66fae52` + `1bbdeae`):** DONE — Task I (`66fae52`, 3 files: `meta_and_bare.py` 214L, `consistency.py` 333L, `test_orphan_meta_bare.py` 258L; 5 passed) + Task J (`1bbdeae`, 9 files: `spirit_slots.py` 330L, `toolset_synergy.py` 114L, `toolset_assembly.py` 189L, `toolset_calc.py` 121L, `toolset_advice.py` 251L, `app.py` 138L, `synergies.md` 92L, `README.md` 255L, `test_orphan_mcp_e2e.py` 247L; 22 passed in worker + 10 passed in Lead smoke, full-repo `anti_slop_lint` PASS 0 errors).
- **Fresh QA Lead Handoff (post-CP2, 2 checkpoints / 4 workers complete):** Handing off 4-Mutation Proof Matrix, `.rehab/defects/*.json` native proof records, Full Regression Suite (`0` failures, `0` skips), `verify_changes.py --fix --base 082d61c`, `--audit-defects`, `check_continuity.py`, Clean-Context Blind Evaluator, and final path-scoped commit to a Fresh Isolated QA Lead reading `plan.md` cold.
- **Blind Evaluator (`1ac8bd8d`, 2026-12-20) & Dynamic Amendment (`7f4fead`):** Live `python -m pob2_mcp doctor` (exit 0, PoB2 `v0.26.0`, `luajit=true`) and live `mcp.client.stdio` (`52` tools, `audit_mechanics` exposed) passed all 4 real-world scenarios: (S1) L90 Duelist Knight Dual-Sword build caught all 6 dead stance/blind passives (`23537`, `43370`, `55483`, `49326`, `60831`, `52684`), zero-block `Untouchable` (`56910`, `baseBlockChance==0`), `Armour Demolisher II` orphan, and bare `Sword Slash`/`Parry` with 6 free supports each; repair with `Sand Scour + Eroding Sands` + `Gladiator's Prowess` resolved all stance/blind orphans; both `what_if(keep=False)` (clean rollback) and live `assemble_build` emitted `editImpact.hasRegressions=true` with lost producers & newly orphaned passives; (S2) unmet `unlockConstraint` (`55483` without `43370`) flagged `critical` and flipped `audit_spirit_and_slots.ok=false`; (S3) `Summon Squire` bare (`bare_meta_skill`, not duplicated in `bareGrantedSkills`), legal 4/5 shared sockets (`Perforate` + `Romira's Requital` + `Open Wound II` + `Uruk's Smelting`) persisted across XML reload, 6-socket rejected (`exceeds 5 shared sockets`), XML-loaded 6-socket + split `"Squire - Perforate"` flagged `meta_socket_cap_exceeded` (`critical`) & `split_companion_meta_group` (`high`); (S4) ground-truth `inspect_skill` (`Sandblast`, `Gladiator's Prowess`, `Sand Scour`, `War Banner`, `Exploit Weakness`) and `find_synergies` across all 27 ascendancies (28 packages, 0 unavailable catalog entries, 83/83 curated pairings legal across all 37 package sets). Amendment `7f4fead` (`3e430e39`) fixed all 3 actionable Blind Evaluator defects: filtered `configTab.input` against `GetDefaultState` + JSON object metatable in `mechanic_audit.lua` (243L, no false-positive `companionInPresence`), added `ready_stance` (`7094`/`16234`/`40318`) & `\bbreak\s+\d+%\s+(?:increased|more)\s+armour\b` (`14091`) passive rules in `consistency.py` (334L), replaced untiered `Rending Apex` note in `rules_martial.py` (246L), and added regressions in `tests/test_orphan_meta_bare.py` (267L).
- **4-Mutation Proof Matrix (`eaa20c01`, All 4/4 Verified Fail -> Byte-for-Byte Reverse -> Green):**
  1. AC7 (`mechanics.py` `_STANCE_PRODUCER_TYPES += "CreatesSandDisk"`): `test_ground_truth_producers_and_legal_supports` exit 1 at line 84 -> reversed -> `1 passed, 0 skipped`.
  2. AC8 (`consistency.py` skip `blind`/`sand_stance` in `_audit_passives`): `test_duelist_knight_orphans_meta_and_bare` exit 1 at line 92 (`43370` missing) -> reversed -> `5 passed, 0 skipped`.
  3. AC9 (`gem_helpers.lua` Meta cap `> 5` -> `> 9`): `test_meta_socket_cap_and_unlock_constraint` exit 1 at line 132 -> reversed -> `2 passed, 0 skipped`.
  4. AC10 (`toolset_calc.py` omit `includeMechanicDiff=True`): `test_edit_impact_and_meta_stdio_e2e` exit 1 at line 186 (`KeyError: 'editImpact'`) -> reversed -> `2 passed, 0 skipped`.
- **`.rehab/defects/*.json` Native Proof Records (4/4 Validated):** `ground-truth-producers.json` (`c8a74776...`), `orphan-mechanic-audit.json` (`ed2f5e86...`, refreshed post-`7f4fead`), `meta-socket-and-bare-skills.json` (`5576f275...`), `post-edit-impact-audit.json` (`08326c70...`).
- **Final Independent Verification Suite (DONE, 2026-12-20):**
  - `python -m compileall -q src`: exit `0`.
  - Full `pytest` across 100% of `tests/test_*.py` (70 files, 4 disjoint shards: `46 + 63 + 77 + 70`): **`256 passed, 0 failed, 0 skipped`** (`256/256` collected).
  - `anti_slop_lint.py --repo . --baseline .rehab-baseline.json`: **`PASS (0 error(s))`** (`.rehab-baseline.json` empty; all files `<= 400` lines).
  - `test_verify_changes.py`: `6/6 OK`; `test_defects.py`: `3/3 OK`; `verify_changes.py --fix --base 082d61c`: `28 changed paths, 0 failures`; `verify_changes.py --audit-defects`: `0 failures`; `check_continuity.py`: exit `0` (`controls=40, routes=22, skills=2`).
  - Final Milestone 2 co-committed SHAs (passing all `pre-commit` / `commit-msg` hooks cleanly with zero bypass): `5c13632` (ground-truth producers + legal curated pairings + `ground-truth-producers.json`), `14cbb50` (Lua `mechanic_audit`, Meta 5-socket cap, bare-skill & orphan consistency engine + `orphan-mechanic-audit.json` & `meta-socket-and-bare-skills.json`), `68a18a5` (MCP `audit_mechanics`, `socketedSkills`, `editImpact`, docs + `post-edit-impact-audit.json`), plus this final `plan.md` ledger commit.
