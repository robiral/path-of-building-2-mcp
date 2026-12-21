# Furious Slam Maji Bear Shaman (Druid — Shaman)

## Overview

- **Class / Ascendancy:** Druid — Shaman (`Wisdom of the Maji [42253]` -> `Sacred Flow [16204]` -> `Turning of the Seasons [62523]` -> `Bringer of the Apocalypse [28745]`)
- **Primary Skill & Loop:** Bear Form 2H Talisman Physical/Elemental Crit Melee Slam **`Furious Slam`** (Level 20 Q20 scaled to **Level 31** via `+5` All Melee Skills `Alpha Talisman`, `+1` All Attack Skills `Bonded:` `Farrul's Rune of the Hunt`, `+3` All Melee Skills `Bloodstone Amulet`, and `+2` All Melee Skills `Massive Mitts`; 6-link: `Concentrated Area`, `Heavy Swing`, `Heft`, `Chaos Attunement`, `Rapid Attacks II`, evaluated strictly on unconditional **StatSet 1 `Base`** [`0` Rage required] with **StatSet 2 `Enraged`** [`10` Rage burst: **`338,938.5`** Pinnacle DPS] disclosed separately), paired with Talisman-granted **`Level 20 Maul`** (`source="Item:..."`, supported by `Rapid Attacks II`, `Rage III`, `Heft` — **`201,540.5`** Pinnacle DPS Rage generator and `0` `unsupported_default_attack` invariants across all 7 loadouts), **`Fury of the Mountain`** (`includeInFullDPS="false"`, `Concentrated Area`, `Heft`, `Fire Attunement` — **`58,132.1`** Pinnacle DPS fissure setup amplified by `+2` Fissure Limit from `The Greatwolf's Rune of Claws`), **`Rampage`** (`includeInFullDPS="false"`, Level 20 Q0, `Rapid Attacks II`, `Heft`, `Fire Attunement` — **`101,109.7`** Pinnacle DPS map traversal slam), **`Overwhelming Presence`** (`Vitality II`, `Precision II`), **`Herald of Ash`** (`Magnified Area II`, `Cannibalism I`), **`Time of Need`**, and **`Arctic Armour`** (Level 10 Q20).
- **Ascendancy, Sacred Flow & Bonded Rune Engine (`Wisdom of the Maji` + `Sacred Flow` + `Turning of the Seasons` + `Bringer of the Apocalypse`):** All 8 allocated Shaman ascendancy points (`33824 -> 42253`, `1855 -> 16204`, `28022 -> 62523 -> 26063 -> 28745`) have **`0` unparsed passives**. **`Sacred Flow [16204]`** (`+40` Spirit per empty Charm Slot) pairs with a crafted **`Has 3 Charm Slot`** Belt (`Double Belt` at `L45`, `Heavy Belt` at `L65–L90`, verified live `CharmLimit == 3`, **`0` charms equipped**) to deliver the full **`+120` Spirit** (`220` total Spirit at `L65–L90`: `195` reserved, **`25` unreserved**) without a single flat Spirit affix on gear. **`Wisdom of the Maji [42253]`** unlocks **6 clean `Bonded:` Runes** (`0` `m.extra` errors): `Farrul's Rune of the Hunt` (`Bonded: +1` Attack Skills), `Fenumus' Rune of Agony` (`Bonded: Gain 8%` Extra Phys + `13%` Extra Chaos), `Legacy of Blackbraid` (`+50%` Armour-to-Ele, `Bonded: +15%` All Ele Res — sole `Legacy` rune), `Perfect Body Rune` (`+90` Life, `Bonded: +20` Life/`+20` Mana), `The Greatwolf's Rune of Claws` (`5–12` Phys, `Bonded: +2` Fissure Limit), and `Farrul's Rune of the Chase` (`5%` MS, `Bonded: 10%` CDR). **`Turning of the Seasons [62523]`** applies passive Elemental Exposure to nearby enemies, while **`Bringer of the Apocalypse [28745]`** grants `Apocalypse` Glory storm procs (`4` unmapped `Tree:28745` skill stats transparently disclosed below).
- **Defensive & Blood Magic Sustain Identity:** **`Blood Magic [51749]`** paired with **`Sacred Maji Carapace`** (`Ornate Plate`, `2%` Life Regen implicit + `35.7/s` flat Regen), `Heavy Belt` (`28.4/s` Regen), `Vitality II`, and `Ruby` jewel regen yields **`448.3/s` passive Life Regeneration** against **`353.2/s` continuous `Furious Slam` Life expenditure** (**`+95.1/s` net passive surplus, `100.0%` verified sustain**). Defensively, **`3,584` Life**, **`20,626` Armour (`68%` PDR)**, **`16%` 2H Block** (`Alpha Talisman`), overcapped **`78% / 77% / 76% / 76%`** Max Resistances (`+2 / +23 / +24 / +5%` OC), **`5,054` Physical / `18,453` Fire / `18,254` Cold / `17,331` Lightning / `14,946` Chaos** live Pinnacle Maximum Hits, **`-75%` Enemy Critical Damage Bonus** (`Soul Core of Ticaba` `-50%` + `Desensitisation` `-25%`), `Time of Need`, `Cannibalism I`, `Arctic Armour`, and **`1.33x` movement speed** form a stout melee bruiser frame.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/druid/shaman/furious_slam_maji_bear_shaman.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare/magic gear & jewels** across all `62` crafted items [`4/4` `{enchant}Allocates Greatsword` amulets, `0` `{crafted}Allocates`, `0` `runeExtras`, `0` blank `<Gem>` slots across `174` total gems], **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Druid Shaman Bear Form (`Furious Slam`, `Maul`, `Fury of the Mountain`, `Rampage`, `Wisdom of the Maji`, `Sacred Flow`, `Turning of the Seasons`, `Bringer of the Apocalypse`) community guides, PoE2DB mechanics verification, and gameplay showcases:

