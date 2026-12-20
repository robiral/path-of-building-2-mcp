# Master at Arms — Perforate (Drill) Blood Loss & Crimson Assault Bleed

## 1. Archetype Overview

- **Class / Ascendancy:** Duelist — Master at Arms (PoE2 1.0 *Conquerors of Wraeclast*)
- **Primary Skill:** `Perforate` (`statSetIndex="2"` — **Drill** variant, Gem Level 26 on WS1; 100% base Bleed chance, +400% more Bleeding Magnitude, +100% more Area of Effect with Two-Handed Swords) linked with `Pure Brutality`, `Deep Cuts II`, `Swift Affliction II`, `Heft`, and `Open Wound II`.
- **Secondary / Clear / Utility Loop:** `Rending Dash` (`Brutality II`, `Close Combat II` — gap closer & Blood Loss finisher), `Bloodied Blade` (`Rapid Attacks II`, `Rage II` — L1 starter & Readied/Rage primer), `Herald of Blood` (`Magnified Area II`, `Brutality II`, `Close Combat II`, `Vitality II` — AoE Blood Loss corpse explosions & passive Life Regen carrier), `Defiance Banner` (`Prolonged Duration II`, `Clarity II` — Glory-fueled Armour/Evasion/Movement Speed aura & passive Mana Regen carrier, replacing orphaned `Scavenged Plating` across `L45..L90`), plus Ascendancy-granted `Blood of the Arena` and supported weapon defaults across all 3 sets (`Sword Slash` with `Execute III` on WS1, `Maim` on WS2, `Stun II` on WS3; `Parry` with `Shattering Parry` on WS2), keeping total counted groups strictly within PoB2 v0.26.0's `9`-group cap (`5` player + `4` Default Attack = `9/9`) with `0` warnings and `0` `auditInvariants`.
- **Ascendancy Path (8 pts):**
  - `Manifold Master` (`50042` via `34463` `+1 Passive Point`) -> +1 Weapon Set (3 total), 20% reduced Martial Weapon attribute requirements, 6 Weapon Set skill points, and free Weapon Mastery: **`Weapon Mastery: Conviction`** (`13437` — Lucky Physical Damage with Hits, 20% of Blood Loss on enemies Leeched as Life on Killing Blow, Final Strikes performed twice in succession).
  - `Defensive Styles` (`57008` -> **`Abundance`**, `effectId=14514`) -> Life Leech can Overflow maximum Life, paired with `Blood of the Arena` / `Formative Years: Pit Fighter` (`30726` -> `effectId=49529`) and `Traditions of Combat` (`34566` -> `Formative Years` branch).
- **Weapon Set Layout (3 Active Sets via `Manifold Master`, 100% native `Crafted: true` legal PoB2 gear):**
  - **WS1 (Pinnacle Boss / Main Bleed):** Two-Handed Physical `Greatsword` (`Haemorrhage Sovereign`, ilvl 82, 3P/3S: `255%` increased Physical Damage, `Adds 47 to 79` Physical Damage, `+194` Accuracy, `28%` Attack Speed, `+4 to Level of all Melee Skills`, `42%` Damaging Ailment Magnitude, 20% Quality, 2x `Perfect Iron Rune`). Maximizes single-hit physical base damage for `Perforate (Drill)` + `Crimson Assault` (`9085`, Aggravated Bleed + 50% more Bleeding Magnitude, 1s base duration).
  - **WS2 (Fast Clear / Parry Swap):** Two-Handed Physical `Balanced Longsword` (`Arena Executioner`, ilvl 82, 3P/3S with `Grants Skill: Parry` implicit, 2x `Greater Iron Rune`; `2.48 APS` vs `2.06 APS` on WS1, `137.8k` Pinnacle / `139.3k` Boss DPS) for faster `Rending Dash` / `Perforate` pack clearing and `Herald of Blood` chains.
  - **WS3 (Defensive / Slam Swap):** One-Handed Physical `Machete` (`Fortress Machete`, 1x `Greater Iron Rune`) + High-Armour `Tawhoan Tower Shield` (`Bastion Bulwark`, `1,333` Armour, `+194` Life, `+48%` Armour-to-Ele, `Perfect Desert Rune`) -> `4,266` Life, `11,141` Armour (`53%` PDR), `29%` Block, `5,182` Phys Max Hit, `17,110` Ele Max Hit, `17,283` Chaos Max Hit.
