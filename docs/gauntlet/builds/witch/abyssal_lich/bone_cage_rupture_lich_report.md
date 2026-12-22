# Bone Cage Rupture & Abyssal Apparition Crit Abyssal Lich (Witch — Abyssal Lich)

## Overview

- **Class / Ascendancy:** Witch — Abyssal Lich (`Rupture the Flesh [23352]` -> `Soulless Form [33570]` -> `Eternal Life [28431]` -> `Steward of Kulemak [2516]`)
- **Primary Skill & Loop:** Pure Physical Crit **`Bone Cage`** (6-link, `15%` base Crit Chance, Level 20 Q20 scaled to **Level 29** via `+4` Physical Spell `Siphoning Wand`, `+1` All Spell `Tasalian Focus`, `+3` All Spell `Solar Amulet`, and `+1` `Physical Mastery`: `Pure Brutality`, `Considered Casting`, `Heft`, `Rapid Casting II`, `Physical Mastery`) cast at **`2.05` casts/sec** (`31.35%` Crit Chance x `5.91x` Crit Multiplier via `Allocates Throatseeker`, `Cut to the Bone`, `Cruel Fate`, `Critical Overload`, and double-crit Wand/Focus), layered with **`Blasphemy` (`Vulnerability`, `Magnified Area II`)** (`60` Spirit permanent curse aura automatically enabling **`Rupture the Flesh`** `33%` chance / `25%` Max Life Physical chain-explosions across packs), secondary boss channel **`Bonestorm`** (`Pure Brutality`, `Considered Casting`, `Heft`, `Heavy Projectiles II`, `includeInFullDPS="false"`), **`Profane Ritual`** (`Rapid Casting I`) + supported **`Power Siphon`** (`Rapid Casting I`, `Arcane Surge` on `Siphoning Wand`) generating Power Charges to trigger **`Steward of Kulemak`**'s **`Abyssal Apparition`** spell echoes, and **`Convalescence`** (`30` Spirit on-demand ES recharge burst).
- **Resource & Sustain Engine:** **`Soulless Form`** converts `6%` of maximum Life (`2,380`) into base Mana Regeneration scaled to **`629.2/s` passive Mana Regeneration** against `379.2/s` Mana cost (`185` Mana per `Bone Cage`, `+250.0/s` net surplus) for **`100.0%` continuous passive uptime** without Mana Flasks. Zero `LifeCost` skills or supports keep `Eternal Life` (`0` `EternalLifeWarning`) spotless across every loadout.
- **Defensive Identity:** High-ES **Focus + `Atmohua's Soul Core of Retreat` + `Eternal Life`** juggernaut (**`11,169` Energy Shield**, `2,380` Life, `1,396.1/s` ES Recharge at `4.0s` delay + `Convalescence`): `Tasalian Focus` (`Atmohua's Soul Core of Retreat` `+30%` ES from Equipped Body Armour) paired with triple-ES `Vile Robe`, `Dreamcatcher` (`+75%` Focus ES), `Illuminated Crown` (`+70%` Helmet ES), two Focus-ES Sapphire jewels (`Cathedral Focus Prism` + `Kulemak's Bone Shard`), and `Soulless Form` (`10%`) + `Heavy Buffer` (`5%`) + `Eternal Life` (**`15%` unconditional DR while ES > 0**) delivers **`15,520` Phys / `55,429` Fire / `55,429` Cold / `55,429` Lightning / `35,800` Chaos** Pinnacle Max Hits alongside `75 / 75 / 75 / 75%` overcapped resists (`+71 / +26 / +26 / +66%` overcap), `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), and `Thawing` + `Amethyst` + `Cleansing` Charms.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/witch/abyssal_lich/bone_cage_rupture_lich.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** across all 7 loadouts, **0 PoB2 warnings** and **0 `auditInvariants`** on every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Witch Physical Spell / `Rupture the Flesh` / `Steward of Kulemak` Abyssal Lich databases, community guides, and ladder trends:

- [PoE2DB — Abyssal Lich Ascendancy](https://poe2db.tw/us/Abyssal_Lich)
- [PoE2DB — Rupture the Flesh](https://poe2db.tw/us/Rupture_the_Flesh)
- [PoE2DB — Steward of Kulemak](https://poe2db.tw/us/Steward_of_Kulemak)
- [PoE2DB — Soulless Form](https://poe2db.tw/us/Soulless_Form)
- [PoE2DB — Eternal Life](https://poe2db.tw/us/Eternal_Life)
- [PoE2DB — Bone Cage](https://poe2db.tw/us/Bone_Cage)
- [PoE2DB — Bonestorm](https://poe2db.tw/us/Bonestorm)
- [Mobalytics — Plants & Physical Spell Abyssal Lich Guide (DEADRABB1T)](https://mobalytics.gg/poe-2/builds/plants-lich-deadrabb1t)
- [Mobalytics — MisoxShiru Abyssal Lich Builds](https://mobalytics.gg/poe-2/profile/misoxshiru/builds)
- [YouTube — DEADRABB1T PoE2 Abyssal Lich Guides](https://www.youtube.com/@DEADR4BB1T)
- [YouTube — MisoxShiru PoE2 Abyssal Lich Showcases](https://www.youtube.com/@MisoxShiru)
- [Maxroll — Path of Exile 2 Build Guides](https://maxroll.gg/poe2/)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Building Around `Bone Cage`'s `15%` Base Crit Instead of Naive `Controlled Destruction`:** Naive V1 socketed `Controlled Destruction` and `Fire Attunement`, erasing `Bone Cage`'s best-in-class `15%` base Crit Chance and diluting Physical scaling against Pinnacle `50%` Elemental Resistance (`18,201.1` Pinnacle DPS). Rebuilding as **Pure Physical Crit** (`Pure Brutality`, `Considered Casting`, `Heft`, `Rapid Casting II`, `Physical Mastery`) with `Jagged Shards`, `Dangerous Blossom`, `Cut to the Bone`, `Cruel Fate`, `Critical Overload`, and `Allocates Throatseeker` (`5.91x` Crit Multiplier) multiplied uncursed Pinnacle sustained DPS nearly **7x** to **`122,645.8`** while keeping `Bone Cage`'s full ring AoE (no `Concentrated Area` radius shrinkage).
2. **Zero-Button `Blasphemy (Vulnerability)` Aura for Seamless `Rupture the Flesh` Chain-Explosions:** Self-casting a curse on every pack slows mapping cadence. Socketing `Vulnerability` + `Magnified Area II` inside `Blasphemy` (`60` Spirit, `2/5` non-meta gems in Meta group) permanently curses every nearby enemy as you move, auto-enabling `Rupture the Flesh`'s `33%` chance to explode for `25%` Max Life as Physical Damage (scaled by the exact same Physical / `Vulnerability` multipliers as `Bone Cage`). Live configured Cursed Pinnacle DPS is `124,258.7` (`90 / 163` Spirit reserved with `Convalescence`); honest uncursed `combat_report(enemy="pinnacle")` strips `Blasphemy` and reports **`122,645.8`** verbatim.
3. **Genuine Power Charge Engine for `Steward of Kulemak` (`Abyssal Apparition`) & Clean `Siphoning Wand` Support:** Rather than allocating `Steward of Kulemak` with zero Power Charge generation, the build runs **`Profane Ritual`** (`Rapid Casting I`) for corpse-to-Power-Charge conversion alongside an actively supported **`Power Siphon`** (`Rapid Casting I`, `Arcane Surge` on `Siphoning Wand`) for low-life culling Power Charges — feeding real `Abyssal Apparition` echoes while keeping `0` `unsupported_default_attack` invariants.
4. **Respecting `Atmohua's Soul Core of Retreat`'s `limit: 1` Augment Cap:** Attempting to socket `Atmohua's Soul Core of Retreat` into both Body Armour and Focus triggers PoB2's augment-limit warning. Placing the single legal `Atmohua's Soul Core of Retreat` in `Tasalian Focus` (`+30%` ES from Equipped Body Armour) while socketing `Perfect Iron Rune` + `Soul Core of Ticaba` in triple-ES `Vile Robe` clears all warnings, maximizes Body Armour base ES, and pushes total Energy Shield to **`11,169`** (`15,520` Phys / `55,429` Ele Max Hits).
5. **Keeping `Bonestorm` as an Honest Secondary Boss Channel (`includeInFullDPS="false"`):** `Bonestorm` (5-link: `Pure Brutality`, `Considered Casting`, `Heft`, `Heavy Projectiles II`) provides a strong ranged Physical Impale/barrage complement (`54,204.3` Uncursed / `56,676.8` Cursed `Blasphemy [Vulnerability]` Pinnacle DPS; **`16,261.3` Uncursed / `17,003.1` Cursed `Blasphemy [Vulnerability]` AvgDmg per spike**) without double-counting into `Bone Cage`'s `FullDPS`.
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`) & Base Lich XML Node IDs:** Every rare item and jewel across all 7 loadouts is crafted via `POBMCP.pools` / `craft_item` (`<= 3P/3S` rare gear, `<= 2P/2S` rare Sapphire jewels, non-corrupted socket caps: `2` Body Armour, `1` Wand/Focus/Helmet/Gloves/Boots, `0` Jewellery/Jewels/Flasks/Charms, `Quality: 0` Charms, `0` non-charm `mod.extra`). `<Spec nodes="...">` uses exact base Lich IDs (`23352` -> `Rupture the Flesh`, `2516` -> `Steward of Kulemak`, `33570` -> `Soulless Form`, `28431` -> `Eternal Life`) verified live on reload.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

