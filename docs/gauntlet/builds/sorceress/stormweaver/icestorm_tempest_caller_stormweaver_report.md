# Whispering Ice Icestorm & Tempest Caller Cold Stormweaver (Sorceress — Stormweaver)

## Overview

- **Class / Ascendancy:** Sorceress — Stormweaver (`Constant Gale [8867]` -> `Tempest Caller [12882]` -> `Heavy Snows [61985]` -> `Shaper of Winter [18849]`)
- **Primary Skill & Loop:** Intelligence-stacking (`517` Int) Cold/Chaos Critical **`Icestorm`** granted by **`The Whispering Ice`** (`Permafrost Staff`, `Level 19` base scaled to **Level 32** via `+7` Cold Spell Skills on staff, `+3` All Spell Skills `Solar Amulet`, `+1` `Endless Blizzard`, `+1` `Cold Mastery`, and `+1` `Jiquani's Soul Core of Thundering`; 6-link: `Cold Attunement`, `Considered Casting`, `Concentrated Area`, `Deliberation`, `Cold Mastery`) supercharged by **`Wildsurge Incantation [49363]`** (`50%` more Spell Damage, `50%` less Mana Cost, `75%` less Skill Effect Duration -> `1.98s` storm duration > `0.91s` cast time at `1.10` casts/s, delivering `6.67` bolts/sec), paired with staff-granted **`Heart of Ice`** (`includeInFullDPS="false"` — Presence Chill aura feeding Double Chill), ascendancy-triggered **`Elemental Storm`** (`Tree:12882`, `includeInFullDPS="false"` — triggered automatically on Spell Crits), **`Frostbolt`** (`includeInFullDPS="false"`, 5-link: `Cold Attunement`, `Rapid Casting II`, `Considered Casting`, `Cold Mastery` — **`28,794.9` Uncursed / `34,737.0` Cursed** Pinnacle DPS ranged wave & freeze initiator), **`Arctic Armour`** (`Clarity II`), **`Convalescence`** (`enableGlobal2="true"`, `Prolonged Duration I`), **`Blink`** (`enableGlobal2="true"` — rapid map traversal), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed).
- **Ascendancy & Exposure/Curse Engine (`Tempest Caller` + `Heavy Snows` + `Shaper of Winter`):** Permanent **`Arcane Surge`** (`Constant Gale [8867]`) pairs with `Wildsurge Incantation`'s `50%` less Mana cost to produce effortless **`100.0%` passive sustain**: **`397.3/s` passive Mana Regeneration** (`0/s` Mana degen) against just **`145.2/s` continuous `Icestorm` cost** (`132` Mana/cast at `1.10` casts/s) = **`+252.1/s` net passive Mana surplus** (zero flasks, `0` `LifeCost`). Offensively, **`The Whispering Ice`** inflicts **`58%` Total Elemental Exposure on Hit** — which Pinnacle's `50%` less Exposure Effect halves (`floor(58 * 0.50) = 29`) and subtracts **`-29%` flat** from Pinnacle's `50%` Base Cold Resistance (`50% - 29% = 21%`) — while the passive tree supplies **`51%` Cold Penetration** (`Breath of Ice [18086]` `15%` + `Glaciation [41972]` `18%` + three `6%` small `Cold Penetration` travel nodes `[62844]`, `[56649]`, `[32427]` = `18%`, `0%` wasted support/jewel pen) to floor positive resistance at `0%`, and toggling **`Elemental Weakness`** (`-43%`) pushes exposed Pinnacle Cold Resistance all the way down to **`-22%`** (below the `0%` Penetration floor!), raising `Icestorm` Pinnacle DPS from **`183,515.1`** to **`221,296.3`** (`+20.6%`) and `Frostbolt` from **`28,794.9`** to **`34,737.0`**.
- **Defensive Identity:** Pure Energy Shield Cold-control shell stacking **`7,391` Energy Shield** and **`1,671` Life** (`9,062` Physical / `32,364` Elemental / `21,466` Chaos live Pinnacle Maximum Hits), capped **`75% / 75% / 75% / 75%`** Endgame resistances from `L65 Act 6` onward (`+10 / +10 / +10 / +26%` overcap at `L90 Endgame`), **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Heavy Snows` + `Shaper of Winter` + `Heart of Ice`** Double Chill (all hits contribute to Chill, up to two simultaneous Chills) and Freeze crowd control, **`Arctic Armour`**, **`923.9/s` ES Recharge** (`4.0s` delay) + `Convalescence` instant recharge, **`Dampening Shield`** ES-to-Stun/Ailment threshold, **`Frostguard Belt`** (`Heavy Belt`, `Has 3 Charm Slot` & `25% increased Stun Threshold` implicits) with `Thawing`, `Staunching`, and `Amethyst` Charms, and `Blink` (`1.358x` effective movement speed via `Farrul's Rune of the Chase`).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/sorceress/stormweaver/icestorm_tempest_caller_stormweaver.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, native `The Whispering Ice` unique Permafrost Staff from `L75+` paired with **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Sorceress Stormweaver Cold / Crit-Storm / `The Whispering Ice` databases, community theorycrafting, and gameplay showcases:

- [PoE2DB — Stormweaver Ascendancy](https://poe2db.tw/us/Stormweaver)
- [PoE2DB — Constant Gale](https://poe2db.tw/us/Constant_Gale)
- [PoE2DB — Tempest Caller](https://poe2db.tw/us/Tempest_Caller)
- [PoE2DB — Elemental Storm](https://poe2db.tw/us/Elemental_Storm)
- [PoE2DB — Heavy Snows](https://poe2db.tw/us/Heavy_Snows)
- [PoE2DB — Shaper of Winter](https://poe2db.tw/us/Shaper_of_Winter)
- [PoE2DB — The Whispering Ice](https://poe2db.tw/us/The_Whispering_Ice)
- [PoE2DB — Icestorm](https://poe2db.tw/us/Icestorm)
- [PoE2DB — Frostbolt](https://poe2db.tw/us/Frostbolt)
- [PoE2DB — Wildsurge Incantation](https://poe2db.tw/us/Wildsurge_Incantation)
- [Mobalytics — PoE2 Sorceress Builds Hub](https://mobalytics.gg/poe-2/sorceress-builds)
- [Mobalytics — AnimePrincess PoE2 Stormweaver Guides](https://mobalytics.gg/poe-2/profile/animeprincess)
- [YouTube — AnimePrincess PoE2 Stormweaver Showcases](https://www.youtube.com/@animeprincess)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Turning `Wildsurge Incantation` Into an Unconditional Multiplier for `Icestorm`:** Community Cold Stormweaver testing highlights that `Icestorm` normally carries an overly long `7.89s` storm duration (meaning single-target bosses walk out long before bolts expire). Taking **`Wildsurge Incantation [49363]`** at `L75` (exact unlock milestone of `The Whispering Ice`, keeping `L1–L65` leveling skills downside-free) trades redundant excess duration for **`50%` more Spell Damage and `50%` less Mana Cost** while **`Harsh Winter`** (`16%` Duration) + **`Lasting Incantations`** (`15%` Duration) keep storm duration at a crisp **`1.98s`** (`> 0.91s` cast time at `1.10` casts/s), jumping single-storm Uncursed Pinnacle DPS from `29.6k` (V1) to **`183,515.1`** (`221,296.3` Cursed) at `+252.1/s` passive Mana surplus!
2. **Purging `Controlled Destruction` & `Elemental Focus` Traps on `Tempest Caller` + `Heavy Snows`:** V1 socketed `Controlled Destruction` (zeroing Spell Crit — completely disabling `Tempest Caller`'s Crit-triggered `Elemental Storm`!) and `Elemental Focus` (disabling Chill and Freeze — nullifying `Heavy Snows` and `Shaper of Winter`!). Swapping to `Cold Attunement`, `Considered Casting`, `Concentrated Area`, `Deliberation`, and `Cold Mastery`, stacking Crit on `The Whispering Ice` (`Perfect Vision Rune`), `Winterstorm Crown`, `Hoarfrost Grips`, `Tempest Heart`, and both `Sapphire` jewels (`25.96%` Crit Chance x `4.58x` Crit Multiplier across `6.67` bolts/sec), and anointing **`Allocates Night's Bite`** (`Spells Gain 12% of Damage as extra Chaos Damage` — completely bypassing Pinnacle's `50%` Elemental Resistance!) simultaneously restored `Tempest Caller` crit triggers, Double Chill/Freeze, and massive single-target DPS.
3. **Conservative Single-Storm Part 1 Reporting & Native `Icestorm` Attachment:** `Icestorm` ships with Part 1 (`Storm`, single active storm) and Part 2 (`Improved Bolt`), and stationary bosses can take overlapping storms in live play. We strictly report **conservative single-storm Part 1 (`183,515.1` Uncursed / `221,296.3` Cursed Pinnacle)** with `Elemental Storm` (`Tree:12882`), `Heart of Ice`, and `Frostbolt` (`28,794.9` Uncursed / `34,737.0` Cursed Pin) all set to `includeInFullDPS="false"`. On `L75/L80/L90`, the 5 supports attach directly onto PoB2's auto-generated `The Whispering Ice` `IcestormPlayer` skill group so `0` warnings and `0` `unsupported_default_attack` invariants occur on reload.
4. **Eliminating Redundant Cold Penetration on Jewels & Clean `Chiming Staff -> Ravenous Staff -> The Whispering Ice` Progression:** Because `Breath of Ice [18086]` (`15%`) + `Glaciation [41972]` (`18%`) + three `6%` small `Cold Penetration` travel nodes (`[62844]`, `[56649]`, `[32427]` = `18%`) already provide **`51%` Cold Penetration** (and `The Whispering Ice`'s **`58%` Exposure**, halved by Pinnacle's `50%` less Exposure Effect to `-29%` flat, lowers Pinnacle's `50%` Base Cold Res to `21%`), auditing V2 caught redundant Cold Penetration on `Tempest Sapphire II`; replacing it with `12%` Spell Damage lifted L90 Uncursed Pinnacle DPS cleanly to **`183,515.1`** (`0` `penetration_floor_caveat`). For `L1–L65`, the campaign runs 100% crafted rare staves (`Attuned Wand` L1 -> `Chiming Staff` L25/L45 -> `Ravenous Staff` L65, strictly avoiding `Dark Staff` `FourStaff13`) with `Ice Nova -> Frostbolt -> Comet` before pivoting cleanly into `The Whispering Ice` + `Wildsurge Incantation` at `L75`.
5. **Strict Native PoB2 Crafting Legality (`Crafted: true`) & Charm Slot Parity:** Every rare item and `Sapphire` jewel across all 7 loadouts is crafted via `POBMCP.pools` / `craft_item` (`<= 3P/3S` rare gear, `<= 2P/2S` rare jewels, non-corrupted Artificer socket caps: `2` on 2H Staves and Body Armour; `1` on Helmet, Gloves, Boots; `0` on Jewellery, Jewels, Flasks, Charms; `Quality: 0` Charms matching exact belt `CharmLimit`: `0/0` None, `1/1` `Linen Belt`, `2/2` `Double Belt`, `3/3` `Heavy Belt` on L65–L90), paired with native `The Whispering Ice` (`Jiquani's Soul Core of Thundering` + `Perfect Vision Rune`, `Limit: 1` respected) and **0 non-charm `mod.extra` lines**.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All four allocated Stormweaver Ascendancy notables (`Constant Gale`, `Tempest Caller`, `Heavy Snows`, `Shaper of Winter`), all 21 tree notables + Keystone `Wildsurge Incantation`, `The Whispering Ice`, `Icestorm`, `Heart of Ice`, `Frostbolt`, and all supports parse 100% natively (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `penetration_floor_caveat`, `0` `defence_or_companion_caveat`), leaving **only 1 `engineGap`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Elemental Storm` (`Tree:12882`) | Six tree-granted `ElementalStormPlayer` mechanical stats (`number_of_tornados_allowed`, `skill_override_pvp_scaling_time_ms`, `skill_can_add_multiple_charges_per_action`, `damage_cannot_be_reflected_or_leech_if_used_by_other_object`, `tornado_hinder`, `is_triggered_elemental_storm`) are unmapped in PoB2 `v0.26.0`. Because `Elemental Storm` is held at `includeInFullDPS="false"`, triggered crit storms and Hinder slow act strictly as bonus live-game DPS and crowd control above our conservative single-storm headline. |

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, Cursed Pinnacle `Elemental Weakness`, and secondary `Frostbolt` DPS separated cleanly). Zero fake config toggles, zero multi-storm overlap padding, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Icestorm`)** *(Std Boss)* | `29,626.7` *(29,626.7)* | `127,878.5` *(127,878.5)* | **`183,515.1`** *(183,515.1)* | **+519.4%** |
| **Pinnacle Burst DPS (`Icestorm`)** *(Cursed Pin `Ele Weak`)* | `29,626.7` *(29,626.7)* | `127,878.5` *(—)* | **`183,515.1`** *(**221,296.3** — Exposed `21% -> -22%` Cold Res)* | **+519.4% Unc / +646.9% Cur** |
| **Secondary Skill (`Frostbolt`)** | None | 5L Cold clear wave | **`28,794.9` Uncursed / `34,737.0` Cursed (`Ele Weak`) Pin DPS** (`15,460.4` / `18,650.8` AvgDmg, excl. from `FullDPS`) | Ranged pack & freeze |
| **Sustained Uptime (Passive Mana)** | `100.0%` (`290.6/s` vs `128.3/s`) | `100.0%` (`391.5/s` vs `103.5/s`) | **`100.0%`** (`397.3/s` vs `145.2/s`, **`+252.1/s` net**, `0/s` degen) | Effortless sustain |
| **Cast Speed / Storm Dur / Crit / Int** | `0.83/s` / `7.89s` / `0.0%` / `495` Int | `1.02/s` / `1.98s` / `25.19%` x `4.19` / `554` Int | **`1.10/s` (`6.67` bolts/s) / `1.98s` / `25.96%` x `4.58` / `517` Int** | **+32.5% Speed + Crit** |
| **Life / Energy Shield / Mana** | `1,796 / 2,043 / 2,085` | `1,651 / 5,284 / 2,357` | **`1,671 / 7,391 / 2,384`** (`923.9/s` ES Recharge) | **+5,348 ES (+261.8%)** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,839 / 7,835 / 11,997 / 4,682 / 2,818` | `6,935 / 24,768 / 24,768 / 24,768 / 17,172` | **`9,062 / 32,364 / 32,364 / 32,364 / 21,466`** | **+136% Phys / +170–662% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `54 / 71 / 21 / 0%` | `75 / 75 / 75 / 75%` | **`75 / 75 / 75 / 75%`** (`+10/+10/+10/+26%` OC) | **+21/+4/+54/+75%** |
| **Spirit (Reserved / Total / Unreserved)** | `0 / 100 (100)` | `140 / 162 (22)` | **`140 / 163 (23)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `1` | `0` / `1` | **`0` / `1`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~2-3 Div)` | `Mid Endgame (~12-18 Div)` | **`High Endgame (~30-45 Div)`** | Unique 2H Staff + rares |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Controlled Destruction` and `Elemental Focus` (restoring `Tempest Caller` Crit storms and `Heavy Snows` Double Chill/Freeze); took **`Wildsurge Incantation`** + **`Endless Blizzard`** + **`Lasting Incantations`** + Crit cluster (`Critical Overload`, `Cruel Fate`, `Direct Approach`); rebuilt `Icestorm` 6-link (`Cold Attunement`, `Considered Casting`, `Concentrated Area`, `Deliberation`, `Cold Mastery`); added `Frostbolt` 5L, `Convalescence` (`enableGlobal2="true"`), `Blink` (`enableGlobal2="true"`), and `Arctic Armour` (`Clarity II`); anointed `Allocates Night's Bite`; upgraded to ilvl 78 `The Whispering Ice` (`+6` Cold Spell, `55%` Exposure) and ilvl 76 Int/ES rares + two Sapphire jewels, lifting Uncursed Pinnacle DPS from `29.6k` to `127.9k` (`+332%`), ES from `2,043` to `5,284`, and capping all four resistances at `75/75/75/75%`.
- **V2 -> V3:** Upgraded to ilvl 82 `The Whispering Ice` (`Level 19` `Icestorm`/`Heart of Ice`, `+7` Cold Spell, `12%` reduced Cast Speed, `10%` Int, `58%` Exposure, `Jiquani's Soul Core of Thundering` `+1` Storm Gems + `Perfect Vision Rune`), upgraded all armour, jewellery, and jewels to native `Crafted: true` ilvl 82 endgame pieces (`Permafrost Shroud` `Vile Robe` with `Perfect Iron Rune` + `Soul Core of Ticaba`, `Winterstorm Crown` `Ancestral Tiara` with `Perfect Iron Rune`, `Hoarfrost Grips` `Sirenscale Gloves` with `Fenumus' Rune of Spinning`, `Glacial Striders` `Sekhema Sandals` with `Farrul's Rune of the Chase`, `Tempest Heart` `Solar Amulet` `+13` Spirit implicit & `+3` All Spell `Allocates Night's Bite`, `Rime Loop` + `Glacier Band` `Amethyst Rings`, `Frostguard Belt` 3-Charm `Heavy Belt`, and swapped redundant Cold Pen on `Tempest Sapphire II` `[32671]` to `12%` Spell Damage), lifting `Icestorm` to **Level 32**, Uncursed Pinnacle DPS to **`183,515.1`** (**`221,296.3`** Cursed), ES to **`7,391`**, and Pinnacle Max Hits to **`9,062` Phys / `32,364` Ele / `21,466` Chaos** with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.2 | 7.1 | **7.4** | Clean 0-warning, 0-invariant monotone campaign (`L1 Ice Nova` -> `L25 Frostbolt/Ice Nova` on `Chiming Staff` -> `L45 Comet + Tempest Caller` -> `L65 Comet` on `Ravenous Staff` with capped `75/75/75/75%` resists -> `L75 The Whispering Ice + Wildsurge Incantation`) with legal belt-matched Charms (`0/0 -> 1/1 -> 2/2 -> 3/3`); grounded at `7.4` due to Act 4's transitional `52%` Lightning / `34%` Chaos resists and the L75 unique-staff pivot from `Comet` to `Icestorm`. |
| `map_clear_qol` | 4.8 | 7.3 | **7.5** | `Icestorm` AoE barrages paired with `Frostbolt` ranged waves, automatic `Tempest Caller` `Elemental Storm` crit triggers, `Blink` dodge traversal, `1.358x` movement speed, and Double Chill/Freeze lock packs reliably; grounded at `7.5` because `Concentrated Area` + `1.10/s` cast cadence and storm bolt fall delay trail instant screen-wide projectile clearers. |
| `sustained_boss_dps` | 6.1 | 7.6 | **7.9** | `183,515.1` honest conservative single-storm Uncursed Pinnacle sustained DPS (`183,515.1` Std Boss; **`221,296.3`** Cursed Pinnacle with `Elemental Weakness` pushing exposed Cold Res to `-22%`) at effortless `100.0%` passive sustain (`+252.1/s` net Mana regen), backed by `Frostbolt` (`28,794.9` / `34,737.0` Cursed), unmodeled `Elemental Storm` triggers, and stationary multi-storm overlap; grounded at `7.9` for boss movement out of `1.98s` `Concentrated Area` radius. |
| `survivability_recovery` | 4.2 | 7.3 | **7.5** | `7,391` ES + `1,671` Life (`9,062` Phys / `32,364` Ele / `21,466` Chaos Pinnacle Max Hits), overcapped `75/75/75/75%` resists, `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `Heavy Snows` + `Shaper of Winter` + `Heart of Ice` Double Chill & Freeze, `Arctic Armour`, `923.9/s` ES Recharge + `Convalescence`, 3 ailment Charms, and `Blink`; grounded at `7.5` due to `0%` Block/Evasion, no MoM/Eternal Life layer, `4.0s` ES recharge delay, and lower Chaos Max Hit (`21,466`). |
| `budget_progression` | 6.9 | 7.1 | **6.8** | Affordable unique `The Whispering Ice` replaces crafting a mirror-tier rare 2H staff and launches `L75` maps straight to `85.4k` Pinnacle DPS with built-in `58%` Exposure, while V3 crafts ilvl 82 Int/ES rares, `+3` Spell Crit `Solar Amulet`, `Jiquani's Soul Core of Thundering`, `Soul Core of Ticaba`, Perfect/Fenumus/Farrul Runes, and two 4-mod `Sapphire` jewels (`~30–45 Div`). |
| `pob2_accuracy` | 7.4 | 8.2 | **8.3** | `0` warnings and `0` `auditInvariants` across all 7 loadouts, 4/4 Stormweaver ascendancy notables natively parsed (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `penetration_floor_caveat`), 100% legal `Crafted: true` rares + native unique `The Whispering Ice` (`0` non-charm `mod.extra`), docked `-0.5` from `9.0` for `unmapped_skill_stat: Elemental Storm` and `-0.2` for conservative single-storm vs live multi-storm overlap modeling. |
| **`overall` (mean)** | **5.77** | **7.43** | **7.57** | **High-DPS, Double-Chill/Freeze `Wildsurge` Whispering Ice & Tempest Caller Cold Stormweaver.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana (Int) | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.0 / 1.5 | 5.5 / 3.9 | `42 / 0 / 64 (15)` | 0 / 0 / 0 / 0 | 42 / 42 / 42 / 42 / 42 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 145.0 / 115.1 | 145.0 / 115.1 | `678 / 312 / 561 (83)` | 47 / 53 / 47 / 0 | 990 / 1,868 / 2,106 / 1,868 / 834 | 0 / 30 | `1/1` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 2,232.1 / 1,771.9 | 2,232.1 / 1,771.9 | `882 / 1,207 / 1,485 (251)` | 75 / 75 / 52 / 34 | 2,089 / 8,356 / 8,356 / 4,352 / 2,251 | 40 / 114 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 35,946.9 / 28,871.3 | 35,946.9 / 28,871.3 | `1,349 / 4,349 / 1,838 (434)` | 75 / 75 / 75 / 75 | 5,698 / 22,792 / 22,792 / 22,792 / 14,094 | 140 / 162 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 85,437.6 / 85,437.6 | 85,437.6 / 85,437.6 | `1,475 / 4,760 / 2,216 (526)` | 75 / 75 / 75 / 75 | 6,235 / 24,940 / 24,940 / 24,940 / 15,420 | 140 / 162 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 114,161.4 / 114,161.4 | 114,161.4 / 114,161.4 | `1,541 / 6,122 / 2,274 (504)` | 75 / 75 / 75 / 75 | 7,663 / 30,652 / 30,652 / 30,652 / 18,408 | 140 / 162 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 183,515.1 / **183,515.1** | 183,515.1 / **183,515.1** | **`1,671 / 7,391 / 2,384 (517)`** | **75 / 75 / 75 / 75** | **9,062 / 32,364 / 32,364 / 32,364 / 21,466** | **140 / 163** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 12 / 5`, `Dex 12 / 5`, `Int 517 / 157` (all item & gem requirements met cleanly).
- **Sustain (`Constant Gale` + `Wildsurge Incantation`):** `2,384` Max Mana; **`397.3/s` gross Mana Regeneration** (`397.3/s` `ManaRegenRecovery`, `0/s` Mana degen) vs **`145.2/s` cast cost** (`132` Mana at `1.10` casts/s) = **`+252.1/s` net passive Mana surplus (`100.0%` uptime)**; `LifeCost = 0`, `LifePerSecondCost = 0`, `LifePercentPerSecondCost = 0`, `LifeRegen = 0`.
- **Damage, Exposure, Penetration & Curse Parity:** Level 32 `Icestorm` (`1.10` casts/s, `6.67` bolts/s, `1.98s` duration, `25.96%` Crit Chance, `4.58x` Crit Multiplier, `27,527.3` AverageHit) deals **`183,515.1`** conservative single-storm Uncursed Pinnacle & Standard Boss sustained/burst DPS. Against Pinnacle's `50%` Base Cold Resistance, Pinnacle's `50%` less Exposure Effect halves `The Whispering Ice`'s **`58%` Total Elemental Exposure** (`floor(58 * 0.50) = 29`) and subtracts **`-29%` flat** (`50% - 29% =` **`21%`**), and our passive tree's **`51%` Cold Penetration** (`Breath of Ice [18086]` `15%` + `Glaciation [41972]` `18%` + three `6%` small `Cold Penetration` travel nodes `[62844]`, `[56649]`, `[32427]` = `18%`, `0%` from supports/jewels) saturates positive resistance to `0%` (`0` `penetration_floor_caveat`). Enabling **`Elemental Weakness`** (`Heightened Curse` + `Focused Curse`) subtracts `43%` from the exposed `21%` down to **`-22%`** (below the `0%` Penetration floor), lifting `Icestorm` Pinnacle DPS to **`221,296.3`** (`+20.6%`) and secondary **`Frostbolt`** from **`28,794.9`** (`15,460.4` AvgDmg) to **`34,737.0`** (`18,650.8` AvgDmg, `includeInFullDPS="false"`).
- **Exact L90 Item Implicits & Unique Roll Audit:** `The Whispering Ice` (`Permafrost Staff`, ilvl 82, Q0, `Jiquani's Soul Core of Thundering` + `Perfect Vision Rune`: `Grants Skill: Level 19 Heart of Ice`, `Grants Skill: Level 19 Icestorm`, `+7` Cold Spell Skills, `12%` reduced Cast Speed, `10%` increased Intelligence, `2%` increased Spell Damage per `10` Intelligence, `58%` Elemental Exposure on Hit); `Tempest Heart` (`Solar Amulet`: `+13 to Spirit`, enchant `Allocates Night's Bite`); `Rime Loop` (Ring 1 `Amethyst Ring`: `+10% to Chaos Resistance`, with Cast Speed & Cold Res) & `Glacier Band` (Ring 2 `Amethyst Ring`: `+10% to Chaos Resistance`, with Lightning & Chaos Res); `Frostguard Belt` (`Heavy Belt`: `Has 3 Charm Slot`, `25% increased Stun Threshold`).
- **Active Notables, Keystone & Jewels Verified Live:** Ascendancy (`Constant Gale`, `Tempest Caller`, `Heavy Snows`, `Shaper of Winter`), Anoint (`Night's Bite`), Keystone (`Wildsurge Incantation`), 21 Active Tree Notables (`Arcane Intensity`, `Arcane Nature`, `Breath of Ice`, `Conservative Casting`, `Critical Overload`, `Cruel Fate`, `Dampening Shield`, `Direct Approach`, `Efficient Casting`, `Endless Blizzard`, `Essence of the Mountain`, `Glaciation`, `Harsh Winter`, `Illuminated Crown`, `Insightfulness`, `Lasting Incantations`, `Mana Blessing`, `Open Mind`, `Pure Energy`, `Ruin`, `Touch the Arcane`), and 2 Socketed Rare Jewels (`Tempest Sapphire I` `[28544]`, `Tempest Sapphire II` `[32671]`).

---

## Ledger Entry JSON

```json
{
  "slug": "icestorm_tempest_caller_stormweaver",
  "name": "Whispering Ice Icestorm & Tempest Caller Cold Stormweaver",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/sorceress/stormweaver/icestorm_tempest_caller_stormweaver.xml",
  "reportPath": "docs/gauntlet/builds/sorceress/stormweaver/icestorm_tempest_caller_stormweaver_report.md",
  "primarySkill": "Icestorm",
  "weaponSetup": "2H Unique Staff (The Whispering Ice, Permafrost Staff)",
  "researchLinks": [
    "https://poe2db.tw/us/Stormweaver",
    "https://poe2db.tw/us/Constant_Gale",
    "https://poe2db.tw/us/Tempest_Caller",
    "https://poe2db.tw/us/Elemental_Storm",
    "https://poe2db.tw/us/Heavy_Snows",
    "https://poe2db.tw/us/Shaper_of_Winter",
    "https://poe2db.tw/us/The_Whispering_Ice",
    "https://poe2db.tw/us/Icestorm",
    "https://poe2db.tw/us/Frostbolt",
    "https://poe2db.tw/us/Wildsurge_Incantation",
    "https://mobalytics.gg/poe-2/sorceress-builds",
    "https://mobalytics.gg/poe-2/profile/animeprincess",
    "https://www.youtube.com/@animeprincess",
    "https://maxroll.gg/poe2/build-guides",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Elemental Storm"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.2,
        "map_clear_qol": 4.8,
        "sustained_boss_dps": 6.1,
        "survivability_recovery": 4.2,
        "budget_progression": 6.9,
        "pob2_accuracy": 7.4,
        "overall": 5.77
      },
      "sustainedDps": 29626.7,
      "burstDps": 29626.7,
      "life": 1796,
      "es": 2043,
      "maxHits": {
        "phys": 3839,
        "fire": 7835,
        "cold": 11997,
        "lightning": 4682,
        "chaos": 2818
      },
      "resists": {
        "fire": 54,
        "cold": 71,
        "lightning": 21,
        "chaos": 0
      },
      "budget": "League Start (~2-3 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.1,
        "map_clear_qol": 7.3,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.3,
        "budget_progression": 7.1,
        "pob2_accuracy": 8.2,
        "overall": 7.43
      },
      "sustainedDps": 127878.5,
      "burstDps": 127878.5,
      "life": 1651,
      "es": 5284,
      "maxHits": {
        "phys": 6935,
        "fire": 24768,
        "cold": 24768,
        "lightning": 24768,
        "chaos": 17172
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~12-18 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 7.9,
        "survivability_recovery": 7.5,
        "budget_progression": 6.8,
        "pob2_accuracy": 8.3,
        "overall": 7.57
      },
      "sustainedDps": 183515.1,
      "burstDps": 183515.1,
      "life": 1671,
      "es": 7391,
      "maxHits": {
        "phys": 9062,
        "fire": 32364,
        "cold": 32364,
        "lightning": 32364,
        "chaos": 21466
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "High Endgame (~30-45 Div)"
    }
  }
}
```
