# Ice Strike Sunder & Grace Quarterstaff Crit Invoker (Monk — Invoker)

## Overview

- **Class / Ascendancy:** Monk — Invoker (`Lead me through Grace... [8143]` -> `...and Protect me from Harm [65173]` -> `Sunder my Enemies... [63713]` -> `I am the Blizzard... [23587]`)
- **Primary Skill & Loop:** 2H Quarterstaff Cold Crit Melee **`Ice Strike`** (Level 20 Q20 scaled to **Level 30** via `+5` All Melee Skills `Sinister Quarterstaff`, `+3` All Melee Skills `Azure Amulet`, and `+2` All Melee Skills `Secured Wraps`; 6-link: `Concentrated Area`, `Cold Attunement`, `Elemental Armament II`, `Close Combat II`, `Rapid Attacks II`) paired with **`Wind Dancer`** (`Precision II`, `Clarity II`, `Vitality II` — natively `maintained` in `combat_options.lua`, `Gale Force` retaliation `12,524.7` DPS), **`Ghost Dance`** (Level 20 Q20 — ES recovery on hit), **`Herald of Ice`** (`includeInFullDPS="false"`, `Magnified Area II`, `Cold Attunement`, `Cannibalism I` — pack-shatter clear and life-on-kill), **`Herald of Thunder`** (`includeInFullDPS="false"`, `Lightning Attunement`, `Elemental Armament II` — `5,773.4` AvgDmg lightning bolts on shocked kills), **`Tempest Bell`** (`includeInFullDPS="false"`, Level 30 Q0 4-link: `Close Combat II`, `Elemental Armament II`, `Concentrated Area` — **`15,999.9`** boss burst DPS [`8,447.9` AvgDmg at `1.894/s`] plus shockwave pulses when struck), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 14 Q20 [`reqInt <= 115 <= 131`], `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed). PoB2's auto-created Quarterstaff default-attack group (`Quarterstaff Strike`) is cached cleanly with `Rapid Attacks I` via PoB2's native `removed="true"` pattern for **0 `unsupported_default_attack` invariants** across all 7 loadouts.
- **Ascendancy & Dual-Scaling Engine (`Lead me through Grace...` + `...and Protect me from Harm` + `Sunder my Enemies...` + `I am the Blizzard...`):** All 4 allocated Invoker ascendancy notables parse **100% natively in PoB2 `v0.26.0` (`0` unparsed passives, `0` active `engineGaps` on `L25..L90`)**. **`Lead me through Grace... [8143]`** disables flat Spirit prefixes on gear (`CannotGainSpiritFromEquipment`) and grants `+1` Spirit per `8` Item ES and `+1` Spirit per `20` Item EV on the equipped Body Armour: **`Graceweave Garb`** (`Assassin Garb`, `1,603` local EV / `488` local ES with `Perfect Iron Rune`) alone yields **`241` total Spirit** (`210` reserved, **`31` unreserved**) without wasting a single Spirit affix on Body Armour or Amulet. **`...and Protect me from Harm [65173]`** converts Evasion Rating into **`42%` Physical Damage Reduction** alongside **`43%` Evade Chance** (`6,948` EV) without needing any Armour gear. **`Sunder my Enemies... [63713]`** ignores non-negative enemy Elemental Resistances on Critical Hits (`44.62%` Crit Chance x `4.68` Crit Multiplier via `21.45%` base-crit `Sinister Quarterstaff` + `Allocates Greatsword`), eliminating wasted Elemental Penetration passives and supports. **`I am the Blizzard... [23587]`** adds `10%` of Damage as Extra Cold Damage and creates Chilled Ground on Freeze.
- **Defensive Identity:** **`2,082` Life + `4,634` Energy Shield (`6,716` combined pool)**, **`78% / 78% / 78% / 76%`** overcapped Maximum Resistances (`+52 / +7 / +7 / +42%` overcap at `L90 Endgame` via `Biostatic Ring`'s `+1%` All Max Res + `Soul Core of Tzamoto` / `Puhuarte` / `Xopec`), **`7,533` Physical / `27,588` Elemental / `19,084` Chaos** live Pinnacle Maximum Hits, **`42%` Physical Damage Reduction** (`...and Protect me from Harm`), **`6,948` Evasion (`43%` Evade)**, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Ghost Dance` + `Wind Dancer`**, **`77.3/s` passive Life Regeneration** (`Graceweave Garb` + `Vitality II`) + `Cannibalism I` + **`579.3/s` ES Recharge** (`4.0s` delay), `Heavy Belt` (`Has 2 Charm Slot`, `25% increased Stun Threshold`) with `Thawing` and `Staunching` Charms, and **`1.348x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/monk/invoker/ice_strike_sunder_grace_invoker.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** across all 59 crafted items [`validate_item` valid = `59/59`, `4/4` `{enchant}Allocates` amulets, `0` `{crafted}Allocates`], **0 PoB2 warnings**, **0 `auditInvariants`**, **0 `charm_slot_overflow`**, and **0 `engineGaps`** on `L25..L90`).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Monk Invoker `Ice Strike`, `Lead me through Grace...`, `...and Protect me from Harm`, `Sunder my Enemies...`, and `Tempest Bell` community guides, gameplay showcases, PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Invoker Ascendancy](https://poe2db.tw/us/Invoker)
- [PoE2DB — Lead me through Grace...](https://poe2db.tw/us/Lead_me_through_Grace...)
- [PoE2DB — ...and Protect me from Harm](https://poe2db.tw/us/...and_Protect_me_from_Harm)
- [PoE2DB — Sunder my Enemies...](https://poe2db.tw/us/Sunder_my_Enemies...)
- [PoE2DB — I am the Blizzard...](https://poe2db.tw/us/I_am_the_Blizzard...)
- [PoE2DB — Ice Strike](https://poe2db.tw/us/Ice_Strike)
- [PoE2DB — Tempest Bell](https://poe2db.tw/us/Tempest_Bell)
- [PoE2DB — Sinister Quarterstaff](https://poe2db.tw/us/Sinister_Quarterstaff)
- [Maxroll — PoE2 Monk Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Monk Builds Hub](https://mobalytics.gg/poe-2/monk-builds)
- [poe.ninja — PoE2 Invoker Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Invoker Ice Strike Quarterstaff Crit Guide Search](https://www.youtube.com/results?search_query=poe2+invoker+ice+strike+quarterstaff+build+guide)

### Gameplay-Driven Reconsiderations

1. **Avoiding All 7 `mod.extra` Quarterstaves & Selecting `Sinister Quarterstaff`:** PoB2 `v0.26.0` leaves unparsed `mod.extra` implicit lines on 7 Quarterstaff bases (`Crescent`, `Slicing`, `Smooth`, `Graceful`, `Lunar`, `Razor`, `Dreaming`). Progressing cleanly through `Wrapped` -> `Gothic` -> `Reaching` -> `Bladed` -> **`Sinister Quarterstaff`** (`13.0%` native base crit, scaling to **`21.45%` local crit** with a `65%` local crit suffix, `988.5` pDPS, `1.66` APS) gives zero `mod.extra` errors and powers `Sunder my Enemies...` crit uptime cleanly.
2. **Respecting `Lead me through Grace...`'s `CannotGainSpiritFromEquipment` Flag:** Live PoB2 testing confirmed that `Lead me through Grace... [8143]` zeroes flat Spirit prefixes and implicits (e.g., `Solar Amulet` or Body Armour flat Spirit). Instead of wasting prefixes, we scale triple-EV/ES prefixes + `Perfect Iron Rune` on **`Assassin Garb`** (`1,603` EV / `488` ES), yielding **`241` total Spirit** (`210` reserved across `Wind Dancer` + `Ghost Dance` + `Herald of Ice` + `Herald of Thunder`, **`31` unreserved**) while simultaneously feeding `Spectral Ward` ES and `...and Protect me from Harm` (`42%` PDR).
3. **Zero Redundant Penetration & Respecting `Farrul's Rune of the Hunt`'s `limit = 1`:** Because `Sunder my Enemies... [63713]` ignores non-negative enemy Elemental Resistances on Critical Hits, we skip redundant Cold Penetration passives/supports and invest directly into base Crit Chance (`Sinister Quarterstaff` + Helmet/Gloves/Amulet crit suffixes), additive Crit Damage Bonus (**`Allocates Greatsword`** `+30%` Crit Damage Bonus + `+0.3m` Strike Range — tested ahead of `Relinquish Your Life`), and `Farrul's Rune of the Hunt` (`limit = 1` strictly respected) paired with `Soul Core of Citaqualotl` (unlimited).
4. **Solving High-APS Level 30 `Ice Strike` Mana Sustain (`311.4/s`) Passively:** At Level 30 and `5.368` APS, `Ice Strike` consumes `58` Mana per strike (`311.4/s`). Naive V1 stalled at `96.0/s` regen vs `113.6/s` cost (`84.5%` uptime). Routing Monk/Witch Mana efficiency & recovery (`Conservative Casting`, `Efficient Casting`, `Open Mind`, `Mana Blessing`, `Arcane Blossom` `15%` Mana Recovery Rate, `Deep Trance`) alongside `Clarity II`, `Azure Amulet`, `1,407` Max Mana, and `69%` Mana Regen on Amulet + both Rings delivers **`325.9/s` gross/net passive Mana Regen (`+14.5/s` surplus, `100.0%` verified uptime)** without flask-drain traps.
5. **Purging Unmapped Supports & Disclosing `Close Combat II` Distance Conservatism:** Testing confirmed `Deliberation` gives `1.000x` on `Ice Strike`, while `Crescendo`, `Ice Bite`, `Rage`, `Mysticism`, and Q20 `Tempest Bell` emit unmapped skill-stat warnings. Keeping `Ice Strike`'s 6-link on 100% clean supports (`Concentrated Area`, `Cold Attunement`, `Elemental Armament II`, `Close Combat II`, `Rapid Attacks II`) and `Tempest Bell` at Q0 (`includeInFullDPS="false"`) achieves **`0` active `engineGaps` on `L25..L90`**. Note that `combat_report(enemy="pinnacle")` clears `configTab.placeholder` (`enemyDistance = 20`), evaluating `Close Combat II` conservatively at `0%` distance bonus (`171,375.0` headline) vs native PoB2's `2.0m` melee sheet (`202,109.4` Uncursed / `217,811.7` Cursed).

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 4 Invoker Ascendancy notables (`Lead me through Grace...`, `...and Protect me from Harm`, `Sunder my Enemies...`, `I am the Blizzard...`), `Anoint: Greatsword`, all 26 active passive-tree notables, `Ice Strike`, all 5 supports, `Wind Dancer`, `Ghost Dance`, `Herald of Ice`, `Herald of Thunder`, and Q0 `Tempest Bell` parse 100% natively in PoB2 `v0.26.0`:

