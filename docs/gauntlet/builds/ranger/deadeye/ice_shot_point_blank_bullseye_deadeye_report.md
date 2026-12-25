# Ice Shot Point Blank & Bullseye Mark-Crit Bow Deadeye (Ranger — Deadeye)

## Overview

- **Class / Ascendancy:** Ranger — Deadeye (`Gathering Winds [30]` -> `Projectile Proximity Specialisation: Point Blank [42416 -> 41875]` -> `Called Shots [59913]` -> `Bullseye [24226]`)
- **Primary Skill & Loop:** 2H Bow + Quiver Close-Range Cold Mark-Crit **`Ice Shot`** (Level 20 Q20 scaled to **Level 27** via `+4` All Projectile Skills `Fanatic Bow` and `+3` All Projectile Skills `Azure Amulet`; 6-link: `Cold Attunement`, `Elemental Armament II`, `Deliberation`, `Rapid Attacks II`, `Heavy Projectiles II`) paired with **`Freezing Salvo`** (`includeInFullDPS="false"`, Level 27 Q20 5-link: `Cold Attunement`, `Elemental Armament II`, `Concentrated Area`, `Cold Exposure` — **`93,893.4`** Pinnacle DPS [`37,953.6` AvgDmg at `2.474/s`] boss burst volley & Cold Exposure applier), **`Snipe`** (`includeInFullDPS="false"`, Level 27 Q20 5-link: `Cold Attunement`, `Elemental Armament II`, `Close Combat II`, `Supercritical` — **`66,958.5`** Pinnacle DPS [`60,146.6` AvgDmg] close-range Frozen boss finisher), **`Called Shots`** (`source="Tree:59913"`, `includeInFullDPS="false"`, auto-granted Meta mark-automation ascendancy skill), **`Wind Dancer`** (Level 20 Q20: `Precision II`, `Clarity II`, `Vitality II` — natively `maintained` in `combat_options.lua`), **`Ghost Dance`** (Level 20 Q20: `Prolonged Duration II`), **`Herald of Ice`** (`includeInFullDPS="false"`, Level 20 Q20: `Magnified Area II`, `Cold Attunement`, `Cannibalism I` — pack-shatter clear & life-on-kill), disabled-by-default **`Sniper's Mark`** (`enabled="false"`, Level 20 Q20, `Prolonged Duration II` — `0` warnings even when toggled ON), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 16 Q20 [`reqInt = 116 <= 155`], `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed). PoB2's auto-created `MeleeBowPlayer` (`Bow Shot`) default-attack group is cached cleanly with `Maim` via PoB2's native `removed="true"` pattern for **0 `unsupported_default_attack` invariants** across all 7 loadouts.
- **Ascendancy & Close-Range `Point Blank` + `Bullseye` Crit Engine (`Gathering Winds` + `Point Blank [41875]` + `Called Shots` + `Bullseye`):** All 4 Deadeye ascendancy notables allocate with **0 unparsed passives**, and **`<VariantOverride effectId="41875" nodeId="42416"/>`** round-trips cleanly on XML export & reload as **`Point Blank`** (`variantEffectId == 41875`, `20% more Hit damage` within `3.5m`, scaling to `0%` at `7.0m`). **`Rimeheart Bow`** (`Fanatic Bow`, `6.5%` native base crit scaling to **`10.73%` local crit**, `680.0` pDPS + `65.8` innate Chaos = `745.7` total DPS, `1.43` APS, `Farrul's Rune of the Hunt` + `Soul Core of Citaqualotl`) multiplies **`70%` Quiver Effect** (`Master Fletching [30341]` + `Wrapped Quiver [30132]` + 4x `6%` quiver travel nodes + `Frostfletch Shard` `Emerald` `6%`) on **`Glacierfletch Quiver`** (`Visceral Quiver`: `25%` Attack Crit implicit, `40%` Projectile Speed converted to Bow Damage via `Feathered Fletching [60764]`, `45%` Bow Damage, `20–30` Cold, `16%` AS, `38%` Crit, `39%` Crit Multi) and pure-tree **`54%` Cold Penetration** (`Piercing Ice [9421]` `15%` + `Storm Swell [336]` `15%` + 4x `6%` travel nodes `[28086, 57088, 4806, 54557]`) to reach **`214,986.0` honest conservative Uncursed Pinnacle sustained DPS** (`Point Blank`, `Bullseye` Critical Weakness, `Tailwind`, and `Sniper's Mark` ALL OFF!). Engaging inside **`Point Blank` range (`0m–3.5m`, native PoB2 `2.0m`)** lifts sustained DPS to **`258,281.2`** (`+20.1%`), consuming Marks via **`Called Shots` + `Bullseye`** (`10` Critical Weakness stacks = `+10.0%` flat Crit Chance, `33.69% -> 43.69%`) raises Point Blank DPS to **`294,442.9`**, adding `10-stack Tailwind` reaches **`324,955.1`**, and toggling `Sniper's Mark` ON hits **`301,081.5`** native `2.0m` (`0` warnings).
- **Defensive Identity:** **`2,403` Life + `3,701` Energy Shield (`6,104` combined pool)** via **`Subterfuge Mask [55193]`** (`Glacierveil Tiara`, `432` ES -> `+432` flat EV) + **`Spectral Ward [34324]`** & **`Beastial Skin [59720]`** (`Frostwind Garb`, `Assassin Garb`: `1,220` EV / `371` ES), **`78% / 78% / 78% / 76%`** overcapped Maximum Resistances (`+12 / +12 / +12 / +20%` overcap via `Biostatic Ring` + `Soul Core of Puhuarte` / `Tzamoto` / `Xopec`), **`Catalysis [31433]`** (`5%` Phys Damage taken as Random Element), **`6,343` Physical / `24,416` Elemental / `17,723` Chaos** live Pinnacle Maximum Hits, **`8,625` Evasion (`48%` Evade; `10,842` EV at `10-stack Tailwind`)**, **`5,779` Deflection Rating (`37%` Deflect Chance)**, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Ghost Dance` + `Wind Dancer`**, **`48.1/s` passive Life Regen + `17.6/s` Phys Life Leech + `462.6/s` ES Recharge (`3.51s` delay)**, `Heavy Belt` (`Has 3 Charm Slot`, `25% increased Stun Threshold`) with `Thawing`, `Staunching`, and `Amethyst` Charms, constant Chill/Freeze safety, and **`1.387x` base movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/ranger/deadeye/ice_shot_point_blank_bullseye_deadeye.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** [`64/64` crafted items validated, `4/4` `{enchant}Allocates Direct Approach` amulets, `0` `{crafted}Allocates`, `163` gems / `0` blank], **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across all 7 loadouts).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Deadeye `Ice Shot`, `Freezing Salvo`, `Snipe`, `Point Blank`, `Called Shots`, `Bullseye`, and `Sniper's Mark` community guides, creator showcases (Fubgun, ds_lily, Medieval Marty), PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Deadeye Ascendancy](https://poe2db.tw/us/Deadeye)
- [PoE2DB — Gathering Winds](https://poe2db.tw/us/Gathering_Winds)
- [PoE2DB — Called Shots](https://poe2db.tw/us/Called_Shots)
- [PoE2DB — Bullseye](https://poe2db.tw/us/Bullseye)
- [PoE2DB — Ice Shot](https://poe2db.tw/us/Ice_Shot)
- [PoE2DB — Freezing Salvo](https://poe2db.tw/us/Freezing_Salvo)
- [PoE2DB — Snipe](https://poe2db.tw/us/Snipe)
- [PoE2DB — Sniper's Mark](https://poe2db.tw/us/Sniper%27s_Mark)
- [PoE2DB — Fanatic Bow](https://poe2db.tw/us/Fanatic_Bow)
- [Maxroll — PoE2 Ranger Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Ranger Builds Hub](https://mobalytics.gg/poe-2/ranger-builds)
- [Mobalytics — Fubgun PoE2 Deadeye Guides](https://mobalytics.gg/poe-2/profile/fubgun)
- [poe.ninja — PoE2 Deadeye Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Ice Shot Snipe Deadeye Guide Search](https://www.youtube.com/results?search_query=poe2+ice+shot+snipe+deadeye+build+guide)

### Gameplay-Driven Reconsiderations

1. **Verifying `<VariantOverride effectId="41875" nodeId="42416"/>` (`Point Blank`) & Honest Distance Accounting:** Node `42416` (`Projectile Proximity Specialisation`) defaults to `Far Shot` unless explicitly switched via `variants={"42416": 41875}`. Exporting and reloading our XML confirmed `<VariantOverride effectId="41875" nodeId="42416"/>` persists cleanly across `L45..L90` (`variantEffectId == 41875`, name == `Point Blank`). Because `combat_report(enemy="pinnacle")` strips `configTab.placeholder.enemyDistance = 20`, our headline **`214,986.0`** represents the conservative `0%` Point Blank floor, while close-range `0m–3.5m` (`enemyDistance = 0..35`, native PoB2 `2.0m`) delivers **`258,281.2`** (`+20.1%`). Notice also the authentic trade-off without `Far Sighted`: beyond `7.0m` (`enemyDistance = 100`), Hit Chance drops to `66%` (`119,114.5` DPS), genuinely rewarding close-range Point Blank play.
2. **Pairing `Fanatic Bow` (`6.5%` Base Crit) with `Bullseye` (`10` Critical Weakness) & `Sniper's Mark`:** Choosing **`Fanatic Bow`** (`10.73%` local crit with `65%` local crit suffix, `745.7` total DPS, `0` `mod.extra`) gives this build a distinct high-crit identity vs Build 1's pure-Phys `Warmonger Bow`. `Bullseye [24226]` (`Apply 10 Critical Weakness to Enemies when Consuming a Mark on them`, `+10.0%` flat Crit Chance: `33.69% -> 43.69%`) and `Sniper's Mark` are kept **OFF** in XML so headline DPS stays strictly unpadded (`214,986.0`), while live toggles confirm **`245,113.1`** (`Bullseye` alone), **`294,442.9`** (`Point Blank + Bullseye`), **`324,955.1`** (`Point Blank + Bullseye + 10-stack Tailwind`), and **`301,081.5`** (native `2.0m` + `Sniper's Mark`, `0` warnings).
3. **Integrating Authentic PoE2 1.0 `Freezing Salvo` + `Snipe` Cold Bossing Rotation (`0` Extra Gaps):** Community Deadeye `Ice Shot` guides pair `Ice Shot` clear with `Freezing Salvo` (for Cold Exposure & seal-burst volleys) and `Snipe` (guaranteed Crit `Icy Blast` on Frozen bosses). Running **`Freezing Salvo`** 5L (`Cold Exposure`, **`93,893.4`** Pinnacle DPS) and **`Snipe`** 5L (`Close Combat II` + `Supercritical`, **`66,958.5`** DPS / `60,146.6` AvgDmg) with `includeInFullDPS="false"` adds zero `engineGaps` and zero attribute warnings.
4. **Transparently Disclosing `Called Shots [59913]` PoB2 Engine Limitations:** PoB2 `v0.26.0` auto-grants `Called Shots` (`MetaDeadeyeMarksPlayer`, `source="Tree:59913"`), which carries 3 unmapped radius/target stats AND an empty `baseFlags` table despite declaring `SkillType.Area` (flagged as `empty_base_flags: Called Shots` when inspected as main skill, and `unmapped_skill_stat: Called Shots` passively on `L65..L90`). Keeping `Sniper's Mark` in its own disabled-by-default group avoids spurious `tree_skill` unmapped stat duplication while preserving exact Mark burst testing.
5. **High-Margin Passive Mana Sustain (`+27.1/s` Surplus) From `L45` Through `L90`:** `Ice Shot` fires at `2.484` APS (`61` Mana/shot = `151.5/s` cost at Level 27). Routing `Step Like Mist`, `Flow State`, `Conservative Casting`, `Bond of the Owl` (`+10` Int), `Clarity II`, `Azure Amulet` (`25%` Mana Regen implicit + `Allocates Direct Approach`), `1,237` Max Mana (`155` Int), and dual `68%` Mana Regen rings delivers **`178.6/s` passive Mana Regen (`+27.1/s` surplus, `100.0%` verified uptime)** from Act 4 all the way through Pinnacle Endgame.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 4 Deadeye Ascendancy notables (`Gathering Winds`, `Point Blank [41875]`, `Called Shots`, `Bullseye`), `Anoint: Direct Approach`, all 27 active passive-tree notables, `Ice Shot`, `Freezing Salvo`, `Snipe`, `Wind Dancer`, `Ghost Dance`, `Herald of Ice`, and all supports parse with **0 unparsed passives** and **0 `penetration_floor_caveat`**, leaving **2 active `engineGaps`** on `L90 Endgame` (plus the `Called Shots` `empty_base_flags` disclosure):

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Called Shots` (`Tree:59913`) | PoB2 `v0.26.0` leaves `deadeye_meta_marks_middle_band_is_%_of_primary_radius`, `deadeye_meta_marks_close_band_is_%_of_primary_radius`, and `deadeye_meta_marks_number_of_enemies_to_mark` unmapped on `MetaDeadeyeMarksPlayer`, AND `MetaDeadeyeMarksPlayer`'s statSet has **empty `baseFlags`** despite declaring `SkillType.Area` (emitting `empty_base_flags: Called Shots` whenever `Called Shots` is selected as the active main skill). Automated mark-cycling and `Bullseye` Critical Weakness uptime are therefore excluded from headline DPS and disclosed separately. |
| `defence_or_companion_caveat` | `Deflection` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`5,779` rating = `37%` Deflect Chance) from Maximum Hit Taken below `100%`. Live-game mitigation against deflected hits exceeds our conservative `6,343` Phys / `24,416` Ele / `17,723` Chaos Max Hit numbers. |

*(Note: Secondary `Freezing Salvo` [`93,893.4` DPS + `Cold Exposure`], `Snipe` [`66,958.5` DPS / `60,146.6` AvgDmg], `Herald of Ice` pack shatters, `Point Blank` close-range bonus, `Bullseye` Critical Weakness, `Gathering Winds` Tailwind, `Sniper's Mark`, and Freeze/Chill crowd control are conservatively excluded from headline sustained DPS.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (`enemyDistance` unset, `Point Blank` OFF, `Bullseye` Critical Weakness OFF, `multiplierTailwind = 0`, `Sniper's Mark` OFF, `Elemental Weakness` OFF). Standard Boss, `Point Blank` `0m–3.5m`, `Bullseye`, `Tailwind`, `Sniper's Mark`, and secondary `Freezing Salvo` / `Snipe` figures are separated cleanly.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Ice Shot`)** *(Std Boss)* | `5,182.6` *(5,206.4)* | `107,745.3` *(107,995.5)* | **`214,986.0`** *(215,301.3; Point Blank <=3.5m: `258,281.2`)* | **+4,048.2%** |
| **Pinnacle Burst DPS (`Ice Shot`)** *(PB + Bullseye + TW10)* | `11,239.5` *(—)* | `107,745.3` *(—)* | **`214,986.0`** *(PB+CW10: `294,442.9`; PB+CW10+TW10: `324,955.1`; Mark 2m: `301,081.5`)* | **+1,812.8%** |
| **Secondary Boss Skills (`includeInFullDPS=false`)** | None | `Freezing Salvo` + `Snipe` | **`Freezing Salvo`: `93,893.4`** \| **`Snipe`: `66,958.5` (`60,146.6` Avg)** | Clean 0-gap duo |
| **Sustained Uptime (Passive Mana Regen)** | `46.1%` (`35.5/s` vs `77.0/s`) | `100.0%` (`183.9/s` vs `139.1/s`) | **`100.0%`** (`178.6/s` vs `151.5/s`, **`+27.1/s` net**) | **+53.9 pp** |
| **Attack Speed / Crit / AvgDmg / Hit** | `2.264/s` / `6.08%` x `2.75` / `5,977.1` | `2.484/s` / `20.27%` x `3.86` / `52,147.2` | **`2.484/s` / `33.69%` x `3.62` / `103,981.7` / `100%` (0–7m)** | **+1,640% AvgDmg** |
| **Life / Energy Shield / Mana** | `2,317 / 250 / 592` | `2,389 / 3,914 / 1,161` | **`2,403 / 3,701 / 1,237`** (`6,104` pool) | **+1,380% ES** |
| **Evasion / Deflection / MS** | `7,014 (43%)` / `1,263 (10%)` / `1.339x` | `9,207 (50%)` / `5,893 (38%)` / `1.339x` | **`8,625 (48%)` [`10,842` TW10] / `5,779 (37%)` / `1.387x`** | **+27 pp Defl** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `2,627 / 5,239 / 4,504 / 4,504 / 2,571` | `6,537 / 22,511 / 22,511 / 22,511 / 17,384` | **`6,343 / 24,416 / 24,416 / 24,416 / 17,723`** | **+141% Phys / +442% Ele** |
| **Resists (Fire / Cold / Light / Chaos)** | `54 / 46 / 46 / 5%` | `75 / 75 / 75 / 75%` | **`78 / 78 / 78 / 76%`** (`+12/+12/+12/+20%` OC) | **+24/+32/+32/+71%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 155 (95)` | `180 / 209 (29)` | **`180 / 211 (31)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `0` / `2` | `0` / `0` / `2` | **`0` / `0` / `2`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-22 Div)` | **`High Endgame (~40-55 Div)`** | Single-set Bow+Quiver |

### What Changed Between Iterations

- **V1 -> V2:** Replaced ilvl 68 starter `Ironwood Shortbow` + `Primed Quiver` + pure-EV `Slipstrike Vest` and 5-link `Ice Shot` with ilvl 78 `+4`-Proj `Cavalry Bow`, `Visceral Quiver` (`70%` Quiver Effect via `Emerald` jewel), `Assassin Garb` + `Kamasan Tiara` (`Subterfuge Mask` + `Spectral Ward` + `Beastial Skin`), `Azure Amulet` (`+3` Proj, `Allocates Shatter Palm`), dual Mana-Regen `Amethyst Rings`, `Ghost Dance`, `Freezing Salvo` (5L w/ `Cold Exposure`), and `Snipe` (5L w/ `Close Combat II` + `Supercritical`) — jumping Pinnacle sustained DPS from `5.2k` (`46.1%` uptime) to `107.7k` (`100.0%` uptime), capping resists at `75/75/75/75%`, and scaling Max Hits to `6,537 / 22,511 / 17,384`.
- **V2 -> V3:** Upgraded to ilvl 82 **`Rimeheart Bow`** (`Fanatic Bow`, `10.73%` local crit, `745.7` total DPS, `+4` Proj, `Farrul's Rune of the Hunt` + `Soul Core of Citaqualotl`), **`Glacierfletch Quiver`** (`45%` Bow Damage + `40%` Proj Speed), **`Markbearer Pendant`** (`Azure Amulet` with `39%` Crit Multi and **`{enchant}Allocates Direct Approach`**), **`Frostwind Garb`** (`Assassin Garb` + `Perfect Iron Rune` + `Soul Core of Ticaba`), **`Glacierveil Tiara`** (`Ancestral Tiara` + `Soul Core of Tzamoto`), **`Frostmark Wraps`** (`Soul Core of Puhuarte`), **`Bullseye Treads`** (`35%` MS + `Soul Core of Xopec`), and **`Frostcrest Signet`** (`Biostatic Ring` `+1%` All Max Res + `+33` Int), and swapped `Supercritical` -> **`Heavy Projectiles II`** on `Ice Shot` — lifting conservative Uncursed Pinnacle sustained DPS to **`214,986.0`** (**`258,281.2`** at `Point Blank <=3.5m`, **`294,442.9`** with `Bullseye`, **`324,955.1`** with `Point Blank + Bullseye + Tailwind=10`), raising Max Res to **`78/78/78/76%`**, boosting Ele/Chaos Max Hits to **`24,416` / `17,723`**, and achieving `0` warnings even when toggling disabled `Sniper's Mark` or `Elemental Weakness` ON.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.3 | **7.6** | Smooth 0-warning, 0-invariant campaign curve (`L1 LA` -> `L25 Ice Shot 4L + Freezing Salvo + Wind Dancer` -> `L45 Gathering Winds + Point Blank + Herald of Ice + 75/75/75/20% res + 100% passive sustain already solved!` -> `L65 Called Shots + 75/75/75/75% res` -> `L75+ Bullseye + 78/78/78/76% Max Res`) with legal Charms (`0/0 -> 1/2 -> 2/2 -> 3/3`); docked slightly for Act 2 `66/67/72/0%` res. |
| `map_clear_qol` | 5.8 | 7.9 | **8.1** | Fast `2.484` APS (`2.741` w/ Tailwind) `Ice Shot` cold cones triggering `Herald of Ice` (`Magnified Area II`) shatter chains with `Called Shots` auto-marking and Chill/Freeze safety at `1.387x` base MS; placed in `8.0–8.5` and docked `-0.2` vs Build 1 for Point Blank close-range positioning (`<=3.5m`), no `Endless Munitions` extra arrow, and `66%` max-range (`10.0m`) Hit Chance without `Far Sighted`. |
| `sustained_boss_dps` | 4.0 | 7.4 | **8.0** | **`214,986.0`** honest conservative Uncursed Pinnacle sustained DPS (`215,301.3` Std Boss) at verified `100.0%` passive Mana sustain (`178.6/s` vs `151.5/s`, `+27.1/s` surplus), rising to **`258,281.2`** inside `Point Blank` (`0m–3.5m`), **`294,442.9`** with `Bullseye` `10-stack Critical Weakness`, **`324,955.1`** with `Point Blank + Bullseye + Tailwind=10`, and **`301,081.5`** with `Sniper's Mark`, backed by **`93,893.4`** DPS `Freezing Salvo` and **`66,958.5`** DPS `Snipe`; aligned squarely with Batch 5 `203k–215k` Bow builds (`8.0`). |
| `survivability_recovery` | 3.8 | 7.5 | **7.6** | `2,403` Life + `3,701` ES (`6,104` pool) delivering **`6,343` Phys / `24,416` Ele / `17,723` Chaos** Pinnacle Max Hits with overcapped **`78/78/78/76%`** Max Res, `Catalysis` (`5%` Phys as Ele), `8,625` EV (`48%`; `10,842` w/ Tailwind), `5,779` Deflection (`37%`), `Soul Core of Ticaba`, `Ghost Dance`, `Wind Dancer`, `48.1/s` Life Regen + `17.6/s` Phys Leech + `462.6/s` ES Recharge (`3.51s`), `3/3` Charms, and Chill/Freeze crowd control; grounded at `7.6` for Point Blank close-range exposure, `0%` Block/PDR, and `3.51s` ES delay. |
| `budget_progression` | 7.0 | 7.0 | **6.6** | Single weapon set (`Fanatic Bow` + `Visceral Quiver`), zero chase uniques, only 1 jewel socket, and a strong `107.7k` V2 bridge, while V3 crafts full ilvl 82 6-affix rares (`745.7` DPS `10.73%`-crit `+4` Proj Bow, `Farrul's Rune of the Hunt`, 5 Soul Cores, `Biostatic Ring`, `+3` Proj `Azure Amulet` — `~40–55 Div`). |
| `pob2_accuracy` | 7.3 | 7.5 | **7.6** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / `64/64` legal `Crafted: true` items / verified `<VariantOverride effectId="41875" nodeId="42416"/>` (`Point Blank`) round-trip and `0` unparsed passives; docked `-1.4` for `2` active `engineGaps` (`unmapped_skill_stat: Called Shots`, `defence_or_companion_caveat: Deflection`) PLUS `Called Shots`'s `MetaDeadeyeMarksPlayer` `empty_base_flags` (`Area`) defect when inspected as mainSkill and unmodeled `Called Shots` / `Bullseye` uptime. |
| **`overall` (mean)** | **5.48** | **7.43** | **7.58** | **Overcapped 78%-max-res EV/ES Close-Range Point Blank & Bullseye Mark-Crit Ice Shot Deadeye.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.4 / 0.2 | 5.4 / 0.8 | `42 / 0 / 48` | 0 / 0 / 0 / 0 | 42 / 42 / 42 / 42 / 42 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 199.6 / 133.5 | 255.7 / 171.0 | `794 / 0 / 260` | 66 / 67 / 72 / 0 | 794 / 2,335 / 2,406 / 2,836 / 794 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 5,437.0 / 5,169.0 | 5,437.0 / 5,169.0 | `1,288 / 156 / 562` | 75 / 75 / 75 / 20 | 1,444 / 5,776 / 5,776 / 5,776 / 1,708 | 80 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 71,190.1 / 70,250.1 | 71,190.1 / 70,250.1 | `2,063 / 1,641 / 926` | 75 / 75 / 75 / 75 | 3,849 / 14,816 / 14,816 / 14,816 / 11,534 | 182 / 205 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 132,450.7 / 131,674.6 | 132,450.7 / 131,674.6 | `2,197 / 2,618 / 1,116` | 78 / 78 / 78 / 76 | 5,011 / 21,886 / 21,886 / 21,886 / 14,608 | 180 / 205 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 172,682.1 / 172,099.8 | 172,682.1 / 172,099.8 | `2,260 / 2,687 / 1,160` | 78 / 78 / 78 / 76 | 5,147 / 22,486 / 22,486 / 22,486 / 15,015 | 180 / 210 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 215,301.3 / **214,986.0** | 215,301.3 / **214,986.0** | **`2,403 / 3,701 / 1,237`** | **78 / 78 / 78 / 76** | **6,343 / 24,416 / 24,416 / 24,416 / 17,723** | **180 / 211** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Deadeye `Point Blank` Distance, `Bullseye` & `Tailwind` Sensitivity (`L90 Endgame`, Pinnacle)

Measured live with `Point Blank [41875]` (`<VariantOverride effectId="41875" nodeId="42416"/>`) across `enemyDistance = 0..100` plus conditional `Bullseye` Critical Weakness & `Tailwind` toggles (Uncursed, `Sniper's Mark` OFF):

| Scenario | Hit Chance | Crit Chance | Pinnacle Sustained DPS | Delta vs Headline |
|---|---:|---:|---:|---:|
| Default `combat_report` (`enemyDistance` unset, `CW=0`, `TW=0`) | `100%` | `33.69%` | **`214,986.0`** | `0.00%` |
| **`enemyDistance = 0..35` (`0m–3.5m`, Peak `Point Blank`)** | **`100%`** | `33.69%` | **`258,281.2`** | **`+20.14%`** |
| `enemyDistance = 50` (`5.0m`, Mid-Fade) | `100%` | `33.69%` | `238,796.1` | `+11.08%` |
| `enemyDistance = 70` (`7.0m`, `0%` Point Blank) | `100%` | `33.69%` | `214,986.0` | `0.00%` |
| `enemyDistance = 100` (`10.0m`, Max-Range Accuracy Penalty) | `66%` | `22.24%` | `119,114.5` | `-44.59%` |
| `Bullseye` `10-stack Critical Weakness` (`enemyDistance` unset) | `100%` | `43.69%` | `245,113.1` | `+14.01%` |
| `multiplierTailwind = 10` (`Gathering Winds`, `2.741/s`, `10,842` EV) | `100%` | `33.69%` | `237,264.3` | `+10.36%` |
| **`Point Blank` (`2.0m`) + `Bullseye` (`10` CW)** | **`100%`** | `43.69%` | **`294,442.9`** | **`+36.96%`** |
| **`Point Blank` (`2.0m`) + `Bullseye` (`10` CW) + `10-stack Tailwind`** | **`100%`** | `43.69%` | **`324,955.1`** | **`+51.15%`** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 37 / 30`, `Dex 201 / 163`, `Int 155 / 115` (`0` warnings even when toggling disabled `Sniper's Mark` [`35` Str req] or Level 16 `Elemental Weakness` [`116` Int req] ON); Spirit **`180 / 211` (`31` unreserved)**.
- **Sustain (`Mana` / `Life` / `ES`):** `1,237` Max Mana; **`178.6/s` passive Mana Regeneration** (`0/s` Mana degen) vs **`151.5/s` continuous `Ice Shot` cost** (`61` Mana x `2.484` APS) = **`+27.1/s` net passive Mana surplus (`100.0%` uptime, `sustainKnown=true`)**. Life & ES recovery combine **`48.1/s` passive Life Regen**, **`17.6/s` Physical Attack Life Leech**, `Cannibalism I` (`Herald of Ice`), `Ghost Dance`, and **`462.6/s` ES Recharge (`3.51s` delay)**.
- **Pure-Tree `54%` Cold Penetration & Curse / Mark Parity:** `Piercing Ice [9421]` (`15%`) + `Storm Swell [336]` (`15%`) + 4x `6%` `Cold Penetration` travel nodes (`[28086, 57088, 4806, 54557]` = `24%`) = **`54%` Cold Penetration** (`0%` from supports, `0` `penetration_floor_caveat`). Toggling disabled Level 16 Q20 `Elemental Weakness` (`-37%` res -> Pinnacle `+13%` remains positive, floored to `0%` by `54%` Pen) keeps native `2.0m` `Point Blank` `FullDPS` at `258,281.2` (`0` warnings), while toggling disabled `Sniper's Mark` ON lifts native `2.0m` `FullDPS` to **`301,081.5`** (`0` warnings).
- **Exact L90 Item / Rune / Enchant Audit (`64/64` crafted items validated, `4/4` `{enchant}Allocates Direct Approach`, `163` gems / `0` blank):**
  - `Weapon 1`: **`Rimeheart Bow`** (`Fanatic Bow`, ilvl 82, Q20, 2 sockets: `Farrul's Rune of the Hunt` + `Soul Core of Citaqualotl`, `356–595` Phys + `28–64` innate Chaos, **`745.7` total DPS** [`680.0` pDPS + `65.8` cDPS], `1.43` APS, **`10.73%` Crit**; `257%` Phys, `38–64` flat Phys, `+198` Acc, `19%` AS, `+4` Proj, `65%` Crit).
  - `Weapon 2`: **`Glacierfletch Quiver`** (`Visceral Quiver`, ilvl 82, `25%` Attack Crit implicit; `20–30` Cold, `45%` Bow Dmg, `40%` Proj Speed, `38%` Attack Crit, `39%` Attack Crit Multi, `16%` AS).
  - `Helmet`: **`Glacierveil Tiara`** (`Ancestral Tiara`, ilvl 82, Q20, 1 socket: `Soul Core of Tzamoto`, `432` ES; `+72` ES, `99%` ES, `+177` Life, `34%` Crit, `45%` Cold Res, `45%` Light Res).
  - `Body Armour`: **`Frostwind Garb`** (`Assassin Garb`, ilvl 82, Q20, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba`, `1,220` EV / `371` ES; `+159` EV / `+48` ES, `109%` EV/ES, `+61` Spirit, `26%` EV->Defl, `45%` Fire Res, `27%` Chaos Res).
  - `Gloves`: **`Frostmark Wraps`** (`Secured Wraps`, ilvl 82, Q20, 1 socket: `Soul Core of Puhuarte`, `224` EV / `69` ES; `99%` EV/ES, `24–37` Cold, `+157` Life, `34%` Crit, `16%` AS, `9.81%` Phys Leech).
  - `Boots`: **`Bullseye Treads`** (`Daggerfoot Shoes`, ilvl 82, Q20, 1 socket: `Soul Core of Xopec`, `334` EV / `103` ES; `35%` MS, `99%` EV/ES, `+157` Life, `23%` EV->Defl, `45%` Cold Res, `27%` Chaos Res).
  - `Amulet`: **`Markbearer Pendant`** (`Azure Amulet`, ilvl 82, `25%` Mana Regen implicit, enchant **`{enchant}Allocates Direct Approach`**; `50%` ES, `+157` Life, `+50` Spirit, `+3` Proj, `40%` Crit, `39%` Crit Multi).
  - `Ring 1` (`Frostcrest Signet`, `Biostatic Ring`, `+1%` All Max Res, `+33` Int), `Ring 2` (`Rimecircle Ring`, `Amethyst Ring`, `+10%` Chaos Res), `Belt` (`Glaciercoil Belt`, `Heavy Belt`, `Has 3 Charm Slot`, `25%` Stun Threshold), `Jewel 31683` (`Frostfletch Shard`, `Emerald`: `6%` Quiver Effect, `12%` Bow Dmg, `17%` Crit Multi, `4%` AS), `Ultimate Life Flask`, `Ultimate Mana Flask`, `Thawing`, `Staunching`, and `Amethyst` Charms.
- **Active Notables Verified Live:** Ascendancy (`Gathering Winds [30]`, `Point Blank [42416 -> 41875]`, `Called Shots [59913]`, `Bullseye [24226]`), Anoint (`Direct Approach`), and 27 Active Tree Notables (`Beastial Skin`, `Blur`, `Bond of the Owl`, `Catalysis`, `Coming Calamity`, `Conservative Casting`, `Eagle Eye`, `Enhanced Reflexes`, `Essence of the Mountain`, `Feathered Fletching`, `First Principle of the Hollow`, `First Teachings of the Keeper`, `Flow Like Water`, `Flow State`, `Harness the Elements`, `Honed Blade`, `Honed Instincts`, `Master Fletching`, `Mindful Awareness`, `Piercing Ice`, `Proficiency`, `Pure Energy`, `Spectral Ward`, `Step Like Mist`, `Storm Swell`, `Subterfuge Mask`, `Wrapped Quiver`).

---

## Ledger Entry JSON

```json
{
  "slug": "ice_shot_point_blank_bullseye_deadeye",
  "name": "Ice Shot Point Blank & Bullseye Mark-Crit Bow Deadeye",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/ranger/deadeye/ice_shot_point_blank_bullseye_deadeye.xml",
  "reportPath": "docs/gauntlet/builds/ranger/deadeye/ice_shot_point_blank_bullseye_deadeye_report.md",
  "primarySkill": "Ice Shot",
  "weaponSetup": "2H Bow (Fanatic Bow) + Quiver (Visceral Quiver)",
  "researchLinks": [
    "https://poe2db.tw/us/Deadeye",
    "https://poe2db.tw/us/Gathering_Winds",
    "https://poe2db.tw/us/Called_Shots",
    "https://poe2db.tw/us/Bullseye",
    "https://poe2db.tw/us/Ice_Shot",
    "https://poe2db.tw/us/Freezing_Salvo",
    "https://poe2db.tw/us/Snipe",
    "https://poe2db.tw/us/Sniper%27s_Mark",
    "https://poe2db.tw/us/Fanatic_Bow",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/ranger-builds",
    "https://mobalytics.gg/poe-2/profile/fubgun",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+ice+shot+snipe+deadeye+build+guide"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Called Shots",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.8,
        "sustained_boss_dps": 4.0,
        "survivability_recovery": 3.8,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.3,
        "overall": 5.48
      },
      "sustainedDps": 5182.6,
      "burstDps": 11239.5,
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
        "leveling_curve": 7.3,
        "map_clear_qol": 7.9,
        "sustained_boss_dps": 7.4,
        "survivability_recovery": 7.5,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.5,
        "overall": 7.43
      },
      "sustainedDps": 107745.3,
      "burstDps": 107745.3,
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
        "leveling_curve": 7.6,
        "map_clear_qol": 8.1,
        "sustained_boss_dps": 8.0,
        "survivability_recovery": 7.6,
        "budget_progression": 6.6,
        "pob2_accuracy": 7.6,
        "overall": 7.58
      },
      "sustainedDps": 214986.0,
      "burstDps": 214986.0,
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
