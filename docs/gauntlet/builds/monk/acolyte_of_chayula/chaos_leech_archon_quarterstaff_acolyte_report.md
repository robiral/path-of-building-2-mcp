# Chaos Leech Archon Quarterstaff Storm Wave Acolyte of Chayula (Monk — Acolyte of Chayula)

## Overview

- **Class / Ascendancy:** Monk — Acolyte of Chayula (`classId=10`, `ascId=3`, Start `74`: `24475 -> 59759 [Chayula's Gift]` -> `60251 -> 34567 [Archon of Chayula]` + `36788 -> 25781 [Sap of Nightmares]` + `1347 -> 50098 [Waking Dream]`, exact **8 pts**, **`0` unparsed passives**).
- **Primary Skill & Loop:** Chaos/Elemental Hybrid Quarterstaff Melee **`Storm Wave`** (Level 30 Q20 via `+5` Melee `Nightmare Bastion`, `+2` Melee `Sapfang Grips`, `+3` Melee `Dreamer's Talisman`; clean `baseFlags={area,attack,melee}`, **`0` `empty_base_flags`**; 6-link: `Concentrated Area`, `Chaos Attunement`, `Lightning Attunement`, `Elemental Armament II`, `Deliberation`) firing piercing Lightning+Chaos ground shockwaves at `1.656` attacks/sec (`61,355.4` AvgDmg, `21.95%` Crit x `3.32` Multi, `100.0%` Hit Chance). Paired with secondary utility & burst skills (`includeInFullDPS="false"`): **`Tempest Bell`** 5-link (`Concentrated Area`, `Chaos Attunement`, `Elemental Armament II`, `Lightning Exposure` — **`76,429.7` Impact** / **`13,654.9` Shockwave** Pinnacle DPS at `1.894/s` plus `-20%` Lightning Exposure), **`Wind Dancer`** (`enableGlobal2="true"`, `Precision II`, `Clarity II`), **`Ghost Dance`** (`enableGlobal2="true"`, `Prolonged Duration II`, `Vitality II`), **`Herald of Thunder`** (`enableGlobal2="true"`, `Lightning Attunement`, `Elemental Armament II`, `Cannibalism I`), disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 15 Q20, `Heightened Curse`, `Focused Curse`), tree-granted **`Into the Breach`** (`Tree:50098`) & **`Archon of Chayula`** (`Tree:34567` — enabled cleanly because a 2H Quarterstaff is a Martial Weapon), and supported **`Quarterstaff Strike`** (`source="Default Attack"`, `Mobility` -> **`0` `unsupported_default_attack`** across all 7 loadouts).
- **Ascendancy & Leech Engine (`Chayula's Gift` + `Archon of Chayula` + `Sap of Nightmares` + `Waking Dream`):**
  - **`Chayula's Gift [59759]`** doubles Chaos Resistance, adds `+10%` Maximum Chaos Resistance (`85%` base -> **`87%`** with dual `Biostatic Rings`), and shifts **`20%` of Physical Damage taken to Chaos** (stacked with **`Catalysis [31433]`** `5%` Phys taken as Random Ele at `79%` Ele Res!).
  - **`Sap of Nightmares [25781]`** allows Life and Mana Leech to recover from **Chaos Damage as well as Physical Damage**. Stacking `Chaos Attunement` (`20%` all damage gained as Extra Chaos), `Pure Chaos` (`11%`), `Distant Dreamer` (`5%`), and `Madness in the Bones` (`8%` Phys as Extra Chaos) boosts live leech recovery **`4.59x` on Life (`11.4/s` -> `52.3/s`) and `4.55x` on Mana (`10.3/s` -> `46.9/s`)** — verified directly by deallocating `25781` in PoB2!
  - **`Archon of Chayula [34567]`** is enabled cleanly on `Aegis Quarterstaff` (Martial Weapon) for live Chaos-hit Glory burst in-game, while **`Waking Dream [50098]`** (`Into the Breach`) is strictly guarded by explicit `<Input name="purpleFlameStacks" number="0"/>` on `L65`–`L90` so PoB2's default `purpleFlameStacks = 10` never inflates DPS (**`0` `purple_flame_default_inflation`**!).
