# Charged Slash Bastion Knight (Duelist — Knight)

## Overview

- **Class / Ascendancy:** Duelist — Knight (`Righteous Bastion` -> `Esteemed Mentor` -> `Bannerlord: Kalguuran Standard` -> `Lead the Crusade: Crusade of Justice`)
- **Primary Skill & Loop:** `Charged Slash` (1H Sword + Shield) paired with `Bloodied Blade` (Readied-weapon enabler, Rage & Life Leech generator), `Shield Charge` (mobility + stun shockwave), `Herald of Thunder` (clear chains + Precision/Clarity carrier), `War Banner`, `Time of Need` + `Vitality I`, supported `Sword Slash` default attack (`Culling Strike II` + `Execute III` at Endgame), plus Ascendancy-granted `Summon Squire` and `Kalguuran Standard`.
- **Defensive Identity:** Pure Armour + max-cap Block (`52%`) with `Righteous Bastion` (Guard equal to 25% of Damage Blocked), `+88%` combined Armour-to-Elemental scaling (`Ornate Plate` + `Tawhoan Tower Shield`), `8%` additional Physical Damage Reduction, `78% / 77% / 78% / 75%` Endgame resistances, and `202.5/s` passive Life Regeneration (`+110.2/s` net after `Blood Rush` life-cost conversion).
- **Alternate Mapping Shield Option:** For pure speed-mapping over Pinnacle boss max-hit mitigation, `The Surrender` (Ezomyte/Stone Tower Shield) is a clean drop-in swap for on-block Life recovery, trading the rare `Tawhoan Tower Shield`'s `+2%` all max elemental resistances and `8%` additional Physical Damage Reduction.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/duelist/knight/charged_slash_bastion.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal gear & jewels** across all 7 loadouts, **0 PoB2 warnings** and **0 `auditInvariants`** on every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Knight skill databases, showcase guides, and ladder/SSFHC defensive benchmarks:

- [PoE2DB — Knight Ascendancy](https://poe2db.tw/us/Knight)
- [PoE2DB — Charged Slash](https://poe2db.tw/us/Charged_Slash)
- [PoE2DB — Righteous Bastion](https://poe2db.tw/us/Righteous_Bastion)
- [PoE2DB — Summon Squire](https://poe2db.tw/us/Summon_Squire)
- [PoE2DB — Kalguuran Standard](https://poe2db.tw/us/Kalguuran_Standard)
- [Mobalytics — New 1.0 Knight Squire Build (Mattjestic MultiGaming)](https://mobalytics.gg/poe-2/builds/duelist-knight-new-1-0-knight-squire-giant-s-blood-build)
- [Mobalytics — Alkaizer's SSFHC Knight](https://mobalytics.gg/poe-2/builds/duelist-knight-alkaizer-s-fangs-of-agnar-ssfhc)
- [Mobalytics — Duelist Builds Index](https://mobalytics.gg/poe-2/builds/duelist)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Bloodied Blade -> Charged Slash Readied Cadence:** Real 1.0 Knight footage demonstrates that `Charged Slash` shines when paired with a fast opener (`Bloodied Blade` with `Rage III` and `Life Leech III`) to keep the weapon Readied, maintain Rage/Leech, and unleash wide Lightning-converted slashes rather than spamming un-readied single strikes.
2. **Retaining Clear QoL (`Ancestral Call II`) over Sheet-Only Single-Target Padding:** Community showcases confirm `Ancestral Call II` dramatically smooths pack clear and boss overlap for melee sword strikes, even though PoB2 v0.26.0 does not model its extra ancestral strike repeats in `FullDPS`. We deliberately kept `Ancestral Call II` on the V3 6-link instead of chasing inflated paper DPS.
3. **Squire + Kalguuran Standard Synergy:** Early 1.0 Knight testing (e.g., Mattjestic & Alkaizer SSFHC progressions) highlights `Esteemed Mentor` (`Summon Squire` linked with `Meat Shield II` + `Minion Mastery`) as a zero-Spirit companion layer that inherits player scaling and synergizes with `Presence Present` and `Nourishing Ally`, while `Bannerlord (Kalguuran Standard)` + `Lead the Crusade (Crusade of Justice)` provides sustained Glory/Banner uptime on bosses.
4. **Honest Passive Sustain vs. Flask-Dependent Burst:** In prolonged 1.0 Pinnacle fights, high attack speed on `Charged Slash` drains mana pools rapidly (`169.3/s` in V2 -> only `48%` uptime). Routing `Price of Freedom` + `Blood Rush` + `Clarity II` + Solar/Topaz/Amethyst Mana Regeneration splits skill cost into `126.5/s` Mana (`173.7/s` regen, `+47.2/s` net) and `92.3/s` Life (`202.5/s` regen via `Ornate Plate` + `Time of Need` + `Vitality I` + `Bastion Ruby` regen rate, `+110.2/s` net), achieving **100.0% continuous uptime without flasks**.
5. **Rejecting PoB2 v0.26.0 Broken & Padded Supports:** Auditing supports against PoB2 v0.26.0 exposed two classes of traps:
   - **Broken melee supports under empty `baseFlags`:** `Heavy Swing` applies its `-10%` less Attack Speed penalty *without* its `+35%` more Melee Physical Damage (net `-10%` DPS loss), while `Concentrated Area`, `Clash`, and `Pursuit` evaluate as dead `x1.000`.
   - **Triggered-skill `FullDPS` padding traps:** `Armour Implosion` (`x4.01`), `Armour Explosion` (`x1.71`), and `Dismember I/II` (`x1.63`/`x2.75`) inject triggered secondary skills into `FullDPS` at full main-skill attack speed without modelling trigger conditions or cooldowns, while `Living Lightning` breaks main-skill DPS to `x0.000`. Every one of these was audited and excluded.
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`):** Every rare and magic gear item and jewel across all 7 loadouts (67 items total) is crafted directly via `POBMCP.pools` / `craft_item` with legal `Prefix`/`Suffix` counts (`<= 3P/3S` rare gear, `<= 1P/1S` magic gear, `<= 2P/2S` rare jewels), realistic T1/T2 mixes and natural roll variance, non-corrupted Artificer socket counts (`1` socket on 1H Swords, Shields, Helmets, Gloves, Boots; `2` sockets on Body Armour), valid `Quality: 0..20`, valid Runes/Soul Cores, legal Amulet `{enchant}Allocates Coming Calamity`, and authentic Charm base implicits.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Exact `damage_audit()` gap codes observed on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `empty_base_flags` | `Charged Slash` | PoB2 v0.26.0 leaves `baseFlags = {}` on all PoE2 1.0 Sword skills, disabling melee/area-conditional multipliers like `Heavy Swing` and `Concentrated Area` and under-reporting weapon-specific scaling. |
| `unmapped_skill_stat` | `Ancestral Call II` | Extra Ancestral Strike clear coverage and multi-hit behaviour are unmapped in PoB2's damage calc, so sheet DPS reflects only the single primary slash. |
| `unparsed_passive` | `Righteous Bastion` | Guard equal to `25%` of Damage Blocked is not parsed into EHP/Max Hit; real mitigation under active blocking is materially higher than PoB2's raw Max Hit. |
| `unparsed_passive` | `Lead the Crusade` | `3 Glory every 2 seconds` + Crusade of Justice uptime is unparsed; Banner/Crusade burst windows are excluded from static boss DPS. |
| `unparsed_passive` | `Staggering Wounds` | Unparsed stagger/ailment interaction line is omitted from sheet DPS. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` | Combined `+88%` of Armour applying to Elemental Damage (`Ornate Plate` + `Tawhoan Tower Shield`, `9,118.6` effective applied Armour) is caveated in PoB2's elemental hit formula; verify real elemental mitigation against large hits carefully. |
| `defence_or_companion_caveat` | `Companion` | `Summon Squire` damage/buff contribution and `Presence Present` / `Nourishing Ally` companion interactions are not added to player `FullDPS`. |

Additional clean-item constraint discovered in PoB2 v0.26.0: `Messer`, `Khanda`, and `Kalguuran Shortsword` implicits produce unparsed `mod.extra` lines. Using `Machete` (1H Sword) and `Tawhoan Tower Shield` guarantees **zero unparsed `mod.extra` mods** across all 7 loadouts.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS explicitly reported in parentheses). Zero unchecked charges, zero fake Shock/Flasks, zero custom config modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `2,452.8` *(2,847.1)* | `12,104.9` *(12,178.8)* | **`39,932.3`** *(40,123.4)* | **+1,528%** |
| **Pinnacle Burst DPS** *(Std Boss)* | `8,640.2` *(10,029.3)* | `25,366.7` *(25,521.5)* | **`39,932.3`** *(40,123.4)* | **+362%** |
| **Sustained Uptime (Passive)** | `28%` (mana starved) | `48%` (mana limited) | **`100.0%`** (Mana + Life) | **+72 pp** |
| **Life / ES** | `2,283 / 0` | `2,696 / 0` | **`3,402 / 0`** | **+1,119 Life** |
| **Armour / Evasion / Block** | `11,165 / 20 / 52%` | `12,891 / 21 / 52%` | **`10,362 / 23 / 52%`** | `+88% Arm->Ele`, `8% PDR` |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,104 / 8,154 / 8,154 / 5,436 / 9,132` | `3,779 / 9,629 / 9,629 / 9,629 / 10,784` | **`4,617 / 14,465 / 13,940 / 14,465 / 13,608`** | **+49% Phys / +71–166% Ele** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 61 / 75%` | `75 / 75 / 75 / 75%` | **`78 / 77 / 78 / 75%`** | **+3/+2/+17/0%** |
| **Spirit (Reserved / Total / Unreserved)** | `90 / 130 (40)` | `115 / 170 (55)` | **`147 / 221 (74)`** | `>= 0` clean |
| **PoB2 Warnings** | `1` (Herald Dex req) | `0` | **`0`** (all 7 loadouts) | **Fixed** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~10-15 Div)` | **`High Endgame (~35-50 Div)`** | Smooth 3-tier ramp |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Heavy Swing` (`-10%` broken), `Concentrated Area` (dead `x1.000`), and `Elemental Focus` (blocked Shock). Rebuilt the 6-link around `Elemental Armament II`, `Lightning Attunement`, `Elemental Penetration`, `Rapid Attacks II`, and `Close Combat II`; capped Lightning Resistance (`61% -> 75%`) and Dexterity (`0` warnings); integrated `Summon Squire`, `Kalguuran Standard`, `War Banner`, and `Herald of Thunder`.
- **V2 -> V3:** Solved the `48%` mana-sustain bottleneck completely by routing `Price of Freedom` + `Blood Rush` + `Clarity II` and adding `Time of Need` + `Vitality I` + `Ornate Plate` (`2.0%` Life regen implicit), turning `25.4k` burst / `12.1k` sustained into **`39.9k` continuous Pinnacle sustained DPS (`40.1k` Std Boss) at `100.0%` uptime**. Swapped `Close Combat II` -> `Ancestral Call II` to preserve real mapping clear QoL. Replaced the orphaned Blind-dependent `Blistering Sandstorm` branch across `L45..L90` by relocating the jewel socket from `11753` to `24912` (adjacent to `Lay Siege`) on `L65..L90` and allocating `Armed to the Teeth` + `15% Armour` (`Armed to the Teeth` + `Brutal` at `L45`), removing `unparsed_passive: Blistering Sandstorm` (`engineGaps` `8 -> 7`) while raising Armour (`9,831 -> 10,362`), Max Hits, and DPS (`+150`), and socketed `Sword Slash` with level-appropriate supports (`Execute I` -> `Culling Strike II` + `Execute III`) across all 7 loadouts (`0` `auditInvariants`). Re-crafted all 67 rare/magic gear items and jewels via native PoB2 `Crafted: true` `POBMCP.pools` with realistic T1/T2 mixes: single-socket `Stormbreaker` Machete (`+3` Melee Skills, `Perfect Iron Rune`), `Tawhoan Aegis` (`+2%` all max ele res, `8%` PDR, T2 Armour-to-Ele, `Greater Body Rune`), `Crusader Ornate Plate` (T1 Armour-to-Ele, `Soul Core of Jiquani` + `Soul Core of Tacati`), `Tempest Massive Mitts` (`+2` Melee Skills, `Greater Body Rune`), `Allocates Coming Calamity` Solar Amulet, 3 enchanted Charms, and legal 2P/2S endgame `Bastion Ruby` (`Block`, `Sword Damage`, `+1%` max Fire res, `Life Regen Rate`) and `Bastion Emerald` (`Attack Damage`, `Lightning Damage`, `Attack Speed`, `+1%` max Lightning res).

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Calibration: `5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`, `9.5+ = exceptional`.

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 6.8 | **7.4** | Smooth monotone L1->L90 tree, 0 warnings across all 7 loadouts, capped resists from Act 6 onward, early Squire + Bastion spike at L45; brief L65 9% mana downtime before L75 mana scaling keeps it below `8.0`. |
| `map_clear_qol` | 4.2 | 6.5 | **7.2** | `Ancestral Call II` + `Herald of Thunder` + `Shield Charge` + `Kalguuran Standard` clear cleanly, though a 2-button Readied melee strike cadence trails 1-button spin or ranged clear skills. |
| `sustained_boss_dps` | 2.8 | 5.8 | **7.0** | `39.9k` honest Pinnacle sustained DPS (`40.1k` Std Boss) at `100%` passive uptime with zero fake buffs or triggered traps; solid endgame bossing with additional unmodeled Readied/Squire/Crusade upside, below 60k+ dedicated meta bossers. |
| `survivability_recovery` | 4.5 | 6.6 | **7.8** | `3,402` Life, `52%` max Block + `Righteous Bastion` Guard, `78/77/78/75%` res, `13.9k–14.5k` Ele / `13.6k` Chaos max hits, `+88%` Arm-to-Ele, `8%` PDR, `+110.2/s` net Life regen; `4,617` Phys max hit and 0 ES cap it below `8.5`. |
| `budget_progression` | 6.0 | 7.0 | **6.7** | Realistic T1/T2 crafted progression from ~1–2 Div through ~10–15 Div to ~35–50 Div; `+3` Melee Machete, `+2` Melee Mitts, and `+2%` max-res Tower Shield are real endgame crafts rather than league-start drops. |
| `pob2_accuracy` | 3.8 | 6.4 | **6.7** | Zero warnings, zero `mod.extra`, 100% native `Crafted: true` legal gear & jewels, zero fake config buffs; ceiling constrained by PoB2 v0.26.0's empty `baseFlags`, unmapped `Ancestral Call II`, and unparsed Knight ascendancy/companion lines. |
| **`overall` (mean)** | **4.38** | **6.52** | **7.13** | **Strong, honest, legally crafted Endgame 1H Sword + Shield Knight.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml` with **0 errors and 0 PoB2 warnings**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life | Arm / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.6 | 6.0 | 50 | 63 / 26% | 0 / 0 / 0 / 0 | 55 / 50 / 50 / 50 / 50 | 0 / 1 | 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 126.7 | 375.4 | 855 | 1,878 / 34% | 69 / 50 / 44 / 0 | 1,013 / 2,758 / 1,710 / 1,527 / 855 | 30 / 30 | 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 2,178.7 | 2,178.7 | 1,743 | 4,097 / 38% | 75 / 75 / 75 / 10 | 2,085 / 6,972 / 6,972 / 6,972 / 1,937 | 70 / 113 | 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 8,049.9 | 8,863.3 | 2,539 | 8,937 / 52% | 75 / 75 / 75 / 75 | 3,239 / 10,156 / 10,156 / 10,156 / 10,156 | 140 / 210 | 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 17,357.2 | 17,357.2 | 2,797 | 10,566 / 52% | 76 / 75 / 75 / 75 | 3,614 / 11,654 / 11,188 / 11,188 / 11,188 | 140 / 210 | 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 20,669.2 | 20,669.2 | 2,983 | 11,348 / 52% | 76 / 75 / 76 / 75 | 3,859 / 12,429 / 11,932 / 12,429 / 11,932 | 140 / 213 | 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 40,123.4 / **39,932.3** | 40,123.4 / **39,932.3** | **3,402** | **10,362 / 52%** | **78 / 77 / 78 / 75** | **4,617 / 14,465 / 13,940 / 14,465 / 13,608** | **147 / 221** | **0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 167 / 137`, `Dex 147 / 147`, `Int 76 / 42` (all met).
- **Sustain:** Mana `37` cost (`126.5/s`) vs `173.7/s` regen (`+47.2/s` net); Life `27` cost (`92.3/s`) vs `202.5/s` regen (`+110.2/s` net).
- **Hit / Speed:** `100.0%` Hit Chance, `3.42` attacks/sec.
- **Item Legality & Unparsed Mods:** All 67 rare/magic gear items & jewels pass strict native `Crafted: true` / `POBMCP.pools` validation (`0` errors, `0` unparsed `mod.extra` mods across all 7 loadouts).

---

## Ledger Entry JSON

```json
{
  "slug": "charged_slash_bastion",
  "name": "Charged Slash Bastion Knight",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/duelist/knight/charged_slash_bastion.xml",
  "reportPath": "docs/gauntlet/builds/duelist/knight/charged_slash_bastion_report.md",
  "primarySkill": "Charged Slash",
  "weaponSetup": "1H Sword (Machete) + Armoured Tower Shield",
  "researchLinks": [
    "https://poe2db.tw/us/Knight",
    "https://poe2db.tw/us/Charged_Slash",
    "https://poe2db.tw/us/Righteous_Bastion",
    "https://poe2db.tw/us/Summon_Squire",
    "https://poe2db.tw/us/Kalguuran_Standard",
    "https://mobalytics.gg/poe-2/builds/duelist-knight-new-1-0-knight-squire-giant-s-blood-build",
    "https://mobalytics.gg/poe-2/builds/duelist-knight-alkaizer-s-fangs-of-agnar-ssfhc",
    "https://mobalytics.gg/poe-2/builds/duelist",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "empty_base_flags: Charged Slash",
    "unmapped_skill_stat: Ancestral Call II",
    "unparsed_passive: Lead the Crusade",
    "unparsed_passive: Righteous Bastion",
    "unparsed_passive: Staggering Wounds",
    "defence_or_companion_caveat: Armour-to-Elemental",
    "defence_or_companion_caveat: Companion"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 4.2,
        "sustained_boss_dps": 2.8,
        "survivability_recovery": 4.5,
        "budget_progression": 6.0,
        "pob2_accuracy": 3.8,
        "overall": 4.38
      },
      "sustainedDps": 2452.8,
      "burstDps": 8640.2,
      "life": 2283,
      "es": 0,
      "maxHits": {
        "phys": 3104,
        "fire": 8154,
        "cold": 8154,
        "lightning": 5436,
        "chaos": 9132
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 61,
        "chaos": 75
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 6.8,
        "map_clear_qol": 6.5,
        "sustained_boss_dps": 5.8,
        "survivability_recovery": 6.6,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.4,
        "overall": 6.52
      },
      "sustainedDps": 12104.9,
      "burstDps": 25366.7,
      "life": 2696,
      "es": 0,
      "maxHits": {
        "phys": 3779,
        "fire": 9629,
        "cold": 9629,
        "lightning": 9629,
        "chaos": 10784
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~10-15 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.0,
        "survivability_recovery": 7.8,
        "budget_progression": 6.7,
        "pob2_accuracy": 6.7,
        "overall": 7.13
      },
      "sustainedDps": 39932.3,
      "burstDps": 39932.3,
      "life": 3402,
      "es": 0,
      "maxHits": {
        "phys": 4617,
        "fire": 14465,
        "cold": 13940,
        "lightning": 14465,
        "chaos": 13608
      },
      "resists": {
        "fire": 78,
        "cold": 77,
        "lightning": 78,
        "chaos": 75
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
