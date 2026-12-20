# Time Freeze & Time Snap Cold Crit Comet Chronomancer (Sorceress — Chronomancer)

## Overview

- **Class / Ascendancy:** Sorceress — Chronomancer (`Unbound Encore` [`Time Snap`] -> `Ultimate Command` [`Time Freeze`] -> `Inevitability` [`Inevitable Agony`] -> `Apex of the Moment` [`20%` Presence Slow])
- **Primary Skill & Loop:** High-impact Cold + Extra Chaos Critical Spellcaster on 1H `Dueling Wand` + `Tasalian Focus` using **`Comet`** (Level 30 via `+4` Cold Spell Wand, `+1` All Spell Focus, `+3` All Spell `Solar Amulet`, `+1` `Endless Blizzard`, `+1` `Cold Mastery`; 6-link: `Chaos Attunement`, `Cold Attunement`, `Concentrated Area`, `Rapid Casting II`, `Cold Mastery` — swap `Magnified Area II` for wider speed-mapping AoE) paired with **`Frost Bomb`** (`includeInFullDPS="false"`, 4-link: `Magnified Area II`, `Prolonged Duration I`, `Cold Mastery` — `4.26s` effective CD, `-15%` Elemental Exposure, instantly resettable via `Time Snap`), **`Elemental Weakness`** (`Heightened Curse`, `Focused Curse`, `Magnified Area II` — `-46%` Elemental Resistance for `10.4s`), **`Arctic Armour`** (`Clarity II`), **`Convalescence`** (`enableGlobal2="true"`, `Prolonged Duration I` — instant ES Recharge on demand, also resettable via `Time Snap`), and wand-granted `Spellslinger`.
- **Chronomancer Cooldown-Reset & Temporal Control Engine:** Layering **`+41%` increased Cooldown Recovery Rate** (`Unbound Encore` branch `12%` + `Temporal Mastery` cluster + `Quipolatl's Soul Core of Flow` `+8%` CDR / `+8%` Duration) shrinks **`Time Freeze`** to **`37.95s` CD / `3.27s` duration**, **`Time Snap`** to **`21.85s` CD**, **`Inevitable Agony`** to **`1.42s` CD / `12.97s` duration**, and **`Frost Bomb`** to **`4.26s` CD**. On bosses, open with `Inevitable Agony` + `Elemental Weakness` + `Frost Bomb`, lock the boss with `Time Freeze` (`3.27s`), drop `Comet` meteors, trigger `Time Snap` to reset `Frost Bomb`, `Convalescence`, and `Time Freeze`, and let `Inevitable Agony` detonate `25%` of recorded damage (`unmapped_skill_stat` in PoB2, excluded from headline DPS).
- **Penetration & Passive Sustain Math:** Stacking **`66%` Cold Penetration** (`Breath of Ice [18086]` `15%` + `Glaciation [41972]` `18%` + four `6%` small `Cold Penetration` travel nodes `[55250]`, `[62844]`, `[56649]`, `[32427]` = `24%` + `Chrono Hoarfrost Prism` Sapphire `9%`, while `Direct Approach [24483]` supplies `40%` Critical Damage Bonus against Unique Enemies and `0%` Cold Pen) completely pierces Pinnacle bosses' `50%` Base Cold Resistance down to the `0%` PoE2 penetration floor even before `Frost Bomb` (`30%` base Exposure halved by Pinnacle's `50%` less Exposure Effect to `-15%` flat -> `35%` Cold Res) or `Elemental Weakness` (`-46%` Curse -> `-11%` Cold Res, yielding `+9.76%` extra `Comet` DPS past the `0%` floor). **`Flowing Raiment`** (`45%` Mana Regen implicit) + `Clarity II` + `Tasalian Focus` (`68%` Mana Regen) + dual `Amethyst Rings` (`68%` Mana Regen each) + `Open Mind` / `Mana Blessing` / `Efficient Casting` / `Conservative Casting` deliver **`401.3/s` passive Mana Regen** against **`340.8/s` `Comet` spam cost** (`317` Mana at `1.08/s`) = **`+60.5/s` net passive Mana surplus (`100.0%` passive sustain, `0` LifeCost, zero flasks)**.
- **Defensive Identity (Zero `Phased Form`):** Pure Energy Shield Chronomancer without `Phased Form` (so PoB2 Max Hits have zero delayed-recoil inflation), stacking **`1,699` Life + `8,835` Energy Shield** (`1,104.4/s` ES Recharge) with `Atmohua's Soul Core of Retreat` (`30%` ES from Body Armour) and `Chrono Hoarfrost Prism` (`46%` ES from Focus), delivering **`10,534` Physical / `37,621` Elemental / `24,466` Chaos Pinnacle Maximum Hits**, **`75 / 75 / 75 / 75%`** Endgame resistances (`+51 / +51 / +51 / +39%` overcap), **`Soul Core of Ticaba`** (`50%` reduced enemy Critical Damage Bonus), **`Apex of the Moment`** (`20%` Presence Slow), **`Time Freeze`** hard stun-lock, and **`Convalescence`** emergency ES recharge.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/sorceress/chronomancer/comet_time_freeze_chronomancer.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** plus legal Normal Flasks & `Quality: 0` Charms satisfying `equipped_charms <= CharmLimit` across all 7 loadouts, **0 PoB2 warnings**, and **0 `auditInvariants`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Sorceress Chronomancer skill databases, ascendancy guides, and community cold-crit `Comet` / `Time Freeze` showcases:

