# Shield Wall Avatar of Fire & Heat of the Forge Smith (Warrior — Smith of Kitava)

## Overview

- **Class / Ascendancy:** Warrior — Smith of Kitava (`Smith's Masterwork` -> `Flowing Metal` -> `Coal Stoker` -> `Forged in Flame` -> `Heat of the Forge: Fire Spell on Hit`)
- **Primary Skill & Loop:** 1H Mace (`Molten Hammer`) + High-Armour Tower Shield (`Tawhoan Tower Shield`, `1,330` Armour, `Legacy of Chernobog's Pillar`) **`Shield Wall`** converted to pure Fire via **`Avatar of Fire`**, detonated in fiery AoE cascades by `Fortifying Cry` (`Prolonged Duration II` + `Magnified Area II` + `Raging Cry`) and `Shield Charge` (`Rapid Attacks I` + `Impact Shockwave`), backed by `Infernal Cry` (`Prolonged Duration I`), `Herald of Ash` (`Clarity II` + `Vitality II` + `Precision II`), `Magma Barrier` (`Fire Mastery`), `Mace Strike` (`Rage II`), `Raise Shield`, and Ascendancy-granted **`Fire Spell on Hit`** (`Living Bomb` + `Controlled Destruction` + `Concentrated Area` + `Fire Exposure` + `Fire Mastery` — `5/5` enabled non-meta gems) triggering Fire spells automatically on melee hits.
- **Defensive Identity:** Immortal high-block elemental bastion uniting **`86% / 86% / 86% / 75%`** Endgame resistances (`75%` base + `+3%` `Bastion Furnace Wall` Max Fire Res + `+2%` `Soul Core of Puhuarte` + `+2%` `Unnatural Resilience` + `+4%` from four crafted `Ruby` jewels, all mirrored to Cold and Lightning via `Forged in Flame`), **`52%` max-cap Block** (`Vigilance` + `Unstoppable Barrier` + `Bastion Furnace Wall`), **`11,372` Armour** with **`180%` Fire/Lightning (`20,469.6` effective applied Armour) and `210%` Cold (`23,881.2` effective applied Armour) Armour-to-Elemental** (`Flowing Metal` `+50%` + Normal `Warlord Cuirass` implicit + `Bastion Furnace Wall` `+48%` + `Prism Guard` `+30%` + `Tempered Defences` `+15%` + passive travel), `8%` additional Physical Damage Reduction, `5%` Physical Damage taken as Fire (`Molten Being`), `3,293` Life, and **`100.0%` hybrid Mana + Life passive sustain** (`Price of Freedom` + `Blood Rush` + `Clarity II` + `Vitality II` + `Tecrod's Gaze`).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/warrior/smith_of_kitava/shield_wall_forged_bastion.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **70 native PoB2 `Crafted: true` legal rare gear/jewel items + 9 Normal items including all 7 `Smith's Masterwork` Normal Body Armours**, **0 PoB2 warnings** and **0 `auditInvariants`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 *Avatar of Fire Shield Wall* and *Fire Spell on Hit* Smith of Kitava community guides and skill databases:

- [PoE2DB — Smith of Kitava Ascendancy](https://poe2db.tw/us/Smith_of_Kitava)
- [PoE2DB — Forged in Flame](https://poe2db.tw/us/Forged_in_Flame)
- [PoE2DB — Fire Spell on Hit](https://poe2db.tw/us/Fire_Spell_on_Hit)
- [PoE2DB — Shield Wall](https://poe2db.tw/us/Shield_Wall)
- [PoE2DB — Living Bomb](https://poe2db.tw/us/Living_Bomb)
- [Mobalytics — Lexd's Avatar of Fire Shield Wall Smith of Kitava](https://mobalytics.gg/poe-2/builds/avatar-of-fire-smith-of-kitava-lexd)
- [Mobalytics — Warrior Smith of Kitava Builds Hub](https://mobalytics.gg/poe-2/builds/warrior/smith-of-kitava)
- [Maxroll — Smith of Kitava Ascendancy Overview](https://maxroll.gg/poe2/ascendancy-guides/smith-of-kitava-ascendancy-overview)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Shield Armour Double-Dipping (`Bastion Furnace Wall` + `Fortified Aegis` + `Greatest Defence`):** Real 1.0 *Avatar of Fire Shield Wall* builds (e.g., Lexd's showcase) center around stacking massive local Shield Armour because `Shield Wall`'s base hit scales directly from equipped Shield Armour. Crafting a `1,330`-Armour `Tawhoan Tower Shield` (`+269` flat Armour, `108%` inc Armour, `28%` inc Block), anointing `{enchant}Allocates Fortified Aegis` (`+100%` Armour from Shield), socketing four `27%` Shield Defence `Ruby` jewels, and taking `Greatest Defence` (`4%` Attack Damage per `75` Shield Armour) + `Lay Siege` (`+52%` Damage at `52%` Block) turns every point of Shield Armour into simultaneous offense and defence.
2. **Comparing `Legacy of Chernobog's Pillar` vs. `Perfect Iron Rune` on `Bastion Furnace Wall`:** An A/B live PoB2 test on our ilvl 82 `Tawhoan Tower Shield` confirmed that socketing **`Legacy of Chernobog's Pillar`** (`Gain 1% of damage as Fire damage per 2% Chance to Block` -> `+26%` Extra Fire at `52%` Block) outperforms `Perfect Iron Rune` (`+20%` local Shield Armour) by **`+13.5%` Uncursed Pinnacle Sustained DPS** (`88,376.9` vs `77,890.9`) with virtually identical max hits (`21,237` vs `19,044` Fire Max Hit when paired with Normal `Warlord Cuirass` + `Soul Core of Jiquani` + `Tecrod's Gaze`), while keeping **zero `mod.extra` lines**.
3. **Resolving the `Emergent Vigour` / `Tecrod's Gaze` Augment Limit Cleanly:** Early V3 testing socketed both `Emergent Vigour` (Helmet) and `Tecrod's Gaze` (`Warlord Cuirass`), triggering PoB2's augment-limit warning (`You are exceeding augment limit with: Emergent Vigour, Tecrod's Gaze`). Swapping the Helmet augment to `Perfect Body Rune` (`+90` maximum Life) cleared the warning across all 7 loadouts while preserving `3,293` Life and `100.0%` passive sustain.
4. **Solving Hybrid Mana + Life Sustain Without `Blood Magic`:** Unlike Build 1 (`Blood Magic`), Build 2 keeps a real Mana pool to fund both `Shield Wall` and triggered `Fire Spell on Hit` (`Living Bomb`). Routing `Price of Freedom` (`15%` Attack Cost Efficiency, `18%` Mana->Life) + `Blood Rush` (`6%` Skill Speed, `6%` Mana->Life) + `Clarity II` & `Vitality II` on always-active `Herald of Ash` + `Tecrod's Gaze` (`1.5%` Life Regen/s) + Mana Regeneration on Amulet and both `Ruby Rings` balances skill costs into **`186.7/s` Mana (`216.8/s` regen, `+30.1/s` net)** and **`135.2/s` Life (`163.3/s` regen, `+28.1/s` net)** — locking in **`100.0%` continuous passive Pinnacle uptime**.
5. **Enforcing PoB2's 9-Group Limit & `Meta` 5-Socket Cap (`Heat of the Forge`):** With `Mace Strike` (`Default Attack`), `Raise Shield` (`Default Attack`), and `Fire Spell on Hit` (`Tree:22541`) occupying `3` auto-granted slots, keeping `6` explicit player groups maintains an exact **`9 / 9`** bar with **0 warnings**. Inside `Fire Spell on Hit`, socketing `Living Bomb` (`L15 Q20`) + `Controlled Destruction` + `Concentrated Area` + `Fire Exposure` + `Fire Mastery` stays cleanly at **`5 / 5` non-meta gems** (`0` `meta_socket_limit_exceeded`).
6. **Strict Native PoB2 Crafting Legality (`Crafted: true` + Legal Normal `Warlord Cuirass`):** All 70 rare/magic gear items and jewels across all 7 loadouts are natively crafted via `POBMCP.crafting.make` with exact legal affix counts (`<= 3P/3S` rare gear, `<= 2P/2S` rare jewels), realistic roll variance, non-corrupted Artificer socket caps (`1` on 1H Mace, Shield, Helmet, Gloves, Boots; `2` on Normal Body Armour; `0` on Jewellery, Jewels, Flasks, Charms), `Quality: 0..20` (`Quality: 0` Charms), valid Runes/Soul Cores (`Soul Core of Citaqualotl`, `Legacy of Chernobog's Pillar`, `Soul Core of Jiquani`, `Tecrod's Gaze`, `Perfect Body Rune`, `Soul Core of Puhuarte`, `Soul Core of Tacati`), legal `{enchant}Allocates Fortified Aegis`, and **zero `mod.extra` lines**.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Exact `damage_audit()` gap codes observed on `L90 Endgame` (**3** active gaps — `Shield Wall` retains full `baseFlags` in PoB2 v0.26.0):

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Shield Wall` | `Shield Wall` gem quality stat (`shield_wall_damage_+%_final_when_slammed`) is unmapped in PoB2 v0.26.0, so the extra slam-detonation multiplier from `20%` quality is omitted from static sheet DPS. |
| `unparsed_passive` | `Smith's Masterwork` | The restriction line `"Can only use a Normal Body Armour"` is unparsed by PoB2 (all connected Masterwork bonuses such as `Flowing Metal` `+50%` Armour-to-Elemental parse cleanly). Enforced manually by equipping strictly `Rarity: NORMAL` Body Armours across `L45..L90`. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` | Combined `180%` Fire/Lightning (`20,469.6` effective applied Armour) and `210%` Cold (`23,881.2` effective applied Armour) from `Flowing Metal`, `Warlord Cuirass`, `Bastion Furnace Wall`, `Prism Guard`, `Tempered Defences`, and tree travel is evaluated against pre-resistance hit damage in PoB2 v0.26.0, conservatively underestimating elemental armour DR. |

Unmodeled situational upside kept outside the static uncursed Pinnacle headline: triggered `Fire Spell on Hit` (`Living Bomb` + `Fire Exposure` `-Fire Res`), `Fortifying Cry` Guard & shatter bursts, `Infernal Cry` empower, and `Magma Barrier` active-block procs.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS explicitly reported in parentheses). Zero unchecked conditions, zero curses, zero flasks, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `1,971.3` *(2,630.4)* | `53,901.6` *(56,071.5)* | **`88,376.9`** *(91,885.3)* | **+4,383%** |
| **Pinnacle Burst DPS** *(Std Boss)* | `8,564.6` *(11,428.5)* | `53,901.6` *(56,071.5)* | **`88,376.9`** *(91,885.3)* | **+932%** |
| **Sustained Uptime (Passive)** | `23.0%` (mana/life starved) | `100.0%` (Mana + Life) | **`100.0%`** (Mana + Life) | **+77.0 pp** |
| **Life / ES** | `3,047 / 0` | `2,802 / 0` | **`3,293 / 0`** | **+246 Life** |
| **Armour / Block** | `5,721 / 43%` | `10,381 / 52%` | **`11,372 / 52%`** | **+99% Arm, Max Block** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,713 / 11,478 / 11,631 / 11,478 / 4,761` | `4,140 / 15,432 / 15,687 / 15,432 / 11,208` | **`4,805 / 21,237 / 21,520 / 21,237 / 13,172`** | **+29% Phys / +85% Ele / +177% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 36%` | `83 / 83 / 83 / 75%` | **`86 / 86 / 86 / 75%`** | **+11/+11/+11/+39%** |
| **Spirit (Reserved / Total / Unreserved)** | `70 / 158 (88)` | `140 / 162 (22)` | **`140 / 162 (22)`** | `>= 0` clean |
| **PoB2 Warnings** | `0` | `0` | **`0`** (all 7 loadouts) | `0` clean |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~40-55 Div)`** | Shield + Mace + 4 Rubies |

### What Changed Between Iterations

- **V1 -> V2:** Replaced starter `Royal Tower Shield` (`43%` Block) and 5-link mana-starved `Shield Wall` (`23.0%` uptime, `36%` Chaos Res) with a high-armour `+Max Fire Res` `Vaal Tower Shield` (`52%` max Block), routed `Price of Freedom` + `Blood Rush` + `Unnatural Resilience`, anointed `Fortified Aegis`, upgraded to a 6-link `Shield Wall` (`Fire Attunement`, `Elemental Armament II`, `Elemental Penetration`, `Concentrated Area`, `Rapid Attacks II`), added `Clarity II` + `Vitality II` + `Precision II` onto `Herald of Ash`, capped Chaos Res (`75%`), and pushed Elemental Max Res to `83%` (`2.0k -> 53.9k` Pinnacle sustained DPS, `100.0%` uptime).
- **V2 -> V3:** Upgraded to native ilvl 82 crafted endgame gear and four Shield-Defence `+1%` Max Fire Res `Ruby` jewels (`Bastion Aegis Ruby I–IV`): `Bastion Furnace Wall` (`Tawhoan Tower Shield`, `1,330` Armour, `28%` inc Block, `+3%` Max Fire Res, `8%` PDR, `+48%` Arm-to-Ele, `Legacy of Chernobog's Pillar`), `Bastion Hearthmace` (`Molten Hammer`, `+4` Melee Skills, `96%` WED, `97–148` Fire, `27%` IAS, `Soul Core of Citaqualotl`), Normal `Warlord Cuirass` (`Soul Core of Jiquani` + `Tecrod's Gaze`), `Bastion Greathelm` (`Perfect Body Rune`, resolving the augment-limit warning cleanly), `Bastion Mitts` (`+2` Melee Skills, `Soul Core of Puhuarte`), `Bastion Talisman` (`+3` Melee Skills, `8%` inc max Life, `Allocates Fortified Aegis`), and `5/5` `Fire Spell on Hit` (`Living Bomb` `L15 Q20` + 4 supports). Raised Life (`2,802 -> 3,293`), Max Elemental Res to **`86/86/86%`**, Elemental Max Hits to **`21,237–21,520`**, and honest uncursed Pinnacle sustained DPS to **`88,376.9`** (`91,885.3` Std Boss; `78.95k` Hit + `9.42k` Ignite).

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.0 | **7.5** | Smooth monotone L1->L90 progression (`Rolling Slam -> Resonating Shield -> Shield Wall`) with 0 warnings and 0 `auditInvariants` across all 7 milestones; `52%` max Block and `75/75/75%` resists online by L45, `100%` sustain and `80/80/80/75%` resists from L65 onward. Modest L1–L25 single-target pace keeps it below `8.0`. |
| `map_clear_qol` | 5.4 | 7.0 | **7.3** | Tactile 2-button `Shield Wall` -> `Fortifying Cry` / `Shield Charge` fiery shatter explosions backed by `Herald of Ash` overkill burns and automatic `Fire Spell on Hit` (`Living Bomb`) procs; strong AoE detonator feel squarely in the `7.0–7.5` band, trailing 1-button spin/ranged screen clear. |
| `sustained_boss_dps` | 2.6 | 7.0 | **7.5** | `88,376.9` honest uncursed Pinnacle sustained DPS (`91,885.3` Std Boss; Hit + `9,424.0` Ignite) at `100.0%` passive Mana + Life sustain with zero curses or fake toggles, plus unmodeled `Fire Spell on Hit` (`Living Bomb` + `Fire Exposure`) and `Shield Wall` Q20 slam-shatter upside; solidly anchored in `7.0–7.9`. |
| `survivability_recovery` | 4.9 | 7.2 | **7.9** | **`86% / 86% / 86% / 75%`** resists (`+220%` Fire / `+62%` Cold & Light / `+68%` Chaos overcap), **`52%` max-cap Block** (`Vigilance` Life on block + `Fortifying Cry` Guard + `Magma Barrier`), `11,372` Armour (`180–210%` Arm-to-Ele, `8%` PDR, `5%` Phys->Fire), **`21,237–21,520`** Elemental and `13,172` Chaos Pinnacle max hits, and `+28.1/s` net Life regen; `4,805` Phys max hit and `0` ES anchor it cleanly at the top of `7.5–7.9`. |
| `budget_progression` | 6.5 | 7.0 | **6.6** | Single weapon setup + white `Warlord Cuirass` (`Smith's Masterwork`) and zero chase uniques, but Endgame V3 requires crafting a 6-affix ilvl 82 `1,330`-Armour `+3%` Max Fire Res `Tawhoan Tower Shield` (`Legacy of Chernobog's Pillar`), `+4` Melee `Molten Hammer`, `+3` Melee `Solar Amulet` (`Fortified Aegis`), `+2` Melee `Massive Mitts`, `Soul Core of Puhuarte`, `Tecrod's Gaze`, and four 4-mod Shield-Defence `+1%` Max Fire Res `Ruby` jewels (`~40–55 Div`). |
| `pob2_accuracy` | 7.6 | 7.7 | **7.8** | `0` warnings and `0` `auditInvariants` across all 7 loadouts (including `5/5` non-meta gems in `Fire Spell on Hit`), `0` `mod.extra`, 100% native `Crafted: true` legal gear & jewels + legal Normal Body Armour, full `baseFlags` on `Shield Wall`, and **3** documented `engineGaps` (`Shield Wall` Q20 unmapped stat, `Smith's Masterwork` normal-chest restriction, `Armour-to-Elemental` caveat -> `9.0 - 3 * 0.40 = 7.8`). |
| **`overall` (mean)** | **5.33** | **7.15** | **7.43** | **Near-immortal 86%-max-res, 52%-Block Avatar of Fire Shield Wall Smith of Kitava.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life | Arm / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.5 | 6.6 | 58 | 63 / 26% | 0 / 0 / 0 / 0 | 63 / 58 / 58 / 58 / 58 | 0 / 1 | 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 41.0 | 120.1 | 976 | 1,179 / 31% | 75 / 26 / 26 / 0 | 1,082 / 3,904 / 1,319 / 1,319 / 976 | 30 / 30 | 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 1,266.7 | 2,504.6 | 1,752 | 3,405 / 52% | 75 / 75 / 75 / 14 | 2,043 / 7,174 / 7,174 / 7,174 / 2,037 | 90 / 113 | 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 27,971.5 | 27,971.5 | 2,757 | 7,488 / 52% | 80 / 80 / 80 / 75 | 3,369 / 14,598 / 14,796 / 14,598 / 11,028 | 140 / 162 | 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 41,362.3 | 41,362.3 | 2,821 | 8,783 / 52% | 82 / 82 / 82 / 75 | 3,704 / 16,671 / 16,901 / 16,671 / 11,284 | 140 / 162 | 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 44,714.0 | 44,714.0 | 2,941 | 9,190 / 52% | 83 / 83 / 83 / 75 | 4,213 / 18,348 / 18,591 / 18,348 / 11,764 | 140 / 162 | 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 91,885.3 / **88,376.9** | 91,885.3 / **88,376.9** | **3,293** | **11,372 / 52%** | **86 / 86 / 86 / 75** | **4,805 / 21,237 / 21,520 / 21,237 / 13,172** | **140 / 162** | **0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 254 / 163`, `Dex 17 / 15`, `Int 117 / 113` (all met).
- **Sustain (Hybrid Mana + Life):** Mana `127` cost (`186.7/s`) vs `216.8/s` Mana Regeneration (`+30.1/s` net); Life `92` cost (`135.2/s`) vs `163.3/s` passive Life Regeneration (`+28.1/s` net).
- **Hit / Speed / Damage:** `100.0%` Hit Chance, `1.47` attacks/sec, `58,186.8` Average Damage, `9,424.0` Ignite DPS (`88,376.9` total Pinnacle sustained & burst DPS; `91,885.3` Standard Boss).
- **Item Legality & Unparsed Mods:** All 70 rare/magic gear items & jewels pass strict native `Crafted: true` / `POBMCP.pools` validation alongside 9 clean Normal items (`0` errors, `0` `auditInvariants`, `0` unparsed `mod.extra` mods across all 7 loadouts).

---

## Ledger Entry JSON

```json
{
  "slug": "shield_wall_forged_bastion",
  "name": "Shield Wall Avatar of Fire & Heat of the Forge Smith",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/warrior/smith_of_kitava/shield_wall_forged_bastion.xml",
  "reportPath": "docs/gauntlet/builds/warrior/smith_of_kitava/shield_wall_forged_bastion_report.md",
  "primarySkill": "Shield Wall",
  "weaponSetup": "1H Mace (Molten Hammer) + Tawhoan Tower Shield + Normal Warlord Cuirass",
  "researchLinks": [
    "https://poe2db.tw/us/Smith_of_Kitava",
    "https://poe2db.tw/us/Forged_in_Flame",
    "https://poe2db.tw/us/Fire_Spell_on_Hit",
    "https://poe2db.tw/us/Shield_Wall",
    "https://poe2db.tw/us/Living_Bomb",
    "https://mobalytics.gg/poe-2/builds/avatar-of-fire-smith-of-kitava-lexd",
    "https://mobalytics.gg/poe-2/builds/warrior/smith-of-kitava",
    "https://maxroll.gg/poe2/ascendancy-guides/smith-of-kitava-ascendancy-overview",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Shield Wall",
    "unparsed_passive: Smith's Masterwork",
    "defence_or_companion_caveat: Armour-to-Elemental"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.4,
        "sustained_boss_dps": 2.6,
        "survivability_recovery": 4.9,
        "budget_progression": 6.5,
        "pob2_accuracy": 7.6,
        "overall": 5.33
      },
      "sustainedDps": 1971.3,
      "burstDps": 8564.6,
      "life": 3047,
      "es": 0,
      "maxHits": {
        "phys": 3713,
        "fire": 11478,
        "cold": 11631,
        "lightning": 11478,
        "chaos": 4761
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 36
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.0,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.0,
        "survivability_recovery": 7.2,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.7,
        "overall": 7.15
      },
      "sustainedDps": 53901.6,
      "burstDps": 53901.6,
      "life": 2802,
      "es": 0,
      "maxHits": {
        "phys": 4140,
        "fire": 15432,
        "cold": 15687,
        "lightning": 15432,
        "chaos": 11208
      },
      "resists": {
        "fire": 83,
        "cold": 83,
        "lightning": 83,
        "chaos": 75
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 7.3,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.9,
        "budget_progression": 6.6,
        "pob2_accuracy": 7.8,
        "overall": 7.43
      },
      "sustainedDps": 88376.9,
      "burstDps": 88376.9,
      "life": 3293,
      "es": 0,
      "maxHits": {
        "phys": 4805,
        "fire": 21237,
        "cold": 21520,
        "lightning": 21237,
        "chaos": 13172
      },
      "resists": {
        "fire": 86,
        "cold": 86,
        "lightning": 86,
        "chaos": 75
      },
      "budget": "High Endgame (~40-55 Div)"
    }
  }
}
```