`Bone Cage` and `Bonestorm` ship with complete `baseFlags`, `Rupture the Flesh`, `Soulless Form`, and `Eternal Life` parse with zero gaps, and pure ES + `Eternal Life` avoids `Armour-to-Elemental` and `Deflection` caveats, leaving **only 2 `engineGaps`** (both on `Steward of Kulemak [2516]`) on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Abyssal Apparition` | Tree-granted skill (`Tree:2516`) stats (`triggered_by_lich_consuming_power`, `damage_+%_final_from_lich_apparition_cloned_skill`, `skill_is_not_considered_a_skill`) are unmapped in PoB2 v0.26.0; real spell-echo burst when consuming Power Charges is unmodeled in sheet DPS. |
| `unparsed_passive` | `Price of Power` (`Steward of Kulemak`) | `Damaging Spells consume a Power Charge if able to trigger Abyssal Apparition` on `Steward of Kulemak [2516]` is unparsed in PoB2 v0.26.0; `Grants Skill: Abyssal Apparition` parses cleanly. |

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with Standard Boss, Cursed `Blasphemy [Vulnerability]`, and secondary `Bonestorm` figures separated parenthetically). Zero fake config toggles, zero unchecked charges, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `18,201.1` *(19,085.9)* | `100,296.3` *(100,621.0)* | **`122,645.8`** *(122,981.0)* | **+573.8%** |
| **Pinnacle Burst DPS (Uncursed)** | `18,201.1` | `100,296.3` | **`122,645.8`** | **+573.8%** |
| **Cursed Pinnacle DPS (`Blasphemy [Vulnerability]`)** | `19,333.0` | `101,863.8` | **`124,258.7`** *(Bonestorm 5L: 54,204.3 Uncursed / 56,676.8 Cursed Pin)* | Permanent aura curse |
| **Sustained Uptime (Passive)** | `100.0%` (`+383.1/s` surplus) | `100.0%` (`+233.5/s` surplus) | **`100.0%`** (`+250.0/s` surplus) | **100% continuous sustain** |
| **Life / Energy Shield** | `2,324 / 6,370` | `2,353 / 10,562` | **`2,380 / 11,169`** | **+4,799 ES (+75.3%)** |
| **Cast Speed / Crit** | `1.50/s` (`0.0%` Crit — broken!) | `2.00/s` (`31.1%` x `5.70`) | **`2.05/s`** (`31.35%` x `5.91`) | **Full Phys Crit unlocked** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `9,818 / 35,065 / 35,065 / 35,065 / 7,685` | `14,779 / 52,782 / 52,782 / 52,782 / 34,264` | **`15,520 / 55,429 / 55,429 / 55,429 / 35,800`** | **+58% Phys/Ele, +366% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 21%` | `75 / 75 / 75 / 75%` | **`75 / 75 / 75 / 75%`** | **+54% Chaos (capped)** |
| **Spirit (Reserved / Total / Unreserved)** | `0 / 113 (113)` | `90 / 162 (72)` *(30 uncursed)* | **`90 / 163 (73)`** *(30 uncursed)* | `Blasphemy + Convalescence` |
| **PoB2 Warnings / Engine Gaps** | `0` / `2` | `0` / `2` | **`0` / `2`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~2-3 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | 1-set Wand + Focus ramp |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Controlled Destruction` (restoring `Bone Cage`'s `15%` base Crit!) and `Fire Attunement` in favor of `Pure Brutality`, `Considered Casting`, `Heft`, `Rapid Casting II`, and `Physical Mastery`; routed `Jagged Shards`, `Dangerous Blossom`, `Cut to the Bone`, `Cruel Fate`, `Dreamcatcher`, `Illuminated Crown`, and `Heavy Buffer`; added `Allocates Throatseeker`, `Blasphemy (Vulnerability, Magnified Area II)`, `Bonestorm`, `Convalescence`, and Focus `Atmohua's Soul Core of Retreat`; capped Chaos Resistance (`21% -> 75%`), multiplying Pinnacle sustained DPS from `18.2k` to `100.3k` and ES from `6,370` to `10,562`.
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame rares: `Kulemak's Siphon` (`Siphoning Wand`, `+4` Physical Spell, `Perfect Iron Rune`, supported `Power Siphon`), `Abyssal Reliquary` (`Tasalian Focus`, `+1` All Spell, `MoreSpellDamage`, `Atmohua's Soul Core of Retreat`), `Cathedral Shroud` (triple-ES `Vile Robe`, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Ossuary Crown` (`Ancestral Tiara`), `Splinter Grips` (`Sirenscale Gloves`, `Soul Core of Tacati`), `Crypt Sandals` (`Sekhema Sandals`), `Steward's Locket` (`+3` Spell `Solar Amulet`, `Allocates Throatseeker`), `Marrow Signet` & `Rupture Band` (`Amethyst Rings`), `Bonebound Sash` (`Fine Belt`, 3 Charm Slots), and two 4-mod Focus-ES/Crit Sapphire jewels (`Cathedral Focus Prism` [28544], `Kulemak's Bone Shard` [32671]), reaching **`122,645.8`** Uncursed Pinnacle sustained DPS, **`11,169`** ES, and **`15,520` Phys / `55,429` Ele / `35,800` Chaos** Pinnacle Max Hits.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.3 | 7.1 | **7.5** | Early Tier 3 `Bone Cage` lock (`L1 Contagion -> L25 Bone Cage + Vulnerability -> L45 Rupture the Flesh + Bonestorm + Soulless Form -> L65 Eternal Life + Blasphemy`), capped `75/75/75/75%` resists from Act 6 onward, and `0` warnings/invariants across all 7 milestones. |
| `map_clear_qol` | 5.1 | 7.2 | **7.5** | Crisp `2.05/s` full-radius `Bone Cage` casts layered with zero-button `Blasphemy (Vulnerability)` aura auto-triggering `Rupture the Flesh` (`33%` / `25%` Max Life Physical chain-explosions) and `1.339x` MS clear dense packs rapidly, though `Bone Cage`'s close-to-mid-range ring radius sits below off-screen ranged clearers. |
| `sustained_boss_dps` | 4.4 | 7.4 | **7.7** | `122,645.8` honest Uncursed Pinnacle sustained DPS (`122,981.0` Std Boss; `124,258.7` Cursed w/ `Blasphemy [Vulnerability]`; secondary `Bonestorm` 5L `54.2k–56.7k`) at `100.0%` passive sustain (`+250.0/s` net Mana regen) plus unmodeled `Abyssal Apparition` echoes via `Profane Ritual` / `Power Siphon`; grounded by ring positioning. |
| `survivability_recovery` | 5.3 | 7.7 | **7.9** | `11,169` ES + `2,380` Life, `15,520` Phys / `55,429` Ele / `35,800` Chaos Pinnacle max hits (`15%` unconditional DR via `Soulless Form` + `Heavy Buffer` + `Eternal Life`), `75/75/75/75%` overcapped resists, `Soul Core of Ticaba` (`-50%` enemy Crit Bonus), `1,396.1/s` ES Recharge (`4.0s` delay), `Convalescence` instant-recharge button, and 3 Charms; capped at `7.9` by `0%` Block/Evasion and lack of leech. |
| `budget_progression` | 6.9 | 7.2 | **6.7** | Single weapon set and zero chase uniques keep the progression accessible, while V3 crafts full 6-affix ilvl 82 rares (`+4` Phys `Siphoning Wand`, `+1` Spell `Tasalian Focus`, triple-ES `Vile Robe`, `+3` Spell `Solar Amulet`, `Atmohua's Soul Core of Retreat`, `Soul Core of Ticaba`/`Tacati`, `Perfect Iron Runes`, and two 4-mod Sapphire jewels, `~35-50 Div`). |
| `pob2_accuracy` | 7.2 | 7.7 | **7.8** | Zero warnings, zero `auditInvariants`, zero `empty_base_flags`, 100% legal `Crafted: true` gear & jewels, verified live Abyssal Lich override IDs, and **2** active `engineGaps` concentrated on `Steward of Kulemak`'s unmodeled `Abyssal Apparition` echo trigger & stats. |
| **`overall` (mean)** | **5.70** | **7.38** | **7.52** | **Ultra-tanky Focus-ES Physical Crit Bone Cage & Rupture the Flesh Abyssal Lich.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Stage / Pin) | Burst DPS | Life / ES | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Live Res/Tot) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.9 / 1.9 | 1.9 | 42 / 82 | 0 / 0 / 0 / 0 | 124 / 124 / 124 / 124 / 83 | 0 / 1 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 265.6 / 80.7 | 315.3 | 750 / 664 | 44 / 51 / 51 / 0 | 1,414 / 2,525 / 2,886 / 2,886 / 1,082 | 0 / 30 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 3,547.8 / 2,741.7 | 3,547.8 | 1,318 / 2,938 | 75 / 75 / 52 / 20 | 4,256 / 17,024 / 17,024 / 8,867 / 3,484 | 0 / 114 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 22,035.9 / 21,024.6 | 22,035.9 | 2,200 / 7,867 | 75 / 75 / 75 / 75 | 11,455 / 45,821 / 45,821 / 45,821 / 27,311 | 90 / 162 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 56,777.7 / 55,957.8 | 56,777.7 | 2,395 / 8,450 | 75 / 75 / 75 / 75 | 12,336 / 49,345 / 49,345 / 49,345 / 29,462 | 90 / 162 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 74,659.1 / 74,037.5 | 74,659.1 | 2,227 / 10,333 | 75 / 75 / 75 / 75 | 14,383 / 57,534 / 57,534 / 57,534 / 33,221 | 90 / 162 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 122,981.0 / **122,645.8** | **122,645.8** | **2,380 / 11,169** | **75 / 75 / 75 / 75** | **15,520 / 55,429 / 55,429 / 55,429 / 35,800** | **90 / 163** *(30 uncursed)* | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 43 / 20`, `Dex 7 / 5`, `Int 273 / 157` (all item & gem requirements met cleanly).
- **Sustain (`Soulless Form`):** `185` Mana cost (`379.2/s` at `2.05` casts/sec) vs `629.2/s` passive Mana Regeneration (`+250.0/s` net surplus, `100.0%` uptime); `0` LifeCost (`Eternal Life` safe).
- **Cast Rate / Crit / Damage:** `2.05` casts/sec, `31.35%` Crit Chance, `5.91x` Crit Multiplier, `59,827.2` Uncursed (`60,614.0` Cursed) AverageDamage per `Bone Cage` (`122,645.8` Uncursed Pinnacle / `122,981.0` Std Boss / `124,258.7` Cursed Pinnacle w/ `Blasphemy [Vulnerability]`; secondary `Bonestorm` 5L `54,204.3` Uncursed / `56,676.8` Cursed Pinnacle DPS).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Rupture the Flesh [23352]`, `Steward of Kulemak [2516]`, `Soulless Form [33570]`, `Eternal Life [28431]`), Anoint (`Allocates Throatseeker`), 20 Tree Notables (`Conservative Casting`, `Critical Overload`, `Cruel Fate`, `Cut to the Bone`, `Dampening Shield`, `Dangerous Blossom`, `Dreamcatcher`, `Efficient Casting`, `Heavy Buffer`, `Illuminated Crown`, `Insightfulness`, `Jagged Shards`, `Mana Blessing`, `Melding`, `Open Mind`, `Practiced Signs`, `Pure Energy`, `Raw Destruction`, `Relentless Fallen`, `Sudden Escalation`), and 2 Socketed Rare Sapphire Jewels (`Cathedral Focus Prism` [28544], `Kulemak's Bone Shard` [32671]).

