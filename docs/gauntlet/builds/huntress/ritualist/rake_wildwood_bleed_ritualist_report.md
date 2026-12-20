# 3-Ring Wildwood Elemental Bleed Rake & Herald of Blood Ritualist (Huntress — Ritualist)

## Overview

- **Class / Ascendancy:** Huntress — Ritualist (`Reduced Resistances [17058]` [`-20% to all Elemental Resistances`] -> `Unfurled Finger [34785]` [`+1 Ring Slot`] -> `Attributes [3223]` [`3%`] -> `Mystic Attunement [7068]` [`+25%` bonuses from Equipped Rings 1–3 & Amulet] -> `Charm Charges [60859]` [`15%`] -> `Intricate Sigils [4891]` [`+1 Charm Slot`, `20% more Charm Charges gained`] -> `Life Recovery Rate [58149]` [`10%`] -> `Wildwood Persistence [62804]` [`Elemental Damage also Contributes to Bleeding Magnitude`, `Immune to Corrupted Blood`])
- **Primary Skill & Loop:** Tri-Elemental Crit-Bleed Spear + Buckler **`Rake`** (Level 20 Q20 scaled to **Level 29** via `+4` Melee Skills `Spiked Spear`, `+3` Melee Skills `Solar Amulet`, and `+2` Melee Skills `Polished Bracers`; 6-link: `Concentrated Area`, `Elemental Armament II`, `Deep Cuts II`, `Elemental Focus`, `Supercritical`) powered by **`Wildwood Persistence [62804]`** (allowing all Fire, Cold, and Lightning Attack Damage to contribute to Bleeding Magnitude) and **`Crimson Assault [9085]`** (every Bleed is permanently Aggravated with `50% more` Magnitude and `1s` base duration, compressed to **`0.95s`** via **`66%` faster Bleeding**). Paired with **`Herald of Blood`** (L20 Q20, `Concentrated Area`, `Precision I` — **`6,334.9`** Uncursed / **`8,189.6`** Cursed Pinnacle Hit `TotalDPS`, **`6,565.2`** / **`8,604.0`** `CombinedDPS` blood-burst pack clear), **`Wind Dancer`** (L20 Q20, `Clarity II`, `Maim` — maintained in `combat.lua` with a martial weapon equipped), **`Ghost Dance`** (L20 Q20, `Vitality I`), disabled-by-default **`Elemental Weakness`** (`enabled="false"`, `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed), and all 3 Spear + Buckler weapon-granted defaults (**`Spear Stab`** + `Rapid Attacks I`, **`Spear Throw`** + `Rapid Attacks I`, **`Parry`** + `Mobility`, serialized via PoB2's native `removed="true"` cache for `0` warnings and `0` `unsupported_default_attack` invariants across all 7 loadouts).
- **3-Ring `Mystic Attunement` & `Wildwood Persistence` Tri-Elemental Bleed Engine:** Allocating `Unfurled Finger [34785]` via `[17058] Reduced Resistances` (`-20%` all Ele Res) rather than `[58574] Reduced Mana` (`30% reduced maximum Mana`, which collapsed V1 passive sustain to `22.3%`) or `[42017] Reduced Spirit` (`25% reduced Spirit`) unlocks **Ring 3** (`Unfurled Signet`, `Amethyst Ring`), while `Mystic Attunement [7068]` boosts all bonuses from `Ring 1`, `Ring 2`, `Ring 3`, and `Amulet` by **`+25%`** live in `ModDB`. Packing triple T1 flat Fire (`28–44`) + Cold (`24–36`) + Lightning (`4–69`) Attack Damage and `68%` Mana Regeneration onto all three rings (`Kinetic Ring` + `Vitalic Ring` + `Amethyst Ring`) alongside a tri-elemental `+4` Melee `Spiked Spear` (`15%` faster Bleeding implicit + `Soul Core of Citaqualotl` `40% increased Elemental Damage with Attacks`) feeds `Wildwood Persistence` directly into `Rake`'s **`141,622.8` Aggravated Bleed DPS + `17,204.8` Hit DPS = `158,827.6` Uncursed Pinnacle DPS** (`100%` Bleed Chance, `16.95%` Crit x `3.39x`, `100%` Accuracy). Live A/B unequip verification confirms **`Ring 3` alone contributes `+24,483.9` Pinnacle DPS** (`134,343.7 -> 158,827.6`), **`+39` Life**, **`+34.7/s` Mana Regeneration**, **`+55%` Lightning Resistance**, and **`+12%` Chaos Resistance**. Passive Mana sustain sits at **`169.9/s` gross Mana Regeneration** (`0/s` degen) vs **`85.4/s` continuous `Rake` expenditure** (`55` Mana at `1.55` APS) = **`+84.5/s` net passive Mana surplus (`100.0%` unconditional sustain, zero flasks, `0` `LifeCost`)**.
- **Defensive Identity:** Layered **`2,852` Life + `2,873` Energy Shield** hybrid frame (`Spectral Ward [34324]` + `Subterfuge Mask [55193]` + `Mindful Awareness` + `First Principle of the Hollow` + `Pure Energy` + `Dampening Shield` + `Insightfulness`), **`25%` Block Chance** (`Ritual Guard` `Desert Buckler`, `+2%` All Max Elemental Resistances), **`11,033` Evasion (`54%` Evade Chance)**, **`6,289` Deflection Rating (`39%` Deflect Chance)**, **`Ghost Dance`**, **`359.1/s` ES Recharge** (`3.85s` delay), **`Catalysis`** (`5%` Physical Damage from Hits taken as Random Element), **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **Corrupted Blood Immunity** (`Wildwood Persistence`), **`Life from Death`** (`3%` Life recovered on Kill), **`31.4/s` passive Life Regeneration** (`28.5/s` unboosted `Vitality I` base x `1.10` from `[58149] Life Recovery Rate`), capped **`77% / 77% / 77% / 75%`** Endgame resistances (`+40 / +1 / +56 / +18%` overcap), delivering **`5,944` Physical / `22,019` Elemental / `17,154` Chaos** live Pinnacle Maximum Hits, **`Intricate Sigils [4891]`** (`+1 Charm Slot` + `20% more Charm Charges gained`) upgrading `Sigil-Woven Belt` (`Double Belt`, `Has 2 Charm Slot` & `25% increased Charm Charges gained` implicits) to **`3/3` active Charms** (`Thawing`, `Staunching`, `Amethyst`), and **`1.445x` effective movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/huntress/ritualist/rake_wildwood_bleed_ritualist.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Huntress Ritualist `Rake` + `Herald of Blood` + `Wildwood Persistence` Elemental Bleed community guides, PoE2DB mechanics verification, and gameplay showcases (including TheThirdEdict/ExiledRatLord, Jazzarus, PoE-Vault, and Mobalytics Huntress bleed archetypes):

- [PoE2DB — Ritualist Ascendancy](https://poe2db.tw/us/Ritualist)
- [PoE2DB — Unfurled Finger](https://poe2db.tw/us/Unfurled_Finger)
- [PoE2DB — Mystic Attunement](https://poe2db.tw/us/Mystic_Attunement)
- [PoE2DB — Intricate Sigils](https://poe2db.tw/us/Intricate_Sigils)
- [PoE2DB — Wildwood Persistence](https://poe2db.tw/us/Wildwood_Persistence)
- [PoE2DB — Rake](https://poe2db.tw/us/Rake)
- [PoE2DB — Herald of Blood](https://poe2db.tw/us/Herald_of_Blood)
- [PoE2DB — Crimson Assault](https://poe2db.tw/us/Crimson_Assault)
- [Mobalytics — PoE2 Huntress Builds Hub](https://mobalytics.gg/poe-2/huntress-builds)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [PoE-Vault — PoE2 Build Guides](https://www.poe-vault.com/poe2/guides)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Ritualist Rake Bleed Herald of Blood Showcases](https://www.youtube.com/results?search_query=poe2+ritualist+rake+bleed+herald+of+blood)

### Gameplay-Driven Reconsiderations

1. **Purging the `Brutality II` + Pure-Physical Trap & `[58574] Reduced Mana` on `Wildwood Persistence`:** Naive V1 built a pure-Physical `Jagged Spear` with `Brutality II` (zeroing Elemental damage and completely wasting `Wildwood Persistence`!), skipped `Crimson Assault`, and allocated `[58574] Reduced Mana` (`30% reduced maximum Mana`), leaving `342` Mana (`17.1/s` regen vs `76.8/s` `Rake` cost = **`22.3%` uptime**) and just **`723.0`** Pinnacle sustained DPS (`3,246.9` burst). Switching the penalty node to `[17058] Reduced Resistances` (`-20%` Ele Res), routing `Crimson Assault [9085]`, replacing `Brutality II` with `Elemental Armament II` + `Elemental Focus` + `Supercritical` + `Deep Cuts II` + `Concentrated Area`, and stacking tri-elemental flat Fire/Cold/Lightning across a `+4` Melee `Spiked Spear` (`Soul Core of Citaqualotl` `40%` Ele Attack Dmg) and three `Mystic Attunement`-boosted rings catapulted Uncursed Pinnacle sustained DPS to **`158,827.6`** (`+21,867.9%`) at **`100.0%` passive Mana uptime** (`169.9/s` vs `85.4/s` cost, `+84.5/s` surplus).
2. **Replacing Conditional `Close Combat II` (V2) with Unconditional `Supercritical` (V3) & Avoiding Fake `Blood Hunt` / `Rapid Assault` Padding:** V2 socketed `Close Combat II`, whose conditional melee-range multiplier is stripped by `combat_report` (`62,941.3` vs `73,540.6` raw `calc_stats`). Swapping to `Supercritical` (and pairing `Perfectly Placed Knife` + dual `17%` Crit Ailment Magnitude jewels + `3.39x` Crit Multiplier + `Allocates Scent of Blood`) aligned `combat_report` and `calc_stats` to the exact decimal (**`158,827.6 = 17,204.8 Hit + 141,622.8 Bleed`**) without fake-crediting `Blood Hunt` Blood Loss bursts, `Wind Serpent's Fury` 0-charge uptime, or `Rapid Assault` multi-stab multipliers.
3. **Honest `Wildwood Persistence [62804]` vs `[58149] Life Recovery Rate` Audit:** Live isolation testing in `PobEngine` (`Base -> +[58149] -> +[62804]`) verified the exact recovery math in PoB2 `v0.26.0`:
   - Small ascendancy node **`[58149] Life Recovery Rate`** (`10% increased Life Recovery rate`) parses cleanly, moving `LifeRecoveryRateMod` from `1.00 -> 1.10` and scaling `Vitality I`'s base `28.5/s` Life Regeneration legitimately to **`31.4/s`** (`28.5 * 1.10`).
   - Notable **`[62804] Wildwood Persistence`** parses ONLY its four flags (`FireCanBleed`, `ColdCanBleed`, `LightningCanBleed`, `CorruptedBloodImmune`). Its 3rd line (`10% increased Life Recovery rate per 5% missing Unreserved Life`) is **unparsed** (`unparsed_passive: Wildwood Persistence`) and produces **`+0%` silent inflation** (`LifeRecoveryRateMod` remains `1.10` with or without `[62804]`). Both live (`31.4/s` at `LRR = 1.10`) and unboosted (`28.5/s = 31.4 / 1.10`) recovery figures are disclosed verbatim below.
4. **Honest `Elemental Weakness` vs Pre-Mitigation Bleed Math:** In PoB2 `v0.26.0`, `BleedDPS` derives from pre-mitigation hit damage (including all Fire/Cold/Lightning hit damage via `Wildwood Persistence`), while enemy Elemental Resistance affects only the Hit portion (`17,204.8` Hit DPS, mitigated by `27%` Tree Ele Pen from `Forces of Nature` `15%` + `Primal Sundering` `12%`). Toggling disabled-by-default `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) raises `Rake`'s Elemental Hit DPS from `17,204.8` to `22,237.3` (`+29.3%`) while leaving `BleedDPS` unchanged at `141,622.8` (Cursed Pinnacle total **`163,860.1`**), and boosts `Herald of Blood` Hit `TotalDPS` from `6,334.9` to `8,189.6` (`6,565.2` to `8,604.0` `CombinedDPS`).
5. **Clean Spear & Buckler Bases + Native 3-Default-Attack Cache & `Intricate Sigils` 3-Charm Synergy:** Every Spear and Buckler base across all 7 loadouts avoids PoB2 `v0.26.0` `mod.extra` traps (`Seaglass`/`Akoyan`/`Hunting`/`Forked`/`Coursing`/`Bladed`/`Pronged`/`Stalking` Spears and bare `"Ornate Buckler"`), progressing cleanly via `Winged -> Barbed -> Jagged -> Spiked Spear` and `Ridged -> Oak -> Aegis -> Ancient -> Desert Buckler` (`0` non-charm `mod.extra`). All three Spear + Buckler default attacks (`Spear Stab`, `Spear Throw`, `Parry`) carry legal 0-Spirit supports (`Rapid Attacks I`, `Rapid Attacks I`, `Mobility`) via PoB2's native `removed="true"` cache (`0` warnings, `0` `unsupported_default_attack`). Pairing `Intricate Sigils [4891]` (`+1 Charm Slot`, `20% more Charm Charges gained`) with a `Has 2 Charm Slot` `Double Belt` unlocks Charm Slot 3 at `L75–L90` (`2/2` at `L25–L65`, `3/3` at `L75–L90`, `0/0` at `L1`) with **`0` `charm_slot_overflow`** across all 7 loadouts.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Three of four allocated Ritualist Ascendancy notables (`Unfurled Finger`, `Mystic Attunement`, `Intricate Sigils`), all 22 active passive-tree notables/keystones, `Herald of Blood`, `Wind Dancer`, `Ghost Dance`, and all supports parse cleanly (`0` `empty_base_flags`, `0` `penetration_floor_caveat`), leaving **3 `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Rake` (`RakePlayer`, Q20) | `Rake`'s Q20 quality stat (`base_additional_damage_from_distance_+%_final`) is unmapped in PoB2 `v0.26.0`. Live-game dash-distance `Rake` hits and resulting Aggravated Bleeds exceed conservative stationary sheet output (`showAverage` + `TotalDPS + TotalDotDPS` is cleanly computed by CP8a `combat.lua`). |
| `unparsed_passive` | `Wildwood Persistence` (`62804`) | Elemental-to-Bleed conversion (`FireCanBleed`/`ColdCanBleed`/`LightningCanBleed`) and `CorruptedBloodImmune` parse cleanly, while `10% increased Life Recovery rate per 5% missing Unreserved Life` is unparsed (adding `+0%` silent inflation; `[58149]` supplies the legitimate `1.10x` `LifeRecoveryRateMod`). Live-game low-life recovery is stronger than sheet regen shows. |
| `defence_or_companion_caveat` | `Deflection` (`6,289` rating / `39%` chance) | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection from Maximum Hit Taken below `100%`. Live-game effective hit mitigation against deflected attacks is stronger than raw MaxHit rows show. |

*(Note: Secondary **`Herald of Blood`** blood-burst clear [`6,334.9` Uncursed / `8,189.6` Cursed Pinnacle Hit `TotalDPS`; `6,565.2` / `8,604.0` `CombinedDPS`] is conservatively excluded from headline `FullDPS` / `combat_report` for strict honesty.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, Cursed Pinnacle DPS, and secondary `Herald of Blood` DPS separated cleanly). Zero fake config toggles, zero unchecked conditional checkboxes, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Rake`)** *(Std Boss)* | `723.0` *(739.0)* | `62,941.3` *(63,086.3)* | **`158,827.6`** *(163,247.9)* | **+21,867.9%** |
| **Pinnacle Burst DPS (`Rake`)** *(Cursed Pin `Ele Weak`)* | `3,246.9` *(n/a)* | `62,941.3` *(cond. `Close Combat II` stripped)* | **`158,827.6`** *(163,860.1: `22,237.3` Hit + `141,622.8` Bleed)* | **+4,791.7%** |
| **Hit DPS / Aggravated Bleed DPS (`100%` Chance)** | `784.7` / `3,128.9` (`6.67s` dur) | `13,817.7` / `59,722.9` (`0.81s` raw w/ CC II) | **`17,204.8` / `141,622.8`** (`0.95s` dur, `66%` faster) | **+4,426% Bleed** |
| **Secondary Skill (`Herald of Blood`)** | Unlinked starter | Linked (`Concentrated Area`, `Precision I`) | **`6,334.9` Uncursed / `8,189.6` Cursed Pin Hit `TotalDPS`** (`6,565.2` / `8,604.0` `CombinedDPS`; excl. from `FullDPS`) | Pack detonation |
| **Sustained Uptime (Passive Mana)** | `22.3%` (`17.1/s` vs `76.8/s` `Reduced Mana` trap) | `100.0%` (`173.3/s` vs `107.1/s`, `+66.2/s`) | **`100.0%`** (`169.9/s` vs `85.4/s`, **`+84.5/s` net**, `0/s` degen) | **+77.7 pp** |
| **Attack Speed / Crit / Acc** | `1.60/s` / `9.12%` x `2.00` / `100%` | `1.73/s` / `17.60%` x `2.00` / `100%` | **`1.55/s` / `16.95%` x `3.39` / `100%`** | **+70% Crit Mult** |
| **Life / Energy Shield / Mana** | `3,321 / 0 / 342` | `2,875 / 2,607 / 835` | **`2,852 / 2,873 / 841`** (`31.4/s` Life Regen @ `LRR 1.10`) | **+2,873 ES** |
| **Evasion / Block / Deflection / MS** | `10,454` (`53%`) / `25%` / `1,777` (`14%`) / `1.368x` | `10,472` (`53%`) / `25%` / `5,131` (`34%`) / `1.300x` | **`11,033` (`54%`) / `25%` / `6,289` (`39%`) / `1.445x`** | **+25 pp Deflect** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,321 / 11,861 / 7,220 / 4,204 / 3,321` | `5,685 / 19,579 / 19,579 / 19,579 / 16,714` | **`5,944 / 22,019 / 22,019 / 22,019 / 17,154`** | **+79% Phys / +86–424% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 57 / 24 / 0%` | `75 / 75 / 75 / 75%` (`+20/+25/+25/+30%`) | **`77 / 77 / 77 / 75%`** (`+40/+1/+56/+18%` OC, `+2%` Buckler Max Res) | **+2/+20/+53/+75%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 161 (101)` | `132 / 177 (45)` | **`132 / 178 (46)`** (`Herald of Blood`+`Wind Dancer`+`Ghost Dance`) | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `2` | `0` / `3` | **`0` / `3`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~40-55 Div)`** | Single-set Spear+Buckler |

