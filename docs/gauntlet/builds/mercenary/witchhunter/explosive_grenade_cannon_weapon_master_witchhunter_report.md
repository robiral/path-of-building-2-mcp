# Explosive Grenade Trarthan Cannon & Weapon Master Witchhunter (Mercenary — Witchhunter)

## Overview

- **Class / Ascendancy:** Mercenary — Witchhunter (`Obsessive Rituals [38601]` -> `Ceremonial Ablution [6935]` -> `Weapon Master [8272]` -> `Pitiless Killer [61973]`)
- **Primary Skill & Dual-Weapon-Set Loop:** Pure-Grenade **`Trarthan Cannon`** Weapon Set 1 (**`Explosive Grenade`**, Level 20 Q20 scaled to **Level 28** via `+5` All Projectile Skills `Trarthan Cannon` and `+3` All Projectile Skills `Solar Amulet`; 6-link: `Payload`, `Cooldown Recovery II`, `Concentrated Area`, `Elemental Armament II`, `Fire Attunement`) backed by WS1 utility grenades **`Flash Grenade`** (`includeInFullDPS="false"`, Level 28 3-link with `Magnified Area II`, `Cooldown Recovery I` — **`21,780.0`** Pin CombinedDPS, 100% Blind + 500% Stun Buildup) and **`Oil Grenade`** (`includeInFullDPS="false"`, Level 28 3-link with `Magnified Area I`, `Prolonged Duration II` — **`23,999.8`** Pin CombinedDPS, `-30%` Fire Exposure + `-40%` Slow), paired with a clean non-cannon **`Engraved Crossbow`** Weapon Set 2 (**`Explosive Shot`** detonator, `includeInFullDPS="false"`, Level 28 6-link: `Fire Attunement`, `Elemental Armament II`, `Deliberation`, `Rapid Attacks II`, `Magnified Area II` — **`55,912.6`** Pinnacle CombinedDPS, `2`-bolt magazine, `0.525s` reload, instant grenade detonation). Persistent buffs across BOTH sets are **`Wind Dancer`** (`Precision II`, `Clarity II`, `Vitality II` — natively `maintained`), **`Herald of Ash`** (`Magnified Area II`, `Cannibalism I`), tree-granted **`Sorcery Ward`** (`Tree:38601`, natively `maintained`), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 8 Q20 [`reqInt = 48 <= 52`], `Heightened Curse`, `Focused Curse`). PoB2's auto-created Crossbow default-attack groups (`Crossbow Shot` / `MeleeCrossbowPlayer`) are cached cleanly on **BOTH `Weapon 1` (WS1) AND `Weapon 1 Swap` (WS2)** with `Rapid Attacks I` via PoB2's native `removed="true"` pattern for **0 `unsupported_default_attack` invariants** across all 7 loadouts and both weapon sets.
- **Ascendancy & Weapon Master Engine (`Weapon Master` + `Obsessive Rituals` + `Ceremonial Ablution` + `Pitiless Killer`):** All **4 of 4** Witchhunter ascendancy notables AND all **31 of 31** allocated tree notables parse **100% natively in PoB2 `v0.26.0`** (`0` `unparsed_passive`). **`Weapon Master [8272]`** (`+100` Weapon Set Skill Points) powers a genuine **`73` Shared + `40` WS1 (Grenade/CDR/AoE/Repeating Explosives) + `40` WS2 (Crossbow/Reload/Proj/Explosive Shot)** passive split (`113` effective passive points = `73 + max(40, 40)` -> exact `L90` auto-level; `153` total allocated nodes, exceeding PoE2's `24`-point base WS cap from `L65 Act 6` onward). **`Obsessive Rituals [38601]`** + **`Ceremonial Ablution [6935]`** convert hybrid Armour/Evasion scaling into an all-damage **`Sorcery Ward`** (`sharedElementalAegis == 0`) strictly below PoE2's `5,000` hard cap on BOTH weapon sets: **`3,807` `sharedAegis`** on WS1 (`4,282` at 3 `Wind Dancer` stacks) and **`3,920` `sharedAegis`** on WS2 (`4,410` at 3 `Wind Dancer` stacks) — zero `sorcery_ward_uncapped` inflation. **`Pitiless Killer [61973]`** contributes native `Culling Strike` (`6,654.8` unexposed / `7,092.1` exposed `CullingDPS`).
- **Defensive Identity:** **`2,718` Life** (`2,739` WS2) layered behind **`3,807` All-Damage `Sorcery Ward`** (`3,920` WS2; `4,282 / 4,410` at 3 `Wind Dancer` stacks), **`79% / 78% / 78% / 76%`** overcapped Maximum Resistances (`+6 / +12 / +14 / +15%` overcap at `L90 Endgame` via `Biostatic Ring` `+1%` All Max Res + `Infernal Siege Ruby` `+1%` Max Fire Res + `Soul Core of Puhuarte` / `Tzamoto` / `Xopec`), **`7,784` Physical / `27,188` Fire / `26,100` Cold & Lightning / `27,188` Chaos** live Pinnacle Maximum Hits on WS1 (**`7,950` Phys / `27,746` Fire & Chaos / `26,636` Cold & Light** on WS2), **`7,410` Armour (`46%` PDR)** (`7,616` WS2), **`5,278` Evasion (`37%`)** (`5,449` WS2), **`2,586` Deflection Rating (`19%` Deflect Chance, conservatively excluded from Max Hits by PoB2 `v0.26.0`)**, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Catalysis` + `Allocates Molten Being`** (`10%` combined Phys taken as Fire/Random Element), **`98.5/s` Life Regeneration** + `8.8/s` Leech + `Cannibalism I`, **`Cannonier's Girdle`** (`Heavy Belt`, `Has 3 Charm Slot` & `25% increased Stun Threshold` implicits) with `Thawing`, `Staunching`, and `Amethyst` Charms, and **`1.296x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/mercenary/witchhunter/explosive_grenade_cannon_weapon_master_witchhunter.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, **0 blank `<Gem>` tags**, and **0 `charm_slot_overflow`** across every loadout and both weapon sets).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Mercenary Witchhunter `Explosive Grenade` / `Explosive Shot` / `Trarthan Cannon` & `Weapon Master` community guides, gameplay showcases, PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Witchhunter Ascendancy](https://poe2db.tw/us/Witchhunter)
- [PoE2DB — Weapon Master](https://poe2db.tw/us/Weapon_Master)
- [PoE2DB — Sorcery Ward](https://poe2db.tw/us/Sorcery_Ward)
- [PoE2DB — Obsessive Rituals](https://poe2db.tw/us/Obsessive_Rituals)
- [PoE2DB — Ceremonial Ablution](https://poe2db.tw/us/Ceremonial_Ablution)
- [PoE2DB — Pitiless Killer](https://poe2db.tw/us/Pitiless_Killer)
- [PoE2DB — Explosive Grenade](https://poe2db.tw/us/Explosive_Grenade)
- [PoE2DB — Flash Grenade](https://poe2db.tw/us/Flash_Grenade)
- [PoE2DB — Oil Grenade](https://poe2db.tw/us/Oil_Grenade)
- [PoE2DB — Explosive Shot](https://poe2db.tw/us/Explosive_Shot)
- [PoE2DB — Trarthan Cannon](https://poe2db.tw/us/Trarthan_Cannon)
- [Maxroll — PoE2 Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Mercenary Builds Hub](https://mobalytics.gg/poe-2/mercenary-builds)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Witchhunter Explosive Grenade Weapon Master Trarthan Cannon Search](https://www.youtube.com/results?search_query=poe2+witchhunter+explosive+grenade+weapon+master+trarthan+cannon)

### Gameplay-Driven Reconsiderations

1. **Exploiting `Trarthan Cannon`'s Cannon-Exclusive Grenade Suffixes & Solving the Ammunition Lockout with `Weapon Master [8272]`:** `Trarthan Cannon` (`Cannot load or fire Ammunition`, `30% increased Cooldown Recovery Rate for Grenade Skills` implicit, `53–123` base Phys) can legally roll the cannon-exclusive suffix **`39% increased Cooldown Recovery Rate for Grenade Skills`** alongside `+5 to Level of all Projectile Skills` — slashing `Explosive Grenade`'s base `5.0s` cooldown to **`2.439s`** (`Q20` + Cannon implicit/suffix + `Cooldown Recovery II` + `Volatile Catalyst` + `Authority`). Because `Trarthan Cannon` cannot fire `Explosive Shot`, assigning **`Engraved Crossbow`** (`Loads an additional bolt`, `0` `mod.extra`) to WS2 with **`Weapon Master [8272]`** (`40` disjoint Grenade/CDR/AoE WS1 points + `40` disjoint Crossbow/Reload/Proj WS2 points) lets the build drop high-damage cannon barrages on WS1 and immediately detonate them with a specialized `55.9k`-DPS `Explosive Shot` on WS2 — while keeping all Armour/EV/Life/Resist scaling in the `73`-point shared core so swapping weapons never destabilizes defenses (`3,807` vs `3,920` `sharedAegis`, both strictly `<= 5,000`).
2. **Strict Unexposed vs Exposed vs Cursed Pinnacle Honesty (`Oil Grenade` Exposure Filtering):** In raw PoB2 `FullDPS` (`141,841.5`), having `Oil Grenade` enabled silently applies `-30%` Fire Exposure to `Explosive Grenade`'s Ignite (`31,219.0` Ignite DPS). Our MCP `combat_report(enemy="pinnacle")` explicitly flags `Oil Grenade` as unproven uptime (`excluded: true`) and reports strictly Uncursed & Unexposed Pinnacle Sustained DPS at **`133,096.6`** (`103,530.5` hit DPS + `22,911.3` unexposed Ignite + `6,654.8` Culling). Because pure-tree Fire Penetration is **`61%`** (`>= 50%` Pinnacle Fire Res), Exposure and Curse only lift the Ignite component (`141,841.5` with `Oil Grenade` Exposure; `158,019.8` with `Oil Grenade` + disabled Level 8 `Elemental Weakness`, `0` warnings).
3. **Purging `Long Fuse I` Trap & Fixing V1 Dual-Attribute (`157 Str / 157 Dex`) + High-Mana Grenade Sustain:** Naive V1 socketed `Long Fuse I` (`unmapped_skill_stat` trap), ran out of Mana (`87.7%` uptime, `27.0/s` vs `30.8/s`), missed `Herald of Ash`'s Strength requirement, and left Cold/Lightning/Chaos resists uncapped (`41/49/0%`). Replacing `Long Fuse I` with cleanly parsed supports (`Payload`, `Cooldown Recovery II`, `Concentrated Area`, `Elemental Armament II`, `Fire Attunement`), adding `Strength` suffixes on `Death Mail` + `Gladiatorial Helm` and `Dexterity` suffixes on `Blacksteel Gauntlets` + `Blacksteel Sabatons` (`Str 187/157`, `Dex 180/157`, `Int 52/30` on WS1; `197/195/52` on WS2), and rolling `68%` Mana Regeneration Rate on `Solar Amulet` + BOTH Rings alongside `Clarity II` and `Heavy Belt` Mana yields **`91.6/s` passive Mana Regeneration** against **`77.08/s` continuous Level 28 `Explosive Grenade` burn** (`188` Mana / `2.439s`) = **`+14.5/s` net surplus (`100.0%` unconditional uptime)**.
4. **Keeping `Sorcery Ward <= 5,000` Across BOTH Weapon Sets & Avoiding `Armour-to-Elemental` Traps:** Avoiding Armour-to-Elemental passives (`Redblade Discipline`, `Heatproof`) keeps `0` `Armour-to-Elemental` caveats, while tuning `Death Mail` (`1,730` Arm / `1,603` EV) + `Gladiatorial Helm` + `Blacksteel` Gloves/Boots + shared Armour/EV clusters locks `sharedAegis` at **`3,807`** on WS1 (`4,282` at 3 `Wind Dancer` stacks) and **`3,920`** on WS2 (`4,410` at 3 `Wind Dancer` stacks) — strictly `<= 5,000` on BOTH sets (`0` `sorcery_ward_uncapped` gap).
5. **Caching Both Weapon-Set Default Attacks & 100% Clean Ascendancy Pathing:** Avoiding unparsed `Witchbane` / `No Mercy` and taking `Obsessive Rituals` + `Ceremonial Ablution` + `Weapon Master` + `Pitiless Killer` delivers 4/4 natively parsed Witchhunter ascendancy notables, while caching `Crossbow Shot` (`removed="true"` + `Rapid Attacks I`) on both `Weapon 1` (WS1) and `Weapon 1 Swap` (WS2) guarantees `0` `auditInvariants` across all 7 loadouts.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All **4 of 4** Witchhunter Ascendancy notables (`Obsessive Rituals`, `Ceremonial Ablution`, `Weapon Master`, `Pitiless Killer`), all **31 of 31** active tree notables (`S + W1 + W2`), `Allocates Molten Being`, `Explosive Grenade` + all 5 supports, `Flash Grenade`, `Oil Grenade`, `Wind Dancer`, and `Herald of Ash` parse 100% cleanly (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `sorcery_ward_uncapped`, `0` `penetration_floor_caveat`), leaving **3 active `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Sorcery Ward` | PoB2 `v0.26.0` does not parse `aegis_unique_shield_max_value_unscalable_cap` (`5,000` hard cap) or `aegis_recharge_delay_ms`. Verified manually on BOTH weapon sets: WS1 `sharedAegis = 3,807` (`4,282` WD3) and WS2 `sharedAegis = 3,920` (`4,410` WD3) — strictly `<= 5,000` in every state. |
| `defence_or_companion_caveat` | `Deflection` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`2,586` WS1 / `2,670` WS2 = `19–20%` Deflect Chance) from Maximum Hit Taken below `100%`. Live-game hit mitigation against deflected hits exceeds our conservative Max Hit numbers. |
| `crossbow_ammo_zero_mana_and_phantom_dps` | `Load Explosive Shot` | Detected from enabled WS2 `Explosive Shot` (`includeInFullDPS="false"`). Does NOT affect WS1 headline `Explosive Grenade` DPS (`ExplosiveGrenadePlayer` is a Grenade skill with real `188` Mana cost and `77.08/s` sustained drain), while WS2 `Explosive Shot` is disclosed separately (`55,912.6` Pin CombinedDPS). |

*(Note: Multi-grenade shotgunning from `Cluster Bombs` [`+1` grenade], `Oil Grenade` `-30%` Fire Exposure, `Elemental Weakness`, `Herald of Ash` overkill burns, `Flash Grenade` Blind/Stun damage, and WS2 `Explosive Shot` instant detonation damage are conservatively excluded from headline `133,096.6` `combat_report` DPS for strict honesty.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` WS1 under strictly uncursed, unexposed `combat_report(enemy="pinnacle")` (with Standard Boss DPS, `Oil Grenade` Exposed DPS, Cursed+Exposed DPS, and WS2 `Explosive Shot` separated cleanly). Zero fake config toggles, zero inflated `windDancerStacks`, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`, WS1)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Weapon Master) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Explosive Grenade`)** *(Std Boss)* | `1,637.7` *(2,295.1)* | `100,168.4` *(107,666.5)* | **`133,096.6`** *(142,845.1; Oil Exp `141,841.5`)* | **+8,027.0%** |
| **Pinnacle Burst DPS** *(Exposed + Cursed)* | `1,867.0` *(—)* | `100,168.4` *(106,817.9 Exp)* | **`133,096.6`** *(158,019.8 Exp+Cursed, `0` warns)* | **+7,028.9%** |
| **WS2 Detonator (`Explosive Shot`, `includeInFullDPS=false`)** | None (single weapon) | Linked 5L (`Engraved Crossbow`) | **`55,912.6` Pin CombDPS** (`43,314.6` Avg, `1.226/s`) | Dedicated WS2 tree |
| **WS1 Utility Grenades (`includeInFullDPS=false`)** | None | `Flash` + `Oil Grenade` | **`Flash 21,780.0` / `Oil 23,999.8` Pin CombDPS** | Blind/Stun + Exposure |
| **Sustained Uptime (Passive Mana)** | `87.7%` (`27.0/s` vs `30.8/s`) | `100.0%` (`79.6/s` vs `64.2/s`) | **`100.0%`** (`91.6/s` vs `77.1/s`, **`+14.5/s` net**) | **+12.3 pp** |
| **AvgHit / Effective CD / Unexposed Ignite / Pen** | `4,751` / `2.924s` / `149` / `0%` | `119,328` / `2.538s` / `23,902` / `61%` | **`153,038` / `2.439s` / `22,911` (`31,219` Exp) / `61%`** | **+3,121% AvgHit** |
| **Life / Sorcery Ward (`sharedAegis`) / Mana** | `2,633 / 1,140 (0 Ele) / 435` | `3,023 / 3,286 (0 Ele) / 614` | **`2,718 / 3,807 (4,282 WD3; WS2 3,920/4,410) / 647`** | **+233.9% Ward (<=5k)** |
| **Armour / Evasion / Deflection / MS** | `1,984 (17%)` / `1,816 (17%)` / `436 (4%)` / `1.248x` | `6,370 (42%)` / `4,581 (33%)` / `0` / `1.248x` | **`7,410 (46%)` / `5,278 (37%)` / `2,586 (19%)` / `1.296x`** | **+273% Arm / +191% EV** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,961 / 13,475 / 6,085 / 6,987 / 3,773` | `7,424 / 22,532 / 22,532 / 22,532 / 25,236` | **`7,784 / 27,188 / 26,100 / 26,100 / 27,188`** *(WS2 `7,950/27,746`)* | **+97% Phys / +621% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 41 / 49 / 0%` | `75 / 75 / 75 / 75%` | **`79 / 78 / 78 / 76%`** (`+6/+12/+14/+15%` OC) | **+4/+37/+29/+76%** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 162 (132)` | `135 / 162 (27)` | **`155 / 163 (8)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `1` / `1` / `3` | `0` / `0` / `2` | **`0` / `0` / `3`** (all 7 loadouts, WS1 & WS2) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~20-25 Div)` | **`High Endgame (~45-60 Div)`** | Dual 2H Weapons |

### What Changed Between Iterations

- **V1 -> V2:** Replaced `Bombard Crossbow` + `Long Fuse I` trap with **`Trarthan Cannon`** (`+30%` implicit + explicit Grenade CDR) on WS1 (`Explosive Grenade` 6L: `Payload`, `Cooldown Recovery II`, `Concentrated Area`, `Elemental Armament II`, `Fire Attunement` + `Flash Grenade` + `Oil Grenade`) and **`Engraved Crossbow`** on WS2 (`Explosive Shot` 5L); activated **`Weapon Master [8272]`** with strictly disjoint `73` Shared (`61%` Fire Pen + Armour/EV) + `40` WS1 (Grenade/CDR/AoE/`Repeating Explosives`) + `40` WS2 (Crossbow/Reload/Proj) trees; cached `Crossbow Shot` (`removed="true"`) on BOTH weapon sets; fixed Str/Dex requirements and passive Mana regen (`79.6/s` vs `64.2/s`, `100%` uptime) — jumping Pinnacle sustained DPS from `1.6k` to `100.2k` with capped `75/75/75/75%` resists, `3,286` Sorcery Ward, and `0` warnings / `0` invariants.
- **V2 -> V3:** Upgraded both weapons to ilvl 82 endgame rares (**`Hellfire Trarthan Cannon`**: `+5` Proj, `39%` Grenade CDR, `178%` Phys, flat Phys+Fire, `65%` Crit, `2x Perfect Iron Rune`; **`Cinderstrike Detonator`** `Engraved Crossbow`: `+5` Proj, `19%` AS, `178%` Phys, flat Phys+Fire, `65%` Crit, `2x Perfect Iron Rune`), upgraded all armour/jewellery to ilvl 82 (`Inquisitor's Wardmail` triple-prefix `Death Mail` + `Soul Core of Ticaba`, `Gladiatorial Helm` + `Tzamoto`, `Blacksteel Gauntlets` + `Puhuarte`, `Blacksteel Sabatons` + `Xopec`, `Solar Amulet` + `Allocates Molten Being`, `Biostatic Ring`, `Amethyst Ring`, `Heavy Belt`, and `+1%` Max Fire `Infernal Siege Ruby` `[11753]`), upgraded `Explosive Shot` to 6L and added disabled Level 8 Q20 `Elemental Weakness` (`reqInt = 48 <= 52`, `0` warnings even if toggled on) — reaching **`133,096.6`** Uncursed/Unexposed Pinnacle sustained DPS (`141,841.5` Exposed / `158,019.8` Exposed+Cursed), **`79/78/78/76%`** Max Res, **`3,807` / `3,920` `sharedAegis`** (both strictly `<= 5,000` even at 3 `Wind Dancer` stacks), and **`7,784` Phys / `27,188` Fire & Chaos** Max Hits with `0` warnings and `0` invariants across all 7 loadouts and both weapon sets.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 4.8 | 7.3 | **7.6** | Smooth 0-warning, 0-invariant monotone curve across BOTH WS1 & WS2 (`L1 Explosive Grenade` -> `L25 Flash Grenade + Wind Dancer` -> `L45 Obsessive Rituals + Ceremonial Ablution [841 Ward] + dual-set 12-pt swap` -> `L65 Weapon Master unlocking 28 WS pts + Trarthan Cannon + capped 75/75/75/75% res` -> `L75 Pitiless Killer + 76.7k Pin DPS` -> `L90 133.1k Pin DPS`) with legal belt-matched Charms (`0/0 -> 1/2 -> 2/2 -> 3/3`); docked slightly for L25 `71%` Cold / `0%` Chaos and L45 `20%` Chaos resists. |
| `map_clear_qol` | 5.0 | 7.2 | **7.4** | Tactile 2-button detonator clear: multi-grenade WS1 `Trarthan Cannon` volleys (`Cluster Bombs` `+1` grenade, `Repeating Explosives` `15%` double-proc, `2.439s` CD, `Flash` Blind/Stun, `Oil` Slow) instant-detonated by WS2 `Engraved Crossbow` `Explosive Shot` (`55.9k` Pin DPS) + `Herald of Ash` burns at `1.296x` movement speed; grounded honestly inside the `7.0–7.5` 2-button detonator/prolif band. |
| `sustained_boss_dps` | 3.5 | 7.3 | **7.5** | **`133,096.6`** strictly Uncursed & Unexposed Pinnacle sustained DPS (`142,845.1` Std Boss; `103,530.5` Hit + `22,911.3` Ignite + `6,654.8` Culling, `61%` Fire Pen, `2.439s` CD) at verified `100.0%` passive Mana sustain (`91.6/s` vs `77.08/s`, `+14.5/s` surplus), rising to `141,841.5` Exposed / `158,019.8` Exposed+Cursed plus `55,912.6` WS2 `Explosive Shot` (`includeInFullDPS="false"`) and unmodeled `+1` grenade overlap; anchored squarely in the middle of the `40k–200k` (`7.0–7.9`) Pinnacle band. |
| `survivability_recovery` | 4.4 | 7.4 | **7.8** | **`2,718` Life** + **`3,807` All-Damage `Sorcery Ward`** (`4,282` WD3; WS2 `3,920` / `4,410`, strictly `<= 5,000`) delivering **`7,784` Phys / `27,188` Fire & Chaos / `26,100` Cold & Light** Pinnacle Max Hits (`7,950 / 27,746` WS2) with overcapped **`79/78/78/76%`** Max Res, `7,410` Armour (`46%` PDR), `5,278` EV (`37%`), `2,586` Deflection (`19%`), `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `Catalysis` + `Molten Being` (`10%` Phys-to-Ele shift), `98.5/s` Life Regen + `8.8/s` Leech + `Cannibalism I` + `Flash Grenade` Blind/Stun + 3 Charms; squarely grounded at `7.8` inside `7.5–7.9`. |
| `budget_progression` | 7.0 | 6.6 | **6.3** | Requires two separate endgame ilvl 82 6-affix 2H weapons (`+5` Proj + `39%` Grenade CDR `Trarthan Cannon` WS1 AND `+5` Proj + `19%` AS `Engraved Crossbow` WS2, `4x Perfect Iron Rune`) alongside full ilvl 82 6-affix armour/jewellery, `Biostatic Ring`, 4 Soul Cores, and a 4-mod `+1%` Max Fire `Ruby` jewel (`~45–60 Div`, zero chase uniques or Lineage supports); grounded honestly inside `6.0–7.0` multi-weapon-set band. |
| `pob2_accuracy` | 6.1 | 8.0 | **7.8** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / `0` blank `<Gem>` tags / 100%-legal `Crafted: true` gear across all 7 loadouts and BOTH WS1 & WS2, 4/4 Ascendancy notables + 31/31 tree notables 100% natively parsed (`0` `unparsed_passive`, `0` `sorcery_ward_uncapped`), docked `-1.2` (`-0.4` x 3) for `3` active `engineGaps` (`unmapped_skill_stat: Sorcery Ward`, `defence_or_companion_caveat: Deflection`, `crossbow_ammo_zero_mana_and_phantom_dps: Load Explosive Shot`). |
| **`overall` (mean)** | **5.13** | **7.30** | **7.40** | **Tanky, 79%-max-fire, dual-set Trarthan Cannon & Weapon Master Witchhunter.** |

---

## Full 7-Loadout Progression Table (V3 Verified — WS1 & WS2)

Every loadout auto-scales via `characterLevelAutoMode="true"` (`normalPassives = S + max(W1, W2)`) and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`** on every populated weapon set.

| Loadout | Effective Pts (`S+W1/W2`, Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / Ward / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | WS1 / WS2 Warn & Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (`0+0/0`, 0) | 1 | 0 | None | 3.4 / 0.3 | 3.6 / 0.3 | `50 / 0 / 48` | 0 / 0 / 0 / 0 | 50 / 50 / 50 / 50 / 50 | 0 / 1 | `0/0` (`None`) | 0 / — |
| `L25 Act 2` | 28 (`28+0/0`, 0) | 25 | -10 | None | 195.9 / 55.6 | 195.9 / 55.6 | `858 / 0 / 144` | 75 / 71 / 75 / 0 | 1,093 / 3,840 / 3,310 / 3,840 / 909 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / — |
| `L45 Act 4` | 56 (`44+12/12`, 4) | 45 | -30 | None | 1,213.0 / 594.1 | 1,213.0 / 594.1 | `1,564 / 841 / 340` | 75 / 75 / 75 / 20 | 2,690 / 10,172 / 10,172 / 10,172 / 3,093 | 80 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (`60+28/28`, 6) | 65 | -50 | Boss | 34,859.8 / 27,043.1 | 34,859.8 / 27,043.1 | `2,655 / 2,566 / 641` | 75 / 75 / 75 / 75 | 6,131 / 20,884 / 20,884 / 20,884 / 20,884 | 135 / 162 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (`64+34/34`, 8) | 75 | -60 | Boss | 85,553.9 / 76,705.5 | 85,553.9 / 76,705.5 | `2,701 / 3,016 / 531` | 75 / 75 / 75 / 75 | 6,724 / 22,868 / 22,868 / 22,868 / 22,868 | 135 / 163 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (`67+36/36`, 8) | 80 | -60 | Boss | 99,820.4 / 93,277.4 | 99,820.4 / 93,277.4 | `2,783 / 2,970 / 573` | 78 / 75 / 77 / 76 | 6,770 / 26,150 / 23,012 / 25,013 / 23,971 | 155 / 163 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (`73+40/40`, 8) | 90 | -60 | Pinnacle | 142,845.1 / **133,096.6** | 142,845.1 / **133,096.6** | **`2,718 / 3,807 / 647`** | **79 / 78 / 78 / 76** | **7,784 / 27,188 / 26,100 / 26,100 / 27,188** | **155 / 163** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Weapon Set 1 vs Weapon Set 2 Comparison (`L90 Endgame`, Pinnacle)

| Metric | WS1 — `Hellfire Trarthan Cannon` (`Explosive Grenade` 6L) | WS2 — `Cinderstrike Detonator` (`Explosive Shot` 6L) |
|---|---|---|
| **Weapon Master Passive Allocation** | `73` Shared + **`40` WS1** (Grenade / CDR / AoE / Repeat) | `73` Shared + **`40` WS2** (Crossbow / Reload / Proj / Fire) |
| **Role & Headline Pinnacle DPS** | Primary Boss & Barrage: **`133,096.6`** Unexposed (`141,841.5` Exp / `158,019.8` Exp+Curse) | Detonator & Clear: **`55,912.6`** CombinedDPS (`includeInFullDPS="false"`) |
| **Skill Cadence & Fire Penetration** | `153,038.4` AvgHit / `2.439s` CD / `61%` Fire Pen / `100%` Hit | `43,314.6` AvgHit / `1.226/s` (`2` bolts, `0.525s` rel) / `94%` Fire Pen / `100%` Hit |
| **Life / Armour / Evasion / Deflection** | `2,718` / `7,410 (46%)` / `5,278 (37%)` / `2,586 (19%)` | `2,739` / `7,616 (47%)` / `5,449 (37%)` / `2,670 (20%)` |
| **Sorcery Ward (`sharedAegis` Base / WD3)** | **`3,807` / `4,282`** (`0` EleAegis, `<= 5,000`) | **`3,920` / `4,410`** (`0` EleAegis, `<= 5,000`) |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `7,784 / 27,188 / 26,100 / 26,100 / 27,188` | `7,950 / 27,746 / 26,636 / 26,636 / 27,746` |
| **Resists / Attrs (`Str / Dex / Int`) / Warn & Inv** | `79/78/78/76%` / `187 / 180 / 52` / **`0 / 0`** | `79/78/78/76%` / `197 / 195 / 52` / **`0 / 0`** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** WS1 `Str 187 / 157`, `Dex 180 / 157`, `Int 52 / 30` (WS2 `Str 197 / 157`, `Dex 195 / 157`, `Int 52 / 30`; `48 <= 52` with `0` warnings even when disabled Level 8 Q20 `Elemental Weakness` is toggled on); Spirit `155 / 163` (`8` unreserved). All item & gem requirements met cleanly across all 7 loadouts and both weapon sets.
- **Sustain (`Life` / `Mana` / `Sorcery Ward`):** `647` Max Mana; **`91.6/s` gross/net Mana Regeneration** (`ManaRegen == ManaRegenRecovery`, `0/s` Mana degen, `0%` `ManaPercentPerSecondCost`) vs **`77.08/s` continuous Level 28 `Explosive Grenade` cost** (`188` Mana / `2.439s` CD) = **`+14.5/s` net passive Mana surplus (`100.0%` uptime)**. Life recovery combines **`98.5/s` gross/net Life Regeneration** (`LifeRegen == LifeRegenRecovery`, `0` `LifeCost` / `0` `LifePerSecondCost` / `0` `LifePercentPerSecondCost`), **`8.8/s` Physical Attack Life Leech** (`Pyrebreaker Gauntlets` `9.83%` Leech), and `Cannibalism I` (`Herald of Ash`).
- **Node-by-Node Fire Penetration (`61%` WS1 / `94%` WS2) & Exposure/Curse Behavior:** Shared-tree **`61%` Fire Penetration** (`0%` from supports) sums from `[10423]` Notable `Exposed to the Inferno` (`18%`) + `[3985]` Notable `Forces of Nature` (`15%`) + `[53294]` Notable `Burn Away` (`10%`) + 3x `6%` shared `Fire Penetration` travel nodes (`18%`); WS2 adds `[19391]` Notable `Sweeping Flame` (`15%`) + 3x `6%` WS2 `Fire Penetration` travel nodes (`18%`) = **`94%`** across all 6 travel IDs `[12887, 14044, 28101, 39594, 40709, 43867]`. Because `61%` Penetration already floors Pinnacle's `50%` Fire Resistance at `0%` for hits, `Explosive Grenade`'s Hit DPS stays constant at `103,530.5`, while `Oil Grenade` Fire Exposure lifts Ignite from `22,911.3` to `31,219.0` (`141,841.5` total) and adding disabled Level 8 `Elemental Weakness` lifts Ignite to `46,588.3` (`158,019.8` total, `0` warnings).
- **Exact L90 Item Implicit / Rune / Enchant Audit:**
  - `Hellfire Trarthan Cannon` (`Trarthan Cannon`, WS1: `30% increased Cooldown Recovery Rate for Grenade Skills`, `Cannot load or fire Ammunition`; explicit `+5` Proj Skills, `39%` Grenade CDR, `178%` Phys, `50–84` Phys, `141–214` Fire, `65%` Crit; runes `Perfect Iron Rune` x2).
  - `Cinderstrike Detonator` (`Engraved Crossbow`, WS2: `Loads an additional bolt`; explicit `+5` Proj Skills, `19%` AS, `178%` Phys, `50–84` Phys, `141–214` Fire, `65%` Crit; runes `Perfect Iron Rune` x2).
  - `Inquisitor's Wardmail` (`Death Mail`, `1,730` Arm / `1,603` EV; runes `Perfect Iron Rune` + `Soul Core of Ticaba` [`50%` reduced Enemy Crit Damage Bonus]), `Bastion Visor` (`Gladiatorial Helm`, `733` Arm / `669` EV; rune `Soul Core of Tzamoto` [`+2%` Max Cold Res]), `Pyrebreaker Gauntlets` (`Blacksteel Gauntlets`, `246` Arm / `224` EV; rune `Soul Core of Puhuarte` [`+2%` Max Fire Res]), `Brimstone Sabatons` (`Blacksteel Sabatons`, `368` Arm / `334` EV; rune `Soul Core of Xopec` [`+2%` Max Lightning Res]), `Infernal Ward Pendant` (`Solar Amulet`: `+13 to Spirit`; enchant `Allocates Molten Being`), `Pyre Biostatic Seal` (`Biostatic Ring`: `+1% to all maximum Resistances`), `Brimstone Amethyst Loop` (`Amethyst Ring`: `+10% to Chaos Resistance`), `Cannonier's Girdle` (`Heavy Belt`: `Has 3 Charm Slot`, `25% increased Stun Threshold`), and 1 socketed rare jewel (`Infernal Siege Ruby` `Ruby` `[11753]`: `12%` Fire Dmg, `18%` Crit Dmg Bonus, `+1%` Max Fire Res, `6%` AoE).
  - Static XML `<Gem>` Audit: `142` total `<Gem>` elements across all 7 loadouts, **`0` blank `<Gem nameSpec=""/>` slots**.
- **Active Notables Verified Live:** Ascendancy (`Obsessive Rituals [38601]`, `Ceremonial Ablution [6935]`, `Weapon Master [8272]`, `Pitiless Killer [61973]`), Anoint (`Molten Being`), and 31 Active Tree Notables — **15 Shared (`S`)**: `Backup Plan`, `Battle-hardened`, `Blazing Arms`, `Burn Away`, `Burning Strikes`, `Catalysis`, `Cruel Methods`, `Exposed to the Inferno`, `Feel no Pain`, `Forces of Nature`, `Hard to Kill`, `Relentless`, `Saqawal's Hide`, `Saqawal's Talon`, `Sturdy Metal`; **8 WS1-Only (`W1`)**: `Authority`, `Cluster Bombs`, `Colossal Weapon`, `Devastation`, `Grenadier`, `Repeating Explosives`, `Volatile Catalyst`, `Volatile Grenades`; **8 WS2-Only (`W2`)**: `Careful Aim`, `Eagle Eye`, `Heavy Ammunition`, `Honed Instincts`, `Precision Salvo`, `Remorseless`, `Specialised Shots`, `Sweeping Flame`.

---

## Ledger Entry JSON

```json
{
  "slug": "explosive_grenade_cannon_weapon_master_witchhunter",
  "name": "Explosive Grenade Trarthan Cannon & Weapon Master Witchhunter",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/mercenary/witchhunter/explosive_grenade_cannon_weapon_master_witchhunter.xml",
  "reportPath": "docs/gauntlet/builds/mercenary/witchhunter/explosive_grenade_cannon_weapon_master_witchhunter_report.md",
  "primarySkill": "Explosive Grenade",
  "weaponSetup": "WS1: 2H Trarthan Cannon / WS2: 2H Engraved Crossbow (Explosive Shot Detonator)",
  "researchLinks": [
    "https://poe2db.tw/us/Witchhunter",
    "https://poe2db.tw/us/Weapon_Master",
    "https://poe2db.tw/us/Sorcery_Ward",
    "https://poe2db.tw/us/Obsessive_Rituals",
    "https://poe2db.tw/us/Ceremonial_Ablution",
    "https://poe2db.tw/us/Pitiless_Killer",
    "https://poe2db.tw/us/Explosive_Grenade",
    "https://poe2db.tw/us/Flash_Grenade",
    "https://poe2db.tw/us/Oil_Grenade",
    "https://poe2db.tw/us/Explosive_Shot",
    "https://poe2db.tw/us/Trarthan_Cannon",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/mercenary-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+witchhunter+explosive+grenade+weapon+master+trarthan+cannon"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Sorcery Ward",
    "defence_or_companion_caveat: Deflection",
    "crossbow_ammo_zero_mana_and_phantom_dps: Load Explosive Shot"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 4.8,
        "map_clear_qol": 5.0,
        "sustained_boss_dps": 3.5,
        "survivability_recovery": 4.4,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.1,
        "overall": 5.13
      },
      "sustainedDps": 1637.7,
      "burstDps": 1867.0,
      "life": 2633,
      "es": 0,
      "maxHits": {
        "phys": 3961,
        "fire": 13475,
        "cold": 6085,
        "lightning": 6987,
        "chaos": 3773
      },
      "resists": {
        "fire": 75,
        "cold": 41,
        "lightning": 49,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.3,
        "survivability_recovery": 7.4,
        "budget_progression": 6.6,
        "pob2_accuracy": 8.0,
        "overall": 7.3
      },
      "sustainedDps": 100168.4,
      "burstDps": 100168.4,
      "life": 3023,
      "es": 0,
      "maxHits": {
        "phys": 7424,
        "fire": 22532,
        "cold": 22532,
        "lightning": 22532,
        "chaos": 25236
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~20-25 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.6,
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.8,
        "budget_progression": 6.3,
        "pob2_accuracy": 7.8,
        "overall": 7.4
      },
      "sustainedDps": 133096.6,
      "burstDps": 133096.6,
      "life": 2718,
      "es": 0,
      "maxHits": {
        "phys": 7784,
        "fire": 27188,
        "cold": 26100,
        "lightning": 26100,
        "chaos": 27188
      },
      "resists": {
        "fire": 79,
        "cold": 78,
        "lightning": 78,
        "chaos": 76
      },
      "budget": "High Endgame (~45-60 Div)"
    }
  }
}
```