---

## Ledger Entry JSON

```json
{
  "slug": "bone_cage_rupture_lich",
  "name": "Bone Cage Rupture & Abyssal Apparition Crit Abyssal Lich",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/witch/abyssal_lich/bone_cage_rupture_lich.xml",
  "reportPath": "docs/gauntlet/builds/witch/abyssal_lich/bone_cage_rupture_lich_report.md",
  "primarySkill": "Bone Cage",
  "weaponSetup": "1H Wand (Siphoning Wand) + Focus (Tasalian Focus)",
  "researchLinks": [
    "https://poe2db.tw/us/Abyssal_Lich",
    "https://poe2db.tw/us/Rupture_the_Flesh",
    "https://poe2db.tw/us/Steward_of_Kulemak",
    "https://poe2db.tw/us/Soulless_Form",
    "https://poe2db.tw/us/Eternal_Life",
    "https://poe2db.tw/us/Bone_Cage",
    "https://poe2db.tw/us/Bonestorm",
    "https://mobalytics.gg/poe-2/builds/plants-lich-deadrabb1t",
    "https://mobalytics.gg/poe-2/profile/misoxshiru/builds",
    "https://www.youtube.com/@DEADR4BB1T",
    "https://www.youtube.com/@MisoxShiru",
    "https://maxroll.gg/poe2/",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Abyssal Apparition",
    "unparsed_passive: Price of Power"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.3,
        "map_clear_qol": 5.1,
        "sustained_boss_dps": 4.4,
        "survivability_recovery": 5.3,
        "budget_progression": 6.9,
        "pob2_accuracy": 7.2,
        "overall": 5.7
      },
      "sustainedDps": 18201.1,
      "burstDps": 18201.1,
      "life": 2324,
      "es": 6370,
      "maxHits": {
        "phys": 9818,
        "fire": 35065,
        "cold": 35065,
        "lightning": 35065,
        "chaos": 7685
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 21
      },
      "budget": "League Start (~2-3 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.1,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.4,
        "survivability_recovery": 7.7,
        "budget_progression": 7.2,
        "pob2_accuracy": 7.7,
        "overall": 7.38
      },
      "sustainedDps": 100296.3,
      "burstDps": 100296.3,
      "life": 2353,
      "es": 10562,
      "maxHits": {
        "phys": 14779,
        "fire": 52782,
        "cold": 52782,
        "lightning": 52782,
        "chaos": 34264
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
        "leveling_curve": 7.5,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 7.7,
        "survivability_recovery": 7.9,
        "budget_progression": 6.7,
        "pob2_accuracy": 7.8,
        "overall": 7.52
      },
      "sustainedDps": 122645.8,
      "burstDps": 122645.8,
      "life": 2380,
      "es": 11169,
      "maxHits": {
        "phys": 15520,
        "fire": 55429,
        "cold": 55429,
        "lightning": 55429,
        "chaos": 35800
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