- **Active `engineGaps` on `L90 Endgame`:** **`0`** (`[]`) — zero `unparsed_passive`, zero `unmapped_skill_stat`, zero `empty_base_flags`, zero `defence_or_companion_caveat`, zero `penetration_floor_caveat`.
- **Honest Accounting Caveats (Not Flagged by `damage_audit`):**
  1. `combat_report(enemy="pinnacle")` clears `configTab.placeholder.enemyDistance = 20` (`2.0m` melee range), yielding our conservative **`171,375.0`** headline vs native PoB2 `2.0m` `Close Combat II` `FullDPS` (`202,109.4` Uncursed / `217,811.7` Cursed `Elemental Weakness`).
  2. Secondary `Tempest Bell` (`15,999.9` DPS + shockwave pulses), `Herald of Ice` pack shatters, `Herald of Thunder` procs (`5,773.4` AvgDmg), `Wind Dancer` `Gale Force` (`12,524.7` DPS), and Freeze/Chill crowd-control uptime are conservatively excluded from headline sustained DPS.
  3. On `L1 Act 1` only, starter skill `Falling Thunder` emits `missing_base_flag: Falling Thunder` before transitioning cleanly to `Ice Strike` at `L25 Act 2` (`0` gaps from `L25` through `L90`).

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, native `2.0m` `Close Combat II` `FullDPS`, Cursed `Elemental Weakness`, and secondary `Tempest Bell` separated cleanly). Zero fake config toggles, zero inflated `windDancerStacks`, zero unchecked Shock/Freeze toggles, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Ice Strike`)** *(Std Boss)* | `8,749.3` *(9,748.9)* | `102,352.6` *(107,577.8)* | **`171,375.0`** *(179,295.8; native 2.0m `202,109.4`)* | **+1,858.7%** |
| **Pinnacle Burst DPS (`Ice Strike`)** *(Cursed Native)* | `10,353.5` *(—)* | `102,352.6` *(—)* | **`171,375.0`** *(Cursed `Elemental Weakness`: `217,811.7`)* | **+1,555.2%** |
| **Secondary Skill (`Tempest Bell`, `includeInFullDPS=false`)** | None | Linked 4L (`Q0`) | **`15,999.9` Pin DPS** (`8,447.9` AvgDmg, `1.894/s`, Lv 30) | Boss burst bell |
| **Sustained Uptime (Passive Mana Regen)** | `84.5%` (`96.0/s` vs `113.6/s`) | `100.0%` (`302.8/s` vs `289.9/s`) | **`100.0%`** (`325.9/s` vs `311.4/s`, **`+14.5/s` net**) | **+229.9/s Regen** |
| **Speed / Crit / AvgDmg (`combat_report` / Native)** | `4.733/s` / `21.82%` x `4.40` | `5.368/s` / `43.71%` x `3.82` | **`5.368/s` / `44.62%` x `4.68` / `31,922.7` (`37,647.7` 2m)** | **+104% Crit Chance** |
| **Life / Energy Shield / Mana** | `2,331 / 1,262 / 706` | `2,065 / 4,720 / 1,389` | **`2,082 / 4,634 / 1,407`** (`6,716` eHP) | **+267.2% ES** |
| **Evasion / PDR (`Protect me from Harm`) / MS** | `3,756 (29%)` / `28%` / `1.348x` | `7,237 (44%)` / `43%` / `1.300x` | **`6,948 (43%)` / `42%` / `1.348x`** | **+85% EV / +14% PDR** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `4,140 / 13,556 / 13,556 / 9,733 / 3,165` | `7,625 / 24,873 / 24,873 / 24,873 / 18,418` | **`7,533 / 27,588 / 27,588 / 27,588 / 19,084`** | **+82% Phys / +503% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 64 / 0%` | `75 / 75 / 75 / 75%` | **`78 / 78 / 78 / 76%`** (`+52/+7/+7/+42%` OC) | **+3/+3/+14/+76%** |
| **Spirit (Reserved / Total / Unreserved)** | `70 / 165 (95)` | `190 / 246 (56)` | **`210 / 241 (31)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `1` / `0` | `0` / `0` / `0` | **`0` / `0` / `0`** (all `L25..L90`) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-22 Div)` | **`High Endgame (~45-60 Div)`** | Single-set 2H Staff |

