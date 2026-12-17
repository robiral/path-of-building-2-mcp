# Craft and measure a single-slot upgrade

The local [PoB2 v0.26.0 engine](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2)
provides base data, legal normal modifiers, item text and combat calculations.
These searches leave the active build and history intact. They cannot acquire gear
or confirm market availability.

## Existing build

1. Agree on the goal and editable slot with `build_advice(intent="improve", ...)`.
   Run `inspect_loadout` and `combat_report(enemy="boss")`. Record the current
   skill, sustained DPS, burst, resource limits and minimum survival stats.
2. Browse `get_mod_pool(query="Ring")` without a base. Pass an exact name or
   metadata ID to `get_implicits`. Use the ID for ambiguous names and select a
   1-based `variant` when required. Breach, corruption, desecration, essence and
   rune sources are separate research lists. For example, call
   `get_mod_pool(base="Iron Ring", item_level=90, source="breach")` to see
   modifiers that require the listed `spawnTag` on this base. Normal crafting,
   cost estimates and optimization exclude them. The same modifier can roll
   normally on another base.
3. Call `get_mod_pool(base="Iron Ring", item_level=65, group="IncreasedLife")`.
   Defaults are rare, item level 100, normal source, offset 0 and limit 20.
   Item level ranges from 1 to 100 independently of character level. Pass
   existing `affixes` to exclude conflicts and filled sides. Tier 1 denotes
   the highest level in a group. Check `total` before paging.
4. For `validate_item` and then `craft_item`, use the same base and item level
   with `affixes=[{"id":"IncreasedLife4","roll":1}]`. Rolls run from 0 to 1
   and default to 0.5. Check the resulting +59 Life and validate the returned
   `raw` separately. Treat unknown pasted text as unverified.
5. Pass the same specification to `optimize_item` with `slot="Ring 1"`.
   Supplied affixes stay mandatory. The default cap is native capacity.
   Search screens up to 60 combinations and remeasures up to 3 finalists
   (maximum 100 and 5). It tries the highest eligible level per group at
   midpoint rolls and ranks floor deficits before native Combined DPS.
   It can miss better combinations. Review `coverage`, `trials` and `deltas`.
   Default floors require Life of 10 per level and nonnegative elemental
   resistances. Override individual values with `floors`. Only accept a
   sustained Boss DPS gain with known sustain and passing floors. Paced
   damage can be much lower than burst.
6. Estimate costs, including prior spending. After approval, pass the winning
   `raw` to `assemble_build` in `equipment.items` with the same slot. Recheck
   `combat_report`, requirements and loadouts before another search. Use
   `undo` to revert the edit.

## Conditional cost example

Call `estimate_crafting_cost` with the following arguments to opt into
[PoE2DB Rings](https://poe2db.tw/us/Rings) weights.

```json
{
  "base": "Iron Ring", "item_level": 1, "rarity": "magic",
  "affixes": [{"id": "CastSpeedJewellery1"}],
  "weight_source": "poe2db", "league": "Standard", "currency": "Exalted Orb",
  "steps": [{"operation": "add_affix", "target_id": "IncreasedLife1",
             "materials": [{"name": "Orb of Augmentation", "quantity": 1}]}],
  "restart_materials": []
}
```

The suffix is full. A saved sample matched all eight eligible prefixes and
gave Life weight 1000 out of 6300. Under independent restarts this means
15.87% per attempt, 6.3 attempts on average and 18 for 95% confidence.
Check current coverage and source version. Missing or ambiguous weights
can make odds unknown. The default native scale may only encode eligibility.
Use `poe2db=true` in `get_mod_pool` to inspect supplemental weights or
`weight_source="scenario"` with complete hypothetical `scenario_weights`.
Never mix scales or assume equal prefix and suffix chances.

The example assumes a free reset to the same starting item after every miss.
It omits a quote, so currency cost stays unknown. Supply actual replacement
materials in `restart_materials` and one-time costs in `prior_purchases`.
For each material supply a category for `lookup_price` or a unit price,
source, matching league and currency, and UTC `observed_at` within 24 hours.
Each ordered step pays its materials when reached and draws from the updated
pool. Use an exact ID before subsequent draws and optionally a `target_group`
on the last step. A cap checks the conservative cost of all steps on every
attempt plus resets and prior spending. The model cannot guarantee a hit.

## New build

`generate_build` searches normal modifiers on each equipped core base at
every stage. It uses the stage level as the item level. The search allows
up to three explicit affixes in Acts 1–3 and four in Acts 4–6. Endgame
keeps the four-affix limit for `league_start` and allows up to six for
`capped` or `unlimited`. Native item limits still apply. Accepted trade
items keep their supplied modifiers.

Per slot,
`trial_limit` defaults to 24 screens (1–100) and `finalist_limit` to one
measurement (1–5). Each accepted change becomes the next slot's baseline.
Equal sustained Boss DPS can qualify with a defensive gain. The search can
miss improvements that require changing multiple items together.

Inspect each row in `optimizations` for `coverage`, `baselineDPS`,
`recheckedDPS`, accepted affixes or a rejection reason. Accepted offers run
first and lock their slots for the stage (`replacedByOffer`). The singular
`optimization` summarizes one search and reports the final stage DPS after
support checks. Use the verified `combat` report for the delivered code.
Set `include_utilities=true` to equip recommended extras. Their selection
uses separate priorities such as flask recovery and charm protection.
Price hypothetical crafts separately. The budget covers prior and accepted
purchases only.
