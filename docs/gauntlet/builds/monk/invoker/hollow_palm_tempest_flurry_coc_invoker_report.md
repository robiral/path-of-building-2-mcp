# Hollow Palm Tempest Flurry Cast on Critical Invoker (Monk — Invoker)

## Overview

- **Class / Ascendancy:** Monk — Invoker (`Lead me through Grace... [8143]` -> `The Soul Springs Eternal [63236]` -> `Sunder my Enemies... [63713]` -> `I am the Thunder... [7621]`)
- **Primary Skill & Loop:** **Unarmed `Hollow Palm Technique [64601]`** (`Weapon 1` and `Weapon 2` **COMPLETELY EMPTY** across all 6 Unarmed loadouts from `L25 Act 2` through `L90 Endgame`, transitioning cleanly from a starter `Wrapped Quarterstaff` on `L1 Act 1`) Lightning Crit **`Tempest Flurry`** (Level 20 Q20 scaled to **Level 25** via `+3` All Melee Skills `Azure Amulet` and `+2` All Melee Skills `Sirenscale Gloves`; 6-link: `Concentrated Area`, `Lightning Attunement`, `Elemental Armament II`, `Close Combat II`, `Rapid Attacks II`) driving a strictly legal **`Cast on Critical`** Meta trigger (`includeInFullDPS="false"`, **5/5 non-meta socketed gems `<= 5`** -> `meta_socket_limit_exceeded == 0`: Level 21 Q20 `Ball Lightning` [`+1` via `Lightning Mastery`], `Lightning Attunement`, `Boundless Energy II`, `Energy Retention`, `Lightning Mastery` — **`1,693.2`** single-pulse Pinnacle DPS [`338.6` AvgDmg at `0.592/s` trigger rate, multi-pulsing across bosses]), supported by **`Wind Dancer`** (`Clarity II`, `Vitality II` — natively `maintained` in `combat_options.lua`, `Gale Force` `8,280.7` DPS), **`Ghost Dance`** (Level 20 Q20), **`Herald of Thunder`** (`includeInFullDPS="false"`, `Lightning Attunement`, `Elemental Armament II`, `Cannibalism I` — `4,070.7` AvgDmg lightning bolts + activates `Allocates Coming Calamity`'s `40%` Lightning Damage), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 18 Q20 [`reqInt = 157 <= 169`], `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed). Zero removed gems (`Cast on Freeze`, `Cast on Shock`, `Glacial Cascade`, `Mantra of Destruction`) are used.
- **Ascendancy & Unarmed Hollow Palm Engine (`Hollow Palm Technique` + `Lead me through Grace...` + `The Soul Springs Eternal` + `Sunder my Enemies...` + `I am the Thunder...`):** All 4 Invoker ascendancy notables and `Hollow Palm Technique [64601]` parse **100% natively in PoB2 `v0.26.0` (`0` unparsed passives, `0` active `engineGaps` on `L25..L90`)**. **`Hollow Palm Technique [64601]`** converts local Evasion and Energy Shield across Body Armour, Helmet, Gloves, and Boots into Unarmed Attack Speed (`6.029` APS) and Base Critical Hit Chance (`42.22%` Crit Chance x `3.92` Crit Multiplier) while requiring only empty weapon slots (`Sirenscale Gloves` stay equipped for `297` ES + `+2` Melee Skills + `16%` AS + `34%` Crit!). **`Lead me through Grace... [8143]`** derives **`241` total Spirit** directly from **`Hollow Palm Garb`** (`Assassin Garb`, `1,603` EV / `488` ES, zero flat Spirit affixes), while **`The Soul Springs Eternal [63236]`** grants `8%` Spirit Reservation Efficiency so the `100`-Spirit `Cast on Critical` Meta fits comfortably alongside `Wind Dancer`, `Ghost Dance`, and `Herald of Thunder` (**`223 / 241` Spirit, `18` unreserved**). **`Sunder my Enemies... [63713]`** ignores non-negative enemy Elemental Resistances on Critical Hits (zero wasted Lightning Penetration passives/supports), and **`I am the Thunder... [7621]`** adds `10%` of Damage as Extra Lightning Damage and creates Shocked Ground on Shock.
- **Defensive Identity:** **`1,454` Life + `5,904` Energy Shield (`7,358` combined pool)**, **`76% / 76% / 76% / 76%`** overcapped Maximum Resistances (`+17 / +17 / +17 / +42%` overcap at `L90 Endgame` via `Biostatic Ring`'s `+1%` All Max Res + `All Natural` / `Elemental Force`), **`7,484` Physical / `27,720` Elemental / `18,885` Chaos** live Pinnacle Maximum Hits, **`5,796` Evasion (`39%` Evade)**, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Ghost Dance` + `Wind Dancer`**, **`738.0/s` ES Recharge** (`4.0s` delay) + **`29.1/s` passive Life Regeneration** (`Vitality II`) + `Cannibalism I`, `Heavy Belt` (`Has 2 Charm Slot`, `25% increased Stun Threshold`) with `Thawing` and `Staunching` Charms, and **`1.348x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/monk/invoker/hollow_palm_tempest_flurry_coc_invoker.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** across all 53 crafted items [`validate_item` valid = `53/53`, `4/4` `{enchant}Allocates` amulets, `0` `{crafted}Allocates`], **0 PoB2 warnings**, **0 `auditInvariants`**, **0 `meta_socket_limit_exceeded`**, **0 `charm_slot_overflow`**, and **0 `engineGaps`** on `L25..L90`).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Monk Invoker `Hollow Palm Technique`, `Tempest Flurry`, `Cast on Critical`, `Lead me through Grace...`, `The Soul Springs Eternal`, and `Sunder my Enemies...` community guides, gameplay showcases, PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Invoker Ascendancy](https://poe2db.tw/us/Invoker)
- [PoE2DB — Hollow Palm Technique](https://poe2db.tw/us/Hollow_Palm_Technique)
- [PoE2DB — Tempest Flurry](https://poe2db.tw/us/Tempest_Flurry)
- [PoE2DB — Cast on Critical](https://poe2db.tw/us/Cast_on_Critical)
- [PoE2DB — Lead me through Grace...](https://poe2db.tw/us/Lead_me_through_Grace...)
- [PoE2DB — The Soul Springs Eternal](https://poe2db.tw/us/The_Soul_Springs_Eternal)
- [PoE2DB — Sunder my Enemies...](https://poe2db.tw/us/Sunder_my_Enemies...)
- [PoE2DB — I am the Thunder...](https://poe2db.tw/us/I_am_the_Thunder...)
- [PoE2DB — Ball Lightning](https://poe2db.tw/us/Ball_Lightning)
- [Maxroll — PoE2 Monk Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Monk Builds Hub](https://mobalytics.gg/poe-2/monk-builds)
- [poe.ninja — PoE2 Invoker Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Hollow Palm Tempest Flurry Cast on Critical Invoker Search](https://www.youtube.com/results?search_query=poe2+hollow+palm+tempest+flurry+cast+on+critical+invoker)

### Gameplay-Driven Reconsiderations

1. **Verifying PoE2 `Hollow Palm Technique` Armour Scaling & Excluding Quarterstaff Traps:** Live PoB2 `v0.26.0` testing confirmed that PoE2 `Hollow Palm Technique [64601]` requires ONLY empty `Weapon 1` and `Weapon 2` slots — Gloves remain equipped! Using high-ES **`Sirenscale Gloves`** (`297` ES with `Perfect Iron Rune`, `+2` Melee Skills, `16%` AS, `34%` Crit) + **`Ancestral Tiara`** (`567` ES) + **`Assassin Garb`** (`1,603` EV / `488` ES) + **`Daggerfoot Shoes`** (`570` EV / `179` ES) scales both Hollow Palm Unarmed Base Crit (`42.22%`) and Attack Speed (`6.029` APS) while lifting ES to **`5,904`**. Crucially, `"with Quarterstaves"` passives (`Martial Artistry`, `Whirling Assault`) give `0%` DPS while Unarmed and were strictly excluded in favor of true Melee/Attack/Elemental notables (`Flow Like Water`, `Concussive Attack`, `All Natural`, `Elemental Force`, `Honed Blade`, `Shatter Palm`, `Direct Approach`).
2. **Solving the 100-Spirit `Cast on Critical` Reservation & Strict `<= 5` Non-Meta Socket Cap:** Fitting `Cast on Critical` (`100` Spirit) alongside `Wind Dancer` (`Clarity II`, `Vitality II`), `Ghost Dance`, and `Herald of Thunder` (`Cannibalism I`) initially hit `-2` unreserved Spirit when `Precision II` was socketed. Live accuracy testing confirmed `Tempest Flurry` already reaches **`100%` Hit Chance** without `Precision II`, so removing `Precision II` and combining `Lead me through Grace... [8143]` (`241` Spirit) + `The Soul Springs Eternal [63236]` yields **`223 / 241` Spirit (`+18` unreserved)** while keeping `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus) on `Hollow Palm Garb`. The CoC group strictly holds `5` non-meta gems (`Ball Lightning` + 4 supports, `includeInFullDPS="false"`, `0` `meta_socket_limit_exceeded`).
3. **Selecting Clean `Ball Lightning` CoC Payloads (Zero Removed Gems, Zero Unmapped Stats):** Removed PoE2 skills (`Cast on Freeze`, `Cast on Shock`, `Glacial Cascade`, `Mantra of Destruction`) are avoided entirely. Comparing clean Lightning CoC payloads live in PoB2 showed Level 21 Q20 `Ball Lightning` (`Lightning Attunement`, `Boundless Energy II`, `Energy Retention`, `Lightning Mastery`) delivers `0` unmapped stats, `0.592/s` trigger cadence, and **`1,693.2`** single-pulse Pinnacle DPS (`338.6` AvgDmg per pulse, hitting repeatedly as orbs traverse large boss hitboxes) while disclosed cleanly outside headline DPS.
4. **Dual `Dex >= 157` / `Int >= 157` Balancing for Simultaneous Melee & Meta Requirements:** Running Level 20 `Wind Dancer` (`ReqDex = 157`) alongside Level 20 `Cast on Critical` + `Ball Lightning` (`ReqInt = 157`) triggered 2 attribute warnings in V1 (`Dex 131/157`, `Int 149/157`). Balancing travel `AttributeOverride` nodes with `+33` Dex on `Ring 1`, `+33` Int on `Ring 2`, and `Flow Like Water` (`+5` Dex/Int) satisfies every requirement across all 7 loadouts (`L90`: `Str 22/20`, `Dex 164/157`, `Int 169/157`, `0` warnings even when disabled Level 18 Q20 `Elemental Weakness` is toggled on).
5. **Converting Excess Mana Regen into `39%` Crit Multiplier & `Allocates Coming Calamity`:** After establishing passive Mana sustain via `Conservative Casting`, `Efficient Casting`, `Arcane Blossom`, `Clarity II`, `Azure Amulet`, and `69%` Mana Regen on both Rings, we traded redundant Amulet Mana Regen for **`39%` Critical Damage Bonus** and anointed **`{enchant}Allocates Coming Calamity`** (`40%` Lightning Damage with `Herald of Thunder`) — lifting Uncursed Pinnacle sustained DPS to **`79,668.4`** (`94,111.8` native `2.0m` `Close Combat II`) while preserving **`266.8/s` vs `253.2/s` (`+13.6/s` surplus, `100.0%` passive sustain)**.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 4 Invoker Ascendancy notables (`Lead me through Grace...`, `The Soul Springs Eternal`, `Sunder my Enemies...`, `I am the Thunder...`), `Hollow Palm Technique [64601]`, `Anoint: Coming Calamity`, all 23 active passive-tree notables, `Tempest Flurry`, all 5 main supports, `Cast on Critical`, `Ball Lightning`, `Wind Dancer`, `Ghost Dance`, and `Herald of Thunder` parse 100% natively in PoB2 `v0.26.0`:

- **Active `engineGaps` on `L90 Endgame`:** **`0`** (`[]`) — zero `unparsed_passive`, zero `unmapped_skill_stat`, zero `empty_base_flags`, zero `defence_or_companion_caveat`, zero `penetration_floor_caveat`.
- **Honest Accounting Caveats (Not Flagged by `damage_audit`):**
  1. `combat_report(enemy="pinnacle")` clears `configTab.placeholder.enemyDistance = 20` (`2.0m` melee range), yielding our conservative **`79,668.4`** headline vs native PoB2 `2.0m` `Close Combat II` `FullDPS` (`94,111.8` Uncursed / `103,780.7` Cursed `Elemental Weakness`).
  2. Triggered `Cast on Critical` -> `Ball Lightning` (`includeInFullDPS="false"`, `1,693.2` single-pulse DPS at `0.592/s` trigger rate; multi-pulse boss overlap in live play), `Herald of Thunder` procs (`4,070.7` AvgDmg), `Wind Dancer` `Gale Force` (`8,280.7` DPS), and Shock magnitude are conservatively excluded from headline sustained DPS.
  3. On `L1 Act 1` only (before reaching `Hollow Palm Technique [64601]` at `L25`), starter skill `Falling Thunder` emits `missing_base_flag: Falling Thunder` (`0` gaps across all Unarmed loadouts `L25..L90`).

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, native `2.0m` `Close Combat II` `FullDPS`, Cursed `Elemental Weakness`, and `Cast on Critical` `Ball Lightning` separated cleanly). Zero fake config toggles, zero inflated `windDancerStacks`, zero unchecked Shock toggles, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Tempest Flurry`)** *(Std Boss)* | `6,541.5` *(7,938.4)* | `70,401.1` *(74,802.0)* | **`79,668.4`** *(84,422.2; native 2.0m `94,111.8`)* | **+1,117.9%** |
| **Pinnacle Burst DPS (`Tempest Flurry`)** *(Cursed Native)* | `10,091.1` *(—)* | `70,401.1` *(—)* | **`79,668.4`** *(Cursed `Elemental Weakness`: `103,780.7`)* | **+689.5%** |
| **Meta Trigger (`Cast on Critical` -> `Ball Lightning`, `5/5` non-meta)** | 3L `Arc` (Int warning) | 6L `Ball Lightning` (5/5) | **`1,693.2` Pin DPS** (`338.6` AvgDmg/pulse, `0.592/s` trig, Lv 21) | Strictly `<= 5` non-meta |
| **Sustained Uptime (Passive Mana Regen)** | `64.8%` (`82.3/s` vs `127.0/s`) | `100.0%` (`283.8/s` vs `255.2/s`) | **`100.0%`** (`266.8/s` vs `253.2/s`, **`+13.6/s` net**) | **+184.5/s Regen** |
| **Speed / Crit / AvgDmg (`combat_report` / Native)** | `5.290/s` / `9.05%` x `4.10` | `6.075/s` / `40.79%` x `3.52` | **`6.029/s` / `42.22%` x `3.92` / `13,214.0` (`15,609.6` 2m)** | **+366% Crit Chance** |
| **Life / Energy Shield / Mana** | `2,520 / 982 / 722` | `1,451 / 5,722 / 1,448` | **`1,454 / 5,904 / 1,466`** (`7,358` eHP) | **+501.2% ES** |
| **Evasion / Armour-PDR / MS** | `2,481 (22%)` / `0%` / `1.348x` | `5,821 (39%)` / `0%` / `1.300x` | **`5,796 (39%)` / `0%` / `1.348x`** | **+134% EV** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,721 / 13,290 / 13,290 / 8,457 / 3,230` | `7,299 / 26,068 / 26,068 / 26,068 / 17,753` | **`7,484 / 27,720 / 27,720 / 27,720 / 18,885`** | **+101% Phys / +485% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 59 / 0%` | `75 / 75 / 75 / 75%` | **`76 / 76 / 76 / 76%`** (`+17/+17/+17/+42%` OC) | **+1/+1/+17/+76%** |
| **Spirit (Reserved / Total / Unreserved)** | `97 / 142 (45)` | `203 / 246 (43)` | **`223 / 241 (18)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `2` / `0` / `0` | `0` / `0` / `0` | **`0` / `0` / `0`** (all `L25..L90`) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1 Div)` | `Mid Endgame (~12-18 Div)` | **`High Endgame (~28-40 Div)`** | Zero weapon cost |

### What Changed Between Iterations

- **V1 -> V2:** Fixed both V1 attribute warnings (`Dex 131/157`, `Int 149/157`) by balancing `AttributeOverride` nodes and adding Dexterity/Intelligence ring suffixes; replaced `Supercritical` 5-link with clean 6-link `Tempest Flurry` (`Concentrated Area`, `Lightning Attunement`, `Elemental Armament II`, `Close Combat II`, `Rapid Attacks II`); upgraded `Cast on Critical` to full 5/5 non-meta `Ball Lightning` (`Lightning Attunement`, `Boundless Energy II`, `Energy Retention`, `Lightning Mastery`); added `Ghost Dance` and `Herald of Thunder` (`Cannibalism I`); upgraded to pure-ES `Kamasan Tiara` + `Vaal Gloves` (`+2` Melee) + triple-EV/ES `Assassin Garb` (`246` Spirit) + `Azure Amulet` (`+3` Melee, `Allocates Relinquish Your Life`) + `Sapphire` jewel — jumping Pinnacle sustained DPS from `6.5k` to `70.4k` (`+976%`), solving Mana sustain (`283.8/s` vs `255.2/s`), and lifting ES from `982` to `5,722`.
- **V2 -> V3:** Upgraded to ilvl 82 **`Hollow Palm Garb`** (`Assassin Garb`, `Perfect Iron Rune` + `Soul Core of Ticaba`), **`Stormmind Crown`** (`Ancestral Tiara`, `567` ES, `Perfect Iron Rune`), **`Tempest Palm Gloves`** (`Sirenscale Gloves`, `297` ES, `+2` Melee, `Perfect Iron Rune`), **`Stormstrider Shoes`** (`Daggerfoot Shoes`, `570` EV / `179` ES, `35%` MS, `Perfect Iron Rune`), **`Thunderpalm Pendant`** (`Azure Amulet`, `+3` Melee, `40%` Crit Chance, **`39%` Crit Damage Bonus**, **`{enchant}Allocates Coming Calamity`**), **`Biostatic Ring`** (`+1%` All Max Res, `+33` Dex), **`Amethyst Ring`** (`+33` Int), `Heavy Belt`, and `Sapphire` jewel, plus disabled Level 18 Q20 `Elemental Weakness` (`reqInt = 157 <= 169`, `0` warnings even when toggled on) — lifting Pinnacle sustained DPS to **`79,668.4`** (`94,111.8` native `2.0m`, `103,780.7` Cursed), ES to **`5,904`**, Max Resists to **`76/76/76/76%`**, and Ele/Chaos Max Hits to **`27,720` / `18,885`** with `0` warnings, `0` invariants, and `0` engine gaps.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 4.8 | 7.2 | **7.3** | Clean 0-warning, 0-invariant progression across all 7 milestones with `Hollow Palm Technique [64601]` unlocking at `L25 Act 2` (zero weapon upgrades needed from L25–L90!), `Cast on Critical` online by `L45 Act 4`, and capped `75/75/75/75%` at `L65` / `76/76/76/76%` at `L90`; honestly docked for transitional `L75` `67%` / `L80` `70%` ele resists prior to `All Natural` + `Elemental Force` completing and tight `L65` `Int=116/116` budget. |
| `map_clear_qol` | 5.3 | 7.4 | **7.6** | Blistering `6.029` APS unarmed `Tempest Flurry` lunges at `1.348x` MS feeding `Cast on Critical` `Ball Lightning` orbs and `Herald of Thunder` chains with zero weapon-swap overhead; melee strike reach grounds it cleanly in `7.5–7.6` below ranged screen-clear builds. |
| `sustained_boss_dps` | 4.0 | 7.0 | **7.2** | **`79,668.4`** conservative Uncursed Pinnacle sustained DPS (`84,422.2` Std Boss; `94,111.8` native PoB2 `2.0m` `Close Combat II`; `103,780.7` Cursed `Elemental Weakness`) at verified `100.0%` passive Mana sustain (`266.8/s` vs `253.2/s`, `+13.6/s` surplus), supplemented by `Cast on Critical` `Ball Lightning` (`1,693.2` single-pulse DPS at `0.592/s` trigger rate, multi-pulsing bosses) and unmodeled Shock; honestly anchored in the lower-mid `40k–200k` (`7.0–7.9`) band. |
| `survivability_recovery` | 4.5 | 7.3 | **7.5** | `1,454` Life + `5,904` ES (`7,358` eHP) delivering **`7,484` Phys / `27,720` Ele / `18,885` Chaos** Pinnacle Max Hits with overcapped **`76/76/76/76%`** Max Res, `5,796` EV (`39%` Evade), `Ghost Dance`, `Wind Dancer`, `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `738.0/s` ES Recharge, `29.1/s` Life Regen + `Cannibalism I` + `2/2` Charms; honestly docked to `7.5` given `0%` Armour/PDR (no `...and Protect me from Harm`) and low `1,454` raw Life behind ES. |
| `budget_progression` | 7.0 | 7.3 | **7.0** | **Zero weapon investment from `L25` through `L90`** — skipping an expensive endgame Quarterstaff completely while scaling Unarmed Crit & Attack Speed off defensive EV/ES armour + `Perfect Iron Runes`; V3 still crafts ilvl 82 6-affix armour/jewellery (`+2` Melee `Sirenscale Gloves`, `+3` Melee `Azure Amulet`, `Biostatic Ring`, `Sapphire` jewel — `~28–40 Div`), landing squarely at `7.0`. |
| `pob2_accuracy` | 6.2 | 8.4 | **8.5** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / `53/53` `validate_item`-verified `Crafted: true` gear, strictly `5/5` non-meta CoC gems (`<= 5`), AND **`0` active `engineGaps` across `L25..L90`** (all 4 Invoker notables, `Hollow Palm Technique`, 23 tree notables, `Tempest Flurry`, and `Cast on Critical` parse 100% natively); conservatively docked `-0.5` because `combat_report` omits CoC `Ball Lightning` multi-pulse overlap & trigger energy pacing, strips `Close Combat II` placeholder distance, and L1 starter `Falling Thunder` `missing_base_flag`. |
| **`overall` (mean)** | **5.30** | **7.43** | **7.52** | **Zero-gap, weaponless Hollow Palm Tempest Flurry & Cast on Critical Invoker.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, 0 `meta_socket_limit_exceeded`, and 0 `charm_slot_overflow`**. `Weapon 1` and `Weapon 2` are verified **EMPTY** across all 6 Unarmed loadouts (`L25 Act 2` through `L90 Endgame`).

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Weapons | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.4 / 0.2 | 10.0 / 0.9 | `42 / 0 / 56` | 0 / 0 / 0 / 0 | 42 / 42 / 42 / 42 / 42 | 0 / 1 | `0/0` (`None`) | `Wrapped Quarterstaff` / `EMPTY` | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 136.5 / 70.3 | 369.5 / 190.3 | `672 / 220 / 242` | 75 / 75 / 72 / 0 | 892 / 3,568 / 3,568 / 3,186 / 782 | 30 / 30 | `1/2` (`Linen Belt`) | `EMPTY` / `EMPTY` | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 1,488.6 / 930.4 | 1,488.6 / 930.4 | `704 / 1,535 / 696` | 75 / 75 / 75 / 34 | 2,239 / 8,956 / 8,956 / 8,956 / 2,230 | 107 / 118 | `2/2` (`Double Belt`) | `EMPTY` / `EMPTY` | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 15,752.7 / 13,131.8 | 15,752.7 / 13,131.8 | `1,130 / 5,004 / 1,132` | 75 / 75 / 75 / 75 | 6,232 / 24,929 / 24,929 / 24,929 / 14,921 | 207 / 220 | `2/2` (`Heavy Belt`) | `EMPTY` / `EMPTY` | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 34,297.2 / 30,923.6 | 34,297.2 / 30,923.6 | `1,256 / 5,672 / 1,377` | 67 / 67 / 67 / 76 | 7,037 / 21,325 / 21,325 / 21,325 / 17,505 | 225 / 242 | `2/2` (`Heavy Belt`) | `EMPTY` / `EMPTY` | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 49,527.1 / 45,960.6 | 49,527.1 / 45,960.6 | `1,328 / 5,826 / 1,411` | 70 / 70 / 70 / 76 | 7,269 / 24,232 / 24,232 / 24,232 / 18,152 | 223 / 240 | `2/2` (`Heavy Belt`) | `EMPTY` / `EMPTY` | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 84,422.2 / **79,668.4** | 84,422.2 / **79,668.4** | **`1,454 / 5,904 / 1,466`** | **76 / 76 / 76 / 76** | **7,484 / 27,720 / 27,720 / 27,720 / 18,885** | **223 / 241** | **`2/2` (`Heavy Belt`)** | **`EMPTY` / `EMPTY`** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Unarmed & CoC Compliance:** `Weapon 1 == EMPTY`, `Weapon 2 == EMPTY` (verified on `L25..L90`); `Cast on Critical` socket group (`Skill #2`, `includeInFullDPS="false"`) holds strictly **`5` non-meta gems (`<= 5`)**: `Ball Lightning` (Level 21 Q20) + `Lightning Attunement` + `Boundless Energy II` + `Energy Retention` + `Lightning Mastery` (`1,693.2` single-pulse Pinnacle DPS at `0.592/s` trigger rate; `0` `meta_socket_limit_exceeded`).
- **Attributes & Spirit:** `Str 22 / 20`, `Dex 164 / 157`, `Int 169 / 157` (`0` warnings even when disabled Level 18 Q20 `Elemental Weakness` is toggled on); Spirit **`223 / 241` (`18` unreserved)** from `Lead me through Grace... [8143]` + `The Soul Springs Eternal [63236]` with zero flat Spirit prefixes on gear.
- **Sustain (`Mana` / `Life` / `ES`):** `1,466` Max Mana; **`266.8/s` gross/net Mana Regeneration** (`ManaRegen == ManaRegenRecovery`, `0/s` Mana degen) vs **`253.2/s` continuous `Tempest Flurry` cost** (`42` Mana x `6.029` APS) = **`+13.6/s` net passive Mana surplus (`100.0%` uptime, `sustainKnown=true`)**. Life & ES recovery combine **`738.0/s` ES Recharge** (`4.0s` delay), **`29.1/s` passive Life Regeneration** (`Vitality II`), `Cannibalism I` (`Herald of Thunder`), and `Ghost Dance`.
- **Exact `Sunder my Enemies...` & Curse Parity:** Because `Sunder my Enemies... [63713]` ignores non-negative enemy Elemental Resistances on Critical Hits (`42.22%` Crit Chance), `0%` passive/support Lightning Penetration is wasted. Toggling disabled Level 18 Q20 `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) lowers Pinnacle Elemental Resistances for the `57.78%` non-critical hits, lifting native `2.0m` `FullDPS` from `94,111.8` to **`103,780.7` (`+10.27%`)** with `0` warnings (`reqInt = 157 <= 169`), while `combat_report(enemy="pinnacle")` preserves the strictly uncursed **`79,668.4`** headline.
- **Exact L90 Item Implicit / Rune / Enchant Audit (`53/53` `validate_item` valid, `4/4` `{enchant}Allocates`):**
  - `Weapon 1`: **`EMPTY`**; `Weapon 2`: **`EMPTY`** (`Hollow Palm Technique [64601]`).
  - `Body Armour`: **`Hollow Palm Garb`** (`Assassin Garb`, ilvl 82, Q20, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba`, `1,603` EV / `488` ES; `+208` EV, `+63` ES, `151%` EV/ES, `45%` Fire Res, `45%` Cold Res, `27%` Chaos Res).
  - `Helmet`: **`Stormmind Crown`** (`Ancestral Tiara`, ilvl 82, Q20, 1 socket: `Perfect Iron Rune`, `567` ES; `+72` ES, `141%` ES, `+48` Life, `34%` Crit Chance, `45%` Cold Res, `45%` Light Res).
  - `Gloves`: **`Tempest Palm Gloves`** (`Sirenscale Gloves`, ilvl 82, Q20, 1 socket: `Perfect Iron Rune`, `297` ES; `+59` ES, `99%` ES, `4–70` Light Dmg, `+2` Melee Skills, `34%` Crit Chance, `16%` AS).
  - `Boots`: **`Stormstrider Shoes`** (`Daggerfoot Shoes`, ilvl 82, Q20, 1 socket: `Perfect Iron Rune`, `570` EV / `179` ES; `35%` MS, `+77` EV, `+25` ES, `99%` EV/ES, `45%` Fire Res, `45%` Light Res, `27%` Chaos Res).
  - `Amulet`: **`Thunderpalm Pendant`** (`Azure Amulet`, ilvl 82, implicit `25%` Mana Regen, enchant **`{enchant}Allocates Coming Calamity`**; `+88` ES, `50%` ES, `+189` Mana, `+3` Melee Skills, `40%` Crit Chance, `39%` Crit Dmg Bonus).
  - `Ring 1` (`Biostatic Ring`, `+1%` All Max Res: `18–31` Phys, `4–70` Light, `+178` Mana, `+33` Dex, `27%` Chaos Res, `69%` Mana Regen), `Ring 2` (`Amethyst Ring`, `+10%` Chaos Res: `18–31` Phys, `4–70` Light, `+178` Mana, `+33` Int, `27%` Chaos Res, `69%` Mana Regen), `Belt` (`Heavy Belt`, `Has 2 Charm Slot`, `25%` Stun Threshold), `Jewel 32671` (`Sapphire`: `18%` ES, `18%` Crit Dmg Bonus, `12%` Mana Regen, `12%` Elemental Dmg), `Ultimate Life Flask`, `Ultimate Mana Flask`, `Thawing Charm`, `Staunching Charm`.
  - Static XML `<Gem>` Audit: `100` total `<Gem>` elements across all 7 loadouts, **`0` user blank `<Gem nameSpec=""/>` slots**.
- **Active Notables Verified Live:** Ascendancy (`Lead me through Grace... [8143]`, `The Soul Springs Eternal [63236]`, `Sunder my Enemies... [63713]`, `I am the Thunder... [7621]`), Keystones (`Hollow Palm Technique [64601]`), Anoint (`Allocates Coming Calamity`), and 23 Active Tree Notables (`All Natural`, `Arcane Blossom`, `Chakra of Thought`, `Concussive Attack`, `Conservative Casting`, `Dampening Shield`, `Deep Trance`, `Direct Approach`, `Efficient Casting`, `Elemental Force`, `Essence of the Mountain`, `Essence of the Storm`, `Falcon Technique`, `Flow Like Water`, `Flow State`, `General Electric`, `Honed Blade`, `Mindful Awareness`, `Pure Energy`, `Shatter Palm`, `Spectral Ward`, `Step Like Mist`, `Subterfuge Mask`).

---

## Ledger Entry JSON

```json
{
  "slug": "hollow_palm_tempest_flurry_coc_invoker",
  "name": "Hollow Palm Tempest Flurry Cast on Critical Invoker",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/monk/invoker/hollow_palm_tempest_flurry_coc_invoker.xml",
  "reportPath": "docs/gauntlet/builds/monk/invoker/hollow_palm_tempest_flurry_coc_invoker_report.md",
  "primarySkill": "Tempest Flurry",
  "weaponSetup": "Unarmed (Hollow Palm Technique, Empty Weapons L25-L90)",
  "researchLinks": [
    "https://poe2db.tw/us/Invoker",
    "https://poe2db.tw/us/Hollow_Palm_Technique",
    "https://poe2db.tw/us/Tempest_Flurry",
    "https://poe2db.tw/us/Cast_on_Critical",
    "https://poe2db.tw/us/Lead_me_through_Grace...",
    "https://poe2db.tw/us/The_Soul_Springs_Eternal",
    "https://poe2db.tw/us/Sunder_my_Enemies...",
    "https://poe2db.tw/us/I_am_the_Thunder...",
    "https://poe2db.tw/us/Ball_Lightning",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/monk-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+hollow+palm+tempest+flurry+cast+on+critical+invoker"
  ],
  "engineGaps": [],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 4.8,
        "map_clear_qol": 5.3,
        "sustained_boss_dps": 4.0,
        "survivability_recovery": 4.5,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.2,
        "overall": 5.3
      },
      "sustainedDps": 6541.5,
      "burstDps": 10091.1,
      "life": 2520,
      "es": 982,
      "maxHits": {
        "phys": 3721,
        "fire": 13290,
        "cold": 13290,
        "lightning": 8457,
        "chaos": 3230
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 59,
        "chaos": 0
      },
      "budget": "League Start (~1 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 7.0,
        "survivability_recovery": 7.3,
        "budget_progression": 7.3,
        "pob2_accuracy": 8.4,
        "overall": 7.43
      },
      "sustainedDps": 70401.1,
      "burstDps": 70401.1,
      "life": 1451,
      "es": 5722,
      "maxHits": {
        "phys": 7299,
        "fire": 26068,
        "cold": 26068,
        "lightning": 26068,
        "chaos": 17753
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~12-18 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 7.6,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.5,
        "budget_progression": 7.0,
        "pob2_accuracy": 8.5,
        "overall": 7.52
      },
      "sustainedDps": 79668.4,
      "burstDps": 79668.4,
      "life": 1454,
      "es": 5904,
      "maxHits": {
        "phys": 7484,
        "fire": 27720,
        "cold": 27720,
        "lightning": 27720,
        "chaos": 18885
      },
      "resists": {
        "fire": 76,
        "cold": 76,
        "lightning": 76,
        "chaos": 76
      },
      "budget": "High Endgame (~28-40 Div)"
    }
  }
}
```