### What Changed Between Iterations

- **V1 -> V2:** Replaced unoptimized `Barbarous Quarterstaff` and 5-link `Supercritical` setup with ilvl 78 `+5`-Melee `Sinister Quarterstaff` and clean 6-link `Ice Strike` (`Concentrated Area`, `Cold Attunement`, `Elemental Armament II`, `Close Combat II`, `Rapid Attacks II`); added `Ghost Dance`, `Herald of Thunder`, and Q0 `Tempest Bell` (`includeInFullDPS="false"`); cached `Quarterstaff Strike` (`removed="true"` + `Rapid Attacks I`) to eliminate the `unsupported_default_attack` invariant; switched to triple-EV/ES `Assassin Garb` (`246` Spirit via `Lead me through Grace...`) + `Kamasan Tiara` (`Subterfuge Mask`) + `Azure Amulet` (`Allocates Relinquish Your Life`) + dual `Amethyst Rings` + `Sapphire` jewel — jumping Pinnacle sustained DPS from `8.7k` to `102.4k` (`+1,070%`), solving Mana sustain (`302.8/s` vs `289.9/s`), and capping all four resists at `75/75/75/75%`.
- **V2 -> V3:** Upgraded to ilvl 82 **`Frostspire Quarterstaff`** (`Sinister Quarterstaff`, `988.5` pDPS, `21.45%` crit, `+5` Melee, legal `1x Farrul's Rune of the Hunt` + `1x Soul Core of Citaqualotl`), switched Amulet anoint to **`{enchant}Allocates Greatsword`** (`+30%` flat Crit Damage Bonus + `+0.3m` Strike Range -> `4.68` Crit Multiplier), upgraded Body/Helm/Gloves/Boots to `Assassin Garb` (`Perfect Iron Rune` + `Soul Core of Ticaba`, `35.7/s` Life Regen), `Ancestral Tiara` (`Soul Core of Tzamoto`), `Secured Wraps` (`Soul Core of Puhuarte`, `+2` Melee), `Daggerfoot Shoes` (`Soul Core of Xopec`, `35%` MS), and `Biostatic Ring` (`+1%` All Max Res), plus disabled Level 14 Q20 `Elemental Weakness` (`reqInt = 115 <= 131`, `0` warnings even when toggled on) — lifting Pinnacle sustained DPS to **`171,375.0`** (`202,109.4` native `2.0m`, `217,811.7` Cursed), overcapping resists at **`78/78/78/76%`**, and raising Ele/Chaos Max Hits to **`27,588` / `19,084`** with `0` warnings, `0` invariants, and `0` engine gaps.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.3 | **7.5** | Clean 0-warning, 0-invariant progression across all 7 milestones (`L1 Falling Thunder` -> `L25 Ice Strike + Wind Dancer` -> `L45 Lead me through Grace + Protect me from Harm + Ghost Dance + Herald of Ice` -> `L65 Sunder my Enemies + Herald of Thunder + Tempest Bell + capped 75/75/75/75% res` -> `L75 I am the Blizzard + Sinister Quarterstaff` -> `L80/L90 78/78/78/76%`) with legal Charms (`0/0 -> 1/2 -> 2/2`); docked slightly for L25 `66%` Fire / `0%` Chaos and early Act 2 mana flask reliance (`17.6/s` vs `34.8/s`). |
| `map_clear_qol` | 5.5 | 7.4 | **7.6** | High-speed `5.368` APS `Ice Strike` gap-closing lunges (`+0.3m` Strike Range via `Greatsword`) at `1.348x` MS chaining `Herald of Ice` (`Magnified Area II`) shatters and `Herald of Thunder` bolts with single-button map rhythm; melee targeting range grounds it cleanly inside `7.5–7.6` below ranged screen-clear builds. |
| `sustained_boss_dps` | 4.3 | 7.2 | **7.7** | **`171,375.0`** honest conservative Uncursed Pinnacle sustained DPS (`179,295.8` Std Boss; `202,109.4` native PoB2 `2.0m` `Close Combat II`; `217,811.7` Cursed `Elemental Weakness`) at verified `100.0%` passive Mana sustain (`325.9/s` vs `311.4/s`, `+14.5/s` surplus), backed by `15,999.9` DPS `Tempest Bell` (`includeInFullDPS="false"`); squarely anchored in the `40k–200k` (`7.0–7.9`) band. |
| `survivability_recovery` | 4.6 | 7.4 | **7.8** | `2,082` Life + `4,634` ES (`6,716` eHP) delivering **`7,533` Phys / `27,588` Ele / `19,084` Chaos** Pinnacle Max Hits with overcapped **`78/78/78/76%`** Max Res, **`42%` PDR** (`...and Protect me from Harm`), `6,948` EV (`43%` Evade), `Ghost Dance`, `Wind Dancer`, `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `77.3/s` Life Regen + `Cannibalism I` + `579.3/s` ES Recharge + `2/2` Charms; solidly within `7.5–7.9`, grounded below `8.0` for `4.0s` ES recharge delay and no Block. |
| `budget_progression` | 7.0 | 7.0 | **6.6** | Clean single-weapon-set progression with zero chase uniques and a `102.4k` V2 bridge, while V3 crafts full ilvl 82 6-affix rares (`988.5` pDPS `+5` Melee `Sinister Quarterstaff`, `Farrul's Rune of the Hunt`, `Soul Core of Citaqualotl`, triple-EV/ES `Assassin Garb`, `+3` Melee `Azure Amulet`, `Biostatic Ring`, 4 defensive Soul Cores, and 1 4-mod `Sapphire` jewel — `~45–60 Div`). |
| `pob2_accuracy` | 7.0 | 8.5 | **8.7** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / `59/59` `validate_item`-verified `Crafted: true` gear AND **`0` active `engineGaps` across `L25..L90`** (all 4 Invoker notables, 26 tree notables, `Ice Strike`, and all supports parse 100% natively); conservatively docked `-0.3` for `combat_report`'s `Close Combat II` placeholder strip, unmodeled `Tempest Bell` shockwaves / `Herald of Ice` shatters, and L1 starter `Falling Thunder` `missing_base_flag`. |
| **`overall` (mean)** | **5.57** | **7.47** | **7.65** | **Zero-gap, 78%-max-res, 42%-PDR EV/ES Cold Crit Quarterstaff Invoker.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.4 / 0.2 | 10.0 / 0.9 | `42 / 0 / 56` | 0 / 0 / 0 / 0 | 42 / 42 / 42 / 42 / 42 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 145.1 / 63.5 | 287.0 / 125.7 | `724 / 299 / 242` | 66 / 75 / 75 / 0 | 1,023 / 3,009 / 4,092 / 4,092 / 874 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 1,611.7 / 978.3 | 1,611.7 / 978.3 | `1,006 / 1,317 / 696` | 75 / 75 / 75 / 34 | 2,469 / 9,292 / 9,292 / 9,292 / 2,522 | 100 / 118 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 18,921.7 / 16,386.2 | 18,921.7 / 16,386.2 | `1,747 / 4,057 / 1,141` | 75 / 75 / 75 / 75 | 6,521 / 23,824 / 23,824 / 23,824 / 15,710 | 192 / 220 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 46,530.1 / 43,262.0 | 46,530.1 / 43,262.0 | `1,880 / 4,636 / 1,307` | 76 / 76 / 76 / 76 | 7,324 / 27,831 / 27,831 / 27,831 / 18,173 | 211 / 241 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 82,837.1 / 77,728.5 | 82,837.1 / 77,728.5 | `1,951 / 4,556 / 1,342` | 78 / 78 / 78 / 76 | 7,309 / 30,348 / 30,348 / 30,348 / 18,328 | 210 / 240 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 179,295.8 / **171,375.0** | 179,295.8 / **171,375.0** | **`2,082 / 4,634 / 1,407`** | **78 / 78 / 78 / 76** | **7,533 / 27,588 / 27,588 / 27,588 / 19,084** | **210 / 241** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 27 / 25`, `Dex 177 / 157`, `Int 131 / 115` (`0` warnings even when disabled Level 14 Q20 `Elemental Weakness` is toggled on); Spirit **`210 / 241` (`31` unreserved)** derived solely from `Lead me through Grace... [8143]` on `Graceweave Garb` (`1,603` EV / `488` ES) with zero flat Spirit gear affixes.
- **Sustain (`Mana` / `Life` / `ES`):** `1,407` Max Mana; **`325.9/s` gross/net Mana Regeneration** (`ManaRegen == ManaRegenRecovery`, `0/s` Mana degen) vs **`311.4/s` continuous `Ice Strike` cost** (`58` Mana x `5.368` APS) = **`+14.5/s` net passive Mana surplus (`100.0%` uptime, `sustainKnown=true`)**. Life & ES recovery combine **`77.3/s` passive Life Regeneration** (`Graceweave Garb` + `Vitality II`), `Cannibalism I` (`Herald of Ice`), `Ghost Dance`, and **`579.3/s` ES Recharge** (`4.0s` delay).
- **Exact `Sunder my Enemies...` & Curse Parity:** Because `Sunder my Enemies... [63713]` ignores non-negative enemy Elemental Resistances on Critical Hits (`44.62%` Crit Chance), `0%` passive/support Elemental Penetration is wasted. Toggling disabled Level 14 Q20 `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) lowers Pinnacle Cold/Lightning resist for the `55.38%` non-critical hits, lifting native `2.0m` `FullDPS` from `202,109.4` to **`217,811.7` (`+7.77%`)** with `0` warnings (`reqInt = 115 <= 131`), while `combat_report(enemy="pinnacle")` preserves the strictly uncursed **`171,375.0`** headline.
- **Exact L90 Item Implicit / Rune / Enchant Audit (`59/59` `validate_item` valid, `4/4` `{enchant}Allocates`):**
  - `Weapon 1`: **`Frostspire Quarterstaff`** (`Sinister Quarterstaff`, ilvl 82, Q20, 2 sockets: **`Farrul's Rune of the Hunt`** [`limit=1`] + **`Soul Core of Citaqualotl`**, `446–745` Phys, **`988.5` pDPS**, `1.66` APS, `21.45%` Crit; `257%` Phys, `50–84` flat Phys, `+198` Acc, `28%` AS, `+5` Melee Skills, `65%` local Crit). `Weapon 2`: `EMPTY`.
  - `Body Armour`: **`Graceweave Garb`** (`Assassin Garb`, ilvl 82, Q20, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba`, `1,603` EV / `488` ES; `+208` EV, `+63` ES, `151%` EV/ES, `45%` Fire Res, `27%` Chaos Res, `35.7/s` Life Regen).
  - `Helmet`: **`Glacial Subterfuge Crown`** (`Ancestral Tiara`, ilvl 82, Q20, 1 socket: `Soul Core of Tzamoto`, `523` ES; `+72` ES, `141%` ES, `+48` Life, `34%` Crit Chance, `45%` Cold Res, `45%` Light Res).
  - `Gloves`: **`Rimefist Wraps`** (`Secured Wraps`, ilvl 82, Q20, 1 socket: `Soul Core of Puhuarte`, `113` EV / `35` ES; `18–31` Phys, `24–37` Cold, `+157` Life, `+2` Melee Skills, `34%` Crit Chance, `16%` AS).
  - `Boots`: **`Froststrider Shoes`** (`Daggerfoot Shoes`, ilvl 82, Q20, 1 socket: `Soul Core of Xopec`, `334` EV / `103` ES; `35%` MS, `99%` EV/ES, `+157` Life, `45%` Fire Res, `45%` Cold Res, `27%` Chaos Res).
  - `Amulet`: **`Blizzard Sunder Pendant`** (`Azure Amulet`, ilvl 82, implicit `25%` Mana Regen, enchant **`{enchant}Allocates Greatsword`**; `+88` ES, `50%` ES, `+189` Mana, `+3` Melee Skills, `40%` Crit Chance, `69%` Mana Regen).
  - `Ring 1` (`Biostatic Ring`, `+1%` All Max Res), `Ring 2` (`Amethyst Ring`, `+10%` Chaos Res), `Belt` (`Heavy Belt`, `Has 2 Charm Slot`, `25%` Stun Threshold), `Jewel 32671` (`Sapphire`: `12%` Cold Dmg, `18%` ES, `18%` Crit Dmg Bonus, `12%` Mana Regen), `Ultimate Life Flask`, `Ultimate Mana Flask`, `Thawing Charm`, `Staunching Charm`.
  - Static XML `<Gem>` Audit: `120` total `<Gem>` elements across all 7 loadouts, **`0` user blank `<Gem nameSpec=""/>` slots**.
- **Active Notables Verified Live:** Ascendancy (`Lead me through Grace... [8143]`, `...and Protect me from Harm [65173]`, `Sunder my Enemies... [63713]`, `I am the Blizzard... [23587]`), Keystones (`None`), Anoint (`Allocates Greatsword`), and 26 Active Tree Notables (`Agile Succession`, `Arcane Blossom`, `Beastial Skin`, `Chakra of Thought`, `Conservative Casting`, `Dampening Shield`, `Deep Trance`, `Direct Approach`, `Efficient Casting`, `Essence of the Mountain`, `Essence of the Storm`, `Flow Like Water`, `Flow State`, `Honed Blade`, `Life from Death`, `Mana Blessing`, `Martial Artistry`, `Mindful Awareness`, `Open Mind`, `Proficiency`, `Pure Energy`, `Shatter Palm`, `Spectral Ward`, `Step Like Mist`, `Subterfuge Mask`, `Whirling Assault`).

---

## Ledger Entry JSON

```json
{
  "slug": "ice_strike_sunder_grace_invoker",
  "name": "Ice Strike Sunder & Grace Quarterstaff Crit Invoker",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/monk/invoker/ice_strike_sunder_grace_invoker.xml",
  "reportPath": "docs/gauntlet/builds/monk/invoker/ice_strike_sunder_grace_invoker_report.md",
  "primarySkill": "Ice Strike",
  "weaponSetup": "2H Quarterstaff (Sinister Quarterstaff)",
  "researchLinks": [
    "https://poe2db.tw/us/Invoker",
    "https://poe2db.tw/us/Lead_me_through_Grace...",
    "https://poe2db.tw/us/...and_Protect_me_from_Harm",
    "https://poe2db.tw/us/Sunder_my_Enemies...",
    "https://poe2db.tw/us/I_am_the_Blizzard...",
    "https://poe2db.tw/us/Ice_Strike",
    "https://poe2db.tw/us/Tempest_Bell",
    "https://poe2db.tw/us/Sinister_Quarterstaff",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/monk-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+invoker+ice+strike+quarterstaff+build+guide"
  ],
  "engineGaps": [],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.5,
        "sustained_boss_dps": 4.3,
        "survivability_recovery": 4.6,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.0,
        "overall": 5.57
      },
      "sustainedDps": 8749.3,
      "burstDps": 10353.5,
      "life": 2331,
      "es": 1262,
      "maxHits": {
        "phys": 4140,
        "fire": 13556,
        "cold": 13556,
        "lightning": 9733,
        "chaos": 3165
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 64,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.4,
        "budget_progression": 7.0,
        "pob2_accuracy": 8.5,
        "overall": 7.47
      },
      "sustainedDps": 102352.6,
      "burstDps": 102352.6,
      "life": 2065,
      "es": 4720,
      "maxHits": {
        "phys": 7625,
        "fire": 24873,
        "cold": 24873,
        "lightning": 24873,
        "chaos": 18418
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
        "sustained_boss_dps": 7.7,
        "survivability_recovery": 7.8,
        "budget_progression": 6.6,
        "pob2_accuracy": 8.7,
        "overall": 7.65
      },
      "sustainedDps": 171375.0,
      "burstDps": 171375.0,
      "life": 2082,
      "es": 4634,
      "maxHits": {
        "phys": 7533,
        "fire": 27588,
        "cold": 27588,
        "lightning": 27588,
        "chaos": 19084
      },
      "resists": {
        "fire": 78,
        "cold": 78,
        "lightning": 78,
        "chaos": 76
      },
      "budget": "High Endgame (~45-60 Div)"
    }
  }
}
```
