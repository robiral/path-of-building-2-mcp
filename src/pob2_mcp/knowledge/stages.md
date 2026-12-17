# Plan a skill transition from Act 1 to endgame

Use the [PoB2 v0.26.0 gem catalog](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Gems.lua)
with the route's starter options and switch conditions. A tag match suggests
a skill to test. Confirm its damage part, actual source and equipment first.
For a broad archetype, choose an exact variant with the player and rerun
`build_advice` before committing to gear. Apply the budget gate at every step.

For a generated route, call `generate_build` with `include_utilities=true`.
Set `target_level` to stop at a specific level (1–100, default 90). Use
`progression` to limit earned passive and trial points by stage. At each
switch, compare `optimizations` with `equipment.items`, check utility skips
and confirm the skill in `gems.groups`. If `skillStatus` is `gated`, keep
the starter until the reported switch condition is met.

## Act 1

Try the available tier 1 option that shares the most useful scaling with the
target. Check its description for a delay, trigger or setup requirement.
Keep a basic attack or granted spell ready if the gem is unavailable.
Record pack time, boss time and flask use before adding one support.

## Act 2

Check the weapon slot first for an attack, gem levels and sustain for spells,
or reservation and revival for summons. Spend nearby passive points on a
shared damage type only if it benefits both skills. Include travel points.
Check all three elemental resistances after the first 10 point penalty.

## Act 3

Read the candidate node text against the chosen damage part. Check prerequisites,
downsides and uptime on a lone boss. If neither node helps, inspect the full
`ascendancy_nodes` result. Allocate only points actually earned from trials.

## Act 4

When the target is available, test it without extra supports. Verify the
level, attributes, weapon, Spirit and repeated costs. Measure time spent
standing still against a moving enemy. Keep the starter for short windows
if the new skill cannot finish its animation safely.

## Act 5

Run the same encounter with each setup. Compare time to the same phase
and recovery between hits. If the new setup stalls, remove the most
expensive support and retry before buying more damage.

## Act 6

Reserve another 10 points of each elemental resistance for endgame.
Check rings and belt for the largest gap. Preserve the attributes needed
by both setups until the switch is proven. Reject a gain that breaks them.

## Endgame

At the modeled -60 penalty, target each displayed elemental cap (normally
75%). Check chaos resistance, recovery and maximum hits separately. Set
absolute floors from the surviving setup before ranking replacements.

## Save and verify each stage

After approval, use `list_loadouts` and copy the intended active sets with
`create_loadout(name="Act 2", resistance_penalty=-10)`. This activates the
copy. Use `select_loadout(name="Act 2")` to return later. Tree, equipment
selection, skills and config travel together. Level and item inventory are
shared. Save separate exports for different levels.

Use `export_build` and import the code in desktop PoB. Save a separate copy,
edit the selected tree and skill groups, and add replacement items separately.
With approval reload the exported desktop code via `load_build(source=...)`.
Check `list_loadouts`, `inspect_loadout` and `get_stats` before continuing.
