# Ice Shot & Freezing Salvo Penetrate Crit Bow Amazon (Huntress — Amazon)

## Overview

- **Class / Ascendancy:** Huntress — Amazon (`Critical Strike [9294]` -> `Penetrate [41008]` -> `Stalking Panther [63254]` -> `Predatory Instinct [55796]`)
- **Primary Skill & Loop:** 2H Bow + Quiver Cold Accuracy-Crit **`Ice Shot`** (Level 20 Q20 scaled to **Level 27** via `+4` All Projectile Skills `Fanatic Bow` and `+3` All Projectile Skills `Solar Amulet`; 6-link: `Cold Attunement`, `Elemental Armament II`, `Supercritical`, `Deliberation`, `Rapid Attacks II`) paired with **`Freezing Salvo`** (`includeInFullDPS="false"`, Level 27 5-link with `Cold Attunement`, `Concentrated Area`, `Elemental Armament II`, `Cold Exposure` — **`84,949.9`** Uncursed / **`106,469.4`** Open Weakness Pinnacle DPS secondary volley and Exposure applier), **`Wind Dancer`** (`Precision II`, `Clarity II` — natively `maintained` in `combat.lua`), **`Ghost Dance`** (`Prolonged Duration II`, `Vitality II`), **`Herald of Ice`** (`includeInFullDPS="false"`, `Magnified Area II`, `Cold Attunement`, `Cannibalism I` — pack-shattering Cold chain explosions and life-on-kill), disabled-by-default **`Freezing Mark`** (`enabled="false"`, `Prolonged Duration II`), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 16 Q20 [`reqInt = 116 <= 125`], `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed). PoB2's auto-created `MeleeBowPlayer` default-attack group is cached cleanly with `Maim` via PoB2's native `removed="true"` pattern for **0 `unsupported_default_attack` invariants** across all 7 loadouts.
- **Ascendancy & Dual-Vision `Penetrate` Bow Engine (`Critical Strike` + `Penetrate` + `Stalking Panther` + `Predatory Instinct`):** Exploiting a 2-socket **`Fanatic Bow`** (`Glacierfang Bow`: `+838` explicit Accuracy + `+300` from **`2x Perfect Vision Rune`** = **`1,138` local weapon Accuracy**, `10.73%` local Crit + Bonded `+2%` Attack Crit, `193–321` Phys + `28–64` innate Chaos), **`Penetrate [41008]`** adds **`+284.5` flat Added Physical Damage** (`25%` of local weapon Accuracy) — verified live as **`+66.17%` more total Pinnacle DPS** (`202,757.3` with `Penetrate` vs `122,016.8` without)! Combined with **`70%` increased bonuses gained from Equipped Quiver** (`Master Fletching [30341]` `20%` + `Wrapped Quiver [30132]` `20%` + four `6%` quiver travel nodes [`[1020]`, `[12498]`, `[54631]`, `[61356]`] + `Frostfletch Shard` `Emerald` `6%`) scaling `Frostpierce Quiver`'s `40%` Projectile Speed (converted to Bow Damage via `Feathered Fletching [60764]`), `+540` Accuracy, `63%` Attack Crit, `39%` Crit Multiplier, `16%` Attack Speed, and `20–30` Cold Damage, **`Critical Strike [9294]`** pushes **`10,785` Accuracy** (`121.0%` Uncapped Hit Chance) to **`40.14%` Crit x `4.72x` Crit Multiplier** (`Allocates Shatter Palm` `30%` Crit Damage Bonus) for **`202,757.3` honest Uncursed Pinnacle sustained DPS** (`253,821.5` with **`Predatory Instinct [55796]`** Open Weakness active; `conditionEnemyHasOpenWeakness` is kept **OFF** in XML so headline DPS stays strictly conservative).
- **Defensive Identity:** **`Stalking Panther [63254]`** pairs Pure Energy Shield **`Flowing Raiment`** (`Frostpanther Shroud`: `684` ES, **`0` item EV** -> zero `0.5x` Body halving penalty + `45%` Mana Regeneration Rate implicit) with doubled Pure Evasion Helmet (`1,299 -> 2,598`), Gloves (`406 -> 812`), and Boots (`609 -> 1,218`) to form a **`2,382` Life + `2,134` Energy Shield** hybrid frame with **`12,976` Evasion (`58%` Evade)**, **`8,305` Deflection Rating (`48%` Deflect Chance)**, **`77% / 77% / 77% / 75%`** overcapped Maximum Resistances (`+29 / +29 / +29 / +4%` overcap at `L90 Endgame` via `Soul Core of Puhuarte` / `Tzamoto` / `Xopec`), **`4,516` Physical / `17,369` Elemental / `13,796` Chaos** live Pinnacle Maximum Hits (`48%` Deflection excluded by PoB2), **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Dampening Shield`** ES-to-Stun/Ailment threshold, **`47.6/s` Life Regen + `18.2/s` Physical Life Leech + `266.8/s` ES Recharge (`3.51s` delay) + `Ghost Dance` + `Wind Dancer`**, **`Glacier Coil`** (`Heavy Belt`, `Has 3 Charm Slot` & `25% increased Stun Threshold` implicits) with `Thawing`, `Staunching`, and `Amethyst` Charms, heavy Chill/Freeze crowd control, and **`1.387x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/huntress/amazon/ice_shot_penetrate_crit_amazon.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Amazon Bow (`Ice Shot` / `Freezing Salvo` / `Herald of Ice` + `Penetrate` / `Critical Strike` / `Predatory Instinct`) community guides, showcases, PoE2DB mechanics verification, and ladder trends:

- [PoE2DB — Amazon Ascendancy](https://poe2db.tw/us/Amazon)
- [PoE2DB — Critical Strike](https://poe2db.tw/us/Critical_Strike)
- [PoE2DB — Penetrate](https://poe2db.tw/us/Penetrate)
- [PoE2DB — Stalking Panther](https://poe2db.tw/us/Stalking_Panther)
- [PoE2DB — Predatory Instinct](https://poe2db.tw/us/Predatory_Instinct)
- [PoE2DB — Ice Shot](https://poe2db.tw/us/Ice_Shot)
- [PoE2DB — Freezing Salvo](https://poe2db.tw/us/Freezing_Salvo)
- [PoE2DB — Herald of Ice](https://poe2db.tw/us/Herald_of_Ice)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Huntress Builds Hub](https://mobalytics.gg/poe-2/huntress-builds)
- [Mobalytics — Fubgun PoE2 Guides](https://mobalytics.gg/poe-2/profile/fubgun)
- [YouTube — Fubgun PoE2 Bow & Amazon Showcases](https://www.youtube.com/@Fubgun)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Why 2H Bow `Penetrate` + `2x Perfect Vision Rune` Creates a Genuinely Distinct Second Amazon Archetype:** Rather than cloning a second Spear + Buckler shell, PoE2 1.0 Amazon scales Bows uniquely well because 2H Bows carry **2 legal Artificer rune sockets** (allowing **`2x Perfect Vision Rune`** for `+300` local Accuracy + Bonded `+2%` Attack Crit) AND higher local Accuracy prefix tiers (`+838` explicit -> `1,138` total local Accuracy -> **`+284.5` flat Added Physical Damage** from `Penetrate [41008]`, worth **`+66.17%` more Pinnacle DPS**!), multiplied again by **`70%` Quiver Effect** (`Master Fletching` + `Wrapped Quiver` + 4 travel nodes + `Emerald`) and `Feathered Fletching` Projectile-Speed-to-Bow-Damage conversion.
2. **Keeping `Predatory Instinct [55796]` Open Weakness Strictly OFF in Headline DPS:** While `Predatory Instinct` is a signature bossing notable for Cold Bow Amazon (`25% more damage against enemies with an Open Weakness`), its `Reveal Weaknesses` positioning/window uptime is unparsed in PoB2 `v0.26.0`. We keep `conditionEnemyHasOpenWeakness` **OFF** in the saved XML so the **`202,757.3`** Pinnacle headline stands unconditionally without padding, and report Open Weakness Pinnacle DPS (**`253,821.5`** on `Ice Shot` / **`106,469.4`** on `Freezing Salvo`) separately.
3. **`Stalking Panther` + `Flowing Raiment` Solving Both Evasion & Fast-APS Mana Sustain:** `Ice Shot` firing at **`2.561` APS** (`61` Mana/shot = `156.2/s` Mana cost) starved naive V1 (`17.8/s` vs `103.5/s` = `17.2%` uptime, collapsing sustained DPS from `16.8k` to `2.9k`). Switching Body Armour to Pure ES **`Flowing Raiment`** (`Frostpanther Shroud`: `684` ES, **`0` item EV** -> zero `Stalking Panther` Body penalty, **`45% increased Mana Regeneration Rate`** implicit!) alongside `Conservative Casting`, `Flow State`, `Step Like Mist`, `Clarity II` on `Wind Dancer`, and dual `68%` Mana Regen `Amethyst Rings` produces **`178.9/s` passive Mana Regeneration** vs **`156.2/s` continuous `Ice Shot` cost** = **`+22.7/s` net surplus (`100.0%` unconditional sustain)** while boosting Evasion to **`12,976` (`58%`)** and Deflection to **`8,305` (`48%`)**.
4. **Replacing High-Int `Frost Bomb` with Pure-Dex `Freezing Mark` + `Cold Exposure` on `Freezing Salvo`:** Testing `Frost Bomb` hit a `157` Int requirement wall on an Amazon tree (`125` Int). Replacing it with pure-Dex disabled **`Freezing Mark`** plus **`Cold Exposure`** socketed directly on our 5-link **`Freezing Salvo`** (`84,949.9` Uncursed / `106,469.4` Open Weakness Pin DPS) keeps every gem cleanly below `125` Int (including disabled Level 16 `Elemental Weakness`, `reqInt = 116 <= 125`) with **0 attribute warnings** across all 7 loadouts.
5. **Pure-Tree `54%` Cold Penetration & Honest Range-Accuracy (`Far Sighted`):** Routing `Piercing Ice [9421]` (`15%`) + `Storm Swell [336]` (`15%`) + four `6%` `Cold Penetration` travel nodes delivers **`54%` Cold Penetration** purely from the passive tree (`0%` from supports, `0` `penetration_floor_caveat`), freeing `Ice Shot`'s 6-link for `Supercritical` (`4.72x` Crit Multiplier). Allocating **`Far Sighted [35477]`** (`30% reduced penalty to Accuracy Rating at range`) holds `100.0%` Hit Chance out to `dist=100` with only **`-5.67%`** max-range DPS drop (`202,757.3 -> 191,269.6`).

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Three of four allocated Amazon Ascendancy notables (`Critical Strike`, `Penetrate`, `Stalking Panther`), all 26 active passive-tree notables, `Ice Shot`, `Freezing Salvo`, `Wind Dancer`, `Ghost Dance`, `Herald of Ice`, and all supports parse 100% cleanly (`0` `empty_base_flags`, `0` `unmapped_skill_stat`, `0` `penetration_floor_caveat`), leaving **2 `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unparsed_passive` | `Predatory Instinct` (`55796`) | `Reveal Weaknesses against Rare and Unique enemies` is unparsed in PoB2 `v0.26.0`, while `25% more damage against enemies with an Open Weakness` parses natively under `conditionEnemyHasOpenWeakness`. Kept **OFF** in the saved XML (`202,757.3` conservative headline) and disclosed separately (**`253,821.5`** Open Weakness ON). |
| `defence_or_companion_caveat` | `Deflection` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`8,305` rating = `48%` Deflect Chance) from Maximum Hit Taken below `100%`. Live-game hit mitigation against deflected hits exceeds our conservative `4,516` Phys / `17,369` Ele / `13,796` Chaos Max Hit numbers. |

*(Note: `Freezing Salvo` secondary boss bursts [`84,949.9` Uncursed / `106,469.4` Open Weakness Pin DPS], `Herald of Ice` pack shatters, `Freezing Mark` debuff windows, and Chill/Freeze enemy action-speed mitigation are conservatively excluded from headline `FullDPS` / `combat_report`.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed, non-Open-Weakness `combat_report(enemy="pinnacle")` (with Standard Boss, Open Weakness, `enemyDistance`, and secondary `Freezing Salvo` DPS separated cleanly). Zero fake config toggles, zero inflated `windDancerStacks`, zero unchecked Open Weakness / Freeze / Mark checkboxes, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Ice Shot`, Uncursed)** *(Std Boss)* | `2,888.5` *(2,965.7)* | `137,319.8` *(137,576.4)* | **`202,757.3`** *(204,992.6)* | **+6,919.5%** |
| **Pinnacle Open Weakness DPS (`Predatory Instinct` ON)** | — | — | **`253,821.5`** *(+25.2% vs Uncursed headline)* | Kept OFF in XML |
| **Pinnacle Burst DPS (`Ice Shot`)** *(Cursed+Exp)* | `16,790.1` *(—)* | `137,319.8` *(137,319.8)* | **`202,757.3`** *(202,757.3 — `54%` Pen floors `50%->+3%` at `0%`)* | **+1,107.6%** |
| **Secondary Skill (`Freezing Salvo`, `includeInFullDPS=false`)** | Unlinked starter | Linked 5L (`Cold Exposure`) | **`84,949.9` Pin DPS** (**`106,469.4`** Open Weakness) | Dedicated boss salvo |
| **Sustained Uptime (Passive Mana)** | `17.2%` (`17.8/s` vs `103.5/s`) | `100.0%` (`191.8/s` vs `139.6/s`, `+52.2/s`) | **`100.0%`** (`178.9/s` vs `156.2/s`, **`+22.7/s` net**, `0/s` degen) | **+82.8 pp** |
| **Attack Speed / Crit / AvgDmg / Acc** | `2.35/s` / `11.85%` x `2.30` / `7,140.1` | `2.49/s` / `33.12%` x `4.30` / `55,102.0` | **`2.561/s` / `40.14%` x `4.72` / `79,167.1` / `10,785` Acc (`121%`)** | **+1,009% AvgDmg + Crit** |
| **Life / Energy Shield / Mana** | `2,489 / 0 / 445` | `2,343 / 2,015 / 1,161` | **`2,382 / 2,134 / 1,174`** (`47.6/s` Regen + `18.2/s` Leech) | **+2,134 ES + Recovery** |
| **Evasion / Deflection / Block / MS** | `4,165 (31%)` / `708 (6%)` / `0%` / `1.30x` | `10,661 (53%)` / `6,610 (41%)` / `0%` / `1.34x` | **`12,976 (58%)` / `8,305 (48%)` / `0%` / `1.387x`** | **+212% EV / +42 pp Defl** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `2,561 / 4,080 / 6,914 / 6,914 / 2,489` | `4,358 / 15,564 / 15,564 / 15,564 / 13,402` | **`4,516 / 17,369 / 17,369 / 17,369 / 13,796`** | **+76% Phys / +151–454% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `42 / 67 / 67 / 0%` | `75 / 75 / 75 / 75%` (`+13/+13/+13/+8%`) | **`77 / 77 / 77 / 75%`** (`+29/+29/+29/+4%` OC) | **+35/+10/+10/+75%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 113 (53)` | `142 / 222 (80)` | **`173 / 224 (51)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `1` / `2` | `0` / `1` / `2` | **`0` / `0` / `2`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Bow+Quiver |