- [PoE2DB — Shaman Ascendancy](https://poe2db.tw/us/Shaman)
- [PoE2DB — Wisdom of the Maji](https://poe2db.tw/us/Wisdom_of_the_Maji)
- [PoE2DB — Sacred Flow](https://poe2db.tw/us/Sacred_Flow)
- [PoE2DB — Turning of the Seasons](https://poe2db.tw/us/Turning_of_the_Seasons)
- [PoE2DB — Bringer of the Apocalypse](https://poe2db.tw/us/Bringer_of_the_Apocalypse)
- [PoE2DB — Furious Slam](https://poe2db.tw/us/Furious_Slam)
- [PoE2DB — Fury of the Mountain](https://poe2db.tw/us/Fury_of_the_Mountain)
- [PoE2DB — Rampage](https://poe2db.tw/us/Rampage)
- [PoE2DB — Maul](https://poe2db.tw/us/Maul)
- [PoE2DB — Alpha Talisman](https://poe2db.tw/us/Alpha_Talisman)
- [Maxroll — PoE2 Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Druid Builds Hub](https://mobalytics.gg/poe-2/druid-builds)
- [poe.ninja — PoE2 Shaman Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Bear Shaman Furious Slam Talisman Guide Search](https://www.youtube.com/results?search_query=poe2+shaman+bear+furious+slam+talisman+build+guide)

### Gameplay-Driven Reconsiderations

1. **Choosing `Alpha Talisman` Over `Roaring` / `Jade` / `Maji` Talismans & Clean `Level 20 Maul` Crafting:** Live PoB2 audits confirmed `Roaring Talisman` carries an unparsed `mod.extra` implicit line and must be avoided. Progressing cleanly through `Changeling` (L1) -> `Frenzied` (L25) -> `Vicious` (L45) -> `Cruel` (L65) -> **`Alpha Talisman`** (L75–L90, `req 75`, `9%` base crit, `1.25` APS, **`+16%` Block Chance** on a 2H weapon, `socketCap = 2`, **`1,062.4` pDPS** / `14.85%` local crit) beats `Jade` and `Maji` Talismans on both DPS and defense. Each Talisman crafts a single `Grants Skill: Level <N> Maul` implicit (`Level 20 Maul` at L90) supported by `Rapid Attacks II`, `Rage III`, and `Heft` (`201,540.5` Pinnacle DPS, `0` `unsupported_default_attack`).
2. **Maximizing `Sacred Flow [16204]` (`+120` Spirit) via `Has 3 Charm Slot` Belt & Zero Charms:** Allocating `Sacred Flow` grants `+40` Spirit per empty Charm Slot. Rolling `<ModRange id="1" range="1"/>` on `Double Belt` (L45) and `Heavy Belt` (L65–L90) lifts `CharmLimit` to `3` with `0` charms equipped — verified live after XML reload at **`CharmLimit == 3`**, `0` charms equipped, and **`+120` Spirit** (`180` Spirit at L45; `220` Spirit at L65–L90, powering `Overwhelming Presence` + `Vitality II` + `Precision II` + `Herald of Ash` + `Magnified Area II` + `Cannibalism I` + `Time of Need` + `Arctic Armour` at `195 / 220` with `25` Spirit unreserved).
3. **Purging `Brutality II` & Exploiting `Wisdom of the Maji` Clean Bonded Runes:** Naive V1 socketed `Brutality II`, completely deleting the Fire conversion on `Furious Slam`, `Turning of the Seasons` Exposure, `Fenumus' Rune of Agony`'s Chaos gain, and `Apocalypse` elemental Glory. Replacing `Brutality II` with `Chaos Attunement` and pairing `Farrul's Rune of the Hunt` (`limit=1`, `Bonded: +1` Attack Skills) + `Fenumus' Rune of Agony` (`Bonded: 8%` Extra Phys + `13%` Extra Chaos) + `Legacy of Blackbraid` (sole `Legacy` rune, respecting PoB2's global `Legacy` augment cap of `1`) + `The Greatwolf's Rune of Claws` (`Bonded: +2` Fissure Limit) + `Perfect Body Rune` + `Farrul's Rune of the Chase` achieved **`0` `runeExtras`** while scaling `Furious Slam` to Level 31.
4. **Solving High-Cost Level 31 `Furious Slam` Sustain via `Blood Magic [51749]` & Solving Hybrid `Int = 86` Cleanly:** Naive V1's Mana setup collapsed at `24.9/s` regen vs `142.7/s` cost (`17.44%` uptime). Routing **`Blood Magic [51749]`** alongside `Ornate Plate` (`2%` Life Regen implicit + `35.7/s`), `Heavy Belt` (`28.4/s`), `Vitality II`, and `Ruby` jewel regen yields **`448.3/s` passive Life Regen vs `353.2/s` Life Cost (`+95.1/s` surplus, `100.0%` sustain)**. Because Level 20 `Furious Slam` requires `86` Intelligence and pure-Strength Armour pieces cannot roll Intelligence, crafting T1 `+33` Intelligence on both `Biostatic Ring` and `Ruby Ring` (`+25%` Fire Res implicit) meets `Int 87 / 86` cleanly while keeping `Arctic Armour` at Level 10 Q20 (`reqInt <= 68`) and capping all four resistances at **`78 / 77 / 76 / 76%`**.
5. **Strict Headline Honesty (`SS1 Base` vs `SS2 Enraged`) & Avoiding Q20 `Rampage` Unmapped Stat:** Keeping `Furious Slam` on unconditional **StatSet 1 (`Base`)** reports honest `0`-Rage Pinnacle sustained DPS (`214,564.7`) without assuming permanent 10-Rage spending, while transparently documenting **StatSet 2 (`Enraged`)** burst (`338,938.5` Pinnacle DPS). Keeping `Rampage` at **Q0** avoids PoB2's unmapped Q20 `Rampage` quality line.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 8 allocated Shaman ascendancy points (`Wisdom of the Maji`, `Sacred Flow`, `Turning of the Seasons`, `Bringer of the Apocalypse`), `Anoint: Greatsword`, `Blood Magic`, all 24 active passive-tree notables, `Furious Slam` (Q20), `Fury of the Mountain` (Q20), `Rampage` (Q0), `Maul`, all supports, and all 6 Bonded Runes parse cleanly (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `penetration_floor_caveat`), leaving **5 expected `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Apocalypse` (`Tree:28745`) | `Bringer of the Apocalypse [28745]` auto-grants `Apocalypse` (`Tree:28745`), whose Glory generation and periodic elemental storm trigger mechanics contain unmapped skill stats in PoB2 `v0.26.0`. Live-game bossing and clear benefit from periodic Apocalypse bursts not added to headline `Furious Slam` DPS. |
| `unmapped_skill_stat` | `Hailstorm` (`Tree:28745`) | Sub-skill granted by `Bringer of the Apocalypse` (`Tree:28745`) with unmapped storm trigger stats; excluded from headline DPS. |
| `unmapped_skill_stat` | `Meteor` (`Tree:28745`) | Sub-skill granted by `Bringer of the Apocalypse` (`Tree:28745`) with unmapped meteor impact stats; excluded from headline DPS. |
| `unmapped_skill_stat` | `Crash Lightning` (`Tree:28745`) | Sub-skill granted by `Bringer of the Apocalypse` (`Tree:28745`) with unmapped lightning strike stats; excluded from headline DPS. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` | Bear Form, `Legacy of Blackbraid` (`+50%`), `Sacred Maji Carapace` (`+49%`), and `Apocalypse Greathelm` (`+43%`) apply Armour to Elemental hits. Because Armour mitigation scales inversely with raw hit size, Elemental Max Hits (`17.3k–18.5k`) are stronger against medium hits than extreme single-hit Pinnacle slams; mitigated via `78/77/76%` overcapped Max Res, `16%` Block, and `-75%` Enemy Crit Bonus. |

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` on unconditional `Furious Slam` **StatSet 1 (`Base`)** (with `combat_report(enemy="boss")`, **StatSet 2 (`Enraged`)**, and secondary Bear skills separated cleanly). Zero fake config toggles, zero Rage padding, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Furious Slam` SS1)** *(Std Boss)* | `1,423.4` *(1,544.0)* | `141,107.6` *(142,656.9)* | **`214,564.7`** *(217,793.6)* | **+14,974.1%** |
| **Pinnacle Burst DPS (`SS1` / `SS2 Enraged` 10-Rage)** | `8,160.0` *(—)* | `141,107.6` *(—)* | **`214,564.7`** *(SS2 Enraged: **`338,938.5`**)* | **+2,529.5%** |
| **Secondary Bear Skills (`includeInFullDPS=false`)** | `Maul` 2L only | `Maul` + `Fury` + `Rampage` | **`Maul` `201,540.5` / `Rampage` `101,109.7` / `Fury` `58,132.1`** | Full Bear kit |
| **Sustained Uptime (Passive Resource Regen)** | `17.44%` (`24.9/s` vs `142.7/s` Mana) | `100.0%` (`435.2/s` vs `303.4/s` Life) | **`100.0%`** (`448.3/s` vs `353.2/s` Life, **`+95.1/s` net**) | **+82.56 pp** |
| **Speed / Hit / Crit / AvgDmg (SS1 Base)** | `1.552/s` / `86%` / `6.88%` x `2.80` / `5,258.9` | `1.614/s` / `100%` / `30.07%` x `4.77` / `86,821.5` | **`1.635/s` / `100%` / `30.89%` x `4.81` / `129,241.3`** | **+2,357.6% AvgDmg** |
| **Life / Energy Shield / Armour (`PDR`) / Block** | `3,072 / 6 / 9,074 (48%) / 0%` | `3,553 / 6 / 15,954 (62%) / 16%` | **`3,584 / 6 / 20,626 (68%) / 16%`** | **+127% Arm / +16% Blk** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,810 / 12,613 / 4,576 / 4,576 / 3,075` | `4,753 / 16,415 / 16,227 / 15,408 / 14,224` | **`5,054 / 18,453 / 18,254 / 17,331 / 14,946`** | **+33% P / +279–386% E/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `76 / 16 / 16 / 0%` | `77 / 76 / 75 / 75%` | **`78 / 77 / 76 / 76%`** (`+2/+23/+24/+5%` OC) | **+2/+61/+60/+76%** |
| **Spirit (Res / Tot / Unres) & Charms (`Sacred Flow`)** | `60 / 120 (60)` / `0/3` | `195 / 220 (25)` / `0/3` | **`195 / 220 (25)` / `0/3` (`+120` Sacred Flow)** | Exact `CharmLimit=3` |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `0` / `5` | `0` / `0` / `5` | **`0` / `0` / `5`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~18-25 Div)` | **`High Endgame (~45-60 Div)`** | Single-set Talisman |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Brutality II` and `Wildwood Talisman`, upgrading to ilvl 78 **`Alpha Talisman`** (`Level 19 Maul`, `16%` Block, `Greater Iron Rune` + `Fenumus' Rune of Agony`) and clean 6-link `Furious Slam` (`Concentrated Area`, `Heavy Swing`, `Heft`, `Chaos Attunement`, `Rapid Attacks II`); allocated **`Blood Magic [51749]`**, `Heavy Armour [59589]`, `Desensitisation [28267]`, and dual `Ruby` jewels (`[57242]`, `[38615]`); anointed `{enchant}Allocates Greatsword`; added `Fury of the Mountain`, `Rampage` (Q0), `Time of Need`, `Arctic Armour` (Lv 10), and `Vitality II` + `Precision II` on `Overwhelming Presence`; socketed `Legacy of Blackbraid` + `The Greatwolf's Rune of Claws` — jumping Pinnacle sustained DPS from `1.4k` (`17.44%` Mana trap) to **`141,107.6`** (`100.0%` Blood Magic sustain, `0` warnings, `77/76/75/75%` resists).
- **V2 -> V3:** Upgraded all slots to ilvl 82 native `Crafted: true` rares: **`Maji Alpha Claw`** (`Alpha Talisman`, **`1,062.4` pDPS**, `14.85%` crit, `+5` Melee, `Level 20 Maul`, `Farrul's Rune of the Hunt` + `Fenumus' Rune of Agony`), **`Sacred Maji Carapace`** (`Ornate Plate`, `2,014` Armour, `Legacy of Blackbraid` + `Soul Core of Ticaba`), **`Apocalypse Greathelm`** (`Imperial Greathelm`, `1,414` Armour, `Perfect Body Rune`), **`Ursine Slam Mitts`** (`Massive Mitts`, `+2` Melee, `The Greatwolf's Rune of Claws`), **`Rampage Striders`** (`Tasalian Greaves`, `35%` MS, `Farrul's Rune of the Chase`), **`Maji Totem Pendant`** (`Bloodstone Amulet`, `+3` Melee, `Allocates Greatsword`), `Biostatic Ring` (`+1%` All Max Res, `+33` Int) + `Ruby Ring` (`+25%` Fire Res, `+33` Int), `Heavy Belt` (`Has 3 Charm Slot`, `0` charms equipped), and two 4-mod ilvl 82 `Ruby` jewels (`[57242]`, `[38615]`) — lifting unconditional Pinnacle sustained DPS to **`214,564.7`** (`338,938.5` SS2 Enraged), overcapping resists at **`78/77/76/76%`**, and raising Max Hits to **`5,054` Phys / `18,453` Fire / `18,254` Cold / `17,331` Light / `14,946` Chaos** with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 4.8 | 7.2 | **7.3** | Clean 0-warning, 0-invariant 7-loadout progression (`L1 Maul` -> `L25 Furious Slam + Herald of Ash` -> `L45 Wisdom of the Maji + Sacred Flow + 3-Charm-Slot Double Belt w/ 0 charms + 75/75/75% ele res` -> `L65 Blood Magic + Turning of the Seasons + 100% sustain + 76/75/75/75% res` -> `L75/L80/L90 Bringer of the Apocalypse + Alpha Talisman`); docked within `7.0–7.7` for Act 2/Act 4 pre-Blood-Magic Mana flask reliance (`30.3%`/`48.1%`) and transitional `68–69%` L75/L80 Chaos/Fire res before L90 caps at `78/77/76/76%`. |
| `map_clear_qol` | 5.0 | 7.0 | **7.2** | Bear slam AoE (`Furious Slam` + `Rampage` charge-slam + `Fury of the Mountain` fissures with `+2` Fissure Limit from `The Greatwolf's Rune of Claws`) paired with `Herald of Ash` (`Magnified Area II`) overkill burns and `1.33x` MS clears maps briskly; melee slam cadence (`1.635/s`) grounds it cleanly inside `7.0–7.5`. |
| `sustained_boss_dps` | 3.5 | 7.5 | **7.9** | **`214,564.7`** honest Uncursed Pinnacle sustained DPS (`217,793.6` Std Boss) on unconditional `SS1 (Base)` `Furious Slam` at verified `100.0%` Blood Magic sustain (`448.3/s` vs `353.2/s`, `+95.1/s` surplus), with `SS2 (Enraged)` burst hitting **`338,938.5`** Pinnacle DPS and `Maul` (`201,540.5`), `Rampage` (`101,109.7`), and `Fury of the Mountain` (`58,132.1`) backing up every phase; grounded at `7.9` for melee slam uptime positioning. |
| `survivability_recovery` | 4.4 | 7.3 | **7.6** | `3,584` Life, `20,626` Armour (`68%` PDR), `16%` 2H Block (`Alpha Talisman`), overcapped **`78/77/76/76%`** Max Res, **`5,054` Phys / `18,453` Fire / `18,254` Cold / `17,331` Light / `14,946` Chaos** Pinnacle Max Hits, `-75%` Enemy Crit Bonus (`Soul Core of Ticaba` + `Desensitisation`), `448.3/s` passive Life Regen + `Time of Need` + `Cannibalism I`, and `Arctic Armour`; grounded at `7.6` (`7.5–7.9` band) for `Armour-to-Elemental` hit-size scaling and zero ailment Charms under `Sacred Flow`. |
| `budget_progression` | 6.8 | 7.0 | **6.5** | Single-weapon-set progression with zero chase uniques and a `141.1k` V2 bridge, while V3 crafts full ilvl 82 6-affix rares (`1,062.4` pDPS `+5` Melee `Alpha Talisman`, `Farrul's Rune of the Hunt`, `Fenumus' Rune of Agony`, `Legacy of Blackbraid`, `Soul Core of Ticaba`, `The Greatwolf's Rune of Claws`, `Farrul's Rune of the Chase`, `Perfect Body Rune`, `Biostatic Ring`, and two 4-mod `Ruby` jewels — `~45–60 Div`). |
| `pob2_accuracy` | 6.2 | 7.2 | **7.1** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / `62/62` `Crafted: true` legal gear (`0` `runeExtras`, `0` blank gems, `0` unparsed passives across all 8 Shaman ascendancy pts & 24 tree notables), docked `-1.9` for the 4 unmapped `Bringer of the Apocalypse` `Tree:28745` skill stats (`Apocalypse`, `Hailstorm`, `Meteor`, `Crash Lightning`) and `Armour-to-Elemental` caveat. |
| **`overall` (mean)** | **5.12** | **7.20** | **7.27** | **Zero-warning, Blood Magic, Sacred Flow (`+120` Spirit) & Bonded-Rune Alpha Talisman Bear Shaman.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / Armour (`PDR`) / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 19.0 / 0.6 | 19.0 / 0.6 | `50 / 20 (40%) / 0%` | 0 / 0 / 0 / 0 | 51 / 50 / 50 / 50 / 50 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 123.7 / 20.4 | 407.8 / 67.2 | `1,059 / 1,225 (88%) / 0%` | 72 / 67 / 47 / 0 | 1,174 / 3,887 / 3,311 / 2,093 / 1,062 | 30 / 30 | `0/2` (`Plate Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 1,729.7 / 1,064.3 | 3,598.0 / 2,214.0 | `2,121 / 3,980 (90%) / 0%` | 75 / 75 / 75 / 48 | 2,469 / 8,789 / 8,789 / 8,789 / 4,085 | 120 / 180 | `0/3` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 22,364.6 / 20,660.5 | 22,364.6 / 20,660.5 | `2,772 / 11,433 (80%) / 0%` | 76 / 75 / 75 / 75 | 3,648 / 13,261 / 13,049 / 12,790 / 11,100 | 195 / 220 | `0/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 126,406.9 / 122,133.5 | 126,406.9 / 122,133.5 | `3,287 / 12,719 (76%) / 16%` | 78 / 76 / 76 / 69 | 4,273 / 17,232 / 16,245 / 15,962 / 10,613 | 195 / 220 | `0/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 177,642.6 / 174,458.2 | 177,642.6 / 174,458.2 | `3,388 / 15,400 (77%) / 16%` | 68 / 76 / 76 / 69 | 4,544 / 13,577 / 17,574 / 17,258 / 10,939 | 195 / 220 | `0/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 217,793.6 / **214,564.7** | 217,793.6 / **214,564.7** | **`3,584 / 20,626 (68%) / 16%`** | **78 / 77 / 76 / 76** | **5,054 / 18,453 / 18,254 / 17,331 / 14,946** | **195 / 220** | **`0/3` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit (`Sacred Flow [16204]` + `[B5]` Belt):** `Str 241 / 157`, `Dex 22 / 20`, `Int 87 / 86` (`0` warnings across all 7 loadouts); `Heavy Belt` carries `Has 3 Charm Slot` (`<ModRange id="1" range="1"/>`, live `CharmLimit == 3`) with **`0` charms equipped**, delivering exact **`+120` Spirit** from `Sacred Flow [16204]` (`100` campaign + `120` Sacred Flow = **`220` Spirit**, `195` reserved, **`25` unreserved**).
- **Sustain (`Blood Magic [51749]`):** `LifeCost = 216` x `1.6352/s` = **`353.2/s` continuous `Furious Slam` Life expenditure** vs **`448.3/s` passive Life Regeneration** (`+95.1/s` net surplus, `100.0%` verified sustain, `Mana = 0`), reinforced by `Time of Need` and `Cannibalism I`.
- **StatSet & Secondary Skill Parity (`L90 Endgame`, Pinnacle):**
  - `Furious Slam` **SS1 (`Base`, headline)**: **`214,564.7`** Pinnacle DPS (`129,241.3` AvgDmg, `1.6352/s`, `100%` Hit, `30.89%` Crit x `4.81` Mult; Std Boss: `217,793.6`).
  - `Furious Slam` **SS2 (`Enraged`, 10 Rage burst, disclosed separately)**: **`338,938.5`** Pinnacle DPS (`203,724.3` AvgDmg at `1.6352/s`).
  - `Maul` (Talisman-granted `Level 20 Maul` + `Rapid Attacks II` + `Rage III` + `Heft`): **`201,540.5`** Pinnacle DPS (`71,964.4` AvgDmg at `2.752/s`, `100%` Hit).
  - `Rampage` (Q0, 4-link): **`101,109.7`** Pinnacle DPS (`101,109.7` AvgDmg at `1.8144/s`, `100%` Hit).
  - `Fury of the Mountain` (Q20, 4-link): **`58,132.1`** Pinnacle DPS (`32,020.4` AvgDmg at `1.5904/s`, `100%` Hit).
- **Exact L90 Item & Bonded Rune Audit (`62/62` `Crafted: true`, `4/4` `{enchant}Allocates Greatsword`, `0` `runeExtras`, `0` blank `<Gem>` slots across `174` total gems):**
  - `Weapon 1`: **`Maji Alpha Claw`** (`Alpha Talisman`, ilvl 82, Q20, 2S: `Farrul's Rune of the Hunt` [`limit=1`, `Bonded: +1` Attack Skills, `50%` Attack Dmg vs Rare/Unique] + `Fenumus' Rune of Agony` [`Bonded: 8%` Extra Phys, `13%` Extra Chaos], `Grants Skill: Level 20 Maul`, `+16%` Block, **`1,062.4` pDPS**, `1.60` APS, `14.85%` Crit; `257%` Phys, `49–83` flat Phys, `+198` Acc, `28%` AS, `+5` Melee, `65%` local Crit). `Weapon 2`: `EMPTY`.
  - `Body Armour`: **`Sacred Maji Carapace`** (`Ornate Plate`, ilvl 82, Q20, 2S: `Legacy of Blackbraid` [sole `Legacy` rune, `+50%` Armour-to-Ele, `Bonded: +15%` All Ele Res] + `Soul Core of Ticaba` [`-50%` Enemy Crit Bonus], `2%` Life Regen implicit, `2,014` Armour; `+307` Armour, `109%` Armour, `+248` Life, `45%` Fire Res, `49%` Armour-to-Ele, `35.7/s` Life Regen).
  - `Helmet`: **`Apocalypse Greathelm`** (`Imperial Greathelm`, ilvl 82, Q20, 1S: `Perfect Body Rune` [`+90` Life, `Bonded: +20` Life, `+20` Mana], `1,414` Armour; `+218` Armour, `99%` Armour, `+177` Life, `34%` Crit, `45%` Cold Res, `43%` Armour-to-Ele).
  - `Gloves`: **`Ursine Slam Mitts`** (`Massive Mitts`, ilvl 82, Q20, 1S: `The Greatwolf's Rune of Claws` [`5–12` Phys to Attacks, `Bonded: +2` Fissure Limit], `224` Armour; `18–31` Phys, `29–44` Fire, `+157` Life, `+2` Melee, `34%` Crit, `16%` AS).
  - `Boots`: **`Rampage Striders`** (`Tasalian Greaves`, ilvl 82, Q20, 1S: `Farrul's Rune of the Chase` [`5%` MS, `Bonded: 10%` CDR], `669` Armour; `35%` MS, `99%` Armour, `+157` Life, `45%` Light Res, `45%` Cold Res, `27%` Chaos Res).
  - `Amulet`: **`Maji Totem Pendant`** (`Bloodstone Amulet`, ilvl 82, `+35` Life implicit, `{enchant}Allocates Greatsword`; `+157` Life, `8%` inc Life, `50%` Armour, `+3` Melee, `40%` Crit, `39%` Crit Dmg Bonus).
  - `Ring 1` (`Biostatic Ring`, `+1%` All Max Res, `+33` Int), `Ring 2` (`Ruby Ring`, `+25%` Fire Res, `+33` Int), `Belt` (`Heavy Belt`, `Has 3 Charm Slot`, `25%` Stun Threshold, `0` Charms equipped), `Jewel 57242` (`Ruby`: `14%` Shapeshift Dmg, `12%` Melee Dmg, `17%` Crit Dmg Bonus, `+1%` Max Fire Res), `Jewel 38615` (`Ruby`: `14%` Shapeshift Dmg, `12%` Melee Dmg, `17%` Crit Dmg Bonus, `9%` Life Regen Rate), `Ultimate Life Flask`, `Ultimate Mana Flask`.
- **Active Notables & Keystones Verified Live:** Ascendancy (`Wisdom of the Maji [42253]`, `Sacred Flow [16204]`, `Turning of the Seasons [62523]`, `Bringer of the Apocalypse [28745]`), Keystones (`Blood Magic [51749]`), Anoint (`Allocates Greatsword`), and 24 Active Tree Notables (`Barbaric Strength`, `Bastion of the Forest`, `Bestial Rage`, `Blood of the Wolf`, `Brutal`, `Desensitisation`, `Grounded in the Earth`, `Guardian of the Wilds`, `Heavy Armour`, `Hide of the Bear`, `Insulating Hide`, `Molten Claw`, `Nimble Strength`, `Piercing Claw`, `Primal Spirit`, `Prism Guard`, `Relentless`, `Resilient Soul`, `Sharpened Claw`, `Smash`, `Spirit of the Wolf`, `Sturdy Metal`, `Thickened Arteries`, `Unbending`).

---

## Ledger Entry JSON

```json
{
  "slug": "furious_slam_maji_bear_shaman",
  "name": "Furious Slam Maji Bear Shaman",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/druid/shaman/furious_slam_maji_bear_shaman.xml",
  "reportPath": "docs/gauntlet/builds/druid/shaman/furious_slam_maji_bear_shaman_report.md",
  "primarySkill": "Furious Slam",
  "weaponSetup": "2H Talisman (Alpha Talisman)",
  "researchLinks": [
    "https://poe2db.tw/us/Shaman",
    "https://poe2db.tw/us/Wisdom_of_the_Maji",
    "https://poe2db.tw/us/Sacred_Flow",
    "https://poe2db.tw/us/Turning_of_the_Seasons",
    "https://poe2db.tw/us/Bringer_of_the_Apocalypse",
    "https://poe2db.tw/us/Furious_Slam",
    "https://poe2db.tw/us/Fury_of_the_Mountain",
    "https://poe2db.tw/us/Rampage",
    "https://poe2db.tw/us/Maul",
    "https://poe2db.tw/us/Alpha_Talisman",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/druid-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+shaman+bear+furious+slam+talisman+build+guide"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Apocalypse",
    "unmapped_skill_stat: Hailstorm",
    "unmapped_skill_stat: Meteor",
    "unmapped_skill_stat: Crash Lightning",
    "defence_or_companion_caveat: Armour-to-Elemental"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 4.8,
        "map_clear_qol": 5.0,
        "sustained_boss_dps": 3.5,
        "survivability_recovery": 4.4,
        "budget_progression": 6.8,
        "pob2_accuracy": 6.2,
        "overall": 5.12
      },
      "sustainedDps": 1423.4,
      "burstDps": 8160.0,
      "life": 3072,
      "es": 6,
      "maxHits": {
        "phys": 3810,
        "fire": 12613,
        "cold": 4576,
        "lightning": 4576,
        "chaos": 3075
      },
      "resists": {
        "fire": 76,
        "cold": 16,
        "lightning": 16,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.3,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.2,
        "overall": 7.2
      },
      "sustainedDps": 141107.6,
      "burstDps": 141107.6,
      "life": 3553,
      "es": 6,
      "maxHits": {
        "phys": 4753,
        "fire": 16415,
        "cold": 16227,
        "lightning": 15408,
        "chaos": 14224
      },
      "resists": {
        "fire": 77,
        "cold": 76,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~18-25 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.9,
        "survivability_recovery": 7.6,
        "budget_progression": 6.5,
        "pob2_accuracy": 7.1,
        "overall": 7.27
      },
      "sustainedDps": 214564.7,
      "burstDps": 214564.7,
      "life": 3584,
      "es": 6,
      "maxHits": {
        "phys": 5054,
        "fire": 18453,
        "cold": 18254,
        "lightning": 17331,
        "chaos": 14946
      },
      "resists": {
        "fire": 78,
        "cold": 77,
        "lightning": 76,
        "chaos": 76
      },
      "budget": "High Endgame (~45-60 Div)"
    }
  }
}
```
