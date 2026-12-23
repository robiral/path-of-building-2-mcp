# Generate and verify a staged build

Use `generate_build(ascendancy="Deadeye", skill="Lightning Arrow", include_utilities=true)` for a bow
attack or try Stormweaver with Spark for a spell. The engine resolves the class
from the installed tree. It plans gear, selects a usable starter, allocates
connected passives and checks the requested skill again with the new attributes.
Check `gems.groups` and its warnings before switching. A gated skill can require
a later stage. An unsupported weapon, skill or budget can interrupt the route.

## Import and verify

The [PoB2 v0.26.0 build model](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Modules/Build.lua#L637)
links tree, item, skill and configuration sets. Character level is shared.
Import the target code for all linked sets or an individual stage's code
for the correct level and all earlier sets. Generation never loads these codes
over the active build. Save a copy before replacing a build.

Acts 1 through 6 and Endgame default to levels 12, 25, 38, 50, 60, 65 and 90.
Set `target_level` from 1 to 100 to keep preceding acts and finish at the
exact level. Above 65 the final set is Endgame, including targets above 90.
The plan budgets one passive per level after the first, omits quest bonuses
and assumes 0, 0, 2, 4, 4, 6 and 8 trial points respectively. Confirm trials
and sockets in game. Elemental penalties start at zero and fall by ten per
stage. The default checks require ten Life per level and nonnegative Fire,
Cold and Lightning resistance after penalties. Aim for capped resistances.
Use `floors={"Life": 150, "EnergyShield": 20}` to override absolute minima
at every stage. These checks alone cannot establish boss survivability.

For example, at `target_level=18` the route includes Act 1 at 12 and Act 2 at 18.
Pass `progression=[{"stage":2,"points":15,"ascendancy_points":0,"floors":{"Life":200}}]`
to limit the second set to 15 total regular points and raise its Life floor.
Use one entry per generated stage (1–7). Stage floors override matching global
values. Point budgets cannot exceed level minus one or the trial points at
the last reached checkpoint. Level 1 starts with zero points.

A complete result passed the modeled checks after code reload. Partial means
some stages verified but the route failed a check or ended on a starter.
For `skillStatus="gated"`, name the actual skill and report `switchCondition`.
Blocked results supply no usable code.
Read failures and warnings before using any code. A verified result still
depends on finding suitable gear, gems and supports.

Each stage screens core gear on the selected bases. For a full equipment
code, request `include_utilities=true`. Otherwise the default bow and Spark
routes equip ten core items and only recommend extras. Inspect
`utilities.recommendations` and `utilities.skips` for recovery flasks, charm
limits, allocated jewel sockets and conditional slots such as Ring 3.
Choices use recovery and modifier priorities. Check `equipment.items` for actual gear.

PoB checks limb slots and implicits but cannot verify Incursion access.
Leave limbs disabled unless the player confirms availability. For example,
`progression=[{"stage":7,"incursion_limbs":true}]` enables recommendations
only at Endgame. Add `include_utilities=true` to equip them. Each slot can
use the same base. Attacks favor Combat Arms, spells favor Caster Arms and
legs favor life recoup. These are hypothetical midpoint rolls.

## Damage assumptions

The [Boss setting](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Modules/ConfigOptions.lua#L827)
and [Full DPS calculation](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Modules/Calcs.lua#L98)
come from PoB2. Check the reported metric. CombinedDPS is a fallback.
[Average hit](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Modules/CalcOffence.lua#L6667)
alone cannot establish damage per second.

The search tests every subset of the suggested supports, up to 32 combinations.
Compare the full set, cheapest mana rate and bare gem in `search`. The chosen
set maximizes measured sustained Boss DPS among feasible trials. A slower cast
or fewer supports can win when costs exceed regeneration. Inspect the active
and idle seconds, weights, use interval and mana cost under `combat.states`.
Passive recovery limits repeated uses. Burst assumes the skill can run at
PoB's rate. No extra charges, shock, movement, flask or leech uptime is assumed.
PoB can list the main hit's ignite separately. It needs no second activation.
The generic secondary uptime warning remains visible. Verify triggers, minions,
projectile overlap and actual boss movement separately. Use `combat_report`
for explicit hypothetical windows and keep the sum of weights at most one.

## Optional purchases

League start uses hypothetical vendor or drop targets and skips trade offers.
Replace missing rares with usable bases, then recheck requirements, life and
resistances before switching. Exact affixes and acquisition costs are unknown.

For trade, pass `budget_mode="capped"`, a league, currency and cap, or use
`unlimited` without a cap. Each optional entry in `upgrades` takes a stage
number, slot, raw PoB item and `purchase` from `lookup_price` or a dated
manual offer. An optional category requests a fresh single matching estimate
by purchase name. Verify rolls and variants yourself. Stale, ambiguous and
missing quotes cannot qualify. Earlier accepted costs and `prior_purchases`
count toward every decision, even after an item is replaced. Offers run in
order and apply to their stage only. The subtotal covers these purchases.
It excludes the hypothetical gear and gems, so total affordability is unknown.

For scoped improvements, inspect the active loadout and record a combat report.
Choose candidates within the agreed scope. After approval use `assemble_build`,
recheck sustained DPS and survival, then export or undo the change.

## Finishing a build

A generated or edited build is unfinished until `build_readiness()` returns
`complete: true`, with each blocker resolved, or acknowledged through
`acknowledge` with its reason. Run it on each loadout before presenting any
build, stage or DPS figure. `blockerIds` holds the id of each `blockers` row.
Pass `acknowledge={id: reason}` only for a blocker that cannot be acted on.
The call fails for a blocker that may not be acknowledged and for an id that
matches no current blocker. Name every acknowledged blocker in the answer
with its reason.

1. `main_skill_not_top_damage`: select `detail.top.group` with
   `set_main_skill`, so the saved file opens on the damage skill.
2. `open_support_sockets`: run `supports_rank` on `detail.group`.
   `detail.candidates` already holds its top three rows. Socket the top
   row by passing its `apply` as `gems` to `assemble_build`, then rank
   again until the group is full. A socket stays open only when no row
   raises `groupDelta` or `mainDelta`, or when `skipped` rules out the
   rest for attributes or Spirit. State that reason with the best
   measured row. The blocker can be acknowledged once `detail.untested`
   is 0 and no `detail.candidates` row raises either figure, or when the
   group shows no damage figure.
3. `underleveled_gem`: socket the gem at `detail.attainable` with
   `assemble_build` once `detail.requirements` are met. Acknowledge it
   when the build keeps the lower level on purpose.
4. `unset_relevant_condition`: enable the option with `set_config` only when
   the build has a producer for the condition and its uptime is reported by
   the player or measured. Otherwise acknowledge its id, or pass the option
   in `excluded`, with the reason and name it in the answer with its
   measured change. An `excluded` name PoB does not know fails the call.
5. `profitable_passive_swaps`: a 30-trial probe found equal-cost passive
   exchanges that raise damage by more than 1% while holding the current
   defences. Run `passives_rebalance` with the floors the build must keep.
   Apply the proposal by passing its `apply` as `passives` to
   `assemble_build`, or report it with `before`, `after` and `lowered`
   (see `pob://guides/path-value`). `tree_reviewed=true` skips the probe.
   Pass it only after `passives_rebalance` has run and its proposal is
   applied or reported.

A mechanic the build has and PoB does not calculate may be entered as its own
titled custom modifier block with the value from game data and its source,
the figure is then reported with and without that block, and a custom modifier
still never stands in for a mechanic the build lacks.
Custom modifiers never stand in for a missing mechanic. Present PoB's
configured metric for the saved file as the primary figure, with
`rotation_report` as the cross-check (see `pob://guides/damage-comparison`).