### What Changed Between Iterations

- **V1 -> V2:** Replaced pure-EV Body Armour with Pure ES `Flowing Raiment` (`0` item EV -> zero `Stalking Panther` Body penalty, `45%` Mana Regeneration Rate implicit); rebuilt `Ice Shot` 6L (`Cold Attunement`, `Elemental Armament II`, `Supercritical`, `Deliberation`, `Rapid Attacks II`) + `Freezing Salvo` 5L (`Concentrated Area`, `Cold Exposure`) + `Wind Dancer` (`Precision II`, `Clarity II`) + `Ghost Dance` + `Herald of Ice` (`Magnified Area II`, `Cold Attunement`) + disabled `Freezing Mark` & Level 16 `Elemental Weakness`; routed **`54%` pure-tree Cold Penetration** (`Piercing Ice`, `Storm Swell`, 4x `6%` travel nodes), `Master Fletching` + `Wrapped Quiver` + `Feathered Fletching`, `Far Sighted`, `Conservative Casting`, and `Allocates Shatter Palm`; upgraded to ilvl 76 mid-trade `Fanatic Bow` (`2x Greater Vision Rune`) + `Visceral Quiver` + `Emerald` jewel — surging Pinnacle sustained DPS from `2.9k` (`17.2%` uptime) to `137.3k` (`100.0%` uptime) with capped `75/75/75/75%` resists and `4,358 / 15,564 / 13,402` Max Hits.
- **V2 -> V3:** Cached `MeleeBowPlayer` default attack cleanly with `Maim` via PoB2's `removed="true"` pattern (eliminating the `unsupported_default_attack` invariant); upgraded every slot to native `Crafted: true` ilvl 82 endgame rares: `Glacierfang Bow` (`Fanatic Bow`, `257%` Phys, `+838` explicit Acc + `2x Perfect Vision Rune` = `1,138` local Acc, `+4` Proj, `19%` AS, `65%` Crit -> `10.73%`), `Frostpierce Quiver` (`Visceral Quiver`, `25%` Crit implicit, `40%` Proj Speed, `+540` Acc, `38%` Crit, `39%` Crit Multi, `16%` AS, `20–30` Cold), `Frostpanther Shroud` (`Flowing Raiment`, `684` ES, `45%` Mana Regen implicit, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Froststalker Hood` (`Freebooter Cap`, `Soul Core of Tzamoto`), `Rimegrip Bracers` (`Polished Bracers`, `Soul Core of Puhuarte`), `Glacierstep Boots` (`Drakeskin Boots`, `35%` MS, `Soul Core of Xopec`), `Winterheart Pendant` (`Solar Amulet`, `+3` Proj, `+50` Spirit, `Allocates Shatter Palm`), dual `Amethyst Rings`, `Glacier Coil` (`Heavy Belt`, `3` Charm Slots), and 1 socketed rare jewel (`Frostfletch Shard` `Emerald` `[31683]` with `6%` Quiver Effect) — reaching **`202,757.3`** Uncursed Pinnacle sustained DPS (**`253,821.5`** Open Weakness), **`77/77/77/75%`** Max Res, **`12,976` EV (`58%`) / `8,305` Defl (`48%`)**, and **`4,516` Phys / `17,369` Ele / `13,796` Chaos** Max Hits with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.1 | **7.3** | Smooth 0-warning, 0-invariant monotone curve (`L1 Lightning Arrow` -> `L25 Ice Shot + Freezing Salvo + Wind Dancer` -> `L45 Critical Strike + Penetrate + Herald of Ice + Ghost Dance` -> `L65 Stalking Panther + 100% sustain` -> `L75+ capped 75/75/75/75% res`) with legal belt-matched Charms (`0/0 -> 1/2 -> 2/2 -> 3/3`); docked `-0.2` vs Build 1 for transitional Act 4 (`63/63/63/20%`) and L65 (`71%` Chaos) resists prior to L75. |
| `map_clear_qol` | 5.5 | 8.0 | **8.3** | Fast `2.561` APS `Ice Shot` cold cones triggering `Herald of Ice` (`Magnified Area II`) shatter chains at `1.387x` movement speed with built-in Freeze/Chill safety and `Far Sighted` keeping `100.0%` Hit Chance (`-5.67%` max-range DPS drop at `dist=100`); firmly placed inside the `8.0–8.5` ranged-clear band. |
| `sustained_boss_dps` | 3.5 | 7.6 | **8.0** | **`202,757.3`** honest Uncursed Pinnacle sustained DPS (`204,992.6` Std Boss) at verified `100.0%` passive Mana sustain (`178.9/s` regen vs `156.2/s` cost, `+22.7/s` surplus), scaling to **`253,821.5`** under `Predatory Instinct` Open Weakness, backed by **`84,949.9`** Uncursed / **`106,469.4`** Open Weakness `Freezing Salvo` secondary burst; squarely aligned at `8.0` alongside Batch 3/4 `249k–257k` builds (`8.1`). |
| `survivability_recovery` | 3.5 | 6.9 | **7.1** | `2,382` Life + `2,134` ES delivering `4,516` Phys / `17,369` Ele / `13,796` Chaos Pinnacle Max Hits with overcapped **`77/77/77/75%`** Max Ele Res, `12,976` EV (`58%`), `8,305` Deflection (`48%`, excluded from MaxHits), `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `Dampening Shield`, `Ghost Dance`, `Wind Dancer`, 3 Charms, and Chill/Freeze crowd control; grounded inside `6.5–7.4` due to `0%` Block, `4,516` Phys Max Hit, and modest `18.2/s` Phys Life Leech without `Mystic Harvest`. |
| `budget_progression` | 6.8 | 7.1 | **6.7** | Single weapon set (`Fanatic Bow` + `Visceral Quiver`), zero chase uniques or Lineage supports, only 1 jewel socket (`Frostfletch Shard` `Emerald`), and a strong `137.3k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`+4` Proj Bow, 6-affix `Visceral Quiver`, `+3` Proj `Solar Amulet`, `2x Perfect Vision Rune`, 4 Soul Cores, `~35–50 Div`). |
| `pob2_accuracy` | 6.1 | 7.6 | **8.0** | `0` warnings and `0` `auditInvariants` across all 7 loadouts, 26/26 tree notables cleanly parsed (`0` `empty_base_flags`, `0` `unmapped_skill_stat`, `0` `penetration_floor_caveat`), 100% legal native `Crafted: true` gear & jewel (`0` non-charm `mod.extra`), docked `-1.0` from `9.0` (`-0.5` each) for `2` active `engineGaps` (`unparsed_passive: Predatory Instinct` and `defence_or_companion_caveat: Deflection`). |
| **`overall` (mean)** | **5.07** | **7.38** | **7.57** | **High-DPS, 70%-quiver-effect, dual-Vision `Penetrate` Cold Crit Bow Amazon.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.4 / 0.2 | 5.4 / 0.8 | `42 / 0 / 48` | 0 / 0 / 0 / 0 | 42 / 42 / 42 / 42 / 42 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 152.1 / 105.0 | 283.8 / 195.9 | `562 / 0 / 218` | 47 / 39 / 53 / 0 | 562 / 1,060 / 921 / 1,196 / 562 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 3,432.5 / 2,502.8 | 6,326.3 / 4,612.8 | `1,154 / 47 / 366` | 63 / 63 / 63 / 20 | 1,201 / 3,246 / 3,246 / 3,246 / 1,472 | 110 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 63,276.6 / 61,365.4 | 63,276.6 / 61,365.4 | `2,042 / 1,238 / 987` | 75 / 75 / 75 / 71 | 3,280 / 13,120 / 13,120 / 13,120 / 9,176 | 145 / 218 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 99,617.8 / 97,222.1 | 99,617.8 / 97,222.1 | `2,168 / 1,655 / 1,098` | 75 / 75 / 75 / 75 | 3,823 / 15,292 / 15,292 / 15,292 / 11,982 | 143 / 218 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 151,086.4 / 149,275.3 | 151,086.4 / 149,275.3 | `2,239 / 1,725 / 1,129` | 75 / 75 / 75 / 75 | 3,964 / 15,856 / 15,856 / 15,856 / 12,406 | 142 / 223 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 204,992.6 / **202,757.3** | 204,992.6 / **202,757.3** | **`2,382 / 2,134 / 1,174`** | **77 / 77 / 77 / 75** | **4,516 / 17,369 / 17,369 / 17,369 / 13,796** | **173 / 224** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Amazon `enemyDistance` Accuracy & Crit Sensitivity (`L90 Endgame`, Pinnacle)

