# How to compare damage and skill feel

Use PoB2 v0.26.0 as a model. Ask whether the problem is clearing packs,
surviving a hit or finishing a mobile boss. Record the main skill and selected
part, enemy settings, buffs and resource cost. Use `explain_stat` and
`mod_sources` to check which modifiers actually reach that part.

Run `combat_report` with no states for a standard boss. Set absolute defence
floors such as `floors={"Life": 1500, "FireResist": 75}` and check
`floorFailures` before ranking sustained DPS. A missing measurement fails
the floor. Generation checks the same boss snapshot and rejects failed floors.

Each state's `native` values come from PoB. FullDPS includes the selected
groups. CombinedDPS describes the main skill and can represent average
damage in average mode. AverageDamage alone gives no rate. Burst uses the
highest available state rate. Automatic sustain limits repeated uses by
passive recovery and checks whether the pool can pay for one use. A single
non-stacking base DoT can persist between uses. For Flame Wall, the model
credits the wall for its duration and scales ignite separately by active time.

If `sustainKnown` is false, the automatic estimate credits zero for unknown
windows. Check trigger costs, minion revival and secondary skill timing
before supplying hypothetical state weights. These are fractions of the
whole encounter, with no lingering damage credited outside them. Spark
projectile overlap and actual time on target require encounter evidence.

## Bow attacks

[Lightning Arrow](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Skills/act_dex.lua#L4154)
has separate Projectile and Beam calculations. The arrow converts 80% of
physical damage to lightning and cannot itself chain. Impact on an enemy or
wall sends chaining beams toward nearby targets. Compare bow physical damage
and added attack lightning on the selected part. Check accuracy and mana
before paying for speed. Additional projectiles can improve coverage without
guaranteeing extra hits on one boss. Count rod bursts only when the target
stays close enough for the delayed burst.

## Slams and grenades

[Earthquake](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Skills/act_str.lua#L4072)
leaves Jagged Ground. The aftershock waits for detonation and active patches
are limited. Compare the initial hit with the aftershock separately. Try
slamming ahead of a moving enemy and stepping away. If the enemy leaves
before eruption, favour immediate hit damage over faster patch placement.

[Gas Grenade](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Skills/act_str.lua#L6666)
bounces before its fuse expires. For Necrotic Poison, aim ahead and measure
time inside the growing cloud. For a fire explosion, include the Detonator
action in the rotation. Compare poison modifiers on the sustained setup
and fire modifiers on the blast. Avoid adding a full cloud duration to an
early detonation without evidence that both occur.

## Spells and minions

[Essence Drain](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Skills/act_int.lua#L7038)
applies a chaos damage over time debuff on hit. Compare chaos and damage
over time modifiers on the debuff. Longer duration can free time to dodge
even when damage per second stays flat. Check refresh timing before assuming
each cast adds another simultaneous debuff.

[Skeletal Arsonist](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Skills/act_int.lua#L18594)
reserves Spirit per minion. At gem level 10 the base reservation is 42 each.
With 100 free Spirit, two cost 84 before modifiers. Recheck other persistent
skills and support costs. Compare minion damage and survival for ordinary
bomb throws. The command detonates another minion, so check its availability
and the damage lost while waiting for revival.

## Validate the rotation

Repeat a comparable pack and a boss phase. Record time spent moving, misses,
mana stalls and setup actions. If a setup deals 20% more damage while active
but only attacks for seven of ten seconds, it delivers 0.84 times the damage
of continuous baseline attacks, assuming equal hit chance and no lingering
damage. Report this as an estimate. PoB cannot establish actual overlap,
player timing or encounter uptime from a build file.
