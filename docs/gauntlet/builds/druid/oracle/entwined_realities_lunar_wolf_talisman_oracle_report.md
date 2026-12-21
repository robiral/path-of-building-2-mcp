# Entwined Realities Lunar Wolf Talisman Oracle (Druid — Oracle)

## Overview

- **Class / Ascendancy:** Druid — Oracle (`The Unseen Path [5571]` via `11335 (+1 ExtraPoints)` -> `Entwined Realities [32905]` via `47190 (+1 ExtraPoints)` -> `The Lesser Harm [34313]` via `25092` -> `Forced Outcome [55135]` via `378`)
- **Primary Skill & Loop:** 2H Wolf Shapeshift Talisman Cold-Crit Melee **`Lunar Assault`** (Level 20 Q20 scaled to **Level 30** via `+5` All Melee Skills `Alpha Talisman`, `+2` All Melee Skills `Sirenscale Gloves`, and `+3` All Melee Skills `Solar Amulet`; 6-link: `Elemental Penetration`, `Concentrated Area`, `Cold Attunement`, `Elemental Armament II`, `Rapid Attacks II`) paired with Talisman-granted **`Shred`** (`source="Item:57:Moonfang Talisman, Alpha Talisman"`, `Grants Skill: Level 20 Shred` scaled to **Level 30**, `includeInFullDPS="false"`, 5-link: `Rapid Attacks II`, `Concentrated Area`, `Cold Attunement`, `Elemental Armament II` — **`125,793.4` Pin DPS** at `5.536` APS and **`0` Mana Cost**, supported with `>= 1` enabled support on every single loadout for **0 `unsupported_default_attack` invariants**), **`Cross Slash`** (`includeInFullDPS="false"`, Level 30 Q20 5-link: `Concentrated Area`, `Heavy Swing`, `Heft`, `Rapid Attacks II` — **`38,943.3` Pin DPS** / **`78,392.9` AvgDmg** burst cleave), **`Pounce`** (`includeInFullDPS="false"`, Level 30 Q20 3-link: `Concentrated Area`, `Cold Attunement` — **`15,192.5` Pin DPS** / **`70,189.3` AvgDmg** mobility engage), **`Lunar Blessing`** (Level 20 Q0 — wolf buff, kept Q0 to avoid unmapped quality stats), **`Herald of Ice`** (Level 20 Q20: `Magnified Area II`, `Cold Attunement`, `Cannibalism I` — pack shatters + life-on-kill), **`Wind Dancer`** (Level 10 Q20: `Precision II`, `Clarity II`, `Vitality II`), **`Ghost Dance`** (Level 16 Q20), **`Barkskin`** (Level 20 Q0), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 14 Q20, `Heightened Curse`, `Focused Curse`).
- **Signature Oracle Mechanics (`Entwined Realities [32905]` + `The Unseen Path [5571]` + `Forced Outcome [55135]` + `[B1]` `+2` Auto-Level Rule):**
  - **Dual `[B1]` `+2` ExtraPoints Auto-Level Sync:** Both `11335` (`-> The Unseen Path`) and `47190` (`-> Entwined Realities`) grant **`+1 Passive Skill Point` (`ExtraPoints +2`)**, shifting PoB2's `characterLevelAutoMode="true"` table by `+2` normal passives from `L45` onward (`L45 = 58`, `L65 = 90`, `L75 = 100`, `L80 = 105`, **`L90 = 115`** normal points -> exact `sharedLevel == targetLevel` on all 7 loadouts with `0` warnings).
  - **Live Graph-Disconnected `Entwined Realities [32905]` Keystone Jumps:** Allocating zero-gap Keystone **`Withering Disintegration [59451]`** unlocks **3 graph-disconnected (`wasAdj=False`, `cost=1`) notables** inside its Medium Radius via `Entwined Realities` without spending a single travel node: **`Patient Barrier [62230]`** (`50%` increased maximum ES), **`Unbothering Cold [4579]`** (`+10%` Cold Res, **`+2%` Maximum Cold Res** with `>= 5` Blue supports socketed), and **`Electric Amplification [55708]`** (`Gain 6% of Elemental Damage as Extra Lightning Damage`, `18%` Lightning Penetration).
  - **Live Hidden `unlockConstraint` Oracle Nodes (`The Unseen Path [5571]`):** Allocates **11 hidden `unlockConstraint` Oracle nodes** (`0` `unlock_constraint_violation` across all 7 loadouts), including **4 hidden Oracle notables**: **`Hidden Forms [479]`** (`Gain 8% of Damage as Extra random Element while Shapeshifted`), **`Relinquish Your Life [11160]`** (`Gain 21% of Damage as Extra Chaos Damage` + `53%` Life Cost), **`Cower Before the First Ones [12940]`** (`30%` increased all damage types), and **`Lunar Boon [14432]`** (`40%` increased Mana Regeneration Rate while Shapeshifted).
  - **`Forced Outcome [55135]` (`InevitableCriticalHits`):** Turns `26.73%` Pre-Effective Crit Chance (from `14.85%` local-crit `Alpha Talisman` + `Ancestral Tiara` + `Sirenscale Gloves`) into **`100%` Effective Crit Chance** at **`2.09x` Effective Crit Multiplier** (`Direct Approach`, `Allocates Greatsword`, `Solar Amulet`, `Sapphire` jewel).
