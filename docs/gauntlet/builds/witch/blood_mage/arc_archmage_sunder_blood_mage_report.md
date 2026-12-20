# Arc Archmage & Sunder the Flesh Crit Blood Mage (Witch — Blood Mage)

## Overview

- **Class / Ascendancy:** Witch — Blood Mage (`Sanguimancy` [free] -> `Sunder the Flesh` -> `Vitality Siphon` -> `Grasping Wounds` -> `Crimson Power`)
- **Primary Skill & Loop:** Pure Lightning 1H Wand + Focus Crit `Arc` (6-link: `Elemental Penetration`, `Lightning Attunement`, `Considered Casting`, `Deliberation`, `Lightning Mastery`) scaled by permanent `Archmage` (`Vitality II`, `Clarity II`), supported by weapon-granted `Galvanic Field` (`Lightning Exposure`, `Rapid Casting I`), `Orb of Storms` (`Overabundance I` — extra single-target Lightning procs and Shock application), `Convalescence` (emergency Energy Shield recharge), `Life Remnants` (free Blood Mage passive orb spawns on crit/kill), and disabled-by-default `Elemental Weakness` (`Heightened Curse` — kept `enabled="false"` in XML so headline Pinnacle DPS stays strictly uncursed).
- **Resource & Sustain Engine (`Sanguimancy` + `Archmage`):** `Sanguimancy` copies `Arc`'s base Mana cost into an equal base Life cost (`391` Life / `234` Mana per cast, or `551.0/s` Life and `329.7/s` Mana at `1.41` casts/s). Rather than relying on Leech or flask recovery to mask self-drain, this build solves **both pools unconditionally via passive regeneration**: **`675.2/s` passive Life Regeneration (`+124.2/s` net surplus)** from `Sanguimantic Rituals`, `Resilient Soul`, `Full Recovery`, `Immortal Infamy`, `Vitality II` (hosted on proven-uptime `Archmage`), `Tecrod's Gaze`, three `Perfect Rebirth Runes`, and flat Life Regeneration rolls across `Vile Robe`, `Ancestral Tiara`, `Sekhema Sandals`, `Solar Amulet`, both rings, and `Heavy Belt`; and **`372.2/s` passive Mana Regeneration (`+42.5/s` net surplus)** from `Open Mind`, `Mana Blessing`, `Efficient Casting`, `Conservative Casting`, `Flow State`, `Insightfulness`, `Clarity II`, `Tasalian Focus`, `Solar Amulet`, rings, and both rare Sapphire jewels. Active combat recovery layers — **`Vitality Siphon` (`20%` of Spell Damage Leeched as Life)** and **`Life Remnants`** life globes on crit/kill — sit transparently on top as bonus combat recovery rather than crutches for sheet sustain.
- **Defensive Identity:** Massive Hybrid Life + Pure-ES Pool (`3,472` Life + `7,434` Energy Shield = **`10,906` combined hit pool**) powered by `Crimson Power` (`100%` of equipped `Vile Robe`'s Item ES added directly to Maximum Life), `Grasping Wounds` (`25%` of Life Loss from Hits prevented and staggered over `4` seconds), `Dampening Shield` (`12%` of max ES added to Stun and Ailment Thresholds), `Heavy Buffer`, `Illuminated Crown`, `Atmohua's Soul Core of Retreat`, `Convalescence`, and overcapped **`75% / 75% / 75% / 75%`** Endgame resistances (`+14 / +15 / +15 / +2%`), delivering **`12,063` Physical / `43,083` Elemental / `33,385` Chaos** live Pinnacle Max Hits.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/witch/blood_mage/arc_archmage_sunder_blood_mage.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare/magic gear & jewels** across all 7 loadouts, **0 PoB2 warnings** and **0 `auditInvariants`** on every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Witch Blood Mage Lightning Spell databases, league-start to endgame guides, and YouTube progression showcases:

- [PoE2DB — Blood Mage Ascendancy](https://poe2db.tw/us/Blood_Mage)
- [PoE2DB — Arc](https://poe2db.tw/us/Arc)
- [PoE2DB — Sunder the Flesh](https://poe2db.tw/us/Sunder_the_Flesh)
- [PoE2DB — Crimson Power](https://poe2db.tw/us/Crimson_Power)
- [Mobalytics — Arc Blood Mage League Starter & Endgame Guide (Peuget2)](https://mobalytics.gg/poe-2/builds/arc-blood-mage-league-starter-peuget2)
- [Mobalytics — 1.0 Blood Mage Forever / Vampire Queen (ImJustAnthony)](https://mobalytics.gg/poe-2/builds/anthonys-vampire-queen)
- [Mobalytics — Bloodmage Spark Guide (Asmodeus)](https://mobalytics.gg/poe-2/builds/bloodmage-spark)
- [Mobalytics — PoE2 Blood Mage Builds Index](https://mobalytics.gg/poe-2/bloodmage-builds)
- [YouTube — PoE 2 Arc Blood Mage League Starter Guide (Peuget2)](https://www.youtube.com/watch?v=8ADpINqt6V4)
- [YouTube — PoE 2 Arc Blood Mage Progression Update (Peuget2)](https://www.youtube.com/watch?v=KEWUcjFikc4)
- [YouTube — Spark Blood Mage vs Arc Stormweaver PoE 2 1.0 Comparison](https://www.youtube.com/watch?v=Xm29VU0bJP4)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Choosing `Arc` Over Single-Projectile `Spark` for Honest Single-Target Clarity:** While `Spark` Blood Mage is popular in tight-corridor mapping (Asmodeus), PoB2 `v0.26.0` evaluates `Spark` at `count=1` (`~26k–35k` uncursed Pinnacle DPS) because wall bounces and projectile shotguns cannot be verified mechanically. `Arc` (Peuget2's 1.0 league-starter & endgame showcase) scales cleanly from Act 2 through Pinnacle bosses with auto-targeting pack chains, `Sunder the Flesh` `15%` base crit, `Allocates Lightning Rod` (Lucky non-crit Lightning damage), and **`77,342.2`** verified uncursed Pinnacle sustained DPS without relying on unverified bounce assumptions.
2. **Solving Dual `Sanguimancy` + `Archmage` Drain Honestly via Proven-Uptime `Archmage` (`Vitality II` + `Clarity II`):** Naive V1 stacked `Blood Transfusion` (`25%` Mana->Life cost conversion), `Sacrificial Blood` (`+15%` Life cost), `Unleash` (`+50%` cost + unmapped seal stat), and socketed `Vitality I` / `Clarity I` on active-cooldown `Convalescence` (excluded by `combat_report`), collapsing to **`2.0%` passive Life uptime (`247.1` sustained vs `12,323.0` burst)**. Removing `Blood Transfusion`, `Sacrificial Blood`, and `Unleash` while moving `Vitality II` + `Clarity II` onto permanent **`Archmage`** (explicitly proven-uptime in `combat_report`) lifts passive recovery to **`675.2/s` Life vs `551.0/s` cost** and **`372.2/s` Mana vs `329.7/s` cost** for verified **`100.0%` continuous uptime**.
3. **Why `Elemental Penetration` Beats `Elemental Weakness` on Uncursed Pinnacle:** Against Pinnacle bosses (`50%` Lightning Resistance), **`27%` tree Lightning Penetration** (`Breath of Lightning` `15%` + `14363` `6%` + `4776` `6%`) plus **`30%` support (`Elemental Penetration`)** reaches **`57%` total Lightning Penetration** (`7%` above Pinnacle's `50%` resistance, flooring effective enemy Lightning Resistance at `0%`) for **`+29.9%` verified marginal leave-one-out DPS** (`59.6k -> 77.3k`, from `59,553.49`). Because PoE2 applies Curses before Penetration and caps Penetration at `0%`, toggling effective L28 `Elemental Weakness` + `Heightened Curse` alone yields the same `77,342.2` DPS (applying `-42%` Elemental Resistance to `8%` effective Pinnacle resistance — or `-34%` to `16%` without `Heightened Curse` — before Penetration floors at `0%`), whereas combining `Elemental Weakness` + `Galvanic Field`'s `Lightning Exposure` pushes live-game enemy resistance negative. Keeping `Elemental Weakness` at `enabled="false"` guarantees 100% honest uncursed baseline parity.
4. **Rejecting `Elemental Focus`, `Inexorable Critical`, and `Ruin`:** Although `Elemental Focus` shows higher unshocked sheet DPS (`+12%` over `Lightning Attunement`), it disables `Arc`'s innate `100% more chance to Shock` and conflicts with `Essence of the Storm` and `Cruel Fate` in live bossing. We likewise rejected ramping `Inexorable Critical` (conditional wait-to-crit padding), chase Lineage supports (`Dialla's Desire`, `Esh's Prowess`), and `Ruin` (Area Spell Damage, dead on non-Area `Arc`), keeping every gem and passive 100% active and honest.
5. **Strict Native PoB2 Crafting Legality (`Crafted: true`):** Every rare/magic item and jewel across all 7 loadouts is crafted via `POBMCP.pools` / `craft_item` with legal `Prefix`/`Suffix` counts (`<= 3P/3S` rare gear, `<= 1P/1S` magic gear, `<= 2P/2S` rare jewels), non-corrupted Artificer socket caps (`1` on 1H `Galvanic Wand`, `Tasalian Focus`, Helmet, Gloves, Boots; `2` on `Vile Robe`; `0` on Jewellery/Jewels/Flasks/Charms), legal `Quality: 0..20` gear, `Quality: 0` Charms, valid Runes/Soul Cores (`Perfect Storm Rune`, `Atmohua's Soul Core of Retreat`, `Perfect Iron Rune`, `Tecrod's Gaze`, `Perfect Rebirth Rune` — explicitly avoiding `Hedgewitch Assandra's Rune of Wisdom` and `Dark Staff` which emit `mod.extra`), legal `{enchant}Allocates Lightning Rod`, and `0` non-charm `mod.extra` lines.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All five allocated Blood Mage ascendancy notables (`Sanguimancy`, `Sunder the Flesh`, `Vitality Siphon`, `Grasping Wounds`, `Crimson Power`), all 26 passive-tree notables, and all 6 `Arc` links parse 100% cleanly (`0` `unparsed_passive`, `0` `empty_base_flags`), leaving **only 1 `engineGap`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Life Remnants` (`Tree:8415`) | Three orb-spawn stats (`life_remnants_chance_to_spawn_orb_on_killing_enemy_%`, `life_remnants_spawn_remnant_on_hit_vs_enemy_every_X_ms`, `base_remnant_duration_ms`) are unmapped in PoB2 `v0.26.0`. Live-game Life Remnant pickups (including Life overflow above maximum Life) represent genuine bonus combat survivability on top of modeled passive Life Regeneration and `Vitality Siphon` Leech. |

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS in parentheses). Zero fake config toggles, zero unchecked charges, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `247.1` *(247.1)* | `56,382.3` *(56,382.3)* | **`77,342.2`** *(77,342.2)* | **+31,200%** |
| **Pinnacle Burst DPS** *(Std Boss)* | `12,323.0` *(12,323.0)* | `56,382.3` *(56,382.3)* | **`77,342.2`** *(77,342.2)* | **+528%** |
| **Sustained Uptime (Passive)** | `2.0%` (`Life` starved; `30.4%` Mana) | `100.0%` (`Life +98.4/s`, `Mana +39.8/s`) | **`100.0%`** (`Life +124.2/s`, `Mana +42.5/s`) | **+98.0 pp** |
| **Life / ES / Mana** | `2,795 / 2,894 / 1,000` | `3,258 / 6,810 / 1,527` | **`3,472 / 7,434 / 1,528`** | **+677 Life / +4,540 ES** |
| **Crit Chance / Crit Mult / Casts/s** | `24.3% / 3.35x / 1.76` | `44.1% / 4.78x / 1.37` | **`46.4% / 4.87x / 1.41`** | **+22.1 pp Crit / +1.52x Mult** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `6,621 / 12,260 / 12,260 / 10,678 / 7,186` | `11,154 / 39,836 / 39,836 / 39,836 / 30,996` | **`12,063 / 43,083 / 43,083 / 43,083 / 33,385`** | **+82% Phys / +251–365% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `49 / 49 / 41 / 28%` | `75 / 75 / 75 / 75%` | **`75 / 75 / 75 / 75%`** (`+14/+15/+15/+2%`) | **+26/+26/+34/+47%** |
| **Spirit (Reserved / Total / Unreserved)** | `160 / 210 (50)` | `175 / 217 (42)` | **`175 / 223 (48)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `2` | `0` / `1` | **`0` / `1`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Wand+Focus |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Unleash` (unmapped + `+50%` cost), `Blood Transfusion`, and `Sacrificial Blood`; rebuilt `Arc` with `Elemental Penetration`, `Lightning Attunement`, `Considered Casting`, `Deliberation`, and `Lightning Mastery`; moved `Vitality II` + `Clarity II` onto permanent `Archmage`; added `Orb of Storms` (`Overabundance I`), `Galvanic Field` (`Lightning Exposure`, `Rapid Casting I`), disabled-by-default `Elemental Weakness` (`Heightened Curse`), `Allocates Lightning Rod`, two 4-mod Sapphire jewels, and `ilvl 76` `Vile Robe` (`Tecrod's Gaze` + `Greater Iron Rune`), jumping from `247.1` sustained (`2.0%` uptime) to `56,382.3` sustained (`100.0%` uptime) with capped `75/75/75/75%` resists.
- **V2 -> V3:** Purged dead `Ruin` (Area Spell Damage) from the passive tree; upgraded all slots to native `Crafted: true` `ilvl 82` endgame bases (`Tempest Siphon` `Galvanic Wand` `+4` Lightning Spell Skills + `Perfect Storm Rune`, `Stormheart Focus` `Tasalian Focus` `+1` Spell Skills + `Atmohua's Soul Core of Retreat`, `Crimson Shroud` `Vile Robe` `Perfect Iron Rune` + `Tecrod's Gaze`, `Sanguine Crown` `Ancestral Tiara`, `Bloodwoven Grips` `Sirenscale Gloves`, `Voltaic Striders` `Sekhema Sandals`, `Heart of the Conduit` `Solar Amulet` `+3` Spell Skills, `Stormblood Band` & `Siphon Loop` rings, `Crimson Coil` `Heavy Belt`, and 2P/2S `Voltaic Sapphire` + `Sanguine Sapphire` jewels), lifting Uncursed Pinnacle sustained DPS to **`77,342.2`**, combined Life+ES to **`10,906`**, and Pinnacle Max Hits to **`12,063` Phys / `43,083` Ele / `33,385` Chaos**.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.0 | **7.3** | Smooth 0-warning, 0-invariant L1 `Spark` -> L25 `Arc` -> L65 `Archmage` ramp with `100%` sustain from Act 6 onward and capped `75/75/75/75%` resists from L75 onward; grounded at `7.3` because Act 4 (`52/52/52/24%`) and Act 6 (`69/75/70/60%`) carry transitional resist gaps prior to maps and Act 4 still relies on Life Flask/Leech alongside `Vitality I`. |
| `map_clear_qol` | 5.0 | 7.3 | **7.6** | Auto-targeting chaining `Arc` paired with `Galvanic Field`, `Orb of Storms`, and `35%` MS boots clears packs reliably with minimal aiming friction, but deliberate `1.41` casts/s cadence (`Considered Casting` + `Deliberation`) and no dedicated mobility skill (`Blink`) keep it below `8.0+` instant screen-clear builds. |
| `sustained_boss_dps` | 2.2 | 7.0 | **7.4** | `77,342.2` honest Uncursed Pinnacle sustained DPS (`77,342.2` Std Boss) at verified `100.0%` unconditional passive Life and Mana sustain (`+124.2/s` Life, `+42.5/s` Mana), backed by unmodeled live Shock (`Arc` + `Essence of the Storm`) and `Orb of Storms` procs; grounded inside the `40k–200k` (`7.0–7.9`) Pinnacle band. |
| `survivability_recovery` | 4.2 | 7.5 | **7.8** | `3,472` Life + `7,434` ES (`10,906` pool via `Crimson Power`), `Grasping Wounds` (`25%` Hit Life Loss over 4s), `12,063` Phys / `43,083` Ele / `33,385` Chaos Pinnacle Max Hits, overcapped `75/75/75/75%` resists, `+124.2/s` net passive Life regen, active `20%` `Vitality Siphon` Spell Life Leech, `Life Remnants`, and `Convalescence`; capped below `8.0` by `0%` Block/Armour/Evasion and ES recharge interruption under multi-hit barrages. |
| `budget_progression` | 6.6 | 7.0 | **6.6** | Single weapon set (`Galvanic Wand` + `Tasalian Focus`) with zero chase uniques or Lineage supports, but V3 relies on `ilvl 82` 6-affix crafted rares (`+4` Wand, `+3` Solar Amulet, T1 ES `Vile Robe`), `Perfect` Runes, `Tecrod's Gaze`, `Atmohua's Soul Core of Retreat`, and two 4-mod Sapphire jewels (`~35–50 Div`). |
| `pob2_accuracy` | 6.4 | 8.4 | **8.5** | `0` warnings and `0` `auditInvariants` across all 7 loadouts, `0` `empty_base_flags`, `0` `unparsed_passive`, 100% legal native `Crafted: true` gear & jewels (`0` non-charm `mod.extra`), verified `100.0%` dual Life+Mana sustain directly in `combat_report`, docked `-0.5` from `9.0` for the single `unmapped_skill_stat` (`Life Remnants`). |
| **`overall` (mean)** | **4.90** | **7.37** | **7.53** | **Mechanically spotless, dual-pool self-sustaining Archmage Crit Arc Blood Mage.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life / ES | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 3.7 | 10.1 | 84 / 95 | 0 / 0 / 0 / 0 | 179 / 179 / 179 / 179 / 132 | 0 / 1 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 169.2 | 169.2 | 675 / 472 | 62 / 39 / 54 / 10 | 1,147 / 3,018 / 1,880 / 2,493 / 1,012 | 0 / 30 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 792.8 | 892.9 | 1,173 / 1,135 | 52 / 52 / 52 / 24 | 2,308 / 4,808 / 4,808 / 4,808 / 2,290 | 60 / 154 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 18,901.0 | 18,901.0 | 2,148 / 3,857 | 69 / 75 / 70 / 60 | 6,721 / 21,681 / 26,884 / 22,403 / 11,981 | 175 / 214 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 41,384.9 | 41,384.9 | 3,213 / 7,064 | 75 / 75 / 75 / 75 | 11,348 / 45,392 / 45,392 / 45,392 / 31,264 | 175 / 218 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 53,786.6 | 53,786.6 | 3,321 / 7,380 | 75 / 75 / 75 / 75 | 11,808 / 47,232 / 47,232 / 47,232 / 32,472 | 175 / 222 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 77,342.2 / **77,342.2** | 77,342.2 / **77,342.2** | **3,472 / 7,434** | **75 / 75 / 75 / 75** | **12,063 / 43,083 / 43,083 / 43,083 / 33,385** | **175 / 223** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 27 / 5`, `Dex 47 / 20`, `Int 186 / 157` (all met cleanly).
- **Dual-Pool Passive Sustain (`Sanguimancy` + `Archmage`):** Life `391` cost (`551.0/s`) vs `675.2/s` passive Life Regeneration (`+124.2/s` net, `100.0%` uptime); Mana `234` cost (`329.7/s`) vs `372.2/s` passive Mana Regeneration (`+42.5/s` net, `100.0%` uptime). Active combat recovery layers (`Vitality Siphon` `20%` Spell Life Leech + `Life Remnants` globes) provide extra sustain on top without inflating passive uptime.
- **Damage & Crit Profile:** `1.41` casts/s, `46.4%` Critical Hit Chance, `4.87x` Critical Multiplier, `54,888.0` AverageDamage per `Arc` (`77,342.2` Uncursed Pinnacle / `77,342.2` Std Boss sustained & burst DPS; Cursed Pinnacle with `Elemental Weakness` alone remains `77,342.2` because **`57%` total Lightning Penetration** — `27%` tree [`Breath of Lightning` `15%` + `14363` `6%` + `4776` `6%`] + `30%` support [`Elemental Penetration`], `7%` above Pinnacle's `50%` resistance — already caps Pinnacle's `50%` resistance at `0%`, while pairing `Elemental Weakness` + `Galvanic Field` `Lightning Exposure` pushes live-game enemy resistance below `0%`).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Sanguimancy`, `Sunder the Flesh`, `Vitality Siphon`, `Grasping Wounds`, `Crimson Power`), Anoint (`Lightning Rod`), 26 Tree Notables (`All Natural`, `Breath of Lightning`, `Conservative Casting`, `Critical Overload`, `Cruel Fate`, `Dampening Shield`, `Direct Approach`, `Efficient Casting`, `Essence of the Storm`, `Flow Like Water`, `Flow State`, `Full Recovery`, `Heartstopping Presence`, `Heavy Buffer`, `Illuminated Crown`, `Immortal Infamy`, `Insightfulness`, `Mana Blessing`, `Melding`, `Open Mind`, `Practiced Signs`, `Pure Energy`, `Relentless Vindicator`, `Resilient Soul`, `Sanguimantic Rituals`, `Spiral into Mania`), and 2 Socketed Rare Jewels (`Voltaic Sapphire` [32671], `Sanguine Sapphire` [57242]).

---

## Ledger Entry JSON

```json
{
  "slug": "arc_archmage_sunder_blood_mage",
  "name": "Arc Archmage & Sunder the Flesh Crit Blood Mage",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/witch/blood_mage/arc_archmage_sunder_blood_mage.xml",
  "reportPath": "docs/gauntlet/builds/witch/blood_mage/arc_archmage_sunder_blood_mage_report.md",
  "primarySkill": "Arc",
  "weaponSetup": "1H Galvanic Wand + Tasalian Focus",
  "researchLinks": [
    "https://poe2db.tw/us/Blood_Mage",
    "https://poe2db.tw/us/Arc",
    "https://poe2db.tw/us/Sunder_the_Flesh",
    "https://poe2db.tw/us/Crimson_Power",
    "https://mobalytics.gg/poe-2/builds/arc-blood-mage-league-starter-peuget2",
    "https://mobalytics.gg/poe-2/builds/anthonys-vampire-queen",
    "https://mobalytics.gg/poe-2/builds/bloodmage-spark",
    "https://mobalytics.gg/poe-2/bloodmage-builds",
    "https://www.youtube.com/watch?v=8ADpINqt6V4",
    "https://www.youtube.com/watch?v=KEWUcjFikc4",
    "https://www.youtube.com/watch?v=Xm29VU0bJP4",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Life Remnants"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.0,
        "sustained_boss_dps": 2.2,
        "survivability_recovery": 4.2,
        "budget_progression": 6.6,
        "pob2_accuracy": 6.4,
        "overall": 4.9
      },
      "sustainedDps": 247.1,
      "burstDps": 12323.0,
      "life": 2795,
      "es": 2894,
      "maxHits": {
        "phys": 6621,
        "fire": 12260,
        "cold": 12260,
        "lightning": 10678,
        "chaos": 7186
      },
      "resists": {
        "fire": 49,
        "cold": 49,
        "lightning": 41,
        "chaos": 28
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.0,
        "map_clear_qol": 7.3,
        "sustained_boss_dps": 7.0,
        "survivability_recovery": 7.5,
        "budget_progression": 7.0,
        "pob2_accuracy": 8.4,
        "overall": 7.37
      },
      "sustainedDps": 56382.3,
      "burstDps": 56382.3,
      "life": 3258,
      "es": 6810,
      "maxHits": {
        "phys": 11154,
        "fire": 39836,
        "cold": 39836,
        "lightning": 39836,
        "chaos": 30996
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
        "map_clear_qol": 7.6,
        "sustained_boss_dps": 7.4,
        "survivability_recovery": 7.8,
        "budget_progression": 6.6,
        "pob2_accuracy": 8.5,
        "overall": 7.53
      },
      "sustainedDps": 77342.2,
      "burstDps": 77342.2,
      "life": 3472,
      "es": 7434,
      "maxHits": {
        "phys": 12063,
        "fire": 43083,
        "cold": 43083,
        "lightning": 43083,
        "chaos": 33385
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
