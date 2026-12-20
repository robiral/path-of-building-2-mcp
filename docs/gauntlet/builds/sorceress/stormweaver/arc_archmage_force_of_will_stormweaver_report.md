# Archmage Arc & Force of Will Mana-ES Stormweaver (Sorceress — Stormweaver)

## Overview

- **Class / Ascendancy:** Sorceress — Stormweaver (`Constant Gale [8867]` -> `Force of Will [39204]` -> `Strike Twice [2857]` -> `Shaper of Storms [39640]`)
- **Primary Skill & Loop:** Pure Lightning 1H Wand + Focus Critical **`Arc`** (Level 20 Q20 scaled to **Level 29** via `+4` Lightning Spell Skills `Galvanic Wand`, `+1` All Spell Skills `Tasalian Focus`, `+3` All Spell Skills `Solar Amulet`, and `+1` `Lightning Mastery`; 6-link: `Lightning Attunement`, `Considered Casting`, `Deliberation`, `Rapid Casting II`, `Lightning Mastery`) amplified by permanent **`Archmage`** (`Clarity II`), paired with **`Orb of Storms`** (`includeInFullDPS="false"`, `Overabundance I`, `Prolonged Duration I` — **`58,236.9`** Pinnacle DPS secondary single-target Lightning proc and Double Shock engine), weapon-granted **`Galvanic Field`** (`Lightning Exposure`, `Rapid Casting I`), **`Convalescence`** (`enableGlobal2="true"`, `Prolonged Duration I` — instant ES Recharge on demand), **`Blink`** (`enableGlobal2="true"` — rapid dodge traversal), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed).
- **Ascendancy & Mana-ES Engine (`Constant Gale` + `Force of Will` Partial-MoM):** Rather than falling into the naive `Eldritch Battery` (`0` ES + doubled Mana costs) + `Mind Over Matter` (`50% less Mana Recovery Rate`) trap, this build preserves a full **`6,486` Energy Shield** pool and stacks **`51%` Partial Damage taken from Mana before Life** (`Force of Will [39204]` `20%` + `Mental Perseverance` `10%` + `Force of Will Raiment` [`Feathered Raiment`] `9%` implicit + `Force Sapphire I [57242]` `6%` + `Force Sapphire II [32671]` `6%`) with **zero** Mana Recovery penalty and **zero** doubled cast costs. Permanent **`Arcane Surge`** from **`Constant Gale [8867]`**, `Clarity II`, `Tasalian Focus` (`68%` Mana Regen), `Arcane Surge Loop` (`Mnemonic Ring`, `5%` Max Mana implicit + `68%` Mana Regen), and Mana notables (`Open Mind`, `Efficient Casting`, `Conservative Casting`, `Insightfulness`, `Raw Mana`, `Arcane Intensity`, `Arcane Nature`, `Touch the Arcane`, `Flow Like Water`) generate **`646.7/s` passive Mana Regeneration** (`0/s` Mana degen) against **`493.3/s` continuous `Arc` Mana expenditure** (`266` Mana/cast at `1.85` casts/s) for **`+153.4/s` net passive Mana surplus (`100.0%` unconditional sustain, zero flasks, `0` `LifeCost`)**.
- **Defensive Identity:** Layered **`6,486` Energy Shield + `1,681` Life + `2,660` Mana** (`51%` Partial-MoM) shell delivering **`9,917` Physical / `35,416` Elemental / `26,694` Chaos** live Pinnacle Maximum Hits, capped **`75% / 75% / 75% / 75%`** resistances from `L65 Act 6` onward (`+10 / +55 / +10 / +43%` overcap at `L90 Endgame`), **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`810.8/s` ES Recharge** (`4.0s` delay) + `Convalescence` instant recharge, **`Dampening Shield`** ES-to-Stun/Ailment threshold, **`Tempest Coil`** (`Heavy Belt`, `Has 3 Charm Slot` & `25% increased Stun Threshold` implicits) with `Thawing`, `Staunching`, and `Amethyst` Charms, and `Blink` (`1.31x` effective movement speed).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/sorceress/stormweaver/arc_archmage_force_of_will_stormweaver.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Sorceress Stormweaver Archmage, `Force of Will`, and Double Shock community guides, PoE2DB mechanics verification, and gameplay showcases:

- [PoE2DB — Stormweaver Ascendancy](https://poe2db.tw/us/Stormweaver)
- [PoE2DB — Constant Gale](https://poe2db.tw/us/Constant_Gale)
- [PoE2DB — Force of Will](https://poe2db.tw/us/Force_of_Will)
- [PoE2DB — Strike Twice](https://poe2db.tw/us/Strike_Twice)
- [PoE2DB — Shaper of Storms](https://poe2db.tw/us/Shaper_of_Storms)
- [PoE2DB — Arc](https://poe2db.tw/us/Arc)
- [PoE2DB — Archmage](https://poe2db.tw/us/Archmage)
- [PoE2DB — Orb of Storms](https://poe2db.tw/us/Orb_of_Storms)
- [Mobalytics — PoE2 Sorceress Builds Hub](https://mobalytics.gg/poe-2/sorceress-builds)
- [Mobalytics — AnimePrincess PoE2 Stormweaver Guides](https://mobalytics.gg/poe-2/profile/animeprincess)
- [YouTube — AnimePrincess PoE2 Stormweaver Showcases](https://www.youtube.com/@animeprincess)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Rejecting the `Eldritch Battery` + `Mind Over Matter` Trap for `51%` Partial-MoM + Pure ES:** Naive V1 took both `Eldritch Battery` (wiping out all ES and doubling spell Mana costs to `556`/cast = `732.9/s`) and `Mind Over Matter` (`50% less Mana Recovery Rate`), collapsing passive sustain to **`64.4%` (`472.2/s` regen vs `732.9/s` cost)** and dropping Physical Max Hit to `5,296`. Dropping both keystones and stacking **`51%` Partial-MoM** (`Force of Will` `20%` + `Mental Perseverance` `10%` + `Feathered Raiment` `9%` + two `6%` Sapphire jewels) on top of **`6,486` ES** preserved full `Constant Gale` Arcane Surge Mana Regen (`646.7/s` vs `493.3/s` cost = **`+153.4/s` surplus, `100.0%` uptime**) while lifting Pinnacle Max Hits to **`9,917` Phys / `35,416` Ele / `26,694` Chaos**.
2. **Purging `Controlled Destruction` & `Elemental Focus` Traps on Stormweaver:** V1 socketed `Controlled Destruction` (zeroing Spell Crit) and `Elemental Focus` (disabling Shock — completely negating `Strike Twice` and `Shaper of Storms`!). Replacing them with `Rapid Casting II`, `Deliberation`, `Considered Casting`, `Lightning Attunement`, and `Lightning Mastery` while investing in Spell Crit (`30.51%` Crit Chance x `4.81x` Crit Multiplier) and anointing **`Allocates Lightning Rod`** (`30%` chance for Lightning Damage with Hits to be Lucky) vaulted Uncursed Pinnacle sustained DPS from `17,568.6` to **`160,642.7`** (`+814%`) while keeping full Double Shock uptime intact.
3. **Choosing `Arc` Over Single-Projectile `Spark` & Pure-Tree `57%` Lightning Penetration:** While `Spark` dominates enclosed corridors, PoB2 `v0.26.0` evaluates `Spark` conservatively at `count=1` because wall bounces cannot be mechanically verified. `Arc` provides auto-chaining pack clear plus crisp single-target clarity backed by `Orb of Storms` (`58,236.9` Pinnacle DPS, `includeInFullDPS="false"`). Routing **`Breath of Lightning`** + **`Electric Amplification`** + wheel travel delivers **`57%` Lightning Penetration** purely from the tree (`7%` above Pinnacle's `50%` Lightning Resistance), eliminating wasted `Elemental Penetration` support slots and avoiding `penetration_floor_caveat`. Toggling disabled-by-default `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) drops Pinnacle enemy Lightning Resistance from `50%` to `8%` (`-42%`) for identical `160,642.7` DPS alone because `57%` Penetration already floors positive resistance at `0%`, while pairing `Elemental Weakness` + `Galvanic Field`'s `Lightning Exposure` pushes live-game enemy resistance below `0%`.
4. **Eliminating Dead Notables (`Ruin`, `Relentless Fallen`) & Optimizing Jewel Socket Routing:** Auditing our initial L90 tree caught `Ruin` (Area Spell Damage — dead on non-Area `Arc`) and `Relentless Fallen`; pruning both and moving Jewel 1 from `[28544]` to `[57242]` unlocked **`Pure Power`** (`+10%` more Maximum Lightning Damage), jumping L90 Pinnacle sustained DPS from `123.8k` to **`160,642.7`** with **zero dead notables** across all 22 active tree notables.
5. **Avoiding Unparsed Stormweaver Traps & Keeping Strict Crafting Legality (`Crafted: true`):** Live PoB2 `v0.26.0` probes verified that `Storm's Recollection [49189]` and `Refracted Infusion [42522]` are unparsed, and `Multiplying Squalls [38578]` grants `StoredUses` rather than active orb limit — confirming `Constant Gale` + `Force of Will` + `Strike Twice` + `Shaper of Storms` as the cleanest Archmage Stormweaver routing (`1` total `engineGap`). Every rare gear piece and Sapphire jewel across all 7 loadouts is natively `Crafted: true` via `POBMCP.pools` / `craft_item`, obeys non-corrupted Artificer socket caps (`2` Body Armour, `1` Wand/Focus/Helmet/Gloves/Boots, `0` Jewellery/Jewels/Flasks/Charms), uses `Quality: 0` Charms matching each belt's exact `CharmLimit` (`0/0` L1 None, `1/1` L25 `Linen Belt`, `2/2` L45 `Double Belt`, `3/3` L65–L90 `Heavy Belt`), and carries **0 non-charm `mod.extra` lines**.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Three of four allocated Stormweaver Ascendancy notables (`Constant Gale`, `Strike Twice`, `Shaper of Storms`), all 22 active passive-tree notables, `Arc`, `Archmage`, `Orb of Storms`, `Galvanic Field`, and all supports parse 100% cleanly (`0` `empty_base_flags`, `0` `unmapped_skill_stat`, `0` `penetration_floor_caveat`, `0` `defence_or_companion_caveat`), leaving **only 1 `engineGap`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unparsed_passive` | `Force of Will` (`39204`) | The `20% of Damage is taken from Mana before Life` line parses cleanly into our verified `51%` Partial-MoM layer, while `20% increased Effect of Arcane Surge on you per ten percent missing Mana` is unparsed in PoB2 `v0.26.0`. Live-game Cast Speed and Mana Regeneration during missing-Mana bursts exceed conservative sheet output. |

*(Note: Double Shock magnitude from `Strike Twice` + `Shaper of Storms` + `Perfect Storm Rune` Bonded Shock Magnitude and secondary `Orb of Storms` hits [`58,236.9` Pinnacle DPS] are conservatively excluded from headline `FullDPS` / `combat_report` for strict honesty.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS and secondary `Orb of Storms` DPS separated cleanly). Zero fake config toggles, zero unchecked Shock/charge checkboxes, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Arc`)** *(Std Boss)* | `17,568.6` *(17,568.6)* | `119,574.0` *(119,574.0)* | **`160,642.7`** *(160,642.7)* | **+814.4%** |
| **Pinnacle Burst DPS (`Arc`)** *(Cursed Pin `Ele Weak`)* | `27,268.6` *(27,268.6)* | `119,574.0` *(119,574.0)* | **`160,642.7`** *(160,642.7 — `57%` Pen floors `50%->8%` at `0%`)* | **+489.1%** |
| **Secondary Skill (`Orb of Storms`)** | Unlinked starter | Linked (`Overabundance I` + `Prolonged Duration I`) | **`58,236.9` Pin DPS** (`21,177.0` AvgDmg, excl. from `FullDPS`) | Dedicated boss proc |
| **Sustained Uptime (Passive Mana)** | `64.4%` (`472.2/s` vs `732.9/s` EB+MoM) | `100.0%` (`830.6/s` vs `425.6/s`, `+405.0/s`) | **`100.0%`** (`646.7/s` vs `493.3/s`, **`+153.4/s` net**, `0/s` degen) | **+35.6 pp** |
| **Cast Speed / Crit / AvgDmg** | `1.32/s` / `0.0%` (`CD` trap) / `20,686.5` | `1.62/s` / `29.97%` x `4.40` / `73,894.1` | **`1.85/s` / `30.51%` x `4.81` / `86,621.0`** | **+40% Speed + Crit** |
| **Life / Energy Shield / Mana** | `1,670 / 0 / 3,626` | `1,672 / 5,852 / 2,590` | **`1,681 / 6,486 / 2,660`** (`51%` Partial-MoM) | **+6,486 ES** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `5,296 / 9,807 / 6,087 / 6,087 / 5,296` | `8,465 / 30,230 / 30,230 / 30,230 / 22,154` | **`9,917 / 35,416 / 35,416 / 35,416 / 26,694`** | **+87% Phys / +261–482% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `49 / 16 / 16 / 0%` | `75 / 75 / 75 / 75%` (`+0/+37/+37/+23%`) | **`75 / 75 / 75 / 75%`** (`+10/+55/+10/+43%` OC) | **+26/+59/+59/+75%** |
| **Spirit (Reserved / Total / Unreserved)** | `100 / 217 (117)` | `199 / 218 (19)` | **`199 / 224 (25)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `2` | `0` / `1` | **`0` / `1`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Wand+Focus |

### What Changed Between Iterations

- **V1 -> V2:** Removed `Eldritch Battery` and `Mind Over Matter` (eliminating `-50%` Mana Recovery and doubled cast costs); purged `Controlled Destruction` and `Elemental Focus`; rebuilt `Arc` 6-link (`Lightning Attunement`, `Considered Casting`, `Deliberation`, `Rapid Casting II`, `Lightning Mastery`); linked `Clarity II` onto `Archmage`, added `Convalescence` (`enableGlobal2="true"`, `Prolonged Duration I`), `Blink` (`enableGlobal2="true"`), and `Orb of Storms` (`Overabundance I`, `Prolonged Duration I`); anointed `Allocates Lightning Rod`; upgraded to ilvl 76 `Flowing Raiment`, `Galvanic Wand`, `Sacred Focus`, `Mnemonic Ring` + `Amethyst Ring`, and two 4-mod Sapphire jewels (`[57242]`, `[32671]`), surging Pinnacle sustained DPS from `17.6k` (`64.4%` uptime) to `119.6k` (`100.0%` uptime) with capped `75/75/75/75%` resistances and `5,852` ES.
- **V2 -> V3:** Purged dead `Ruin` / `Relentless Fallen`, moved Jewel 1 to `[57242]` to fit `Pure Power`, and upgraded all slots to native `Crafted: true` ilvl 82 endgame rares: `Tempest Weaver` (`Galvanic Wand`, `+4` Lightning Spell, `57%` more Spell Damage, `30%` Extra Lightning, T1 Cast Speed/Crit, `Perfect Storm Rune`), `Stormheart Focus` (`Tasalian Focus`, `+1` All Spell, `21%` more Spell Damage, `+163` Mana, `68%` Mana Regen, `Atmohua's Soul Core of Retreat`), `Force of Will Raiment` (`Feathered Raiment`, `9%` MoM implicit, `+61` Spirit, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Stormweaver Crown` (`Ancestral Tiara`, `Soul Core of Zalatl`), `Conduit Grips` (`Sirenscale Gloves`, `Fenumus' Rune of Spinning`), `Tempest Striders` (`Sekhema Sandals`, `Perfect Mind Rune`), `Gale Heartstone` (`Solar Amulet`, `+13` Spirit implicit, `+3` All Spell, `+50` Spirit, `+188` Mana, `Allocates Lightning Rod`), `Arcane Surge Loop` (`Mnemonic Ring`, `5%` Max Mana implicit) + `Stormweaver Signet` (`Amethyst Ring`, `+10%` Chaos Res implicit), `Tempest Coil` (`Heavy Belt`, `Has 3 Charm Slot` & `25%` Stun Threshold implicits), and dual `6%` MoM `Force Sapphire I/II` jewels — reaching **`160,642.7`** Pinnacle sustained DPS, **`6,486` ES + `2,660` Mana**, `51%` Partial-MoM, and **`9,917` Phys / `35,416` Ele / `26,694` Chaos** Pinnacle Max Hits with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.5** | Smooth 0-warning, 0-invariant monotone curve (`L1 Spark` -> `L25 Arc + Orb of Storms + Galvanic Field` -> `L45 Constant Gale + Force of Will` -> `L65 Archmage + Blink + capped 75/75/75/75% res`) with `100%` sustain from L25 onward and legal belt-matched Charms (`0/0 -> 1/1 -> 2/2 -> 3/3`); docked slightly for Act 4's transitional `52%` Lightning / `24%` Chaos resists prior to L65. |
| `map_clear_qol` | 5.2 | 7.6 | **7.9** | Auto-chaining `Arc` at `1.85` casts/sec paired with `Blink` dodge traversal, `1.31x` movement speed, `Galvanic Field`, and `Orb of Storms` clears packs smoothly with low aiming friction; grounded just below `8.0+` instant screen-clear builds due to `Deliberation` + `Considered Casting` cadence and zero Herald chain explosions. |
| `sustained_boss_dps` | 4.5 | 7.5 | **7.8** | `160,642.7` honest Uncursed Pinnacle sustained DPS (`160,642.7` Std Boss) at verified `100.0%` passive Mana sustain (`646.7/s` regen vs `493.3/s` cost, `+153.4/s` surplus), backed by `58,236.9` `Orb of Storms` Pin DPS and unmodeled Double Shock (`Strike Twice` + `Shaper of Storms`); solidly positioned inside the upper half of the `40k–200k` (`7.0–7.9`) Pinnacle band. |
| `survivability_recovery` | 4.0 | 7.4 | **7.6** | `6,486` ES + `1,681` Life + `2,660` Mana with `51%` Partial-MoM (`9,917` Phys / `35,416` Ele / `26,694` Chaos Pinnacle Max Hits), overcapped `75/75/75/75%` resists, `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `Convalescence` instant ES recharge, `Dampening Shield`, 3 ailment Charms, and `Blink`; grounded at `7.6` due to `0%` Block/Evasion, `4.0s` ES recharge delay, and shared Mana damage pressure if ES breaks. |
| `budget_progression` | 6.8 | 7.0 | **6.6** | Single weapon set (`Galvanic Wand` + `Tasalian Focus`) with zero chase uniques or Lineage supports and a strong `119.6k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`+4` Wand, `+1` Spell Focus, `+3` All Spell `Solar Amulet`, `Feathered Raiment`, Perfect Runes, Soul Cores, and two 4-mod MoM `Sapphire` jewels, `~35–50 Div`). |
| `pob2_accuracy` | 6.8 | 8.3 | **8.4** | `0` warnings and `0` `auditInvariants` across all 7 loadouts, `0` `empty_base_flags`, `0` `unmapped_skill_stat`, `0` `penetration_floor_caveat`, 100% legal native `Crafted: true` gear & jewels (`0` non-charm `mod.extra`), docked `-0.5` from `9.0` for `unparsed_passive: Force of Will` missing-Mana Arcane Surge scaling and `-0.1` for conservative unmodeled Double Shock uptime. |
| **`overall` (mean)** | **5.38** | **7.50** | **7.63** | **High-sustain, zero-EB-trap Partial-MoM & Archmage Crit Arc Stormweaver.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.2 / 1.6 | 6.0 / 4.3 | `42 / 0 / 64` | 0 / 0 / 0 / 0 | 42 / 42 / 42 / 42 / 42 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 144.0 / 108.9 | 144.0 / 108.9 | `688 / 367 / 539` | 47 / 53 / 47 / 0 | 1,055 / 1,991 / 2,245 / 1,991 / 872 | 0 / 30 | `1/1` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 968.0 / 768.4 | 968.0 / 768.4 | `892 / 1,175 / 1,373` | 75 / 75 / 52 / 24 | 2,449 / 9,797 / 9,797 / 5,103 / 2,450 | 40 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 21,129.6 / 16,773.0 | 21,129.6 / 16,773.0 | `1,360 / 4,908 / 2,072` | 75 / 75 / 75 / 75 | 6,851 / 27,403 / 27,403 / 27,403 / 17,587 | 204 / 218 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 59,620.8 / 47,327.8 | 59,620.8 / 47,327.8 | `1,486 / 5,570 / 2,331` | 75 / 75 / 75 / 75 | 7,892 / 31,568 / 31,568 / 31,568 / 20,428 | 202 / 218 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 91,723.8 / 72,811.7 | 91,723.8 / 72,811.7 | `1,552 / 6,635 / 2,234` | 75 / 75 / 75 / 75 | 9,802 / 39,209 / 39,209 / 39,209 / 25,939 | 199 / 222 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 160,642.7 / **160,642.7** | 160,642.7 / **160,642.7** | **`1,681 / 6,486 / 2,660`** | **75 / 75 / 75 / 75** | **9,917 / 35,416 / 35,416 / 35,416 / 26,694** | **199 / 224** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 17 / 10`, `Dex 27 / 20`, `Int 306 / 157` (all item & gem requirements met cleanly).
- **Sustain (`Constant Gale` + `Archmage`):** `2,660` Max Mana; **`646.7/s` gross Mana Regeneration** (`646.7/s` `ManaRegenRecovery`, `0/s` Mana degen) vs **`493.3/s` cast cost** (`266` Mana at `1.85` casts/s) = **`+153.4/s` net passive Mana surplus (`100.0%` uptime)**; `LifeCost = 0`, `LifePerSecondCost = 0`, `LifePercentPerSecondCost = 0`, `LifeRegen = 0`.
- **Damage, Penetration & Curse Parity:** Level 29 `Arc` (`1.85` casts/s, `30.51%` Crit Chance, `4.81x` Crit Multiplier, `86,621.0` AverageDamage) deals **`160,642.7`** Uncursed Pinnacle & Standard Boss sustained/burst DPS; secondary **`Orb of Storms`** deals **`58,236.9`** Pinnacle DPS (`21,177.0` AverageDamage, `includeInFullDPS="false"`). Tree Lightning Penetration totals **`57%`** (`0%` from supports), cleanly saturating Pinnacle's `50%` Lightning Resistance (`0%` `penetration_floor_caveat`); toggling `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) reduces Pinnacle enemy Lightning Resistance from `50%` to `8%` (`-42%`), yielding identical `160,642.7` DPS (`58,236.9` `Orb of Storms`) alone because `57%` Penetration already floors positive resistance at `0%`, while pairing `Elemental Weakness` + `Galvanic Field` `Lightning Exposure` drives live-game resistance below `0%`.
- **Exact L90 Implicits & Partial-MoM Audit (`51%`):** `Force of Will [39204]` (`20%`) + `Mental Perseverance` (`10%`) + `Force of Will Raiment` (`Feathered Raiment`, `9%` MoM implicit) + `Force Sapphire I [57242]` (`6%`) + `Force Sapphire II [32671]` (`6%`) = **`51%` Damage taken from Mana before Life**. Other exact L90 rolled implicits: `Tempest Weaver` (`Galvanic Wand`: `Grants Skill: Level 1 Galvanic Field`), `Gale Heartstone` (`Solar Amulet`: `+13 to Spirit`, enchant `Allocates Lightning Rod`), `Arcane Surge Loop` (Ring 1 `Mnemonic Ring`: `5% increased maximum Mana` — Ring 1 only), `Stormweaver Signet` (Ring 2 `Amethyst Ring`: `+10% to Chaos Resistance` — Ring 2 only), `Tempest Coil` (`Heavy Belt`: `Has 3 Charm Slot`, `25% increased Stun Threshold`).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Constant Gale`, `Force of Will`, `Strike Twice`, `Shaper of Storms`), Anoint (`Lightning Rod`), 22 Active Tree Notables (`Arcane Intensity`, `Arcane Nature`, `Breath of Lightning`, `Conservative Casting`, `Critical Overload`, `Cruel Fate`, `Dampening Shield`, `Direct Approach`, `Dreamcatcher`, `Efficient Casting`, `Electric Amplification`, `Essence of the Storm`, `Flow Like Water`, `Illuminated Crown`, `Insightfulness`, `Mental Perseverance`, `Open Mind`, `Practiced Signs`, `Pure Energy`, `Pure Power`, `Raw Mana`, `Touch the Arcane` — zero dead notables), and 2 Socketed Rare Jewels (`Force Sapphire I` `[57242]`, `Force Sapphire II` `[32671]`).

---

## Ledger Entry JSON

```json
{
  "slug": "arc_archmage_force_of_will_stormweaver",
  "name": "Archmage Arc & Force of Will Mana-ES Stormweaver",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/sorceress/stormweaver/arc_archmage_force_of_will_stormweaver.xml",
  "reportPath": "docs/gauntlet/builds/sorceress/stormweaver/arc_archmage_force_of_will_stormweaver_report.md",
  "primarySkill": "Arc",
  "weaponSetup": "1H Wand (Galvanic Wand) + Focus (Tasalian Focus)",
  "researchLinks": [
    "https://poe2db.tw/us/Stormweaver",
    "https://poe2db.tw/us/Constant_Gale",
    "https://poe2db.tw/us/Force_of_Will",
    "https://poe2db.tw/us/Strike_Twice",
    "https://poe2db.tw/us/Shaper_of_Storms",
    "https://poe2db.tw/us/Arc",
    "https://poe2db.tw/us/Archmage",
    "https://poe2db.tw/us/Orb_of_Storms",
    "https://mobalytics.gg/poe-2/sorceress-builds",
    "https://mobalytics.gg/poe-2/profile/animeprincess",
    "https://www.youtube.com/@animeprincess",
    "https://maxroll.gg/poe2/build-guides",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unparsed_passive: Force of Will"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.2,
        "sustained_boss_dps": 4.5,
        "survivability_recovery": 4.0,
        "budget_progression": 6.8,
        "pob2_accuracy": 6.8,
        "overall": 5.38
      },
      "sustainedDps": 17568.6,
      "burstDps": 27268.6,
      "life": 1670,
      "es": 0,
      "maxHits": {
        "phys": 5296,
        "fire": 9807,
        "cold": 6087,
        "lightning": 6087,
        "chaos": 5296
      },
      "resists": {
        "fire": 49,
        "cold": 16,
        "lightning": 16,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.6,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.4,
        "budget_progression": 7.0,
        "pob2_accuracy": 8.3,
        "overall": 7.5
      },
      "sustainedDps": 119574.0,
      "burstDps": 119574.0,
      "life": 1672,
      "es": 5852,
      "maxHits": {
        "phys": 8465,
        "fire": 30230,
        "cold": 30230,
        "lightning": 30230,
        "chaos": 22154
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
        "map_clear_qol": 7.9,
        "sustained_boss_dps": 7.8,
        "survivability_recovery": 7.6,
        "budget_progression": 6.6,
        "pob2_accuracy": 8.4,
        "overall": 7.63
      },
      "sustainedDps": 160642.7,
      "burstDps": 160642.7,
      "life": 1681,
      "es": 6486,
      "maxHits": {
        "phys": 9917,
        "fire": 35416,
        "cold": 35416,
        "lightning": 35416,
        "chaos": 26694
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
