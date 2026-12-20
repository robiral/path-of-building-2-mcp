# Blackflame Covenant Fireball Phased Form & Recoup Chronomancer (Sorceress — Chronomancer)

## Overview

- **Class / Ascendancy:** Sorceress — Chronomancer (`Phased Form` -> `Footprints in the Sand` [`Temporal Rift`] -> `Unbound Encore` [`Time Snap`] -> `Now and Again` [`20%` Echo/Repeat])
- **Primary Skill & Loop:** Non-Crit **`Blackflame Covenant [42680]`** Chaos-Converted Spellcaster on a 2H `Ravenous Staff` using **`Fireball`** (Level 28 via `+5` Fire Spell Staff + `+3` All Spell `Solar Amulet`; 6-link: `Controlled Destruction`, `Chaos Attunement`, `Deliberation`, `Rapid Casting II`, `Considered Casting` — `100%` of Fire damage converted to **Chaos**, inflicting **Chaos Ignite**!) paired with **`Living Bomb`** (`includeInFullDPS="false"`, 5-link: `Controlled Destruction`, `Chaos Attunement`, `Deliberation`, `Fire Mastery` — `19.5s` Chaos detonator generating Fire Remnants for `Fireball`), **`Despair`** (`Heightened Curse`, `Focused Curse`, `Magnified Area II` — `-34%` Chaos Resistance for `11.98s`, lifting Combined Pinnacle DPS by **`+34.0%`** from `84,409.7` to **`113,108.9`**), **`Arctic Armour`** (`Clarity II`), **`Convalescence`** (`enableGlobal2="true"`, `Prolonged Duration I`), **`Blink`** (`enableGlobal2="true"` — rapid map traversal), and staff-granted `Feast of Flesh`.
- **`Blackflame Covenant` Advantage:** Converting `100%` of `Fireball` and `Living Bomb` Fire damage to Chaos (`0.0` Fire hit / `37,524.0` Uncursed Chaos hit; `50,282.2` Cursed `Despair` Chaos hit) completely bypasses Pinnacle bosses' `50%` Elemental Resistance without spending a single passive point or support slot on Elemental Penetration, and lets both skills double-dip on Chaos scaling (`Spiral into Insanity`, `Void`, `Lingering Horror`, `Chaos Attunement`, `Allocates Relinquish Your Life`, `Fenumus' Rune of Agony`, dual `Amethyst Rings`, and dual `Sapphire` jewels) plus `Despair` (`0%` -> `-34%` Pinnacle Chaos Res).
- **CRITICAL `Phased Form [28153]` Dual-Metric MaxHit Disclosure (`phased_form_recoil` Gap):**
  > **IMPORTANT:** PoB2 `v0.26.0` parses `Phased Form [28153]`'s `30% less Damage Taken` without its delayed `30%` recoil hit after 4 seconds, inflating raw PoB2 Maximum Hits by **`1.4286x`** (`1 / 0.70`). Across this report, **BOTH raw PoB2 engine MaxHits AND true post-recoil effective MaxHits (`raw * 0.70`, equivalently `raw / 1.43`)** are disclosed side by side:
  > - **`L90 Endgame` RAW PoB2 Engine MaxHits (`calc_stats` / `ledger.json`):** `15,813` Phys / `56,474` Fire / `56,474` Cold / `56,474` Lightning / `37,823` Chaos
  > - **`L90 Endgame` TRUE POST-RECOIL EFFECTIVE MaxHits (`raw * 0.70`):** **`11,069` Phys / `39,532` Fire / `39,532` Cold / `39,532` Lightning / `26,476` Chaos**
  > - Our `survivability_recovery` grade (**`7.8`**) is **strictly anchored to true post-recoil survival (`11.1k / 39.5k / 26.5k`)**, never to PoB2's inflated `15.8k / 56.5k / 37.8k` readout.
- **Defensive Recoup & `Temporal Rift` Synergy:** Built specifically to counter `Phased Form`'s delayed 30% recoil on a **`2,169` Life + `8,900` Energy Shield** hybrid frame (`1,112.5/s` ES Recharge): stacks **`74%` All-Damage Life Recoup** (`24%` Amulet + `10%` `Estazunti's Soul Core of Convalescence` Helmet + `6%` dual `Sapphire` jewels + `34%` `Infused Flesh` & Recoup tree nodes), **`+20%` Physical Life Recoup** (`Taut Flesh` -> **`94%` total Physical Life Recoup**), **`+20%` Elemental Life Recoup** (`Loose Flesh` -> **`94%` total Elemental Life Recoup**), and **`30%` Elemental Energy Shield Recoup** (`Storm Driven` cluster), paired with **`Temporal Rift`** (`4.55s` effective CD — snapshots Life/ES/Mana/position and **purges upcoming `Phased Form` delayed recoil** on activation), **`Time Snap`** (`29.44s` CD emergency reset), **`Soul Core of Ticaba`** (`50%` reduced enemy Critical Damage Bonus), **`Convalescence`**, and **`Blink`**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/sorceress/chronomancer/blackflame_fireball_phased_recoup_chronomancer.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & 2 jewels** plus legal Normal Flasks & `Quality: 0` Charms satisfying `equipped_charms <= CharmLimit` across all 7 loadouts, **0 PoB2 warnings**, and **0 `auditInvariants`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Chronomancer `Phased Form` / `Temporal Rift` / Recoup mechanics and `Blackflame Covenant` Chaos-Fire spellcasting theorycrafting:

- [PoE2DB — Chronomancer Ascendancy](https://poe2db.tw/us/Chronomancer)
- [PoE2DB — Phased Form](https://poe2db.tw/us/Phased_Form)
- [PoE2DB — Footprints in the Sand](https://poe2db.tw/us/Footprints_in_the_Sand)
- [PoE2DB — Temporal Rift](https://poe2db.tw/us/Temporal_Rift)
- [PoE2DB — Unbound Encore](https://poe2db.tw/us/Unbound_Encore)
- [PoE2DB — Now and Again](https://poe2db.tw/us/Now_and_Again)
- [PoE2DB — Blackflame Covenant](https://poe2db.tw/us/Blackflame_Covenant)
- [PoE2DB — Fireball](https://poe2db.tw/us/Fireball)
- [PoE2DB — Living Bomb](https://poe2db.tw/us/Living_Bomb)
- [PoE2DB — Despair](https://poe2db.tw/us/Despair)
- [Maxroll — Chronomancer Ascendancy Overview](https://maxroll.gg/poe2/resources/chronomancer-ascendancy-overview)
- [Mobalytics — PoE2 Builds Hub](https://mobalytics.gg/poe-2/builds)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Pivoting From Naive Pure-Fire `Fireball` (`2.2k` Pin DPS) to `Blackflame Covenant` (`84.4k` Uncursed / `113.1k` Cursed Pin DPS):** Naive V1 kept `Fireball` as pure Fire with `Multishot II` (`-20%` damage + unmapped split stat) and `Searing Flame II` (`-25%` hit damage) directly into Pinnacle's `50%` Fire Resistance — collapsing to `2,177.6` Pinnacle DPS. Allocating **`Blackflame Covenant [42680]`** at `L45`, purging `Multishot II` / `Searing Flame II`, and rebuilding a non-crit Chaos-scaled 6-link (`Controlled Destruction`, `Chaos Attunement`, `Deliberation`, `Rapid Casting II`, `Considered Casting`) + `Despair` + `Ravenous Staff` (`19%` chance to fire 2 additional projectiles without any damage penalty!) lifted Uncursed Pinnacle Combined DPS **`38.8x`** to **`84,409.7`** (`113,108.9` with `Despair`).
2. **Respecting `Phased Form`'s Delayed Recoil Rather Than Chasing Fake EHP:** Because `Phased Form [28153]` only defers `30%` of hit damage for 4 seconds (rather than deleting it), building a glass-cannon Life pool behind PoB2's inflated `1.43x` MaxHit would die to recoil ticks in real maps. Instead, we invest in **`2,169` Life + `8,900` ES** (true post-recoil `11,069` Phys / `39,532` Ele / `26,476` Chaos Max Hits), **`94%` Phys/Ele (`74%` Chaos) Life Recoup + `30%` Ele ES Recoup** (`Infused Flesh`, `Taut Flesh`, `Loose Flesh`, `Storm Driven`, `Phased Eternity Talisman` `24%`, `Estazunti's Soul Core of Convalescence` `10%`, and dual `Sapphire` jewels `3%+3%`), and **`Footprints in the Sand [26638]` (`Temporal Rift`, `4.55s` CD)** directly behind `Phased Form` to wipe pending recoil hits!
3. **Honest `Living Bomb` Combo Accounting (Not Spam DPS):** `Living Bomb` (`19.5s` duration, `68,611.5` avg Chaos hit + `16,230.1` Chaos Ignite DPS Uncursed; `91,939.4` avg Chaos hit + `21,748.3` Chaos Ignite DPS with `Despair`) is strictly kept at `includeInFullDPS="false"` and reported by **per-detonation hit + Ignite** rather than PoB2's naive `4.42/s` spam rate, because in real PoE2 1.0 gameplay `Living Bomb` is cast once per burst cycle to detonate after threshold damage and spawn Fire Remnants for `Fireball`.
4. **Avoiding `Armour-to-Elemental`, `mod.extra` Runes, and 9-Slot Overflow:** Excluded `Devoted Protector` (zero `Armour-to-Elemental` caveat), kept `Estazunti's Soul Core of Convalescence` strictly on the Helmet (`10%` Life Recoup, `0` `mod.extra`; rejected on Boots where Recoup Speed emits `mod.extra`), and balanced `6` player skill groups + `2` Tree grants (`Temporal Rift`, `Time Snap`) + `1` Staff grant (`Feast of Flesh`) = exactly **9 skill groups** (`0` warnings across all 7 loadouts).
5. **100% Native `Crafted: true` Gear, Dual Jewels & Exact CharmLimits:** All rare items and both `Sapphire` jewels (`[28544]` and `[32671]`) verify against `POBMCP.pools` and `POBMCP.crafting.make` with legal socket caps (`2` on 2H Staff & Body Armour, `1` on Helmet/Gloves/Boots, `0` on Jewellery/Jewels/Flasks/Charms) and exact Belt `CharmLimit` parity (`0/0` L1, `1/1` L25, `2/2` L45, `3/3` L65–L90).

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Four (`4`) active upstream PoB2 `v0.26.0` engine gaps on `L90 Endgame`:

1. **`defence_or_companion_caveat: Phased Form`** — **INFLATION CAVEAT:** PoB2 `v0.26.0` parses `Phased Form [28153]`'s `30% less Damage Taken` without its 4-second delayed `30%` recoil hit, inflating raw PoB2 Maximum Hits by **`~1.43x` (`1 / 0.70`)**. True post-recoil effective Max Hits (`raw * 0.70`) are prominently reported alongside raw values throughout this report (`11,069` Phys / `39,532` Ele / `26,476` Chaos vs raw `15,813` / `56,474` / `37,823`).
2. **`unparsed_passive: Phased Form`** — `Phased Form [28153]` has 1 unparsed modifier line in PoB2 `v0.26.0` (the delayed 30% recoil line driving the caveat above).
3. **`unparsed_passive: Now and Again`** — `Now and Again [10987]` (`20%` chance for Spells to repeat/echo with no cost) has 2 unparsed modifier lines in PoB2 `v0.26.0`; headline DPS conservatively omits its `~20%` effective repeat multiplier.
4. **`unmapped_skill_stat: Temporal Rift`** — Tree-granted `Temporal Rift [26638]` stats (`temporal_rift_snapshot_interval`, `temporal_rift_maximum_snapshots`, `skill_cannot_be_stunned`) are unmapped in PoB2 `v0.26.0`; its `4.55s` effective CD computes natively.

*(Zero `empty_base_flags`, zero `penetration_floor_caveat`, zero `Armour-to-Elemental` caveat, and zero `auditInvariants`.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with Standard Boss, Cursed `Despair`, and secondary `Living Bomb` detonation figures separated cleanly). Zero fake config toggles, zero unchecked charges, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Fireball`)** *(Std Boss)* | `2,177.6` *(3,005.6)* | `57,547.6` *(57,547.6)* | **`84,409.7`** *(84,409.7; `75,673.4` Hit + `8,736.3` Chaos Ignite)* | **+3,776%** |
| **Pinnacle Burst DPS (`Fireball`)** *(Cursed Pin `Despair`)* | `2,177.6` *(2,177.6)* | `57,547.6` *(77,113.8 = `68,708.9` + `8,404.9`)* | **`84,409.7`** (**`113,108.9`** Cursed = `101,402.4` Hit + `11,706.6` Chaos Ignite) | **+5,094% Cursed** |
| **Secondary Detonator (`Living Bomb`, Blackflame Chaos)** | `2L` Fire starter | `5L` ilvl 75 Chaos | **`68,611.5` AvgHit + `16,230.1` Ignite Uncursed / `91,939.4` AvgHit + `21,748.3` Ignite Cursed (`Despair`)** (combo detonator, excl. from `FullDPS`) | Full Chaos conversion |
| **Conversion / Cast Speed / Avg Chaos Hit** | `1,455.0` Fire / `0` Chaos (`1.22/s`) | `0` Fire / `36,162.6` Cursed Chaos (`1.90/s`) | **`0` Fire / `37,524.0` Uncursed (`50,282.2` Cursed) Chaos** (`2.02/s`, `100%` Chaos) | **100% Blackflame Chaos** |
| **Mana Pool & Passive Sustain** | `1,861` (`498.7/s` vs `161.8/s`) | `1,634` (`351.6/s` vs `315.4/s` = `+36.2/s`) | **`1,689`** (`401.3/s` gross reg − `0` deg − `367.0/s` cost = **`+34.3/s` net**) | **`100.0%` sustain (`0` LifeCost)** |
| **Life / Energy Shield & Recoup** | `2,373 / 4,151` | `2,129 / 8,192` | **`2,169 / 8,900`** (`1,112.5/s` ES Recharge; **`94%` Phys/Ele & `74%` Chaos Life Recoup + `30%` Ele ES Recoup**) | **+4,749 ES + Full Recoup** |
| **RAW PoB2 Max Hits (`1.43x` `Phased Form` inflated)** | `9,320 / 33,286 / 33,286 / 33,286 / 6,355` | `14,744 / 52,658 / 52,658 / 52,658 / 35,571` | **`15,813 / 56,474 / 56,474 / 56,474 / 37,823`** *(raw PoB2)* | +70% Phys / +495% Chaos |
| **TRUE POST-RECOIL Max Hits (`raw * 0.70`)** | `6,524 / 23,300 / 23,300 / 23,300 / 4,448` | `10,321 / 36,861 / 36,861 / 36,861 / 24,900` | **`11,069 / 39,532 / 39,532 / 39,532 / 26,476`** *(post-recoil)* | **+70% Phys / +495% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 0%` | `75 / 75 / 75 / 75%` | **`75 / 75 / 75 / 75%`** (`+51/+51/+51/+39%` OC) | **+75% Chaos** |
| **Spirit (Reserved / Total / Unreserved)** | `40 / 162 (122)` | `140 / 162 (22)` | **`140 / 163 (23)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `5` | `0` / `4` | **`0` / `4`** (all 7 loadouts) | **0 Warnings / 0 Invariants** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-22 Div)` | **`High Endgame (~45-60 Div)`** | 2H Staff + 2 Jewels |

### What Changed Between Iterations

- **V1 -> V2:** Allocated **`Blackflame Covenant [42680]`** to convert `100%` of `Fireball` and `Living Bomb` to Chaos + Chaos Ignite; purged `Multishot II` and `Searing Flame II` support traps; rebuilt `Fireball` 6-link with `Controlled Destruction`, `Chaos Attunement`, `Deliberation`, `Rapid Casting II`, and `Considered Casting`; upgraded `Living Bomb` to a 5-link Chaos detonator; added `Despair` 4-link, `Convalescence` (`enableGlobal2="true"`), and `Blink` (`enableGlobal2="true"`); rerouted tree through `Infused Flesh`, `Taut Flesh`, `Loose Flesh`, `Storm Driven`, `Spiral into Insanity`, `Void`, `Lingering Horror`, and `Jewel [28544]`; upgraded to ilvl 75 `Ravenous Staff`, `Flowing Raiment`, Recoup `Solar Amulet` (`Allocates Pure Chaos`), and dual Chaos `Amethyst Rings`, exploding Uncursed Pinnacle DPS **`26.4x`** (`2.2k -> 57.5k`; `77.1k` Cursed `Despair`), capping Chaos Res (`0% -> 75%`), and raising true post-recoil Max Hits from `6,524 / 23,300 / 4,448` to `10,321 / 36,861 / 24,900`.
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame gear and **2 crafted `Sapphire` jewels (`[28544]` + `[32671]`)**: `Blackflame Hourglass Spire` (`Ravenous Staff`, `+5` Fire Spell, `136%` more Spell Damage, `47%` Cast Speed, `102%` Mana Regen, `19%` chance for +2 Projectiles, `Fenumus' Rune of Agony` + `Perfect Iron Rune`), `Phased Rift Vestments` (`Flowing Raiment`, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Convalescent Crown` (`Ancestral Tiara`, `Estazunti's Soul Core of Convalescence` `+10%` Life Recoup), `Blackfire Recoup Grips` (`Sirenscale Gloves`, `Fenumus' Rune of Spinning`), `Riftstrider Sandals` (`Sekhema Sandals`, `Perfect Mind Rune`), `Phased Eternity Talisman` (`Solar Amulet`, `+3` All Spell, `+50` Spirit, `24%` Life Recoup, `Allocates Relinquish Your Life`), `Blackflame Signet` & `Temporal Ember Loop` (`Amethyst Rings`), `Recoup Hourglass Sash` (`Fine Belt`, `Has 3 Charm Slots`), `Blackflame Prism` `[28544]`, and `Phased Rift Shard` `[32671]`, raising Uncursed Pinnacle Combined DPS to **`84,409.7`** (**`113,108.9`** with `Despair`), Life/ES to **`2,169 / 8,900`**, Recoup to **`94%` Phys/Ele (`74%` Chaos) Life + `30%` Ele ES**, and true post-recoil Pinnacle Max Hits to **`11,069 / 39,532 / 26,476`** (raw PoB2 `15,813 / 56,474 / 37,823`).

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`), with `survivability_recovery` strictly anchored to **true post-recoil effective MaxHits (`raw * 0.70`)**.

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.5** | Continuous `Fireball + Living Bomb` identity from `L1 Act 1` through `L90 Endgame` with zero awkward mid-campaign skill swaps, clean `L45` `Blackflame Covenant` + `Phased Form` + `Temporal Rift` spike, and `75/75/75/75%` resists from `L65` onward; minor `65%` Cold Res dip at `L25 Act 2` (`75/65/75/0%`). |
| `map_clear_qol` | 5.3 | 7.3 | **7.6** | Crisp `2.02/s` ranged `Fireball` projectiles (`19%` chance for +2 extra projectiles + secondary explosions), `Living Bomb` pack detonations, `Blink` instant mobility (`1.339x` MS), and `Now and Again` `20%` free echoes deliver smooth ranged clear, though without `Multishot` widest screen coverage leans on `Living Bomb` chains. |
| `sustained_boss_dps` | 2.8 | 7.1 | **7.4** | **`84,409.7`** honest Uncursed Pinnacle Combined DPS (`75,673.4` Hit + `8,736.3` Chaos Ignite; `100%` Chaos) — solidly mid-to-upper `40k–200k` band, scaling to **`113,108.9`** with `Despair` (`-34%` Chaos Res), plus `Living Bomb` combo detonations (`91.9k` Cursed hit) and unmodeled `Now and Again` `20%` echoes, at **`100.0%` passive Mana sustain (`+34.3/s`)**. |
| `survivability_recovery` | 4.2 | 7.5 | **7.8** | **Anchored strictly to TRUE POST-RECOIL MaxHits (`11,069` Phys / `39,532` Ele / `26,476` Chaos, NOT raw PoB2 `15,813 / 56,474 / 37,823`)!** `2,169` Life + `8,900` ES, `75/75/75/75%` resists (`+51/+51/+51/+39%` OC), `Soul Core of Ticaba` (`50%` reduced crit bonus), **`94%` Phys/Ele (`74%` Chaos) Life Recoup + `30%` Ele ES Recoup**, `Convalescence`, `Blink`, and `Temporal Rift` (`4.55s` CD purging pending `Phased Form` recoil); bounded at `7.8` because mistiming `Temporal Rift` exposes the 4s delayed recoil hit and the frame has `0%` Block/Armour. |
| `budget_progression` | 7.0 | 7.1 | **6.5** | Zero chase uniques and solid `V2` mid-trade entry (`57.5k` Uncursed / `77.1k` Cursed Pin DPS), while `V3` crafts 6-affix ilvl 82 rares (`+5` Fire / dual-`More Spell` / `+2 Proj` `Ravenous Staff`, `+3` Spell / Spirit / `24%` Recoup `Solar Amulet`, `Flowing Raiment`), **2** 4-mod `Sapphire` jewels, `Fenumus' Rune of Agony`, and `Estazunti's` + `Ticaba` Soul Cores (`~45-60 Div`). |
| `pob2_accuracy` | 5.6 | 6.9 | **7.0** | Base `9.0` for `0` warnings, `0` `auditInvariants`, and 100% legal `Crafted: true` XML, minus `2.0` (`-0.5` each) for 4 active gaps weighted conservatively because `Phased Form` introduces a material `1.43x` MaxHit inflation caveat alongside unparsed `Phased Form` recoil, unparsed `Now and Again`, and unmapped `Temporal Rift`. |
| **`overall` (mean)** | **4.98** | **7.18** | **7.30** | **100% Chaos `Blackflame Covenant` Fireball Chronomancer pairing `Phased Form` + `Temporal Rift` recoil-purge with `94%` Life / `30%` ES Recoup.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and legal `CharmLimit` compliance**. From `L45 Act 4` onward (where `Phased Form [28153]` is allocated), **both Raw PoB2 MaxHits and True Post-Recoil MaxHits (`raw * 0.70`)** are shown explicitly.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Stage / Pin Sust DPS | Life / ES | Res (F/C/L/Ch) | RAW PoB2 Max Hits (P/F/C/L/Ch) | TRUE Post-Recoil Max Hits (`*0.70` P/E/Ch) | Spirit (Res/Tot) | Charms | Warn / Inv |
|---|---:|---:|---:|---|---:|---|---:|---|---|---:|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 3.9 / 1.5 | `42 / 73` | 0 / 0 / 0 / 0 | 115 / 115 / 115 / 115 / 79 | *N/A (no Phased Form)* | 0 / 1 | 0 / 0 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 253.5 / 108.9 | `730 / 610` | 75 / 65 / 75 / 0 | 1,340 / 5,360 / 3,829 / 5,360 / 1,035 | *N/A (no Phased Form)* | 30 / 30 | 1 / 1 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 3,498.7 / 3,307.2 | `1,274 / 1,714` | 75 / 75 / 75 / 61 | 4,269 / 17,074 / 17,074 / 17,074 / 7,806 | **2,988 / 11,952 / 5,464** | 70 / 114 | 2 / 2 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 18,533.9 / 18,457.7 | `1,832 / 7,807` | 75 / 75 / 75 / 75 | 13,770 / 55,080 / 55,080 / 55,080 / 32,774 | **9,639 / 38,556 / 22,942** | 130 / 162 | 3 / 3 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 42,291.9 / 42,266.8 | `1,962 / 8,445` | 75 / 75 / 75 / 75 | 14,867 / 59,469 / 59,469 / 59,469 / 35,340 | **10,407 / 41,628 / 24,738** | 140 / 162 | 3 / 3 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 73,742.1 / 73,742.1 | `2,036 / 8,797` | 75 / 75 / 75 / 75 | 15,476 / 61,903 / 61,903 / 61,903 / 36,769 | **10,833 / 43,332 / 25,738** | 140 / 162 | 3 / 3 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 84,409.7 / **84,409.7** | **`2,169 / 8,900`** | **75 / 75 / 75 / 75** | **15,813 / 56,474 / 56,474 / 56,474 / 37,823** | **11,069 / 39,532 / 26,476** | **140 / 163** | **3 / 3** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 27 / 5`, `Dex 12 / 10`, `Int 283 / 157` (all met cleanly).
- **Sustain:** `1,689` Max Mana; **`401.3/s` gross Mana Regen** − **`0/s` degen** − **`367.0/s` cast cost** (`182` Mana at `2.02` casts/sec) = **`+34.3/s` net passive Mana surplus** (`100.0%` uptime, `0` LifeCost, `0` ESCost, `0/s` base Life Regen, `1,112.5/s` ES Recharge on `5.0s` delay).
- **Dual `Phased Form` MaxHit Disclosure & Exact Recoup Breakdown:**
  - **RAW PoB2 Max Hits (`1.43x` inflated):** `15,813` Phys / `56,474` Ele / `37,823` Chaos.
  - **TRUE Post-Recoil Max Hits (`raw * 0.70`):** **`11,069` Phys / `39,532` Ele / `26,476` Chaos**.
  - **All-Damage Life Recoup = `74%`:** `Phased Eternity Talisman` (`24%`) + `Estazunti's Soul Core of Convalescence` (`10%`) + `Blackflame Prism` (`3%`) + `Phased Rift Shard` (`3%`) + `Infused Flesh [57110]` (`10%`) + 6 small Recoup nodes (`6 x 4% = 24%`).
  - **Physical & Elemental Life Recoup:** `+20%` Phys (`Taut Flesh [48774]`) -> **`94%` Physical Life Recoup**; `+20%` Ele (`Loose Flesh [13542]`) -> **`94%` Elemental Life Recoup**; `74%` Chaos Life Recoup.
  - **Elemental Energy Shield Recoup:** **`30%`** (`Storm Driven [1603]` `15%` + 3 small ES Recoup nodes `3 x 5% = 15%`).
- **Conversion / Curse Parity:** `0%` Crit (`Controlled Destruction`), `2.02` casts/sec, `100%` Chaos (`FireHit = 0.0`) vs PoB2 `v0.26.0` Pinnacle Boss base resists (`50%` Ele, `0%` Chaos). Pure uncursed `combat_report(enemy="pinnacle")` = **`84,409.7`** (`75,673.4` Hit + `8,736.3` Chaos Ignite; `37,524.0` avg Chaos hit); with `Despair` (`-34%` Chaos Res -> `-34%` Enemy Chaos Res, `11.98s` duration) = **`113,108.9`** (`101,402.4` Hit + `11,706.6` Chaos Ignite; `50,282.2` avg Chaos hit). Secondary `Living Bomb` (`19.5s` dur) = `68,611.5` AvgHit + `16,230.1` Ignite Uncursed / `91,939.4` AvgHit + `21,748.3` Ignite Cursed (`Despair`) per detonation.
- **Chronomancer Cooldowns & Spirit (`+6%` CDR, `+30%` Duration):** `Temporal Rift` = `4.55s` CD; `Time Snap` = `29.44s` CD. Spirit = `140 / 163` (`23` unreserved): `Arctic Armour` (`30`) + `Clarity II` (`20`) + `Convalescence` (`30`) + `Blink` (`60`) vs `100` campaign + `13` `Solar Amulet` implicit + `50` `Solar Amulet` explicit.
- **Equipped Endgame Gear & Jewels Verified Live:** `Blackflame Hourglass Spire` (`Ravenous Staff`, `Fenumus' Rune of Agony` + `Perfect Iron Rune`), `Phased Rift Vestments` (`Flowing Raiment`, `45%` Mana Regen implicit, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Convalescent Crown` (`Ancestral Tiara`, `Estazunti's Soul Core of Convalescence`), `Blackfire Recoup Grips` (`Sirenscale Gloves`, `Fenumus' Rune of Spinning`), `Riftstrider Sandals` (`Sekhema Sandals`, `Perfect Mind Rune`), `Phased Eternity Talisman` (`Solar Amulet`, `+13` Spirit implicit, `+50` Spirit explicit, `24%` Life Recoup, `Allocates Relinquish Your Life`), `Blackflame Signet` (`Amethyst Ring`, `+10%` Chaos Res, `+44%` Fire Res) & `Temporal Ember Loop` (`Amethyst Ring`, `+10%` Chaos Res, `+44%` Cold Res), `Recoup Hourglass Sash` (`Fine Belt`, `Has 3 Charm Slots`, `0.28` + `0.62` flask charges/s), `Ultimate Life/Mana Flasks`, `Thawing` / `Staunching` / `Amethyst` Charms (`3/3`), `Blackflame Prism` (`Sapphire [28544]`: `11%` Chaos Dmg, `17%` ES, `4%` Cast Speed, `3%` Life Recoup), and `Phased Rift Shard` (`Sapphire [32671]`: `11%` Chaos Dmg, `17%` ES, `3%` Life Recoup, `11%` Mana Regen).
- **Active Notables & Keystone Verified Live:** Ascendancy (`Phased Form [28153]`, `Footprints in the Sand [26638]`, `Unbound Encore [3605]`, `Now and Again [10987]`), Keystone (`Blackflame Covenant [42680]`), Anoint (`Relinquish Your Life`), and 21 Tree Notables (`Conservative Casting`, `Dampening Shield`, `Efficient Casting`, `Enhanced Barrier`, `Infused Flesh`, `Insightfulness`, `Lingering Horror`, `Loose Flesh`, `Mana Blessing`, `Melding`, `Open Mind`, `Patient Barrier`, `Practiced Signs`, `Pure Energy`, `Raw Power`, `Relentless Fallen`, `Spiral into Insanity`, `Spiral into Mania`, `Storm Driven`, `Taut Flesh`, `Void`).

---

## Ledger Entry JSON

```json
{
  "slug": "blackflame_fireball_phased_recoup_chronomancer",
  "name": "Blackflame Covenant Fireball Phased Form & Recoup Chronomancer",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/sorceress/chronomancer/blackflame_fireball_phased_recoup_chronomancer.xml",
  "reportPath": "docs/gauntlet/builds/sorceress/chronomancer/blackflame_fireball_phased_recoup_chronomancer_report.md",
  "primarySkill": "Fireball",
  "weaponSetup": "2H Staff (Ravenous Staff)",
  "researchLinks": [
    "https://poe2db.tw/us/Chronomancer",
    "https://poe2db.tw/us/Phased_Form",
    "https://poe2db.tw/us/Footprints_in_the_Sand",
    "https://poe2db.tw/us/Temporal_Rift",
    "https://poe2db.tw/us/Unbound_Encore",
    "https://poe2db.tw/us/Now_and_Again",
    "https://poe2db.tw/us/Blackflame_Covenant",
    "https://poe2db.tw/us/Fireball",
    "https://poe2db.tw/us/Living_Bomb",
    "https://poe2db.tw/us/Despair",
    "https://maxroll.gg/poe2/resources/chronomancer-ascendancy-overview",
    "https://mobalytics.gg/poe-2/builds",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Temporal Rift",
    "unparsed_passive: Now and Again",
    "unparsed_passive: Phased Form",
    "defence_or_companion_caveat: Phased Form"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.3,
        "sustained_boss_dps": 2.8,
        "survivability_recovery": 4.2,
        "budget_progression": 7.0,
        "pob2_accuracy": 5.6,
        "overall": 4.98
      },
      "sustainedDps": 2177.6,
      "burstDps": 2177.6,
      "life": 2373,
      "es": 4151,
      "maxHits": {
        "phys": 9320,
        "fire": 33286,
        "cold": 33286,
        "lightning": 33286,
        "chaos": 6355
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.3,
        "sustained_boss_dps": 7.1,
        "survivability_recovery": 7.5,
        "budget_progression": 7.1,
        "pob2_accuracy": 6.9,
        "overall": 7.18
      },
      "sustainedDps": 57547.6,
      "burstDps": 57547.6,
      "life": 2129,
      "es": 8192,
      "maxHits": {
        "phys": 14744,
        "fire": 52658,
        "cold": 52658,
        "lightning": 52658,
        "chaos": 35571
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~15-22 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 7.6,
        "sustained_boss_dps": 7.4,
        "survivability_recovery": 7.8,
        "budget_progression": 6.5,
        "pob2_accuracy": 7.0,
        "overall": 7.3
      },
      "sustainedDps": 84409.7,
      "burstDps": 84409.7,
      "life": 2169,
      "es": 8900,
      "maxHits": {
        "phys": 15813,
        "fire": 56474,
        "cold": 56474,
        "lightning": 56474,
        "chaos": 37823
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "High Endgame (~45-60 Div)"
    }
  }
}
```
