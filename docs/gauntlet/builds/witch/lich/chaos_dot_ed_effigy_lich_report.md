# Essence Drain / Contagion & Dark Effigy Chaos Lich (Witch — Lich)

## Overview

- **Class / Ascendancy:** Witch — Lich (`Soulless Form` -> `Eternal Life` -> `Rupture the Soul` -> `Incessant Cacophony`)
- **Primary Skill & Loop:** Pure Chaos Damage-over-Time 1H Wand + Focus `Essence Drain` (`statSetIndex="2"` `Damage over Time`, 6-link: `Considered Casting`, `Swift Affliction II`, `Deliberation`, `Chaos Mastery`, `Heavy Projectiles II` — swap `Chain II` for high-density speed mapping) paired with `Contagion` (`Magnified Area II`, `Prolonged Duration II`, `Rapid Casting II` — `includeInFullDPS="false"`, spreads `Essence Drain` across packs on kill), `Dark Effigy` (`enableGlobal2="true"` activating `Vile Effusion`, `includeInFullDPS="false"`, 6-link: `Controlled Destruction`, `Withering Touch`, `Heavy Projectiles I`, `Concentrated Area`, `Overabundance II` — fires chaos projectile barrages for every Chaos DoT active on the boss), infinite-duration `Despair` (`Decaying Hex`, `Heightened Curse`, `Focused Curse` — applies both `-Chaos Resistance` and an extra `Decay` Chaos DoT stack for `Dark Effigy`), `Blasphemy` (`enableGlobal2="true"`, `Temporal Chains`, `Magnified Area I` — permanent slow aura enabling `Rupture the Soul` 33% Chaos corpse explosions), `Withering Presence` (`Clarity II`), `Convalescence` (`enableGlobal2="true"`, `Prolonged Duration I`), and weapon-granted `Wither` (`Primordial Wand`).
- **Ascendancy & Resource Engine:** **`Soulless Form`** removes inherent Mana Regeneration and instead grants base Mana Regeneration equal to **`6%` of Maximum Life per second** (`2,004` Life -> `120.2/s` base, scaled by `Clarity II`, `Open Mind`, `Conservative Casting`, `Insightfulness`, `Dreadspire Wand`, `Oblivion Focus`, `Entropic Circle`, and `Blighted Sapphire` to **`533.6/s` gross Mana Regeneration** vs `274.6/s` continuous `Essence Drain` cast cost -> **`+259.0/s` net surplus and `100.0%` passive sustain** without flasks). **`Incessant Cacophony`** adds `+1` Curse Limit and infinite Curse Duration so `Blasphemy + Temporal Chains` and manual `Despair (Decaying Hex)` coexist cleanly without spending passive points pathing to `Whispers of Doom`. Zero `LifeCost > 0` skills or supports are used anywhere (`0` `EternalLifeWarning`).
- **Defensive Identity:** Pure Energy Shield fortress stacking **`11,958` Energy Shield** and **`2,004` Life** with **`Soulless Form` (`10%` ES bypass) + `Heavy Buffer` (`5%` ES bypass) + `Eternal Life`** (Life cannot change while ES > 0, preventing `15%` of all incoming hit damage for a **`1.176x` multiplicative ES hit pool** across all 5 damage types), yielding **`16,072` Physical / `57,401` Elemental / `36,152` Chaos Pinnacle Maximum Hits**, **`2,616/s` ES Recharge** (`2.65s` delay on `Sacramental Robe` + `Essence Infusion` + `Soul Bloom` + `Convalescence` instant recharge on demand), `Blasphemy + Temporal Chains` permanent slow aura, `75% / 75% / 75% / 75%` Endgame resistances (`+101 / +101 / +101 / +62%` overcap), and ES-scaled Stun & Ailment Threshold (`Dampening Shield`, `Hallowed`, `Entropic Sapphire`).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/witch/lich/chaos_dot_ed_effigy_lich.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings** and **0 `auditInvariants`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Witch Lich Chaos DoT databases, written endgame guides, and YouTube gameplay showcases:

- [PoE2DB — Lich Ascendancy](https://poe2db.tw/us/Lich)
- [PoE2DB — Soulless Form](https://poe2db.tw/us/Soulless_Form)
- [PoE2DB — Eternal Life](https://poe2db.tw/us/Eternal_Life)
- [PoE2DB — Rupture the Soul](https://poe2db.tw/us/Rupture_the_Soul)
- [PoE2DB — Incessant Cacophony](https://poe2db.tw/us/Incessant_Cacophony)
- [PoE2DB — Essence Drain](https://poe2db.tw/us/Essence_Drain)
- [PoE2DB — Contagion](https://poe2db.tw/us/Contagion)
- [PoE2DB — Dark Effigy](https://poe2db.tw/us/Dark_Effigy)
- [Maxroll — Essence Drain Lich Build Guide (havoc616)](https://maxroll.gg/poe2/build-guides/essence-drain-lich-build-guide)
- [Maxroll — Essence Drain Lich Leveling Build Guide](https://maxroll.gg/poe2/build-guides/essence-drain-lich-leveling-build-guide)
- [Maxroll — PoE2 Lich Ascendancy Guide](https://maxroll.gg/poe2/resources/lich-ascendancy-guide)
- [Mobalytics — Chaos DoT ED + Contagion Lich Starter (DEADRABB1T / Ronarray)](https://mobalytics.gg/poe-2/builds/chaos-dot-lich-starter-deadrabbit)
- [YouTube — PoE2 Essence Drain Contagion Lich Endgame Guide (Raxxanterax)](https://www.youtube.com/watch?v=F8nolyE86mI)
- [YouTube — Chaos ED + Contagion Lich League Starter Guide (Ronarray)](https://www.youtube.com/watch?v=qbrEeLZzuqI)
- [Reddit — Dark Effigy Chaos Lich Gameplay Discussion](https://www.reddit.com/r/PathOfExile2/comments/1kfrnh8/dark_effigy_is_by_far_the_best_mob_clearer_for_the/)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Purging Hit-Only & Cast-Speed Traps on `Essence Drain` (`statSetIndex="2"`):** Naive V1 socketed `Controlled Destruction` (which in PoE2 only boosts Spell **Hit** damage, granting `+0.0%` to `Essence Drain`'s `Damage over Time`!) and `Rapid Casting I` (cast speed does not scale non-stacking Chaos DoT!). Auditing every legal support against `Essence Drain` (`statSetIndex="2"` + `<StatSetIndex grantedEffect="EssenceDrainPlayer" index="2"/>`) revealed the true zero-trap DoT 6-link: `Considered Casting` (`x1.35`), `Swift Affliction II` (`x1.30`), `Deliberation` (`x1.20`), `Chaos Mastery` (`+1` Chaos level), and `Heavy Projectiles II` (`x1.15`; swap `Chain II` during speed mapping). We also explicitly rejected `Derange` (adds an `ESCost` equal to Mana cost, clashing with pure ES Recharge sustain) and `Acrimony` (unmapped support stat in PoB2 v0.26.0).
2. **`Incessant Cacophony` + `Rupture the Soul` vs. `Eldritch Empowerment` / `Crystalline Phylactery`:** While some guides pick `Eldritch Empowerment` (whose `5%` ES sacrifice lines are unparsed in PoB2 v0.26.0 and whose `30% more` requires a manual config checkbox) or `Crystalline Phylactery` (which suffers PoB2's `phylactery_jewel_effect` 1x-vs-2x bug), routing **`Rupture the Soul` -> `Incessant Cacophony`** directly enables permanent `Blasphemy + Temporal Chains` map safety/explosions alongside infinite-duration `Despair` (`Decaying Hex`) on bosses without burning 12 passive points pathing to `Whispers of Doom` — and reduces active `engineGaps` to a single line!
3. **Exploiting `Soulless Form` + `Heavy Buffer` + `Eternal Life` (`15%` Prevented Hit Damage):** Combining `Soulless Form` (`10%` ES bypass) and `Heavy Buffer` (`5%` ES bypass + `40%` ES) with `Eternal Life` (Life cannot change while ES > 0) turns the bypass downside into `15%` straight hit-damage prevention while ES > 0 (`1.176x` effective ES Max Hits), pushing Pinnacle Max Hits to **`16,072` Phys / `57,401` Ele / `36,152` Chaos** on `11,958` ES while `2,004` Life powers `533.6/s` Mana Regeneration.
4. **Honest Separation of `Dark Effigy` (`Vile Effusion`) & `Despair` Boss Multipliers:** Setting `enableGlobal2="true"` and `mainActiveSkill="2"` on `Dark Effigy` activates `Vile Effusion` cleanly with zero `Inactive support` warnings (`Controlled Destruction`, `Withering Touch`, `Heavy Projectiles I`, `Concentrated Area`, `Overabundance II`; `Chain I` excluded due to `ProjectileNoCollision`), delivering **`42,499.1` Uncursed (`6,978.5` AvgDmg) / `60,773.7` Cursed (`Despair`, `9,979.3` AvgDmg) Pinnacle DPS** at `2.03/s` for **1 totem's 3-projectile burst** (`9,979.255 × 2.03 × 3 = 60,773.7`), with `Overabundance II` enabling **`2` totems** in live play. Keeping `Dark Effigy` and `Contagion` at `includeInFullDPS="false"` preserves `100.0%` verified passive sustain on our **`69,024.2`** Uncursed Pinnacle headline `Essence Drain` DoT (`98,704.5` Cursed Pinnacle with `Despair` active — before `Withering Presence` / `Withering Touch` Wither stacks!).
5. **Clean Weapon-Grant Hygiene (`Primordial Wand`):** Using `Primordial Wand` (`Grants Skill: Wither`, req 57) from `L65` through `L90` avoids any `unsupported_default_attack` invariant while providing thematic Wither application; early `L1–L45` loadouts disable the unused `Withered Wand` `Chaos Bolt` weapon-grant group cleanly.
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`):** Every rare gear item and jewel across all 7 loadouts is crafted via `POBMCP.pools` / `craft_item` with legal `Prefix`/`Suffix` counts (`<= 3P/3S` rare gear, `<= 2P/2S` rare jewels), realistic T1/T2 rolls, legal non-corrupted Artificer socket caps (`2` on Body Armour; `1` on Wand, Focus, Helmet, Gloves, Boots; `0` on Jewellery, Jewels, Flasks, Charms), legal `Quality: 0..20` gear, `Quality: 0` Charms, valid Runes (`Perfect Iron Rune`, `Fenumus' Rune of Draining`), valid `{enchant}Allocates Dark Entries`, and **zero non-charm `mod.extra` lines**.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Exact `damage_audit()` gap codes observed on `L90 Endgame` (**only 1 active gap** — `Soulless Form`, `Eternal Life`, `Rupture the Soul`, all 23 tree notables, `Essence Drain`, `Dark Effigy`, and all supports parse cleanly):

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unparsed_passive` | `Incessant Cacophony` | `"Curses you inflict have infinite Duration"` is unparsed by PoB2 v0.26.0 (the `+1` Curse Limit line parses cleanly). Gameplay benefit is QoL/uptime on bosses (`Despair` never expires); zero inflated sheet DPS. |

Additional honest modeling notes (not engine bugs, zero fake padding): `Rupture the Soul`'s `33%` cursed corpse Chaos explosion (`25%` monster Max Life) accelerates map clear without contributing to single-target boss DPS; `Withering Presence` / `Withering Touch` Wither stacks (`0` stacks assumed in headline) and `Dark Effigy` multi-DoT barrage scaling (`42,499.1` Uncursed [`6,978.5` AvgDmg] / `60,773.7` Cursed `Despair` [`9,979.3` AvgDmg] Pinnacle DPS at `2.03/s` for 1 totem's 3-projectile burst, with `Overabundance II` enabling `2` totems in live play, reported separately) further amplify real Pinnacle boss kill speed.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with Standard Boss, Cursed Pinnacle `Despair`, and secondary `Dark Effigy` `Vile Effusion` DPS separated cleanly). Zero fake config toggles, zero unchecked Wither stacks, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`ED` DoT)** *(Std Boss)* | `4,313.0` *(4,313.0)* | `59,943.8` *(59,943.8)* | **`69,024.2`** *(69,024.2)* | **+1,500%** |
| **Pinnacle Burst DPS (`ED` DoT)** *(Cursed Pin `Despair`)* | `4,313.0` *(5,606.9)* | `59,943.8` *(85,719.6)* | **`69,024.2`** *(98,704.5)* | **+1,500%** |
| **Secondary Boss Totem (`Dark Effigy` `Vile Effusion`)** | `5,238.1` Pin DPS | `40,039.3` Pin DPS | **`42,499.1` Uncursed (`6,978.5` AvgDmg) / `60,773.7` Cursed (`Despair`, `9,979.3` AvgDmg) Pin DPS** (`2.03/s`, 1 totem's 3-projectile burst [`9,979.255 × 2.03 × 3 = 60,773.7`]; `Overabundance II` enables `2` totems in live play; excl. from `FullDPS`) | **+711% Uncursed / +1,060% Cursed** |
| **Sustained Uptime (Passive)** | `100.0%` (`+186.1/s` net Mana) | `100.0%` (`+334.9/s` net Mana) | **`100.0%`** (`533.6/s` regen vs `274.6/s` cost = `+259.0/s` net) | Clean passive sustain |
| **Life / Energy Shield** | `1,887 / 4,468` | `2,384 / 8,700` | **`2,004 / 11,958`** (`2,616/s` ES Recharge) | **+7,490 ES** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `7,143 / 11,711 / 8,504 / 8,504 / 7,921` | `12,619 / 45,069 / 45,069 / 45,069 / 30,007` | **`16,072 / 57,401 / 57,401 / 57,401 / 36,152`** | **+125% Phys / +390–575% Ele** |
| **Resists (Fire / Cold / Light / Chaos)** | `42 / 19 / 19 / 43%` | `75 / 75 / 75 / 75%` | **`75 / 75 / 75 / 75%`** (`+101/+101/+101/+62%` OC) | **+33/+56/+56/+32%** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 158 (128)` | `135 / 162 (27)` | **`135 / 162 (27)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `1` (Dex req) / `1` | `0` / `1` | **`0` / `1`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~12-18 Div)` | **`High Endgame (~35-50 Div)`** | Single-weapon-set craft |

### What Changed Between Iterations

- **V1 -> V2:** Purged hit-only `Controlled Destruction` and zero-DoT `Rapid Casting I` from `Essence Drain`; rebuilt `Essence Drain` (`statSetIndex="2"`) with `Considered Casting`, `Swift Affliction II`, `Deliberation`, `Chaos Mastery`, and `Heavy Projectiles II`; upgraded `Dark Effigy` (`enableGlobal2="true"`) to a full 6-link (`Controlled Destruction`, `Withering Touch`, `Heavy Projectiles I`, `Concentrated Area`, `Overabundance II`); activated `Blasphemy` (`enableGlobal2="true"`, `Temporal Chains`) and `Convalescence` (`enableGlobal2="true"`); switched 4th Ascendancy from unmodeled `Eldritch Empowerment` to `Incessant Cacophony` (+1 Curse + infinite Curse duration); fixed Dex/Str attribute travel overrides (`0` warnings); upgraded to ilvl 75 `Primordial Wand`, `Sacred Focus`, `Sacramental Robe`, `Solar Amulet` (`Allocates Dark Entries`), and `Dusk Sapphire` `[32671]`, surging Pinnacle ED DoT from `4.3k` to `59.9k` (`+1,290%`) and ES from `4.5k` to `8.7k` at capped `75/75/75/75%` resists.
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame gear across all 10 slots: `Dreadspire Wand` (`Primordial Wand`, `+4` Chaos Spell, dual `More Spell Damage` prefixes, `Perfect Iron Rune`), `Oblivion Focus` (`Tasalian Focus`, `+1` All Spell, `More Spell Damage`, T1 ES, `Perfect Iron Rune`), `Eternal Shroud` (`Sacramental Robe`, triple-ES prefixes, dual `Perfect Iron Rune`), `Crown of the Phylactery` (`Ancestral Tiara`, `Perfect Iron Rune`), `Soulless Grasp` (`Sirenscale Gloves`, `Fenumus' Rune of Draining` `+20%` Withered Magnitude), `Catacomb Striders` (`Sekhema Sandals`, `Perfect Iron Rune`), `Ruptured Heart` (`Solar Amulet`, `+3` All Spell, `Spirit`, `ES%`, `Allocates Dark Entries`), `Blightband Signet` & `Entropic Circle` (`Amethyst Rings`), `Sepulchral Cord` (`Heavy Belt`), and two legal 2P/2S `Sapphire` jewels (`Blighted Sapphire` `[32671]` & `Entropic Sapphire` `[50864]`), lifting Pinnacle ED DoT to **`69,024.2`** (`98,704.5` Cursed Pin), `Dark Effigy` (`Vile Effusion`, 1 totem's 3-projectile burst at `2.03/s`; `2` totems in live play via `Overabundance II`) to **`42,499.1` Uncursed / `60,773.7` Cursed (`Despair`)** Pin DPS, ES to **`11,958`** (`2,616/s` recharge), and Pinnacle Max Hits to **`16,072` Phys / `57,401` Ele / `36,152` Chaos**.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.4 | 7.4 | **7.7** | Smooth 0-warning, 0-invariant monotone curve with `Essence Drain` + `Contagion` online from L1, `Dark Effigy` at L25, `Soulless Form + Eternal Life` at L45 (`75/75/75/47%` res), and full `75/75/75/75%` resists + `8.2k` ES + `100.0%` sustain by Act 6 (`L65`). |
| `map_clear_qol` | 5.6 | 7.2 | **7.5** | `Contagion` + `Essence Drain` proliferation combined with `Blasphemy + Temporal Chains` and `Rupture the Soul` 33% Chaos corpse explosions clears dense screens safely while kiting, though the 2-button prolif cadence and lack of `Blink` (`1.31x` MS) keep it inside the `7.0–7.5` 2-button prolif band. |
| `sustained_boss_dps` | 2.8 | 7.1 | **7.4** | `69,024.2` honest Uncursed Pinnacle sustained ED DoT (`100.0%` passive sustain, `+259.0/s` net Mana surplus) backed by `Dark Effigy` (`42,499.1` Uncursed [`6,978.5` AvgDmg] / `60,773.7` Cursed `Despair` [`9,979.3` AvgDmg] Pin DPS at `2.03/s` for 1 totem's 3-projectile burst, with `Overabundance II` enabling `2` totems in live play), infinite `Despair` (`98,704.5` Cursed Pin ED alone), and unmodeled Wither ramp; cleanly anchored in the `40k–200k` DoT band. |
| `survivability_recovery` | 4.6 | 7.5 | **7.9** | Massive `11,958` ES + `2,004` Life (`16,072` Phys / `57,401` Ele / `36,152` Chaos Pinnacle Max Hits via `15%` `Eternal Life` bypass prevention), `2,616/s` ES Recharge (`2.65s` delay + `Convalescence`), `Blasphemy + Temporal Chains`, and heavily overcapped `75/75/75/75%` resists; `0%` Block/Armour/EV and reliance on ES Recharge windows cap it below `8.0`. |
| `budget_progression` | 7.2 | 7.2 | **6.7** | Zero chase uniques and single weapon set make campaign-to-T15 entry affordable (`V2` delivers `59.9k` ED + `40.0k` DE on ilvl 75 rares), while V3 crafts full ilvl 82 6-affix rares (`+4` Chaos / double-More-Spell Wand, `+3` Spell Amulet, `Perfect Iron Runes`, `Fenumus' Rune of Draining`, 2x 4-mod `Sapphire` jewels; `~35-50 Div`). |
| `pob2_accuracy` | 5.5 | 8.1 | **8.2** | `0` warnings, `0` `auditInvariants`, `0` `empty_base_flags`, `0` `unmapped_skill_stat`, `0` `defence_or_companion_caveat`, 100% legal `Crafted: true` gear & jewels, and only **1** active `engineGap` (`unparsed_passive: Incessant Cacophony` infinite duration line) plus unmodeled clear-only `Rupture the Soul` explode and dynamic Wither/Effigy multi-DoT scaling. |
| **`overall` (mean)** | **5.18** | **7.42** | **7.57** | **Ultra-tanky, smooth-leveling, mechanically clean Chaos DoT & Dark Effigy Lich.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life / ES | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 7.8 | 7.8 | `42 / 82` | 0 / 0 / 0 / 0 | 124 / 124 / 124 / 124 / 83 | 0 / 1 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 390.1 | 390.1 | `700 / 570` | 62 / 64 / 69 / 0 | 1,270 / 3,342 / 3,528 / 4,097 / 985 | 30 / 30 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 3,184.6 | 3,184.6 | `1,218 / 2,797` | 75 / 75 / 75 / 47 | 4,509 / 18,034 / 18,034 / 18,034 / 5,402 | 60 / 113 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 17,877.4 | 17,877.4 | `2,150 / 8,228` | 75 / 75 / 75 / 75 | 11,830 / 47,320 / 47,320 / 47,320 / 27,960 | 126 / 162 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 42,748.9 | 42,748.9 | `2,184 / 8,700` | 75 / 75 / 75 / 75 | 12,419 / 49,677 / 49,677 / 49,677 / 29,207 | 135 / 162 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 56,006.2 | 56,006.2 | `1,867 / 11,474` | 75 / 75 / 75 / 75 | 15,366 / 61,463 / 61,463 / 61,463 / 34,466 | 135 / 162 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 69,024.2 / **69,024.2** | 69,024.2 / **69,024.2** | **`2,004 / 11,958`** | **75 / 75 / 75 / 75** | **16,072 / 57,401 / 57,401 / 57,401 / 36,152** | **135 / 162** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 22 / 10`, `Dex 37 / 25`, `Int 276 / 157` (all met cleanly).
- **Sustain (`Soulless Form`):** `1,383` Max Mana; `127` Mana cost (`274.6/s` at `2.16` casts/sec) vs **`533.6/s`** passive Mana Regeneration (`+259.0/s` net surplus, `100.0%` uptime, `0` LifeCost, `0` ESCost).
- **Damage & Secondary Bossing:** `69,024.2` Uncursed Pinnacle sustained & burst `Essence Drain` (`statSetIndex="2"`) DoT DPS (`98,704.5` Cursed Pinnacle with `Despair`); secondary `Dark Effigy` (`enableGlobal2="true"`, `Vile Effusion`) = **`42,499.1` Uncursed (`6,978.5` AvgDmg) / `60,773.7` Cursed (`Despair`, `9,979.3` AvgDmg)** Pinnacle DPS at `2.03/s` for **1 totem's 3-projectile burst** (`9,979.255 × 2.03 × 3 = 60,773.7`), with `Overabundance II` enabling **`2` totems** in live play (excluded from `FullDPS`).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Soulless Form`, `Eternal Life`, `Rupture the Soul`, `Incessant Cacophony`), Anoint (`Dark Entries`), 23 Tree Notables (`Conservative Casting`, `Dampening Shield`, `Dreamcatcher`, `Entropy`, `Essence Infusion`, `Hallowed`, `Heavy Buffer`, `Illuminated Crown`, `Insightfulness`, `Lasting Incantations`, `Lingering Horror`, `Lingering Whispers`, `Melding`, `Open Mind`, `Potent Incantation`, `Practiced Signs`, `Pure Energy`, `Raw Destruction`, `Soul Bloom`, `Spiral into Insanity`, `Spiral into Mania`, `Void`, `Zone of Control`), and 2 Socketed Rare Jewels (`Blighted Sapphire` `[32671]`, `Entropic Sapphire` `[50864]`).

---

## Ledger Entry JSON

```json
{
  "slug": "chaos_dot_ed_effigy_lich",
  "name": "Essence Drain / Contagion & Dark Effigy Chaos Lich",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/witch/lich/chaos_dot_ed_effigy_lich.xml",
  "reportPath": "docs/gauntlet/builds/witch/lich/chaos_dot_ed_effigy_lich_report.md",
  "primarySkill": "Essence Drain (Damage over Time)",
  "weaponSetup": "1H Chaos Wand (Primordial Wand) + Focus (Tasalian Focus)",
  "researchLinks": [
    "https://poe2db.tw/us/Lich",
    "https://poe2db.tw/us/Soulless_Form",
    "https://poe2db.tw/us/Eternal_Life",
    "https://poe2db.tw/us/Rupture_the_Soul",
    "https://poe2db.tw/us/Incessant_Cacophony",
    "https://poe2db.tw/us/Essence_Drain",
    "https://poe2db.tw/us/Contagion",
    "https://poe2db.tw/us/Dark_Effigy",
    "https://maxroll.gg/poe2/build-guides/essence-drain-lich-build-guide",
    "https://maxroll.gg/poe2/build-guides/essence-drain-lich-leveling-build-guide",
    "https://maxroll.gg/poe2/resources/lich-ascendancy-guide",
    "https://mobalytics.gg/poe-2/builds/chaos-dot-lich-starter-deadrabbit",
    "https://www.youtube.com/watch?v=F8nolyE86mI",
    "https://www.youtube.com/watch?v=qbrEeLZzuqI",
    "https://www.reddit.com/r/PathOfExile2/comments/1kfrnh8/dark_effigy_is_by_far_the_best_mob_clearer_for_the/",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unparsed_passive: Incessant Cacophony"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.4,
        "map_clear_qol": 5.6,
        "sustained_boss_dps": 2.8,
        "survivability_recovery": 4.6,
        "budget_progression": 7.2,
        "pob2_accuracy": 5.5,
        "overall": 5.18
      },
      "sustainedDps": 4313.0,
      "burstDps": 4313.0,
      "life": 1887,
      "es": 4468,
      "maxHits": {
        "phys": 7143,
        "fire": 11711,
        "cold": 8504,
        "lightning": 8504,
        "chaos": 7921
      },
      "resists": {
        "fire": 42,
        "cold": 19,
        "lightning": 19,
        "chaos": 43
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.1,
        "survivability_recovery": 7.5,
        "budget_progression": 7.2,
        "pob2_accuracy": 8.1,
        "overall": 7.42
      },
      "sustainedDps": 59943.8,
      "burstDps": 59943.8,
      "life": 2384,
      "es": 8700,
      "maxHits": {
        "phys": 12619,
        "fire": 45069,
        "cold": 45069,
        "lightning": 45069,
        "chaos": 30007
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
        "leveling_curve": 7.7,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 7.4,
        "survivability_recovery": 7.9,
        "budget_progression": 6.7,
        "pob2_accuracy": 8.2,
        "overall": 7.57
      },
      "sustainedDps": 69024.2,
      "burstDps": 69024.2,
      "life": 2004,
      "es": 11958,
      "maxHits": {
        "phys": 16072,
        "fire": 57401,
        "cold": 57401,
        "lightning": 57401,
        "chaos": 36152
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