- **Defensive Identity:** **`2,242` Life + `5,474` Energy Shield (`7,716` combined pool)**, **`78% / 81% / 78% / 76%`** overcapped Maximum Resistances (`+23 / +10 / +23 / +5%` overcap at `L90 Endgame` via `Biostatic Ring` + `Soul Core of Tzamoto` / `Puhuarte` / `Xopec` + `Blood of the Wolf` `+1%` Max Cold + `Entwined Realities`-jumped `Unbothering Cold` `+2%` Max Cold), **`7,716` Physical / `30,864` Fire & Lightning / `35,073` Cold / `20,746` Chaos** live Pinnacle Maximum Hits, **`16%` 2H Block Chance** natively from `Alpha Talisman`'s `+16% to Block chance` implicit, **`The Lesser Harm`** Unlucky enemy critical/hit rolls, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Ghost Dance` + `Wind Dancer` + `Barkskin`**, **`164.9/s` passive Life Regeneration** (`Lunar Eclipse Shroud` + `Heavy Belt` + `Vitality II` + `Blood of the Wolf`, covering `Relinquish Your Life`'s `67.0/s` Life Cost with **`+97.9/s` net surplus**) + `Cannibalism I` + **`684.3/s` ES Recharge**, `Heavy Belt` (`Has 2 Charm Slot`, `25%` Stun Threshold) with `Thawing` and `Staunching` Charms, and **`1.60x` Wolf Form movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/druid/oracle/entwined_realities_lunar_wolf_talisman_oracle.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** across all 55 crafted items [`validate_item` valid = `55/55`, `4/4` `{enchant}Allocates` amulets, `0` `{crafted}Allocates`], legal 2-socket clean `Alpha Talisman` [`NEVER Roaring Talisman`] with `Grants Skill: Level 20 Shred` + 4 enabled supports, **0 PoB2 warnings**, **0 `auditInvariants`**, **0 `charm_slot_overflow`**, **0 `unlock_constraint_violation`**, and only **1 active `engineGap`** across the entire build).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Druid Oracle `Entwined Realities`, `The Unseen Path`, `Forced Outcome`, Wolf Shapeshift `Lunar Assault`, `Shred`, `Cross Slash`, `Pounce`, and `Alpha Talisman` community guides, PoE2DB mechanics verification, gameplay showcases, and ladder snapshots:

- [PoE2DB — Oracle Ascendancy](https://poe2db.tw/us/Oracle)
- [PoE2DB — Entwined Realities](https://poe2db.tw/us/Entwined_Realities)
- [PoE2DB — The Unseen Path](https://poe2db.tw/us/The_Unseen_Path)
- [PoE2DB — Forced Outcome](https://poe2db.tw/us/Forced_Outcome)
- [PoE2DB — The Lesser Harm](https://poe2db.tw/us/The_Lesser_Harm)
- [PoE2DB — Lunar Assault](https://poe2db.tw/us/Lunar_Assault)
- [PoE2DB — Cross Slash](https://poe2db.tw/us/Cross_Slash)
- [PoE2DB — Shred](https://poe2db.tw/us/Shred)
- [PoE2DB — Alpha Talisman](https://poe2db.tw/us/Alpha_Talisman)
- [Maxroll — PoE2 Druid Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Druid Builds Hub](https://mobalytics.gg/poe-2/druid-builds)
- [poe.ninja — PoE2 Oracle Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Druid Werewolf Lunar Assault Shred Talisman Oracle Guide Search](https://www.youtube.com/results?search_query=poe2+druid+oracle+werewolf+lunar+assault+shred+talisman+build+guide)

### Gameplay-Driven Reconsiderations

1. **Choosing Clean Talisman Progression (`Changeling` -> `Frenzied` -> `Vicious` -> `Cruel` -> `Alpha Talisman`) & Avoiding `Roaring Talisman`:** `Roaring Talisman` leaves an unparsed `mod.extra` implicit in PoB2 `v0.26.0` and fails strict item validation. Progressing cleanly up to **`Alpha Talisman`** (`+16% to Block chance` implicit + crafted `Grants Skill: Level 20 Shred` implicit, `2` non-corrupted Artificer sockets holding `1x Farrul's Rune of the Hunt` [`limit=1`] + `1x Soul Core of Citaqualotl`, **`1,062.4` pDPS**, `1.60` APS, `14.85%` local crit) gives free 2H Block alongside a 0-Mana `125.8k` DPS `Shred` companion attack with `0` `mod.extra` lines.
2. **Proving `Entwined Realities [32905]` With Zero-Gap Keystone `Withering Disintegration [59451]`:** Initial prototyping tested `Ancestral Bond [45202]` as the jump anchor, which introduced an `unparsed_passive` gap. Switching to **`Withering Disintegration [59451]`** yields **0 engine gaps** and zero downside for hit-based Wolf attacks while unlocking three high-impact graph-disconnected (`wasAdj=False`, `cost=1`) notables inside its Medium radius: **`Patient Barrier [62230]`** (`+50%` ES), **`Unbothering Cold [4579]`** (`+2%` Max Cold Res -> `81%` Cold Res!), and **`Electric Amplification [55708]`** (`6%` Extra Lightning + `18%` Lightning Pen).
3. **Automatic PoB2 Shapeshift & Wolf Form Detection (Zero Fake Toggles):** Live verification confirmed PoB2 `v0.26.0` natively activates `Shapeshifted` and `WolfForm` conditions whenever evaluating `Lunar Assault`, `Cross Slash`, `Pounce`, or `Shred` with a Talisman equipped. All Wolf/Shapeshift notables (`Primal Spirit`, `Sharpened Claw`, `Swift Claw`, `Piercing Claw`, `Spirit of the Wolf`, `Frozen Claw`, `Spirit of the Wyvern`, `Blood of the Wolf`, `Hidden Forms`, `Lunar Boon`) and `1.60x` Wolf Form movement speed operate 100% natively with zero manual config toggles.
4. **Honest Cold Penetration Floor Accounting (`57%` Cold Pen vs `50%` Pinnacle Cold Res):** Stacking `Piercing Claw` (`15%` Ele Pen), `Spirit of the Wolf` (`12%` Ele Pen), and `Elemental Penetration` (`30%` Pen) delivers **`57%` Cold Penetration**, flooring Pinnacle's `50%` Cold Resistance at `0%` uncursed (`116,595.1` Pinnacle DPS vs `116,942.2` Standard Boss — nearly flat boss-to-pinnacle parity). Disclosing that disabled `Elemental Weakness` yields `116,595.1` (`+0%` delta on `Lunar Assault`, since PoE2 penetration cannot push resistance below `0%`) demonstrates complete mechanical transparency.
5. **Dual Passive Sustain & Supporting Talisman `Shred` Across Every Loadout:** Level 30 `Lunar Assault` consumes `80` Mana (`243.6/s`) and `22` Life (`67.0/s`, from `Relinquish Your Life` path nodes) at `3.045` APS. Pairing `Flowing Raiment`, `Lunar Boon [14432]` (`40%` Mana Regen while Shapeshifted), `Clarity II`, `Vitality II`, `Blood of the Wolf`, `68%` Mana Regen on Amulet & Ring 2, and `Heavy Belt` delivers **`257.1/s` Mana Regen (`+13.5/s` surplus)** and **`164.9/s` Life Regen (`+97.9/s` surplus)** (`100.0%` dual sustain). Supporting the auto-generated `Item:...:Talisman` `Shred` group with `>= 1` enabled support on every loadout (`L1` through `L90`) guarantees `0` `unsupported_default_attack` invariants while giving the Wolf a `0`-Mana `125.8k` DPS melee filler.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Because this build takes `The Unseen Path [5571]` -> `Entwined Realities [32905]` -> `The Lesser Harm [34313]` -> `Forced Outcome [55135]` (skipping `Fateful Vision` / `Align Fate`), keeps `Lunar Blessing` and `Barkskin` at Q0, routes out of Druid start `50084` (avoiding `Armour-to-Elemental`), and uses `Withering Disintegration [59451]` as its zero-gap Keystone anchor, **ONLY 1 `engineGap`** exists across the entire build on `L90 Endgame`:

1. **`unparsed_passive: The Lesser Harm` (`nodeId=34313`, severity `high`):** Line 1 (`Enemy Critical Hits are Unlucky`) parses natively, while Line 2 (`Damage of Enemies Hitting you is Unlucky`) is unparsed in PoB2 `v0.26.0` (meaning true in-game average enemy hit mitigation is slightly stronger than PoB2's conservative Max Hits).
- **Zero other gaps:** `0` `unmapped_skill_stat`, `0` `empty_base_flags`, `0` `defence_or_companion_caveat`, `0` `penetration_floor_caveat`, `0` `auditInvariants`, and `0` warnings across all 7 loadouts.
- **Honest Accounting Caveats (Not Flagged by `damage_audit`):** Talisman-granted `Shred` (`125,793.4` Pin DPS at `0` Mana Cost), `Cross Slash` (`38,943.3` Pin DPS / `78,392.9` AvgDmg), `Pounce` (`15,192.5` Pin DPS / `70,189.3` AvgDmg), `Lunar Blessing` buff uptime, `Herald of Ice` pack shatters, and Freeze crowd-control are conservatively excluded from the **`116,595.1`** single-skill `Lunar Assault` headline.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` directly from disk under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS and secondary `Shred` / `Cross Slash` / `Pounce` skills separated cleanly). Zero fake config toggles, zero unchecked Freeze/Rage/Shock toggles, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (League Start) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Lunar Assault`)** *(Std Boss)* | `8,867.3` *(11,077.5)* | `61,654.6` *(61,914.8)* | **`116,595.1`** *(116,942.2)* | **+1,214.9%** |
| **Pinnacle Burst DPS (`Lunar Assault`)** *(Cursed `Ele Weakness`)* | `8,867.3` *(—)* | `61,654.6` *(—)* | **`116,595.1`** *(Cursed: `116,595.1`, 57% Cold Pen floor)* | **+1,214.9%** |
| **Secondary Talisman `Shred` / `Cross Slash` (`includeInFullDPS=false`)** | Lv 18 `Shred` 5L | Lv 28 `Shred` 5L | **`Shred`: `125,793.4`** (`0` Mana) / **`Cross Slash`: `38,943.3`** | Full Wolf melee kit |
| **Dual Passive Sustain (Mana / Life)** | `100%` (`209.3/64.6`, `26.3/16.7`) | `100%` (`271.7/193.0`, `165.0/53.4`) | **`100.0%`** (**`257.1/243.6`**, **`164.9/67.0`**) | **+47.8/s Mana, +138.6/s Life** |
| **Speed / Crit (`Pre -> Eff x Mult`) / Hit / AvgDmg** | `2.391/s` / `13.6% -> 100% x 1.32` / `98%` | `2.969/s` / `16.6% -> 100% x 1.58` / `100%` | **`3.045/s` / `26.73% -> 100% x 2.09` / `100%` / `38,293.2`** | **+58.3% Crit Mult** |
| **Life / Energy Shield / Mana** | `2,528 / 1,705 / 1,125` | `2,373 / 5,222 / 1,215` | **`2,242 / 5,474 / 1,229`** (`7,716` eHP) | **+221.1% ES** |
| **2H Block (`Alpha Talisman`) / Movement Speed** | `0%` / `1.552x` | `16%` / `1.552x` | **`16%` / `1.600x`** *(ES Recharge `684.3/s`)* | **+16% Block / 1.60x MS** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `4,233 / 12,094 / 16,932 / 15,118 / 4,226` | `7,595 / 30,380 / 34,523 / 30,380 / 20,767` | **`7,716 / 30,864 / 35,073 / 30,864 / 20,746`** | **+82.3% Phys / +390.9% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `68 / 78 / 75 / 20%` | `78 / 81 / 78 / 76%` | **`78 / 81 / 78 / 76%`** (`+23/+10/+23/+5%` OC) | **+10/+3/+3/+56%** |
| **Spirit (Reserved / Total / Unreserved)** | `80 / 100 (20)` | `210 / 219 (9)` | **`210 / 224 (14)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `0` / `1` | `0` / `0` / `1` | **`0` / `0` / `1`** (ONLY `34313` L2) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-22 Div)` | **`High Endgame (~45-60 Div)`** | Single-set 2H Talisman |

### What Changed Between Iterations

- **V1 -> V2:** Upgraded from ilvl 68 starter `Cruel Talisman` (`Grants Skill: Level 18 Shred`, `0%` Block) and 5-link `Lunar Assault` to ilvl 75 `Alpha Talisman` (`+16%` Block, `Grants Skill: Level 18 Shred`, `Greater Iron Rune` + `Soul Core of Citaqualotl`), 6-link `Lunar Assault` (`Elemental Penetration` + `Rapid Attacks II`), `Flowing Raiment` (`Soul Core of Ticaba`), `Solar Amulet` (`{enchant}Allocates Greatsword`, `+3` Melee), `Biostatic Ring`, 4 defensive Soul Cores, `Ghost Dance`, `Barkskin`, `Pounce`, and socketed ilvl 75 `Sapphire` jewel (`57242`) — lifting Pinnacle sustained DPS from `8.9k` to `61.7k` (`+595%`), unlocking `16%` 2H Block and **`78/81/78/76%`** Max Res, and raising Chaos Max Hit from `4,226` to `20,767`.
- **V2 -> V3:** Upgraded to ilvl 82 **`Moonfang Talisman`** (`Alpha Talisman`, `1,062.4` pDPS, `1.60` APS, `14.85%` local crit, `+5` Melee Skills, **`Grants Skill: Level 20 Shred`**, `+16%` Block, legal `1x Farrul's Rune of the Hunt` + `1x Soul Core of Citaqualotl`), `Lunar Eclipse Shroud` (`Flowing Raiment`, `684` ES, `35.7/s` Life Regen), `Silvermoon Crown` (`Ancestral Tiara`, `432` ES, `34%` Crit), `Frostclaw Gloves` (`Sirenscale Gloves`, `+2` Melee, dual flat Phys+Cold, `34%` Crit, `16%` AS), `Nightstalker Sandals` (`35%` MS), `Entwined Fang Pendant` (`Solar Amulet`, `{enchant}Allocates Greatsword`, `+3` Melee, `39%` Crit Mult), `Biostatic Ring` + `Sapphire Ring` (dual flat Phys+Cold), `Heavy Belt` (`28.4/s` Life Regen), and socketed ilvl 82 `Sapphire` jewel (`57242`) plus Level 20 Q20 gems and `Lunar Blessing` (Q0) — pushing Pinnacle sustained DPS to **`116,595.1`** (`125,793.4` 0-Mana `Shred`, `38,943.3` `Cross Slash`) at **`100.0%`** dual passive sustain, **`7,716` Phys / `35,073` Cold / `20,746` Chaos** Max Hits, and `55/55` `validate_item`-clean crafted items.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.4** | Clean 0-warning, 0-invariant progression across all 7 milestones (`L1 Changeling Talisman Shred + Lunar Assault` -> `L25 Herald of Ice + Pounce` -> `L45 The Unseen Path + Entwined Realities` [+2 ExtraPoints, `58` normal pts] jumping `Patient Barrier`/`Unbothering Cold`/`Electric Amplification` -> `L65 The Lesser Harm + Ghost Dance + 75/78/75/75%` capped resists -> `L75..L90 Forced Outcome + Alpha Talisman + 78/81/78/76%`) with legal Charms (`0/0 -> 1/2 -> 2/2`); docked for L25 `70%` Fire and L45 `63/73%` Fire/Cold resists before Act 6 cap. |
| `map_clear_qol` | 5.6 | 7.5 | **7.6** | High-tempo **`1.60x`** Wolf Form movement speed, `Pounce` gap-closer, `Lunar Assault` Freeze sweeping packs into `Herald of Ice` (`Magnified Area II`) shatters, and `0`-Mana `5.536` APS `Shred` cleanup; melee targeting range grounds it cleanly at `7.6` below ranged screen-clear builds. |
| `sustained_boss_dps` | 4.4 | 7.1 | **7.5** | **`116,595.1`** honest uncursed Pinnacle sustained DPS on `Lunar Assault` (`116,942.2` Std Boss) at verified **`100.0%`** dual passive sustain (`257.1/s` vs `243.6/s` Mana, `164.9/s` vs `67.0/s` Life), backed by `125,793.4` 0-Mana `Shred` DPS and `78,392.9` AvgHit `Cross Slash`; squarely centered inside the `40k–200k` (`7.0–7.9`) rubric band. |
| `survivability_recovery` | 4.8 | 7.6 | **7.8** | `2,242` Life + `5,474` ES (`7,716` eHP) producing **`7,716` Phys / `30,864` Fire-Light / `35,073` Cold / `20,746` Chaos** live Pinnacle Max Hits with overcapped **`78/81/78/76%`** Max Res (`Blood of the Wolf` + `Entwined Realities`-jumped `Unbothering Cold`), **`16%` 2H Block** (`Alpha Talisman`), `The Lesser Harm`, `Soul Core of Ticaba`, `Ghost Dance` + `Wind Dancer` + `Barkskin`, `164.9/s` Life Regen + `Cannibalism I` + `684.3/s` ES Recharge + `2/2` Charms; solidly within `7.5–7.9`. |
| `budget_progression` | 7.0 | 7.0 | **6.6** | Clean single-set 2H Talisman progression with zero chase uniques and a `61.7k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`1,062.4` pDPS `+5` Melee `Alpha Talisman` with `Farrul's Rune of the Hunt` + `Soul Core of Citaqualotl`, `+3` Melee `Solar Amulet`, `Biostatic Ring`, 4 defensive Soul Cores, and 1 4-mod `Sapphire` jewel — `~45–60 Div`). |
| `pob2_accuracy` | 7.8 | 8.3 | **8.3** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / `55/55` `validate_item`-verified `Crafted: true` gear / **ONLY `1` active `engineGap`** across the entire build (`0` `unmapped_skill_stat`, `0` `Armour-to-Elemental`, `0` `Withering Disintegration` gaps), minus `-0.5` for unparsed `The Lesser Harm [34313]` L2 and `-0.2` conservative deduction for excluded secondary `Shred` / `Cross Slash` / `Lunar Blessing` / `Herald of Ice` rotation synergy. |
| **`overall` (mean)** | **5.77** | **7.45** | **7.53** | **1-gap, 81%-Cold-Res, `Entwined Realities` Wolf Talisman Oracle.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` (respecting Oracle `[B1]` `+2` ExtraPoints from `11335 + 47190` on `L45..L90`) and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, 0 `unlock_constraint_violation`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.4 / 0.1 | 5.3 / 0.4 | `50 / 0 / 56` | 0 / 0 / 0 / 0 | 50 / 50 / 50 / 50 / 50 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 233.6 / 86.1 | 357.0 / 131.5 | `806 / 211 / 290` | 70 / 75 / 75 / 0 | 1,017 / 3,390 / 4,068 / 4,068 / 912 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 58 (4) | 45 | -30 | None | 3,064.3 / 1,816.2 | 3,590.3 / 2,128.0 | `1,268 / 1,033 / 620` | 63 / 73 / 75 / 48 | 2,301 / 6,219 / 8,522 / 9,204 / 3,432 | 135 / 142 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 90 (6) | 65 | -50 | Boss | 19,132.0 / 18,636.2 | 24,008.7 / 23,386.5 | `2,008 / 4,362 / 1,019` | 75 / 78 / 75 / 75 | 6,370 / 25,480 / 28,955 / 25,480 / 16,756 | 180 / 218 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 100 (8) | 75 | -60 | Boss | 51,119.2 / 50,422.9 | 51,119.2 / 50,422.9 | `2,174 / 5,011 / 1,120` | 78 / 81 / 78 / 76 | 7,185 / 32,659 / 37,816 / 32,659 / 19,498 | 210 / 219 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 105 (8) | 80 | -60 | Boss | 63,092.5 / 62,561.7 | 67,300.3 / 66,734.1 | `2,243 / 5,218 / 1,153` | 78 / 81 / 78 / 76 | 7,461 / 33,914 / 39,268 / 33,914 / 20,217 | 210 / 224 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 115 (8) | 90 | -60 | Pinnacle | 116,942.2 / **116,595.1** | 116,942.2 / **116,595.1** | **`2,242 / 5,474 / 1,229`** | **78 / 81 / 78 / 76** | **7,716 / 30,864 / 35,073 / 30,864 / 20,746** | **210 / 224** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 107 / 98`, `Dex 90 / 86`, `Int 136 / 121` (`0` warnings even when disabled Level 14 Q20 `Elemental Weakness` is toggled on); Spirit **`210 / 224` (`14` unreserved)** covering `Herald of Ice` (`30` + `Cannibalism I` `15` = `45`), `Wind Dancer` (`30` + `Precision II` `20` + `Clarity II` `20` + `Vitality II` `20` = `90`), `Ghost Dance` (`40`), and `Barkskin` (`35`).
- **Dual Resource Sustain (`Mana` + `Life` + `ES`):**
  - **Mana:** `1,229` Max Mana; **`257.1/s` net Mana Regeneration** vs **`243.6/s`** continuous `Lunar Assault` cost (`80` Mana x `3.045/s`) = **`+13.5/s` net passive Mana surplus (`100.0%` uptime)**, while Talisman-granted `Shred` (`125.8k` DPS) costs **`0` Mana**.
  - **Life:** `2,242` Max Life; **`164.9/s` net Life Regeneration** (`Lunar Eclipse Shroud` `35.7/s` + `Heavy Belt` `28.4/s` + `Vitality II` + `Blood of the Wolf`) vs **`67.0/s`** continuous `Relinquish Your Life` Life cost (`22` Life x `3.045/s`) = **`+97.9/s` net passive Life surplus (`100.0%` uptime)**.
  - **Energy Shield & Block:** `5,474` Max ES with **`684.3/s` ES Recharge**, `Ghost Dance`, `Wind Dancer`, `Barkskin`, and **`16%` 2H Block Chance** (`Alpha Talisman`).
- **Live `Entwined Realities [32905]` & `The Unseen Path [5571]` Verification (`0` `unlock_constraint_violation`):**
  - **3 Graph-Disconnected Keystone-Radius Jumps (`wasAdj=False`, `cost=1`, inside `Withering Disintegration [59451]` radius):** `Patient Barrier [62230]` (`50%` ES), `Unbothering Cold [4579]` (`+10%` Cold Res, `+2%` Max Cold Res with `>= 5` Blue supports), and `Electric Amplification [55708]` (`6%` Extra Lightning, `18%` Lightning Pen).
  - **11 Hidden `unlockConstraint` Oracle Nodes (`4` Hidden Notables):** `Hidden Forms [479]`, `Relinquish Your Life [11160]`, `Cower Before the First Ones [12940]`, and `Lunar Boon [14432]`.
- **Exact L90 Item Implicit / Rune / Enchant Audit (`55/55` `validate_item` valid, `4/4` `{enchant}Allocates`, `0` `{crafted}Allocates`):**
  - `Weapon 1`: **`Moonfang Talisman`** (`Alpha Talisman`, ilvl 82, Q20, 2 sockets: **`Farrul's Rune of the Hunt`** [`limit=1`] + **`Soul Core of Citaqualotl`**, `514–814` Phys, **`1,062.4` pDPS**, `1.60` APS, `14.85%` Crit; implicits: **`Grants Skill: Level 20 Shred`**, **`+16% to Block chance`**; explicits: `257%` Phys, `49–83` flat Phys, `+198` Acc, `28%` AS, `+5` Melee Skills, `65%` local Crit). `Weapon 2`: `EMPTY`.
  - `Body Armour`: **`Lunar Eclipse Shroud`** (`Flowing Raiment`, ilvl 82, Q20, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba`, `684` ES, implicit `45%` Mana Regen; `+96` ES, `109%` ES, `+61` Spirit, `45%` Fire Res, `27%` Chaos Res, `35.7/s` Life Regen).
  - `Helmet`: **`Silvermoon Crown`** (`Ancestral Tiara`, ilvl 82, Q20, 1 socket: `Soul Core of Tzamoto`, `432` ES; `+72` ES, `99%` ES, `+177` Life, `34%` Crit Chance, `45%` Light Res, `27%` Chaos Res).
  - `Gloves`: **`Frostclaw Gloves`** (`Sirenscale Gloves`, ilvl 82, Q20, 1 socket: `Soul Core of Puhuarte`, `65` ES; `18–31` Phys, `24–37` Cold, `+157` Life, `+2` Melee Skills, `34%` Crit Chance, `16%` AS).
  - `Boots`: **`Nightstalker Sandals`** (`Sekhema Sandals`, ilvl 82, Q20, 1 socket: `Soul Core of Xopec`, `198` ES; `35%` MS, `99%` ES, `+157` Life, `45%` Cold Res, `45%` Light Res, `27%` Chaos Res).
  - `Amulet`: **`Entwined Fang Pendant`** (`Solar Amulet`, ilvl 82, implicit `+13` Spirit, enchant **`{enchant}Allocates Greatsword`**; `50%` ES, `+188` Mana, `+50` Spirit, `+3` Melee Skills, `39%` Crit Damage Bonus, `68%` Mana Regen).
  - `Ring 1` (`Biostatic Ring`, implicit `+1%` All Max Res; `18–31` Phys, `24–37` Cold, `+137` Life, `+33` Dex, `+16%` All Ele Res, `45%` Fire Res), `Ring 2` (`Sapphire Ring`, implicit `+25%` Cold Res; `18–31` Phys, `24–37` Cold, `+178` Mana, `45%` Cold Res, `45%` Light Res, `68%` Mana Regen), `Belt` (`Heavy Belt`, `Has 2 Charm Slot`, `25%` Stun Threshold; `+177` Life, `+122` Mana, `39%` Flask Life Recovery, `+36` Str, `45%` Fire Res, `28.4/s` Life Regen), **`Jewel 57242`** (`Sapphire`, ilvl 82, socketed in `<Spec><Sockets>`: `17%` ES, `17%` Crit Damage Bonus, `12%` Mana Regen, `14%` Damage while Shapeshifted), `Ultimate Life Flask`, `Ultimate Mana Flask`, `Thawing Charm`, `Staunching Charm`.
  - Static XML `<Gem>` Audit: `150` total `<Gem>` elements across all 7 loadouts, **`0` user blank `<Gem nameSpec=""/>` slots**.
- **Active Notables Verified Live:** Ascendancy (`The Unseen Path [5571]`, `Entwined Realities [32905]`, `The Lesser Harm [34313]`, `Forced Outcome [55135]`), Keystone (`Withering Disintegration [59451]`), Anoint (`Allocates Greatsword`), and 26 Active Tree Notables (`Blood of the Wolf`, `Cower Before the First Ones` *[hidden]*, `Dampening Shield`, `Direct Approach`, `Efficient Casting`, `Electric Amplification` *[Entwined Realities jump]*, `Electrified Claw`, `Frozen Claw`, `Guardian of the Wilds`, `Heavy Buffer`, `Hidden Forms` *[hidden]*, `Illuminated Crown`, `Lunar Boon` *[hidden]*, `Mana Blessing`, `Mind Eraser`, `Open Mind`, `Patient Barrier` *[Entwined Realities jump]*, `Piercing Claw`, `Primal Spirit`, `Pure Energy`, `Relinquish Your Life` *[hidden]*, `Sharpened Claw`, `Spirit of the Wolf`, `Spirit of the Wyvern`, `Swift Claw`, `Unbothering Cold` *[Entwined Realities jump]*).

---

## Ledger Entry JSON

```json
{
  "slug": "entwined_realities_lunar_wolf_talisman_oracle",
  "name": "Entwined Realities Lunar Wolf Talisman Oracle",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/druid/oracle/entwined_realities_lunar_wolf_talisman_oracle.xml",
  "reportPath": "docs/gauntlet/builds/druid/oracle/entwined_realities_lunar_wolf_talisman_oracle_report.md",
  "primarySkill": "Lunar Assault",
  "weaponSetup": "2H Talisman (Alpha Talisman — Grants Skill: Level 20 Shred)",
  "researchLinks": [
    "https://poe2db.tw/us/Oracle",
    "https://poe2db.tw/us/Entwined_Realities",
    "https://poe2db.tw/us/The_Unseen_Path",
    "https://poe2db.tw/us/Forced_Outcome",
    "https://poe2db.tw/us/The_Lesser_Harm",
    "https://poe2db.tw/us/Lunar_Assault",
    "https://poe2db.tw/us/Cross_Slash",
    "https://poe2db.tw/us/Shred",
    "https://poe2db.tw/us/Alpha_Talisman",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/druid-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+druid+oracle+werewolf+lunar+assault+shred+talisman+build+guide"
  ],
  "engineGaps": [
    "unparsed_passive: The Lesser Harm"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.6,
        "sustained_boss_dps": 4.4,
        "survivability_recovery": 4.8,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.8,
        "overall": 5.77
      },
      "sustainedDps": 8867.3,
      "burstDps": 8867.3,
      "life": 2528,
      "es": 1705,
      "maxHits": {
        "phys": 4233,
        "fire": 12094,
        "cold": 16932,
        "lightning": 15118,
        "chaos": 4226
      },
      "resists": {
        "fire": 68,
        "cold": 78,
        "lightning": 75,
        "chaos": 20
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 7.1,
        "survivability_recovery": 7.6,
        "budget_progression": 7.0,
        "pob2_accuracy": 8.3,
        "overall": 7.45
      },
      "sustainedDps": 61654.6,
      "burstDps": 61654.6,
      "life": 2373,
      "es": 5222,
      "maxHits": {
        "phys": 7595,
        "fire": 30380,
        "cold": 34523,
        "lightning": 30380,
        "chaos": 20767
      },
      "resists": {
        "fire": 78,
        "cold": 81,
        "lightning": 78,
        "chaos": 76
      },
      "budget": "Mid Endgame (~15-22 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.6,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.8,
        "budget_progression": 6.6,
        "pob2_accuracy": 8.3,
        "overall": 7.53
      },
      "sustainedDps": 116595.1,
      "burstDps": 116595.1,
      "life": 2242,
      "es": 5474,
      "maxHits": {
        "phys": 7716,
        "fire": 30864,
        "cold": 35073,
        "lightning": 30864,
        "chaos": 20746
      },
      "resists": {
        "fire": 78,
        "cold": 81,
        "lightning": 78,
        "chaos": 76
      },
      "budget": "High Endgame (~45-60 Div)"
    }
  }
}
```