Measured live with `Far Sighted [35477]` (`30% reduced penalty to Accuracy Rating at range`) across `enemyDistance = 0..100` (Uncursed, Open Weakness OFF):

| `enemyDistance` | Hit Chance | Uncapped Hit Chance | Effective Crit Chance | Pinnacle Sustained DPS | Delta vs Point-Blank |
|---:|---:|---:|---:|---:|---:|
| `0` – `20` | `100.0%` | `121.0%` | `40.14%` | **`202,757.3`** | `0.00%` |
| `40` | `100.0%` | `120.0%` | `39.51%` | `200,837.6` | `-0.95%` |
| `60` | `100.0%` | `119.0%` | `38.89%` | `198,948.4` | `-1.88%` |
| `80` | `100.0%` | `117.0%` | `37.63%` | `195,109.0` | `-3.77%` |
| `100` (Max Range) | `100.0%` | `115.0%` | `36.37%` | **`191,269.6`** | **`-5.67%`** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 27 / 25`, `Dex 217 / 163`, `Int 125 / 121`; Spirit `173 / 224` (`51` unreserved). All item & gem requirements met cleanly across all 7 loadouts (including Level 16 disabled `Elemental Weakness`, `reqInt = 116 <= 125`).
- **Sustain (`Life` / `Mana` / `ES`):** `1,174` Max Mana; **`178.9/s` gross Mana Regeneration** (`178.9/s` `ManaRegenRecovery`, `0/s` Mana degen) vs **`156.2/s` continuous `Ice Shot` cost** (`61` Mana at `2.561` APS, `0%` `ManaPercentPerSecondCost`) = **`+22.7/s` net passive Mana surplus (`100.0%` uptime)**. Life recovery combines **`47.6/s` gross/net Life Regeneration** (`LifeRegen == LifeRegenRecovery`, `0` `LifeCost` / `0` `LifePerSecondCost` / `0` `LifePercentPerSecondCost`) with **`18.2/s` Physical Attack Life Leech** (`Rimegrip Bracers` `9.81%` Phys Leech off `Ice Shot`'s unconverted `20%` Phys portion; `IceShotPlayer` converts `80%` Phys to Cold) and **`266.8/s` ES Recharge (`3.51s` delay)** + `Ghost Dance`.
- **Node-by-Node Penetration (`54%`) & Curse / Exposure / Open Weakness Parity:** Pure-tree **`54%` Cold Penetration** (`0%` from supports) sums exactly from `[9421]` Notable `Piercing Ice` (`15%`) + `[336]` Notable `Storm Swell` (`15%` Cold, `8%` Lightning) + 4x Normal `Cold Penetration` travel nodes (`[4806]`, `[28086]`, `[54557]`, `[57088]` at `6%` each = `24%`). Against Pinnacle's `50%` base Elemental Resistance, toggling disabled Level 16 Q20 `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) subtracts `-37%` (`50% - 37% = 13%`), while `Freezing Salvo`'s `Cold Exposure` subtracts `floor(20% * 0.50) = 10%` **additively** from Pinnacle's `50%` base Ele Res (`50% - 10% = 40%` alone, or `50% - 37% - 10% = +3%` Cursed + Exposed). Because `+13%` and `+3%` remain positive and `54%` Penetration already floors positive resistance at `0%`, Uncursed, Exposed-only, Cursed-only, and Cursed+Exposed Pinnacle DPS all evaluate to **`202,757.3`** (`Freezing Salvo`: **`84,949.9`**) with Open Weakness OFF, and **`253,821.5`** (`Freezing Salvo`: **`106,469.4`**) with `Predatory Instinct` Open Weakness ON (`0` `penetration_floor_caveat`).
- **Exact L90 `Penetrate`, `Stalking Panther`, `QuiverEffect` (`70%`) & Item Implicit / Rune / Enchant Audit:**
  - `Penetrate [41008]`: `Glacierfang Bow` (`Fanatic Bow`) carries **`1,138` local weapon Accuracy** (`+838` explicit + `+300` from `2x Perfect Vision Rune`) -> **`+284.5` flat Added Physical Damage**, verified live as **`+66.17%` more Pinnacle DPS** (`202,757.3` vs `122,016.8`).
  - `EffectOfBonusesFromQuiver` (**`70%`**): `Master Fletching [30341]` (`20%`) + `Wrapped Quiver [30132]` (`20%`) + 4x Quiver travel nodes (`[1020]`, `[12498]`, `[54631]`, `[61356]` at `6%` each = `24%`) + `Frostfletch Shard` (`Emerald` `[31683]`, `6%`) = **`70%`**.
  - `Stalking Panther [63254]`: `Frostpanther Shroud` (`Flowing Raiment`, `684` ES / **`0` EV** -> `0` EV penalty) + doubled `Froststalker Hood` (`Freebooter Cap`, `1,299 -> 2,598` EV), `Rimegrip Bracers` (`Polished Bracers`, `406 -> 812` EV), `Glacierstep Boots` (`Drakeskin Boots`, `609 -> 1,218` EV) = **`12,976` Evasion (`58%`)** & **`8,305` Deflection (`48%`)**.
  - Exact L90 Implicits / Enchants / Runes: `Glacierfang Bow` (`Fanatic Bow`, innate `28–64` Chaos base damage; runes `2x Perfect Vision Rune` [`+300` Acc, Bonded `+2%` Attack Crit]), `Frostpierce Quiver` (`Visceral Quiver`: `25% increased Critical Hit Chance for Attacks`), `Frostpanther Shroud` (`Flowing Raiment`: `45% increased Mana Regeneration Rate`; runes `Perfect Iron Rune` + `Soul Core of Ticaba` [`50%` reduced Enemy Crit Damage Bonus]), `Froststalker Hood` (`Soul Core of Tzamoto` `+2%` Max Cold Res), `Rimegrip Bracers` (`Soul Core of Puhuarte` `+2%` Max Fire Res), `Glacierstep Boots` (`Soul Core of Xopec` `+2%` Max Lightning Res), `Winterheart Pendant` (`Solar Amulet`: `+13 to Spirit`, enchant `Allocates Shatter Palm` [`30% increased Critical Damage Bonus`, `30% increased Stun Buildup`]), `Frostband Signet` & `Rimecircle Band` (`Amethyst Ring` x2: `+10% to Chaos Resistance` each), `Glacier Coil` (`Heavy Belt`: `Has 3 Charm Slot`, `25% increased Stun Threshold`), and 1 socketed rare jewel (`Frostfletch Shard` `Emerald` `[31683]`).
