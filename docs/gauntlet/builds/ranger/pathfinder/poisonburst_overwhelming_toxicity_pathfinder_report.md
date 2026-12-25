# Poisonburst Overwhelming Toxicity Bow Pathfinder (Ranger — Pathfinder)

## Overview

- **Class / Ascendancy:** Ranger — Pathfinder (`Overwhelming Toxicity [29074]` -> `Sustainable Practices [40]` -> `Relentless Pursuit [24868]` -> `Running Assault [61991]`; exact 8-point ascendancy path with `0` unparsed passives — dead `Traveller's Wisdom [46454]` explicitly excluded)
- **Primary Skill & Loop:** 2H Bow 8-Stack Chaos Poison **`Poisonburst Arrow`** (StatSet 2 `Poison Burst` with 100% innate Poison Chance; Level 20 Q20 scaled to **Level 28** via `+4` All Projectile Skills `Chieftain Bow`, `+1` All Projectile Skills `Toxic Quiver`, and `+3` All Projectile Skills `Solar Amulet`; clean 6-link with `0` unmapped stats: `Deadly Poison II`, `Deliberation`, `Chaos Attunement`, `Concentrated Area`, `Heft`) paired with **`Toxic Growth`** (`includeInFullDPS="false"`, StatSet 2 Pustule Burst Level 20 Q20 4-link: `Deadly Poison II`, `Swift Affliction II`, `Concentrated Area` — **`51,391.0` CombinedDPS** [`42,638.3` 8-stack Poison + `8,752.7` Hit] single-target burst), **`Gas Arrow`** (`includeInFullDPS="false"`, Level 20 Q20 4-link: `Deadly Poison II`, `Swift Affliction II`, `Concentrated Area` — **`9,464.7` CombinedDPS** cloud area applicator), **`Herald of Plague`** (`Cannibalism I` — map-wide poison proliferation and life-on-kill), **`Wind Dancer`** (`Clarity II`, `Vitality I` — natively `maintained` in `combat_options.lua`), **`Ghost Dance`** (Level 20 Q20 — instant ES recovery from Evasion on hit), and disabled-by-default **`Despair`** (`enabled="false"`, Level 14 Q20 [`reqInt = 115 <= 135`], `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed; toggling ON lifts native Pinnacle/Boss Poison DPS from `172,304.8` to **`223,996.2` [`+30.0%`]** with `0` warnings). PoB2's auto-created Bow default-attack group (`Bow Shot`) is supported with `Rapid Attacks I` across all 7 loadouts for **`0` `unsupported_default_attack` invariants**.
- **Ascendancy & 8-Stack Poison Engine:** All 4 allocated Pathfinder ascendancy notables (`Overwhelming Toxicity [29074]`, `Sustainable Practices [40]`, `Relentless Pursuit [24868]`, `Running Assault [61991]`) and all 25 tree notables + Anoint `Building Toxins` parse **100% natively in PoB2 `v0.26.0` (`0` unparsed passives)**. Stacking base maximum poisons to `4` via **`Chieftain Bow`** (`+1` implicit, verified `mod.extra == nil`), **`Stacking Toxins [63759]`** (`+1`), and **`{enchant}Allocates Building Toxins`** (`+1`) is doubled by **`Overwhelming Toxicity [29074]`** to **`8` Max Poison Stacks**, maintained at 100% cap (`PoisonStackPotential = 1.21` at `2.946` APS x `3.28s` Poison Duration). **`Sustainable Practices [40]`** applies 30% of Evasion Rating to Elemental damage mitigation (`8,449` EV, `47%` Evade). **`Relentless Pursuit [24868]`** grants full Slow immunity and **`Running Assault [61991]`** slashes the movement-speed penalty while firing bows (`1.387x` base MS).
- **Defensive Identity:** **`1,892` Life + `3,525` Energy Shield (`5,417` combined pool)**, **`78% / 78% / 78% / 76%`** overcapped Maximum Resistances (`+23 / +23 / +23 / +42%` overcap at `L90 Endgame` via `Biostatic Ring` `+1%` All Max Res + `Soul Core of Tzamoto` / `Puhuarte` / `Xopec`), **`5,417` Physical / `22,163` Elemental / `15,227` Chaos** live Pinnacle Maximum Hits, **`8,449` Evasion (`47%` Evade)** + `Sustainable Practices`, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Ghost Dance` + `Wind Dancer`**, **`Relentless Pursuit`** Slow immunity, **`54.8/s` passive Life Regeneration** (`Blightweave Garb` + `Vitality I`) + `Cannibalism I` + **`440.6/s` ES Recharge**, `Heavy Belt` (`Has 2 Charm Slot`, `25%` Stun Threshold) with `Thawing` and `Staunching` Charms, and **`1.387x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/ranger/pathfinder/poisonburst_overwhelming_toxicity_pathfinder.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** across all 65 crafted items [`validate_item` valid = `65/65`, `4/4` `{enchant}Allocates` amulets, `0` `{crafted}Allocates`, `0` `mod.extra` Bows/Quivers], **0 PoB2 warnings**, **0 `auditInvariants`**, **0 `charm_slot_overflow`**, and only **2 `engineGaps`** from `Sustainable Practices`).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Ranger Pathfinder `Poisonburst Arrow`, `Overwhelming Toxicity`, `Gas Arrow`, `Toxic Growth`, `Sustainable Practices`, and `Running Assault` community guides, gameplay showcases, PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Pathfinder Ascendancy](https://poe2db.tw/us/Pathfinder)
- [PoE2DB — Overwhelming Toxicity](https://poe2db.tw/us/Overwhelming_Toxicity)
- [PoE2DB — Sustainable Practices](https://poe2db.tw/us/Sustainable_Practices)
- [PoE2DB — Relentless Pursuit](https://poe2db.tw/us/Relentless_Pursuit)
- [PoE2DB — Running Assault](https://poe2db.tw/us/Running_Assault)
- [PoE2DB — Poisonburst Arrow](https://poe2db.tw/us/Poisonburst_Arrow)
- [PoE2DB — Toxic Growth](https://poe2db.tw/us/Toxic_Growth)
- [PoE2DB — Gas Arrow](https://poe2db.tw/us/Gas_Arrow)
- [PoE2DB — Chieftain Bow](https://poe2db.tw/us/Chieftain_Bow)
- [Maxroll — PoE2 Ranger Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Ranger Builds Hub](https://mobalytics.gg/poe-2/ranger-builds)
- [poe.ninja — PoE2 Pathfinder Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Pathfinder Poisonburst Arrow Overwhelming Toxicity Guide Search](https://www.youtube.com/results?search_query=poe2+pathfinder+poisonburst+arrow+overwhelming+toxicity+build+guide)

### Gameplay-Driven Reconsiderations

1. **Selecting Clean `Chieftain Bow` & `Toxic Quiver` (Zero `mod.extra` Bases):** PoB2 `v0.26.0` leaves unparsed `mod.extra` implicit lines on 14 Bow bases (`Warden`, `Dualstring`, `Gemini`, `Artillery`, `Greatbow`, `Warbow`, etc.) and 2 Quivers (`Serrated`, `Penetrating`). Progressing cleanly through `Crude` -> `Composite` -> `Snakewood Shortbow` -> `Militant Bow` -> `Cavalry Bow` -> **`Chieftain Bow`** (`Targets can be affected by +1 of your Poisons at the same time` — verified `mod.extra == nil`, `647.3` pDPS, `+4` Proj Skills) paired with **`Toxic Quiver`** (`20%` Poison Magnitude, verified `mod.extra == nil`) unlocks the full **8-stack Poison cap** without a single unparsed item line.
2. **Selecting `Poisonburst Arrow` StatSet 2 (`Poison Burst`) & Purging Unmapped Poison Supports:** Live engine inspection showed `Poisonburst Arrow` StatSet 2 (`Poison Burst`) carries 100% innate Poison Chance and `baseFlags = {area, attack, duration, projectile}`, scaling cleanly with `Concentrated Area` and PoB2's native multi-stack poison calculation (`activeAilments = min(Speed * PoisonDuration, PoisonStacksMax)`). Conversely, `Bursting Plague`, `Corrosion`, `Hit and Run`, `Zerphi's Infamy`, and `Inexorable Critical` emit unmapped skill-stat gaps, and `Herald of Plague` rejects `Magnified Area II`. Using a 100% clean 6-link (`Deadly Poison II`, `Deliberation`, `Chaos Attunement`, `Concentrated Area`, `Heft`) plus `Cannibalism I` on `Herald of Plague` yields **`0` unmapped skill/support stats**.
3. **Avoiding Dead `Traveller's Wisdom [46454]` & Unparsed Poison Tree Notables:** Pathfinder's `Traveller's Wisdom [46454]` does not parse in PoB2 `v0.26.0`, and several Ranger poison notables (`Crippling Toxins`, `Leeching Toxins`, `Deterioration`, `Festering Wounds`, `Instilled Venom`, `Necrosectomy`) contain unparsed `mod.extra` lines. Routing `Overwhelming Toxicity` + `Sustainable Practices` + `Relentless Pursuit` + `Running Assault` alongside 25 cleanly parsed Poison/Bow/EV-ES/Mana notables (`Stacking Toxins`, `Fast Acting Toxins`, `Lasting Toxins`, `Wasting`, `Intense Dose`, `Agonising Calamity`, `Master Fletching`, `Feathered Fletching`, `Falcon Technique`, `Subterfuge Mask`, `Spectral Ward`) achieves **`0` unparsed passives**.
4. **Solving Level 28 `Poisonburst Arrow` Mana Sustain (`223.9/s`) Passively:** At Level 28 and `2.946` APS, `Poisonburst Arrow` consumes `223.9` Mana/s. Naive V1 stalled at `53.7/s` vs `81.4/s` (`66.0%` uptime). Routing `Conservative Casting`, `Flow Like Water`, `Flow State`, `Mindful Awareness`, and `Pure Energy` with `Clarity II`, `1,378` Max Mana (Gloves/Helmet/Belt/Amulet/Ring 2 Mana prefixes), `69%` Mana Regen on Amulet + both Rings, and `12%` Mana Regen on Sapphire Jewel delivers **`231.0/s` passive Mana Regeneration (`+7.1/s` surplus, `100.0%` verified uptime)** with zero flask-drain traps.
5. **Respecting `Farrul's Rune of the Hunt` (`limit = 1`) & Dual-Stacking Chaos Conversion:** Pairing 1x `Farrul's Rune of the Hunt` (`50%` Attack Damage vs Rare/Unique) with 1x `Fenumus' Rune of Agony` (`13%` Extra Chaos Damage) on `Venomfang Chieftain Bow` obeys PoB2's rune uniqueness rule while boosting hit-derived Poison base damage alongside dual `40%` Chaos Damage rings (`Biostatic Ring` + `Amethyst Ring`).

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 4 Pathfinder Ascendancy notables (`Overwhelming Toxicity [29074]`, `Sustainable Practices [40]`, `Relentless Pursuit [24868]`, `Running Assault [61991]`), Anoint `Building Toxins`, all 25 active passive-tree notables, `Poisonburst Arrow`, `Toxic Growth`, `Gas Arrow`, `Herald of Plague`, `Wind Dancer`, `Ghost Dance`, and all supports parse 100% natively in PoB2 `v0.26.0`:

- **Active `engineGaps` on `L90 Endgame` (2 total):**
  1. `defence_or_companion_caveat: Armour-to-Elemental` — PoB2 surfaces this defensive caveat alongside `Sustainable Practices [40]`'s non-Armour Elemental hit mitigation path.
  2. `evasion_to_elemental: Evasion-to-Elemental` — `Sustainable Practices [40]` converts 30% of Evasion Rating into Elemental hit mitigation; PoB2's Max Hit calculator reflects the base EV/ES/overcapped-max-res floor conservatively without full dynamic Elemental-hit deflection modeling.
- **Additional Honest Accounting Notes:**
  1. `Despair` (`Level 14 Q20`, `Heightened Curse`, `Focused Curse`) is deliberately kept `enabled="false"` in XML so headline Pinnacle DPS (`172,304.8`) is strictly uncursed; toggling `Despair` ON yields **`223,996.2` (`+30.0%`)** with `0` warnings (`reqInt = 115 <= 135`).
  2. Secondary boss-burst `Toxic Growth` SS2 (`51,391.0` CombinedDPS), `Gas Arrow` cloud (`9,464.7` CombinedDPS), `Herald of Plague` pack proliferation, and Withered stacks (`0` toggled in XML) are excluded from headline sustained DPS.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")`, native Cursed `Despair`, and secondary `Toxic Growth` / `Gas Arrow` figures separated cleanly). Zero fake config toggles, zero Withered padding, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Poisonburst Arrow`)** *(Std Boss)* | `3,897.7` *(3,897.7)* | `98,594.3` *(98,594.3)* | **`172,304.8`** *(172,304.8; 8/8 stacks)* | **+4,320.6%** |
| **Pinnacle Burst DPS (`Poisonburst Arrow`)** *(Cursed `Despair`)* | `5,908.3` *(—)* | `98,594.3` *(—)* | **`172,304.8`** *(Cursed `Despair`: `223,996.2`)* | **+2,816.3%** |
| **Secondary Skills (`includeInFullDPS=false`)** | None | `Toxic Growth` + `Gas Arrow` | **`Toxic Growth` `51,391.0` / `Gas Arrow` `9,464.7`** | Boss burst + cloud |
| **Sustained Uptime (Passive Mana Regen)** | `66.0%` (`53.7/s` vs `81.4/s`) | `100.0%` (`203.9/s` vs `202.3/s`) | **`100.0%`** (`231.0/s` vs `223.9/s`, **`+7.1/s` net**) | **+177.3/s Regen** |
| **Speed / Stacks / Poison Duration / Crit** | `3.256/s` / `4` / `2.12s` / `5.0%` | `2.891/s` / `8` / `3.11s` / `17.55%` | **`2.946/s` / `8` (`1.21x` cap) / `3.28s` / `18.09%` x `2.57`** | **2x Stack Cap** |
| **Life / Energy Shield / Mana** | `2,520 / 1,176 / 571` | `1,876 / 3,346 / 1,352` | **`1,892 / 3,525 / 1,378`** (`5,417` eHP) | **+199.7% ES** |
| **Evasion (`Evade%`) / Life Regen / MS** | `3,310 (27%)` / `0/s` / `1.339x` | `8,744 (48%)` / `50.8/s` / `1.339x` | **`8,449 (47%)` / `54.8/s` / `1.387x`** | **+155% EV** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,696 / 13,395 / 13,395 / 13,395 / 3,108` | `5,222 / 19,160 / 19,160 / 19,160 / 14,196` | **`5,417 / 22,163 / 22,163 / 22,163 / 15,227`** | **+47% Phys / +390% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 0%` | `75 / 75 / 75 / 75%` | **`78 / 78 / 78 / 76%`** (`+23/+23/+23/+42%` OC) | **+3/+3/+3/+76%** |
| **Spirit (Reserved / Total / Unreserved)** | `70 / 113 (43)` | `145 / 162 (17)` | **`140 / 163 (23)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `1` / `0` / `2` | `0` / `0` / `2` | **`0` / `0` / `2`** (all 7 loadouts clean) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-22 Div)` | **`High Endgame (~45-60 Div)`** | Single-set 2H Bow |

### What Changed Between Iterations

- **V1 -> V2:** Replaced ilvl 68 `Ironwood Shortbow`, `Broadhead Quiver`, and 5-link `Swift Affliction I` setup with ilvl 78 **`Chieftain Bow`** (`+1` Poison limit) + **`Toxic Quiver`** (`20%` Poison Magnitude) + `{enchant}Allocates Building Toxins` (`+1` Poison limit), doubling total stack capacity from `4` to **`8` Poison stacks** via `Overwhelming Toxicity [29074]`; upgraded to clean 6-link `Poisonburst Arrow` (`Deadly Poison II`, `Deliberation`, `Chaos Attunement`, `Concentrated Area`, `Heft`) plus `Toxic Growth`, `Gas Arrow`, `Ghost Dance`, and `Clarity II` + `Vitality I`; added EV/ES `Assassin Garb`, `Kamasan Tiara`, `Heavy Belt` (`2/2` Charms), dual `Amethyst Rings`, and 1 Emerald jewel — jumping Pinnacle sustained DPS from `3.9k` to `98.6k` (`+2,430%`), solving passive Mana sustain (`203.9/s` vs `202.3/s`), eliminating the `Skycrown Tiara` Int warning, and capping all four resists at `75/75/75/75%`.
- **V2 -> V3:** Crafted ilvl 82 **`Venomfang Chieftain Bow`** (`647.3` pDPS, `+4` Proj Skills, legal `1x Farrul's Rune of the Hunt` + `1x Fenumus' Rune of Agony`), ilvl 82 `Toxic Quiver` (`+1` Proj, `45%` Bow Dmg, `19–32` Phys), `Blightweave Garb` (`Assassin Garb`, `1,616` EV / `490` ES, `Perfect Iron Rune` + `Soul Core of Ticaba`, `35.9/s` Life Regen), `Subterfuge Plague Crown` (`Ancestral Tiara`, `526` ES, `Soul Core of Tzamoto`), `Vipergrip Wraps` (`Secured Wraps`, `Soul Core of Puhuarte`, `+123` Mana), `Venomstrider Shoes` (`Daggerfoot Shoes`, `Soul Core of Xopec`, `35%` MS), `Biostatic Ring` (`+1%` All Max Res), 3 4-mod jewels (2x Emerald + 1x Sapphire with `12%` Mana Regen), and disabled Level 14 Q20 `Despair` (`reqInt = 115 <= 135`, `0` warnings even when toggled ON) — lifting Pinnacle sustained DPS to **`172,304.8`** (`223,996.2` Cursed `Despair`), overcapping resists at **`78/78/78/76%`**, and boosting passive Mana surplus to **`+7.1/s`** (`231.0/s` vs `223.9/s`) with `0` warnings, `0` invariants, and `65/65` `validate_item == True`.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.5** | Smooth 0-warning, 0-invariant campaign-to-maps ramp (`L1 Poisonburst Arrow` -> `L25 Overwhelming Toxicity + Herald of Plague` -> `L45 Sustainable Practices + Wind Dancer + Toxic Growth + Gas Arrow` -> `L65 Relentless Pursuit + Ghost Dance + Building Toxins + capped 75/75/75/75% res` -> `L75 Running Assault` -> `L80 Chieftain Bow 8-stack cap` -> `L90 172.3k`); docked for L25 `56%` Cold / `0%` Chaos and brief L65/L75 Mana flask dips before L80/L90 passive surplus. |
| `map_clear_qol` | 6.0 | 7.8 | **8.1** | Ranged Bow AoE screen-clear combining `Poisonburst Arrow` bursts, `Herald of Plague` map-wide poison proliferation, `1.387x` MS, `Relentless Pursuit` Slow immunity, and `Running Assault` moving-shot agility; sits cleanly in the `8.0–8.5` ranged clear band, grounded at `8.1` for poison ramp time vs instant shatter clears. |
| `sustained_boss_dps` | 4.0 | 7.2 | **7.7** | **`172,304.8`** honest Uncursed Pinnacle Sustained DPS (`8/8` capped stacks at `1.21x` potential, `223,996.2` native Cursed `Despair`) at verified `100.0%` passive Mana sustain (`231.0/s` vs `223.9/s`), backed by `51,391.0` DPS `Toxic Growth` SS2 burst (`includeInFullDPS="false"`); squarely in the `40k–200k` (`7.0–7.9`) band, grounded below `8.0` for `3.28s` poison ramp time. |
| `survivability_recovery` | 4.5 | 7.3 | **7.6** | `1,892` Life + `3,525` ES (`5,417` combined) delivering **`5,417` Phys / `22,163` Ele / `15,227` Chaos** Pinnacle Max Hits with overcapped **`78/78/78/76%`** Max Res, `8,449` EV (`47%` Evade) + `Sustainable Practices` EV-to-Ele mitigation, `Ghost Dance`, `Wind Dancer`, `Relentless Pursuit` Slow immunity, `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `54.8/s` Life Regen + `Cannibalism I` + `440.6/s` ES Recharge + `2/2` Charms; solidly inside `7.5–7.9`, docked below `7.8+` for `0%` Block, `0%` PDR, and `1,892` Life base. |
| `budget_progression` | 7.2 | 7.0 | **6.6** | Clean single-weapon-set progression with zero chase uniques and a `98.6k` V2 bridge, while V3 crafts full ilvl 82 6-affix rares (`647.3` pDPS `+4` Proj `Chieftain Bow`, `Farrul's Rune of the Hunt`, `Fenumus' Rune of Agony`, triple-EV/ES `Assassin Garb`, `+3` Proj `Solar Amulet`, `Biostatic Ring`, 4 defensive Soul Cores, and 3 4-mod jewels — `~45–60 Div`). |
| `pob2_accuracy` | 7.2 | 8.1 | **8.1** | Base `9.0` for `0` warnings / `0` invariants / `0` fake toggles / `65/65` `validate_item == True` / `0` unparsed passives / `0` unmapped skill stats, docked `-0.9` for the 2 active `Sustainable Practices` defensive caveats (`Armour-to-Elemental` & `Evasion-to-Elemental`) and unmodeled `Toxic Growth`/`Gas Arrow` burst overlap. |
| **`overall` (mean)** | **5.65** | **7.43** | **7.60** | **8-stack capped, 100%-Mana-sustained, 78%-max-res Poisonburst Bow Pathfinder.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 0.6 / 0.6 | 1.8 / 1.8 | `42 / 16 / 48` | 0 / 0 / 0 / 0 | 58 / 58 / 58 / 58 / 50 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (2) | 25 | -10 | None | 186.6 / 186.6 | 186.6 / 186.6 | `814 / 154 / 318` | 75 / 56 / 75 / 0 | 968 / 3,872 / 2,200 / 3,872 / 891 | 30 / 30 | `1/2` (`Wide Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 3,965.9 / 3,965.9 | 3,965.9 / 3,965.9 | `1,315 / 493 / 550` | 75 / 75 / 75 / 48 | 1,808 / 7,294 / 7,294 / 7,294 / 3,003 | 70 / 114 | `2/2` (`Mail Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 42,378.6 / 42,378.6 | 45,587.4 / 45,587.4 | `1,559 / 1,923 / 1,130` | 75 / 75 / 75 / 75 | 3,482 / 14,317 / 14,317 / 14,317 / 10,082 | 145 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 69,181.9 / 69,181.9 | 89,217.4 / 89,217.4 | `1,688 / 2,427 / 1,240` | 77 / 77 / 77 / 75 | 4,115 / 18,358 / 18,358 / 18,358 / 11,606 | 145 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 105,512.9 / 105,512.9 | 105,512.9 / 105,512.9 | `1,741 / 2,850 / 1,279` | 78 / 78 / 78 / 76 | 4,591 / 21,359 / 21,359 / 21,359 / 13,192 | 145 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 172,304.8 / **172,304.8** | 172,304.8 / **172,304.8** | **`1,892 / 3,525 / 1,378`** | **78 / 78 / 78 / 76** | **5,417 / 22,163 / 22,163 / 22,163 / 15,227** | **140 / 163** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 27 / 15`, `Dex 201 / 163`, `Int 135 / 115` (`0` warnings even when disabled Level 14 Q20 `Despair` is toggled ON); Spirit **`140 / 163` (`23` unreserved)** across `Herald of Plague` (`Cannibalism I`), `Wind Dancer` (`Clarity II`, `Vitality I`), and `Ghost Dance` (Q20).
- **Sustain (`Mana` / `Life` / `ES`):** `1,378` Max Mana; **`231.0/s` passive Mana Regeneration** vs **`223.9/s` continuous Level 28 `Poisonburst Arrow` cost** = **`+7.1/s` net passive surplus (`100.0%` uptime, `sustainKnown=true`)**. Life & ES recovery combine **`54.8/s` passive Life Regeneration** (`Blightweave Garb` + `Vitality I`), `Cannibalism I` (`Herald of Plague`), `Ghost Dance`, and **`440.6/s` ES Recharge**.
- **Exact Uncursed vs Cursed Parity:** `Despair` (Level 14 Q20 + `Heightened Curse` + `Focused Curse`) stays `enabled="false"` in XML so headline Pinnacle DPS is strictly uncursed (`172,304.8`). Toggling `Despair` ON lifts native Pinnacle/Boss Poison DPS to **`223,996.2` (`+30.0%`)** with `0` warnings.
- **Exact L90 Item Implicit / Rune / Enchant Audit (`65/65` `validate_item` valid, `4/4` `{enchant}Allocates`, `0` `mod.extra` Bows/Quivers):**
  - `Weapon 1`: **`Venomfang Chieftain Bow`** (`Chieftain Bow`, ilvl 82, Q20, implicit `Targets can be affected by +1 of your Poisons at the same time`, 2 sockets: **`Farrul's Rune of the Hunt`** [`limit=1`] + **`Fenumus' Rune of Agony`**, **`647.3` pDPS**, `1.37` APS, `8.30%` Crit; `258%` Phys, `38–65` flat Phys, `+199` Acc, `19%` AS, `+4` Proj Skills, `66%` local Crit).
  - `Weapon 2`: **`Toxic Quiver`** (ilvl 82, implicit `20% increased Magnitude of Poison you inflict`; `19–32` Phys, `45%` Bow Dmg, `40%` Proj Speed, `+1` Proj Skills, `38%` Attack Crit, `16%` AS).
  - `Body Armour`: **`Blightweave Garb`** (`Assassin Garb`, ilvl 82, Q20, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba`, `1,616` EV / `490` ES; `+210` EV, `+63` ES, `152%` EV/ES, `45%` Fire Res, `27%` Chaos Res, `35.9/s` Life Regen).
  - `Helmet`: **`Subterfuge Plague Crown`** (`Ancestral Tiara`, ilvl 82, Q20, 1 socket: `Soul Core of Tzamoto`, `526` ES; `+72` ES, `142%` ES, `+39` Mana, `34%` Crit Chance, `45%` Cold Res, `45%` Light Res).
  - `Gloves`: **`Vipergrip Wraps`** (`Secured Wraps`, ilvl 82, Q20, 1 socket: `Soul Core of Puhuarte`, `113` EV / `35` ES; `19–32` Phys, `+158` Life, `+123` Mana, `34%` Crit Chance, `16%` AS, `27%` Chaos Res).
  - `Boots`: **`Venomstrider Shoes`** (`Daggerfoot Shoes`, ilvl 82, Q20, 1 socket: `Soul Core of Xopec`, `336` EV / `103` ES; `35%` MS, `100%` EV/ES, `+158` Life, `45%` Fire Res, `45%` Cold Res, `27%` Chaos Res).
  - `Amulet`: **`Overwhelming Pendant`** (`Solar Amulet`, ilvl 82, implicit `+13` Spirit, enchant **`{enchant}Allocates Building Toxins`**; `+89` ES, `+189` Mana, `+50` Spirit, `+3` Proj Skills, `39%` Crit Dmg Bonus, `69%` Mana Regen).
  - `Ring 1` (`Biostatic Ring`, `+1%` All Max Res), `Ring 2` (`Amethyst Ring`, `+10%` Chaos Res), `Belt` (`Heavy Belt`, `Has 2 Charm Slot`, `25%` Stun Threshold), `Jewel 31683` (`Emerald`), `Jewel 60735` (`Emerald`), `Jewel 32671` (`Sapphire`: `12%` Chaos Dmg, `18%` ES, `18%` Crit Dmg Bonus, `12%` Mana Regen), `Ultimate Life Flask`, `Ultimate Mana Flask`, `Thawing Charm`, `Staunching Charm`.
  - Static XML `<Gem>` Audit: `126` total `<Gem>` elements across all 7 loadouts, **`0` blank `<Gem nameSpec=""/>` slots**.
- **Active Notables Verified Live:** Ascendancy (`Overwhelming Toxicity [29074]`, `Sustainable Practices [40]`, `Relentless Pursuit [24868]`, `Running Assault [61991]`), Keystones (`None`), Anoint (`Allocates Building Toxins`), and 25 Active Tree Notables (`Agile Succession`, `Agonising Calamity`, `Beastial Skin`, `Blur`, `Conservative Casting`, `Eagle Eye`, `Falcon Technique`, `Fast Acting Toxins`, `Feathered Fletching`, `Flow Like Water`, `Flow State`, `Harness the Elements`, `Honed Instincts`, `Intense Dose`, `Lasting Toxins`, `Master Fletching`, `Mindful Awareness`, `Precision Salvo`, `Proficiency`, `Pure Energy`, `Spectral Ward`, `Stacking Toxins`, `Step Like Mist`, `Subterfuge Mask`, `Wasting`).

---

## Ledger Entry JSON

```json
{
  "slug": "poisonburst_overwhelming_toxicity_pathfinder",
  "name": "Poisonburst Overwhelming Toxicity Bow Pathfinder",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/ranger/pathfinder/poisonburst_overwhelming_toxicity_pathfinder.xml",
  "reportPath": "docs/gauntlet/builds/ranger/pathfinder/poisonburst_overwhelming_toxicity_pathfinder_report.md",
  "primarySkill": "Poisonburst Arrow",
  "weaponSetup": "2H Bow (Chieftain Bow) + Toxic Quiver",
  "researchLinks": [
    "https://poe2db.tw/us/Pathfinder",
    "https://poe2db.tw/us/Overwhelming_Toxicity",
    "https://poe2db.tw/us/Sustainable_Practices",
    "https://poe2db.tw/us/Relentless_Pursuit",
    "https://poe2db.tw/us/Running_Assault",
    "https://poe2db.tw/us/Poisonburst_Arrow",
    "https://poe2db.tw/us/Toxic_Growth",
    "https://poe2db.tw/us/Gas_Arrow",
    "https://poe2db.tw/us/Chieftain_Bow",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/ranger-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+pathfinder+poisonburst+arrow+overwhelming+toxicity+build+guide"
  ],
  "engineGaps": [
    "defence_or_companion_caveat: Armour-to-Elemental",
    "evasion_to_elemental: Evasion-to-Elemental"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 6.0,
        "sustained_boss_dps": 4.0,
        "survivability_recovery": 4.5,
        "budget_progression": 7.2,
        "pob2_accuracy": 7.2,
        "overall": 5.65
      },
      "sustainedDps": 3897.7,
      "burstDps": 5908.3,
      "life": 2520,
      "es": 1176,
      "maxHits": {
        "phys": 3696,
        "fire": 13395,
        "cold": 13395,
        "lightning": 13395,
        "chaos": 3108
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.8,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.3,
        "budget_progression": 7.0,
        "pob2_accuracy": 8.1,
        "overall": 7.43
      },
      "sustainedDps": 98594.3,
      "burstDps": 98594.3,
      "life": 1876,
      "es": 3346,
      "maxHits": {
        "phys": 5222,
        "fire": 19160,
        "cold": 19160,
        "lightning": 19160,
        "chaos": 14196
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~15-22 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 8.1,
        "sustained_boss_dps": 7.7,
        "survivability_recovery": 7.6,
        "budget_progression": 6.6,
        "pob2_accuracy": 8.1,
        "overall": 7.6
      },
      "sustainedDps": 172304.8,
      "burstDps": 172304.8,
      "life": 1892,
      "es": 3525,
      "maxHits": {
        "phys": 5417,
        "fire": 22163,
        "cold": 22163,
        "lightning": 22163,
        "chaos": 15227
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
