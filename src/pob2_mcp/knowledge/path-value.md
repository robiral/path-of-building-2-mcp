# Which passive route earns its points?

Meet defensive floors first. By default, balance AoE pack clear and sustained
Boss DPS. Honor a player's preference for mapping or bossing.

At each stage, run `combat_report` separately for the actual clear and boss
skills, each with its own skill part and weapon set. Record gear and point
budgets. Use `passives_search` for destinations and `passives_compare` for
alternatives from that same tree. Repeat after approved edits.

## Reallocate spent points

Measure reallocation at every stage, not only additions. A point that paid
for itself earlier can be the weakest point after a gear or skill change.
`passives_rebalance` proposes equal-cost exchanges: it removes allocated
passives and adds others for the same number of points when the main
skill's configured damage rises. The build stays unchanged.

- Read `metric`, `before` and `after` for the gain, `remove` and `add` for
  the node IDs and `pointsMoved` for the size of the change. `lowered`
  lists the defences, Mana and Spirit the proposal reduces.
- Floors hold defences. Pass the same `floors` map as `passives_compare`.
  An exchange that takes a stat below its floor is refused and listed in
  `rejected`. `build_readiness` probes with the current defences as floors.
- Apply by passing `apply` as `passives` to `assemble_build`. Run
  `passives_rebalance` again, then recheck `combat_report` for the clear
  and boss skills. Report any proposal left unapplied.
- The search is greedy and stops at `max_trials` (or after 8 alternative
  removal retries on a floor, requirement or Spirit rejection). `complete:
  false` means a cap ended it early (including removals left unmeasured).
  Raise `max_trials` or report the search as partial. Nodes with unparsed
  modifier lines and allocated IDs passed in `keep` are listed in `protected`
  and never removed. `warnings` flags negative starting Spirit (exchanges
  that do not lower it further are still proposed) and `weapon_set` searches
  where the main skill is not used on that set. In `build_readiness`, an
  incomplete probe with no proposal raises `passive_search_incomplete`
  (cleared by `tree_reviewed=true`). An empty `add` means no gain was found.
  It does not prove the tree is optimal. It measures the main skill only, so
  compare the other role with `passives_compare`. Use `weapon_set` for one
  weapon set's passives.

## Compare whole routes

- Count travel and weapon-specific points per set. Include dependent refunds.
  Compare routes at equal budgets, including useful ways to spend
  leftovers. Check both sets. An attribute node may unlock a gem today and
  become redundant after a gear swap. Recheck requirements at every stage.
- Compare gear packages at equal currency and point budgets. Include the
  cost of replacing lost resistances. Recalculate after each swap. A missing
  mod, unsupported condition or absent metric is unknown. Trace the exact
  wording and affected skill part with `mod_sources` and `explain_stat`.
  Give no speculative credit. Report what evidence could change the choice.
- **Tree warning.** PoB2 v0.26.0 has an erroneous 58815–37084 edge near
  Greatsword. [Upstream c9d287746a765aebc0a5622a3b639bc5e3294d99](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/c9d287746a765aebc0a5622a3b639bc5e3294d99/src/TreeData/1_0/tree.lua)
  removed it. Check imported paths and price the real connection
  `58815 → 29997 → 30636 → 57292 → 37084`. Flag shortcuts before editing.

## Prove the rotation

Trace producer → eligible event → cooldown and charge income → consumer →
uptime and overlap → payoff. Before and after edits, show the opener and
fallback if the event fails. Test on packs and on a lone boss with no adds.
Can the rotation start from zero charges without a kill, then sustain itself?

- **Swords.** Preserve dual swords in set 1 and [Perforate](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Data/Skills/act_str.lua#L26055)
  in set 2. [Pin](https://poe2db.tw/us/Pin) lets physical hits build Pin
  at the cost of stun buildup. [Combat Frenzy](https://poe2db.tw/us/Combat_Frenzy)
  needs reserved Spirit and an actual Pin, Freeze or Electrocute. Count
  successful events outside its cooldown. [Rending Dash](https://poe2db.tw/us/Rending_Dash)
  kills can supply charges in packs. [Gladiator's Prowess](https://poe2db.tw/us/Gladiators_Prowess)
  can spend the same charge. Holding [Bloodied Blade](https://poe2db.tw/us/Bloodied_Blade)
  grants Blood Stance after spending a charge or consuming Parried.
  Verify stance survives the swap before counting Perforate's Blood Nova.
  With only Ready Stance, count the immediate final strike. Without either,
  budget the full sequence.
- **[Gas Grenade](https://poe2db.tw/us/Gas_Grenade).** Time bounce, fuse,
  cloud growth and enemy residence. Compare Necrotic Poison while the target
  stays inside with early Detonator use for the fiery blast. Charge the
  detonation action and truncate cloud exposure when it explodes.
- **Elements and companions.** Cold damage alone proves no Freeze. Shock
  does not satisfy Electrocute. Check who inflicted the event. [Node 3665](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/TreeData/1_0/tree.lua#L32761)
  increases your attack damage and gives companions extra cold. Check their
  survival and target contact before valuing that line or assuming player procs.

## Measure what changes

For ordinary [critical hits](https://poe2db.tw/us/Critical_Hits), expected
damage per landed hit is `base × (1 + chance × extra damage)`. Raising the
bonus from +100% to +120% at 5% crit moves 1.05× to 1.06× (0.95% gain).
At 50% crit it moves 1.50× to 1.60× (6.67%). [Bleeding](https://poe2db.tw/us/Bleeding)
starts at 30% of pre-mitigation physical hit damage per second. By default
the [strongest copy](https://poe2db.tw/us/Debuffs) applies. PoB favours
higher rolls with overlap and estimates the chance of at least one crit as
`1 − (1 − chance)^max(stack potential, 1)` in
[CalcOffence.lua:5718](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/v0.26.0/src/Modules/CalcOffence.lua#L5718).
Compare native bleed separately. Faster reapplication can improve the best
roll even when another bleed adds no concurrent damage.

Check the pool can pay once, then compare cost per second across the whole
rotation with reliable recovery. Include reloads, cooldowns and downtime.
Report unknown sustain explicitly.

Check pack coverage using area, projectile spread and enemies reached per use.
Speed alone cannot establish coverage. On a boss, count only projectiles or
area hits that can land on that target together. Time first hit, attack
lock, movement during attacks, swap delay and pack-to-pack travel in play.
Ask how responsive attacks and dodges feel. PoB cannot measure input latency.

Compare physical, each elemental and chaos maximum hits with life, ES and
resistances. [Armour](https://poe2db.tw/us/Armour) is stronger against small
physical hits. [Evasion](https://poe2db.tw/us/Evasion) reduces hit frequency
without increasing the hit you can survive. Check recovery between hits,
damage over time and which recovery sources disappear without kills.
