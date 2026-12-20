# 3-Ring Cold Crit Ice Shot & Herald of Ice Bow Ritualist (Huntress — Ritualist)

## Overview

- **Class / Ascendancy:** Huntress — Ritualist (`Reduced Resistances [17058]` [`-20% to all Elemental Resistances`] -> `Unfurled Finger [34785]` [`+1 Ring Slot`] -> `Attributes [3223]` [`3%`] -> `Mystic Attunement [7068]` [`+25%` bonuses from Equipped Rings 1–3 & Amulet] -> `Charm Charges [60859]` [`15%`] -> `Intricate Sigils [4891]` [`+1 Charm Slot`, `20% more Charm Charges gained`] -> `Movement Speed [22661]` [`3%`] -> `As the Whispers Demand [30233]` [`Grants Skill: Ritual Sacrifice`])
- **Primary Skill & Loop:** Ranged Cold Critical Bow **`Ice Shot`** (Level 20 Q20 scaled to **Level 28** via `+4` Projectile Skills `Fanatic Bow`, `+1` Projectile Skills `Visceral Quiver`, and `+3` Projectile Skills `Solar Amulet`; 6-link: `Deliberation`, `Elemental Armament II`, `Heavy Projectiles II`, `Cold Attunement`, `Rapid Attacks II`; `80%` Physical converted to Cold, `50% more` Chill Magnitude, `25% more` Freeze Buildup) paired with **`Freezing Salvo`** (5-link boss burst skill, `includeInFullDPS="false"`: `Elemental Armament II`, `Cold Attunement`, `Deliberation`, `Heavy Projectiles II` — **`82,048.6`** Uncursed Pinnacle DPS / `30,847.7` AverageDamage at `2.66`/s), **`Herald of Ice`** (L20 Q20, `Concentrated Area`, `Precision I` — Cold shatter explosion chains + `40%` increased Cold Damage from `Coming Calamity [28044]`), **`Wind Dancer`** (L20 Q20, `Clarity II`, `Maim` — maintained in `combat.lua` with a martial weapon equipped), **`Ghost Dance`** (L20 Q20, `Vitality I` — ES recovery on hit from Evasion), ascendancy-granted **`Ritual Sacrifice`** (`Tree:30233` — steals rare monster modifiers during mapping), weapon-granted **`Bow Shot`** (`Rapid Attacks I`, serialized via PoB2's native `removed="true"` cache for `0` warnings and `0` `unsupported_default_attack` invariants across all 7 loadouts), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed).
- **3-Ring `Mystic Attunement` & `+70%` Quiver Crit Engine:** Allocating `Unfurled Finger [34785]` through the `-20%` Elemental Resistance penalty small node (`[17058] Reduced Resistances`) rather than `[58574] Reduced Mana` (`30% reduced maximum Mana`, which broke V1 passive sustain) or `[42017] Reduced Spirit` (`25% reduced Spirit`, which locks out persistent Spirit buffs) unlocks **Ring 3** (`Unfurled Frost Signet`, `Amethyst Ring`), while `Mystic Attunement [7068]` applies **`+25%` increased bonuses** live across `Ring 1`, `Ring 2`, `Ring 3`, and `Amulet`. Live A/B unequip verification in `PobEngine` confirms **`Ring 3` alone contributes `+16,441.7` Pinnacle DPS** (`198,386.3 -> 214,828.0`), **`+232` Life**, **`+35.7/s` Mana Regeneration**, **`+55%` Lightning Resistance**, and **`+12%` Chaos Resistance**. Combined with **`+70%` increased bonuses gained from Equipped Quiver** (`Master Fletching [30341]` `20%` + `Wrapped Quiver [30132]` `20%` + four `6%` `Quiver Effect` small nodes `[1020, 12498, 54631, 61356]` = `24%` + `Frost Emerald I [32671]` `6%`) on `Ritual Quiver` (`Visceral Quiver`, `25%` Attack Crit implicit + `38%` Attack Crit explicit), the build reaches **`34.34%` Crit Chance x `2.81x` Crit Multiplier** (`81,029.9` AvgDmg at `2.65` APS, `100%` Accuracy) and **`174.5/s` passive Mana Regeneration** (`0/s` degen) against **`135.2/s` continuous `Ice Shot` Mana expenditure** (`51` Mana/attack) for **`+39.3/s` net passive Mana surplus (`100.0%` unconditional sustain, zero flasks, `0` `LifeCost`)**.
- **Defensive Identity:** Layered **`2,501` Life + `3,163` Energy Shield** hybrid shell (`Spectral Ward [34324]` Body Evasion -> ES + `Subterfuge Mask [55193]` Helmet ES -> Evasion + `Mindful Awareness` + `First Principle of the Hollow` + `Pure Energy` + `Dampening Shield` + `Insightfulness`), **`11,381` Evasion (`55%` Evade Chance)**, **`2,959` Deflection Rating (`22%` Deflect Chance)**, **`Ghost Dance`**, **`395.4/s` ES Recharge** (`4.0s` delay), **`25.0/s` passive Life Regeneration** (`LifeRecoveryRateMod = 1.0`, `0` Life degen), capped **`76% / 76% / 76% / 76%`** All Max Resistances (`+41 / +46 / +46 / +56%` overcap at `L90 Endgame`, lifted to `76%` Fire/Cold/Lightning/Chaos via `Hoarfrost Seal` [`Biostatic Ring`, `+1% to all maximum Resistances` implicit]), delivering **`5,664` Physical / `20,978` Elemental / `17,010` Chaos** live Pinnacle Maximum Hits, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Dampening Shield`** ES-to-Stun/Ailment threshold, **`Intricate Sigils [4891]`** (`+1 Charm Slot` + `20% more Charm Charges gained`) upgrading `Sigil Heavy Belt` (`Heavy Belt`, `Has 2 Charm Slot` & `25% increased Stun Threshold` implicits) to **`3/3` active Charms** (`Thawing`, `Staunching`, `Amethyst`), Freeze/Chill crowd control, and **`1.426x` effective movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/huntress/ritualist/ice_shot_three_ring_crit_ritualist.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Huntress Ritualist Cold Bow / `Ice Shot` + `Herald of Ice` 3-ring jewellery-scaling builds, PoE2DB mechanics verification, and community gameplay showcases (including SiahZ's Cold Bow Ritualist and KaidGames' Ice Shot Huntress/Ritualist frameworks):

- [PoE2DB — Ritualist Ascendancy](https://poe2db.tw/us/Ritualist)
- [PoE2DB — Unfurled Finger](https://poe2db.tw/us/Unfurled_Finger)
- [PoE2DB — Mystic Attunement](https://poe2db.tw/us/Mystic_Attunement)
- [PoE2DB — Intricate Sigils](https://poe2db.tw/us/Intricate_Sigils)
- [PoE2DB — As the Whispers Demand](https://poe2db.tw/us/As_the_Whispers_Demand)
- [PoE2DB — Ice Shot](https://poe2db.tw/us/Ice_Shot)
- [PoE2DB — Herald of Ice](https://poe2db.tw/us/Herald_of_Ice)
- [PoE2DB — Freezing Salvo](https://poe2db.tw/us/Freezing_Salvo)
- [Mobalytics — PoE2 Huntress Builds Hub](https://mobalytics.gg/poe-2/huntress-builds)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Cold Bow Ritualist Ice Shot Showcases](https://www.youtube.com/results?search_query=poe2+cold+bow+ritualist+ice+shot)

### Gameplay-Driven Reconsiderations

1. **Choosing `[17058] Reduced Resistances` (`-20%` Ele Res) Over `[58574] Reduced Mana` & `[42017] Reduced Spirit`:** Naive V1 took `[58574] Reduced Mana` (`30% reduced maximum Mana`), starving Mana down to `450` (`24.3/s` regen vs `83.8/s` `Ice Shot` cost = **`29.0%` uptime**). Because a 3-ring `Mystic Attunement` (`+25%`) setup easily overcaps Elemental Resistances (`+41 / +46 / +46 / +56%` at `L90 Endgame`) while every point of Mana and Spirit is tightly budgeted (`132/178` Spirit, `864` Mana), swapping to `[17058] Reduced Resistances` unlocked **`100.0%` passive Mana sustain** (`174.5/s` vs `135.2/s` cost, `+39.3/s` surplus) with zero flask reliance.
2. **Purging the `Elemental Focus` Freeze-Lock Trap & Scaling `+70%` Quiver + 3-Ring Crit:** V1 socketed `Elemental Focus` on `Ice Shot`, disabling Chill and Freeze — killing `Herald of Ice` shatter chains, `Essence of the Mountain` Freeze Buildup, and `Harness the Elements`. Replacing `Elemental Focus` with `Cold Attunement` + `Deliberation` + `Heavy Projectiles II` + `Elemental Armament II` + `Rapid Attacks II`, stacking **`+70%` Quiver Effect** on a Crit `Visceral Quiver` (`25%` implicit + `38%` explicit), and scaling flat Phys/Cold + `% Cold Damage` across three `Mystic Attunement`-amplified rings (`Kinetic Ring` + `Biostatic Ring` + `Amethyst Ring`) vaulted Uncursed Pinnacle sustained DPS from `3,169.1` to **`214,828.0`** (`+6,678.8%`) while keeping full Freeze/Chill and `Herald of Ice` shatter synergy intact.
3. **Pruning Dead `Intense Dose` & Overkill `86%` Cold Penetration (`Exposed to the Cosmos`):** Auditing our intermediate L90 tree flagged `[46182] Intense Dose` (dead flask notable) and overkill `86%` Cold Penetration (`36%` wasted above Pinnacle's `50%` Cold Resistance cap because Penetration cannot push below `0%`). Cutting both in favor of `Precision Salvo [19337]`, `Harness the Elements [12611]`, and a second jewel socket (`[31683] Frost Sapphire I`) trimmed Cold Penetration to a crisp **`62%`** (`Piercing Ice [9421]` `15%` + `Storm Swell [336]` `15%` + `Storm Surge [61921]` `8%` + four `6%` small nodes `[4806, 28086, 54557, 57088]` = `24%`), zeroed dead notables across all 23 allocated tree notables, and lifted `Ice Shot` Pinnacle DPS from `199.2k` to **`214,828.0`**.
4. **Honest 4th Ascendancy Notable Choice (`As the Whispers Demand` vs Broken Traps):** Live PoB2 `v0.26.0` inspection confirmed `Corrupted Lifeforce [37046]` (`15% MORE` mis-parsed onto `Blood Boil` only + `empty_base_flags`), `Devotion to the King [38813]` (unparsed), and `Mind Phylacteries [18280]` (unparsed) are poor mechanical fits for a non-Bleed Cold Bow build. Taking **`As the Whispers Demand [30233]`** (`Grants Skill: Ritual Sacrifice`, via `[22661]` `+3%` Movement Speed) provides real mapping momentum by stealing rare monster mods while honestly keeping stolen mods uncredited in boss `FullDPS` and transparently logging `unmapped_skill_stat: Ritual Sacrifice`.
5. **`Intricate Sigils` Active 3-Charm Synergy & Strict Crafting Legality:** Pairing `Intricate Sigils [4891]` (`+1 Charm Slot`, `20% more Charm Charges gained`) with a `Has 2 Charm Slot` `Heavy Belt` (`Sigil Heavy Belt`, `25% increased Stun Threshold` implicit) cleanly unlocks Charm Slot 3 (`2 + 1 = 3` at `L75–L90`, while `L25–L65` stay at `2/2` pre-`Intricate Sigils` and `L1` stays at `0/0`) with **`0` `charm_slot_overflow`** across all 7 loadouts. Every rare gear piece and jewel is natively `Crafted: true` via `POBMCP.pools` / `craft_item`, respects non-corrupted Artificer socket caps (`2` for 2H `Fanatic Bow` & `Slipstrike Vest`, `1` for Helmet/Gloves/Boots, `0` for `Visceral Quiver`/Jewellery/Jewels/Charms), uses clean `0` non-charm `mod.extra` bases, and keeps `Bow Shot` natively supported via PoB2's `removed="true"` cache.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Three of four allocated Ritualist Ascendancy notables (`Unfurled Finger`, `Mystic Attunement`, `Intricate Sigils`), all 23 active passive-tree notables, `Ice Shot`, `Freezing Salvo`, `Herald of Ice`, `Wind Dancer`, `Ghost Dance`, and all supports parse 100% cleanly (`0` `empty_base_flags`, `0` `unparsed_passive`, `0` `penetration_floor_caveat`), leaving **2 `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Ritual Sacrifice` (`Tree:30233`) | Two internal tree-granted skill stats (`head_hunt_%_life_to_remove_on_self_stab`, `action_attack_or_cast_time_uses_animation_length`) are unmapped in PoB2 `v0.26.0`, and stolen rare monster modifiers are unmodeled in PoB2. Mapping clear benefits significantly from stolen rare mods; boss headline DPS remains conservatively unbuffed. |
| `defence_or_companion_caveat` | `Deflection` (`2,959` rating / `22%` chance) | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection from Maximum Hit Taken below `100%`. Live-game effective hit mitigation against deflected attacks is stronger than raw MaxHit rows show. |

*(Note: Secondary **`Freezing Salvo`** 5-link boss burst [`82,048.6` Uncursed Pinnacle DPS], **`Herald of Ice`** shatter explosions, and stolen **`Ritual Sacrifice`** rare modifiers are conservatively excluded from headline `FullDPS` / `combat_report` for strict honesty.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, Cursed Pinnacle DPS, and secondary `Freezing Salvo` DPS separated cleanly). Zero fake config toggles, zero unchecked Shock/Freeze/charge checkboxes, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Ice Shot`)** *(Std Boss)* | `3,169.1` *(3,932.5)* | `100,026.4` *(100,285.9)* | **`214,828.0`** *(215,554.7)* | **+6,678.8%** |
| **Pinnacle Burst DPS (`Ice Shot`)** *(Cursed Pin `Ele Weak`)* | `10,926.7` *(n/a)* | `100,026.4` *(100,026.4)* | **`214,828.0`** *(215,404.9 — `62%` Cold Pen already caps Cold; `+576.9` from `Wild Storm` Extra Light)* | **+1,866.1%** |
| **Secondary Skill (`Freezing Salvo` 5L)** | Unlinked starter | `38,545.7` Pin DPS (`15,164.7` AvgDmg) | **`82,048.6` Pin DPS** (`30,847.7` AvgDmg, `82,270.4` Cursed, excl. from `FullDPS`) | Dedicated boss burst |
| **Sustained Uptime (Passive Mana)** | `29.0%` (`24.3/s` vs `83.8/s` `Reduced Mana` trap) | `100.0%` (`178.1/s` vs `122.1/s`, `+56.0/s`) | **`100.0%`** (`174.5/s` vs `135.2/s`, **`+39.3/s` net**, `0/s` degen) | **+71.0 pp** |
| **Attack Speed / Crit / AvgDmg / Acc** | `2.46/s` / `6.25%` x `2.00` / `4,434.2` / `100%` | `2.54/s` / `25.84%` x `2.16` / `39,330.6` / `100%` | **`2.65/s` / `34.34%` x `2.81` / `81,029.9` / `100%`** | **+5.5x Crit + 18.3x Hit** |
| **Life / Energy Shield / Mana** | `2,767 / 0 / 450` | `3,063 / 2,816 / 858` | **`2,501 / 3,163 / 864`** (`+25.0/s` Life Regen) | **+3,163 ES** |
| **Evasion / Deflection / MS** | `10,566` (`53%`) / `4,755` (`32%`) / `1.426x` | `10,808` (`53%`) / `2,378` (`18%`) / `1.329x` | **`11,381` (`55%`) / `2,959` (`22%`) / `1.426x`** | **+55% EV + Ghost Dance** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `2,767 / 9,882 / 5,765 / 5,765 / 2,767` | `5,879 / 20,996 / 20,996 / 20,996 / 17,884` | **`5,664 / 20,978 / 20,978 / 20,978 / 17,010`** | **+105% Phys / +112–515% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 55 / 55 / 0%` | `75 / 75 / 75 / 75%` (`+20/+25/+25/+35%`) | **`76 / 76 / 76 / 76%`** (`+41/+46/+46/+56%` OC, `Biostatic Ring`) | **+1/+21/+21/+76%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 177 (117)` | `132 / 177 (45)` | **`132 / 178 (46)`** (`Herald of Ice`+`Wind Dancer`+`Ghost Dance`) | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `2` | `0` / `2` | **`0` / `2`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~40-55 Div)`** | Single-set Bow+Quiver |

### What Changed Between Iterations

- **V1 -> V2:** Replaced `[58574] Reduced Mana` with `[17058] Reduced Resistances` (`-20%` Ele Res); purged `Elemental Focus` freeze-lock trap on `Ice Shot` and assembled the proper 6-link (`Deliberation`, `Elemental Armament II`, `Heavy Projectiles II`, `Cold Attunement`, `Rapid Attacks II`); added `Freezing Salvo` 5L (`38.5k` Pin DPS), `Wind Dancer` (`Clarity II`, `Maim`), `Ghost Dance` (`Vitality I`), and `Herald of Ice` (`Concentrated Area`, `Precision I`); routed `Spectral Ward` + `Subterfuge Mask` EV/ES layering, `Master Fletching` + `Wrapped Quiver` (`+64%` Quiver Effect), `Piercing Ice` + `Storm Swell` + `Storm Surge` Cold Penetration, and `Conservative Casting` + `Efficient Casting` Mana sustain; upgraded to ilvl 76 `Fanatic Bow`, `Visceral Quiver`, `Slipstrike Vest`, `Ancestral Tiara`, `Solar Amulet`, and three Mana-Regen/flat-damage rings — surging Pinnacle sustained DPS from `3.2k` (`29.0%` uptime) to `100.0k` (`100.0%` uptime) with capped `75/75/75/75%` resistances and `5,879` Phys / `20,996` Ele Max Hits.
- **V2 -> V3:** Purged dead `Intense Dose` and overkill `Exposed to the Cosmos`, routing `Precision Salvo [19337]`, `Harness the Elements [12611]`, and a second jewel socket (`[31683] Frost Sapphire I`, paired with `[32671] Frost Emerald I` pushing Quiver Effect to `+70%`); anointed **`Allocates Wild Storm`** (`4%` Extra Lightning); upgraded all slots to native `Crafted: true` ilvl 82 endgame rares: `Frostbite Fanatic Bow` (`Fanatic Bow`, `178%` Phys, `37-63` Phys, `80-121` Cold, `+4` Proj, `65%` Crit, `19%` AS, `2x Perfect Iron Rune`), `Ritual Quiver` (`Visceral Quiver`, `25%` implicit + `38%` Attack Crit, `+1` Proj, `44%` Bow Dmg, `16%` AS), `Frostwind Shroud` (`Slipstrike Vest`, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Hoarfrost Crown` (`Ancestral Tiara`, `33%` Crit, `Perfect Iron Rune`), `Rimebind Bracers` (`Polished Bracers`, `33%` Crit, `16%` AS, `Perfect Body Rune`), `Froststride Boots` (`Drakeskin Boots`, `35%` MS, `Farrul's Rune of the Chase`), `Ritual Froststone` (`Solar Amulet`, `+13` Spirit implicit, `+3` Proj, `39%` Crit, `38%` Crit Bonus), 3-Ring suite (`Glacial Band` `Kinetic Ring` + `Hoarfrost Seal` `Biostatic Ring` [`+1%` All Max Res] + `Unfurled Frost Signet` `Amethyst Ring`), and `Sigil Heavy Belt` (`Heavy Belt`, `Has 2 Charm Slot` + `Intricate Sigils` = `3/3` Charms) — reaching **`214,828.0`** Uncursed Pinnacle sustained DPS (`+114.8%` over V2), **`82,048.6`** `Freezing Salvo` burst, **`76/76/76/76%`** All Max Resists, and `0` warnings / `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.5** | Smooth 0-warning, 0-invariant monotone curve (`L1 Lightning Arrow` -> `L25 Ice Shot + Herald of Ice` -> `L45 3-Ring Unfurled Finger + Wind Dancer` -> `L65 Mystic Attunement + Freezing Salvo + Ghost Dance + capped 76/76/76/76% res` -> `L75 Intricate Sigils 3/3 Charms`) with clean belt-matched Charms (`0/0 -> 2/2 -> 3/3`) and `100%` sustain from L65 onward; docked slightly for Act 4's transitional `56/56/56/24%` resists. |
| `map_clear_qol` | 5.5 | 7.7 | **8.1** | Ranged Cold projectile `Ice Shot` (`2.65` APS) fires freezing cone shards into `Herald of Ice` chain explosions at `1.426x` movement speed with `Ritual Sacrifice` rare-mod momentum and `Freezing Salvo` on demand; cleanly earns the entry tier of the `8.0–8.5` ranged screen-clear band without inflating into peak auto-bomber territory. |
| `sustained_boss_dps` | 3.2 | 7.5 | **8.0** | `214,828.0` honest Uncursed Pinnacle sustained DPS (`215,554.7` Std Boss) at verified `100.0%` passive Mana sustain (`174.5/s` regen vs `135.2/s` cost, `+39.3/s` surplus), `34.34%` Crit x `2.81x`, `62%` Cold Penetration flooring Pinnacle's `50%` Cold Res at `0%`, backed by `82,048.6` `Freezing Salvo` 5L burst; grounded at `8.0` just above the `40k–200k` (`7.0–7.9`) band with zero fake toggles. |
| `survivability_recovery` | 3.8 | 7.3 | **7.4** | `2,501` Life + `3,163` ES (`5,664` Phys / `20,978` Ele / `17,010` Chaos Pinnacle Max Hits), overcapped `76/76/76/76%` All Max Resistances via `Biostatic Ring`, `11,381` EV (`55%`), `2,959` Deflection (`22%`), `Ghost Dance`, `Soul Core of Ticaba`, `Dampening Shield`, `3/3` Charms, and Freeze/Chill CC; grounded at `7.4` below shield/block builds due to `0%` Block, `4.0s` ES recharge delay, and `25.0/s` base Life Regen if ES breaks. |
| `budget_progression` | 6.8 | 7.0 | **6.5** | Single weapon set (`Fanatic Bow` + `Visceral Quiver`) with zero chase uniques or Lineage supports and a strong `100.0k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares across 3 Rings (`Kinetic` + `Biostatic` + `Amethyst`), `+4` Proj Bow, `+3` Proj `Solar Amulet`, Perfect Runes, `Soul Core of Ticaba`, and two 4-mod jewels (`~40–55 Div`). |
| `pob2_accuracy` | 7.4 | 7.8 | **7.8** | `0` warnings and `0` `auditInvariants` across all 7 loadouts, `0` `empty_base_flags`, `0` `unparsed_passive`, `0` `penetration_floor_caveat`, 100% legal native `Crafted: true` gear & jewels (`0` non-charm `mod.extra`); docked `-1.2` from `9.0` for `unmapped_skill_stat: Ritual Sacrifice` + unmodeled stolen rare mods, `defence_or_companion_caveat: Deflection`, and conservative exclusion of `Freezing Salvo` / `Herald of Ice` procs from `FullDPS`. |
| **`overall` (mean)** | **5.28** | **7.42** | **7.55** | **High-DPS 3-Ring `Mystic Attunement` & `+70%` Quiver Cold Crit `Ice Shot` Ritualist.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.5 / 0.2 | 5.4 / 0.8 | `65 / 0 / 50` | 10 / 10 / 10 / 0 | 65 / 72 / 72 / 72 / 65 | 0 / 100 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 144.9 / 95.6 | 283.4 / 187.1 | `796 / 68 / 193` | 75 / 51 / 36 / 0 | 864 / 3,456 / 1,763 / 1,350 / 830 | 30 / 100 | `2/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 4,076.8 / 3,608.2 | 4,216.5 / 3,731.8 | `1,379 / 158 / 470` | 56 / 56 / 56 / 24 | 1,537 / 3,493 / 3,493 / 3,493 / 1,918 | 60 / 154 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 36,203.5 / 35,644.1 | 36,203.5 / 35,644.1 | `2,216 / 1,294 / 718` | 76 / 76 / 76 / 76 | 3,510 / 14,625 / 14,625 / 14,625 / 11,929 | 135 / 177 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 103,980.5 / 103,339.9 | 103,980.5 / 103,339.9 | `2,339 / 2,450 / 759` | 76 / 76 / 76 / 76 | 4,789 / 19,954 / 19,954 / 19,954 / 14,850 | 133 / 177 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 136,068.9 / 135,571.1 | 136,068.9 / 135,571.1 | `2,417 / 2,955 / 807` | 76 / 76 / 76 / 76 | 5,372 / 22,383 / 22,383 / 22,383 / 16,227 | 132 / 177 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 215,554.7 / **214,828.0** | 215,554.7 / **214,828.0** | **`2,501 / 3,163 / 864`** | **76 / 76 / 76 / 76** | **5,664 / 20,978 / 20,978 / 20,978 / 17,010** | **132 / 178** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 34 / 15`, `Dex 202 / 163`, `Int 156 / 115` (all item & gem requirements met cleanly).
- **Sustain (Passive Mana & Life):** `864` Max Mana; **`174.5/s` gross Mana Regeneration** (`174.5/s` `ManaRegenRecovery`, `0/s` Mana degen) vs **`135.2/s` continuous `Ice Shot` cost** (`51` Mana/attack at `2.65` APS) = **`+39.3/s` net passive Mana surplus (`100.0%` uptime)**; `LifeCost = 0`, `LifePerSecondCost = 0`, `LifePercentPerSecondCost = 0`, `LifeRegen = 25.0/s` (`LifeRegenRecovery = 25.0/s`, `LifeRecoveryRateMod = 1.0`).
- **Damage, Penetration & Curse Parity:** Level 28 `Ice Shot` (`2.65` APS, `34.34%` Crit Chance, `2.81x` Crit Multiplier, `81,029.9` AverageDamage, `100%` HitChance) deals **`214,828.0`** Uncursed Pinnacle sustained/burst DPS (`215,554.7` Standard Boss); secondary **`Freezing Salvo`** 5-link deals **`82,048.6`** Uncursed Pinnacle DPS (`30,847.7` AverageDamage at `2.66`/s, `includeInFullDPS="false"`). Tree Cold Penetration totals **`62%`** (`Piercing Ice [9421]` `15%` + `Storm Swell [336]` `15%` + `Storm Surge [61921]` `8%` + four `6%` small `Cold Penetration` nodes `[4806, 28086, 54557, 57088]` = `24%`; `0%` from supports), saturating Pinnacle's `50%` Cold Resistance at `0%` (`0` `penetration_floor_caveat`); Tree Lightning Penetration totals **`23%`** (`Storm Surge [61921]` `15%` + `Storm Swell [336]` `8%`), scaling `Wild Storm`'s `4%` Extra Lightning Damage. Toggling disabled-by-default `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) increases `Ice Shot` Pinnacle DPS from `214,828.0` to **`215,404.9`** (`+576.9` from the `Wild Storm` Extra Lightning portion because `62%` Cold Penetration already floors Cold Resistance at `0%`) and `Freezing Salvo` from `82,048.6` to **`82,270.4`**.
- **Exact L90 Implicits, Runes, 3-Ring & Quiver Scaling Audit:**
  - `Mystic Attunement [7068]` (`+25%` verified live in `ModDB` on `Ring 1`, `Ring 2`, `Ring 3`, `Amulet`); penalty node `[17058] Reduced Resistances` (`-20% to all Elemental Resistances`); live `Ring 3` (`Unfurled Frost Signet`) A/B delta: **`+16,441.7` Pinnacle DPS**, `+232` Life, `+35.7/s` Mana Regen, `+55%` Lightning Res, `+12%` Chaos Res.
  - Quiver Bonus Effect totals **`+70%`** (`Master Fletching [30341]` `20%` + `Wrapped Quiver [30132]` `20%` + four `6%` `Quiver Effect` small nodes `[1020, 12498, 54631, 61356]` = `24%` + `Frost Emerald I [32671]` `6%`).
  - Exact L90 rolled implicits, enchants, and runes: `Frostbite Fanatic Bow` (`Fanatic Bow`, 2 sockets: `2x Perfect Iron Rune` [`40% increased Physical Damage`]), `Ritual Quiver` (`Visceral Quiver`: `25% increased Critical Hit Chance for Attacks`), `Frostwind Shroud` (`Slipstrike Vest`, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba` [`Hits against you have 50% reduced Critical Damage Bonus`]), `Hoarfrost Crown` (`Ancestral Tiara`, 1 socket: `Perfect Iron Rune`), `Rimebind Bracers` (`Polished Bracers`, 1 socket: `Perfect Body Rune` [`+90 to maximum Life`]), `Froststride Boots` (`Drakeskin Boots`, 1 socket: `Farrul's Rune of the Chase` [`5% increased Movement Speed`]), `Ritual Froststone` (`Solar Amulet`: `+13 to Spirit`, enchant `Allocates Wild Storm`), `Glacial Band` (Ring 1 `Kinetic Ring`: `Adds 8 to 13 Physical Damage to Attacks`), `Hoarfrost Seal` (Ring 2 `Biostatic Ring`: `+1% to all maximum Resistances`), `Unfurled Frost Signet` (Ring 3 `Amethyst Ring`: `+10% to Chaos Resistance`), `Sigil Heavy Belt` (`Heavy Belt`: `Has 2 Charm Slot`, `25% increased Stun Threshold` -> `3/3` Charms with `Intricate Sigils`).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Unfurled Finger` via `[17058] Reduced Resistances`, `Mystic Attunement`, `Intricate Sigils`, `As the Whispers Demand`), Anoint (`Wild Storm`), 23 Active Tree Notables (`Bond of the Owl`, `Coming Calamity`, `Conservative Casting`, `Dampening Shield`, `Efficient Casting`, `Essence of the Mountain`, `First Principle of the Hollow`, `Flow Like Water`, `Flow State`, `Harness the Elements`, `Insightfulness`, `Master Fletching`, `Mindful Awareness`, `Piercing Ice`, `Precision Salvo`, `Primal Instinct`, `Pure Energy`, `Spectral Ward`, `Step Like Mist`, `Storm Surge`, `Storm Swell`, `Subterfuge Mask`, `Wrapped Quiver` — zero dead notables), and 2 Socketed Rare Jewels (`Frost Sapphire I` `[31683]`, `Frost Emerald I` `[32671]`).

---

## Ledger Entry JSON

```json
{
  "slug": "ice_shot_three_ring_crit_ritualist",
  "name": "3-Ring Cold Crit Ice Shot & Herald of Ice Bow Ritualist",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/huntress/ritualist/ice_shot_three_ring_crit_ritualist.xml",
  "reportPath": "docs/gauntlet/builds/huntress/ritualist/ice_shot_three_ring_crit_ritualist_report.md",
  "primarySkill": "Ice Shot",
  "weaponSetup": "2H Bow (Fanatic Bow) + Quiver (Visceral Quiver) + 3 Rings",
  "researchLinks": [
    "https://poe2db.tw/us/Ritualist",
    "https://poe2db.tw/us/Unfurled_Finger",
    "https://poe2db.tw/us/Mystic_Attunement",
    "https://poe2db.tw/us/Intricate_Sigils",
    "https://poe2db.tw/us/As_the_Whispers_Demand",
    "https://poe2db.tw/us/Ice_Shot",
    "https://poe2db.tw/us/Herald_of_Ice",
    "https://poe2db.tw/us/Freezing_Salvo",
    "https://mobalytics.gg/poe-2/huntress-builds",
    "https://maxroll.gg/poe2/build-guides",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+cold+bow+ritualist+ice+shot"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Ritual Sacrifice",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.5,
        "sustained_boss_dps": 3.2,
        "survivability_recovery": 3.8,
        "budget_progression": 6.8,
        "pob2_accuracy": 7.4,
        "overall": 5.28
      },
      "sustainedDps": 3169.1,
      "burstDps": 10926.7,
      "life": 2767,
      "es": 0,
      "maxHits": {
        "phys": 2767,
        "fire": 9882,
        "cold": 5765,
        "lightning": 5765,
        "chaos": 2767
      },
      "resists": {
        "fire": 75,
        "cold": 55,
        "lightning": 55,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.7,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.3,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.8,
        "overall": 7.42
      },
      "sustainedDps": 100026.4,
      "burstDps": 100026.4,
      "life": 3063,
      "es": 2816,
      "maxHits": {
        "phys": 5879,
        "fire": 20996,
        "cold": 20996,
        "lightning": 20996,
        "chaos": 17884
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
        "map_clear_qol": 8.1,
        "sustained_boss_dps": 8.0,
        "survivability_recovery": 7.4,
        "budget_progression": 6.5,
        "pob2_accuracy": 7.8,
        "overall": 7.55
      },
      "sustainedDps": 214828.0,
      "burstDps": 214828.0,
      "life": 2501,
      "es": 3163,
      "maxHits": {
        "phys": 5664,
        "fire": 20978,
        "cold": 20978,
        "lightning": 20978,
        "chaos": 17010
      },
      "resists": {
        "fire": 76,
        "cold": 76,
        "lightning": 76,
        "chaos": 76
      },
      "budget": "High Endgame (~40-55 Div)"
    }
  }
}
```
