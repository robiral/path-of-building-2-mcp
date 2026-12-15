# Generate and verify a staged build

Use `generate_build(ascendancy="Deadeye", skill="Lightning Arrow")` for a bow
attack or try Stormweaver with Spark for a spell. The engine resolves the class
from the installed tree. It plans gear, selects a usable starter, allocates
connected passives and checks the requested skill again with the new attributes.
Check `gems.groups` and its warnings before switching. A gated skill can require
a later stage. An unsupported weapon, skill or budget can interrupt the route.

## Import and verify

The [PoB2 v0.26.0 build model](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Modules/Build.lua#L637)
links tree, item, skill and configuration sets. Character level is shared.
Import the Endgame code for the complete set or an individual stage's code
for the correct level and all earlier sets. Generation never loads these codes
over the active build. Save a copy before replacing a build.

Acts 1 through 6 and Endgame use levels 12, 25, 38, 50, 60, 65 and 90.
The plan budgets one passive per level after the first, omits quest bonuses
and assumes 0, 0, 2, 4, 4, 6 and 8 trial points respectively. Confirm trials
and sockets in game. Elemental penalties start at zero and fall by ten per
stage. The default checks require ten Life per level and nonnegative Fire,
Cold and Lightning resistance after penalties. Aim for capped resistances.
Use `floors={"Life": 150, "EnergyShield": 20}` to override absolute minima
at every stage. These checks alone cannot establish boss survivability.

A complete result passed the modeled checks after code reload. Partial means
an earlier stage verified before a failure. Blocked means no verified stage.
Read failures and warnings before using any code. A verified result still
depends on finding suitable gear, gems and supports.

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
