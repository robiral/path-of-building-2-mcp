# Deadeye Lightning Arrow from league start to endgame

This Ranger route targets fast pack clearing with a separate boss setup. It uses
PoB2 v0.26.0. For an existing character, ask what should improve and what may
change. Read `build_info`, `inspect_loadout` and `get_stats` before suggesting a swap.
Record the active skill, tree version, warnings, life and resistances.

## Act 1 — start with a bow

Use a found or vendor bow and its basic attack until you can cut Lightning Arrow.
Search for Lightning Arrow and Lightning Rod with `max_tier=1`. Both are
[tier 1 bow attacks](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Gems.lua#L1215).
Check the actual uncut gem, level and Dexterity before switching. Tier alone
cannot establish when you obtain one. No unique or trade purchase is required.

Fire Lightning Arrow through the front of a pack, then move between shots.
At gem level 1 the [base cost is 6 mana](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Skills/act_dex.lua#L4171).
At two attacks per second that costs 12 mana per second before supports.
Try a compatible attack speed support only if a full fight is sustainable.
If you run dry, remove it and keep the slower setup while improving recovery.

## Acts 2–3 — solve isolated targets

Once available, place [Lightning Rod](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Skills/act_dex.lua#L4367)
near a stationary boss and shoot Lightning Arrow so beams can chain to the rod.
The burst has a delay. Reposition after the boss moves. If setup eats the
damage window, fall back to direct shots. Compare time to the same boss phase.

Check chance to hit before taking more damage. For frequent misses, compare
a nearby accuracy passive with accuracy on a quiver. Count travel points and
preserve Dexterity for the next gem rank. If hits land reliably but feel weak,
compare a higher physical damage bow at similar attack speed before spending
points on a distant critical strike cluster.

## Acts 4–6 — ascend and repair defences

When trials actually grant points, use `ascendancy_nodes("Deadeye")` and
check the connecting path. For frequent skill use consider
[Gathering Winds](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/TreeData/1_0/tree.lua#L26101)
for Tailwind. If narrow coverage leaves stragglers, work toward
[Endless Munitions](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/TreeData/1_0/tree.lua#L48138)
for an extra projectile. Keep using the same attacks while waiting for points.

Check PoB's [elemental resistance penalty](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Modules/ConfigOptions.lua#L113).
Acts 1–6 use 0%, -10%, -20%, -30%, -40%, -50% respectively. The default
is Endgame (-60%). Confirm the setting in desktop PoB before comparing gear.
[Quest rewards](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/QuestRewards.lua#L230)
still use Interlude labels where [world areas](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/WorldAreas.lua#L1405)
use late acts. Verify completed rewards and trials in game. Character level
alone cannot establish passive points, Spirit or permanent bonuses.

## Endgame — optimise one constraint at a time

For early maps, cover elemental resistances up to the displayed caps, then
check life, evasion, chaos resistance and recovery. If a hit kills you outright,
prioritise surviving that hit over evading more often. For example, losing
15 fire resistance from exactly 75% leaves 60%. A 1,000 fire hit now deals
400 instead of 250 before other modifiers.

For a quiver-only upgrade, keep the bow, tree and skill groups fixed. Compare
added lightning damage to attacks and accuracy on candidate quivers in a copy
of the build. Check both boss damage and pack coverage with identical enemy
settings. If the swap breaks resistance or costs more than the remaining cap,
keep the old quiver. Ask before expanding scope to a second slot. For later
critical strike investment, compare the full passive path against spending
the same points on useful bow modifiers and retaining defensive gear.