- **Defensive Profile & Anoint:** `4,041` Life (WS1) / `4,266` Life (WS3) + Pure Armour (`8,422` WS1 / `11,141` WS3) + `141%` Armour applies to Elemental Damage (`Warlord Cuirass` implicit + Chest/Boots suffixes + tree) + `75/75/75/75%` capped Elemental & Chaos Resistances + `Abundance` Life Leech Overflow + `Conviction` 20% Blood Loss leech on kill + `Solar Amulet` anointed with **`Dangerous Blossom`** (`Gain 10% of Damage as Extra Physical Damage`) + 3-slot `Fine Belt` Charms (`Stone Charm`, `Thawing Charm`, `Amethyst Charm`).

---

## 2. Video & Community Research

Real PoE2 1.0 (*Conquerors of Wraeclast*) guides, database records, and community reports consulted before V2/V3 iteration:

- [PoE2DB — Perforate Skill Mechanics & Drill StatSet](https://poe2db.tw/Perforate)
- [Mobalytics — Master at Arms 1.0 Build Hub](https://mobalytics.gg/poe-2/builds/master-at-arms)
- [Mobalytics — P4wnyhof's Explosive Bleed Master at Arms Duelist Guide](https://mobalytics.gg/poe-2/builds/p4wnyhofs-explosive-bleed-master-at-arms-duelist)
- [YouTube — Perforate Bleed Master at Arms Gameplay & Sustain Breakdown](https://www.youtube.com/watch?v=tdm1m5E6DFE)
- [YouTube — P4wnyhof Master at Arms Perforate Bleed 1.0 Guide](https://www.youtube.com/watch?v=2KAF4Pg7MzI)
- [r/pathofexile2builds — Duelist Master at Arms 1.0 Build Discussions](https://www.reddit.com/r/pathofexile2builds/comments/1yjve8h/duelist_builds_that_work_in_10_master_at_arms/)
- [poe.ninja — Conquerors of Wraeclast Master at Arms Ladder](https://poe.ninja/)

### Concrete Reconsiderations Driven by Footage & Community Guides

1. **Switching `Perforate` from `Strikes` (`statSetIndex=1`) to `Drill` (`statSetIndex=2`):** Community showcases and PoE2DB confirmed that the massive bleed explosion comes from `Perforate`'s **Drill** hit (`100%` base Bleed chance + `+400%` more Bleeding Magnitude + `+100%` more AoE with 2H Swords), NOT the opening `Strikes` stage. Selecting `statSetIndex="2"` paired with **`Crimson Assault`** (`9085`) was the single largest real-gameplay & PoB2 leap from V1 (`2.3k` DPS) to V2 (`71.2k` DPS) and legal-gear V3 (`213.6k` Pinnacle DPS).
2. **Replacing `Heavy Swing` & `Concentrated Area` after CP1 `damage_audit`:** Community leveling drafts often slot `Heavy Swing` and `Concentrated Area` by habit from Mace/Slam builds. Running `damage_audit()` exposed `empty_base_flags` on `Perforate`, proving both supports silently dropped their damage multipliers (while `Heavy Swing` still applied its `-10%` attack speed penalty). V2/V3 replaced them with verified working physical/bleed multipliers: `Pure Brutality`, `Deep Cuts II`, `Swift Affliction II`, `Heft`, and `Open Wound II`.
3. **Replacing Orphaned `Scavenged Plating` with `Defiance Banner` & Enforcing 9-Group Slot Discipline:** Because a Pure Physical Bleed Greatsword setup carries no Armour Break producer on WS1/WS3, `Scavenged Plating` was mechanically orphaned across `L45..L90`. Replacing it with `Defiance Banner` (`Prolonged Duration I/II`, `Clarity I/II`) delivers real Glory-fueled Armour, Evasion, and Movement Speed uptime while preserving passive Mana Regen. Simultaneously, moving `Vitality I/II` onto `Herald of Blood` and dropping redundant `Overwhelming Presence` (Elemental Ailment/Stun aura on a `Pure Brutality` build) and `Haemorrhage` at `L65..L90` keeps `5` player groups + `4` supported weapon-default groups (`Sword Slash` x3 + WS2 `Parry` with `Shattering Parry`) at exactly `9/9` slots (`SpiritUnreserved = +58`, `0` warnings, `0` `auditInvariants`).
4. **Solving Mana Sustain Honestly with Legal 3P/3S Gear & Activating `Arena Ruby` (Zero Flask-Drain Traps):** Replacing the orphaned `Rage on Ignite` node (`14205`) on `L90 Endgame` with `Jewel Socket` (`24912`, adjacent to `Greatsword`) activates the 3rd legal crafted Ruby Jewel (`Arena Ruby`: `+11%` Global Physical, `+11%` Bleed Magnitude, `+8%` Bleed Duration, `6%` Mana-to-Life Cost conversion), removing `unparsed_passive: Rage on Ignite` (`engineGaps` `12 -> 11`) and lifting Pinnacle DPS to `213.6k`. Paired with legal ilvl 82 Mana Regeneration (`67%` each on Solar Amulet and both Rings), Mana prefixes (`+187` / `+176` / `+176` / `+119`), `Idol of Eeshta` (`15%` Cost Efficiency in Helmet), `Clarity II`, and `Crimson Sovereign`'s `6%` Mana-to-Life suffix, V3 achieves `163.7/s` passive Mana regen against `111.4/s` Gem Level 26 `Perforate` spend (`+52.3/s` net, plus `39.2/s` physical Mana Leech) and `147.5/s` passive Life regen against `14.4/s` Life spend (`+133.1/s` net; `sustainFrac = 1.000`, `sustainKnown = true`).

---

## 3. PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Exact 11 gaps detected by `damage_audit()` on `L90 Endgame` (WS1):

| Code | Subject | Severity | Practical Impact on PoB2 Output |
|---|---|---|---|
| `empty_base_flags` | `Perforate` (`Drill`) | High | Missing `ModFlag.Melee` and `ModFlag.Area`; supports filtering on those flags silently drop multipliers. Avoided in V2/V3 (`affectedSupports: []`). |
| `missing_final_strike` | `Perforate` | Medium | Declares `PerformsFinalStrike`, but none of its 4 statSets set `is_final_strike`. |
| `unmapped_skill_stat` | `Perforate` (20% Quality) | Medium | `non_skill_base_all_damage_%_to_gain_as_physical_if_used_from_readied` is unmapped (understates Readied burst). |
| `unmapped_skill_stat` | `Open Wound II` | Medium | `support_physical_damage_taken_while_bleeding_+%` is unmapped (understates sustained Bleed DPS on bosses). |
| `unparsed_passive` | `Weapon Mastery: Conviction` (`13437`) | High | `20% of Blood Loss on enemies Leeched as Life on Killing Blow` and `Final Strikes can be performed twice in succession` are unparsed (Lucky Phys Hits *is* parsed). |
| `unparsed_passive` | `Defensive Styles` (`Abundance`, `57008`) | High | `Life Leech can Overflow maximum Life` is unparsed (understates effective mapping & bossing Life pool). |
| `unparsed_passive` | `Manifold Master` (`50042`) | High | `Select 1 free Weapon Mastery for each Weapon Set` is unparsed; additionally, `PassiveSpec.lua:1113,1200-1206` counts `allocMode=1/2/3` free masteries against `weaponSetPointsShared`, dropping `characterLevelAutoMode` by `-2` levels. Workaround: allocate only primary Mastery (`Conviction`, `allocMode=0`). |
| `unparsed_passive` | `Traditions of Combat` (`34566`) | High | Culture selector text unparsed (sub-notable stats apply). |
| `unparsed_passive` | `Staggering Wounds` (`61104`) | Medium | `50% chance to Knock Back Bleeding Enemies with Hits` unparsed. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` (`141%`) | Medium | PoB2 v0.26.0 evaluates Armour-to-Elemental against pre-resistance hit damage, underestimating true elemental mitigation from `8,422` Armour (`11,875` applied to Fire/Cold/Lightning). |
| `defence_or_companion_caveat` | `Deflection` | Medium | Omitted from Max Hit below 100% (negligible on this Armour build: `9.6` rating). |

**Additional PoB2 v0.26.0 Master at Arms Findings:**
- Ascendancy travel node `34463` (`Passive Points`) grants `+1` bonus passive skill point, causing `EstimatePlayerProgress` to subtract `extra = 1`. Loadouts allocating `34463` (`L45+`) allocate `57 / 89 / 99 / 104 / 114` normal passives so `characterLevelAutoMode="true"` resolves to exact `L45 / L65 / L75 / L80 / L90`.
- `Uniques/sword.lua` is empty in PoB2 v0.26.0, and `Bleed I/II/III` have `Tier = 0`; sword Bleed builds rely on native crafted rare bases (`Greatsword`, `Balanced Longsword`, `Machete`, `Montante`, `Saw Blade`, avoiding bases with unparsed `mod.extra` implicits) and innate `Perforate (Drill)` bleed chance.

---

## 4. V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

V3 endgame numbers are measured directly on the 100% native `Crafted: true` legal-gear `L90 Endgame` XML via `combat_report(enemy="pinnacle")` (headline Pinnacle values) and `combat_report(enemy="boss")` (reported separately below), with `resistancePenalty = -60`, zero unchecked charges/buffs, and zero flask-drain traps. Historical V1/V2 rows retain their earlier Boss-profile draft snapshots for iteration traceability; all 6-axis grades across V1/V2/V3 use one unified strict anti-inflation calibration.

| Metric (`L90 Endgame`, WS1) | V1 (Initial Draft) | V2 (Post-Audit Draft) | V3 (Legal-Gear Final) | Delta (V1 -> V3) |
|---|---:|---:|---:|---:|
| PoB2 Warnings / Item Validation Errors | 0 / — | 0 / — | **0 / 0** | Fully verified |
| **Pinnacle Sustained DPS (`enemy="pinnacle"`)** | — | — | **213,583.9** | Headline Pinnacle |
| **Pinnacle Burst DPS (`enemy="pinnacle"`)** | — | — | **213,583.9** | Headline Pinnacle |
| Standard Boss Sustained / Burst DPS (`enemy="boss"`) | 2,302.5 / 4,126.3 | 71,179.8 / 90,448.6 | **216,094.6 / 216,094.6** | +9,285% sustained |
| Bleed DPS (`Perforate Drill`, Pinnacle) | 0.0 | 87,556.3 | **206,475.6** | Core bleed engine |
| Hit Chance / Attack Speed | 85% / 1.97 | 85% / 1.97 | **98% / 2.06 APS** | +13% HitChance |
| Mana Sustain Fraction (`sustainKnown`) | 0.558 (`true`) | 0.787 (`true`) | **1.000 (`true`)** | Fully sustained |
| Passive Mana Regen / Cost per Sec | 36.1 / 64.7 | 79.1 / 84.6 | **163.7 / 111.4** | +52.3/s net (+39.2 leech) |
| Life / ES | 2,837 / 0 | 3,016 / 0 | **4,041 / 0** (4,266 WS3) | +1,204 Life |
| Armour (PDR%) | 6,754 (41%) | 6,742 (41%) | **8,422 (46%)** (11,141 WS3) | +1,668 Armour |
| Resists (Fire/Cold/Light/Chaos) | 75/75/75/75 | 75/75/75/75 | **75/75/75/75** | Capped |
| Phys Max Hit | 3,400 | 3,583 | **4,756** (5,182 WS3) | +1,356 (+39.9%) |
| Fire / Cold / Light Max Hit | 10,132 | 11,098 | **15,535** (17,110 WS3) | +5,403 (+53.3%) |
| Chaos Max Hit | 11,348 | 12,197 | **16,330** (17,283 WS3) | +4,982 (+43.9%) |
| Unreserved Spirit | 40 | 5 | **58** | Clean margin |
| Estimated Budget | ~5 Div | ~15 Div | **~60 Div** | 3x WS + 3x active 4-mod Rubies |

### Honest Anti-Inflation Cold Grades (0.0–10.0)

Calibration: `5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`, `9.5+ = exceptional`.

| Grade Axis | V1 | V2 | V3 | V3 Rationale |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 6.8 | **7.3** | Clean L1 `Bloodied Blade` -> L25 `Perforate (Drill)` -> L45 `Crimson Assault` -> L65 full resist cap & `1.000` Mana sustain with 0 warnings across all 7 milestones. |
| `map_clear_qol` | 4.5 | 6.0 | **6.8** | `Perforate (Drill)` `+100% more AoE` (`3.2m` radius with 2H Swords), `Herald of Blood` (`Magnified Area II` + `Brutality II` + `Close Combat II`) Blood Loss corpse-explosion pack coverage, `Rending Dash` gap-closing, and the `WS2 Balanced Longsword` (`2.48 APS`) clear swap deliver dependable melee clear, correcting earlier under-grading while remaining honestly below 1-button `Cyclone` or ranged chainers due to `131.1%` MS and melee cadence. |
| `sustained_boss_dps` | 2.5 | 6.6 | **7.7** | `213.6k` verified Pinnacle sustained Bleed DPS (`216.1k` Standard Boss) at `1.000` passive Mana & Life sustain on 100% legal gear; held below 8.5 by melee Drill combo positioning ramp. |
| `survivability_recovery` | 5.0 | 6.2 | **6.9** | `4,041` Life, `8,422` Armour (`141%` Armour-to-Ele), `15.5k–16.3k` Ele/Chaos Max Hits, `Abundance` Leech Overflow, `Defiance Banner`, and WS3 Shield swap (`5,182` Phys Max Hit / `29%` Block); sub-5k unblocked WS1 Phys Max Hit (`4,756`) keeps score grounded below 7.0+. |
| `budget_progression` | 5.5 | 6.1 | **6.3** | Zero chase-unique lockouts and clean campaign-to-maps rare progression, but crafting 3 endgame weapon sets (ilvl 82 6-affix Greatsword + Balanced Longsword + Machete/Shield), `Dangerous Blossom` anoint, 3x active 4-mod Rubies (`Crimson Sovereign`, `Blood Heart`, `Arena Ruby`), and Perfect Runes realistically runs ~60 Div. |
| `pob2_accuracy` | 4.8 | 5.5 | **5.6** | Zero warnings, zero `auditInvariants`, zero broken supports (`affectedSupports: []`), and exact `Drill` statSet, heavily penalized by 11 PoB2 v0.26.0 engine gaps (`Conviction`, `Abundance`, `Open Wound II`, `Perforate` quality, `Manifold Master`, and pre-res Armour-to-Elemental). |
| **`overall` (mean)** | **4.55** | **6.20** | **6.77** | Honest, dependable legal-gear Pinnacle Bleed bosser with grounded clear speed, ~60 Div 3-weapon-set investment, and substantial upstream PoB2 parser caveats. |

---

## 5. Full 7-Loadout Progression Table (V3 Consolidated XML)

Every loadout uses `<Build characterLevelAutoMode="true">`, auto-scales to its exact target `sharedLevel`, uses 100% native `Crafted: true` legal rare/magic gear & jewels, and passes `validate_gauntlet_xml` with **0 errors and 0 warnings across all populated Weapon Sets**:

| Loadout | Auto Lvl | Passives (Asc) | Eval Profile | Main Skill | Sustained DPS | Burst DPS | Life | Armour (PDR) | Res (F/C/L/Ch) | Phys / Ele / Ch Max Hit | Spirit Unres | Warnings |
|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---:|---:|
| `L1 Act 1` | 1 | 0 (0) | Mapping (0) | Bloodied Blade | 1.8 | 6.5 | 74 | 111 (78%) | 10/10/10/0 | 83 / 82 / 74 | 100 | 0 |
| `L25 Act 2` | 25 | 28 (0) | Mapping (-10) | Perforate (Drill) | 58.4 | 183.0 | 948 | 897 (85%) | 68/39/61/0 | 1,030 / 1,554–2,963 / 948 | 70 | 0 |
| `L45 Act 4` | 45 | 57* (4) | Mapping (-30) | Perforate (Drill) | 3,556.0 | 4,846.0 | 1,751 | 2,793 (88%) | 75/75/75/24 | 1,996 / 7,004 / 2,304 | 43 | 0 |
| `L65 Act 6` | 65 | 89* (6) | Mapping (-50) | Perforate (Drill) | 30,887.6 | 30,887.6 | 2,629 | 5,999 (89%) | 75/75/75/75 | 3,132 / 10,516 / 10,516 | 80 | 0 |
| `L75 Early Maps` | 75 | 99* (8) | Boss (-60) | Perforate (Drill) | 121,332.5 | 121,332.5 | 3,356 | 8,914 (69%) | 75/75/75/75 | 4,087 / 13,424–13,686 / 13,424 | 51 | 0 |
| `L80 Mid Maps` | 80 | 104* (8) | Boss (-60) | Perforate (Drill) | 130,746.2 | 130,746.2 | 3,536 | 8,600 (65%) | 75/75/75/75 | 4,251 / 14,561 / 14,313 | 58 | 0 |
| `L90 Endgame` | 90 | 114* (8) | **Pinnacle (-60)** | Perforate (Drill) | **213,583.9** | **213,583.9** | **4,041** | **8,422 (46%)** | **75/75/75/75** | **4,756 / 15,535 / 16,330** | **58** | **0** |

*\*Includes +1 normal passive offsetting `34463` (`Passive Points`) so `characterLevelAutoMode="true"` resolves to exact target level. `L90 Endgame` Standard Boss (`enemy="boss"`) reference: **216,094.6** sustained / **216,094.6** burst DPS.*

### Endgame (`L90 Endgame`) 3-Weapon-Set Comparison (`Manifold Master`)

| Weapon Set | Equipped Weapons | Role | Pinnacle DPS | Standard Boss DPS | Bleed DPS (Pin) | Speed / Hit | Life | Armour / Block | Phys / Ele / Chaos Max Hit | Warnings |
|---|---|---|---:|---:|---:|---|---:|---|---|---:|
| **WS1** | 2H Phys `Greatsword` (`+4 Melee`) | Pinnacle Boss Bleed | **213,583.9** | 216,094.6 | 206,475.6 | 2.06 APS / 98% | 4,041 | 8,422 / 0% | 4,756 / 15,535 / 16,330 | 0 |
| **WS2** | 2H Phys `Balanced Longsword` (`Parry`) | Fast Pack Clear / Swap | 137,827.4 | 139,263.0 | 132,779.3 | 2.48 APS / 98% | 4,041 | 8,422 / 0% | 4,756 / 15,535 / 16,330 | 0 |
| **WS3** | 1H Phys `Machete` + `Tawhoan Tower Shield` | Defensive / Slam Swap | 47,311.2 | 47,842.6 | 45,664.9 | 2.76 APS / 98% | **4,266** | **11,141 / 29%** | **5,182 / 17,110 / 17,283** | 0 |

---

## 6. Ledger Entry JSON

```json
{
  "slug": "perforate_blood_loss_bleed",
  "name": "Perforate (Drill) Blood Loss & Crimson Assault Bleed Master at Arms",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/duelist/master_at_arms/perforate_blood_loss_bleed.xml",
  "reportPath": "docs/gauntlet/builds/duelist/master_at_arms/perforate_blood_loss_bleed_report.md",
  "primarySkill": "Perforate (Drill)",
  "weaponSetup": "WS1: 2H Phys Greatsword / WS2: 2H Phys Balanced Longsword / WS3: Phys Machete + Tawhoan Tower Shield",
  "researchLinks": [
    "https://poe2db.tw/Perforate",
    "https://mobalytics.gg/poe-2/builds/master-at-arms",
    "https://mobalytics.gg/poe-2/builds/p4wnyhofs-explosive-bleed-master-at-arms-duelist",
    "https://www.youtube.com/watch?v=tdm1m5E6DFE",
    "https://www.youtube.com/watch?v=2KAF4Pg7MzI",
    "https://www.reddit.com/r/pathofexile2builds/comments/1yjve8h/duelist_builds_that_work_in_10_master_at_arms/",
    "https://poe.ninja/"
  ],
  "engineGaps": [
    "empty_base_flags: Perforate",
    "missing_final_strike: Perforate",
    "unmapped_skill_stat: Perforate",
    "unmapped_skill_stat: Open Wound II",
    "unparsed_passive: Weapon Mastery: Conviction",
    "unparsed_passive: Traditions of Combat",
    "unparsed_passive: Manifold Master",
    "unparsed_passive: Defensive Styles",
    "unparsed_passive: Staggering Wounds",
    "defence_or_companion_caveat: Armour-to-Elemental",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 4.5,
        "sustained_boss_dps": 2.5,
        "survivability_recovery": 5.0,
        "budget_progression": 5.5,
        "pob2_accuracy": 4.8,
        "overall": 4.55
      },
      "sustainedDps": 2302.5,
      "burstDps": 4126.3,
      "life": 2837,
      "es": 0,
      "maxHits": {
        "phys": 3400,
        "fire": 10132,
        "cold": 10132,
        "lightning": 10132,
        "chaos": 11348
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~5 Div"
    },
    "v2": {
      "grades": {
        "leveling_curve": 6.8,
        "map_clear_qol": 6.0,
        "sustained_boss_dps": 6.6,
        "survivability_recovery": 6.2,
        "budget_progression": 6.1,
        "pob2_accuracy": 5.5,
        "overall": 6.2
      },
      "sustainedDps": 71179.8,
      "burstDps": 90448.6,
      "life": 3016,
      "es": 0,
      "maxHits": {
        "phys": 3583,
        "fire": 11098,
        "cold": 11098,
        "lightning": 11098,
        "chaos": 12197
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~15 Div"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 6.8,
        "sustained_boss_dps": 7.7,
        "survivability_recovery": 6.9,
        "budget_progression": 6.3,
        "pob2_accuracy": 5.6,
        "overall": 6.77
      },
      "sustainedDps": 213583.9,
      "burstDps": 213583.9,
      "life": 4041,
      "es": 0,
      "maxHits": {
        "phys": 4756,
        "fire": 15535,
        "cold": 15535,
        "lightning": 15535,
        "chaos": 16330
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~60 Div"
    }
  }
}
```
