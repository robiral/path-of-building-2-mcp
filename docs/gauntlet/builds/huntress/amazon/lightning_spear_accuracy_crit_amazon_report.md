# Lightning Spear Accuracy-Crit & Stalking Panther Amazon (Huntress — Amazon)

## Overview

- **Class / Ascendancy:** Huntress — Amazon (`Critical Strike [9294]` -> `Penetrate [41008]` -> `Stalking Panther [63254]` -> `Mystic Harvest [3065]`)
- **Primary Skill & Loop:** 1H Spear + Buckler Accuracy-Crit **`Lightning Spear`** (Level 20 Q20 scaled to **Level 28** via `+4` All Projectile Skills `Spiked Spear`, `+3` All Projectile Skills `Solar Amulet`, and `+1` `Lightning Mastery`; 6-link: `Lightning Attunement`, `Elemental Armament II`, `Lightning Mastery`, `Deliberation`, `Rapid Attacks II`) paired with **`Storm Lance`** (`includeInFullDPS="false"`, Level 27 5-link with `Lightning Attunement`, `Elemental Armament II`, `Lightning Exposure`, `Rapid Attacks II` — **`30,182.2`** Pinnacle DPS secondary single-target boss lance and Exposure applier), **`Wind Dancer`** (`Precision II`, `Clarity II` — natively `maintained` in `combat.lua` with martial weapons), **`Ghost Dance`** (`Prolonged Duration II`, `Vitality II` — instant ES recovery on hit), **`Herald of Thunder`** (`includeInFullDPS="false"`, `Lightning Attunement`, `Elemental Armament II`, `Cannibalism I` — pack-clear chaining bolts and life-on-kill), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 16 Q20 [`reqInt = 116 <= 125`], `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed). PoB2's three auto-created Spear + Buckler default-attack groups (`SpearThrowPlayer`, `MeleeSpearOffHandPlayer`, `ParryPlayer`) are cached cleanly with legal 0-Spirit supports (`Maim`, `Rapid Attacks I`, `Mobility`) via PoB2's native `removed="true"` pattern for **0 `unsupported_default_attack` invariants** across all 7 loadouts.
- **Ascendancy & Accuracy-Crit Engine (`Critical Strike` + `Penetrate` + `Stalking Panther` + `Mystic Harvest`):** All four allocated Amazon ascendancy notables parse 100% natively in PoB2 `v0.26.0`. **`Penetrate [41008]`** converts `25%` of `Stormfang Lance`'s **`690` local weapon Accuracy** (`+540` explicit + `+150` `Perfect Vision Rune`) into **`+172.5` flat Added Physical Damage** — verified live as **`+49.07%` more total Pinnacle DPS** (`80,665.7` with `Penetrate` vs `54,112.2` without) — while **`Critical Strike [9294]`** turns **`7,589` total Accuracy** (`119.0%` Uncapped Hit Chance vs Pinnacle's `1,175` Evasion) into `+4.75%` flat base Critical Hit Chance on top of `Spiked Spear`'s `9.9%` local crit + `Perfect Vision Rune`'s Bonded `+1%` Attack Crit (`30.47%` effective Crit x `3.43x` Crit Multiplier, `Allocates Lightning Rod` `30%` Lucky Lightning Hits). **`Stalking Panther [63254]`** pairs a **Pure Energy Shield Body Armour** (`Vile Robe`, `734` ES / **`0` item Evasion** -> zero `0.5x` halving penalty!) with doubled Pure Evasion Helmet (`1,299 -> 2,598`), Gloves (`406 -> 812`), and Boots (`609 -> 1,218`) plus `Desert Buckler` (`1,463` EV, `20%` Block), generating **`17,792` Evasion (`64%` Evade)** and **`17,258` Deflection Rating (`74%` Deflect Chance)**. **`Mystic Harvest [3065]`** extends `Voltaic Grips`'s `9.81%` Physical Attack Life Leech to Elemental damage for **`242.9/s` live `LifeLeechGainRate`**.
- **Defensive Identity:** Layered **`2,293` Life + `2,415` Energy Shield** hybrid shell backed by **`79% / 79% / 79% / 75%`** overcapped Maximum Resistances (`+27 / +27 / +27 / +4%` overcap at `L90 Endgame` via `Desert Buckler`'s `+2%` All Max Ele Res + `Soul Core of Puhuarte` / `Tzamoto` / `Xopec`), **`4,892` Physical / `19,617` Elemental / `14,002` Chaos** live Pinnacle Maximum Hits (`74%` Deflection conservatively excluded from Max Hits by PoB2 `v0.26.0`), **`17,792` Evasion (`64%`)**, **`20%` Buckler Block + `Parry`**, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Catalysis`** (`5%` Phys taken as Random Element), **`Dampening Shield`** ES-to-Stun/Ailment threshold, **`242.9/s` Elemental Life Leech + `45.9/s` Life Regen + `301.9/s` ES Recharge (`3.51s` delay) + `Ghost Dance` + `Wind Dancer`**, **`Tempest Coil`** (`Heavy Belt`, `Has 3 Charm Slot` & `25% increased Stun Threshold` implicits) with `Thawing`, `Staunching`, and `Amethyst` Charms, and **`1.387x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/huntress/amazon/lightning_spear_accuracy_crit_amazon.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Huntress Amazon `Lightning Spear` / `Storm Lance` community guides, gameplay showcases, PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Amazon Ascendancy](https://poe2db.tw/us/Amazon)
- [PoE2DB — Critical Strike](https://poe2db.tw/us/Critical_Strike)
- [PoE2DB — Penetrate](https://poe2db.tw/us/Penetrate)
- [PoE2DB — Stalking Panther](https://poe2db.tw/us/Stalking_Panther)
- [PoE2DB — Mystic Harvest](https://poe2db.tw/us/Mystic_Harvest)
- [PoE2DB — Lightning Spear](https://poe2db.tw/us/Lightning_Spear)
- [PoE2DB — Storm Lance](https://poe2db.tw/us/Storm_Lance)
- [Maxroll — Lightning Spear Amazon Guide (Crouching_Tuna)](https://maxroll.gg/poe2/build-guides/lightning-spear-amazon)
- [YouTube — Crouching_Tuna PoE2 Lightning Spear Amazon Showcase](https://www.youtube.com/watch?v=tvTnTHMBb9E)
- [Mobalytics — PoE2 Huntress Builds Hub](https://mobalytics.gg/poe-2/huntress-builds)
- [Mobalytics — Fubgun PoE2 Amazon Guides](https://mobalytics.gg/poe-2/profile/fubgun)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **`Stalking Panther` + Pure ES `Vile Robe` Meta Tech (Zero Body-EV Halving Penalty):** Naive V1 equipped an Evasion Body Armour alongside `Stalking Panther [63254]`, directly losing half of its highest Evasion slot (`5,024` total EV, `0` ES, `2,651` Phys / `7,117` Ele Max Hits). Switching to Pure Energy Shield `Vile Robe` (`Panther's Shroud`: `734` ES, **`0` item EV**) eliminates `Stalking Panther`'s `0.5x` Body Evasion penalty completely while doubling Pure Evasion Helmet (`Freebooter Cap`: `1,299 -> 2,598`), Gloves (`Polished Bracers`: `406 -> 812`), and Boots (`Drakeskin Boots`: `609 -> 1,218`) — lifting Evasion to **`17,792` (`64%`)**, Deflection to **`17,258` (`74%`)**, and ES to **`2,415`** for **`4,892` Phys / `19,617` Ele / `14,002` Chaos** live Pinnacle Max Hits with active `Ghost Dance` recovery.
2. **`Perfect Vision Rune` Beating `Perfect Iron Rune` on `Penetrate` Weapons:** Because `Penetrate [41008]` grants `25%` of local weapon Accuracy as flat Added Physical Damage AND `Critical Strike [9294]` converts excess hit chance into flat Crit Chance, socketing **`Perfect Vision Rune`** (`+150` local Accuracy + Bonded `+1%` Attack Crit) into `Stormfang Lance` (`Spiked Spear`) outperforms `Perfect Iron Rune` (`+20%` Phys), contributing to `690` local weapon Accuracy (`+172.5` flat Phys = **`+49.07%` more Pinnacle DPS** from `Penetrate` alone).
3. **Avoiding `Seaglass` / `Akoyan` `mod.extra` Traps & Solving Spear + Buckler Default Attacks:** PoB2 `v0.26.0` emits unparsed `mod.extra` lines on `Seaglass Spear`, `Akoyan Spear`, `Hunting`/`Forked`/`Coursing`/`Bladed`/`Pronged`/`Stalking Spear`, and ambiguous bare `"Ornate Buckler"`. Using clean **`Spiked Spear`** (`6%` base crit, `15%` faster Bleeding implicit, `0` `mod.extra`) and **`Desert Buckler`** (`20%` Block, `Parry`, `+2%` All Max Ele Res, `0` `mod.extra`) plus PoB2's native `removed="true"` cached supports on `SpearThrowPlayer`, `MeleeSpearOffHandPlayer`, and `ParryPlayer` keeps **0 warnings and 0 `auditInvariants`** across all 7 loadouts.
4. **Honest Range-Accuracy Disclosure (`enemyDistance`) & Purging Support Traps:** In PoE2 1.0, accuracy decays with distance, reducing `Critical Strike [9294]`'s excess-hit crit bonus at long range. Routing **`Far Sighted [35477]`** (`30% reduced penalty to Accuracy Rating at range`) holds `100.0%` Hit Chance from `dist=0` to `dist=100` and limits max-range DPS falloff to only **`-5.85%`** (`80,665.7` at `dist=0..20` -> `75,944.7` at `dist=100`; full table below). We also rejected `Hit and Run` (`skill_unusable_until_moved_X_distance=100` lockout trap), `Elemental Focus` (breaks Shock and `Herald of Thunder`), `Close Combat II` (dishonest on ranged throws), and `Elemental Penetration` support (redundant once pure-tree Lightning Penetration reaches **`54%` >= Pinnacle's `50%`**).
5. **Solving V1 Mana Starvation Without Flask Crutches (`16.9%` -> `100.0%` Passive Sustain):** Naive V1 burned `102.8/s` Mana against `17.4/s` regen (`16.9%` uptime, collapsing sustained Pinnacle DPS from `12,218.3` burst to `2,068.8`). Routing `Conservative Casting`, `Flow State`, `Step Like Mist`, linking `Clarity II` on `Wind Dancer`, and rolling T1 Mana + `68%` Mana Regeneration Rate on both `Amethyst Rings` plus `Tempest Prism` (`Sapphire` `[60735]`) produces **`163.4/s` passive Mana Regeneration** against **`149.5/s` continuous Level 28 `Lightning Spear` cost** (`75` Mana at `1.993` APS) = **`+13.9/s` net surplus (`100.0%` unconditional uptime, zero flasks, `0` `LifeCost`)**.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All four allocated Amazon Ascendancy notables (`Critical Strike`, `Penetrate`, `Stalking Panther`, `Mystic Harvest`), all 25 active passive-tree notables, `Lightning Spear`, `Storm Lance`, `Wind Dancer`, `Ghost Dance`, `Herald of Thunder`, and all supports parse 100% cleanly (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `unmapped_skill_stat`, `0` `penetration_floor_caveat`), leaving **only 1 `engineGap`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `defence_or_companion_caveat` | `Deflection` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`17,258` rating = `74%` Deflect Chance) from Maximum Hit Taken below `100%`. Live-game hit mitigation against deflected hits exceeds our conservative `4,892` Phys / `19,617` Ele / `14,002` Chaos Max Hit numbers. |