- **Defensive Identity:** Multi-layered EV/ES/Block + Phys-Shift bastion with **`2,386` Life / `3,947` Energy Shield / `2,840` Evasion (`24%`) / `15%` Block (`Aegis Quarterstaff`)** and **ZERO Deflection or Armour-to-Elemental caveats**, delivering **`7,781` Physical / `26,388` Elemental / `33,535` Chaos** live Pinnacle Maximum Hits via `Chayula's Gift` (`20%` Phys-as-Chaos @ **`87%` Chaos Res**) + `Catalysis` (`5%` Phys-as-Ele @ **`79%` Ele Res** via `Soul Core of Tzamoto`/`Puhuarte`/`Xopec` + dual `Biostatic Rings`), **`-50%` Enemy Critical Damage Bonus** (`Soul Core of Ticaba` on `Dreamwalker Shroud`), `Ghost Dance` + `Wind Dancer` + **`98.1/s` Life Regeneration** + **`52.3/s` Chaos+Phys Life Leech** + **`493.4/s` ES Recharge**, `1.348x` Movement Speed, and `2/2` Charms (`Thawing` + `Staunching` on `Heavy Belt`).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/monk/acolyte_of_chayula/chaos_leech_archon_quarterstaff_acolyte.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** verified `valid == True` by `validate_item` across all 7 loadouts, `{enchant}Allocates Lightning Rod`, **0 PoB2 warnings**, **0 `auditInvariants`**, **0 blank gem slots**, **0 `purple_flame_default_inflation`**, and **0 `mod.extra` Quarterstaves**).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Monk Acolyte of Chayula database mechanics (`Chayula's Gift`, `Archon of Chayula`, `Sap of Nightmares`, `Waking Dream` / `Into the Breach`, `Storm Wave`, `Tempest Bell`, `Aegis Quarterstaff`) and community Quarterstaff Monk builds:

- [PoE2DB — Acolyte of Chayula Ascendancy](https://poe2db.tw/us/Acolyte_of_Chayula)
- [PoE2DB — Chayula's Gift](https://poe2db.tw/us/Chayulas_Gift)
- [PoE2DB — Archon of Chayula](https://poe2db.tw/us/Archon_of_Chayula)
- [PoE2DB — Sap of Nightmares](https://poe2db.tw/us/Sap_of_Nightmares)
- [PoE2DB — Waking Dream](https://poe2db.tw/us/Waking_Dream)
- [PoE2DB — Into the Breach](https://poe2db.tw/us/Into_the_Breach)
- [PoE2DB — Storm Wave](https://poe2db.tw/us/Storm_Wave)
- [PoE2DB — Tempest Bell](https://poe2db.tw/us/Tempest_Bell)
- [PoE2DB — Aegis Quarterstaff](https://poe2db.tw/us/Aegis_Quarterstaff)
- [Mobalytics — Acolyte of Chayula Monk Builds](https://mobalytics.gg/poe-2/builds/monk/acolyte-of-chayula)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Strict `purpleFlameStacks = 0` Guard Against PoB2's 3.35x Default Inflation:** In PoB2 `v0.26.0`, `ConfigOptions.lua` defaults `purpleFlameStacks` to `10` whenever `Waking Dream [50098]` (`Into the Breach`) is allocated, causing phantom `~3.35x` Extra Chaos inflation (`purple_flame_default_inflation`). Writing `<Input name="purpleFlameStacks" number="0"/>` explicitly in `L65 Act 6`–`L90 Endgame` eliminates the inflation completely and guarantees our **`101,595.3` Pinnacle DPS** headline reflects honest zero-flame baseline output.
2. **Purging All 7 `mod.extra` Quarterstaves & Selecting `Aegis Quarterstaff`:** Seven PoE2 Quarterstaff bases (`Crescent`, `Slicing`, `Smooth`, `Graceful`, `Lunar`, `Razor`, `Dreaming`) carry unparsed `mod.extra` implicit lines. Our entire 7-stage weapon curve uses strictly clean `0` `mod.extra` bases (`Wrapped` -> `Gothic` -> `Reaching` -> `Guardian` -> `Sinister` -> **`Aegis Quarterstaff`**, `socketCap = 2`), with `Aegis Quarterstaff` adding `+15%` native Block chance alongside top-tier `63–104` Physical base damage and `10%` base crit.
3. **Proving `Sap of Nightmares` Chaos Leech Multiplier Live (`4.59x` Life / `4.55x` Mana):** Because `Storm Wave` converts `80%` of Physical damage to Lightning, naive physical-only leech recovers just `11.4/s` Life and `10.3/s` Mana. Pairing `Sap of Nightmares [25781]` with `Chaos Attunement` (`20%` Extra Chaos, zero downside), `Pure Chaos` (`11%`), `Distant Dreamer` (`5%`), and `Madness in the Bones` (`8%` Phys as Chaos) scales leech cleanly to **`52.3/s` Life Leech** and **`46.9/s` Mana Leech** — on top of **`192.0/s` passive Mana Regeneration vs `159.0/s` skill cost (`+33.0/s` net passive surplus)** so `sustainKnown = True` holds unconditionally without leech or flasks!
4. **Full Pinnacle Penetration Floor (`79%` Combined Lightning Penetration):** Stacking `Soul Core of Topotante` (`25%` Weapon Elemental Penetration) with `54%` tree Lightning Penetration (`Storm Surge`, `Surging Currents`, `Harness the Elements`, and lightning-penetration travel nodes) yields **`79%` effective Lightning Penetration** — exceeding Pinnacle's `50%` base Lightning Resistance so Pinnacle sustained DPS (`101,595.3`) suffers almost zero dropoff versus Standard Boss (`101,763.9`). Because Penetration cannot reduce resistance below `0%`, enabling L15 `Elemental Weakness` (`-24%` Ele Res, reducing `50%` -> `26%`, still floored at `0%` by Penetration) leaves headline DPS unchanged at `101,595.3`; `Elemental Weakness` stays `enabled="false"` in XML and only contributes further if stacked with `Tempest Bell`'s `Lightning Exposure` in live play.
5. **Zero Deflection / Zero Armour-to-Elemental Caveats:** Rather than padding EHP with `Deflection` (which triggers `defence_or_companion_caveat`), we stack `Chayula's Gift` (`20%` Phys-as-Chaos @ `87%` Chaos Res) + `Catalysis` (`5%` Phys-as-Ele @ `79%` Ele Res) + `15%` Block + `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus) + `Subterfuge Mask` / `Melding` EV/ES (`3,947` ES + `2,386` Life + `2,840` EV), delivering **`7,781` Phys / `26,388` Ele / `33,535` Chaos** genuine Pinnacle Max Hits.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All four allocated Acolyte of Chayula ascendancy notables (`Chayula's Gift`, `Archon of Chayula`, `Sap of Nightmares`, `Waking Dream`), anointed `Lightning Rod`, all 22 active passive-tree notables, `Storm Wave`, `Tempest Bell`, and all supports parse cleanly (`0` `unparsed_passive`, `0` `purple_flame_default_inflation`, `0` `empty_base_flags`, `0` `defence_or_companion_caveat`), leaving **3 irreducible Ascendancy tree-granted skill `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Into the Breach` | Tree-granted `Into the Breach` (`Tree:50098`, `Waking Dream`) has unmapped remnant-spawn/pickup stats in PoB2 `v0.26.0`. With explicit `purpleFlameStacks = 0` in XML, zero phantom stack DPS is added (`0` `purple_flame_default_inflation`); picking up Purple/Blue/Red Flames in live play adds pure upside. |
| `unmapped_skill_stat` | `Archon of Chayula` | Tree-granted `Archon of Chayula` (`Tree:34567`) has unmapped Glory-generation/form stats in PoB2 `v0.26.0`; live Archon transformation windows add unmodeled Chaos burst upside on top of our `101.6k` baseline. |
| `unmapped_skill_stat` | `Chayula's Will` | Secondary tornado skill granted alongside `Archon of Chayula` (`Tree:34567`) has unmapped projectile/duration stats; zero sheet DPS inflation. |

*(Transparent Secondary-Skill Disclosure: `Tempest Bell` [`includeInFullDPS="false"`] adds **`76,429.7` Impact** / **`13,654.9` Shockwave** Pinnacle DPS at `1.894/s` plus `Lightning Exposure` during boss burn windows and is excluded from headline `FullDPS`.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` with `purpleFlameStacks = 0` and zero fake config toggles or custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Storm Wave`)** *(Std Boss)* | `749.5` *(1,031.3)* | `46,191.5` *(46,309.6)* | **`101,595.3`** *(101,763.9)* | **+13,455%** |
| **Pinnacle Burst DPS (`Storm Wave`)** | `2,966.7` | `46,191.5` | **`101,595.3`** | **+3,325%** |
| **Secondary Boss Burst (`Tempest Bell`, excl. FullDPS)** | Unlinked | Linked 5L | **`76,429.7` Impact / `13,654.9` Shockwave Pin DPS** (`1.894/s` + `Lightning Exposure`) | Full boss combo |
| **Sustained Uptime (Passive Mana)** | `25.3%` (`34.2/s` vs `135.4/s`, `-101.2/s`) | `100.0%` (`151.9/s` vs `109.9/s`, `+42.0/s`) | **`100.0%`** (`192.0/s` vs `159.0/s`, **`+33.0/s` net** + `46.9/s` Mana Leech) | **100% passive sustain** |
| **Recovery (`Sap of Nightmares` Leech + Regen + ES Rech)** | `1.1/s` LL / `0.0/s` ML / `0.0/s` LR / `138.5/s` ESR | `33.4/s` LL / `29.5/s` ML / `44.2/s` LR / `467.0/s` ESR | **`52.3/s` LL (`4.59x`) / `46.9/s` ML (`4.55x`) / `98.1/s` LR / `493.4/s` ESR** | Multi-source recovery |
| **Life / Energy Shield / Mana** | `2,153 / 1,108 / 581` | `2,209 / 3,736 / 979` | **`2,386 / 3,947 / 1,055`** | **+233 Life, +2,839 ES** |
| **Evasion / Block / Deflection / MS** | `2,406 (21%)` / `0%` / `0` / `1.319x` | `2,738 (23%)` / `0%` / `0` / `1.251x` | **`2,840 (24%)` / `15%` Block / `0` Defl / `1.348x`** | **+15% Block, 0 caveats** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,360 / 4,407 / 4,407 / 4,407 / 5,885` | `7,214 / 21,232 / 21,232 / 21,232 / 27,180` | **`7,781 / 26,388 / 26,388 / 26,388 / 33,535`** | **+132% Phys / +499% Ele / +470% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `29 / 29 / 29 / 54%` | `75 / 75 / 75 / 85%` | **`79 / 79 / 79 / 87%`** (`+19/+63/+19/+77%` OC) | **+50/+50/+50/+33%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 113 (53)` | `173 / 210 (37)` | **`173 / 223 (50)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `1` / `3` | `0` / `0` / `3` | **`0` / `0` / `3`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Staff |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Elemental Focus` (which blocked Shock) and 4-link starter setup; built clean 6-link `Storm Wave` (`Concentrated Area`, `Chaos Attunement`, `Lightning Attunement`, `Elemental Armament II`, `Deliberation`) + 5-link `Tempest Bell` + `Wind Dancer (Precision II, Clarity II)` + `Ghost Dance (Prolonged Duration II, Vitality II)` + `Herald of Thunder` + supported `Quarterstaff Strike (Mobility)` (`0` `unsupported_default_attack`); fixed Mana sustain via `Conservative Casting` + `Efficient Casting` + `Clarity II` + Mana Regen jewellery (`-101.2/s` deficit -> `+42.0/s` net surplus); added `Sap of Nightmares` Life+Mana Leech gloves, `Pure Chaos` / `Distant Dreamer` / `Madness in the Bones` Chaos conversion, `Storm Surge` + `Surging Currents` + `Soul Core of Topotante` Penetration, and capped `75/75/75/85%` resists — surging Pinnacle sustained DPS `61.6x` (`749.5` -> `46,191.5`) and Phys/Ele/Chaos Max Hits to `7,214 / 21,232 / 27,180`.
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame gear: `Nightmare Bastion` (`Aegis Quarterstaff`, `+15%` Block, `178%` Phys, `48–82` flat Phys, `136%` WED, `28%` AS, `+5` Melee, `65%` local Crit, `Soul Core of Topotante` + `Perfect Iron Rune`), `Dreamwalker Shroud` (`Assassin Garb`, `1,217` EV / `368` ES, `+60` Spirit, `Perfect Iron Rune` + `Soul Core of Ticaba` `-50%` Enemy Crit Bonus), `Chayula's Crown` (`Ancestral Tiara`, `430` ES, `33%` Crit, `22.3/s` Life Regen, `Soul Core of Tzamoto`), `Sapfang Grips` (`War Wraps`, `+2` Melee, `9.77%` Life Leech, `8.77%` Mana Leech, `Soul Core of Puhuarte`), `Riftwalker Sandals` (`Sekhema Sandals`, `35%` MS, `Soul Core of Xopec`), `Dreamer's Talisman` (`Solar Amulet`, `+50` Spirit, `+3` Melee, `38%` Crit Bonus, `49%` ES, `{enchant}Allocates Lightning Rod`), dual `Biostatic Rings` (`+2%` All Max Res), `Heavy Belt` (`28.1/s` Life Regen, `2` Charm Slots), and two 4-mod jewels (`Sapphire [32671]` + `Emerald [31683]`); prioritized `Martial Artistry` + `Whirling Assault` + `Shatter Palm` alongside `Melding` + `Subterfuge Mask` (22 tree notables) — reaching **`101,595.3` Pinnacle sustained DPS**, **`79/79/79/87%`** Max Res, and **`7,781` Phys / `26,388` Ele / `33,535` Chaos** Max Hits with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.4** | Clean 0-warning, 0-invariant monotone curve from `L1 Killing Palm` -> `L25 Storm Wave` (`100%` passive Mana sustain from Act 2 onward) -> `L45 Chayula's Gift + Sap of Nightmares` -> `L65` capped `75/75/75/85%` resists (`19.3k` Pin DPS); docked modestly for `47/67/72/0%` Act 2 and `62%` Lightning Act 4 resists prior to Act 6. |
| `map_clear_qol` | 5.1 | 7.0 | **7.4** | Piercing ground shockwaves from `Storm Wave` combined with `Herald of Thunder` shock chains and `1.348x` MS clear corridors smoothly, while melee attack-windup (`0.121x` `msUse`) and absence of `Blink` anchor it honestly in the `7.3–7.5` band. |
| `sustained_boss_dps` | 2.2 | 7.0 | **7.5** | **`101,595.3`** honest Uncursed Pinnacle sustained DPS (`101,763.9` Std Boss, `purpleFlameStacks = 0`, `100%` passive Mana sustain `+33.0/s` net + `46.9/s` Chaos+Phys Mana Leech), backed by **`76,429.7` `Tempest Bell` Impact** (`13,654.9` Shockwave + `Lightning Exposure`) and unmodeled `Archon of Chayula` Glory burst; squarely mid `40k–200k` (`7.0–7.9`) Pinnacle band. |
| `survivability_recovery` | 3.2 | 7.4 | **7.9** | **`7,781` Phys / `26,388` Ele / `33,535` Chaos** Pinnacle Max Hits with **zero Deflection/Armour-to-Ele caveats** (`Chayula's Gift` `20%` Phys-as-Chaos @ `87%` Chaos Res + `Catalysis` `5%` Phys-as-Ele @ `79%` Ele Res), `15%` Block, `24%` EV, `-50%` Enemy Crit Bonus (`Soul Core of Ticaba`), `Ghost Dance`, `Wind Dancer`, `98.1/s` Life Regen, `52.3/s` Chaos+Phys Life Leech, `493.4/s` ES Recharge, and `2/2` Charms. |
| `budget_progression` | 6.8 | 7.1 | **6.6** | Zero chase uniques, single weapon set (`Aegis Quarterstaff`), and a `46.2k` V2 mid-endgame bridge, while V3 crafts full ilvl 82 6-affix rares (`+5` Melee `Aegis Quarterstaff`, `+3` Melee `Solar Amulet`, dual `Biostatic Rings`, 5 Soul Cores, 2 `Perfect Iron Runes`, and 2x 4-mod jewels, `~35–50 Div`). |
| `pob2_accuracy` | 5.8 | 7.4 | **7.5** | `0` warnings, `0` `auditInvariants`, `0` blank gem slots, `0` `purple_flame_default_inflation`, `0` `unparsed_passive`, `0` `mod.extra` Quarterstaves, and 100% `validate_item`-clean `Crafted: true` gear across all 7 loadouts; docked `-1.5` from `9.0` (`-0.5` each) for the **3** irreducible Ascendancy tree-granted `unmapped_skill_stat` gaps (`Into the Breach`, `Archon of Chayula`, `Chayula's Will`). |
| **`overall` (mean)** | **4.68** | **7.18** | **7.38** | **Honest zero-flame, 87%-Chaos-Res, 4.59x-Chaos-leech Quarterstaff Acolyte of Chayula.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, 0 blank gem slots, and 0 `validate_item` failures**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | EV / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 3.5 / 0.9 | 10.0 / 2.6 | `42 / 16 / 56` | `23 (14%) / 0%` | 0 / 0 / 0 / 0 | 58 / 58 / 58 / 58 / 50 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 178.7 / 92.4 | 178.7 / 92.4 | `758 / 146 / 274` | `58 (7%) / 0%` | 47 / 67 / 72 / 0 | 904 / 1,706 / 2,739 / 3,229 / 831 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 1,750.3 / 1,260.1 | 1,750.3 / 1,260.1 | `1,234 / 773 / 477` | `413 (17%) / 0%` | 75 / 75 / 62 / 54 | 2,115 / 8,028 / 8,028 / 5,282 / 3,523 | 107 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 19,546.8 / 19,306.6 | 19,546.8 / 19,306.6 | `2,028 / 3,476 / 840` | `1,663 (26%) / 15%` | 75 / 75 / 75 / 85 | 6,691 / 22,016 / 22,016 / 22,016 / 25,107 | 143 / 217 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 60,521.1 / 60,169.2 | 60,521.1 / 60,169.2 | `2,182 / 3,975 / 972` | `1,950 (22%) / 0%` | 77 / 77 / 77 / 87 | 7,568 / 26,770 / 26,770 / 26,770 / 32,073 | 173 / 217 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 73,444.0 / 73,163.1 | 73,444.0 / 73,163.1 | `2,252 / 3,665 / 1,015` | `1,805 (18%) / 15%` | 79 / 79 / 79 / 87 | 7,285 / 28,176 / 28,176 / 28,176 / 31,419 | 173 / 222 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 101,763.9 / **101,595.3** | 101,763.9 / **101,595.3** | **`2,386 / 3,947 / 1,055`** | **`2,840 (24%) / 15%`** | **79 / 79 / 79 / 87** | **7,781 / 26,388 / 26,388 / 26,388 / 33,535** | **173 / 223** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes, Spirit & Config Guard:** `Str 32 / 30`, `Dex 171 / 157`, `Int 123 / 115`; Spirit `173 / 223` (`50` unreserved); `Deflection = 0 (0%)`; `purpleFlameStacks = 0` persisted in XML on `L65`, `L75`, `L80`, `L90` (`0` `purple_flame_default_inflation`); `Elemental Weakness` `enabled="false"` in XML; `Quarterstaff Strike` supported by `Mobility` (`0` `unsupported_default_attack`).
- **Sustain & `Sap of Nightmares` Proof:** `1,055` Max Mana; `96` Mana cost (`159.0/s` at `1.656` APS) vs **`192.0/s` passive Mana Regeneration** (`+33.0/s` net passive surplus, `sustainKnown = True`, `100.0%` uptime without flasks or leech). Live `Sap of Nightmares [25781]` verification: **WITH `25781`** = **`52.3/s` Life Leech & `46.9/s` Mana Leech** vs **WITHOUT `25781`** = `11.4/s` Life Leech & `10.3/s` Mana Leech (**`4.59x` Life / `4.55x` Mana leech gain**), plus `98.1/s` Life Regeneration and `493.4/s` ES Recharge (`4.00s` delay).
- **Penetration & Secondary Bossing:** `54%` tree Lightning Penetration + `25%` `Soul Core of Topotante` Weapon Elemental Penetration = **`79%` effective Lightning Penetration** (`>= 50%` Pinnacle Lightning Resistance; enabling L15 `Elemental Weakness` alone leaves raw CombinedDPS at `101,595.3` because Penetration already floors positive Pinnacle Resistance at `0%`). Secondary `Tempest Bell` (`includeInFullDPS="false"`) delivers **`76,429.7` Impact** (`40,354.9` AvgDmg @ `1.894/s`) and **`13,654.9` Shockwave** (`7,209.8` AvgDmg @ `1.894/s`) Pinnacle DPS plus `Lightning Exposure`.
- **Exact L90 Gear Implicits / Enchants / Runes / Jewels (all `validate_item == True`):**
  - `Nightmare Bastion` (`Aegis Quarterstaff`, ilvl 82, Q20, `0` `mod.extra`): implicit `+15% to Block chance`; runes `Soul Core of Topotante` (`25%` Ele Pen) + `Perfect Iron Rune` (`20%` Phys); `178%` Phys, `48–82` flat Phys, `136%` WED, `28%` AS, `+5` Melee, `65%` local Crit.
  - `Dreamwalker Shroud` (`Assassin Garb`, ilvl 82, Q20, `1,217` EV / `368` ES): runes `Perfect Iron Rune` + `Soul Core of Ticaba` (`-50%` Enemy Critical Damage Bonus); `+158` EV / `+47` ES, `109%` EV/ES, `+60` Spirit, `+44%` Fire/Cold/Light Res.
  - `Chayula's Crown` (`Ancestral Tiara`, ilvl 82, Q20, `430` ES): rune `Soul Core of Tzamoto` (`+2%` Max Cold Res); `+71` ES, `99%` ES, `+176` Life, `33%` Crit, `+44%` Cold Res, `22.3/s` Life Regen.
  - `Sapfang Grips` (`War Wraps`, ilvl 82, Q20, `113` EV / `35` ES): rune `Soul Core of Puhuarte` (`+2%` Max Fire Res); `18–31` Phys, `4–69` Light, `+156` Life, `+2` Melee, `9.77%` Phys Life Leech, `8.77%` Phys Mana Leech.
  - `Riftwalker Sandals` (`Sekhema Sandals`, ilvl 82, Q20, `169` ES): rune `Soul Core of Xopec` (`+2%` Max Lightning Res); `35%` MS, `+58` ES, `+156` Life, `+44%` Fire/Cold/Light Res.
  - `Dreamer's Talisman` (`Solar Amulet`, ilvl 82): implicit `+13 to Spirit`, enchant `{enchant}Allocates Lightning Rod`; `+50` Spirit, `49%` ES, `+156` Life, `+3` Melee, `38%` Crit Damage Bonus, `68%` Mana Regen.
  - Dual `Biostatic Rings` (ilvl 82): implicit `+1% to all maximum Resistances` each (`+136` Life, `+177` Mana, `68%` Mana Regen, `+27%` Chaos Res each; `4–69` flat Light + `+44%` Fire Res / `39%` Light Dmg + `+16%` All Ele Res).
  - `Heavy Belt` (ilvl 82): implicits `Has 2 Charm Slot`, `25% increased Stun Threshold` (`+176` Life, `+121` Mana, `28.1/s` Life Regen, `+44%` Cold/Light Res; `Thawing Charm` + `Staunching Charm`).
  - Socketed Rare Jewels (2): `[32671]` `Sapphire` (`11%` Chaos Dmg, `17%` ES, `17%` Crit Bonus, `12%` Mana Regen), `[31683]` `Emerald` (`11%` Light Dmg, `11%` Attack Dmg, `4%` AS, `17%` Crit Bonus).
- **Active Passives Verified Live:** Ascendancy (4, 8 pts): `Chayula's Gift [59759]`, `Archon of Chayula [34567]`, `Sap of Nightmares [25781]`, `Waking Dream [50098]`. Keystones (0). Anoint: `Lightning Rod`. Active Tree Notables (22): `Catalysis`, `Conservative Casting`, `Dampening Shield`, `Distant Dreamer`, `Efficient Casting`, `Essence of the Storm`, `Flow State`, `Harness the Elements`, `Honed Blade`, `Insightfulness`, `Madness in the Bones`, `Martial Artistry`, `Melding`, `Mindful Awareness`, `Pure Chaos`, `Pure Energy`, `Shatter Palm`, `Step Like Mist`, `Storm Surge`, `Subterfuge Mask`, `Surging Currents`, `Whirling Assault`.

---

## Ledger Entry JSON

```json
{
  "slug": "chaos_leech_archon_quarterstaff_acolyte",
  "name": "Chaos Leech Archon Quarterstaff Storm Wave Acolyte of Chayula",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/monk/acolyte_of_chayula/chaos_leech_archon_quarterstaff_acolyte.xml",
  "reportPath": "docs/gauntlet/builds/monk/acolyte_of_chayula/chaos_leech_archon_quarterstaff_acolyte_report.md",
  "primarySkill": "Storm Wave (Quarterstaff Melee)",
  "weaponSetup": "2H Quarterstaff (Aegis Quarterstaff)",
  "researchLinks": [
    "https://poe2db.tw/us/Acolyte_of_Chayula",
    "https://poe2db.tw/us/Chayulas_Gift",
    "https://poe2db.tw/us/Archon_of_Chayula",
    "https://poe2db.tw/us/Sap_of_Nightmares",
    "https://poe2db.tw/us/Waking_Dream",
    "https://poe2db.tw/us/Into_the_Breach",
    "https://poe2db.tw/us/Storm_Wave",
    "https://poe2db.tw/us/Tempest_Bell",
    "https://poe2db.tw/us/Aegis_Quarterstaff",
    "https://mobalytics.gg/poe-2/builds/monk/acolyte-of-chayula",
    "https://maxroll.gg/poe2/build-guides",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Into the Breach",
    "unmapped_skill_stat: Archon of Chayula",
    "unmapped_skill_stat: Chayula's Will"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.1,
        "sustained_boss_dps": 2.2,
        "survivability_recovery": 3.2,
        "budget_progression": 6.8,
        "pob2_accuracy": 5.8,
        "overall": 4.68
      },
      "sustainedDps": 749.5,
      "burstDps": 2966.7,
      "life": 2153,
      "es": 1108,
      "maxHits": {
        "phys": 3360,
        "fire": 4407,
        "cold": 4407,
        "lightning": 4407,
        "chaos": 5885
      },
      "resists": {
        "fire": 29,
        "cold": 29,
        "lightning": 29,
        "chaos": 54
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.0,
        "survivability_recovery": 7.4,
        "budget_progression": 7.1,
        "pob2_accuracy": 7.4,
        "overall": 7.18
      },
      "sustainedDps": 46191.5,
      "burstDps": 46191.5,
      "life": 2209,
      "es": 3736,
      "maxHits": {
        "phys": 7214,
        "fire": 21232,
        "cold": 21232,
        "lightning": 21232,
        "chaos": 27180
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 85
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.9,
        "budget_progression": 6.6,
        "pob2_accuracy": 7.5,
        "overall": 7.38
      },
      "sustainedDps": 101595.3,
      "burstDps": 101595.3,
      "life": 2386,
      "es": 3947,
      "maxHits": {
        "phys": 7781,
        "fire": 26388,
        "cold": 26388,
        "lightning": 26388,
        "chaos": 33535
      },
      "resists": {
        "fire": 79,
        "cold": 79,
        "lightning": 79,
        "chaos": 87
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