### What Changed Between Iterations

- **V1 -> V2:** Replaced `[58574] Reduced Mana` with `[17058] Reduced Resistances` (`-20%` Ele Res); purged the `Brutality II` pure-Phys trap and rebuilt `Rake` around `Wildwood Persistence` tri-elemental scaling (`Concentrated Area`, `Elemental Armament II`, `Deep Cuts II`, `Elemental Focus`, `Close Combat II`); routed `Crimson Assault [9085]` (permanent Aggravated Bleed + `50% more` Magnitude), `Forces of Nature` + `Primal Sundering` (`27%` Ele Pen), `Spectral Ward` + `Subterfuge Mask` EV/ES layering, and `Conservative Casting` + `Efficient Casting` Mana sustain; added `Wind Dancer` (`Clarity II`, `Maim`) and `Ghost Dance` (`Vitality I`); upgraded to ilvl 76 tri-ele `Jagged Spear` (`Soul Core of Citaqualotl`), `Ancient Buckler`, `Slipstrike Vest`, `Ancestral Tiara`, `Solar Amulet`, and three tri-ele + Mana-Regen rings — jumping Pinnacle sustained DPS from `723.0` (`22.3%` uptime) to `62,941.3` (`100.0%` uptime) with capped `75/75/75/75%` resists and `5,685` Phys / `19,579` Ele Max Hits.
- **V2 -> V3:** Replaced conditional `Close Combat II` with unconditional `Supercritical` so `combat_report` and `calc_stats` match identically (`158,827.6`), routed `Barbed Head [22817]` (`12%` faster Bleed) + `Fast Acting Toxins [55]` (`12%`) + small speed nodes (`15%`) and socketed two 4-mod jewels (`[32671] Wildwood Emerald I`, `[60735] Wildwood Sapphire I`, each adding `6%` faster Ailments + `17%` Crit Ailment Magnitude) alongside `Allocates Scent of Blood`; upgraded all slots to native `Crafted: true` ilvl 82 endgame rares: `Wildwood Fang` (`Spiked Spear`, `15%` faster Bleeding implicit, tri-ele `99-151` Fire / `80-121` Cold / `10-229` Light, `+4` Melee, `28%` AS, `65%` Crit, `Soul Core of Citaqualotl`), `Ritual Guard` (`Desert Buckler`, `29% increased Block chance` yielding **`25%` Block Chance**, `+2%` All Max Ele Res, `26%` EV->Deflection, `Perfect Iron Rune`), `Wildwood Shroud` (`Slipstrike Vest`, `26%` EV->Deflection, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Subterfuge Crown` (`Ancestral Tiara`, `33%` Crit, `Perfect Iron Rune`), `Bloodthorn Grips` (`Polished Bracers`, `+2` Melee, `33%` Crit, `16%` AS, `Perfect Body Rune`), `Wildwood Treads` (`Drakeskin Boots`, `35%` MS, `Farrul's Rune of the Chase`), `Ritual Heartstone` (`Solar Amulet`, `+13` Spirit implicit, `+3` Melee, `39%` Crit, `38%` Crit Bonus), 3-Ring suite (`Bloodflame Band` `Kinetic Ring` + `Wildwood Loop` `Vitalic Ring` + `Unfurled Signet` `Amethyst Ring`), and `Sigil-Woven Belt` (`Double Belt`, `Has 2 Charm Slot` + `25%` Charm Charges + `Intricate Sigils` = `3/3` Charms) — surging Pinnacle sustained DPS to **`158,827.6`** (`+152.3%` over V2), `77/77/77/75%` resists, `5,944` Phys / `22,019` Ele Max Hits, and `0` warnings / `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.4** | Smooth 0-warning, 0-invariant monotone curve (`L1 Explosive Spear` -> `L25 Rake + Herald of Blood` -> `L45 3-Ring Unfurled Finger + Wildwood Persistence + Wind Dancer` -> `L65 Mystic Attunement + Ghost Dance + capped 75/75/75/75% res` -> `L75 Intricate Sigils 3/3 Charms` -> `L80 capped 76/76/76/75% res`) with clean belt-matched Charms (`0/0 -> 2/2 -> 3/3`) and `100%` sustain from L45 onward; docked slightly for Act 2 Mana ramp and Act 4's transitional `56%` Lightning / `24%` Chaos resists. |
| `map_clear_qol` | 5.2 | 7.3 | **7.5** | High-tempo melee dash `Rake` (`1.55` APS, `1.445x` movement speed) inflicts instant `0.95s` Aggravated Bleeds that chain into `Herald of Blood` explosions (`6,334.9` Uncursed / `8,189.6` Cursed Pin Hit `TotalDPS`; `6,565.2` / `8,604.0` `CombinedDPS`) with `Parry` & `Spear Throw` utility on hand; grounded cleanly at the top of the `7.0–7.5` melee dash/prolif band without inflating into ranged screen-clear territory. |
| `sustained_boss_dps` | 2.5 | 7.2 | **7.8** | `158,827.6` honest Uncursed Pinnacle sustained DPS (`163,247.9` Std Boss; `163,860.1` Cursed with `Elemental Weakness`) via `17,204.8` Hit + `141,622.8` Aggravated Elemental Bleed at `100%` Bleed Chance and verified `100.0%` passive Mana sustain (`169.9/s` regen vs `85.4/s` cost, `+84.5/s` surplus), with zero fake `Blood Hunt`/`Rapid Assault` padding; solidly positioned in the upper tier of the `40k–200k` (`7.0–7.9`) Pinnacle band. |
| `survivability_recovery` | 4.0 | 7.5 | **7.6** | `2,852` Life + `2,873` ES (`5,944` Phys / `22,019` Ele / `17,154` Chaos Pinnacle Max Hits), `77/77/77/75%` resists (`+2%` All Max Ele Res on `Desert Buckler`), `25%` Block, `11,033` EV (`54%`), `6,289` Deflection (`39%`), `Ghost Dance`, `359.1/s` ES Recharge (`3.85s` delay), `Catalysis` (`5%` Phys as Ele), `Soul Core of Ticaba`, `Dampening Shield`, Corrupted Blood immunity, `Life from Death` (`3%` on kill), `31.4/s` Life Regen (`28.5/s` base x `1.10`), and `3/3` active Charms; grounded at `7.6` for melee boss proximity and tight `+1%` Cold Res overcap. |
| `budget_progression` | 6.8 | 7.0 | **6.5** | Single weapon set (`Spiked Spear` + `Desert Buckler`) with zero chase uniques or Lineage supports and a reliable `62.9k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares across 3 Rings (`Kinetic` + `Vitalic` + `Amethyst`), tri-ele `+4` Melee `Spiked Spear`, `+3` Melee `Solar Amulet`, `+2` Melee `Polished Bracers`, `Soul Core of Citaqualotl` & `Ticaba`, Perfect Runes, and two 4-mod jewels (`~40–55 Div`). |
| `pob2_accuracy` | 7.5 | 7.6 | **7.6** | `0` warnings and `0` `auditInvariants` across all 7 loadouts, `0` `empty_base_flags`, `0` `penetration_floor_caveat`, 100% legal native `Crafted: true` gear & jewels (`0` non-charm `mod.extra`), native `showAverage` + `TotalDPS + TotalDotDPS` parity; docked `-1.4` from `9.0` for 3 active `engineGaps` (`unmapped_skill_stat: Rake` Q20 distance multiplier, `unparsed_passive: Wildwood Persistence` missing-life recovery scaling, and `defence_or_companion_caveat: Deflection`). |
| **`overall` (mean)** | **5.17** | **7.30** | **7.40** | **Balanced, tanky 3-Ring `Wildwood Persistence` Tri-Elemental Aggravated Bleed `Rake` Ritualist.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.4 / 0.2 | 4.5 / 0.5 | `65 / 0 / 50` | 10 / 10 / 10 / 0 | 65 / 72 / 72 / 72 / 65 | 0 / 100 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 105.3 / 69.3 | 170.5 / 112.3 | `919 / 19 / 183` | 75 / 64 / 36 / 0 | 938 / 3,752 / 2,606 / 1,466 / 929 | 30 / 100 | `2/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 2,755.0 / 2,455.9 | 2,755.0 / 2,455.9 | `1,456 / 27 / 397` | 75 / 75 / 56 / 24 | 1,537 / 5,932 / 5,932 / 3,370 / 1,934 | 60 / 154 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 19,183.3 / 18,251.2 | 19,183.3 / 18,251.2 | `2,476 / 1,401 / 718` | 75 / 75 / 75 / 75 | 4,028 / 15,508 / 15,508 / 15,508 / 12,706 | 135 / 177 | `2/2` (`Double Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 62,473.5 / 59,690.8 | 62,473.5 / 59,690.8 | `2,827 / 2,319 / 753` | 75 / 75 / 75 / 75 | 5,347 / 20,584 / 20,584 / 20,584 / 15,946 | 133 / 177 | `3/3` (`Double Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 87,523.2 / 84,182.5 | 87,523.2 / 84,182.5 | `2,747 / 2,671 / 786` | 76 / 76 / 76 / 75 | 5,630 / 22,575 / 22,575 / 22,575 / 16,330 | 132 / 177 | `3/3` (`Double Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 163,247.9 / **158,827.6** | 163,247.9 / **158,827.6** | **`2,852 / 2,873 / 841`** | **77 / 77 / 77 / 75** | **5,944 / 22,019 / 22,019 / 22,019 / 17,154** | **132 / 178** | **`3/3` (`Double Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 112 / 86`, `Dex 198 / 157`, `Int 145 / 115` (all item & gem requirements met cleanly).
- **Sustain & `Wildwood Persistence` Recovery Disclosure:** `841` Max Mana; **`169.9/s` gross Mana Regeneration** (`169.9/s` `ManaRegenRecovery`, `0/s` Mana degen) vs **`85.4/s` continuous `Rake` cost** (`55` Mana at `1.55` APS) = **`+84.5/s` net passive Mana surplus (`100.0%` uptime)**; `LifeCost = 0`, `LifePerSecondCost = 0`, `LifePercentPerSecondCost = 0`. Live `LifeRegen = 31.4/s` (`LifeRegenRecovery = 31.4/s`, `LifeRecoveryRateMod = 1.10`) derives cleanly from `Vitality I`'s base `28.5/s` (`31.4 / 1.10`) scaled by small node `[58149] Life Recovery Rate` (`10%`), with **zero silent inflation** from `[62804] Wildwood Persistence` (whose missing-life recovery scaling is conservatively omitted as `unparsed_passive`).
- **Damage, Faster Bleeding, Penetration & Curse Parity:** Level 29 `Rake` (`1.55` APS, `16.95%` Crit Chance, `3.39x` Crit Multiplier, `11,078.8` AverageDamage, `100%` HitChance, `100%` Bleed Chance, `0.95s` Aggravated Bleed Duration) deals **`158,827.6`** Uncursed Pinnacle sustained/burst DPS (`17,204.8` Hit + `141,622.8` Bleed; `163,247.9` Standard Boss); secondary **`Herald of Blood`** deals **`6,334.9`** Uncursed (`2,307.3` AvgDmg) / **`8,189.6`** Cursed (`2,982.8` AvgDmg) Pinnacle Hit `TotalDPS` (`+ 230.2` / `+ 414.4` `TotalDotDPS` = **`6,565.2`** Uncursed / **`8,604.0`** Cursed `CombinedDPS`, `includeInFullDPS="false"`). Node-by-node **Faster Bleeding** totals **`66%`** (`Barbed Head [22817]` `12%` + `Fast Acting Toxins [55]` `12%` + `[8510]` `5%` + `[13030]` `5%` + `[22962]` `5%` + `Spiked Spear` implicit `15%` + `Wildwood Emerald I [32671]` `6%` + `Wildwood Sapphire I [60735]` `6%`). Node-by-node **Elemental Penetration** totals **`27%`** Fire / Cold / Lightning (`Forces of Nature [3985]` `15%` + `Primal Sundering [50884]` `12%`; `0%` from supports). Toggling disabled-by-default `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) increases `Rake` Pinnacle Hit DPS from `17,204.8` to `22,237.3` while leaving pre-mitigation `BleedDPS` at `141,622.8`, yielding **`163,860.1`** Cursed Pinnacle DPS.
- **Exact L90 Implicits, Runes & 3-Ring Scaling Audit:**
  - `Mystic Attunement [7068]` (`+25%` verified live in `ModDB` on `Ring 1`, `Ring 2`, `Ring 3`, `Amulet`); penalty node `[17058] Reduced Resistances` (`-20% to all Elemental Resistances`); live `Ring 3` (`Unfurled Signet`) A/B delta: **`+24,483.9` Pinnacle DPS**, `+39` Life, `+34.7/s` Mana Regen, `+55%` Lightning Res, `+12%` Chaos Res.
  - Exact L90 rolled implicits, enchants, and runes: `Wildwood Fang` (`Spiked Spear`: `Grants Skill: Spear Throw`, `Bleeding you inflict deals damage 15% faster`, 1 socket: `Soul Core of Citaqualotl` [`40% increased Elemental Damage with Attacks`]), `Ritual Guard` (`Desert Buckler`: `Grants Skill: Parry`, 1 socket: `Perfect Iron Rune`), `Wildwood Shroud` (`Slipstrike Vest`, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba` [`Hits against you have 50% reduced Critical Damage Bonus`]), `Subterfuge Crown` (`Ancestral Tiara`, 1 socket: `Perfect Iron Rune`), `Bloodthorn Grips` (`Polished Bracers`, 1 socket: `Perfect Body Rune` [`+90 to maximum Life`]), `Wildwood Treads` (`Drakeskin Boots`, 1 socket: `Farrul's Rune of the Chase` [`5% increased Movement Speed`]), `Ritual Heartstone` (`Solar Amulet`: `+13 to Spirit`, enchant `Allocates Scent of Blood`), `Bloodflame Band` (Ring 1 `Kinetic Ring`: `Adds 8 to 13 Physical Damage to Attacks`), `Wildwood Loop` (Ring 2 `Vitalic Ring`: `5% increased maximum Life`), `Unfurled Signet` (Ring 3 `Amethyst Ring`: `+10% to Chaos Resistance`), `Sigil-Woven Belt` (`Double Belt`: `Has 2 Charm Slot`, `25% increased Charm Charges gained` -> `3/3` Charms with `Intricate Sigils`).
- **Active Notables, Keystones & Jewels Verified Live:** Ascendancy (`Unfurled Finger` via `[17058] Reduced Resistances`, `Mystic Attunement`, `Intricate Sigils`, `Wildwood Persistence` via `[58149] Life Recovery Rate`), Anoint (`Scent of Blood`), 22 Active Tree Notables & Keystones (`Barbed Head`, `Catalysis`, `Conservative Casting`, `Crimson Assault` [Keystone], `Dampening Shield`, `Efficient Casting`, `Fast Acting Toxins`, `First Principle of the Hollow`, `Flow Like Water`, `Flow State`, `Forces of Nature`, `Insightfulness`, `Life from Death`, `Mindful Awareness`, `Perfectly Placed Knife`, `Primal Instinct`, `Primal Sundering`, `Pure Energy`, `Spectral Ward`, `Step Like Mist`, `Subterfuge Mask`, `Wasting` — zero dead notables), and 2 Socketed Rare Jewels (`Wildwood Emerald I` `[32671]`, `Wildwood Sapphire I` `[60735]`).

---

## Ledger Entry JSON

```json
{
  "slug": "rake_wildwood_bleed_ritualist",
  "name": "3-Ring Wildwood Elemental Bleed Rake & Herald of Blood Ritualist",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/huntress/ritualist/rake_wildwood_bleed_ritualist.xml",
  "reportPath": "docs/gauntlet/builds/huntress/ritualist/rake_wildwood_bleed_ritualist_report.md",
  "primarySkill": "Rake",
  "weaponSetup": "1H Spear (Spiked Spear) + Buckler (Desert Buckler) + 3 Rings",
  "researchLinks": [
    "https://poe2db.tw/us/Ritualist",
    "https://poe2db.tw/us/Unfurled_Finger",
    "https://poe2db.tw/us/Mystic_Attunement",
    "https://poe2db.tw/us/Intricate_Sigils",
    "https://poe2db.tw/us/Wildwood_Persistence",
    "https://poe2db.tw/us/Rake",
    "https://poe2db.tw/us/Herald_of_Blood",
    "https://poe2db.tw/us/Crimson_Assault",
    "https://mobalytics.gg/poe-2/huntress-builds",
    "https://maxroll.gg/poe2/build-guides",
    "https://www.poe-vault.com/poe2/guides",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+ritualist+rake+bleed+herald+of+blood"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Rake",
    "unparsed_passive: Wildwood Persistence",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.2,
        "sustained_boss_dps": 2.5,
        "survivability_recovery": 4.0,
        "budget_progression": 6.8,
        "pob2_accuracy": 7.5,
        "overall": 5.17
      },
      "sustainedDps": 723.0,
      "burstDps": 3246.9,
      "life": 3321,
      "es": 0,
      "maxHits": {
        "phys": 3321,
        "fire": 11861,
        "cold": 7220,
        "lightning": 4204,
        "chaos": 3321
      },
      "resists": {
        "fire": 75,
        "cold": 57,
        "lightning": 24,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.3,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.5,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.6,
        "overall": 7.3
      },
      "sustainedDps": 62941.3,
      "burstDps": 62941.3,
      "life": 2875,
      "es": 2607,
      "maxHits": {
        "phys": 5685,
        "fire": 19579,
        "cold": 19579,
        "lightning": 19579,
        "chaos": 16714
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
        "leveling_curve": 7.4,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 7.8,
        "survivability_recovery": 7.6,
        "budget_progression": 6.5,
        "pob2_accuracy": 7.6,
        "overall": 7.4
      },
      "sustainedDps": 158827.6,
      "burstDps": 158827.6,
      "life": 2852,
      "es": 2873,
      "maxHits": {
        "phys": 5944,
        "fire": 22019,
        "cold": 22019,
        "lightning": 22019,
        "chaos": 17154
      },
      "resists": {
        "fire": 77,
        "cold": 77,
        "lightning": 77,
        "chaos": 75
      },
      "budget": "High Endgame (~40-55 Div)"
    }
  }
}
```