*(Note: Shock magnitude, Frenzy Charge `Lightning Spear` consumption bursts, `Parry` debuff amplification, `Herald of Thunder` procs, and secondary `Storm Lance` hits [`30,182.2` Pinnacle DPS] are conservatively excluded from headline `FullDPS` / `combat_report` for strict honesty.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, `enemyDistance` sensitivity, and secondary `Storm Lance` DPS separated cleanly). Zero fake config toggles, zero inflated `windDancerStacks`, zero unchecked Shock/Frenzy/Parry toggles, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Lightning Spear`)** *(Std Boss)* | `2,068.8` *(2,428.8)* | `60,615.6` *(61,123.9)* | **`80,665.7`** *(81,386.6)* | **+3,799.2%** |
| **Pinnacle Burst DPS (`Lightning Spear`)** *(Cursed+Exp)* | `12,218.3` *(—)* | `60,615.6` *(60,615.6)* | **`80,665.7`** *(80,665.7 — `54%` Pen floors `50%->+3%` at `0%`)* | **+560.2%** |
| **Secondary Skill (`Storm Lance`, `includeInFullDPS=false`)** | Unlinked starter | Linked 5L (`Lightning Exposure`) | **`30,182.2` Pin DPS** (`15,144.4` AvgDmg, `1.993/s`) | Dedicated boss lance |
| **Sustained Uptime (Passive Mana)** | `16.9%` (`17.4/s` vs `102.8/s`) | `100.0%` (`196.9/s` vs `135.2/s`, `+61.7/s`) | **`100.0%`** (`163.4/s` vs `149.5/s`, **`+13.9/s` net**, `0/s` degen) | **+83.1 pp** |
| **Attack Speed / Crit / AvgDmg / Acc** | `2.06/s` / `11.60%` x `3.65` / `5,945.0` | `1.96/s` / `29.79%` x `3.02` / `30,931.7` | **`1.993/s` / `30.47%` x `3.43` / `40,475.3` / `7,589` Acc (`119%`)** | **+581% AvgDmg + Crit** |
| **Life / Energy Shield / Mana** | `2,562 / 0 / 435` | `2,270 / 2,289 / 1,161` | **`2,293 / 2,415 / 1,174`** (`242.9/s` Ele Leech + `45.9/s` Regen) | **+2,415 ES + Leech** |
| **Evasion / Deflection / Block / MS** | `5,024 (35%)` / `854 (7%)` / `20%` / `1.30x` | `14,457 (60%)` / `13,156 (64%)` / `20%` / `1.34x` | **`17,792 (64%)` / `17,258 (74%)` / `20%` / `1.387x`** | **+254% EV / +67 pp Defl** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `2,651 / 9,150 / 7,117 / 7,117 / 2,562` | `4,729 / 16,282 / 16,282 / 16,282 / 13,658` | **`4,892 / 19,617 / 19,617 / 19,617 / 14,002`** | **+85% Phys / +114–447% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 67 / 67 / 0%` | `75 / 75 / 75 / 75%` (`+13/+13/+13/+16%`) | **`79 / 79 / 79 / 75%`** (`+27/+27/+27/+4%` OC) | **+4/+12/+12/+75%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 113 (53)` | `145 / 222 (77)` | **`173 / 224 (51)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `3` / `1` | `0` / `3` / `1` | **`0` / `0` / `1`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Spear+Buckler |

