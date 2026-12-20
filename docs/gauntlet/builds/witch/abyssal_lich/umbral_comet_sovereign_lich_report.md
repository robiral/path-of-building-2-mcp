# Umbral Comet Sovereign & Unwilling Offering Abyssal Lich (Witch — Abyssal Lich)

## Overview

- **Class / Ascendancy:** Witch — Abyssal Lich (`Umbral Well [26085]` -> `Soulless Form [33570]` -> `Eternal Life [28431]` -> `Unwilling Offering [2877]`)
- **Primary Skill & Loop:** Cold/Chaos Crit `Comet` (6-link, Level 20 Q20 scaled to Level 28 via `+4` Cold Spell `Dueling Wand`, `+3` All Spell `Solar Amulet`, and `+1` `Cold Mastery`: `Cold Attunement`, `Chaos Attunement`, `Rapid Casting II`, `Considered Casting`, `Cold Mastery`) accelerated to **`1.43` casts/sec** via `Umbral Well` Spirit stacking (`424 / 427` Spirit reserved across **`8x Skeletal Reaver`** [`+160%` Cast Speed], **`5x Skeletal Storm Mage`** [`+100%` Spell Damage], and **`2x Skeletal Frost Mage`** [`+20%` maximum Energy Shield], lowered in per-skeleton Spirit cost via `+18%` Minion Reservation Efficiency from ascendancy travel `51142` `6%` + Amulet anoint `Allocates Lord of Horrors` `12%` and `+4` Minion Skills on `Stoic Sceptre`), paired with self-targeted **`Soul Offering`** (`Unwilling Offering` burst, `includeInFullDPS="false"`), **`Elemental Weakness`** (`Focused Curse`), **`Frost Bomb`** (Cold Exposure), and weapon-granted `Spellslinger` (`Dueling Wand`) + `Discipline` (`Stoic Sceptre`).
- **Resource & Sustain Engine:** **`Soulless Form`** converts `6%` of maximum Life (`2,453`) into base Mana Regeneration scaled by tree (`Open Mind`, `Mana Blessing`, `Efficient Casting`, `Conservative Casting`) and gear Mana Regeneration Rate to **`716.3/s` passive Mana Regeneration** against `434.6/s` Mana expenditure (`305` Mana per `Comet`, `+281.7/s` net surplus) for **`100.0%` continuous passive uptime** without Mana Flask dependency. Because `Eternal Life` prevents Life changes while ES > 0, the build runs **zero `LifeCost` skills or supports** (`0` `EternalLifeWarning`).
- **Defensive Identity:** Pure-ES **`Eternal Life` + `Soulless Form` + `Heavy Buffer`** fortress (`9,856` Energy Shield, `2,453` Life, `1,232.0/s` ES Recharge): stacking `Soulless Form`'s `10%` ES bypass with `Heavy Buffer`'s `5%` ES bypass while `Eternal Life` locks Life creates **`15%` unconditional Damage Reduction while Energy Shield remains above 0**, producing **`14,048` Phys / `50,172` Fire / `50,172` Cold / `50,172` Lightning / `33,003` Chaos** Pinnacle Max Hits alongside `75 / 75 / 75 / 75%` capped resistances (`+71 / +26 / +26 / +79%` overcap), `Soul Core of Ticaba` (`-50%` Enemy Critical Damage Bonus), Freeze crowd control, and `Thawing` + `Amethyst` + `Cleansing` Charms.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/witch/abyssal_lich/umbral_comet_sovereign_lich.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** across all 7 loadouts, **0 PoB2 warnings** and **0 `auditInvariants`** on every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Witch Abyssal Lich databases, Spirit-stacking `Umbral Well` showcases, and community guides:

- [PoE2DB — Abyssal Lich Ascendancy](https://poe2db.tw/us/Abyssal_Lich)
- [PoE2DB — Umbral Well](https://poe2db.tw/us/Umbral_Well)
- [PoE2DB — Unwilling Offering](https://poe2db.tw/us/Unwilling_Offering)
- [PoE2DB — Soulless Form](https://poe2db.tw/us/Soulless_Form)
- [PoE2DB — Eternal Life](https://poe2db.tw/us/Eternal_Life)
- [PoE2DB — Comet](https://poe2db.tw/us/Comet)
- [PoE2DB — Skeletal Reaver](https://poe2db.tw/us/Skeletal_Reaver)
- [PoE2DB — Skeletal Storm Mage](https://poe2db.tw/us/Skeletal_Storm_Mage)
- [PoE2DB — Skeletal Frost Mage](https://poe2db.tw/us/Skeletal_Frost_Mage)
- [Mobalytics — Plants Abyssal Lich Guide (DEADRABB1T)](https://mobalytics.gg/poe-2/builds/plants-lich-deadrabb1t)
- [Mobalytics — MisoxShiru Abyssal Lich Builds](https://mobalytics.gg/poe-2/profile/misoxshiru/builds)
- [YouTube — MisoxShiru PoE2 Abyssal Lich Showcases](https://www.youtube.com/@MisoxShiru)
- [YouTube — DEADRABB1T PoE2 Abyssal Lich Guides](https://www.youtube.com/@DEADR4BB1T)
- [Maxroll — Path of Exile 2 Build Guides](https://maxroll.gg/poe2/)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Solving `Comet`'s Slow `2.4s` Cast Time Through `Umbral Well` + `Skeletal Reaver` Stacking:** Self-cast `Comet` feels sluggish without heavy Cast Speed, while minion-based Lich variants suffer minion AI body-blocking and respawn downtime on Pinnacle arenas. Converting `424 / 427` Spirit (`Dueling Wand` + `Stoic Sceptre` + `Vile Robe` + `Solar Amulet` + `Allocates Lord of Horrors`) into **`8x Skeletal Reaver`** (`+160%` Cast Speed), **`5x Skeletal Storm Mage`** (`+100%` Spell Damage), and **`2x Skeletal Frost Mage`** (`+20%` Max ES) lifts `Comet` to **`1.43` casts/sec** and **`118,339.7`** uncursed Pinnacle sustained DPS with zero minion micromanagement.
2. **Purging Redundant `Elemental Penetration` Support and Freeze-Breaking `Elemental Focus`:** Naive V1 ran `Elemental Penetration` alongside tree penetration and `Elemental Focus` (disabling Freeze/Chill). Because `Breath of Ice` (`15%`) + `Glaciation` (`18%`) + wheel travel nodes already deliver **`57%` Cold Penetration** — saturating Pinnacle bosses' `50%` Cold Resistance without wasting a gem or jewel slot — swapping out `Elemental Penetration` and `Elemental Focus` for **`Chaos Attunement`** and **`Cold Mastery`** preserves `Comet`'s full Freeze/Chill defensive layer, eliminates `penetration_floor_caveat`, and raises uncursed Pinnacle DPS by over `+35%`.
3. **Preserving Full `Comet` AoE Instead of Shrinking Clear With `Concentrated Area`:** Keeping `Comet`'s full meteor radius instead of socketing `Concentrated Area` preserves screen-chunking pack clear while `Chaos Attunement` (`+39.9%` net DPS via 0%-res Chaos extra damage) and `Cold Mastery` (`+1` Gem Level to L28) provide cleaner boss scaling without shrinking AoE.
4. **Honest Separation of `Unwilling Offering` (`Soul Offering`) & Curse Burst:** Because `combat_report(enemy="pinnacle")` strips `unwillingOfferingPower` and excludes unmaintained buffs/curses (`Soul Offering` and `Elemental Weakness`), headline DPS is reported strictly at **`118,339.7`** uncursed/unbuffed Pinnacle sustained DPS (`118,615.3` Standard Boss). Self-targeted `Soul Offering` burst (`149,135.9` Pinnacle alone; `149,344.5` combined with `Elemental Weakness`) is separated transparently rather than padded into the headline metric.
5. **Rejecting `Chaos Inoculation` & `Eldritch Empowerment` Traps:** Taking `Chaos Inoculation` would reduce `Soulless Form`'s `6% of max Life/sec` Mana Regeneration to `~0/s`, collapsing spell sustain; avoiding CI preserves `2,453` Life (`716.3/s` Mana Regen) while capping Chaos Resistance at `75%` (`33,003` Chaos Max Hit). Likewise, `Eldritch Empowerment` carries two unparsed ES-sacrifice lines and requires an unchecked config toggle (`+0%` in unconfigured `combat_report`), so `Umbral Well` + `Unwilling Offering` + `Soulless Form` + `Eternal Life` delivers stronger verified DPS with fewer engine gaps.
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`) & Base Lich XML Node IDs:** All rare gear and jewels across all 7 loadouts use `POBMCP.pools` / `craft_item` (`<= 3P/3S` rare gear, `<= 2P/2S` rare Sapphire jewels, non-corrupted socket caps: `2` Body Armour, `1` Wand/Sceptre/Helmet/Gloves/Boots, `0` Jewellery/Jewels/Flasks/Charms, `Quality: 0` Charms, `0` non-charm `mod.extra`). `<Spec nodes="...">` uses exact base Lich IDs (`26085` -> `Umbral Well`, `2877` -> `Unwilling Offering`, `33570` -> `Soulless Form`, `28431` -> `Eternal Life`) verified live on reload.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

`Comet` ships with fully populated `baseFlags` (`area`, `spell`), `Umbral Well`, `Soulless Form`, and `Eternal Life` parse with zero gaps, and pure ES + `Eternal Life` avoids `Armour-to-Elemental` and `Deflection` caveats, leaving **only 2 `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Comet` | `Q20` quality stat `base_spell_%_chance_to_echo` is unmapped in PoB2 v0.26.0; real in-game sustained DPS with occasional free `Comet` echoes is slightly higher than sheet output. |
| `unparsed_passive` | `Blackened Heart` (`Unwilling Offering`) | `Your Offerings can target Enemies in Culling range` on `Unwilling Offering [2877]` is unparsed in PoB2 v0.26.0; `Your Offerings affect you instead of your Minions` parses cleanly (`Soul Offering` raises live configured Pinnacle DPS to `149,135.9`, excluded from unbuffed `combat_report`). |

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with Standard Boss and `Soul Offering` + `Elemental Weakness` configured burst separated parenthetically). Zero fake config toggles, zero unchecked charges, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `36,370.0` *(36,370.0)* | `87,568.6` *(87,772.0)* | **`118,339.7`** *(118,615.3)* | **+225.4%** |
| **Pinnacle Burst DPS (Uncursed)** | `36,370.0` | `87,568.6` | **`118,339.7`** | **+225.4%** |
| **Offering / Curse Burst (`Soul Offering` + `Ele Weak`)** | `36,370.0` *(none)* | `113,708.1` | **`149,344.5`** *(Offering only: 149,135.9; Curse only: 118,697.9)* | Self-Offering boss burst |
| **Sustained Uptime (Passive)** | `100.0%` (`+20.8/s` thin margin) | `100.0%` (`+276.6/s` surplus) | **`100.0%`** (`+281.7/s` surplus) | **+379.3/s Mana Regen** |
| **Life / Energy Shield** | `2,395 / 5,278` | `2,426 / 9,122` | **`2,453 / 9,856`** | **+4,578 ES (+86.7%)** |
| **Cast Speed / Crit** | `1.02/s` (`20.4%` x `4.85`) | `1.33/s` (`22.0%` x `4.57`) | **`1.43/s`** (`22.2%` x `4.77`) | **+40% Cast Speed** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `8,604 / 30,730 / 30,730 / 30,730 / 8,333` | `13,158 / 46,992 / 46,992 / 46,992 / 31,168` | **`14,048 / 50,172 / 50,172 / 50,172 / 33,003`** | **+63% Phys/Ele, +296% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 34%` | `75 / 75 / 75 / 75%` | **`75 / 75 / 75 / 75%`** | **+41% Chaos (capped)** |
| **Spirit (Reserved / Total / Unreserved)** | `195 / 271 (76)` | `367 / 418 (51)` | **`424 / 427 (3)`** | **15 Umbral Souls active** |
| **PoB2 Warnings / Engine Gaps** | `0` / `2` | `0` / `2` | **`0` / `2`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~2-3 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | 1-set caster endgame ramp |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Elemental Focus` (restoring Freeze/Chill) and redundant `Elemental Penetration` in favor of `Chaos Attunement` and `Cold Mastery`; added `Allocates Lord of Horrors` (`+12%` Minion Reservation Efficiency) and `+3` Minion/Spirit `Stoic Sceptre` + `Vile Robe` Spirit prefix to scale Umbral Souls from `6` to `13` (`7x Reaver`, `4x Storm Mage`, `2x Frost Mage`); routed `Glaciation`, `Cruel Fate`, `Illuminated Crown`, `Heavy Buffer`, and `Patient Barrier`; added `Soul Offering`, `Elemental Weakness`, and `Frost Bomb`; capped Chaos Resistance (`34% -> 75%`), lifting Pinnacle sustained DPS from `36.4k` to `87.6k` and ES from `5,278` to `9,122`.
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame rares (`Umbral Frostfang` `Dueling Wand` with `Perfect Glacial Rune`, `Kulemak's Choir` `Stoic Sceptre` with `+4` Minion Skills & `Perfect Resolve Rune`, `Abyssal Shroud` `Vile Robe` with `Perfect Iron Rune` + `Soul Core of Ticaba`, `Hoarfrost Crown` `Ancestral Tiara`, `Gravechill Grips` `Sirenscale Gloves` with `Soul Core of Tacati`, `Rimewalk Sandals` `Sekhema Sandals`, `Wellspring Talisman` `+3` Spell `Solar Amulet`, `Frostbound Signet` & `Glacial Band` Cold-damage `Amethyst Rings`, `Lichbound Sash` 3-Charm `Fine Belt`, and two 4-mod Sapphire jewels `Umbral Hoarfrost Prism` & `Kulemak's Frost Shard`), removing redundant Cold Pen past 50% (`99% -> 57%`) and slotting `8x Skeletal Reaver` + `5x Skeletal Storm Mage` + `2x Skeletal Frost Mage` (`424 / 427` Spirit) to reach **`118,339.7`** Pinnacle sustained DPS, **`9,856`** ES, and **`14,048` Phys / `50,172` Ele / `33,003` Chaos** Pinnacle Max Hits.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.2 | 7.0 | **7.3** | Clean 0-warning, 0-invariant curve (`L1 Ice Nova -> L25 Frostbolt + Ice Nova -> L45 Comet + Umbral Well + Soulless Form -> L65 Eternal Life`) with capped `75/75/75/75%` resists from Act 6 onward; docked slightly for `Comet`'s Act 4 Tier 11 unlock and early Act 1–2 mana management before `Soulless Form`. |
| `map_clear_qol` | 5.0 | 7.0 | **7.4** | Full-radius `Comet` meteors at `1.43/s` (powered by `8x Skeletal Reaver`) plus Freeze shatter and `1.339x` MS clear packs smoothly with zero minion AI micro, though `Comet`'s impact delay and boss utility taps (`Soul Offering` / `Frost Bomb`) trail instant screen-wide projectile/Herald clearers. |
| `sustained_boss_dps` | 6.1 | 7.3 | **7.6** | `118,339.7` honest Uncursed Pinnacle sustained DPS (`118,615.3` Std Boss; `149,344.5` w/ `Soul Offering` + `Elemental Weakness`) at `100.0%` passive sustain (`+281.7/s` net Mana regen) plus unmodeled `Q20 Comet` echo chance and Freeze windows; grounded cleanly inside the `40k–200k` Pinnacle band. |
| `survivability_recovery` | 5.4 | 7.6 | **7.9** | `9,856` ES + `2,453` Life, `14,048` Phys / `50,172` Ele / `33,003` Chaos Pinnacle max hits (`15%` unconditional DR via `Soulless Form` + `Heavy Buffer` + `Eternal Life`), `75/75/75/75%` overcapped resists, `Soul Core of Ticaba` (`-50%` enemy Crit Bonus), `1,232/s` ES Recharge, and 3 ailment/curse Charms; capped at `7.9` by `0%` Block/Evasion and `5.0s` ES recharge delay without leech. |
| `budget_progression` | 6.9 | 7.2 | **6.7** | Single weapon set and zero chase uniques keep the progression ladder clean, but V3 still crafts full 6-affix ilvl 82 rares (`+4` Cold `Dueling Wand`, `+4` Minion/Spirit `Stoic Sceptre`, `+3` Spell `Solar Amulet`, `Perfect` Runes, `Soul Core of Ticaba`/`Tacati`, and two 4-mod Sapphire jewels, `~35-50 Div`). |
| `pob2_accuracy` | 7.4 | 7.9 | **8.0** | Zero warnings, zero `auditInvariants`, zero `empty_base_flags`, zero `penetration_floor_caveat`, 100% legal `Crafted: true` gear & jewels, verified live Abyssal Lich override IDs, and only **2** active `engineGaps` (`Comet` Q20 echo stat, `Unwilling Offering` culling-range line). |
| **`overall` (mean)** | **6.00** | **7.33** | **7.48** | **High-ES, 100%-sustained Spirit-stacking Cold Comet Abyssal Lich.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Stage / Pin) | Burst DPS | Life / ES | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.9 / 1.5 | 7.8 | 42 / 82 | 0 / 0 / 0 / 0 | 124 / 124 / 124 / 124 / 83 | 0 / 1 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 112.8 / 86.9 | 112.8 | 750 / 499 | 44 / 51 / 51 / 0 | 1,249 / 2,230 / 2,549 / 2,549 / 1,000 | 0 / 166 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 2,970.8 / 2,287.5 | 2,970.8 | 1,224 / 2,353 | 75 / 75 / 52 / 33 | 3,577 / 14,308 / 14,308 / 7,452 / 3,583 | 286 / 322 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 26,847.3 / 26,783.7 | 26,847.3 | 2,067 / 6,648 | 75 / 75 / 75 / 75 | 9,888 / 39,553 / 39,553 / 39,553 / 23,910 | 348 / 405 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 67,475.9 / 67,321.7 | 67,475.9 | 2,227 / 7,007 | 75 / 75 / 75 / 75 | 10,471 / 41,882 / 41,882 / 41,882 / 25,395 | 367 / 414 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 84,894.5 / 84,694.7 | 84,894.5 | 2,300 / 8,647 | 75 / 75 / 75 / 75 | 12,473 / 49,892 / 49,892 / 49,892 / 29,546 | 399 / 418 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 118,615.3 / **118,339.7** | **118,339.7** | **2,453 / 9,856** | **75 / 75 / 75 / 75** | **14,048 / 50,172 / 50,172 / 50,172 / 33,003** | **424 / 427** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 76`, `Dex 7`, `Int 329 / 157` (all item & gem requirements met cleanly).
- **Sustain (`Soulless Form`):** `305` Mana cost (`434.6/s` at `1.425` casts/sec) vs `716.3/s` passive Mana Regeneration (`+281.7/s` net surplus, `100.0%` uptime); `0` LifeCost (`Eternal Life` safe).
- **Cast Rate / Crit / Penetration:** `1.425` casts/sec, `22.23%` Crit Chance, `4.77x` Crit Multiplier, `57%` Cold Penetration (cleanly saturating Pinnacle `50%` Cold Resistance), `104,803.1` configured AverageDamage (`118,339.7` Uncursed Pinnacle / `118,615.3` Std Boss / `149,135.9` w/ `Soul Offering` / `149,344.5` w/ `Soul Offering` + `Elemental Weakness`).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Umbral Well [26085]`, `Unwilling Offering [2877]`, `Soulless Form [33570]`, `Eternal Life [28431]`), Anoint (`Allocates Lord of Horrors`), 22 Tree Notables (`Breath of Ice`, `Conservative Casting`, `Critical Overload`, `Cruel Fate`, `Dampening Shield`, `Direct Approach`, `Efficient Casting`, `Essence of the Mountain`, `Glaciation`, `Harsh Winter`, `Heavy Buffer`, `Ice Storm`, `Illuminated Crown`, `Mana Blessing`, `Melding`, `Open Mind`, `Patient Barrier`, `Practiced Signs`, `Pure Energy`, `Raw Destruction`, `Relentless Fallen`, `Spiral into Mania`), and 2 Socketed Rare Sapphire Jewels (`Umbral Hoarfrost Prism` [28544], `Kulemak's Frost Shard` [32671]).

---

## Ledger Entry JSON

```json
{
  "slug": "umbral_comet_sovereign_lich",
  "name": "Umbral Comet Sovereign & Unwilling Offering Abyssal Lich",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/witch/abyssal_lich/umbral_comet_sovereign_lich.xml",
  "reportPath": "docs/gauntlet/builds/witch/abyssal_lich/umbral_comet_sovereign_lich_report.md",
  "primarySkill": "Comet",
  "weaponSetup": "1H Wand (Dueling Wand) + Spirit Sceptre (Stoic Sceptre)",
  "researchLinks": [
    "https://poe2db.tw/us/Abyssal_Lich",
    "https://poe2db.tw/us/Umbral_Well",
    "https://poe2db.tw/us/Unwilling_Offering",
    "https://poe2db.tw/us/Soulless_Form",
    "https://poe2db.tw/us/Eternal_Life",
    "https://poe2db.tw/us/Comet",
    "https://poe2db.tw/us/Skeletal_Reaver",
    "https://poe2db.tw/us/Skeletal_Storm_Mage",
    "https://poe2db.tw/us/Skeletal_Frost_Mage",
    "https://mobalytics.gg/poe-2/builds/plants-lich-deadrabb1t",
    "https://mobalytics.gg/poe-2/profile/misoxshiru/builds",
    "https://www.youtube.com/@MisoxShiru",
    "https://www.youtube.com/@DEADR4BB1T",
    "https://maxroll.gg/poe2/",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Comet",
    "unparsed_passive: Blackened Heart"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.2,
        "map_clear_qol": 5.0,
        "sustained_boss_dps": 6.1,
        "survivability_recovery": 5.4,
        "budget_progression": 6.9,
        "pob2_accuracy": 7.4,
        "overall": 6.0
      },
      "sustainedDps": 36370.0,
      "burstDps": 36370.0,
      "life": 2395,
      "es": 5278,
      "maxHits": {
        "phys": 8604,
        "fire": 30730,
        "cold": 30730,
        "lightning": 30730,
        "chaos": 8333
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 34
      },
      "budget": "League Start (~2-3 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.0,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.3,
        "survivability_recovery": 7.6,
        "budget_progression": 7.2,
        "pob2_accuracy": 7.9,
        "overall": 7.33
      },
      "sustainedDps": 87568.6,
      "burstDps": 87568.6,
      "life": 2426,
      "es": 9122,
      "maxHits": {
        "phys": 13158,
        "fire": 46992,
        "cold": 46992,
        "lightning": 46992,
        "chaos": 31168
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
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.9,
        "budget_progression": 6.7,
        "pob2_accuracy": 8.0,
        "overall": 7.48
      },
      "sustainedDps": 118339.7,
      "burstDps": 118339.7,
      "life": 2453,
      "es": 9856,
      "maxHits": {
        "phys": 14048,
        "fire": 50172,
        "cold": 50172,
        "lightning": 50172,
        "chaos": 33003
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
