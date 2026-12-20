# Sunder Earthbreaker & Ancestral Slam Colossus (Warrior — Titan)

## Overview

- **Class / Ascendancy:** Warrior — Titan (`Earthbreaker` -> `Ancestral Empowerment` -> `Stone Skin` -> `Mysterious Lineage`)
- **Primary Skill & Loop:** Pure Physical 2H Mace `Sunder` (`Wave`, 6-link: `Pure Brutality`, `Heft`, `Heavy Swing`, `Rapid Attacks II`, `Aftershock II`) paired with `Armour Breaker` (`Armour Demolisher II`, `Rage III`, `Life Leech III` — active Armour Break producer enabling `Sunder`'s guaranteed Critical Hits on Fully Broken Armour and `Scavenged Plating` stacks), `Seismic Cry` (`Magnified Area II` — Warcry empower & Heavy Stun echo), `Hammer of the Gods` (`Concentrated Area`, `Execute III`, `Brutality II` — Glory Heavy-Stun finisher excluded from sustained `FullDPS`), `Leap Slam` (`Brink II`, `Rapid Attacks I` — mobility & stun priming), `Overwhelming Presence` (`Vitality II`, `Precision II`), `Scavenged Plating`, `Time of Need`, and supported `Mace Strike` (`Stun II`).
- **Keystone & Resource Engine:** **`Blood Magic`** converts `Sunder`'s `271` resource cost (`239.5/s`) entirely to Life, sustained at **`100.0%` continuous uptime** with `+408.9/s` net passive Life Regeneration (`648.4/s` gross via `Relentless`, `Hard to Kill`, `Hale Heart`, `Resilient Soul`, `Vitality II`, `Mysterious Lineage`'s travel regen, `Earthbreaker Ruby` + `Colossus Ruby` regen rate, and flat Life Regeneration rolls across `Abyssal Cuirass`, `Solar Amulet`, and `Plate Belt`). Accuracy hits `100.0%` against Pinnacle bosses via `Nimble Strength` (`Gain Accuracy Rating equal to your Strength`) + `Precision II` + ring accuracy without giving up Critical Hits via `Resolute Technique`.
- **Defensive Identity:** Pure 2H Armour + Massive Life Juggernaut (`4,592` Life, `37,558` Armour via `Abyssal Cuirass` + `Stone Skin` `50% more` Body Armour + `Sturdy Metal` `80% increased` Body Armour + `Heavy Armour`, `79%` Pinnacle PDR, `165%–195%` Armour-to-Elemental via `Prism Guard` + `Tempered Defences` + `Devoted Protector` + chest/helm suffixes, `+20%` Armour-to-Chaos via `Allocates Path of the Renegade`, `20%` reduced Critical Damage Bonus taken via `Battle-hardened`, `78% / 75% / 75% / 75%` Endgame resistances, and `Time of Need` periodic curse/ailment cleanse).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/warrior/titan/sunder_earthbreaker_titan.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare/magic gear & jewels** across all 7 loadouts, **0 PoB2 warnings** and **0 `auditInvariants`** on every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Warrior Titan Slam databases, written endgame guides, and YouTube gameplay showcases:

- [PoE2DB — Titan Ascendancy](https://poe2db.tw/us/Titan)
- [PoE2DB — Sunder](https://poe2db.tw/us/Sunder)
- [PoE2DB — Earthbreaker](https://poe2db.tw/us/Earthbreaker)
- [PoE2DB — Ancestral Empowerment](https://poe2db.tw/us/Ancestral_Empowerment)
- [PoE2DB — Stone Skin](https://poe2db.tw/us/Stone_Skin)
- [PoE2DB — Mysterious Lineage](https://poe2db.tw/us/Mysterious_Lineage)
- [PoE2DB — Hammer of the Gods](https://poe2db.tw/us/Hammer_of_the_Gods)
- [Maxroll — Earthshatter Titan Build Guide (Palsteron)](https://maxroll.gg/poe2/build-guides/earthshatter-titan-build-guide)
- [Mobalytics — 1.0 Ulf's Titan Sunder Slammer](https://mobalytics.gg/poe-2/builds/titan-sunder-slammer-ulfhednar)
- [Mobalytics — Behemoth Aftershock / Armour Stacking Titan (Carnarius)](https://mobalytics.gg/poe-2/builds/carnarius-behemoth-aftershock-armour-stacking-titan)
- [YouTube — Earthshatter Titan Full Build Guide (Palsteron)](https://www.youtube.com/watch?v=jQqzPKIVfio)
- [YouTube — Titan Slam Sunder Build Guide (Travic)](https://www.youtube.com/watch?v=m2795Se0TZk)
- [YouTube — Speedy Sunder Titan 1.0 (XTheFarmerX)](https://www.youtube.com/watch?v=iDO04LsirCM)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Keeping `Aftershock II` Over `Concentrated Area` on `Sunder`:** Community 1.0 Sunder showcases (Ulfhednar, XTheFarmerX, Travic) confirm that `Sunder`'s screen-cleaving shockwave width and overlapping Aftershocks (`Earthbreaker` + `Aftershock II`) define its clear and boss feel. Shrinking the fissure via `Concentrated Area` boosts single-hit sheet DPS (`x1.303`) at the expense of real clear coverage and overlap, whereas `Aftershock II` preserves full AoE, avoids extra Life cost multipliers, adds zero unmapped stat gaps, and still delivers **`83,498.3`** honest uncursed Pinnacle sustained DPS.
2. **Solving Heavy 2H Slam Costs via `Blood Magic` Instead of Mana-Flask Dependency:** At gem level 20+ (`+10` Melee Skills across `Massive Greathammer`, `Massive Mitts`, and `Solar Amulet`), `Sunder` carries a steep `271` resource cost per slam. Naive Mana-based V1 suffered `38.9%` uptime (`5.2k` sustained vs `13.4k` burst). Transitioning to **`Blood Magic`** at Act 6 (`L65`) alongside `Mysterious Lineage`, `Relentless`, `Hard to Kill`, `Hale Heart`, `Resilient Soul`, and `Vitality II` on proven-uptime `Overwhelming Presence` yields `648.4/s` Life regen vs `239.5/s` cost (`+408.9/s` net) for **`100.0%` continuous uptime without flasks**.
3. **Preserving `Sunder`'s Broken-Armour Guaranteed Crits (`Nimble Strength` vs. `Resolute Technique`):** Because `Sunder` automatically deals Critical Hits against enemies with Fully Broken Armour, taking `Resolute Technique` sacrifices genuine boss burst whenever `Armour Breaker` breaks boss armour. Routing `Nimble Strength` + `Precision II` + ring Accuracy achieves `100.0%` Hit Chance vs Pinnacle while keeping Critical Hits unlocked.
4. **Honest Separation of Glory Boss Finishers (`Hammer of the Gods`):** Unlike sustained slams, `Hammer of the Gods` requires full Glory built via Heavy Stuns. We keep `Hammer of the Gods` (`includeInFullDPS="false"`) as a true secondary Heavy-Stun finisher (`118,832.5` AverageDamage / `98,987.5` DPS vs Pinnacle at `100%` Hit Chance) without contaminating the headline `Sunder` sustained DPS figure.
5. **Rejecting Broken, Unmapped, and Padded Supports:** Auditing `Sunder` in PoB2 v0.26.0 purged `Upheaval` (`x0.636` net DPS penalty + unmapped fissure split) and `Fist of War II` (unmapped boost + steep cost multiplier) from V1, as well as all triggered/flask/rage traps (`Armour Explosion`, `Dismember`, `Concoct`, `Ambrosia`, `Rageforged`, `Hourglass`).
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`):** Every rare and magic item and jewel across all 7 loadouts is crafted via `POBMCP.pools` / `craft_item` with legal `Prefix`/`Suffix` counts (`<= 3P/3S` rare gear, `<= 1P/1S` magic gear, `<= 2P/2S` rare jewels), realistic T1/T2 rolls, non-corrupted Artificer socket caps (`2` on 2H Maces and Body Armour; `1` on Helmets, Gloves, Boots; `0` on Jewellery/Jewels/Flasks/Charms), legal `Quality: 0..20` gear, `Quality: 0` Charms, valid Runes/Soul Cores (`Perfect Iron Rune`, `Greater Iron Rune`, `Greater Body Rune`, `Soul Core of Jiquani`), legal `{enchant}Allocates Path of the Renegade`, and `0` non-charm `mod.extra` lines.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Unlike PoE2 1.0 Sword/Dagger skills, Warrior Mace skills ship with fully populated `baseFlags` (`area`, `attack`, `melee`), leaving **only 2 `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unparsed_passive` | `Earthbreaker` | `35% Surpassing chance for Slam Skills you use yourself to cause an Aftershock` is unparsed in PoB2 v0.26.0; real sustained DPS with Aftershock repeats (combined with `Aftershock II`) is materially higher than sheet single-wave DPS. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` | Combined `165%` Fire/Lightning and `195%` Cold Armour-to-Elemental (`61,970.7`–`73,238.1` effective applied Armour across `Abyssal Cuirass`, `Imperial Greathelm`, `Prism Guard`, `Tempered Defences`, and `Devoted Protector`) is evaluated pre-resistance in PoB2 v0.26.0, underestimating elemental armour mitigation on mid-sized hits. |

Additional clean-item constraint verified in PoB2 v0.26.0: `Cultist Greathammer`, `Zealot Greathammer`, `Fanatic Greathammer`, `Glorious Plate`, `Conqueror Plate`, and `Champion Cuirass` implicits emit unparsed `mod.extra` lines. Using `Massive Greathammer` and `Abyssal Cuirass` guarantees **zero unparsed `mod.extra` mods** across all 7 loadouts.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS in parentheses). Zero fake config toggles, zero unchecked charges, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `5,229.4` *(5,442.3)* | `63,967.4` *(64,120.0)* | **`83,498.3`** *(83,647.0)* | **+1,497%** |
| **Pinnacle Burst DPS** *(Std Boss)* | `13,434.1` *(13,981.1)* | `63,967.4` *(64,120.0)* | **`83,498.3`** *(83,647.0)* | **+522%** |
| **Secondary Glory Finisher (`Hammer of the Gods`)** | *(none)* | Enabled | **`118,832.5` AvgHit / `98,987.5` DPS** (Pin, `100%` Hit, excl. from `FullDPS`) | Heavy-Stun boss nuke |
| **Sustained Uptime (Passive)** | `38.9%` (mana starved) | `100.0%` (`Blood Magic`) | **`100.0%`** (`+408.9/s` net Life regen) | **+61.1 pp** |
| **Life / ES** | `3,456 / 0` | `4,365 / 0` | **`4,592 / 0`** | **+1,136 Life** |
| **Armour / Pinnacle PDR / Block** | `20,278 / 68% / 0%` | `32,694 / 77% / 0%` | **`37,558 / 79% / 0%`** | **+85% Armour** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `4,889 / 13,281 / 5,146 / 7,125 / 5,574` | `6,545 / 20,953 / 20,328 / 19,702 / 18,091` | **`7,041 / 23,261 / 21,887 / 21,195 / 19,090`** | **+44% Phys / +75–325% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `74 / 16 / 40 / 38%` | `77 / 75 / 75 / 75%` | **`78 / 75 / 75 / 75%`** | **+4/+59/+35/+37%** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 154 (124)` | `150 / 162 (12)` | **`150 / 162 (12)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `4` | `0` / `2` | **`0` / `2`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~10-15 Div)` | **`High Endgame (~30-45 Div)`** | Single-2H endgame ramp |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Upheaval` (`x0.636` penalty + unmapped) and `Fist of War II` (unmapped + cost drain); rebuilt `Sunder` (`Wave`) with `Pure Brutality`, `Heft`, `Heavy Swing`, `Rapid Attacks II`, and `Aftershock II`; transitioned to **`Blood Magic`** with `Overwhelming Presence` (`Vitality II`, `Precision II`), `Scavenged Plating`, `Time of Need`, `Armour Breaker`, `Seismic Cry`, and `Hammer of the Gods`; fixed all four resistances (`77/75/75/75%`) on ilvl 75 early-map gear (`Sacred Maul`, `Abyssal Cuirass`), taking Pinnacle sustained DPS from `5.2k` (`38.9%` uptime) to `64.0k` (`100.0%` uptime).
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame gear: `Earthbreaker Sovereign` (`Massive Greathammer`, `+5` Melee Skills, dual `Perfect Iron Rune`), `Stonekin Sovereign Plate` (`Abyssal Cuirass`, `Soul Core of Jiquani` + `Greater Iron Rune`, T1 Armour/Life/Arm-to-Ele/Life Regen), `Colossus Greathelm` (`Imperial Greathelm`, `Arm-to-Ele`, `Intelligence`), `Worldbreaker Mitts` (`Massive Mitts`, `+2` Melee Skills, `Attack Speed`), `Earthshaker Greaves` (`Tasalian Greaves`), `Ancestral Bloodstone` (`Solar Amulet`, `+3` Melee Skills, `Allocates Path of the Renegade`), `Tectonic Band` & `Monolith Loop` (`Amethyst Rings`), `Titanbound Girdle` (`Plate Belt`), and two legal 2P/2S Ruby jewels (`Earthbreaker Ruby` + `Colossus Ruby`), pushing Pinnacle sustained DPS to **`83,498.3`**, Life to **`4,592`**, Armour to **`37,558`**, and Pinnacle Max Hits to **`7,041` Phys / `21.2k–23.3k` Ele / `19.1k` Chaos**.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 6.9 | **7.4** | Smooth 0-warning, 0-invariant monotone L1 `Rolling Slam` -> L45 `Sunder` -> L65 `Blood Magic` curve with capped `75/75/75/75%` resists from Act 6 onward; early Acts 1–4 rely on Mana Flask taps (`22%–41%` passive mana uptime) before `Blood Magic` solves sustain completely. |
| `map_clear_qol` | 4.4 | 6.7 | **7.0** | `Sunder`'s long shockwave fissures with `Earthbreaker` + `Aftershock II` repeats and `Leap Slam` clear packs cleanly, though a deliberate `0.88` attacks/sec 2H slam animation and Warcry/Armour-Break cadence trail 1-button spin or ranged clear archetypes. |
| `sustained_boss_dps` | 3.1 | 7.0 | **7.5** | `83,498.3` honest Uncursed Pinnacle sustained DPS (`83,647.0` Std Boss) at `100.0%` passive sustain with zero fake buffs or traps, backed by unmodeled `Earthbreaker`/`Aftershock II` repeats, broken-armour guaranteed Crits, and `Hammer of the Gods` (`118.8k` AvgHit) finishers; grounded by heavy slam wind-up cadence. |
| `survivability_recovery` | 4.8 | 7.3 | **7.8** | `4,592` Life, `37,558` Armour (`79%` Pinnacle PDR), `7,041` Phys / `21.2k–23.3k` Ele / `19.1k` Chaos Pinnacle max hits, `78/75/75/75%` overcapped resists, `+408.9/s` net passive Life regen, `-20%` enemy Crit Bonus, and `Time of Need`; `0%` Block/ES and the `Armour-to-Elemental` caveat cap it below `8.0`. |
| `budget_progression` | 6.8 | 7.3 | **6.8** | Single-weapon-focus (only one 2H Mace needed, zero chase uniques) keeps progression cleaner than dual-weapon-set builds, but V3 still crafts ilvl 82 6-affix `+5` Melee Mace (`Perfect Iron Rune` x2), `+3` Melee Solar Amulet, `+2` Melee Mitts, and two 4-mod Ruby jewels (`~30-45 Div`). |
| `pob2_accuracy` | 5.5 | 7.8 | **8.0** | Zero warnings, zero `auditInvariants`, zero `empty_base_flags`, zero `unmapped_skill_stat`, 100% native `Crafted: true` legal gear & jewels (`0` non-charm `mod.extra`), and only **2** active `engineGaps` (`Earthbreaker`, `Armour-to-Elemental`). |
| **`overall` (mean)** | **4.93** | **7.17** | **7.42** | **Hard-hitting, ultra-tanky, mechanically clean 2H Blood Magic Sunder Titan.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life | Armour / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 3.0 | 13.9 | 58 | 111 / 0% | 0 / 0 / 0 / 0 | 67 / 58 / 58 / 58 / 58 | 0 / 1 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 163.3 | 396.7 | 943 | 1,443 / 0% | 70 / 40 / 71 / 0 | 1,070 / 3,143 / 1,572 / 3,252 / 943 | 0 / 30 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 922.5 | 3,361.0 | 1,955 | 6,294 / 0% | 75 / 62 / 62 / 20 | 2,456 / 7,820 / 5,145 / 5,145 / 2,444 | 90 / 114 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 26,872.5 | 26,872.5 | 3,073 | 23,899 / 0% | 75 / 75 / 75 / 75 | 4,651 / 12,971 / 13,589 / 12,971 / 12,752 | 150 / 162 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 55,115.6 | 55,115.6 | 4,071 | 23,894 / 0% | 76 / 75 / 75 / 75 | 5,759 / 19,626 / 19,462 / 18,934 / 16,748 | 150 / 162 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 54,887.1 | 54,887.1 | 4,425 | 28,930 / 0% | 76 / 75 / 75 / 75 | 6,419 / 21,959 / 21,808 / 21,201 / 18,260 | 150 / 162 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 83,647.0 / **83,498.3** | 83,647.0 / **83,498.3** | **4,592** | **37,558 / 0%** | **78 / 75 / 75 / 75** | **7,041 / 23,261 / 21,887 / 21,195 / 19,090** | **150 / 162** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 318 / 163`, `Dex 44 / 15`, `Int 53 / 48` (all met cleanly).
- **Sustain (`Blood Magic`):** Mana `0/s`; Life `271` cost (`239.5/s`) vs `648.4/s` passive Life Regeneration (`+408.9/s` net, `100.0%` uptime).
- **Hit / Speed / Damage:** `100.0%` Hit Chance, `0.88` attacks/sec, `94,472.4` AverageDamage per `Sunder` Wave (`83,498.3` Pinnacle / `83,647.0` Std Boss sustained & burst DPS).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Earthbreaker`, `Ancestral Empowerment`, `Stone Skin`, `Mysterious Lineage`), Keystone (`Blood Magic`), Anoint (`Path of the Renegade`), 25 Tree Notables (`Backup Plan`, `Battle Fever`, `Battle-hardened`, `Beef`, `Brutal`, `Cruel Methods`, `Devastation`, `Devoted Protector`, `Hale Heart`, `Hard to Kill`, `Heavy Armour`, `Nimble Strength`, `Polished Iron`, `Price of Freedom`, `Prism Guard`, `Relentless`, `Relentless Vindicator`, `Resilient Soul`, `Smash`, `Stand Ground`, `Sturdy Metal`, `Tempered Defences`, `Titanic`, `Unbending`, `Unnatural Resilience`), and 2 Socketed Rare Jewels (`Earthbreaker Ruby` [11753], `Colossus Ruby` [15484]).

---

## Ledger Entry JSON

```json
{
  "slug": "sunder_earthbreaker_titan",
  "name": "Sunder Earthbreaker & Ancestral Slam Colossus",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/warrior/titan/sunder_earthbreaker_titan.xml",
  "reportPath": "docs/gauntlet/builds/warrior/titan/sunder_earthbreaker_titan_report.md",
  "primarySkill": "Sunder (Wave)",
  "weaponSetup": "2H Mace (Massive Greathammer)",
  "researchLinks": [
    "https://poe2db.tw/us/Titan",
    "https://poe2db.tw/us/Sunder",
    "https://poe2db.tw/us/Earthbreaker",
    "https://poe2db.tw/us/Ancestral_Empowerment",
    "https://poe2db.tw/us/Stone_Skin",
    "https://poe2db.tw/us/Mysterious_Lineage",
    "https://poe2db.tw/us/Hammer_of_the_Gods",
    "https://maxroll.gg/poe2/build-guides/earthshatter-titan-build-guide",
    "https://mobalytics.gg/poe-2/builds/titan-sunder-slammer-ulfhednar",
    "https://mobalytics.gg/poe-2/builds/carnarius-behemoth-aftershock-armour-stacking-titan",
    "https://www.youtube.com/watch?v=jQqzPKIVfio",
    "https://www.youtube.com/watch?v=m2795Se0TZk",
    "https://www.youtube.com/watch?v=iDO04LsirCM",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unparsed_passive: Earthbreaker",
    "defence_or_companion_caveat: Armour-to-Elemental"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 4.4,
        "sustained_boss_dps": 3.1,
        "survivability_recovery": 4.8,
        "budget_progression": 6.8,
        "pob2_accuracy": 5.5,
        "overall": 4.93
      },
      "sustainedDps": 5229.4,
      "burstDps": 13434.1,
      "life": 3456,
      "es": 0,
      "maxHits": {
        "phys": 4889,
        "fire": 13281,
        "cold": 5146,
        "lightning": 7125,
        "chaos": 5574
      },
      "resists": {
        "fire": 74,
        "cold": 16,
        "lightning": 40,
        "chaos": 38
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 6.9,
        "map_clear_qol": 6.7,
        "sustained_boss_dps": 7.0,
        "survivability_recovery": 7.3,
        "budget_progression": 7.3,
        "pob2_accuracy": 7.8,
        "overall": 7.17
      },
      "sustainedDps": 63967.4,
      "burstDps": 63967.4,
      "life": 4365,
      "es": 0,
      "maxHits": {
        "phys": 6545,
        "fire": 20953,
        "cold": 20328,
        "lightning": 19702,
        "chaos": 18091
      },
      "resists": {
        "fire": 77,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~10-15 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.8,
        "budget_progression": 6.8,
        "pob2_accuracy": 8.0,
        "overall": 7.42
      },
      "sustainedDps": 83498.3,
      "burstDps": 83498.3,
      "life": 4592,
      "es": 0,
      "maxHits": {
        "phys": 7041,
        "fire": 23261,
        "cold": 21887,
        "lightning": 21195,
        "chaos": 19090
      },
      "resists": {
        "fire": 78,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "High Endgame (~30-45 Div)"
    }
  }
}
```
