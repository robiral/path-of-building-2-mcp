# Unseen Path Inevitable Crit Plant Oracle (Druid — Oracle)

## Overview

- **Class / Ascendancy:** Druid — Oracle (`The Unseen Path [5571]` via `11335 (+1 ExtraPoints)` -> `The Lesser Harm [34313]` via `25092` -> `Forced Outcome [55135]` via `378` -> `Fateful Vision [37782]` via `39659`; NEVER allocates penalized `Harmony Within [30904]`)
- **Primary Skill & Loop:** Wand + Focus Nature/Plant Physical-Chaos-Lightning Inevitable Crit Caster **`Thrashing Vines`** (Level 20 Q20 scaled to **Level 29** via `+4` Physical Spell Skills `Dueling Wand`, `+1` All Spell Skills `Tasalian Focus`, `+3` All Spell Skills `Solar Amulet`, and `+1` `Physical Mastery`; 6-link: `Concentrated Area`, `Considered Casting`, `Chaos Attunement`, `Physical Mastery`, `Bleed III`) paired with **`Entangle`** (`includeInFullDPS="false"`, Level 29 Q0 5-link: `Magnified Area II`, `Rapid Casting II`, `Chaos Attunement`, `Physical Mastery` — **`69,492.9` Pin DPS**, `25,016.4` AvgDmg at `2.778/s` for screen-covering vine clear), **`Thunderstorm`** (`includeInFullDPS="false"`, Level 24 Q20 4-link: `Magnified Area II`, `Overabundance II`, `Efficiency II` — **`10,107.8` Pin DPS**, `5,053.9` AvgDmg at `2.556/s` to trigger Overgrowth and wet/shock cadence), **`Archmage`** (Level 20 Q20 linked with `Clarity II` + `Vitality II` — scales `1,520` Max Mana directly into added Lightning spell damage while boosting Mana and Life regen), **`Convalescence`** (Level 20 Q20 — instant ES recharge trigger), **`Barkskin`** (Level 20 Q0 — defensive bark mitigation), and disabled-by-default **`Vulnerability`** (`enabled="false"`, Level 20 Q20, `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed). Every Wand-granted item spell across campaign loadouts (`Bone Blast` on L25 `Bone Wand`, `Exsanguinate` on L45 `Offering Wand`) is supported with `Rapid Casting I` for **0 `unsupported_default_attack` invariants** across all 7 loadouts (L65–L90 `Dueling Wand` grants `Spellslinger`, which carries `0` invariant findings).
- **Signature Oracle Mechanics (`The Unseen Path [5571]` + `Forced Outcome [55135]` + `The Lesser Harm [34313]` + `Fateful Vision [37782]` + `[B1]` Auto-Level Rule):**
  - **`The Unseen Path [5571]` (`11335 -> 5571`):** Grants **`+1 Passive Skill Point` (`ExtraPoints +1`)**, shifting PoB2's `characterLevelAutoMode="true"` normal passive table by `+1` on every loadout allocating `11335` (`L45 = 57`, `L65 = 89`, `L75 = 99`, `L80 = 104`, **`L90 = 114`** normal points -> exact `sharedLevel == targetLevel` on all 7 loadouts with `0` warnings). Unlocks **15 allocated hidden `unlockConstraint` Oracle main-tree nodes** (`0` `unlock_constraint_violation` across every loadout), including **4 hidden Oracle notables**: **`Powerful Casting [3281]`** (`2%` increased Spell Damage per `10` Strength), **`Relinquish Your Life [11160]`** (`Gain 21% of Damage as Extra Chaos Damage` + `53%` increased Life Cost), **`Cower Before the First Ones [12940]`** (`30%` increased Fire/Cold/Lightning/Chaos/Physical Damage), and **`Night's Bite [56466]`** (`Spells Gain 12% of Damage as extra Chaos Damage`), anchored around Keystone **`Wildsurge Incantation [49363]`**.
  - **`Forced Outcome [55135]` (`InevitableCriticalHits`):** Converts **`33.9%` Pre-Effective Crit Chance** into **`100%` Effective Critical Strike Chance** while scaling effective **Crit Multiplier (`2.44x`)** from BOTH Pre-Effective Crit Chance and additive Crit Damage Bonus (`Direct Approach`, `Critical Overload`, `Dueling Wand`, `Tasalian Focus`, `Solar Amulet`, `Sapphire` jewel).
  - **`The Lesser Harm [34313]` & `Fateful Vision [37782]`:** `The Lesser Harm` makes enemy critical hits Unlucky (natively parsed) and enemy hit damage Unlucky (L2 honestly disclosed as `unparsed_passive`), while `Fateful Vision` grants `Align Fate` (`Tree:37782`, honestly disclosed as `unmapped_skill_stat`).
- **Defensive Identity:** **`2,365` Life + `6,975` Energy Shield (`9,340` combined pool)**, **`78% / 78% / 78% / 76%`** overcapped Maximum Resistances (`+7 / +7 / +7 / +28%` overcap at `L90 Endgame` via `Biostatic Ring`'s `+1%` All Max Res + `Soul Core of Tzamoto` / `Puhuarte` / `Xopec`), **`9,340` Physical / `37,360` Elemental / `24,385` Chaos** live Pinnacle Maximum Hits, **`The Lesser Harm`** Unlucky enemy critical/hit rolls, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`144.4/s` passive Life Regeneration** (`Oracle's Shroud` + `Heavy Belt` + `Vitality II`, comfortably offsetting `Relinquish Your Life`'s `99.45/s` Life Cost with **`+44.95/s` net surplus**), **`871.9/s` ES Recharge** backed by `Convalescence` and `Barkskin`, `Heavy Belt` (`Has 2 Charm Slot`, `25%` Stun Threshold) with `Thawing` and `Staunching` Charms, and **`1.31x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/druid/oracle/unseen_path_inevitable_crit_plant_oracle.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** across all 61 crafted items [`validate_item` valid = `61/61`, `4/4` `{enchant}Allocates` amulets, `0` `{crafted}Allocates`], **0 PoB2 warnings**, **0 `auditInvariants`**, **0 `charm_slot_overflow`**, **0 `unlock_constraint_violation`**, and only **2 disclosed Oracle `engineGaps`** on `L90 Endgame`).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Druid Oracle `The Unseen Path`, `Forced Outcome`, `Thrashing Vines`, `Entangle`, `Thunderstorm`, and `Wildsurge Incantation` community guides, PoE2DB mechanics verification, gameplay footage, and ladder snapshots:

- [PoE2DB — Oracle Ascendancy](https://poe2db.tw/us/Oracle)
- [PoE2DB — The Unseen Path](https://poe2db.tw/us/The_Unseen_Path)
- [PoE2DB — Forced Outcome](https://poe2db.tw/us/Forced_Outcome)
- [PoE2DB — The Lesser Harm](https://poe2db.tw/us/The_Lesser_Harm)
- [PoE2DB — Fateful Vision](https://poe2db.tw/us/Fateful_Vision)
- [PoE2DB — Thrashing Vines](https://poe2db.tw/us/Thrashing_Vines)
- [PoE2DB — Entangle](https://poe2db.tw/us/Entangle)
- [PoE2DB — Thunderstorm](https://poe2db.tw/us/Thunderstorm)
- [PoE2DB — Wildsurge Incantation](https://poe2db.tw/us/Wildsurge_Incantation)
- [Maxroll — PoE2 Druid Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Druid Builds Hub](https://mobalytics.gg/poe-2/druid-builds)
- [poe.ninja — PoE2 Oracle Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Oracle Thrashing Vines Entangle Plant Caster Guide Search](https://www.youtube.com/results?search_query=poe2+oracle+thrashing+vines+entangle+plant+build+guide)

### Gameplay-Driven Reconsiderations

1. **Routing Strictly Through `50084` (`Guardian of the Wilds`) to Eliminate `Armour-to-Elemental` Caveats:** Druid's starting node `61525` splits into `13855 -> Bastion of the Forest [28950]` (which carries an unmodeled Armour-to-Elemental line) and `50084 -> Guardian of the Wilds [6898]`. Routing exclusively out of `50084` avoids the `Armour-to-Elemental` engine gap completely while accelerating straight into Witch/Druid ES, Mana Regeneration, `Wildsurge Incantation`, and the hidden Oracle cluster.
2. **Respecting Oracle `[B1]` `+1` ExtraPoints Shift on `characterLevelAutoMode="true"`:** Because small ascendancy travel node `11335` (`-> The Unseen Path [5571]`) grants `+1 Passive Skill Point`, PoB2's `EstimatePlayerProgress` subtracts `ExtraPoints` when computing auto-level. Allocating `57 / 89 / 99 / 104 / 114` normal passives on `L45 / L65 / L75 / L80 / L90` guarantees exact `sharedLevel == 45 / 65 / 75 / 80 / 90` on every reload and loadout switch.
3. **Exploiting `Forced Outcome [55135]` + Hidden Oracle `Extra Chaos` & `Archmage` Triple-Element Scaling:** Under `Forced Outcome`, every hit is a guaranteed critical strike (`100%` effective crit), and both Pre-Effective Crit Chance (`33.9%`) and Crit Damage Bonus multiply into **`2.44x` effective Crit Multiplier**. Stacking `Thrashing Vines`'s high base Physical spell damage with `Relinquish Your Life [11160]` (`21%` Extra Chaos), `Night's Bite [56466]` (`12%` Extra Chaos), `Chaos Attunement`, `Dueling Wand` (`30%` Extra Lightning), and `Archmage` (`1,520` Max Mana) produces **`121,105.7` uncursed Pinnacle DPS** plus `9,992.3` Bleed DPS (`Bleed III`).
4. **Solving Dual Mana (`413.4/s`) + Life (`99.45/s`) Sustain Passively Without Flask Traps:** Level 29 `Thrashing Vines` with `Relinquish Your Life`'s path nodes (`9%` Mana Cost converted to Life + `53%` increased Life Cost) costs `212` Mana (`413.4/s`) and `51` Life (`99.45/s`) at `1.950` casts/s. Combining `Flowing Raiment` (`45%` Mana Regen implicit + `35.7/s` Life Regen), `Heavy Belt` (`28.4/s` Life Regen), `Vitality II`, `Clarity II`, `68%` Mana Regen across Focus/Amulet/both Rings, **`{enchant}Allocates Arcane Blossom`**, and tree efficiency (`Open Mind`, `Mana Blessing`, `Efficient Casting`, `Mind Eraser`, `Sturdy Mind`, `Insightfulness`, `Sapphire` jewel) achieves **`426.8/s` Mana Regen (`+13.4/s` surplus)** AND **`144.4/s` Life Regen (`+44.95/s` surplus)** — **`100.0%` passive sustain on both resources**.
5. **Eliminating Unmapped Secondary Quality Stats & Wand-Skill Invariants:** Testing revealed that Q20 `Entangle` and Q20 `Barkskin` emit unmapped quality stat warnings in PoB2 `v0.26.0`, whereas keeping `Entangle` and `Barkskin` at Q0 keeps `damage_audit()` spotless outside Oracle's two inherent ascendancy gaps. Supporting L25 `Bone Wand` (`Bone Blast`) and L45 `Offering Wand` (`Exsanguinate`) with `Rapid Casting I` keeps `unsupported_default_attack == 0` on all 7 loadouts.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 4 hidden Oracle main-tree notables (`Powerful Casting`, `Relinquish Your Life`, `Cower Before the First Ones`, `Night's Bite`), `Wildsurge Incantation`, `The Unseen Path`, `Forced Outcome`, `Anoint: Arcane Blossom`, all 27 active tree notables, `Thrashing Vines`, all 5 primary supports, `Entangle` (Q0), `Thunderstorm`, `Archmage`, `Convalescence`, and `Barkskin` (Q0) parse natively in PoB2 `v0.26.0`. Exactly **2 Oracle ascendancy `engineGaps`** remain active on `L90 Endgame` and are disclosed transparently:

1. **`unparsed_passive: The Lesser Harm` (`nodeId=34313`, severity `high`):** Line 1 (`Enemy Critical Hits are Unlucky`) parses natively, while Line 2 (`Damage of Enemies Hitting you is Unlucky`) is unparsed in PoB2 `v0.26.0` (meaning true in-game average enemy hit mitigation is slightly stronger than PoB2's conservative Max Hits).
2. **`unmapped_skill_stat: Align Fate` (`Tree:37782` granted by `Fateful Vision`, severity `medium`):** Five `spellflux_*` / timing stats on `Align Fate` (`spellflux_frequency_+%_final_per_socketed_valid_spell`, `spellflux_spell_damage_+%_final_if_matching_flux_cast`, `hide_minion_frame`, `skill_does_not_pathfind`, `cooldown_recovery_modifiers_also_apply_to_repeat_interval`) are unmapped in PoB2 `v0.26.0`, so `Fateful Vision`'s intermittent spell-flux damage proc is conservatively valued at `0` DPS in our headline figure.
- **Zero other gaps:** `0` `empty_base_flags`, `0` `defence_or_companion_caveat` (`Armour-to-Elemental` avoided via `50084`), `0` `penetration_floor_caveat`, `0` `auditInvariants`, and `0` warnings across all 7 loadouts.
- **Honest Accounting Caveats (Not Flagged by `damage_audit`):** Secondary `Entangle` (`69,492.9` Pin DPS), `Thunderstorm` (`10,107.8` Pin DPS + Overgrowth synergy), `Fateful Vision` (`Align Fate`) procs, and disabled `Vulnerability` (`122,634.4` Cursed Pin DPS) are conservatively excluded from the **`121,105.7`** uncursed Pinnacle headline.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` directly from disk under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, Cursed `Vulnerability`, and secondary `Entangle`/`Thunderstorm` separated cleanly). Zero fake config toggles, zero unchecked Shock/Overgrowth/Wither toggles, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (League Start) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Thrashing Vines`)** *(Std Boss)* | `9,634.4` *(9,919.4)* | `73,937.0` *(80,224.2)* | **`121,105.7`** *(131,426.9)* | **+1,157.0%** |
| **Pinnacle Burst DPS (`Thrashing Vines`)** *(Cursed `Vulnerability`)* | `9,634.4` *(—)* | `73,937.0` *(—)* | **`121,105.7`** *(Cursed: `122,634.4`)* | **+1,157.0%** |
| **Secondary Skills (`includeInFullDPS=false`)** | `Entangle` 3L | `Entangle` 5L + `Thunderstorm` 4L | **`Entangle`: `69,492.9`** / **`Thunderstorm`: `10,107.8`** | Full plant rotation |
| **Dual Passive Sustain (Mana / Life)** | `100%` (`303.7/122.6`, `48.3/30.2`) | `100%` (`394.1/359.0`, `139.1/88.8`) | **`100.0%`** (**`426.8/413.4`**, **`144.4/99.45`**) | **+123.1/s Mana, +96.1/s Life** |
| **Speed / Crit (`Pre -> Eff x Mult`) / AvgDmg** | `1.680/s` / `11.2% -> 100% x 1.30` / `5,734.7` | `1.930/s` / `31.8% -> 100% x 2.05` / `35,076.2` | **`1.950/s` / `33.9% -> 100% x 2.44` / `56,981.2`** *(+`9,992.3` Bleed)* | **+87.7% Crit Mult** |
| **Life / Energy Shield / Mana** | `2,644 / 3,422 / 1,373` | `2,346 / 6,583 / 1,502` | **`2,365 / 6,975 / 1,520`** (`9,340` eHP) | **+103.8% ES** |
| **ES Recharge / Movement Speed** | `427.8/s` / `1.261x` | `822.9/s` / `1.261x` | **`871.9/s` / `1.310x`** | **+103.8% Recharge** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `6,066 / 21,664 / 21,664 / 21,664 / 6,500` | `8,929 / 35,716 / 35,716 / 35,716 / 23,490` | **`9,340 / 37,360 / 37,360 / 37,360 / 24,385`** | **+54.0% Phys / +275.2% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 33%` | `78 / 78 / 78 / 76%` | **`78 / 78 / 78 / 76%`** (`+7/+7/+7/+28%` OC) | **+3/+3/+3/+43%** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 100 (70)` | `205 / 218 (13)` | **`205 / 224 (19)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `0` / `2` | `0` / `0` / `2` | **`0` / `0` / `2`** (Oracle `34313` + `37782`) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-22 Div)` | **`High Endgame (~45-60 Div)`** | Single-set Wand + Focus |

### What Changed Between Iterations

- **V1 -> V2:** Upgraded from ilvl 68 starter `Dueling Wand` + `Druidic Focus` + 5-link `Thrashing Vines` (without `Archmage` or `Thunderstorm`) to ilvl 75 `Dueling Wand` (`+4` Phys Spell, `30%` Extra Lightning, spell crit) + `Sacred Focus` (`+1` Spell) + `Flowing Raiment` (`Soul Core of Ticaba`) + `Solar Amulet` (`{enchant}Allocates Arcane Blossom`, `+3` Spell) + `Biostatic Ring` + `Soul Core` armour sockets + `Archmage` (`Clarity II` + `Vitality II`) + `Barkskin` + `Bleed III` 6th link + socketed 4-mod ilvl 75 `Sapphire` jewel (`57242`) — lifting Pinnacle sustained DPS from `9.6k` to `73.9k` (`+667%`), capping all four resists at **`78/78/78/76%`**, and raising Chaos Max Hit from `6,500` to `23,490`.
- **V2 -> V3:** Upgraded to ilvl 82 6-affix legal rares (`Briarheart Wand` with `Perfect Vision Rune`, `Verdant Aegis` `Tasalian Focus` with `Perfect Iron Rune` + dual spell crit/mult, `Oracle's Shroud` `Flowing Raiment` `684` ES + `35.7/s` Life Regen, `Foresight Crown` `432` ES, `Thornweave Gloves` `270` ES, `Rootstrider Sandals` `35%` MS, `Unseen Path Pendant` `Solar Amulet` `+3` Spell + `39%` Crit Mult, `Biostatic Ring` + `Amethyst Ring` with `20%` Cast Speed + `68%` Mana Regen, `Heavy Belt` with `+36` Str meeting `Thrashing Vines`'s `86` Str req cleanly, and socketed ilvl 82 `Sapphire` jewel `[57242]`) plus Level 20 Q20 gems and disabled Level 20 Q20 `Vulnerability` — pushing Pinnacle sustained DPS to **`121,105.7`** (`131,426.9` Boss) with **`100.0%`** dual passive sustain (`+13.4/s` Mana, `+44.95/s` Life), **`9,340` Phys / `37,360` Ele / `24,385` Chaos** Max Hits, and `61/61` `validate_item`-clean crafted items.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.2 | 7.4 | **7.6** | Smooth 0-warning, 0-invariant progression across all 7 milestones (`L1 Entangle` -> `L25 Entangle + Thrashing Vines + Thunderstorm` with capped `75/75/75%` Ele Res -> `L45 Wildsurge Incantation + The Unseen Path + The Lesser Harm` at `57` normal pts -> `L65 Forced Outcome + Archmage + 75/75/75/75%` capped all resists -> `L75..L90 78/78/78/76%` with `Fateful Vision`) and legal Charms (`0/0 -> 1/2 -> 2/2`); docked slightly for L1 mana pacing and L65 transitional Mana regen gap (`81%` uptime until `Flowing Raiment` / `Arcane Blossom` lock in at maps). |
| `map_clear_qol` | 5.6 | 7.4 | **7.5** | `Entangle` (`69.5k` Pin DPS, `Magnified Area II`, `2.778/s`) blankets screens with creeping vines while `Thrashing Vines` and `Thunderstorm` (`Overabundance II`) trigger Overgrowth cascades at `1.31x` MS; honest 2-button caster cadence without instant herald chains keeps it cleanly inside the `7.0–7.5` band. |
| `sustained_boss_dps` | 4.5 | 7.2 | **7.5** | **`121,105.7`** honest uncursed Pinnacle sustained DPS (`131,426.9` Std Boss; `122,634.4` Cursed `Vulnerability`; `69,492.9` secondary `Entangle`) at verified **`100.0%`** dual passive sustain (`426.8/s` vs `413.4/s` Mana, `144.4/s` vs `99.45/s` Life); centered squarely inside the `40k–200k` (`7.0–7.9`) rubric band. |
| `survivability_recovery` | 5.4 | 7.7 | **7.9** | Massive `2,365` Life + `6,975` ES (`9,340` eHP) producing **`9,340` Phys / `37,360` Ele / `24,385` Chaos** live Pinnacle Max Hits with overcapped **`78/78/78/76%`** Max Res, `The Lesser Harm` Unlucky enemy crit+hit mitigation, `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `144.4/s` Life Regen, `871.9/s` ES Recharge, `Convalescence` + `Barkskin`, and `2/2` Charms; sits at the top of the `7.5–7.9` band, grounded below `8.0` for `0%` Block/Evasion. |
| `budget_progression` | 7.2 | 7.0 | **6.6** | Clean single-weapon-set progression with zero chase uniques and a `73.9k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`+4` Phys Spell `Dueling Wand`, `+3` Spell `Solar Amulet`, `Biostatic Ring`, `Perfect Vision`/`Iron` Runes, 4 defensive Soul Cores, and 1 4-mod `Sapphire` jewel — `~45–60 Div`). |
| `pob2_accuracy` | 7.4 | 8.0 | **8.0** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / `61/61` `validate_item`-verified `Crafted: true` gear / `0` `Armour-to-Elemental` caveat, minus `-0.5` for unparsed `The Lesser Harm [34313]` L2 (`Damage of Enemies Hitting you is Unlucky`) and `-0.5` for unmapped `Fateful Vision` (`Align Fate` `Tree:37782`) spell-flux stats. |
| **`overall` (mean)** | **5.88** | **7.45** | **7.52** | **High-eHP, dual-sustained, hidden-node Inevitable Crit Plant Oracle.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` (respecting Oracle `[B1]` `+1` ExtraPoints from `11335` on `L45..L90`) and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, 0 `unlock_constraint_violation`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.3 / 0.3 | 6.7 / 1.8 | `50 / 12 / 56` | 0 / 0 / 0 / 0 | 62 / 62 / 62 / 62 / 56 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 108.5 / 33.4 | 108.5 / 33.4 | `798 / 562 / 508` | 75 / 75 / 75 / 0 | 1,360 / 5,440 / 5,440 / 5,440 / 1,079 | 0 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 57 (4) | 45 | -30 | None | 1,909.0 / 1,384.3 | 1,909.0 / 1,384.3 | `1,339 / 2,020 / 772` | 75 / 75 / 75 / 48 | 3,359 / 13,436 / 13,436 / 13,436 / 4,517 | 30 / 142 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 89 (6) | 65 | -50 | Boss | 25,552.8 / 22,897.1 | 31,592.8 / 28,309.4 | `2,018 / 5,267 / 1,212` | 75 / 75 / 75 / 75 | 7,285 / 29,140 / 29,140 / 29,140 / 18,606 | 175 / 218 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 99 (8) | 75 | -60 | Boss | 66,385.6 / 60,877.3 | 70,964.7 / 65,076.5 | `2,157 / 5,376 / 1,407` | 78 / 78 / 78 / 76 | 7,533 / 34,241 / 34,241 / 34,241 / 20,188 | 205 / 218 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 104 (8) | 80 | -60 | Boss | 92,011.7 / 84,648.3 | 92,967.7 / 85,527.7 | `2,226 / 6,619 / 1,451` | 78 / 78 / 78 / 76 | 8,845 / 40,205 / 40,205 / 40,205 / 23,065 | 205 / 223 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 114 (8) | 90 | -60 | Pinnacle | 131,426.9 / **121,105.7** | 131,426.9 / **121,105.7** | **`2,365 / 6,975 / 1,520`** | **78 / 78 / 78 / 76** | **9,340 / 37,360 / 37,360 / 37,360 / 24,385** | **205 / 224** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 97 / 86`, `Dex 7 / 0`, `Int 171 / 157` (`0` warnings even when disabled Level 20 Q20 `Vulnerability` is toggled on); Spirit **`205 / 224` (`19` unreserved)** covering `Archmage` (`100` + `Clarity II` `20` + `Vitality II` `20` = `140`), `Convalescence` (`30`), and `Barkskin` (`35`).
- **Dual Resource Sustain (`Mana` + `Life` + `ES`):**
  - **Mana:** `1,520` Max Mana; **`426.8/s` net Mana Regeneration** vs **`413.4/s`** continuous `Thrashing Vines` cost (`212` Mana x `1.950/s`) = **`+13.4/s` net passive Mana surplus (`100.0%` uptime)**.
  - **Life:** `2,365` Max Life; **`144.4/s` net Life Regeneration** (`Oracle's Shroud` `35.7/s` + `Heavy Belt` `28.4/s` + `Vitality II`) vs **`99.45/s`** continuous `Relinquish Your Life` Life cost (`51` Life x `1.950/s`) = **`+44.95/s` net passive Life surplus (`100.0%` uptime)**.
  - **Energy Shield:** `6,975` Max ES with **`871.9/s` ES Recharge**, `Convalescence` emergency recharge, and `Barkskin`.
- **Hidden `unlockConstraint` Proof (`The Unseen Path [5571]`):** Live tree inspection on `L90 Endgame` confirms **15 allocated hidden `unlockConstraint` nodes** with `0` `unlock_constraint_violation`, including **4 hidden Oracle notables**: `Powerful Casting [3281]`, `Relinquish Your Life [11160]`, `Cower Before the First Ones [12940]`, and `Night's Bite [56466]`.
- **Cursed Parity (`Vulnerability`):** Enabling disabled Level 20 Q20 `Vulnerability` (`Heightened Curse` + `Focused Curse`) raises Pinnacle `CombinedDPS` from `121,105.7` to **`122,634.4` (`+1.26%`)** with `0` warnings, while keeping `Vulnerability` disabled in XML preserves the strictly uncursed **`121,105.7`** headline.
- **Exact L90 Item Implicit / Rune / Enchant Audit (`61/61` `validate_item` valid, `4/4` `{enchant}Allocates`, `0` `{crafted}Allocates`):**
  - `Weapon 1`: **`Briarheart Wand`** (`Dueling Wand`, ilvl 82, Q20, 1 socket: `Perfect Vision Rune`, implicit `Grants Skill: Level 1 Spellslinger`; `Gain 30% of Damage as Extra Lightning Damage`, `57% more Spell Damage`, `72%` Spell Crit Chance, `39%` Spell Crit Damage Bonus, `30%` Cast Speed, `+4` Physical Spell Skills).
  - `Weapon 2`: **`Verdant Aegis`** (`Tasalian Focus`, ilvl 82, Q20, 1 socket: `Perfect Iron Rune`, `259` ES; `+89` ES, `21% more Spell Damage`, `+1` All Spell Skills, `59%` Spell Crit Chance, `34%` Spell Crit Damage Bonus, `68%` Mana Regen).
  - `Body Armour`: **`Oracle's Shroud`** (`Flowing Raiment`, ilvl 82, Q20, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba`, `684` ES, implicit `45%` Mana Regen; `+96` ES, `109%` ES, `+61` Spirit, `45%` Fire Res, `27%` Chaos Res, `35.7/s` Life Regen).
  - `Helmet`: **`Foresight Crown`** (`Ancestral Tiara`, ilvl 82, Q20, 1 socket: `Soul Core of Tzamoto`, `432` ES; `+72` ES, `99%` ES, `+177` Life, `34%` Crit Chance, `45%` Light Res, `27%` Chaos Res).
  - `Gloves`: **`Thornweave Gloves`** (`Sirenscale Gloves`, ilvl 82, Q20, 1 socket: `Soul Core of Puhuarte`, `270` ES; `+59` ES, `99%` ES, `+157` Life, `34%` Crit Chance, `45%` Fire Res, `45%` Cold Res).
  - `Boots`: **`Rootstrider Sandals`** (`Sekhema Sandals`, ilvl 82, Q20, 1 socket: `Soul Core of Xopec`, `198` ES; `35%` MS, `99%` ES, `+157` Life, `45%` Cold Res, `45%` Light Res, `27%` Chaos Res).
  - `Amulet`: **`Unseen Path Pendant`** (`Solar Amulet`, ilvl 82, implicit `+13` Spirit, enchant **`{enchant}Allocates Arcane Blossom`**; `50%` ES, `+188` Mana, `+50` Spirit, `+3` All Spell Skills, `39%` Crit Damage Bonus, `68%` Mana Regen).
  - `Ring 1` (`Biostatic Ring`, implicit `+1%` All Max Res; `40%` Chaos Dmg, `+137` Life, `+178` Mana, `20%` Cast Speed, `45%` Cold Res, `68%` Mana Regen), `Ring 2` (`Amethyst Ring`, implicit `+10%` Chaos Res; `40%` Lightning Dmg, `+137` Life, `+178` Mana, `20%` Cast Speed, `45%` Fire Res, `68%` Mana Regen), `Belt` (`Heavy Belt`, `Has 2 Charm Slot`, `25%` Stun Threshold; `+177` Life, `+122` Mana, `39%` Flask Life Recovery, `+36` Str, `45%` Light Res, `28.4/s` Life Regen), **`Jewel 57242`** (`Sapphire`, ilvl 82, socketed in `<Spec><Sockets>`: `17%` ES, `17%` Crit Damage Bonus, `12%` Mana Regen, `14%` Plant Skill Damage), `Ultimate Life Flask`, `Ultimate Mana Flask`, `Thawing Charm`, `Staunching Charm`.
  - Static XML `<Gem>` Audit: `110` total `<Gem>` elements across all 7 loadouts, **`0` user blank `<Gem nameSpec=""/>` slots**.
- **Active Notables Verified Live:** Ascendancy (`The Unseen Path [5571]`, `The Lesser Harm [34313]`, `Forced Outcome [55135]`, `Fateful Vision [37782]`), Keystone (`Wildsurge Incantation [49363]`), Anoint (`Allocates Arcane Blossom`), and 27 Active Tree Notables (`Cower Before the First Ones` *[hidden]*, `Critical Overload`, `Dampening Shield`, `Dangerous Blossom`, `Direct Approach`, `Efficient Casting`, `Full Recovery`, `Guardian of the Wilds`, `Hallowed`, `Harbinger of Disaster`, `Heavy Buffer`, `Illuminated Crown`, `Insightfulness`, `Mana Blessing`, `Mind Eraser`, `Night's Bite` *[hidden]*, `Open Mind`, `Overzealous`, `Powerful Casting` *[hidden]*, `Practiced Signs`, `Pure Energy`, `Radial Force`, `Raw Power`, `Relinquish Your Life` *[hidden]*, `Spiral into Mania`, `Sturdy Mind`, `Warding Fetish`).

---

## Ledger Entry JSON

```json
{
  "slug": "unseen_path_inevitable_crit_plant_oracle",
  "name": "Unseen Path Inevitable Crit Plant Oracle",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/druid/oracle/unseen_path_inevitable_crit_plant_oracle.xml",
  "reportPath": "docs/gauntlet/builds/druid/oracle/unseen_path_inevitable_crit_plant_oracle_report.md",
  "primarySkill": "Thrashing Vines",
  "weaponSetup": "1H Wand (Dueling Wand) + Focus (Tasalian Focus)",
  "researchLinks": [
    "https://poe2db.tw/us/Oracle",
    "https://poe2db.tw/us/The_Unseen_Path",
    "https://poe2db.tw/us/Forced_Outcome",
    "https://poe2db.tw/us/The_Lesser_Harm",
    "https://poe2db.tw/us/Fateful_Vision",
    "https://poe2db.tw/us/Thrashing_Vines",
    "https://poe2db.tw/us/Entangle",
    "https://poe2db.tw/us/Thunderstorm",
    "https://poe2db.tw/us/Wildsurge_Incantation",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/druid-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+oracle+thrashing+vines+entangle+plant+build+guide"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Align Fate",
    "unparsed_passive: The Lesser Harm"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.2,
        "map_clear_qol": 5.6,
        "sustained_boss_dps": 4.5,
        "survivability_recovery": 5.4,
        "budget_progression": 7.2,
        "pob2_accuracy": 7.4,
        "overall": 5.88
      },
      "sustainedDps": 9634.4,
      "burstDps": 9634.4,
      "life": 2644,
      "es": 3422,
      "maxHits": {
        "phys": 6066,
        "fire": 21664,
        "cold": 21664,
        "lightning": 21664,
        "chaos": 6500
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 33
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.7,
        "budget_progression": 7.0,
        "pob2_accuracy": 8.0,
        "overall": 7.45
      },
      "sustainedDps": 73937.0,
      "burstDps": 73937.0,
      "life": 2346,
      "es": 6583,
      "maxHits": {
        "phys": 8929,
        "fire": 35716,
        "cold": 35716,
        "lightning": 35716,
        "chaos": 23490
      },
      "resists": {
        "fire": 78,
        "cold": 78,
        "lightning": 78,
        "chaos": 76
      },
      "budget": "Mid Endgame (~15-22 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.6,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.9,
        "budget_progression": 6.6,
        "pob2_accuracy": 8.0,
        "overall": 7.52
      },
      "sustainedDps": 121105.7,
      "burstDps": 121105.7,
      "life": 2365,
      "es": 6975,
      "maxHits": {
        "phys": 9340,
        "fire": 37360,
        "cold": 37360,
        "lightning": 37360,
        "chaos": 24385
      },
      "resists": {
        "fire": 78,
        "cold": 78,
        "lightning": 78,
        "chaos": 76
      },
      "budget": "High Endgame (~45-60 Div)"
    }
  }
}
```
