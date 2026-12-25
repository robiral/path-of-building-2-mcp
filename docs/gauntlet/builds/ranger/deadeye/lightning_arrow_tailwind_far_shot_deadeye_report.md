# Lightning Arrow Tailwind & Far Shot Crit Bow Deadeye (Ranger — Deadeye)

## Overview

- **Class / Ascendancy:** Ranger — Deadeye (`Gathering Winds [30]` -> `Projectile Proximity Specialisation: Far Shot [42416 -> 59542]` -> `Endless Munitions [12033]` -> `Mirage Deadeye [5817]`)
- **Primary Skill & Loop:** 2H Bow + Quiver Long-Range Lightning Crit **`Lightning Arrow`** (Level 20 Q20 scaled to **Level 27** via `+4` All Projectile Skills `Warmonger Bow` and `+3` All Projectile Skills `Azure Amulet`; 6-link: `Lightning Attunement`, `Elemental Armament II`, `Deliberation`, `Rapid Attacks II`, `Heavy Projectiles II`) paired with **`Lightning Rod`** (`includeInFullDPS="false"`, Level 27 **Q0** 5-link [`0` unmapped quality stats]: `Lightning Attunement`, `Elemental Armament II`, `Magnified Area II`, `Rapid Attacks II` — **`55,302.3`** Pinnacle DPS [`16,442.6` AvgDmg at `3.363/s`] for classic LA-chain boss melting), **`Stormcaller Arrow`** (`includeInFullDPS="false"`, Level 27 Q20 5-link: `Lightning Attunement`, `Elemental Armament II`, `Deliberation`, `Lightning Exposure` — **`24,537.0`** Pinnacle DPS [`10,832.5` AvgDmg at `2.265/s`] and Shock/Exposure applier), **`Mirage Deadeye`** (`source="Tree:5817"`, `includeInFullDPS="false"`, auto-granted Meta ascendancy skill), **`Wind Dancer`** (Level 20 Q20: `Precision II`, `Clarity II`, `Vitality II` — natively `maintained` in `combat_options.lua`), **`Ghost Dance`** (Level 20 Q20: `Prolonged Duration II`), **`Herald of Thunder`** (`includeInFullDPS="false"`, Level 20 Q20: `Lightning Attunement`, `Magnified Area II`, `Cannibalism I` — **`6,745.9`** AvgDmg lightning bolts on shocked kills + life-on-kill), disabled-by-default **`Voltaic Mark`** (`enabled="false"`, Level 20 Q20, `Prolonged Duration II` — `0` warnings even when toggled ON), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 16 Q20 [`reqInt = 116 <= 150`], `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed). PoB2's auto-created `MeleeBowPlayer` (`Bow Shot`) default-attack group is cached cleanly with `Maim` via PoB2's native `removed="true"` pattern for **0 `unsupported_default_attack` invariants** across all 7 loadouts.
- **Ascendancy & Long-Range `Far Shot` + `70%` Quiver Engine (`Gathering Winds` + `Far Shot [59542]` + `Endless Munitions` + `Mirage Deadeye`):** All 4 Deadeye ascendancy notables parse with **0 unparsed passives** (`<VariantOverride effectId="59542" nodeId="42416"/>` verified live on XML reload as **`Far Shot`**). **`Tempestfang Bow`** (`Warmonger Bow`, `741.5` pure pDPS, `8.25%` local crit, `1.43` APS, `Farrul's Rune of the Hunt` + `Soul Core of Citaqualotl`) feeds `Lightning Arrow` (`40%->80%` Phys-to-Lightning), `Stormcaller Arrow`, and `Lightning Rod` (`100%` Phys-to-Lightning) without any `mod.extra` implicit bases. **`70%` increased bonuses gained from Equipped Quiver** (`Master Fletching [30341]` `20%` + `Wrapped Quiver [30132]` `20%` + 4x `6%` quiver travel nodes `[61356, 12498, 1020, 54631]` + `Stormfletch Shard` `Emerald` `6%`) amplifies `Stormfletch Quiver` (`Visceral Quiver`: `25%` Attack Crit implicit, `40%` Projectile Speed converted to Bow Damage via `Feathered Fletching [60764]`, `45%` Bow Damage, `3–58` Lightning, `16%` AS, `38%` Crit, `39%` Crit Multi). Pure-tree **`54%` Lightning Penetration** (`Surging Currents [42065]` `15%` + `Storm Surge [61921]` `15%` + 4x `6%` travel nodes `[31345, 55400, 30372, 38215]`) floors Pinnacle's `50%` Lightning resistance to `0%` with zero redundant support penetration (`0` `penetration_floor_caveat`). **`Far Sighted [35477]`** holds **`100%` Hit Chance all the way to `10.0m` (`enemyDistance = 100`)**, allowing **`Far Shot [59542]`** to deliver its full **`+20.2%` more Hit Damage** at `7.0m–10.0m` (**`171,056.8`** Pinnacle sustained DPS vs **`142,306.6`** conservative distance-neutral headline, scaling to **`188,511.6`** with `10-stack Tailwind` from `Gathering Winds`).
- **Defensive Identity:** **`2,403` Life + `3,701` Energy Shield (`6,104` combined pool)** via **`Subterfuge Mask [55193]`** (`Stormveil Tiara`, `432` ES -> `+432` flat EV) + **`Spectral Ward [34324]`** & **`Beastial Skin [59720]`** (`Galeweave Garb`, `Assassin Garb`: `1,220` EV / `371` ES -> `+101` flat ES & doubled Body EV), **`78% / 78% / 78% / 76%`** overcapped Maximum Resistances (`+12 / +12 / +12 / +20%` overcap at `L90 Endgame` via `Biostatic Ring` + `Soul Core of Puhuarte` / `Tzamoto` / `Xopec`), **`Catalysis [31433]`** (`5%` Phys Damage taken as Random Element), **`6,343` Physical / `24,416` Elemental / `17,723` Chaos** live Pinnacle Maximum Hits, **`9,622` Evasion (`51%` Evade; `11,839` EV at `10-stack Tailwind`)**, **`6,447` Deflection Rating (`40%` Deflect Chance)**, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Ghost Dance` + `Wind Dancer`**, **`48.1/s` passive Life Regen + `16.1/s` Phys Life Leech + `462.6/s` ES Recharge (`3.51s` delay)**, `Heavy Belt` (`Has 3 Charm Slot`, `25% increased Stun Threshold`) with `Thawing`, `Staunching`, and `Amethyst` Charms, and **`1.416x` base movement speed** (`+10%` further with `Tailwind`).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/ranger/deadeye/lightning_arrow_tailwind_far_shot_deadeye.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** [`64/64` crafted items validated, `4/4` `{enchant}Allocates Direct Approach` amulets, `0` `{crafted}Allocates`, `162` gems / `0` blank], **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across all 7 loadouts).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Deadeye `Lightning Arrow`, `Lightning Rod`, `Gathering Winds`, `Far Shot`, `Endless Munitions`, and `Mirage Deadeye` guides, gameplay showcases, PoE2DB skill/ascendancy verification, and ladder trends:

- [PoE2DB — Deadeye Ascendancy](https://poe2db.tw/us/Deadeye)
- [PoE2DB — Gathering Winds](https://poe2db.tw/us/Gathering_Winds)
- [PoE2DB — Endless Munitions](https://poe2db.tw/us/Endless_Munitions)
- [PoE2DB — Mirage Deadeye](https://poe2db.tw/us/Mirage_Deadeye)
- [PoE2DB — Lightning Arrow](https://poe2db.tw/us/Lightning_Arrow)
- [PoE2DB — Lightning Rod](https://poe2db.tw/us/Lightning_Rod)
- [PoE2DB — Stormcaller Arrow](https://poe2db.tw/us/Stormcaller_Arrow)
- [PoE2DB — Warmonger Bow](https://poe2db.tw/us/Warmonger_Bow)
- [Maxroll — PoE2 Ranger Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Ranger Builds Hub](https://mobalytics.gg/poe-2/ranger-builds)
- [Mobalytics — Fubgun PoE2 Deadeye Guides](https://mobalytics.gg/poe-2/profile/fubgun)
- [poe.ninja — PoE2 Deadeye Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Lightning Arrow Deadeye Guide Search](https://www.youtube.com/results?search_query=poe2+lightning+arrow+deadeye+build+guide)

### Gameplay-Driven Reconsiderations

1. **Avoiding All 14 `mod.extra` Bow Bases & Selecting Pure-Phys `Warmonger Bow`:** PoB2 `v0.26.0` emits unparsed `mod.extra` implicits on 14 Bow bases (`Warden`, `Dualstring`, `Gemini`, `Artillery`, `Obliterator`, `Greatbow`, `Warbow`, etc.) and 2 Quiver bases (`Serrated`, `Penetrating`). Progressing cleanly through `Crude Bow` -> `Composite Bow` -> `Snakewood Shortbow` -> `Militant Bow` -> `Cavalry Bow` -> **`Warmonger Bow`** (`741.5` pure pDPS, `8.25%` local crit, `1.43` APS) paired with **`Visceral Quiver`** guarantees zero `mod.extra` violations while giving `Lightning Arrow`, `Stormcaller Arrow`, and `Lightning Rod` (`100%` Phys-to-Lightning) clean physical base scaling.
2. **Keeping `Far Shot [59542]`, `Tailwind`, `Voltaic Mark`, and `Elemental Weakness` Unpadded in Headline DPS:** Live PoB2 testing verified that `combat_report(enemy="pinnacle")` strips `configTab.placeholder.enemyDistance` (`Far Shot = 0%`) and defaults `multiplierTailwind = 0`. Rather than padding XML config toggles, we keep `multiplierTailwind`, `enemyDistance`, `Voltaic Mark`, and `Elemental Weakness` strictly OFF/unset in XML so the **`142,306.6`** headline is 100% conservative and unconditional, while separately measuring live **`Far Shot` `7.0m–10.0m` (`171,056.8`)**, **`10-stack Tailwind` (`156,827.6`)**, **`Far Shot + Tailwind` (`188,511.6`)**, and **`Voltaic Mark` (`177,115.2`, `0` warnings)**.
3. **Pairing `Far Sighted [35477]` with `Far Shot [59542]` to Eliminate Max-Range Accuracy Dropoff:** Without range-accuracy mitigation, PoE2's distance accuracy penalty drags bow Hit Chance down to ~66% at `10.0m` (`enemyDistance = 100`), sabotaging `Far Shot`. Allocating **`Far Sighted [35477]`** (`30% reduced penalty to Accuracy Rating at range`) holds **`100%` Hit Chance across the entire `0m–10.0m` envelope**, letting `Far Shot` deliver its full `+20.2%` multiplier cleanly from `7.0m` through `10.0m`.
4. **Solving `2.803` APS Level 27 `Lightning Arrow` Mana Sustain (`173.8/s`) Passively Without Sacrificing Amulet Crit Multi:** Naive V1 ran at `33.0/s` regen vs `87.1/s` cost (`37.9%` uptime, collapsing sustained DPS from `9.3k` to `3.5k`). Switching the Amulet base to **`Azure Amulet`** (`25%` Mana Regeneration implicit) with **`{enchant}Allocates Direct Approach`** (`+40%` Crit Damage Bonus vs Uniques — beating `Lightning Rod` and `Shatter Palm` in live testing!) and keeping `CriticalMultiplier6` (`39%`) on the Amulet while routing `Step Like Mist`, `Flow State`, `Conservative Casting`, `Clarity II`, `1,226` Max Mana (`150` Int via `Galecrest Signet`), and dual `68%` Mana Regen rings delivers **`177.0/s` passive Mana Regen (`+3.2/s` surplus, `100.0%` verified uptime)**.
5. **Purging Unmapped Supports & Running Q0 `Lightning Rod` + `Heavy Projectiles II`:** Testing confirmed `Hit and Run`, `Charged Shots II`, `Heightened Accuracy II`, and Q20 `Lightning Rod` emit `unmapped_skill_stat` gaps, while `Heavy Projectiles II` (`+15%` more projectile damage, `0` gaps) out-DPSes `Supercritical` at lower Mana cost than `Chaos Attunement` (`+98%` increased Projectile Speed from Deadeye + `70%` Quiver + `Honed Instincts` multiplied by `0.70` still yields `1.39x` arrow speed!). Running **`Lightning Rod` at Q0** (`55,302.3` DPS, `0` gaps) and **`Stormcaller Arrow` at Q20** (`24,537.0` DPS w/ `Lightning Exposure`, `0` gaps) keeps `engineGaps` minimal at just `2`.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 4 Deadeye Ascendancy notables (`Gathering Winds`, `Far Shot [59542]`, `Endless Munitions`, `Mirage Deadeye`), `Anoint: Direct Approach`, all 28 active passive-tree notables, `Lightning Arrow`, `Stormcaller Arrow`, Q0 `Lightning Rod`, `Wind Dancer`, `Ghost Dance`, `Herald of Thunder`, and all supports parse with **0 unparsed passives**, **0 `empty_base_flags`**, and **0 `penetration_floor_caveat`**, leaving **2 `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Mirage Deadeye` (`Tree:5817`) | PoB2 `v0.26.0` leaves `triggered_by_lingering_mirage` and `hide_minion_frame` unmapped on `MirageDeadeyeSpawnPlayer` (`Tree:5817`), so Mirage clone projectile repeats are excluded from `FullDPS` / `combat_report`. Live-game boss and clear output exceeds the conservative single-character headline. |
| `defence_or_companion_caveat` | `Deflection` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`6,447` rating = `40%` Deflect Chance) from Maximum Hit Taken below `100%`. Live-game mitigation against deflected hits exceeds our conservative `6,343` Phys / `24,416` Ele / `17,723` Chaos Max Hit numbers. |

*(Note: Secondary Q0 `Lightning Rod` [`55,302.3` DPS + LA beam-chain detonations], `Stormcaller Arrow` [`24,537.0` DPS + `Lightning Exposure`], `Herald of Thunder` procs [`6,745.9` AvgDmg], `Gathering Winds` `Tailwind` stacks, `Far Shot` distance bonus, Shock magnitude, and `Voltaic Mark` are conservatively excluded from headline sustained DPS.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (`enemyDistance` unset, `multiplierTailwind = 0`, `Voltaic Mark` OFF, `Elemental Weakness` OFF). Standard Boss, `Far Shot` `7.0m–10.0m`, `10-stack Tailwind`, `Voltaic Mark`, and secondary `Lightning Rod` / `Stormcaller Arrow` figures are separated cleanly.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Lightning Arrow`)** *(Std Boss)* | `3,516.0` *(3,531.3)* | `80,408.5` *(80,638.7)* | **`142,306.6`** *(142,618.4; Far Shot 7m: `171,056.8`)* | **+3,947.4%** |
| **Pinnacle Burst DPS (`Lightning Arrow`)** *(Far Shot + TW10)* | `9,275.1` *(—)* | `80,408.5` *(—)* | **`142,306.6`** *(TW10: `156,827.6`; Far+TW10: `188,511.6`; Mark: `177,115.2`)* | **+1,434.3%** |
| **Secondary Boss Skills (`includeInFullDPS=false`)** | None | `Lightning Rod` + `Stormcaller` | **`Lightning Rod` (Q0): `55,302.3`** \| **`Stormcaller Arrow`: `24,537.0`** | Clean 0-gap duo |
| **Sustained Uptime (Passive Mana Regen)** | `37.9%` (`33.0/s` vs `87.1/s`) | `100.0%` (`182.3/s` vs `159.8/s`) | **`100.0%`** (`177.0/s` vs `173.8/s`, **`+3.2/s` net**) | **+62.1 pp** |
| **Attack Speed / Crit / AvgDmg / Hit** | `2.560/s` / `6.08%` x `2.75` / `3,622.5` | `2.803/s` / `20.27%` x `3.86` / `28,688.6` | **`2.803/s` / `25.91%` x `3.62` / `50,773.0` / `100%` (0–10m)** | **+1,302% AvgDmg** |
| **Life / Energy Shield / Mana** | `2,317 / 250 / 550` | `2,389 / 3,914 / 1,151` | **`2,403 / 3,701 / 1,226`** (`6,104` pool) | **+1,380% ES** |
| **Evasion / Deflection / MS** | `7,821 (46%)` / `1,408 (11%)` / `1.368x` | `10,271 (52%)` / `6,573 (41%)` / `1.368x` | **`9,622 (51%)` [`11,839` TW10] / `6,447 (40%)` / `1.416x`** | **+29 pp Defl** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `2,627 / 5,239 / 4,504 / 4,504 / 2,571` | `6,537 / 22,511 / 22,511 / 22,511 / 17,384` | **`6,343 / 24,416 / 24,416 / 24,416 / 17,723`** | **+141% Phys / +442% Ele** |
| **Resists (Fire / Cold / Light / Chaos)** | `54 / 46 / 46 / 5%` | `75 / 75 / 75 / 75%` | **`78 / 78 / 78 / 76%`** (`+12/+12/+12/+20%` OC) | **+24/+32/+32/+71%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 155 (95)` | `180 / 209 (29)` | **`180 / 211 (31)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `0` / `2` | `0` / `0` / `2` | **`0` / `0` / `2`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-22 Div)` | **`High Endgame (~40-55 Div)`** | Single-set Bow+Quiver |

### What Changed Between Iterations

- **V1 -> V2:** Replaced ilvl 68 starter `Ironwood Shortbow` + `Primed Quiver` + pure-EV `Slipstrike Vest` and 5-link `Lightning Arrow` with ilvl 78 `+4`-Proj `Cavalry Bow`, `Visceral Quiver` (`70%` Quiver Effect via `Emerald` jewel), `Assassin Garb` + `Kamasan Tiara` (`Subterfuge Mask` + `Spectral Ward` + `Beastial Skin`), `Azure Amulet` (`+3` Proj, `Allocates Shatter Palm`), dual Mana-Regen `Amethyst Rings`, `Ghost Dance`, `Stormcaller Arrow` (5L w/ `Lightning Exposure`), and Q0 `Lightning Rod` (5L) — surging Pinnacle sustained DPS from `3.5k` (`37.9%` uptime) to `80.4k` (`100.0%` uptime), capping resists at `75/75/75/75%`, and multiplying Phys/Ele/Chaos Max Hits (`6,537 / 22,511 / 17,384`).
- **V2 -> V3:** Upgraded to ilvl 82 **`Tempestfang Bow`** (`Warmonger Bow`, `741.5` pure pDPS, `8.25%` crit, `+4` Proj, `Farrul's Rune of the Hunt` + `Soul Core of Citaqualotl`), **`Stormfletch Quiver`** (`45%` Bow Damage + `40%` Proj Speed), **`Tempest Eye Pendant`** (`Azure Amulet` with `39%` Crit Multi and **`{enchant}Allocates Direct Approach`**), **`Galeweave Garb`** (`Assassin Garb` + `Perfect Iron Rune` + `Soul Core of Ticaba`), **`Stormveil Tiara`** (`Ancestral Tiara` + `Soul Core of Tzamoto`), **`Voltbind Wraps`** (`Soul Core of Puhuarte`), **`Tailwind Treads`** (`35%` MS + `Soul Core of Xopec`), and **`Galecrest Signet`** (`Biostatic Ring` `+1%` All Max Res + `+33` Int), and swapped `Supercritical` -> **`Heavy Projectiles II`** — pushing conservative Uncursed Pinnacle sustained DPS to **`142,306.6`** (**`171,056.8`** Far Shot `7.0m–10.0m`, **`188,511.6`** Far Shot + Tailwind=10), lifting Max Res to **`78/78/78/76%`**, raising Ele/Chaos Max Hits to **`24,416` / `17,723`**, and achieving `0` warnings even when toggling disabled `Voltaic Mark` or `Elemental Weakness` ON.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.5** | Smooth 0-warning, 0-invariant campaign curve (`L1 LA` -> `L25 LA 4L + Lightning Rod + Wind Dancer` -> `L45 Gathering Winds + Far Shot + Herald of Thunder + 75/75/75/20% res` -> `L65 Endless Munitions + 75/75/75/75% res + 100% sustain` -> `L75+ Mirage Deadeye + 78/78/78/76% Max Res`) with legal Charms (`0/0 -> 1/2 -> 2/2 -> 3/3`); docked slightly for L25 `66/67/72/0%` res and Act 2/4 mana flask reliance. |
| `map_clear_qol` | 6.0 | 8.1 | **8.3** | Iconic ranged screen-clear: `2.803` APS (`3.089` w/ Tailwind) `Lightning Arrow` chaining beams + `Endless Munitions` extra projectile + `Mirage Deadeye` repeats + `Herald of Thunder` (`Magnified Area II`) at `1.416x` base MS (`+10%` Tailwind) and `100%` Hit Chance out to `10.0m` via `Far Sighted`; placed inside `8.0–8.5` and docked slightly below `8.5` for `Heavy Projectiles II`'s `-30%` less projectile speed multiplier (offset by `+98%` inc proj speed). |
| `sustained_boss_dps` | 3.5 | 7.2 | **7.6** | **`142,306.6`** conservative Uncursed Pinnacle sustained DPS (`142,618.4` Std Boss) at verified `100.0%` passive Mana sustain (`177.0/s` vs `173.8/s`, `+3.2/s` surplus), scaling to **`171,056.8`** at `Far Shot` `7.0m–10.0m`, **`188,511.6`** with `10-stack Tailwind`, and **`177,115.2`** with `Voltaic Mark`, backed by **`55,302.3`** DPS Q0 `Lightning Rod` and **`24,537.0`** DPS `Stormcaller Arrow`; anchored squarely inside the `40k–200k` (`7.0–7.9`) band. |
| `survivability_recovery` | 3.8 | 7.5 | **7.6** | `2,403` Life + `3,701` ES (`6,104` pool) delivering **`6,343` Phys / `24,416` Ele / `17,723` Chaos** Pinnacle Max Hits with overcapped **`78/78/78/76%`** Max Res, `Catalysis` (`5%` Phys as Ele), `9,622` EV (`51%`; `11,839` w/ Tailwind), `6,447` Deflection (`40%`), `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `Ghost Dance`, `Wind Dancer`, `48.1/s` Life Regen + `16.1/s` Phys Leech + `462.6/s` ES Recharge (`3.51s`), and `3/3` Charms; solidly within `7.5–7.9`, grounded below `7.8` for `0%` Block/PDR and `3.51s` ES delay. |
| `budget_progression` | 7.0 | 7.0 | **6.6** | Single weapon set (`Warmonger Bow` + `Visceral Quiver`), zero chase uniques, only 1 jewel socket, and a clean `80.4k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`741.5` pDPS `+4` Proj Bow, `Farrul's Rune of the Hunt`, 5 Soul Cores, `Biostatic Ring`, `+3` Proj `Azure Amulet` — `~40–55 Div`). |
| `pob2_accuracy` | 7.5 | 7.8 | **7.9** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / `64/64` legal `Crafted: true` gear & jewel / verified `<VariantOverride effectId="59542" nodeId="42416"/>` (`Far Shot`) round-trip and `0` unparsed passives; docked `-1.1` for `2` active `engineGaps` (`unmapped_skill_stat: Mirage Deadeye`, `defence_or_companion_caveat: Deflection`) plus unmodeled `Mirage Deadeye` clone DPS & `Lightning Rod` beam-chain interactions. |
| **`overall` (mean)** | **5.47** | **7.47** | **7.58** | **Overcapped 78%-max-res EV/ES Long-Range Far Shot & Tailwind Crit Lightning Arrow Deadeye.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.4 / 0.2 | 5.4 / 0.8 | `42 / 0 / 48` | 0 / 0 / 0 / 0 | 42 / 42 / 42 / 42 / 42 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 183.0 / 123.6 | 267.0 / 180.3 | `794 / 0 / 270` | 66 / 67 / 72 / 0 | 794 / 2,335 / 2,406 / 2,836 / 794 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 4,275.1 / 3,420.8 | 5,334.4 / 4,268.4 | `1,288 / 170 / 532` | 75 / 75 / 75 / 20 | 1,516 / 5,832 / 5,832 / 5,832 / 1,716 | 80 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 57,431.1 / 56,516.5 | 57,431.1 / 56,516.5 | `2,063 / 1,728 / 884` | 75 / 75 / 75 / 75 | 3,940 / 15,164 / 15,164 / 15,164 / 11,708 | 182 / 205 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 102,271.0 / 101,503.8 | 102,271.0 / 101,503.8 | `2,197 / 2,618 / 1,085` | 78 / 78 / 78 / 76 | 5,011 / 21,886 / 21,886 / 21,886 / 14,608 | 180 / 205 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 117,945.5 / 117,369.6 | 117,945.5 / 117,369.6 | `2,260 / 2,920 / 1,129` | 78 / 78 / 78 / 76 | 5,389 / 23,545 / 23,545 / 23,545 / 15,500 | 180 / 210 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 142,618.4 / **142,306.6** | 142,618.4 / **142,306.6** | **`2,403 / 3,701 / 1,226`** | **78 / 78 / 78 / 76** | **6,343 / 24,416 / 24,416 / 24,416 / 17,723** | **180 / 211** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Deadeye `Far Shot` Distance & `Gathering Winds` Sensitivity (`L90 Endgame`, Pinnacle)

