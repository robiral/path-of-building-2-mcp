# Cyclone Vaal Bannerlord & Honourbound Knight (Duelist — Knight)

## Overview

- **Class / Ascendancy:** Duelist — Knight (`Bannerlord: Vaal Standard` -> `Lead the Crusade: Crusade of Justice` -> `Honourbound` -> `Glorious Entrance: Liberator's Chariot`)
- **Primary Skills & Dual Weapon-Set Loop:**
  - **Weapon Set 1 (Clear & Continuous Spin):** `Cyclone` on a 2H `Hungering Longsword` (`Leeches 12.5% of Physical Damage as Life` implicit, `7.92` hits/sec) linked with `Pure Brutality`, `Heft`, `Deliberation`, `Rapid Attacks II`, and `Magnified Area II`, backed by `Herald of Blood` (`Precision II`, `Clarity II`, `Vitality II`), `War Banner`, and supported `Sword Slash` (`Culling Strike II` + `Rage II`).
  - **Weapon Set 2 (Single-Target Boss Swap — 2H `Greatsword`):** `Greatsword` (`25%` increased Melee Strike Range implicit, `+4` Melee Skills) supports WS2 `Cyclone` (`39,925.2` Pinnacle / `40,813.2` Standard Boss sustained & burst DPS at `6.38` hits/s, `100%` Hit Chance), `Worldcutter` linked with `Pure Brutality`, `Heft`, `Close Combat II`, `Rapid Attacks II`, and `Execute III` (native PoB2: `40,071.7` AverageDamage, `1.93` hits/s, `77,450.5` TotalDPS vs Pinnacle; `40,236.3` AverageDamage / `77,768.8` TotalDPS vs Standard Boss; `100%` Hit Chance), and supported `Sword Slash` (`Maim` + `Rage II`).
  - **Ascendancy-Granted Toolkit:** `Vaal Standard` (`Magnified Area I`, `Encroaching Ground`) for Blood Ground absorption during Cyclone, `Honourbound Blade`, and `Liberator's Chariot` (`Magnified Area I`) for high-velocity engagement.
- **Defensive Identity:** Armour + Evasion + Deflection hybrid (`6,962` Armour via `Sturdy Metal`, `4,542` Evasion, `4%` Deflection), `+99%` total Armour-to-Elemental (`Gladiatorial Helm` + `Thane Mail` + tree, `6,892.4` effective applied Armour), `20%` reduced Critical Damage Bonus taken (`Thane Mail` implicit), `76% / 75% / 76% / 75%` resistances, `12.5%` Physical Life Leech, and `116.8/s` passive Life Regeneration (`+57.6/s` net after `Blood Rush` life-cost conversion).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/duelist/knight/cyclone_vaal_honourbound.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal gear & jewels** across all 7 loadouts, **0 PoB2 warnings** and **0 `auditInvariants`** across every loadout and **both Weapon Set 1 and Weapon Set 2**).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Cyclone Knight leveling/endgame guides, skill/ascendancy databases, and community showcases:

- [PoE2DB — Knight Ascendancy](https://poe2db.tw/us/Knight)
- [PoE2DB — Cyclone](https://poe2db.tw/us/Cyclone)
- [PoE2DB — Vaal Standard](https://poe2db.tw/us/Vaal_Standard)
- [PoE2DB — Honourbound](https://poe2db.tw/us/Honourbound)
- [PoE2DB — Worldcutter](https://poe2db.tw/us/Worldcutter)
- [Mobalytics — Cyclone Knight Leveling 1.0 (Fervor)](https://mobalytics.gg/poe-2/builds/duelist-knight-cyclone-knight-leveling-1-0)
- [Mobalytics — 1.0 Cyclone Knight Blood & Sand (Tesdey)](https://mobalytics.gg/poe-2/builds/duelist-knight-1-0-cyclone-knight-blood-sand-tri-elemental)
- [Mobalytics — Duelist Builds Index](https://mobalytics.gg/poe-2/builds/duelist)
- [Maxroll — Path of Exile 2 Guides](https://maxroll.gg/poe2)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Vaal Standard Blood Ground + Herald of Blood Mapping Core:** Fervor's and Tesdey's 1.0 Cyclone Knight showcases establish `Bannerlord (Vaal Standard)` + `Herald of Blood` as the defining mapping loop for 2H Cyclone Knight — planting `Vaal Standard` creates Blood Ground that Cyclone absorbs while `Herald of Blood` pops bleeding packs across the screen.
2. **True Dual-2H Weapon-Set Specialization (`Cyclone` WS1 + `Worldcutter` WS2):** Rather than forcing one 2H sword to do everything, PoE2's instant weapon-swap lets `Weapon 1` (`Hungering Longsword` with `12.5%` Phys Leech implicit) handle continuous `Cyclone` sustain and clear, while `Weapon 1 Swap` (`Greatsword` with `+25%` melee strike range) carries `Worldcutter` + `Execute III` for heavy Glory-fueled boss bursts and low-life finishes.
3. **Resolving Channelling Sustain Honestly Inside `damage_audit`:** Channelling `Cyclone` at `7.92` hits/sec incurs simultaneous `81.0/s` Mana cost and `59.2/s` Life cost under `Blood Rush`. An early V3 pass socketed `Vitality I` on `Wind Dancer`, which `damage_audit` rightly excluded as unproven uptime — dropping Life regen to `45.2/s` and throttling sustained DPS to `76.4%`. Moving `Vitality II` alongside `Precision II` and `Clarity II` onto always-active `Herald of Blood` (plus `Vaal Ruby`'s Life Regen Rate suffix) raised proven passive Life regen to `116.8/s` (`+57.6/s` net) and Mana regen to `152.7/s` (`+71.7/s` net), locking in **`100.0%` continuous passive sustain**.
4. **Solving PoB2 v0.26.0's Dual-Weapon `GemGroupCount` Warning:** Having 3 Ascendancy-granted skills (`Vaal Standard`, `Honourbound Blade`, `Liberator's Chariot`) plus 2 weapon-set `Default Attack` groups consumes `5` of PoB2's `9` counted slots. Consolidating the active bar to `4` player gem groups (`Cyclone` [WS1], `Worldcutter` [WS2], `Herald of Blood`, `War Banner`) keeps every L75–L90 loadout at exactly **`9 / 9`** groups with **0 warnings** across both Weapon Sets and inside `damage_audit`.
5. **Rejecting Broken & Inflated Supports:** Just like Build 1, CP1 support auditing exposed and eliminated:
   - **Broken `empty_base_flags` supports:** `Heavy Swing` (`-10%` net DPS loss) and `Concentrated Area` (`x1.000` dead).
   - **Resource / burst trap supports:** `Rageforged II` (unsustainable Rage drain), plus unflagged triggered-skill `FullDPS` padding traps (`Armour Implosion` at `x8.70`!, `Armour Explosion` at `x2.47`, `Dismember II` at `x2.75`, and `Deadly Resolve` at `x2.70`). Retaining `Magnified Area II` on Cyclone preserves genuine spin radius instead of padding single-target sheets.
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`):** Every rare and magic gear item and jewel across all 7 loadouts (66 items total) is crafted directly via `POBMCP.pools` / `craft_item` with legal `Prefix`/`Suffix` counts (`<= 3P/3S` rare gear, `<= 1P/1S` magic gear, `<= 2P/2S` rare jewels — fixing the earlier 4-Suffix Gloves and 3-Prefix Jewels), realistic T1/T2 mixes and natural roll variance, non-corrupted Artificer socket counts (`2` sockets on 2H Swords & Body Armour; `1` socket on Helmets, Gloves, Boots), valid `Quality: 0..20`, valid Runes/Soul Cores, legal Amulet `{enchant}Allocates Dangerous Blossom` (`Gain 10% of Damage as Extra Physical Damage`), and authentic Charm base implicits.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Exact `damage_audit()` gap codes observed on `L90 Endgame` (Weapon Set 1 `Cyclone`):

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `empty_base_flags` | `Cyclone` | PoB2 v0.26.0 leaves `baseFlags = {}` on PoE2 1.0 Sword skills (`Cyclone`, `Worldcutter`, `Bloodied Blade`), breaking melee/area-conditional supports (`Heavy Swing`, `Concentrated Area`) and omitting weapon-flag interactions. |
| `unparsed_passive` | `Honourbound` | Valour generation and `Honourbound Blade` uptime bonuses are not parsed into static boss DPS. |
| `unparsed_passive` | `Lead the Crusade` | `3 Glory every 2 seconds` + `Crusade of Justice` banner/glory uptime is unparsed and excluded from sheet DPS (and prevents PoB2 from modelling sustained Glory-funded `Worldcutter` cadence). |
| `unparsed_passive` | `Glory Generation` | Small ascendancy travel nodes granting `1 Glory every 2 seconds` are unparsed in PoB2 v0.26.0. |
| `unparsed_passive` | `Staggering Wounds` | Unparsed stagger/bleed line on the Duelist tree does not add to calculated DPS. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` | Combined `+99%` Armour-to-Elemental (`Gladiatorial Helm` + `Thane Mail` + tree, `6,892.4` effective applied Armour) is flagged as caveated in PoB2's elemental hit calculation. |
| `defence_or_companion_caveat` | `Deflection` | `4%` Deflection (`499.6` Deflection Rating via Armour-Evasion tree investment) is caveated in PoB2's mitigation summary. |

Clean-item constraint verified in PoB2 v0.26.0: `Rippled Longsword` and `Flamberge` implicits (`chance to refresh Bleeding Duration`) emit unparsed `mod.extra` lines. Using `Vampiric Longsword` (L25), `Arming Longsword` / `Runeforged Bastard Sword` (L45–L65), `Lithe Blade` (L75–L80), `Hungering Longsword` (L90 WS1), and `Greatsword` (L75–L90 WS2) achieves **zero `mod.extra` lines** across all 7 loadouts.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All metrics below are engine-measured on `L90 Endgame` (WS1 `Cyclone`, honest uncursed `combat_report(enemy="pinnacle")`, with `combat_report(enemy="boss")` Standard Boss DPS explicitly reported in parentheses). Zero unchecked charges, zero fake Bleed/Blood Ground overrides, zero custom config modifiers.

### Key Metrics Across Iterations (`L90 Endgame`, WS1 `Cyclone`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `1,832.5` *(1,980.4)* | `10,420.7` *(11,044.2)* | **`36,005.1`** *(37,043.1)* | **+1,865%** |
| **Pinnacle Burst DPS** *(Std Boss)* | `5,516.1` *(5,961.5)* | `10,420.7` *(11,044.2)* | **`36,005.1`** *(37,043.1)* | **+553%** |
| **WS2 2H `Greatsword` Swap (`Cyclone` / `Worldcutter`)** | *(none)* | Enabled (Greatsword) | **WS2 `Cyclone`: `39,925.2` Pin / `40,813.2` Boss** (`6.38` hits/s); **WS2 `Worldcutter` (native PoB2): `40,071.7` AvgDmg / `1.93` hits/s / `77,450.5` TotalDPS** Pin (`40,236.3` / `77,768.8` Boss) | Higher-DPS Greatsword spin + Glory nuke |
| **Sustained Uptime (Passive)** | `33%` (mana starved) | `100.0%` | **`100.0%`** (Mana + Life) | **+67 pp** |
| **Life / ES** | `2,132 / 0` | `2,732 / 0` | **`3,136 / 0`** | **+1,004 Life** |
| **Armour / Evasion / Deflect** | `3,437 / 2,417 / 0%` | `7,444 / 4,257 / 0%` | **`6,962 / 4,542 / 4%`** | `+99% Arm->Ele`, `-20% Crit` |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `2,433 / 6,091 / 3,182 / 3,384 / 7,352` | `3,340 / 10,119 / 9,757 / 9,757 / 10,928` | **`3,722 / 12,267 / 11,851 / 12,267 / 12,544`** | **+53% Phys / +101–272% Ele** |
| **Resists (Fire / Cold / Light / Chaos)** | `68 / 36 / 40 / 71%` | `76 / 75 / 75 / 75%` | **`76 / 75 / 76 / 75%`** | **+8/+39/+36/+4%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 120 (60)` | `130 / 190 (60)` | **`137 / 222 (85)`** | `>= 0` clean |
| **PoB2 Warnings (WS1 / WS2)** | `0 / n/a` | `1` (Wind Dancer Dex req) | **`0 / 0`** (all 7 loadouts) | **Fixed** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~12-18 Div)` | **`High Endgame (~40-60 Div)`** | Dual-2H endgame ceiling |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Heavy Swing` (`-10%`), `Concentrated Area` (dead), and `Rageforged II` (trap). Rebuilt `Cyclone` with `Pure Brutality`, `Heft`, `Close Combat II`, `Rapid Attacks II`, and `Magnified Area II`; added Weapon Set 2 `Greatsword` + `Worldcutter`; capped all four resistances (`76/75/75/75%`); brought `Vaal Standard`, `Honourbound`, and `Liberator's Chariot` online; raised sustained uptime from `33%` to `100%`.
- **V2 -> V3:** Replaced `Close Combat II` with `Deliberation` on Cyclone for cleaner spin scaling; dropped `Wind Dancer` (which had both a Dex warning and unproven-uptime exclusion in `damage_audit`) and moved `Vitality II` + `Clarity II` + `Precision II` directly onto `Herald of Blood`, locking in **`0` warnings** (`9/9` gem groups across WS1 + WS2) and **`100.0%` passive Mana + Life sustain** (`+71.7/s` net Mana, `+57.6/s` net Life). Eliminated all `auditInvariants` by replacing the orphaned Block/Parry node `Knight of Chitus` (plus `35623`) on `L90 Endgame` with `Sturdy Metal` (`+80%` Armour from Body Armour + `15%` Armour -> `6,962` Armour and higher Phys/Ele Max Hits), replacing the orphaned Armour-Break anoint `Material Solidification` with `Dangerous Blossom` (`Gain 10% of Damage as Extra Physical Damage`, raising WS1 Cyclone to `36,005.1` Pinnacle DPS and WS2 `Cyclone`/`Worldcutter` to `39,925.2` / `77,450.5`), and socketing `Sword Slash` on WS1 (`Execute I` -> `Culling Strike II` + `Rage II`) and WS2 (`Maim` -> `Maim` + `Rage II`) across all loadouts. Re-crafted all 66 rare/magic gear items and jewels via native PoB2 `Crafted: true` `POBMCP.pools` with realistic T1/T2 mixes: dual endgame 2H swords (`Sovereign Cyclone Blade` `Hungering Longsword` + `Honourbound Worldsplitter` `Greatsword`, both `+4` Melee Skills with dual `Perfect Iron Rune`), `Vaal Thane Mail` (`20%` reduced enemy crit bonus, T1 Arm-to-Ele, `Soul Core of Jiquani` + `Soul Core of Tacati`), `Sovereign Gladiatorial Helm` (T1 Arm-to-Ele, `Greater Body Rune`), legal 3P/3S `Vaal Blacksteel Gauntlets` (`+2` Melee Skills, `Attack Speed`, `Dexterity`), tri-elemental `Sovereign Heavy Belt` (`3` Charm Slots), `Allocates Dangerous Blossom` `+3` Melee Solar Amulet, and legal 2P/2S `Vaal Ruby` (`Sword Damage`, `Global Phys`, `+1%` max Fire res, `Life Regen Rate`) and `Vaal Emerald` (`Attack Damage`, `Evasion`, `Attack Speed`, `+1%` max Lightning res).

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Calibration: `5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`, `9.5+ = exceptional`.

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.2 | 6.8 | **7.2** | Clean L1 `Bloodied Blade` -> L25 `Cyclone` -> L45 `Vaal Standard` -> L65 dual-2H `Worldcutter` -> L90 progression with 0 warnings across all 7 loadouts and both weapon sets, capped resists from Act 6 onward, and `100%` Cyclone sustain from L45; early L1–L25 single-target is modest before Cyclone scales. |
| `map_clear_qol` | 5.0 | 7.4 | **7.9** | Continuous 1-button `Cyclone` (`7.92` hits/s) with `Magnified Area II`, `Herald of Blood` pack pops, `Vaal Standard` Blood Ground, and `Liberator's Chariot` mobility; top-tier melee feel, just shy of screen-wide ranged meta clear (`8.5+`). |
| `sustained_boss_dps` | 2.4 | 5.9 | **6.8** | `36.0k` honest Pinnacle sustained DPS (`37.0k` Std Boss) on WS1 `Cyclone` at `100%` passive sustain, plus WS2 2H `Greatsword` swap (`39.9k` Pinnacle / `40.8k` Std Boss sustained DPS on WS2 `Cyclone`, alongside WS2 `Worldcutter` Glory bursts at native PoB2 `40,071.7` AverageDamage / `1.93` hits/s / `77,450.5` TotalDPS Pinnacle, `40,236.3` / `77,768.8` Std Boss), with zero inflated buffs or triggered traps; solid endgame bossing below dedicated 60k+ sustained bossers. |
| `survivability_recovery` | 3.8 | 6.3 | **6.9** | `3,136` Life, `6,962` Armour / `4,542` EV / `4%` Deflect, `+99%` total Arm-to-Ele, `-20%` enemy crit damage, `12.5%` Phys Leech, `+57.6/s` net Life regen, `11.9k–12.5k` Ele/Chaos max hits; dual-2H trades away Shield Block leaving a modest `3,722` Phys max hit. |
| `budget_progression` | 6.0 | 6.9 | **6.3** | Smooth league-start through mid-maps, but endgame V3 requires crafting two `+4` Melee endgame 2H swords plus a `+3` Melee Solar Amulet and `+2` Melee Gauntlets (`~40-60 Div`). |
| `pob2_accuracy` | 4.0 | 6.2 | **6.6** | Zero warnings across all 7 loadouts and both weapon sets, 100% native `Crafted: true` legal gear & jewels, zero `mod.extra`, zero fake buffs or triggered traps; limited by PoB2 v0.26.0's empty `baseFlags` and unparsed Honourbound/Crusade/Glory nodes. |
| **`overall` (mean)** | **4.40** | **6.58** | **6.95** | **Fast, fluid, legally crafted dual-2H Endgame Cyclone + Worldcutter Knight.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml` with **0 errors and 0 PoB2 warnings** on **both Weapon Set 1 and Weapon Set 2**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life | Arm / EV / Defl | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn (WS1/WS2) |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 0.0 | 4.6 | 50 | 25 / 23 / 0% | 0 / 0 / 0 / 0 | 52 / 50 / 50 / 50 / 50 | 0 / 1 | 0 / n/a |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 47.4 | 143.7 | 833 | 848 / 375 / 0% | 44 / 64 / 26 / 0 | 910 / 1,487 / 2,314 / 1,126 / 833 | 30 / 30 | 0 / n/a |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 1,649.4 | 1,649.4 | 1,537 | 2,048 / 1,638 / 0% | 75 / 75 / 75 / 10 | 1,720 / 6,148 / 6,148 / 6,148 / 1,708 | 90 / 114 | 0 / n/a |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 7,551.4 | 7,551.4 | 2,339 | 4,793 / 3,979 / 0% | 75 / 75 / 75 / 75 | 2,747 / 9,356 / 9,356 / 9,356 / 9,356 | 110 / 209 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 14,717.8 | 14,717.8 | 2,496 | 6,410 / 4,401 / 0% | 77 / 75 / 75 / 75 | 3,024 / 10,852 / 9,984 / 9,984 / 9,984 | 110 / 210 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 18,191.6 | 18,191.6 | 2,702 | 6,527 / 4,374 / 0% | 77 / 75 / 75 / 75 | 3,245 / 11,748 / 10,808 / 10,808 / 10,808 | 140 / 213 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 37,043.1 / **36,005.1** | 37,043.1 / **36,005.1** | **3,136** | **6,962 / 4,542 / 4%** | **76 / 75 / 76 / 75** | **3,722 / 12,267 / 11,851 / 12,267 / 12,544** | **137 / 222** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 138 / 86` (WS2 `Greatsword` req `114` met), `Dex 160 / 86`, `Int 44 / 30` (all met on both Weapon Set 1 and Weapon Set 2).
- **Sustain (WS1 `Cyclone`):** Mana `81.0/s` vs `152.7/s` regen (`+71.7/s` net); Life `59.2/s` vs `116.8/s` regen (`+57.6/s` net) plus `12.5%` Physical Damage Leeched as Life.
- **Hit / Speed:** WS1 `Cyclone` `100.0%` Hit Chance at `7.92` hits/sec (`36,005.1` Pinnacle / `37,043.1` Std Boss); WS2 `Cyclone` on the 2H `Greatsword` `100.0%` Hit Chance at `6.38` hits/sec (`39,925.2` Pinnacle / `40,813.2` Std Boss sustained & burst DPS); WS2 `Worldcutter` on that same 2H `Greatsword` `100.0%` Hit Chance, `1.93` hits/sec, native PoB2 `40,071.7` AverageDamage / `77,450.5` TotalDPS vs Pinnacle (`40,236.3` AverageDamage / `77,768.8` TotalDPS vs Std Boss).
- **Item Legality & Unparsed Mods:** All 66 rare/magic gear items & jewels pass strict native `Crafted: true` / `POBMCP.pools` validation (`0` errors, `0` unparsed `mod.extra` mods across all 7 loadouts).

---

## Ledger Entry JSON

```json
{
  "slug": "cyclone_vaal_honourbound",
  "name": "Cyclone Vaal Bannerlord & Honourbound Knight",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/duelist/knight/cyclone_vaal_honourbound.xml",
  "reportPath": "docs/gauntlet/builds/duelist/knight/cyclone_vaal_honourbound_report.md",
  "primarySkill": "Cyclone",
  "weaponSetup": "2H Hungering Longsword (WS1 Cyclone) + 2H Greatsword (WS2 Worldcutter)",
  "researchLinks": [
    "https://poe2db.tw/us/Knight",
    "https://poe2db.tw/us/Cyclone",
    "https://poe2db.tw/us/Vaal_Standard",
    "https://poe2db.tw/us/Honourbound",
    "https://poe2db.tw/us/Worldcutter",
    "https://mobalytics.gg/poe-2/builds/duelist-knight-cyclone-knight-leveling-1-0",
    "https://mobalytics.gg/poe-2/builds/duelist-knight-1-0-cyclone-knight-blood-sand-tri-elemental",
    "https://mobalytics.gg/poe-2/builds/duelist",
    "https://maxroll.gg/poe2",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "empty_base_flags: Cyclone",
    "unparsed_passive: Honourbound",
    "unparsed_passive: Lead the Crusade",
    "unparsed_passive: Staggering Wounds",
    "unparsed_passive: Glory Generation",
    "defence_or_companion_caveat: Armour-to-Elemental",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.2,
        "map_clear_qol": 5.0,
        "sustained_boss_dps": 2.4,
        "survivability_recovery": 3.8,
        "budget_progression": 6.0,
        "pob2_accuracy": 4.0,
        "overall": 4.4
      },
      "sustainedDps": 1832.5,
      "burstDps": 5516.1,
      "life": 2132,
      "es": 0,
      "maxHits": {
        "phys": 2433,
        "fire": 6091,
        "cold": 3182,
        "lightning": 3384,
        "chaos": 7352
      },
      "resists": {
        "fire": 68,
        "cold": 36,
        "lightning": 40,
        "chaos": 71
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 6.8,
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 5.9,
        "survivability_recovery": 6.3,
        "budget_progression": 6.9,
        "pob2_accuracy": 6.2,
        "overall": 6.58
      },
      "sustainedDps": 10420.7,
      "burstDps": 10420.7,
      "life": 2732,
      "es": 0,
      "maxHits": {
        "phys": 3340,
        "fire": 10119,
        "cold": 9757,
        "lightning": 9757,
        "chaos": 10928
      },
      "resists": {
        "fire": 76,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~12-18 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.9,
        "sustained_boss_dps": 6.8,
        "survivability_recovery": 6.9,
        "budget_progression": 6.3,
        "pob2_accuracy": 6.6,
        "overall": 6.95
      },
      "sustainedDps": 36005.1,
      "burstDps": 36005.1,
      "life": 3136,
      "es": 0,
      "maxHits": {
        "phys": 3722,
        "fire": 12267,
        "cold": 11851,
        "lightning": 12267,
        "chaos": 12544
      },
      "resists": {
        "fire": 76,
        "cold": 75,
        "lightning": 76,
        "chaos": 75
      },
      "budget": "High Endgame (~40-60 Div)"
    }
  }
}
```