- **Active Notables Verified Live:** Ascendancy (`Critical Strike [9294]`, `Penetrate [41008]`, `Stalking Panther [63254]`, `Predatory Instinct [55796]`), Anoint (`Shatter Palm [41811]`), and 26 Active Tree Notables (`Blur`, `Bond of the Owl`, `Careful Aim`, `Coming Calamity`, `Conservative Casting`, `Dampening Shield`, `Eagle Eye`, `Enhanced Reflexes`, `Essence of the Mountain`, `Far Sighted`, `Feathered Fletching`, `First Principle of the Hollow`, `First Teachings of the Keeper`, `Flow Like Water`, `Flow State`, `Harness the Elements`, `Honed Blade`, `Master Fletching`, `Mindful Awareness`, `Piercing Ice`, `Precision Salvo`, `Proficiency`, `Pure Energy`, `Step Like Mist`, `Storm Swell`, `Wrapped Quiver`).

---

## Ledger Entry JSON

```json
{
  "slug": "ice_shot_penetrate_crit_amazon",
  "name": "Ice Shot & Freezing Salvo Penetrate Crit Bow Amazon",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/huntress/amazon/ice_shot_penetrate_crit_amazon.xml",
  "reportPath": "docs/gauntlet/builds/huntress/amazon/ice_shot_penetrate_crit_amazon_report.md",
  "primarySkill": "Ice Shot",
  "weaponSetup": "2H Bow (Fanatic Bow) + Quiver (Visceral Quiver)",
  "researchLinks": [
    "https://poe2db.tw/us/Amazon",
    "https://poe2db.tw/us/Critical_Strike",
    "https://poe2db.tw/us/Penetrate",
    "https://poe2db.tw/us/Stalking_Panther",
    "https://poe2db.tw/us/Predatory_Instinct",
    "https://poe2db.tw/us/Ice_Shot",
    "https://poe2db.tw/us/Freezing_Salvo",
    "https://poe2db.tw/us/Herald_of_Ice",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/huntress-builds",
    "https://mobalytics.gg/poe-2/profile/fubgun",
    "https://www.youtube.com/@Fubgun",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unparsed_passive: Predatory Instinct",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.5,
        "sustained_boss_dps": 3.5,
        "survivability_recovery": 3.5,
        "budget_progression": 6.8,
        "pob2_accuracy": 6.1,
        "overall": 5.07
      },
      "sustainedDps": 2888.5,
      "burstDps": 16790.1,
      "life": 2489,
      "es": 0,
      "maxHits": {
        "phys": 2561,
        "fire": 4080,
        "cold": 6914,
        "lightning": 6914,
        "chaos": 2489
      },
      "resists": {
        "fire": 42,
        "cold": 67,
        "lightning": 67,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.1,
        "map_clear_qol": 8.0,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 6.9,
        "budget_progression": 7.1,
        "pob2_accuracy": 7.6,
        "overall": 7.38
      },
      "sustainedDps": 137319.8,
      "burstDps": 137319.8,
      "life": 2343,
      "es": 2015,
      "maxHits": {
        "phys": 4358,
        "fire": 15564,
        "cold": 15564,
        "lightning": 15564,
        "chaos": 13402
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
        "leveling_curve": 7.3,
        "map_clear_qol": 8.3,
        "sustained_boss_dps": 8.0,
        "survivability_recovery": 7.1,
        "budget_progression": 6.7,
        "pob2_accuracy": 8.0,
        "overall": 7.57
      },
      "sustainedDps": 202757.3,
      "burstDps": 202757.3,
      "life": 2382,
      "es": 2134,
      "maxHits": {
        "phys": 4516,
        "fire": 17369,
        "cold": 17369,
        "lightning": 17369,
        "chaos": 13796
      },
      "resists": {
        "fire": 77,
        "cold": 77,
        "lightning": 77,
        "chaos": 75
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