- [PoE2DB — Chronomancer Ascendancy](https://poe2db.tw/us/Chronomancer)
- [PoE2DB — Unbound Encore](https://poe2db.tw/us/Unbound_Encore)
- [PoE2DB — Time Snap](https://poe2db.tw/us/Time_Snap)
- [PoE2DB — Ultimate Command](https://poe2db.tw/us/Ultimate_Command)
- [PoE2DB — Time Freeze](https://poe2db.tw/us/Time_Freeze)
- [PoE2DB — Inevitability](https://poe2db.tw/us/Inevitability)
- [PoE2DB — Inevitable Agony](https://poe2db.tw/us/Inevitable_Agony)
- [PoE2DB — Apex of the Moment](https://poe2db.tw/us/Apex_of_the_Moment)
- [PoE2DB — Comet](https://poe2db.tw/us/Comet)
- [PoE2DB — Frost Bomb](https://poe2db.tw/us/Frost_Bomb)
- [PoE2DB — Ice Nova](https://poe2db.tw/us/Ice_Nova)
- [Maxroll — Chronomancer Ascendancy Overview](https://maxroll.gg/poe2/resources/chronomancer-ascendancy-overview)
- [PoE-Vault — Chronomancer Ice Nova / Cold Caster Guide](https://www.poe-vault.com/poe2/sorceress/chronomancer/ice-nova-build-guide)
- [Mobalytics — PoE2 Builds Hub](https://mobalytics.gg/poe-2/builds)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Purging the `Controlled Destruction` + `Elemental Focus` Anti-Synergy Traps (V1 -> V2):** Naive Cold-spell V1 socketed `Controlled Destruction` (zeroing `Comet`'s high spell crit scaling) and `Elemental Focus` (disabling Freeze buildup on a Cold Chronomancer!), stranding V1 at `14,158.2` Pinnacle DPS and `0%` Crit. Replacing them with `Chaos Attunement`, `Cold Attunement`, `Concentrated Area`, `Rapid Casting II`, and `Cold Mastery` while stacking Spell Crit on Wand, Focus, Tiara, Gloves, Amulet, and tree (`43.42%` Crit x `4.58x` Crit Multiplier) vaulted Uncursed Pinnacle DPS from `14.2k` to **`194,859.5`** while preserving Freeze + `Perfect Glacial Rune` (`30%` Bonded Freeze Buildup).
2. **Respecting PoB2 `v0.26.0`'s 9-Slot Auto-Granted Skill Group Limit:** Chronomancer allocates three active ascendancy skill groups (`Tree:3605` `Time Snap`, `Tree:58747` `Time Freeze`, `Tree:42035` `Inevitable Agony`) plus one `Dueling Wand` grant (`Item:` `Spellslinger`). Keeping the player skill roster to **5 focused groups** (`Comet`, `Frost Bomb`, `Elemental Weakness`, `Arctic Armour`, `Convalescence`) totals exactly **9 groups**, avoiding PoB2's >9 skill-slot warning across every single loadout.
3. **Why `Allocates Relinquish Your Life` Beats `Pure Chaos` Without Breaking Zero-LifeCost Sustain:** `Relinquish Your Life` grants `+21%` of Damage as Extra Chaos Damage (scaling cleanly with `Chaos Attunement` and `Comet`'s massive Level 30 base hit) with `0` Life Cost on `Comet`, lifting `Comet`'s Chaos portion to `10,268.5` average Chaos hit (`60,256.0` Cold + `553.1` Lightning from `Ice Storm [23907]` `6%` Cold-as-Extra-Lightning + `10,268.5` Chaos Uncursed) and pushing V3 Uncursed Pinnacle DPS from `155.6k` (V2 with `Pure Chaos`) to **`194,859.5`**!
4. **Honest Separation of `Frost Bomb` Exposure, `Elemental Weakness`, and `Inevitable Agony`:** `combat_report(enemy="pinnacle")` strips temporary debuffs and curses to measure pure uncursed/unexposed Pinnacle DPS (**`194,859.5`**; Std Boss: `195,287.3`). Adding `Frost Bomb` (`-15%` Exposure -> `35%` Enemy Cold Res; `31,732.9` AvgHit / `7,454.3` DPS on `4.26s` CD) nudges `Comet` to `195,180.4` (only `+320.9` DPS because `66%` Cold Penetration already zeroes Pinnacle's `50%` Base Cold Res, leaving only `Ice Storm`'s Lightning fraction exposed!). Adding `Elemental Weakness` (`-46%` Ele Res -> `-11%` Enemy Cold Res) takes damage below the `0%` penetration floor to **`214,237.1`** (`+9.76%`).
5. **Clean Wand & Focus Progression & Exact CharmLimit Legality:** Uses `Attuned Wand` (`L1–L45`) -> `Dueling Wand` (`L65–L90`, `Spellslinger`) and `Twig/Tonal/Runed/Druidic/Sacred/Tasalian Focus` (`0` `mod.extra`, `0` `unsupported_default_attack`). Belt Charm Limits scale strictly (`0/0` L1, `1/1` L25 `Linen Belt`, `2/2` L45 `Double Belt`, `3/3` L65–L90 `Fine Belt` `Has 3 Charm Slots`).

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Four (`4`) active upstream PoB2 `v0.26.0` engine gaps on `L90 Endgame` (all strictly conservative — every unmapped/unparsed stat represents *additional* live PoE2 1.0 power or control excluded from headline numbers, with **zero inflated defensive or offensive calculations**):

1. **`unmapped_skill_stat: Comet`** — `Comet` Q20 quality stat (`base_spell_%_chance_to_echo`) is unmapped in PoB2 `v0.26.0`; headline DPS excludes echo procs.
2. **`unmapped_skill_stat: Time Freeze`** — Tree-granted `Time Freeze` stats (`time_freeze_resistance_duration_ms`, `cannot_cancel_skill_before_contact_point`) are unmapped in PoB2 `v0.26.0`; effective CD (`37.95s`) and freeze duration (`3.27s`) compute natively.
3. **`unmapped_skill_stat: Inevitable Agony`** — Tree-granted `Inevitable Agony` recorded-damage burst stat (`curse_pain_synchronisation_base_recorded_damage_%_to_apply`) is unmapped in PoB2 `v0.26.0`; its `25%` recorded damage detonation is completely omitted from headline DPS.
4. **`unparsed_passive: Slow Effect`** — Minor Chronomancer ascendancy travel node (`[27990]`, `6%` increased Magnitude of Slows you inflict) leading to `Apex of the Moment [49049]` has 1 unparsed modifier line in PoB2 `v0.26.0`.

*(Zero `empty_base_flags`, zero `penetration_floor_caveat`, zero `defence_or_companion_caveat`, and zero `auditInvariants`.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with Standard Boss, `Frost Bomb` Exposure, Cursed `Elemental Weakness`, and secondary `Frost Bomb` figures separated cleanly). Zero fake config toggles, zero unchecked charges, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Comet`)** *(Std Boss)* | `14,158.2` *(14,286.1)* | `155,621.4` *(155,979.6)* | **`194,859.5`** *(195,287.3)* | **+1,276%** |
| **Pinnacle Burst DPS (`Comet`)** *(Cursed Pin `EW` + `FB`)* | `14,158.2` *(14,254.1)* | `155,621.4` *(171,652.0)* | **`194,859.5`** *(214,237.1; `195,180.4` `FB`-only)* | **+1,276% Uncursed / +1,403% Cursed** |
| **Secondary Exposure / Reset (`Frost Bomb`)** | `4L` starter | `4L` ilvl 75 | **`7,454.3` Uncursed / `8,264.1` Cursed (`EW`) Pin DPS** (`31,732.9` / `35,180.4` AvgHit, `4.26s` CD, `-15%` Exposure, excl. from `FullDPS`) | Resettable via `Time Snap` |
| **Crit Chance / Multiplier / Cold Pen** | `0.0%` x `0.00` / `57%` Pen | `41.08%` x `4.55` / `65%` Pen | **`43.42%` x `4.58`** / **`66%` Cold Pen** (`1.08/s`) | Full Crit + `50%` Pin Res pierced |
| **Mana Pool & Passive Sustain** | `1,753` (`518.2/s` vs `200.7/s`) | `1,759` (`364.5/s` vs `323.6/s` = `+40.9/s`) | **`1,811`** (`401.3/s` gross reg − `0` deg − `340.8/s` cost = **`+60.5/s` net**) | **`100.0%` sustain (`0` LifeCost)** |
| **Life / Energy Shield** | `2,352 / 4,786` | `1,683 / 8,264` | **`1,699 / 8,835`** (`1,104.4/s` ES Recharge) | **+4,049 ES** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `7,138 / 25,493 / 25,493 / 25,493 / 4,745` | `9,947 / 35,525 / 35,525 / 35,525 / 23,260` | **`10,534 / 37,621 / 37,621 / 37,621 / 24,466`** | **+48% Phys / +416% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 0%` | `75 / 75 / 75 / 75%` | **`75 / 75 / 75 / 75%`** (`+51/+51/+51/+39%` OC) | **+75% Chaos** |
| **Spirit (Reserved / Total / Unreserved)** | `40 / 113 (73)` | `80 / 113 (33)` | **`80 / 113 (33)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `3` | `0` / `4` | **`0` / `4`** (all 7 loadouts) | **0 Warnings / 0 Invariants** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~14-20 Div)` | **`High Endgame (~40-55 Div)`** | Wand + Focus + 1 Jewel |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Controlled Destruction` and `Elemental Focus` from `Comet`; rebuilt `Comet` 6-link with `Chaos Attunement`, `Cold Attunement`, `Concentrated Area`, `Rapid Casting II`, and `Cold Mastery`; added `Elemental Weakness` 4-link and `Convalescence` (`enableGlobal2="true"`); rerouted tree through `Critical Overload`, `Cruel Fate`, `Direct Approach`, `Breath of Ice`, `Endless Blizzard`, `Glaciation`, `Temporal Mastery`, `Dreamcatcher`, and `Jewel [28544]` (`Sapphire`); upgraded to ilvl 75 `Dueling Wand` (`Greater Glacial Rune`), `Sacred Focus`, `Flowing Raiment`, Crit Tiara/Gloves/Amulet (`Allocates Pure Chaos`), and dual `Amethyst Rings`, vaulting Uncursed Pinnacle DPS `11x` (`14.2k -> 155.6k`), capping Chaos Res (`0% -> 75%`), and lifting Chaos Max Hit `4.9x` (`4,745 -> 23,260`).
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame gear across all 10 slots: `Chrono Frostspire` (`Dueling Wand`, `+4` Cold Spell, `84%` more Spell Damage, `71%` Spell Crit Chance, `38%` Spell Crit Bonus, `30%` Cast Speed, `Perfect Glacial Rune`), `Epoch Glacial Focus` (`Tasalian Focus`, `+1` All Spell, `21%` more Spell Damage, `99%` ES, `58%` Spell Crit, `27%` Cast Speed, `68%` Mana Regen, `Atmohua's Soul Core of Retreat`), `Temporal Frost Shroud` (`Flowing Raiment`, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Hourglass Frost Crown` (`Ancestral Tiara`, `Quipolatl's Soul Core of Flow` `+8%` CDR / `+8%` Duration), `Snapfreeze Grips` (`Sirenscale Gloves`, `Fenumus' Rune of Spinning`), `Chronostep Sandals` (`Sekhema Sandals`, `Perfect Mind Rune`), `Comet Pendulum` (`Solar Amulet`, `+3` All Spell, `Allocates Relinquish Your Life`), `Rimecycle Signet` & `Timestop Band` (`Amethyst Rings`), `Chronoweave Sash` (`Fine Belt`, `Has 3 Charm Slots`), and `Chrono Hoarfrost Prism` (`Sapphire [28544]`), pushing Uncursed Pinnacle sustained DPS to **`194,859.5`** (`214,237.1` Cursed Pin), Mana surplus to **`+60.5/s`**, ES to **`8,835`**, and Pinnacle Max Hits to **`10,534 / 37,621 / 24,466`**.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.1 | 7.2 | **7.4** | Smooth 0-warning, 0-invariant monotone curve from L1 `Spark + Frost Bomb` to L25 `Ice Nova + Frostbolt + Frost Bomb` (already `75/75/75%` Ele res capped), L45 `Comet` + `Time Snap` + `Time Freeze` (`61%` Chaos res), and L65 `Inevitable Agony` (`37.4k` Boss DPS, `75/75/75/75%` resists); mild early transition before L45 `Comet`. |
| `map_clear_qol` | 5.0 | 7.0 | **7.2** | `1.08/s` `Comet` meteors + `Frost Bomb` + `Apex of the Moment` `20%` Presence Slow + `1.339x` MS shatter packs reliably, while `Concentrated Area` favors bossing (`Magnified Area II` recommended for speed mapping), `Comet`'s impact delay requires leading fast packs, and no `Blink` is slotted. |
| `sustained_boss_dps` | 4.0 | 7.6 | **7.9** | **`194,859.5`** honest Uncursed Pinnacle sustained DPS (`195,287.3` Std Boss; `195,180.4` with `Frost Bomb`; **`214,237.1`** Cursed `Elemental Weakness` + `Frost Bomb`) at **`100.0%` passive Mana sustain (`+60.5/s`)**, backed by `Frost Bomb` (`7.5k–8.3k` DPS, resettable via `Time Snap`) and unmodeled `Inevitable Agony` `25%` burst + `Comet` Q20 echoes; grounded below `8.0` by `Comet`'s `1.08/s` cast cadence and fall delay. |
| `survivability_recovery` | 4.3 | 7.5 | **7.7** | **`10,534` Phys / `37,621` Ele / `24,466` Chaos** uninflated Pinnacle Max Hits (zero `Phased Form`) on `1,699` Life + `8,835` ES, `75/75/75/75%` resists (`+51/+51/+51/+39%` OC), `Soul Core of Ticaba` (`50%` reduced crit bonus), `Apex of the Moment` `20%` slow, `Time Freeze` (`3.27s`) + `Time Snap` reset, and `Convalescence` instant ES recharge; pure ES frame lacks Block, Recoup, or passive Life Regen (`5.0s` ES recharge delay without `Convalescence`). |
| `budget_progression` | 7.0 | 7.2 | **6.7** | Zero chase uniques, only 1 crafted 4-mod `Sapphire` jewel, and strong `V2` mid-trade entry (`155.6k` Pin DPS on ilvl 75 rares), while `V3` crafts 6-affix ilvl 82 Wand + Focus + Amulet + `Flowing Raiment` with Perfect Runes and 3 Soul Cores (`~40-55 Div`). |
| `pob2_accuracy` | 6.4 | 7.3 | **7.4** | Base `9.0` for `0` warnings, `0` `auditInvariants`, 100% legal `Crafted: true` XML, and zero defensive inflation (`Phased Form` not taken), minus `1.6` (`-0.4` each) for 4 active upstream gaps (`Comet` Q20 echo, `Time Freeze`, `Inevitable Agony` burst, `Slow Effect`). |
| **`overall` (mean)** | **5.30** | **7.30** | **7.38** | **Uninflated 195k-Pinnacle Cold Crit Chronomancer anchored on `Time Freeze` + `Time Snap` + `Inevitable Agony`.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and legal `CharmLimit` compliance**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Primary | Stage / Pin Sust DPS | Pin Burst DPS | Life / ES | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms | Warn / Inv |
|---|---:|---:|---:|---|---|---:|---:|---|---:|---|---:|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | `Spark` | 3.1 / 1.6 | 4.9 | `42 / 73` | 0 / 0 / 0 / 0 | 115 / 115 / 115 / 115 / 79 | 0 / 1 | 0 / 0 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | `Ice Nova` | 139.8 / 69.9 | 69.9 | `710 / 807` | 75 / 75 / 75 / 0 | 1,517 / 6,068 / 6,068 / 6,068 / 1,114 | 30 / 30 | 1 / 1 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | `Comet` | 2,844.6 / 2,555.0 | 2,555.0 | `978 / 2,537` | 75 / 75 / 75 / 61 | 3,515 / 14,060 / 14,060 / 14,060 / 5,760 | 70 / 114 | 2 / 2 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | `Comet` | 37,404.7 / 37,324.5 | 37,324.5 | `1,364 / 7,333` | 75 / 75 / 75 / 75 | 8,697 / 34,788 / 34,788 / 34,788 / 20,122 | 70 / 113 | 3 / 3 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | `Comet` | 96,044.4 / 95,843.9 | 101,171.5 | `1,500 / 8,137` | 75 / 75 / 75 / 75 | 9,637 / 38,548 / 38,548 / 38,548 / 22,274 | 80 / 113 | 3 / 3 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | `Comet` | 148,323.5 / 147,989.5 | 158,509.9 | `1,567 / 8,751` | 75 / 75 / 75 / 75 | 10,318 / 41,272 / 41,272 / 41,272 / 23,770 | 80 / 113 | 3 / 3 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | `Comet` | 195,287.3 / **194,859.5** | **194,859.5** | **`1,699 / 8,835`** | **75 / 75 / 75 / 75** | **10,534 / 37,621 / 37,621 / 37,621 / 24,466** | **80 / 113** | **3 / 3** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 27 / 10`, `Dex 12 / 0`, `Int 236 / 157` (all met cleanly).
- **Sustain:** `1,811` Max Mana; **`401.3/s` gross Mana Regen** − **`0/s` degen** − **`340.8/s` cast cost** (`317` Mana at `1.08` casts/sec) = **`+60.5/s` net passive Mana surplus** (`100.0%` uptime, `0` LifeCost, `0` ESCost, `0/s` Life Regen, `1,104.4/s` ES Recharge on `5.0s` delay).
- **Crit / Penetration / Curse Parity:** `43.42%` Critical Hit Chance, `4.58x` Critical Damage Multiplier, `1.08` casts/sec, `66%` Cold Penetration vs PoB2 `v0.26.0` Pinnacle Boss base resists (`50%` Fire/Cold/Lightning, `0%` Chaos). Pure uncursed/unexposed `combat_report(enemy="pinnacle")` = **`194,859.5`** (`195,287.3` Std Boss); with `Frost Bomb` (`-15%` Exposure -> `35%` Cold Res) = `195,180.4` (`60,256.0` Cold / `553.1` Lightning from `Ice Storm` / `10,268.5` Chaos avg hit); with `Elemental Weakness` (`-46%` Ele Res -> `-11%` Cold Res) + `Frost Bomb` = **`214,237.1`** (`66,884.2` Cold / `864.7` Lightning / `10,268.5` Chaos avg hit). Secondary `Frost Bomb` = `31,732.9` AvgHit / `7,454.3` DPS Uncursed (`35,180.4` AvgHit / `8,264.1` DPS Cursed `EW`) on `4.26s` CD.
- **Chronomancer Cooldowns & Spirit (`+41%` CDR, `+8%` Duration):** `Time Freeze` = `37.95s` CD / `3.27s` dur; `Time Snap` = `21.85s` CD; `Inevitable Agony` = `1.42s` CD / `12.97s` dur; `Elemental Weakness` = `10.4s` dur. Spirit = `80 / 113` (`33` unreserved): `Arctic Armour` (`30`) + `Clarity II` (`20`) + `Convalescence` (`30`) vs `100` campaign + `13` `Solar Amulet` implicit.
- **Equipped Endgame Gear & Jewel Verified Live:** `Chrono Frostspire` (`Dueling Wand`, `Perfect Glacial Rune`), `Epoch Glacial Focus` (`Tasalian Focus`, `Atmohua's Soul Core of Retreat`), `Temporal Frost Shroud` (`Flowing Raiment`, `45%` Mana Regen implicit, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Hourglass Frost Crown` (`Ancestral Tiara`, `Quipolatl's Soul Core of Flow`), `Snapfreeze Grips` (`Sirenscale Gloves`, `Fenumus' Rune of Spinning`), `Chronostep Sandals` (`Sekhema Sandals`, `Perfect Mind Rune`), `Comet Pendulum` (`Solar Amulet`, `+13` Spirit implicit, `Allocates Relinquish Your Life`), `Rimecycle Signet` (`Amethyst Ring`, `+10%` Chaos Res, `+44%` Fire Res) & `Timestop Band` (`Amethyst Ring`, `+10%` Chaos Res, `+44%` Cold Res), `Chronoweave Sash` (`Fine Belt`, `Has 3 Charm Slots`, `0.28` + `0.62` flask charges/s), `Ultimate Life/Mana Flasks`, `Thawing` / `Staunching` / `Amethyst` Charms (`3/3`), and `Chrono Hoarfrost Prism` (`Sapphire [28544]`: `17%` Crit Bonus, `11%` Mana Regen, `9%` Cold Pen, `46%` Focus ES).
- **Active Notables Verified Live:** Ascendancy (`Unbound Encore [3605]`, `Ultimate Command [58747]`, `Inevitability [42035]`, `Apex of the Moment [49049]`), Anoint (`Relinquish Your Life`), and 23 Tree Notables (`Arcane Intensity`, `Breath of Ice`, `Conservative Casting`, `Critical Overload`, `Cruel Fate`, `Dampening Shield`, `Direct Approach`, `Dreamcatcher`, `Efficient Casting`, `Endless Blizzard`, `Glaciation`, `Ice Storm`, `Insightfulness`, `Mana Blessing`, `Melding`, `Open Mind`, `Patient Barrier`, `Practiced Signs`, `Pure Energy`, `Raw Power`, `Relentless Fallen`, `Spiral into Mania`, `Temporal Mastery`).

---

## Ledger Entry JSON

```json
{
  "slug": "comet_time_freeze_chronomancer",
  "name": "Time Freeze & Time Snap Cold Crit Comet Chronomancer",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/sorceress/chronomancer/comet_time_freeze_chronomancer.xml",
  "reportPath": "docs/gauntlet/builds/sorceress/chronomancer/comet_time_freeze_chronomancer_report.md",
  "primarySkill": "Comet",
  "weaponSetup": "1H Wand (Dueling Wand) + Focus (Tasalian Focus)",
  "researchLinks": [
    "https://poe2db.tw/us/Chronomancer",
    "https://poe2db.tw/us/Unbound_Encore",
    "https://poe2db.tw/us/Time_Snap",
    "https://poe2db.tw/us/Ultimate_Command",
    "https://poe2db.tw/us/Time_Freeze",
    "https://poe2db.tw/us/Inevitability",
    "https://poe2db.tw/us/Inevitable_Agony",
    "https://poe2db.tw/us/Apex_of_the_Moment",
    "https://poe2db.tw/us/Comet",
    "https://poe2db.tw/us/Frost_Bomb",
    "https://poe2db.tw/us/Ice_Nova",
    "https://maxroll.gg/poe2/resources/chronomancer-ascendancy-overview",
    "https://www.poe-vault.com/poe2/sorceress/chronomancer/ice-nova-build-guide",
    "https://mobalytics.gg/poe-2/builds",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Comet",
    "unmapped_skill_stat: Time Freeze",
    "unmapped_skill_stat: Inevitable Agony",
    "unparsed_passive: Slow Effect"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.1,
        "map_clear_qol": 5.0,
        "sustained_boss_dps": 4.0,
        "survivability_recovery": 4.3,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.4,
        "overall": 5.3
      },
      "sustainedDps": 14158.2,
      "burstDps": 14158.2,
      "life": 2352,
      "es": 4786,
      "maxHits": {
        "phys": 7138,
        "fire": 25493,
        "cold": 25493,
        "lightning": 25493,
        "chaos": 4745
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
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.5,
        "budget_progression": 7.2,
        "pob2_accuracy": 7.3,
        "overall": 7.3
      },
      "sustainedDps": 155621.4,
      "burstDps": 155621.4,
      "life": 1683,
      "es": 8264,
      "maxHits": {
        "phys": 9947,
        "fire": 35525,
        "cold": 35525,
        "lightning": 35525,
        "chaos": 23260
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~14-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.9,
        "survivability_recovery": 7.7,
        "budget_progression": 6.7,
        "pob2_accuracy": 7.4,
        "overall": 7.38
      },
      "sustainedDps": 194859.5,
      "burstDps": 194859.5,
      "life": 1699,
      "es": 8835,
      "maxHits": {
        "phys": 10534,
        "fire": 37621,
        "cold": 37621,
        "lightning": 37621,
        "chaos": 24466
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "High Endgame (~40-55 Div)"
    }
  }
}
```