Measured live with `Far Shot [59542]` + `Far Sighted [35477]` across `enemyDistance = 0..100` (Uncursed, `Voltaic Mark` OFF):

| Scenario | Hit Chance | Crit Chance | Pinnacle Sustained DPS | Delta vs Headline |
|---|---:|---:|---:|---:|
| Default `combat_report` (`enemyDistance` unset, `TW=0`) | `100%` | `25.91%` | **`142,306.6`** | `0.00%` |
| `enemyDistance = 0..35` (`0m–3.5m`) | `100%` | `25.91%` | `142,306.6` | `0.00%` |
| `enemyDistance = 50` (`5.0m`) | `100%` | `25.91%` | `155,243.9` | `+9.09%` |
| **`enemyDistance = 70..100` (`7.0m–10.0m`, Peak `Far Shot`)** | **`100%`** | `25.91%` | **`171,056.8`** | **`+20.20%`** |
| `multiplierTailwind = 10` (`Gathering Winds`, `3.089/s`, `11,839` EV) | `100%` | `25.91%` | `156,827.6` | `+10.20%` |
| **`Far Shot` (`7.0m`) + `10-stack Tailwind`** | **`100%`** | `25.91%` | **`188,511.6`** | **`+32.47%`** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 37 / 30`, `Dex 190 / 163`, `Int 150 / 115` (`0` warnings even when toggling disabled `Voltaic Mark` [`35` Str req] or Level 16 `Elemental Weakness` [`116` Int req] ON); Spirit **`180 / 211` (`31` unreserved)**.
- **Sustain (`Mana` / `Life` / `ES`):** `1,226` Max Mana; **`177.0/s` passive Mana Regeneration** (`0/s` Mana degen) vs **`173.8/s` continuous `Lightning Arrow` cost** (`62` Mana x `2.803` APS) = **`+3.2/s` net passive Mana surplus (`100.0%` uptime, `sustainKnown=true`)**. Life & ES recovery combine **`48.1/s` passive Life Regen**, **`16.1/s` Physical Attack Life Leech**, `Cannibalism I` (`Herald of Thunder`), `Ghost Dance`, and **`462.6/s` ES Recharge (`3.51s` delay)**.
- **Pure-Tree `54%` Lightning Penetration & Curse / Mark Parity:** `Surging Currents [42065]` (`15%`) + `Storm Surge [61921]` (`15%`) + 4x `6%` `Lightning Penetration` travel nodes (`[31345, 55400, 30372, 38215]` = `24%`) = **`54%` Lightning Penetration** (`0%` from supports, `0` `penetration_floor_caveat`). Toggling disabled Level 16 Q20 `Elemental Weakness` (`-37%` res -> Pinnacle `+13%` remains positive, floored to `0%` by `54%` Pen) keeps native `FullDPS` at `142,306.6` (`0` warnings), while toggling disabled `Voltaic Mark` ON lifts native `FullDPS` to **`177,115.2`** (`0` warnings).
- **Exact L90 Item / Rune / Enchant Audit (`64/64` crafted items validated, `4/4` `{enchant}Allocates Direct Approach`, `162` gems / `0` blank):**
  - `Weapon 1`: **`Tempestfang Bow`** (`Warmonger Bow`, ilvl 82, Q20, 2 sockets: `Farrul's Rune of the Hunt` + `Soul Core of Citaqualotl`, `403–634` Phys, **`741.5` pDPS**, `1.43` APS, `8.25%` Crit; `257%` Phys, `38–64` flat Phys, `+198` Acc, `19%` AS, `+4` Proj, `65%` Crit).
  - `Weapon 2`: **`Stormfletch Quiver`** (`Visceral Quiver`, ilvl 82, `25%` Attack Crit implicit; `3–58` Light, `45%` Bow Dmg, `40%` Proj Speed, `38%` Attack Crit, `39%` Attack Crit Multi, `16%` AS).
  - `Helmet`: **`Stormveil Tiara`** (`Ancestral Tiara`, ilvl 82, Q20, 1 socket: `Soul Core of Tzamoto`, `432` ES; `+72` ES, `99%` ES, `+177` Life, `34%` Crit, `45%` Cold Res, `45%` Light Res).
  - `Body Armour`: **`Galeweave Garb`** (`Assassin Garb`, ilvl 82, Q20, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba`, `1,220` EV / `371` ES; `+159` EV / `+48` ES, `109%` EV/ES, `+61` Spirit, `26%` EV->Defl, `45%` Fire Res, `27%` Chaos Res).
  - `Gloves`: **`Voltbind Wraps`** (`Secured Wraps`, ilvl 82, Q20, 1 socket: `Soul Core of Puhuarte`, `224` EV / `69` ES; `99%` EV/ES, `4–70` Light, `+157` Life, `34%` Crit, `16%` AS, `9.81%` Phys Leech).
  - `Boots`: **`Tailwind Treads`** (`Daggerfoot Shoes`, ilvl 82, Q20, 1 socket: `Soul Core of Xopec`, `334` EV / `103` ES; `35%` MS, `99%` EV/ES, `+157` Life, `23%` EV->Defl, `45%` Cold Res, `27%` Chaos Res).
  - `Amulet`: **`Tempest Eye Pendant`** (`Azure Amulet`, ilvl 82, `25%` Mana Regen implicit, enchant **`{enchant}Allocates Direct Approach`**; `50%` ES, `+157` Life, `+50` Spirit, `+3` Proj, `40%` Crit, `39%` Crit Multi).
  - `Ring 1` (`Galecrest Signet`, `Biostatic Ring`, `+1%` All Max Res, `+33` Int), `Ring 2` (`Thunderband Ring`, `Amethyst Ring`, `+10%` Chaos Res), `Belt` (`Stormcoil Belt`, `Heavy Belt`, `Has 3 Charm Slot`, `25%` Stun Threshold), `Jewel 31683` (`Stormfletch Shard`, `Emerald`: `6%` Quiver Effect, `12%` Bow Dmg, `17%` Crit Multi, `4%` AS), `Ultimate Life Flask`, `Ultimate Mana Flask`, `Thawing`, `Staunching`, and `Amethyst` Charms.
- **Active Notables Verified Live:** Ascendancy (`Gathering Winds [30]`, `Far Shot [42416 -> 59542]`, `Endless Munitions [12033]`, `Mirage Deadeye [5817]`), Anoint (`Direct Approach`), and 28 Active Tree Notables (`Beastial Skin`, `Blur`, `Catalysis`, `Coming Calamity`, `Conservative Casting`, `Eagle Eye`, `Enhanced Reflexes`, `Escape Velocity`, `Essence of the Storm`, `Far Sighted`, `Feathered Fletching`, `First Principle of the Hollow`, `First Teachings of the Keeper`, `Flow Like Water`, `Flow State`, `Harness the Elements`, `Honed Blade`, `Honed Instincts`, `Master Fletching`, `Mindful Awareness`, `Proficiency`, `Pure Energy`, `Spectral Ward`, `Step Like Mist`, `Storm Surge`, `Subterfuge Mask`, `Surging Currents`, `Wrapped Quiver`).

---

## Ledger Entry JSON

```json
{
  "slug": "lightning_arrow_tailwind_far_shot_deadeye",
  "name": "Lightning Arrow Tailwind & Far Shot Crit Bow Deadeye",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/ranger/deadeye/lightning_arrow_tailwind_far_shot_deadeye.xml",
  "reportPath": "docs/gauntlet/builds/ranger/deadeye/lightning_arrow_tailwind_far_shot_deadeye_report.md",
  "primarySkill": "Lightning Arrow",
  "weaponSetup": "2H Bow (Warmonger Bow) + Quiver (Visceral Quiver)",
  "researchLinks": [
    "https://poe2db.tw/us/Deadeye",
    "https://poe2db.tw/us/Gathering_Winds",
    "https://poe2db.tw/us/Endless_Munitions",
    "https://poe2db.tw/us/Mirage_Deadeye",
    "https://poe2db.tw/us/Lightning_Arrow",
    "https://poe2db.tw/us/Lightning_Rod",
    "https://poe2db.tw/us/Stormcaller_Arrow",
    "https://poe2db.tw/us/Warmonger_Bow",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/ranger-builds",
    "https://mobalytics.gg/poe-2/profile/fubgun",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+lightning+arrow+deadeye+build+guide"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Mirage Deadeye",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 6.0,
        "sustained_boss_dps": 3.5,
        "survivability_recovery": 3.8,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.5,
        "overall": 5.47
      },
      "sustainedDps": 3516.0,
      "burstDps": 9275.1,
      "life": 2317,
      "es": 250,
      "maxHits": {
        "phys": 2627,
        "fire": 5239,
        "cold": 4504,
        "lightning": 4504,
        "chaos": 2571
      },
      "resists": {
        "fire": 54,
        "cold": 46,
        "lightning": 46,
        "chaos": 5
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 8.1,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.5,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.8,
        "overall": 7.47
      },
      "sustainedDps": 80408.5,
      "burstDps": 80408.5,
      "life": 2389,
      "es": 3914,
      "maxHits": {
        "phys": 6537,
        "fire": 22511,
        "cold": 22511,
        "lightning": 22511,
        "chaos": 17384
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
        "map_clear_qol": 8.3,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.6,
        "budget_progression": 6.6,
        "pob2_accuracy": 7.9,
        "overall": 7.58
      },
      "sustainedDps": 142306.6,
      "burstDps": 142306.6,
      "life": 2403,
      "es": 3701,
      "maxHits": {
        "phys": 6343,
        "fire": 24416,
        "cold": 24416,
        "lightning": 24416,
        "chaos": 17723
      },
      "resists": {
        "fire": 78,
        "cold": 78,
        "lightning": 78,
        "chaos": 76
      },
      "budget": "High Endgame (~40-55 Div)"
    }
  }
}
```
