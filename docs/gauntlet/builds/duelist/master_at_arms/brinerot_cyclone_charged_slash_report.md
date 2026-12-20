# Master at Arms — Brinerot Warband Dual Swords Cyclone & Charged Slash

## 1. Archetype Overview

- **Class / Ascendancy:** Duelist — Master at Arms (PoE2 1.0 *Conquerors of Wraeclast*)
- **Primary Skill:** `Cyclone` (Channelling Dual Swords / 2H Sword elemental Lightning/Cold attacker; `Bloodied Blade` + `Charged Slash` at L1 Act 1, transitioning to `Cyclone` from L25 Act 2 through L90 Endgame) linked with `Elemental Armament II`, `Lightning Attunement`, `Deliberation`, `Close Combat II`, and `Rapid Attacks II`.
- **Secondary / Synergy Loop:** `Conduit of the Stormy Seas` (granted by Brinerot Warband — throws WS2 2H Lightning Sword to drop two electrified Conduits), `Charged Slash` (`Lightning Attunement`, `Rapid Attacks II`, `Close Combat II`, `Electrocute` — projectile burst, Strike trigger for `Brinerot Arc`, and `Electrocute` primer for `The Storm Lord`), `Herald of Thunder` (`Elemental Armament II`, `Magnified Area II`, `Clarity II`, `Vitality II` — lightning clear chains + passive Mana & Life sustain carrier), plus supported weapon defaults across all 3 sets (`Sword Slash` with `Culling Strike II` + `Shock` on WS1/WS3 and `Shock` on WS2; `Parry` with `Shattering Parry` on WS1/WS2/WS3), keeping total counted groups strictly within PoB2 v0.26.0's `9`-group cap (`3` player + `6` Default Attack = `9/9`) with `0` warnings and `0` `auditInvariants`. Earlier campaign loadouts (`L45..L75`) also leverage `Combat Frenzy` / `Wind Dancer` / `Blade Conduit` while fewer weapon-set defaults are active.
- **Ascendancy Path (8 pts):**
  - `Lessons in War` (`635` -> **Brinerot: `Conduit of the Stormy Seas`**, `effectId=20051`) + all 4 Brinerot Warband notables:
    - `The Storm Lord` (`9029` — Targets you Electrocute are Shocked)
    - `Lightning Strikes` (`5252` — `Conduit of the Stormy Seas` triggers `Brinerot Arc` whenever you use a Strike inside its radius)
    - `Tsoatha's Blessing` (`62321` — Gain added Lightning Attack damage equal to 30% of the thrown weapon's Lightning damage)
    - `Deadly Current` (`2349` — `Conduit of the Stormy Seas` creates two Conduits and `Brinerot Arc` chains +1 time)
  - `Manifold Master` (`50042` via `34463` `+1 Passive Point`) -> +1 Weapon Set (3 total), 20% reduced Martial Weapon attribute requirements, 6 Weapon Set skill points, and free Weapon Mastery: **`Weapon Mastery: Pinpoint`** (`49122` — accuracy/crit precision focus).
- **Weapon Set Layout (3 Active Sets via `Manifold Master`, 100% native `Crafted: true` legal PoB2 gear):**
  - **WS1 (Main Spin-to-Win):** Dual Lightning/Cold `Sabres` (`Tempest Sovereign` + `Brinerot Sovereign`, ilvl 82, 3P/3S each: `Adds 9 to 226 Lightning`, `Adds 79 to 120 Cold`, `97%` Elemental Damage with Attacks, `28%` Attack Speed, `+4 to Level of all Melee Skills`, `64%` Crit Chance, 20% Quality, 1x `Perfect Storm Rune` -> Gem Level 32 `Cyclone` with `+2` Bracers & `+2` Amulet at `7.97 APS`, `147.4%` Movement Speed, `100%` Hit Chance).
  - **WS2 (Brinerot Conduit Thrower & 2H Swap):** High-Lightning 2H `Balanced Longsword` (`Tsoatha Conduit`, ilvl 82, 3P/3S: `Adds 14 to 317 Lightning`, `Adds 111 to 168 Cold`, `134%` Elemental Damage with Attacks, `28%` Attack Speed, `+4 Melee Skills`, `64%` Crit Chance, 20% Quality, 2x `Perfect Storm Rune` adding `2 to 80` Lightning). Snapshots massive 2H weapon Lightning damage into `Conduit of the Stormy Seas` for `Tsoatha's Blessing` (+30% added Lightning to all WS1 attacks) while remaining Cyclone-viable (`29.3k` Pinnacle / `30.2k` Boss DPS).
  - **WS3 (High-Crit Kopis Swap):** Dual Lightning/Cold `Kopis` (`Stormfang Kopis` + `Arcfang Kopis`, ilvl 82, 3P/3S, `15.1%` Crit Chance vs `9.4%` on Sabres, `+2 Melee Skills` each, 1x `Perfect Storm Rune`) for crit-focused windows while preserving `Parry` and `Cyclone` compatibility (note: `Cyclone` requires Dual Swords or 2H Sword and cannot be used with a shield).
- **Defensive Profile & Anoint:** High Evasion + layered Deflection avoidance speedster — `3,364` Life + `12,055` Evasion (`56%` Evade Chance) + `11,934` Deflection Rating (`61%` Deflect Chance via `Enduring Deflection` + Deflection cluster passives + legal `EvasionGrantsDeflection` suffixes on Chest, Helm, and Boots) + `75/75/75/75%` capped Elemental & Chaos Resistances + `147.4%` Movement Speed (`Corsair Coat` + `35%` MS `Drakeskin Boots` + `Escape Velocity` + `Afterimage` + `Freedom of Movement`) + `Solar Amulet` anointed with **`Deep Trance`** (`8%` Attack Speed, `15%` Cost Efficiency) + `Emboldened Avatar` (`+12%` Elemental Attack Damage lead-in, `+25%` Shock Chance, `+25%` Electrocute Buildup, `+25%` Freeze Buildup — replacing orphaned Block/Parry node `Knight of Chitus` across `L75..L90`) + 3-slot `Fine Belt` Charms (`Grounding Charm`, `Thawing Charm`, `Amethyst Charm`).

---

## 2. Video & Community Research

Real PoE2 1.0 (*Conquerors of Wraeclast*) guides, YouTube showcases, and community threads consulted before V2/V3 iteration:

- [Mobalytics — Ronarray Cyclone Duelist Leveling & Endgame Starter Guide](https://mobalytics.gg/poe-2/builds/cyclone-duelist-build-leveling-starter)
- [Mobalytics — Master at Arms Ascendancy & Lessons in War Guide](https://mobalytics.gg/poe-2/guides/master-at-arms)
- [PoE2DB — Conduit of the Stormy Seas & Brinerot Warband Database](https://poe2db.tw/us/Conduit_of_the_Stormy_Seas)
- [YouTube — Charged Slash & Storm Conduit Showcase](https://www.youtube.com/watch?v=gqn_IyEVJ-A)
- [YouTube — Ronarray Cyclone Speed & Tankiness Showcase #1](https://www.youtube.com/watch?v=SmhExEPYnqk)
- [YouTube — Ronarray Cyclone Endgame Showcase #2](https://www.youtube.com/watch?v=lN3vUaiq3CE)
- [r/PathOfExile2 — Conduit of the Stormy Seas & Tsoatha's Blessing Mechanics](https://www.reddit.com/r/PathOfExile2/comments/1ylrmwd/questions_about_masteratarms_conduit_of_the/)
- [r/pathofexile2builds — Warband Weapon Set Snapshotting Tech](https://www.reddit.com/r/pathofexile2builds/comments/1ylvxzk/inquiry_forge_of_the_molten_one_snapshotting/)
- [poe.ninja — Conquerors of Wraeclast Master at Arms Ladder](https://poe.ninja/)

### Concrete Reconsiderations Driven by Footage & CP1 Audits

1. **Removing `Elemental Focus` to Preserve `The Storm Lord` & `Combat Frenzy`:** Naive Cyclone drafts (V1) slot `Elemental Focus` for sheet DPS, which prevents inflicting Elemental Ailments and completely bricks both `The Storm Lord` (Electrocute -> Shock) and `Combat Frenzy` (Frenzy Charges on Electrocute/Freeze). Dropping `Elemental Focus` restored real-gameplay Shock, Chill/Freeze safety, and Frenzy generation.
2. **Catching Dead Supports (`Heavy Swing`, `Concentrated Area`, AND Unmapped `Elemental Confluence`):**
   - `damage_audit()` caught `empty_base_flags` on `Cyclone` (`Melee`, `Area`, `Channelling` missing), eliminating `Heavy Swing` and `Concentrated Area`.
   - `damage_audit()` also flagged `unmapped_skill_stat` on `Elemental Confluence` (`SupportElementalArmamentPlayerThree`), and direct `gems_apply` benchmarking proved it gave `+0.0%` DPS while adding `+19%` Mana/s. Replacing `Elemental Confluence` with `Elemental Armament II` and replacing redundant `Elemental Penetration` with point-blank `Close Combat II` boosted `Cyclone` baseline DPS cleanly with zero trap supports.
3. **Weapon-Set Snapshotting (`Manifold Master` + `Tsoatha's Blessing`):** Reddit/Mobalytics 1.0 tech highlighted equipping a high-Lightning 2H Sword in WS2 strictly to cast `Conduit of the Stormy Seas`, granting `+30%` of the 2H sword's flat Lightning roll as added Attack damage to fast Dual Sabres in WS1 (`7.97 APS`).
4. **Genuine Channelling Mana Sustain & 9-Group Slot Discipline on Legal 3P/3S Gear:** Dual Wield `Cross Strike` + Dexterity already capped `HitChance` at `100%`, letting us drop `Precision II`. Moving `Clarity II` + `Vitality II` directly onto `Herald of Thunder` alongside `Elemental Armament II` and `Magnified Area II` consolidates the L80–L90 bar to `3` player groups + `6` supported weapon-default groups (`Sword Slash` + `Parry` across WS1/WS2/WS3 = `9/9` slots, `0` warnings, `SpiritUnreserved = +83`), while legal T1 Mana Regeneration on `Solar Amulet` + both Rings (`163.7/s` passive regen) plus `Idol of Eeshta` (`15%` Cost Efficiency) and **`Deep Trance`** anoint (`15%` Cost Efficiency + `8%` AS) cleanly sustain Gem Level 32 `Cyclone` (`117.9/s` mana drain -> `sustainFrac = 1.000`, `sustainKnown = true`) even before unparsed `Perpetual Motion` (`25%` Channelling Mana Cost Efficiency).
5. **Evasion + Legal Deflection Layering & `Emboldened Avatar` Synergy:** Dropping the orphaned Block/Parry notable `Knight of Chitus` (plus `35623`) across `L75..L90` in favor of `Elemental Attack Damage` + `Emboldened Avatar` (`+25%` Shock Chance, `+25%` Electrocute Buildup, `+25%` Freeze Buildup) removes every `orphaned_mechanic` invariant while boosting `Cyclone` DPS (`+649` Pinnacle DPS) and Brinerot ailment reliability; legal `EvasionGrantsDeflection` suffixes on `Corsair Coat`, `Freebooter Cap`, and `Drakeskin Boots` plus `Enduring Deflection` maintain `11,934` Deflection Rating (**`61%` Deflect Chance**) alongside `12,055` Evasion (`56%` Evade) and `147.4%` Movement Speed.

---

## 3. PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Exact 9 gaps detected by `damage_audit()` on `L90 Endgame` (WS1) — **note that Brinerot Warband is among the most under-modeled ascendancy paths in PoB2 v0.26.0**:

| Code | Subject | Severity | Practical Impact on PoB2 Output |
|---|---|---|---|
| `empty_base_flags` | `Cyclone` | High | Missing `ModFlag.Melee`, `ModFlag.Area`, and `ModFlag.Channelling`. Breaks `Heavy Swing`, `Concentrated Area`, and `Burgeon II` (`affectedSupports: []` in V2/V3 after cleanup). |
| `unparsed_passive` | `Tsoatha's Blessing` (`62321`) | High | `Gain added Lightning Attack damage equal to 30% of thrown weapon's Lightning damage` is completely unparsed — omits ~`+62` average flat Lightning Attack damage (`30%` of WS2's legal `16–397` Lightning roll including 2x `Perfect Storm Rune`) from every WS1 hit. |
| `unparsed_passive` | `Lightning Strikes` (`5252`) | High | `Conduit of the Stormy Seas also Triggers Brinerot Arc when you use a Strike within its radius` is completely unparsed — omits rapid triggered `Brinerot Arc` procs. |
| `unparsed_passive` | `Deadly Current` (`2349`) | High | `Brinerot Arc Chains an additional time` and `Conduit of the Stormy Seas creates two Conduits` are unparsed — omits double Conduit proc rate and AoE chaining. |
| `unparsed_passive` | `The Storm Lord` (`9029`) | High | `Targets you Electrocute are Shocked` is unparsed — omits consistent boss Shock (`+20%+` more damage taken). |
| `unparsed_passive` | `Perpetual Motion` (`15435`) | Medium | `25% increased Mana Cost Efficiency of Channelling Skills` is unparsed — real-game Cyclone mana drain is ~20% lower than PoB2's `117.9/s`. |
| `unparsed_passive` | `Manifold Master` (`50042`) | High | Free per-Weapon-Set Mastery text unparsed (same `PassiveSpec.lua` `allocMode` auto-level bug as Build 1; worked around cleanly by allocating only `Weapon Mastery: Pinpoint` at `allocMode=0`). |
| `defence_or_companion_caveat` | `Deflection` (`61%`) | Medium | PoB2 v0.26.0 omits `61%` Deflect Chance (`11,934` Deflection Rating) from all Max Hit Taken numbers below 100%, understating true hit survivability on deflected hits. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` (`9%`) | Medium | Negligible on this pure-Evasion build (`11` Armour, `0.99` applied). |

**Real-Gameplay vs. PoB2 Headline DPS:** Because PoB2 v0.26.0 parses **zero** of the 4 Brinerot Warband damage notables (`Tsoatha's Blessing`, `Lightning Strikes`, `Deadly Current`, `The Storm Lord`), the verified **`30,882.7` Pinnacle (`31,825.0` Standard Boss)** sustained Cyclone DPS represents only the bare Dual-Sabre melee spin baseline (and excludes `Herald of Thunder` and `Charged Slash` procs).

---

## 4. V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

V3 endgame numbers are measured directly on the 100% native `Crafted: true` legal-gear `L90 Endgame` XML via `combat_report(enemy="pinnacle")` (headline Pinnacle values) and `combat_report(enemy="boss")` (reported separately below), with `resistancePenalty = -60`, zero unchecked charges/buffs, and zero flask-drain traps. Historical V1/V2 rows retain their earlier Boss-profile draft snapshots for iteration traceability; all 6-axis grades across V1/V2/V3 use one unified strict anti-inflation calibration.

| Metric (`L90 Endgame`, WS1) | V1 (Initial Draft) | V2 (Post-Audit Draft) | V3 (Legal-Gear Final) | Delta (V1 -> V3) |
|---|---:|---:|---:|---:|
| PoB2 Warnings / Item Validation Errors | 1 (`Str 62/75`) / — | 0 / — | **0 / 0** | Clean & verified |
| **Pinnacle Sustained DPS (`enemy="pinnacle"`)** | — | — | **30,882.7** | Headline Pinnacle |
| **Pinnacle Burst DPS (`enemy="pinnacle"`)** | — | — | **30,882.7** | Headline Pinnacle |
| Standard Boss Sustained / Burst DPS (`enemy="boss"`) | 4,288.2 / 4,288.2 | 13,898.9 / 16,174.1 | **31,825.0 / 31,825.0** | +642.2% sustained |
| Attack Speed (Cyclone APS) | 5.44 | 6.81 | **7.97** | +46.5% |
| Mana Sustain Fraction (`sustainKnown`) | 1.000 (`false`) | 1.000 (`true`) | **1.000 (`true`)** | Verified infinite spin |
| Passive Mana Regen / Cost per Sec | 47.4 / 38.2 | 81.0 / 65.6 | **163.7 / 117.9** | +45.8/s net (L32 gem) |
| Life / ES | 2,142 / 0 | 2,515 / 0 | **3,364 / 0** | +1,222 Life |
| Evasion (Evade%) | 7,541 (45%) | 12,903 (57%) | **12,055 (56%)** | +4,514 EV |
| Deflection Rating (Deflect%) | 0 (0%) | 6,839 (42%) | **11,934 (61%)** | +61% Deflect layer |
| Movement Speed | 131.0% | 141.0% | **147.4%** | +16.4% MS |
| Resists (Fire/Cold/Light/Chaos) | 75/75/64/75 | 75/75/75/75 | **75/75/75/75** | Capped |
| Phys Max Hit (excl. Deflect) | 2,221 | 2,611 | **3,491** | +1,270 (+57.2%) |
| Fire / Cold / Light Max Hit | 7,650 / 7,650 / 5,492 | 8,982 | **12,014** | +6,522 Light (+118.8%) |
| Chaos Max Hit | 8,568 | 10,060 | **13,456** | +4,888 (+57.1%) |
| Unreserved Spirit | 40 | 7 | **83** | Clean margin |
| Estimated Budget | ~6 Div | ~18 Div | **~65 Div** | 3x WS + 2x active 4-mod Emeralds |

### Honest Anti-Inflation Cold Grades (0.0–10.0)

Calibration: `5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`, `9.5+ = exceptional`.

| Grade Axis | V1 | V2 | V3 | V3 Rationale |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 6.8 | **7.3** | Smooth L1 `Bloodied Blade` + `Charged Slash` -> L25 `Cyclone` + `Herald of Thunder` -> L45 Brinerot (`1.000` Mana sustain from Act 4 onward) with 0 warnings at all 7 milestones. |
| `map_clear_qol` | 5.8 | 7.6 | **8.1** | Very strong `147.4%` MS `7.97 APS` continuous `Cyclone` + `Herald of Thunder` + dual-Conduit `Brinerot Arc` chains; held below 8.5 because Conduit throw setup adds minor cadence friction on tanky rares. |
| `sustained_boss_dps` | 3.0 | 5.5 | **6.5** | `30.9k` verified Pinnacle baseline sustained DPS (`31.8k` Standard Boss) at `1.000` passive Mana sustain on 100% legal gear; real DPS benefits materially from unparsed Brinerot Warband, but cold scoring reflects verifiable PoB2 output only. |
| `survivability_recovery` | 4.0 | 5.8 | **6.4** | Strong avoidance (`56%` Evade + `61%` Deflect, `75%` all resists, `3,364` Life, `12.0k–13.5k` Ele/Chaos Max Hits, 3 Charms), but `3,491` raw un-deflected Phys Max Hit with zero Armour/Block/ES and no elemental Life Leech leaves one-shot exposure on Pinnacle slams. |
| `budget_progression` | 5.4 | 6.0 | **6.1** | Fully rare-craftable campaign/early-map progression, but crafting 3 endgame weapon sets (`2x +4 Melee` T1 Ele Sabres + 2H `+4 Melee` Conduit Longsword + Dual Kopis), `Deep Trance` anoint, 2x active 4-mod Emeralds (a 3rd crafted jewel, `Storm Emerald`, sits unallocated in the L90 tree socket layout), and Perfect Runes realistically runs ~65 Div. |
| `pob2_accuracy` | 4.4 | 4.5 | **4.6** | Zero warnings, zero `auditInvariants`, zero broken supports (`affectedSupports: []`), and verified `sustainKnown=true`, but severely penalized because all 4 core Brinerot Warband ascendancy notables, `Perpetual Motion`, `Manifold Master`, and `61%` Deflection Max Hit are unparsed in PoB2 v0.26.0. |
| **`overall` (mean)** | **4.60** | **6.03** | **6.50** | Fast legal-gear PoE2 1.0 map clearer held back in cold PoB2 scoring by 4 unparsed Brinerot ascendancy notables, ~65 Div 3-weapon-set crafting cost, and evasion-class raw Phys Max Hit ceiling. |

---

## 5. Full 7-Loadout Progression Table (V3 Consolidated XML)

Every loadout uses `<Build characterLevelAutoMode="true">`, auto-scales to its exact target `sharedLevel`, uses 100% native `Crafted: true` legal rare/magic gear & jewels, and passes `validate_gauntlet_xml` with **0 errors and 0 warnings across all populated Weapon Sets**:

| Loadout | Auto Lvl | Passives (Asc) | Eval Profile | Main Skill | Sustained DPS | Burst DPS | Life | EV (Evade%) / Deflect% | Res (F/C/L/Ch) | Phys / Ele / Ch Max Hit | Spirit Unres | Warnings |
|---|---:|---:|---|---|---:|---:|---:|---|---|---|---:|---:|
| `L1 Act 1` | 1 | 0 (0) | Mapping (0) | Bloodied Blade | 1.0 | 4.0 | 74 | 81 (37%) / 0% | 10/10/10/0 | 74 / 82 / 74 | 100 | 0 |
| `L25 Act 2` | 25 | 28 (0) | Mapping (-10) | Cyclone | 157.8 | 283.7 | 833 | 754 (48%) / 0% | 68/51/61/0 | 833 / 1,700–2,603 / 833 | 40 | 0 |
| `L45 Act 4` | 45 | 56 (4) | Mapping (-30) | Cyclone | 1,179.2 | 1,179.2 | 1,632 | 1,950 (47%) / 0% | 75/72/75/24 | 1,632 / 5,829–6,528 / 2,147 | 13 | 0 |
| `L65 Act 6` | 65 | 89* (6) | Mapping (-50) | Cyclone | 7,508.2 | 7,508.2 | 2,484 | 8,507 (62%) / 0% | 75/75/75/75 | 2,582 / 9,936 / 9,936 | 78 | 0 |
| `L75 Early Maps` | 75 | 99* (8) | Boss (-60) | Cyclone | 16,906.4 | 16,906.4 | 2,976 | 10,556 (59%) / 53% | 75/75/75/75 | 3,092 / 11,904 / 11,904 | 48 | 0 |
| `L80 Mid Maps` | 80 | 104* (8) | Boss (-60) | Cyclone | 18,629.0 | 18,629.0 | 3,145 | 11,011 (55%) / 48% | 75/75/75/75 | 3,267 / 12,580 / 12,580 | 83 | 0 |
| `L90 Endgame` | 90 | 114* (8) | **Pinnacle (-60)** | Cyclone | **30,882.7** | **30,882.7** | **3,364** | **12,055 (56%) / 61%** | **75/75/75/75** | **3,491 / 12,014 / 13,456** | **83** | **0** |

*\*`L65+` allocates `34463` (`Passive Points`, +1 bonus point) alongside `Manifold Master`, so normal passives are +1 (`89 / 99 / 104 / 114`) to auto-scale to exact `L65 / L75 / L80 / L90`. `L45` takes Brinerot 4-pt path first (without `34463`), using exact `56` passives. `L90 Endgame` Standard Boss (`enemy="boss"`) reference: **31,825.0** sustained / **31,825.0** burst DPS.*

### Endgame (`L90 Endgame`) 3-Weapon-Set Comparison (`Manifold Master`)

| Weapon Set | Equipped Weapons | Role | Pinnacle DPS | Standard Boss DPS | Speed / Crit | MS | Mana/s vs Regen | Warnings |
|---|---|---|---:|---:|---|---:|---|---:|
| **WS1** | Dual `+4 Melee` Lightning/Cold `Sabres` | Primary Spin-to-Win Cyclone (L32) | **30,882.7** | **31,825.0** | 7.97 APS / 9.4% | **147.4%** | 117.9 vs 163.7 | 0 |
| **WS2** | 2H `+4 Melee` `Balanced Longsword` | Conduit Thrower (`Tsoatha's Blessing`) | 29,304.4 | 30,223.3 | 8.64 APS / 8.2% | 144.5% | 90.0 vs 163.7 | 0 |
| **WS3** | Dual `+2 Melee` Lightning/Cold `Kopis` | High-Crit Swap | 23,652.4 | 24,380.6 | 7.17 APS / **15.1%** | 147.4% | 90.0 vs 163.7 | 0 |

---

## 6. Ledger Entry JSON

```json
{
  "slug": "brinerot_cyclone_charged_slash",
  "name": "Brinerot Warband Dual Swords Cyclone & Charged Slash Master at Arms",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/duelist/master_at_arms/brinerot_cyclone_charged_slash.xml",
  "reportPath": "docs/gauntlet/builds/duelist/master_at_arms/brinerot_cyclone_charged_slash_report.md",
  "primarySkill": "Cyclone",
  "weaponSetup": "WS1: Dual Lightning/Cold Sabres / WS2: 2H Lightning Balanced Longsword (Conduit) / WS3: Dual Crit Kopis",
  "researchLinks": [
    "https://mobalytics.gg/poe-2/builds/cyclone-duelist-build-leveling-starter",
    "https://mobalytics.gg/poe-2/guides/master-at-arms",
    "https://poe2db.tw/us/Conduit_of_the_Stormy_Seas",
    "https://www.youtube.com/watch?v=gqn_IyEVJ-A",
    "https://www.youtube.com/watch?v=SmhExEPYnqk",
    "https://www.youtube.com/watch?v=lN3vUaiq3CE",
    "https://www.reddit.com/r/PathOfExile2/comments/1ylrmwd/questions_about_masteratarms_conduit_of_the/",
    "https://www.reddit.com/r/pathofexile2builds/comments/1ylvxzk/inquiry_forge_of_the_molten_one_snapshotting/",
    "https://poe.ninja/"
  ],
  "engineGaps": [
    "empty_base_flags: Cyclone",
    "unparsed_passive: Deadly Current",
    "unparsed_passive: Lightning Strikes",
    "unparsed_passive: The Storm Lord",
    "unparsed_passive: Perpetual Motion",
    "unparsed_passive: Manifold Master",
    "unparsed_passive: Tsoatha's Blessing",
    "defence_or_companion_caveat: Armour-to-Elemental",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.8,
        "sustained_boss_dps": 3.0,
        "survivability_recovery": 4.0,
        "budget_progression": 5.4,
        "pob2_accuracy": 4.4,
        "overall": 4.6
      },
      "sustainedDps": 4288.2,
      "burstDps": 4288.2,
      "life": 2142,
      "es": 0,
      "maxHits": {
        "phys": 2221,
        "fire": 7650,
        "cold": 7650,
        "lightning": 5492,
        "chaos": 8568
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 64,
        "chaos": 75
      },
      "budget": "~6 Div"
    },
    "v2": {
      "grades": {
        "leveling_curve": 6.8,
        "map_clear_qol": 7.6,
        "sustained_boss_dps": 5.5,
        "survivability_recovery": 5.8,
        "budget_progression": 6.0,
        "pob2_accuracy": 4.5,
        "overall": 6.03
      },
      "sustainedDps": 13898.9,
      "burstDps": 16174.1,
      "life": 2515,
      "es": 0,
      "maxHits": {
        "phys": 2611,
        "fire": 8982,
        "cold": 8982,
        "lightning": 8982,
        "chaos": 10060
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~18 Div"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 8.1,
        "sustained_boss_dps": 6.5,
        "survivability_recovery": 6.4,
        "budget_progression": 6.1,
        "pob2_accuracy": 4.6,
        "overall": 6.5
      },
      "sustainedDps": 30882.7,
      "burstDps": 30882.7,
      "life": 3364,
      "es": 0,
      "maxHits": {
        "phys": 3491,
        "fire": 12014,
        "cold": 12014,
        "lightning": 12014,
        "chaos": 13456
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~65 Div"
    }
  }
}
```