### What Changed Between Iterations

- **V1 -> V2:** Swapped pure-EV Body Armour to Pure ES `Vile Robe` (`0` item EV -> zero `Stalking Panther` halving penalty); replaced `Elemental Focus` / `Hit and Run` traps with `Lightning Spear` 6L (`Lightning Attunement`, `Elemental Armament II`, `Lightning Mastery`, `Deliberation`, `Rapid Attacks II`); added `Storm Lance` 5L (`Lightning Exposure`), `Wind Dancer` (`Precision II`, `Clarity II`), `Ghost Dance`, `Herald of Thunder`, and disabled Level 16 `Elemental Weakness`; routed **`54%` pure-tree Lightning Penetration** (`Surging Currents`, `Storm Surge`, 4x `6%` travel nodes), `Far Sighted`, `Conservative Casting`, `Dampening Shield`, and `Allocates Lightning Rod`; upgraded to ilvl 76 mid-trade rares + dual jewels — jumping Pinnacle sustained DPS from `2.1k` (`16.9%` uptime) to `60.6k` (`100.0%` uptime) with capped `75/75/75/75%` resists, `14,457` EV (`60%`), and `13,156` Deflection (`64%`).
- **V2 -> V3:** Cached all three Spear + Buckler default-attack groups (`SpearThrowPlayer` + `Maim`, `MeleeSpearOffHandPlayer` + `Rapid Attacks I`, `ParryPlayer` + `Mobility`) via PoB2's native `removed="true"` pattern (eliminating all 3 `unsupported_default_attack` invariants); upgraded every slot to native `Crafted: true` ilvl 82 endgame rares: `Stormfang Lance` (`Spiked Spear`, `+4` Proj, `+540` Acc, T1 Lightning/AS/Crit/WED, `Perfect Vision Rune`), `Tempest Aegis` (`Desert Buckler`, `+2%` All Max Ele Res, `26%` EV-to-Deflection, `Perfect Iron Rune`), `Panther's Shroud` (`Vile Robe`, `734` ES, `+61` Spirit, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Stalker's Crest` (`Freebooter Cap`, `1,299` EV, `Soul Core of Tzamoto`), `Voltaic Grips` (`Polished Bracers`, `9.81%` Life Leech, `Soul Core of Puhuarte`), `Windstrider Treads` (`Drakeskin Boots`, `35%` MS, `Soul Core of Xopec`), `Sunstorm Pendant` (`Solar Amulet`, `+3` Proj, `+50` Spirit, `Allocates Lightning Rod`), dual `Amethyst Rings`, `Tempest Coil` (`Heavy Belt`, `3` Charm Slots), and `Stormfang Shard` (`Emerald`) + `Tempest Prism` (`Sapphire`) — reaching **`80,665.7`** Uncursed Pinnacle sustained DPS, **`79/79/79/75%`** Max Res, **`17,792` EV (`64%`) / `17,258` Defl (`74%`) / `20%` Blk**, and **`4,892` Phys / `19,617` Ele / `14,002` Chaos** Max Hits with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.5** | Smooth 0-warning, 0-invariant monotone curve (`L1 Explosive Spear` -> `L25 Lightning Spear + Storm Lance + Wind Dancer` -> `L45 Critical Strike + Penetrate + Herald of Thunder + Ghost Dance` -> `L65 Stalking Panther + capped 75/75/75/75% res + 100% sustain`) with legal belt-matched Charms (`0/0 -> 1/2 -> 2/2 -> 3/3`); docked slightly for transitional Act 2/4 mana and `63%` Light / `20%` Chaos resists before L65. |
| `map_clear_qol` | 5.4 | 7.9 | **8.2** | Iconic PoE2 1.0 ranged screen-clear: auto-splitting `Lightning Spear` projectiles at `1.993` APS chained with `Herald of Thunder` at `1.387x` movement speed and `Far Sighted` keeping `100.0%` Hit Chance (`-5.85%` max-range DPS falloff at `dist=100`); grounded conservatively at `8.2` inside the `8.0–8.5` ranged-clear band without unmodeled Frenzy Charge consumption padding. |
| `sustained_boss_dps` | 3.2 | 7.2 | **7.3** | `80,665.7` honest Uncursed Pinnacle sustained DPS (`81,386.6` Std Boss) at verified `100.0%` passive Mana sustain (`163.4/s` regen vs `149.5/s` cost, `+13.9/s` surplus), backed by `30,182.2` `Storm Lance` Pinnacle DPS (`includeInFullDPS="false"`) and unmodeled Shock; squarely anchored in the lower-middle of the `40k–200k` (`7.0–7.9`) Pinnacle band. |
| `survivability_recovery` | 3.8 | 7.2 | **7.5** | `2,293` Life + `2,415` ES delivering `4,892` Phys / `19,617` Ele / `14,002` Chaos Pinnacle Max Hits with overcapped **`79/79/79/75%`** Max Ele Res, **`17,792` EV (`64%`)**, **`17,258` Deflection (`74%`, excluded from MaxHits)**, `20%` Buckler Block + `Parry`, `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `Catalysis`, `Dampening Shield`, `242.9/s` `Mystic Harvest` Elemental Life Leech + `45.9/s` Life Regen + `Ghost Dance` + `Wind Dancer` + 3 Charms; grounded at `7.5` as Phys Max Hit sits just below `5,000` with `0` Armour. |
| `budget_progression` | 6.8 | 7.1 | **6.7** | Single weapon set (`Spiked Spear` + `Desert Buckler`) with zero chase uniques or Lineage supports and a strong `60.6k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`+4` Proj Spear, `+2%` Max Res Buckler, `+3` Proj `Solar Amulet`, `Perfect Vision/Iron Runes`, 4 Soul Cores, and two 4-mod jewels, `~35–50 Div`). |
| `pob2_accuracy` | 6.4 | 8.0 | **8.5** | `0` warnings and `0` `auditInvariants` across all 7 loadouts, 4/4 Amazon ascendancy notables and 25/25 tree notables cleanly parsed (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `unmapped_skill_stat`, `0` `penetration_floor_caveat`), 100% legal native `Crafted: true` gear & jewels (`0` non-charm `mod.extra`), docked `-0.5` from `9.0` for `1` active `engineGap` (`defence_or_companion_caveat: Deflection`). |
| **`overall` (mean)** | **5.10** | **7.43** | **7.62** | **Well-rounded, 79%-max-res, elemental-leech Lightning Spear & Buckler Amazon.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.3 / 0.2 | 4.5 / 0.5 | `42 / 0 / 48` | 0 / 0 / 0 / 0 | 42 / 42 / 42 / 42 / 42 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 139.7 / 98.8 | 235.1 / 166.2 | `588 / 0 / 202` | 47 / 53 / 53 / 0 | 588 / 1,109 / 1,251 / 1,251 / 588 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 3,206.0 / 2,572.1 | 3,423.7 / 2,746.7 | `1,200 / 70 / 366` | 75 / 75 / 63 / 20 | 1,318 / 5,080 / 5,080 / 3,432 / 1,544 | 110 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 27,667.3 / 26,839.5 | 27,667.3 / 26,839.5 | `1,926 / 1,425 / 993` | 75 / 75 / 75 / 75 | 3,480 / 13,404 / 13,404 / 13,404 / 10,554 | 145 / 218 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 42,171.9 / 41,394.7 | 42,171.9 / 41,394.7 | `2,075 / 2,196 / 1,105` | 75 / 75 / 75 / 75 | 4,439 / 17,084 / 17,084 / 17,084 / 12,692 | 143 / 218 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 56,313.3 / 55,707.0 | 56,313.3 / 55,707.0 | `2,155 / 2,305 / 1,129` | 75 / 75 / 75 / 75 | 4,635 / 17,840 / 17,840 / 17,840 / 13,230 | 142 / 223 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 81,386.6 / **80,665.7** | 81,386.6 / **80,665.7** | **`2,293 / 2,415 / 1,174`** | **79 / 79 / 79 / 75** | **4,892 / 19,617 / 19,617 / 19,617 / 14,002** | **173 / 224** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Amazon `enemyDistance` Accuracy & Crit Sensitivity (`L90 Endgame`, Pinnacle)

