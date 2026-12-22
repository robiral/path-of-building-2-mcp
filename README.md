# pob2-mcp

An MCP server that runs the real [Path of Building Community for Path of Exile 2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2)
calculation engine headlessly, so an LLM can inspect and create PoE2 builds.

PoB2's Lua code runs in-process (LuaJIT via [lupa](https://github.com/scoder/lupa)); the server calls the same
functions the desktop app uses. The engine host, sandbox and Lua dispatch layer come from
[path-of-building-mcp](https://github.com/robiral/path-of-building-mcp) (PoE1).

## Install

```sh
pip install -e ".[dev]"
pob2-mcp doctor
pob2-mcp selftest
```

On startup the server looks for `%APPDATA%\Path of Building Community (PoE2)`.
Set `POB2_DESKTOP_PATH` to an absolute local installation directory for another location.
The server verifies the manifest and runs an isolated snapshot of the Lua files.
It leaves the desktop app, settings and saved builds alone. Keep the data directory
(`POB2_MCP_HOME`, default `~/.pob2-mcp`) separate from the installation.

Without a desktop install, the server tries `vendor/PathOfBuilding-PoE2` in this
repo, then `PathOfBuilding` under the data directory. If both are absent, run
`pob2-mcp setup` to clone v0.26.0 there, then rerun doctor and selftest.
If verification fails, repair the installation or set `POB_PATH` to a trusted
source checkout. This override takes priority over desktop discovery.
Unset it and restart the server to resume automatic selection.

## Connect a client

```json
{ "mcpServers": { "path-of-building-2": { "command": "pob2-mcp", "args": ["serve"] } } }
```

## Generate a build

For a full equipment route, call
`generate_build(ascendancy="Deadeye", skill="Lightning Arrow", include_utilities=true)`.
Generation runs in a separate PoB instance and preserves the active build and
undo history. By default, direct calls equip core gear only (ten items for
this example) and return utility recommendations separately.

The default route covers Acts 1–6 and Endgame at level 90. Set `target_level`
from 1 to 100 to finish at that level with earlier checkpoints linked.
Use `progression` for stage-specific passive and trial budgets or floors.
Check `status`, `failures` and `skillStatus` for unavailable skills. For a
complete route, import the last stage's `code`. Import an earlier code to restore
that stage's level. Compare `combat.sustainedDPS` with `combat.burstDPS` and
check the resource limits before assuming continuous use. Equipment is modeled.
See `pob://guides/construction` for survival floors, purchases and verification.

Generation checks Life of at least ten times the stage level and nonnegative
fire, cold and lightning resistances after penalties. Supply `floors` to
override individual thresholds or add checks such as `PhysicalMaximumHitTaken`.
A missing or low value fails the check. A failed stage has no share code.
These minimums do not guarantee survival.

At each stage, inspect `optimizations` for the search on each equipped core
base and `utilities` for recommendations and skips. Per slot, `trial_limit`
caps screened combinations (1–100, default 24) and `finalist_limit` caps
measured finalists (1–5, default 1). This bounded search can miss stronger
combinations. Acquisition and crafting costs remain unknown.

For early maps, try `generate_build(ascendancy="Stormweaver", skill="Spark",
target_level=70, budget_mode="league_start")`. The last checkpoint is still
called Endgame. Its passive and ascendancy budgets reflect level 70. The
default level 90 route has a larger budget.

Read each stage's search results in order.

- `search` compares subsets of the initial supports. `supportSearch` reports
  catalog candidates considered, up to 16 exchange trials and sustained boss
  DPS before and after selection. A retained group indicates rollback.
- `reservationSearch` tests up to 16 options for one additional persistent
  group after gear and support selection. Check `selected`, `excluded`,
  `availableSpirit` and the quest reward assumption. A selected group lists
  its gem requirements, supports, Spirit cost and native buff evidence.
  `modeledUptime=1` assumes the effect stays active. Actual uptime and gem
  availability are unverified. Inspect `combat.states[0].sources` for effects
  already included in PoB and exclusions such as Mana Tempest.
- The generator reloads each code and checks all socket groups, including
  secondary gems and their enabled state. Pass `include_synergies=true` to
  socket verified combo enablers and Spirit buffs with snapshot/rollback checks
  (always `includeInFullDPS=false`, skipping minion active skills that mark
  sustain unknown). Inspect top-level `synergyPlan` plus per-stage
  `synergyPackage`, `blindSpots`, and `spiritAudit`, then use `inspect_loadout`
  and `combat_report` after import to review the result.

The catalog includes granted and hidden skills. A compatible support list
alone cannot establish that a skill meets attribute, weapon or Spirit gates,
deals damage on its own or has a known resource cost. For example, level 12
Skeletal Sniper can fail sustain checks. The compatibility sweep covers
individual entries. Generated examples sample specific skill and ascendancy
pairings, and the bounded searches can miss other combinations.

## Plan a crafted upgrade

For an existing build, inspect the active loadout and run `combat_report`.
Use `get_mod_pool` and `get_implicits` to choose a base and legal affixes.
Check the specification with `validate_item`, then use `craft_item` for PoB text.
Use `optimize_item` to search a slot for sustained Boss DPS within survival floors.
These tools leave the build unchanged. Apply approved raw text with `assemble_build`,
remeasure, and use `undo` to revert.

`estimate_crafting_cost` models ordered draws and resets. Binary PoB weights
only show eligibility. See [the crafting guide](src/pob2_mcp/knowledge/crafting.md)
or `pob://guides/crafting` for an opt-in PoE2DB example and price requirements.

## Build advice

Start with `build_advice(intent="create", ascendancy="Deadeye", archetype="Lightning Arrow")`
for a league starter. For a loaded build, use `intent="improve"` and specify a goal
and scope, such as faster boss kills with quiver changes only. Answer any
clarification questions before making changes. Advice leaves the build intact.

- `search_skills` checks gem variants, tags, tiers and requirements.
  `ascendancy_nodes` reads node text. Confirm actual gem access and trial rewards in game.
- `inspect_loadout` reads equipped items, allocated passives and skill groups.
  Discover options with `equipment_candidates`, `passives_search`, `gems_supports`
  and `combat_options`. After approval, apply scoped edits with `assemble_build`
  and compare `combat_report` before and after. One `undo` reverts the batch.
- `check_budget` checks a complete basket in `league_start`, `capped` or
  `unlimited` mode. Supply same-league, same-currency quotes observed within
  24 hours. Advice works offline. For `discover_league`, call `economy_leagues()`
  and retry with its `current` ID. Keep an explicit league. If offline, supply
  the league and dated offers or leave affordability unknown.
- `lookup_price(name="Runeseeker's Call", category="UniqueWeapons", league=...)`
  returns poe.ninja estimates. Choose the matching variant's `purchase`.
  Verify availability and rare rolls manually on PoE2 trade.
- `rank_upgrades` compares one slot using raw PoB items paired with purchases,
  prior purchases, a cap and absolute stat floors. Apply an approved choice and remeasure before ranking another slot. See the economy guide for arguments.

For any create route, read `evidence.route` alongside `pob://guides/stages`.
Check `list_loadouts()`. After approval, `create_loadout(name="Act 2", resistance_penalty=-10)`
copies and activates the current tree, equipment selection, skills and config.
`select_loadout(name="Act 2")` switches back to those sets. Level and item inventory
are shared. Import `export_build` into a separate desktop PoB copy for edits.
With approval, reload its code via `load_build(source=...)` and verify `get_stats`.

Read the resource index at `pob://guides`. The bundled guides cover
the Deadeye starter and endgame transitions (`pob://guides/progression`),
cross-skill combo mechanics (`pob://guides/synergies`), damage and skill feel
(`pob://guides/combat`), and pricing (`pob://guides/economy`).

## Cross-skill synergies and blind spots

- `inspect_skill(skill, gem_level, include_level_curve)` inspects any PoE2
  active or support gem (including untiered, Lineage, and item/tree-granted
  skills) for stat sets, quality, level curve, mechanical producer/consumer
  tags, and PoB2 v0.26.0 blind spots.
- `find_synergies(skill, ascendancy, tag, include_active_build)` combines
  curated PoE2 1.0 combo packages across all 27 ascendancies with live PoB2
  producer-consumer chains, protected non-DPS-bar enabler supports, Spirit
  stacks, companion/unique kits, and weapon-swap hints.
- `audit_mechanics()` audits active mechanic producers (build-wide, per-group,
  and gear/passives), orphaned passives (unmet `unlockConstraint` prerequisites
  and dead single/hybrid mechanic nodes such as stance, Blind, or passive Block
  at 0% base block), orphaned local-scaler/consumer/unapplied supports, dead
  combat config flags, Meta 5-socket ceilings and split companion groups, and
  bare usable weapon/item/tree-granted skills (`bareGrantedSkills`, e.g.
  `Sword Slash`, `Parry`, `Sigil of Power`) with live 0-Spirit support ideas.
- `audit_spirit_and_slots(target_level, enemy_level)` checks Spirit budget
  and ascendancy modifiers, the 9-slot active skill cap (excluding
  `fromItem`/`fromTree` skills), the 1-per-name Lineage support cap, low-level
  20% quality utility gem recommendations, the Level 18 target-level cap floor
  for Curses / `Frost Bomb` / `Thunderstorm`, max-level Spirit scaling for
  persistent Skeletal Minions, plus embedded `metaSocketAudit`,
  `bareGrantedSkills`, and `mechanicConsistency`.
- `suggest_weapon_swap(archetype, verify_sets)` plans Weapon Set 1/2/3 roles
  and verifies live weapon sets for attribute-brick and Spirit-drop traps.
- `gems_supports` accepts `role` (e.g. `pin_enabler`, `charge_enabler`) and
  `include_lineage=true` to surface Lineage supports alongside enabler tags.
- PoB2 v0.26.0 `blindSpots` (empty `baseFlags={}`, unmapped passives, item
  mods, and `SkillStatMap` stats, plus multi-statSet skills) and `mechanicAudit`
  are surfaced directly in `inspect_skill`, `find_synergies`, `damage_audit`,
  `combat_report`, `build_advice(intent="improve")`, and `generate_build`. See
  `pob://guides/synergies`.

## Build and calculation tools

`list_classes`, `new_build`, `load_build` (share code, XML, saved file), `export_build`, `build_info`,
`set_character`, `undo`, `snapshot`, `compare_snapshot`.

Use `item_slots` to find empty slots and read equipped item text. Use
`skill_stats(group=2, stats=["CombinedDPS", "ManaCost"])` to inspect an enabled
group from `inspect_loadout`. Select it with `set_main_skill(group=2)`.
An `assemble_build` gem edit replaces the main group by default. Pass
`preserveSecondary=true` or use `addGroups` to keep or upsert secondary enabler
groups (including in-place updates of `Default Attack`/`Item:`/`Tree:` granted
groups), with per-group `socketedSkills` (for Meta skills such as `Summon Squire`,
`Cast on *`, and `Blasphemy`, enforcing the 5-socket shared cap across
`socketedSkills` + `supports`), `gemLevel`, `quality`, `weaponSets`, and `label`.
Supplying `groups` without `preserveSecondary=true` replaces all ordinary
groups. Pass `weaponSet` on `passives` (0–3) or `equipment` (1–3) to edit
weapon-set passives and swap slots. Every `assemble_build` call returns
`editImpact` (lost/gained producers and newly orphaned/resolved passives,
supports, and consumers) and `mechanicAudit`. A failed batch preserves the
current build and undo history.

`get_config` lists supported inputs. `set_config` patches named values only.
For example, use `changes={"conditionShockEffect": null}` to clear an override.
Check the enemy and calculation mode in `context` when comparing `get_stats`
(MAIN) with `calc_sections` (CALCS). Use `explain_stat` for breakdowns and
read `check.by` to see whether PoB's displayed total was matched or the
components were recomputed. Trace modifiers with `mod_sources` and `parse_mod`.
`what_if` accepts `set_character`, `set_config` (including `null` overrides to
clear config entries), and `assemble_build`, returning `editImpact` and
`mechanicAudit` alongside stat changes while reverting by default.

## Reading boss damage

Before importing or comparing damage, call `pob_versions()`. Check `engineVersion`
against `clientVersion` and read `engineSource` and `guidance`. After a desktop
update, restart the MCP server and reimport the same code. An open build
keeps its original engine.

Call `damage_audit()` on the loaded build to compare the configured result,
the effects of removing custom modifiers and selected conditions, and a clean
Boss scenario. The audit preserves the build and undo history. Check
`boss.unverified`, `boss.reasons` and `boss.sustainKnown` before quoting sustained DPS.
See [the historical Lightning Arrow comparison](src/pob2_mcp/knowledge/damage-comparison.md)
or read `pob://guides/damage-comparison`.

`combat_report` defaults to a standard boss. Each state's `native` values
come from PoB. `FullDPS` includes groups marked for Full DPS. `CombinedDPS`
can represent average damage for the main skill. An average hit alone gives
no rate. Check `floorFailures` across all states before comparing damage.

`burstDPS` is the highest modeled state rate. Automatic `sustainedDPS`
accounts for passive recovery and the cost of one use. For Flame Wall,
the wall can persist between casts. Spark overlap and boss movement require
encounter evidence. Explicit state weights describe hypothetical fractions
of the fight, with any unassigned time counted as downtime.

On v0.26.0 a level 80 Witch with level 10 Cast on Critical and Spark in
one Full DPS group produced positive Full DPS and zero main-skill mana cost.
That fixture does not establish trigger frequency or the cost of triggered
casts. Check `sustainKnown` and warnings for triggers, minion revival and
secondary skills. Unknown windows contribute zero automatic sustained DPS.

## Documentation & Wiki

- [GitHub Wiki](https://github.com/robiral/path-of-building-2-mcp/wiki) (source markdown in [`wiki/`](wiki/Home.md))
- [Bundled guides](src/pob2_mcp/knowledge/) exposed in-server via `pob://guides`

## Contributing & Security

- See [CONTRIBUTING.md](CONTRIBUTING.md) for local test commands, engine integration setup, and pull request guidelines.
- See [SECURITY.md](SECURITY.md) for the sandbox model and private vulnerability reporting.

## License

`pob2-mcp` is licensed under the [MIT License](LICENSE). Path of Building Community (PoE2) Lua components referenced in `src/pob2_mcp/third_party/` remain under their respective [MIT License](src/pob2_mcp/third_party/PoB-LICENSE.md).