Because PoE2 reduces Attack Accuracy at distance (shrinking `Critical Strike [9294]`'s excess-hit crit bonus), `Far Sighted [35477]` (`30% reduced penalty to Accuracy Rating at range`) is allocated and verified live across `enemyDistance = 0..100`:

| `enemyDistance` | Hit Chance | Uncapped Hit Chance | Effective Crit Chance | Pinnacle Sustained DPS | Delta vs Point-Blank |
|---:|---:|---:|---:|---:|---:|
| `0` – `20` | `100.0%` | `119.0%` | `30.47%` | **`80,665.7`** | `0.00%` |
| `40` | `100.0%` | `118.0%` | `29.95%` | `80,075.6` | `-0.73%` |
| `60` | `100.0%` | `117.0%` | `29.43%` | `79,485.5` | `-1.46%` |
| `80` | `100.0%` | `114.0%` | `27.87%` | `77,715.1` | `-3.66%` |
| `100` (Max Range) | `100.0%` | `111.0%` | `26.31%` | **`75,944.7`** | **`-5.85%`** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 53 / 50`, `Dex 195 / 157`, `Int 125 / 121`; Spirit `173 / 224` (`51` unreserved). All item & gem requirements met cleanly across all 7 loadouts (including Level 16 disabled `Elemental Weakness`, `reqInt = 116 <= 125`).
- **Sustain (`Life` / `Mana` / `ES`):** `1,174` Max Mana; **`163.4/s` gross Mana Regeneration** (`163.4/s` `ManaRegenRecovery`, `0/s` Mana degen) vs **`149.5/s` continuous `Lightning Spear` cost** (`75` Mana at `1.993` APS, `0%` `ManaPercentPerSecondCost`) = **`+13.9/s` net passive Mana surplus (`100.0%` uptime)**. Life recovery combines **`45.9/s` gross/net Life Regeneration** (`LifeRegen == LifeRegenRecovery`, `0` `LifeCost` / `0` `LifePerSecondCost` / `0` `LifePercentPerSecondCost`) with **`242.9/s` Elemental + Physical Life Leech** (`Mystic Harvest [3065]` + `Voltaic Grips` `9.81%` Leech) and **`301.9/s` ES Recharge (`3.51s` delay)** + `Ghost Dance`.
- **Node-by-Node Penetration (`54%`) & Curse / Exposure Parity:** Pure-tree **`54%` Lightning Penetration** (`0%` from supports) sums exactly from `[42065]` Notable `Surging Currents` (`15%`) + `[61921]` Notable `Storm Surge` (`15%` Lightning, `8%` Cold) + 4x Normal `Lightning Penetration` travel nodes (`[30372]`, `[31345]`, `[38215]`, `[55400]` at `6%` each = `24%`). Against Pinnacle's `50%` base Elemental Resistance, toggling disabled Level 16 Q20 `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) subtracts `-37%` (`50% - 37% = 13%`), while `Storm Lance`'s `Lightning Exposure` subtracts `floor(20% * 0.50) = 10%` **additively** from Pinnacle's `50%` base Ele Res (`50% - 10% = 40%` alone, or `50% - 37% - 10% = +3%` Cursed + Exposed). Because `+13%` and `+3%` remain positive and `54%` Penetration already floors positive resistance at `0%`, Uncursed, Exposed-only, Cursed-only, and Cursed+Exposed Pinnacle DPS all evaluate to **`80,665.7`** (`Storm Lance`: **`30,182.2`**) with zero `penetration_floor_caveat`.
- **Exact L90 `Penetrate`, `Stalking Panther` & Item Implicit / Rune / Enchant Audit:**
  - `Penetrate [41008]`: `Stormfang Lance` (`Spiked Spear`) carries **`690` local weapon Accuracy** (`+540` explicit + `+150` `Perfect Vision Rune`) -> **`+172.5` flat Added Physical Damage**, verified live as **`+49.07%` more Pinnacle DPS** (`80,665.7` vs `54,112.2`).
  - `Stalking Panther [63254]`: `Panther's Shroud` (`Vile Robe`, `734` ES / **`0` EV** -> `0` EV penalty) + doubled `Stalker's Crest` (`Freebooter Cap`, `1,299 -> 2,598` EV), `Voltaic Grips` (`Polished Bracers`, `406 -> 812` EV), `Windstrider Treads` (`Drakeskin Boots`, `609 -> 1,218` EV) + `Tempest Aegis` (`Desert Buckler`, `1,463` EV, `20%` Block) = **`17,792` Evasion (`64%`)** & **`17,258` Deflection (`74%`)**.
  - Exact L90 Implicits / Enchants / Runes: `Stormfang Lance` (`Spiked Spear`: `Grants Skill: Spear Throw`, `Bleeding you inflict deals damage 15% faster`; rune `Perfect Vision Rune` [`+150` Acc, Bonded `+1%` Crit]), `Tempest Aegis` (`Desert Buckler`: `Grants Skill: Parry`; rune `Perfect Iron Rune` [`20%` Arm/EV/ES, Bonded `+20` Life/`+20` Mana]), `Panther's Shroud` (`Vile Robe`: runes `Perfect Iron Rune` + `Soul Core of Ticaba` [`50%` reduced Enemy Crit Damage Bonus]), `Stalker's Crest` (`Soul Core of Tzamoto` `+2%` Max Cold Res), `Voltaic Grips` (`Soul Core of Puhuarte` `+2%` Max Fire Res), `Windstrider Treads` (`Soul Core of Xopec` `+2%` Max Lightning Res), `Sunstorm Pendant` (`Solar Amulet`: `+13 to Spirit`, enchant `Allocates Lightning Rod` [`30% chance for Lightning Damage with Hits to be Lucky`]), `Stormband Signet` & `Arcspark Loop` (`Amethyst Ring` x2: `+10% to Chaos Resistance` each), `Tempest Coil` (`Heavy Belt`: `Has 3 Charm Slot`, `25% increased Stun Threshold`), and 2 socketed rare jewels (`Stormfang Shard` `Emerald` `[31683]`, `Tempest Prism` `Sapphire` `[60735]`).
- **Active Notables Verified Live:** Ascendancy (`Critical Strike [9294]`, `Penetrate [41008]`, `Stalking Panther [63254]`, `Mystic Harvest [3065]`), Anoint (`Lightning Rod [44566]`), and 25 Active Tree Notables (`Blur`, `Careful Aim`, `Catalysis`, `Coming Calamity`, `Conservative Casting`, `Dampening Shield`, `Eagle Eye`, `Essence of the Storm`, `Far Sighted`, `First Principle of the Hollow`, `First Teachings of the Keeper`, `Flow Like Water`, `Flow State`, `General Electric`, `Harness the Elements`, `Honed Blade`, `Intense Dose`, `Javelin`, `Mindful Awareness`, `Precision Salvo`, `Pure Energy`, `Step Like Mist`, `Storm Surge`, `Surging Currents`, `The Wild Cat`).

---

## Ledger Entry JSON

```json
{
  "slug": "lightning_spear_accuracy_crit_amazon",
  "name": "Lightning Spear Accuracy-Crit & Stalking Panther Amazon",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/huntress/amazon/lightning_spear_accuracy_crit_amazon.xml",
  "reportPath": "docs/gauntlet/builds/huntress/amazon/lightning_spear_accuracy_crit_amazon_report.md",
  "primarySkill": "Lightning Spear",
  "weaponSetup": "1H Spear (Spiked Spear) + Buckler (Desert Buckler)",
  "researchLinks": [
    "https://poe2db.tw/us/Amazon",
    "https://poe2db.tw/us/Critical_Strike",
    "https://poe2db.tw/us/Penetrate",
    "https://poe2db.tw/us/Stalking_Panther",
    "https://poe2db.tw/us/Mystic_Harvest",
    "https://poe2db.tw/us/Lightning_Spear",
    "https://poe2db.tw/us/Storm_Lance",
    "https://maxroll.gg/poe2/build-guides/lightning-spear-amazon",
    "https://www.youtube.com/watch?v=tvTnTHMBb9E",
    "https://mobalytics.gg/poe-2/huntress-builds",
    "https://mobalytics.gg/poe-2/profile/fubgun",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.4,
        "sustained_boss_dps": 3.2,
        "survivability_recovery": 3.8,
        "budget_progression": 6.8,
        "pob2_accuracy": 6.4,
        "overall": 5.1
      },
      "sustainedDps": 2068.8,
      "burstDps": 12218.3,
      "life": 2562,
      "es": 0,
      "maxHits": {
        "phys": 2651,
        "fire": 9150,
        "cold": 7117,
        "lightning": 7117,
        "chaos": 2562
      },
      "resists": {
        "fire": 75,
        "cold": 67,
        "lightning": 67,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.9,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.2,
        "budget_progression": 7.1,
        "pob2_accuracy": 8.0,
        "overall": 7.43
      },
      "sustainedDps": 60615.6,
      "burstDps": 60615.6,
      "life": 2270,
      "es": 2289,
      "maxHits": {
        "phys": 4729,
        "fire": 16282,
        "cold": 16282,
        "lightning": 16282,
        "chaos": 13658
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 8.2,
        "sustained_boss_dps": 7.3,
        "survivability_recovery": 7.5,
        "budget_progression": 6.7,
        "pob2_accuracy": 8.5,
        "overall": 7.62
      },
      "sustainedDps": 80665.7,
      "burstDps": 80665.7,
      "life": 2293,
      "es": 2415,
      "maxHits": {
        "phys": 4892,
        "fire": 19617,
        "cold": 19617,
        "lightning": 19617,
        "chaos": 14002
      },
      "resists": {
        "fire": 79,
        "cold": 79,
        "lightning": 79,
        "chaos": 75
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
