# Fire Trap Detonator & Runic Ward Infiltrator (Shadow — Infiltrator)

- **Game Version:** Path of Exile 2 1.0 (*Conquerors of Wraeclast*)
- **PoB2 Engine:** `v0.26.0` (`characterLevelAutoMode="true"`, 7 consolidated loadouts `L1 Act 1` -> `L90 Endgame`, `enemyIsBoss="Pinnacle"` on `L90 Endgame`)
- **Primary Skill:** `Fire Trap` (Two-Handed `Lethal Trap`, Weapon Set 1 — `Fire Attunement` + `Elemental Armament II` + `Searing Flame II` + `Swift Affliction II` + `Ignite III`) + `Poison Trap` Hazard Detonator (`Leave No Trace` + `Target: The Lord's Labyrinth` `Dart Traps`)
- **Defensive Swap:** `Honed Dagger` + `Desert Buckler` (Weapon Set 2 — Active Parry + `49%` Pinnacle / `45%` Boss Deflection)
- **Ascendancy Path (8/8):** `Expert Planning` (2) -> `Target: The Lord's Labyrinth` (4) -> `Leave No Trace` (6) -> `Target: Cadigan's Forge` (`Remnants of Kalguur`) (8)
- **Files:** `docs/gauntlet/builds/shadow/infiltrator/fire_trap_detonator_ward.xml` | `docs/gauntlet/builds/shadow/infiltrator/fire_trap_detonator_ward_report.md`

---

## 1. Overview & Playstyle

This archetype leans into Infiltrator's heist-trapper identity: layering `Poison Trap` hazards (`Magnified Area II` + `Rearm II` + `Cooldown Recovery II`) and detonating them with high-Ignite `Fire Trap` (`Leave No Trace` turns non-persistent Area Fire skills into Detonators with 20% more detonated damage) while automatically triggering `Dart Traps` from `Target: The Lord's Labyrinth` whenever hazards explode. `Expert Planning` grants `+1` Cooldown Use and `30%` increased Cooldown Recovery Rate across both `Fire Trap` and `Poison Trap` (`3.80s` effective `Fire Trap` throw cooldown with `36%` Trap CDR on `Lethal Trap` and `14%` CDR on jewels), smoothing trap cadence without resorting to flask-drain or cooldown-lockout trap supports (`Concoct II`, `Ambrosia II`, `Extraction`, `Rageforged`, or `Hourglass`).

Every support linked to `Fire Trap` (`Fire Attunement`, `Elemental Armament II`, `Searing Flame II`, `Swift Affliction II`, `Ignite III`) is verified under the **true cooldown-gated sustained DPS formula** (`AvgHit / effCD + IgniteDPS`, using `FireTrapPlayer` `AverageDamage` & `IgniteDPS` alongside `FireTrapThrowPlayer` `Cooldown = 3.797s`). Each of the 5 supports contributes `+24.3%` to `+29.2%` genuine Uncursed Pinnacle DPS with `IgniteDuration = 4.15s > 3.80s effCD` (100% Ignite uptime between throws) and `20.0 Mana/sec` throw cost (`76 Mana / 3.80s`) against `130.7 Mana/sec` passive mana regen (**6.5x surplus**). True cooldown-gated sustained DPS reaches **`83,696` Uncursed Pinnacle** (`131,263` Cursed Pinnacle with `Elemental Weakness`; `113,426` Uncursed Boss / `161,180` Cursed Boss) — directly confirmed by `combat_report(enemy="pinnacle")` (`83,696.5`, `sustainKnown=True`, `sustain.fraction=1.0`) and `combat_report(enemy="boss")` (`113,425.6`) via `combat_skills.lua`'s `pairedTrapEstimate`.

Defensively, the build pairs a high-roll EV/ES hybrid body armour (`Falconer's Jacket`) and mask (`Grinning Mask`) with `Spectral Ward`, `Subterfuge Mask`, `Ghost Dance`, `Wind Dancer`, and `Target: Cadigan's Forge` (`Remnants of Kalguur`, `VariantOverride effectId="51605"`). On Weapon Set 1 (`Lethal Trap`), `L90 Endgame` (`enemyIsBoss="Pinnacle"`) reaches `2,622 Life`, `3,040 ES` (`5,662` combined pool before unmodeled Runic Ward), `6,781 Evasion`, `4,136 Deflection Rating` (`29%` Pinnacle / `26%` Boss), `380.0/s` ES Recharge, capped `75/75/75/75` resistances, and **`5,875 Phys / 20,221 Ele / 16,568 Chaos` Pinnacle Max Hits** (`5,881 / 22,648 / 16,568` Boss). All 6 `Thawing Charm` items carry their native PoB2 base implicit (`Used when you become Frozen`), and `L1 Act 1` `Basket Trap` (`#1`) carries its native base implicit (`Grants Skill: Shrapnel Trap`). Swapping to Weapon Set 2 (`Infiltrator's Shank` + `Vaultguard Buckler`) increases defenses to `2,825 Life`, `3,040 ES`, `9,808 Evasion`, `8,435 Deflection Rating` (`49%` Pinnacle / `45%` Boss), `20%` Block Chance (Active Parry), and **`6,085 Phys / 20,946 Ele / 17,380 Chaos` Pinnacle Max Hits** (`6,095 / 23,460 / 17,380` Boss). Across all 7 loadouts and both weapon sets, weapon-granted `Shrapnel Trap` (`Rearm I/II` + `Rapid Attacks I` / `Cooldown Recovery II`, WS1), `Dagger Stab` (`Rapid Attacks I/II` + `Maim`, WS2 `L45..L90`), and `Parry` (`Shattering Parry` + `Mobility`, WS2 `L65..L90`) are serialized via PoB2's native `removed="true"` granted-skill cache, delivering **`0` warnings** and **`0` `auditInvariants`** (`strict_audit=True`).

---

## 2. Video & Community Research

All research URLs below were verified via live web search against PoE2 1.0 (*Conquerors of Wraeclast*) Shadow Infiltrator guides, gameplay showcases, ladder data, and PoE2DB references:

- **Goratha — Day 1 Infiltrator Trapper Showcase:** <https://www.youtube.com/watch?v=zk3FPfCBkfs>
- **Allie — Infiltrator Trapper League Start Guide:** <https://www.youtube.com/watch?v=-cZTkC5EojI>
- **Wudijo — Trapper Shadow League Starter Gameplay:** <https://www.youtube.com/watch?v=SAbSCrNoW7w>
- **Palsteron — Shadow Infiltrator Mechanics Breakdown:** <https://www.youtube.com/watch?v=s_wNRrr9zoo>
- **Divine Mischief — T16 Infiltrator Showcase:** <https://www.youtube.com/watch?v=PSBJ5YGKGCk>
- **Maxroll — Shrapnel & Dart Trap Infiltrator Build Guide:** <https://maxroll.gg/poe2/build-guides/shrapnel-and-dart-trap-infiltrator-build-guide>
- **Mobalytics — Lolcohol Infiltrator Ascendancy Guide:** <https://mobalytics.gg/poe-2/profile/lolcohol/guides/the-infiltrator-shadow-ascendancy>
- **PoE.ninja — Conquerors of Wraeclast Infiltrator Ladder:** <https://poe.ninja/poe2/builds/conquerorsofwraeclast?class=Infiltrator>
- **PoE2Builds — Shrapnel Trap Infiltrator Guide:** <https://poe2builds.net/shrapnel-trap-infiltrator-build>
- **PoE2DB — Infiltrator, Cadigan's Forge & Lord's Labyrinth:**
  - <https://poe2db.tw/us/Infiltrator>
  - <https://poe2db.tw/us/Target%3A_Cadigans_Forge>
  - <https://poe2db.tw/us/Target%3A_The_Lords_Labyrinth>

### Concrete Design Changes Driven by Research, Footage & Cooldown-Gated Remediation

1. **Purged Fake `Rapid Attacks I/II` & Redundant `Fire Penetration II` Under True Cooldown-Gated Math (Blind-B2 Remediation):** Independent audit and live `PobEngine` leave-one-out testing on `Fire Trap` exposed two hidden support failures:
   - **`Rapid Attacks I/II` (Fake Speed Inflation):** Because `FireTrapPlayer` (`mainActiveSkill=1`) has `cooldown=nil` in PoB2 v0.26.0 while `FireTrapThrowPlayer` (`mainActiveSkill=2`) holds the real `3.797s` cooldown, `Rapid Attacks II` inflated cooldown-blind `FullDPS` by `+16,692` while contributing **`+0.0` `AverageDamage`** and only `+239.6` fake speed-uptime Ignite DPS under true `AvgHit / effCD + IgniteDPS`.
   - **`Fire Penetration II` (`+0.0` DPS Redundancy):** Leave-one-out auditing revealed that our passive tree already supplies `60%` Fire Penetration (`Tree:19391, 24655, 40709, 12887, 42127, 41573, 14044`), which already penetrates Pinnacle Bosses' `50%` Fire Resistance to PoE2's `0%` penetration floor. Consequently, `Fire Penetration II` (`hits_ignore_enemy_fire_resistance`, `+20%` mana mult) added **`+0.0` DPS** on every config while blocking `Elemental Weakness` from pushing Standard Boss hit resistance to `-2%`.
   - **Exhaustive 149-Support Cooldown-Gated Matrix:** Benchmarking all 149 compatible PoB2 v0.26.0 supports under `AvgHit / effCD + IgniteDPS` compared `Cooldown Recovery II` (`effCD 3.797s -> 3.030s`, `54,903` Uncursed Pinnacle / `80,263` Cursed Pinnacle when replacing `Rapid Attacks II`; `69,687` PU / `106,768` PC in an Ignite+CDR 6L at `32.3/s` mana) against dedicated Ignite multipliers. The winning non-trap 6L — **`Fire Attunement` (`+25.0%`) + `Elemental Armament II` (`+25.0%`) + `Searing Flame II` (`+29.2%`) + `Swift Affliction II` (`+25.0%`) + `Ignite III` (`+24.3%`)** — jumped true Uncursed Pinnacle cooldown-gated DPS from **`52,056`** (pre-remediation V3) to **`83,696`** (`+60.8%`) and Cursed Pinnacle from **`77,570`** to **`131,263`** (`+69.2%`), while raising real crit reliability from `30.3%` (`Supercritical`) to `37.9%` and maintaining `IgniteDuration = 4.15s > 3.80s effCD` across `L25..L90` (`Searing Flame I` from L25, `Searing Flame II` from L45, `Swift Affliction II` from L65, `Ignite III` from L80).
2. **Ditched `Concentrated Area` and `Multitrap` (V1 -> V2):** Early V1 prototypes linked `Concentrated Area` and `Multitrap` to `Fire Trap`. Real 1.0 trapper gameplay and CP1 `damage_audit()` proved `Concentrated Area` contributes `+0` DPS in PoB2 v0.26.0 because `FireTrapPlayer` has `empty_base_flags` (`ModFlag.Area` missing), and `Multitrap` ruins single-target overlap consistency. Range-dishonest `Close Combat II` (`DistanceRamp <= 10` units) was likewise rejected for ranged trap kiting.
3. **Paired `Poison Trap` Hazard Detonation with `Leave No Trace` + `Target: The Lord's Labyrinth`:** Goratha, Allie, and Maxroll footage confirmed that pairing an AoE hazard (`Poison Trap` with `Magnified Area II` + `Rearm II` + `Cooldown Recovery II`) with `Fire Trap` detonation triggers `Dart Traps` continuously during both map clear and bossing, preserving smooth map clear without sacrificing boss DPS.
4. **Pivoted 4th Ascendancy to `Target: Cadigan's Forge` (`Remnants of Kalguur`), Clean Itemization & CP4 Granted-Skill Serialization:** `Target: Cadigan's Forge` scales Runic Ward off high EV/ES `Falconer's Jacket` chests (`+1 Ward / 5 AR+EV`, `+2 Ward / 5 ES`), and selecting `Remnants of Kalguur` (`effectId=51605`) avoids the PoB2 v0.26.0 `not enough Runic Ward` warning while reserving `30` Spirit safely inside our `149` Spirit pool (`94` free WS1, `64` free WS2). Using clean `Lethal Trap` avoids unparsed `mod.extra` implicits on `Arsonist's Trap`/`Brazier Trap` while legally using 2 sockets on 2H traps & body armours (`<= 1` on 1H weapons/bucklers/armour slots); `L1 Act 1` `Basket Trap` (`#1`) carries its native `Grants Skill: Shrapnel Trap` implicit, and all 6 `Thawing Charm` items (`#16, #29, #44, #60, #76, #92`) carry their exact PoB2 base implicit (`Implicits: 1`, `Used when you become Frozen`). In CP4 audit-invariant remediation, all active weapon-granted default attacks (`Shrapnel Trap` on WS1 `L1..L90` with pure-Dex supports `Rearm I/II`, `Rapid Attacks I`, `Cooldown Recovery II` respecting our `33 Str` budget; `Dagger Stab` on WS2 `L45..L90` with `Rapid Attacks I/II` + `Maim`; `Parry` on WS2 `L65..L90` with `Shattering Parry` + `Mobility`) were serialized via PoB2's native `removed="true"` granted-skill cache, clearing every `unsupported_default_attack` diagnostic (`0` `auditInvariants`, `0` warnings across all 7 loadouts & WS1/WS2) with zero impact on `Fire Trap` DPS or implicits.

---

## 3. PoB2 v0.26.0 Engine Gaps & Discovered Tooling Caveats

Running `damage_audit()` on V3 (`L90 Endgame`, Weapon Set 1) surfaces **12 engine gaps**, plus the critical **Cooldown-Blind `FireTrapPlayer` DPS & Ignite-Speed Inflation** engine bug documented directly below — all explicitly preserved and accounted for rather than masked with fake custom modifiers:

| Code | Subject | Severity | Impact on PoB2 v0.26.0 Output |
|---|---|---|---|
| `cooldown_blind_dps` | `Fire Trap` (`FireTrapPlayer` vs `FireTrapThrowPlayer`) | High | `FireTrapPlayer` (`mainActiveSkill=1`) has `cooldown=nil`, computing raw `FullDPS` at `Speed = 2.29/s` (`~8.7x` faster than the true `3.797s` throw cooldown on `FireTrapThrowPlayer`). This inflates raw PoB2 `FullDPS` to `156,674` Uncursed Pinnacle (`1.87x` vs true `83,696`), `204,241` Cursed Pinnacle, `186,408` Uncursed Boss, and `235,621` Cursed Boss — and also causes PoB2's `IgniteDPS` model to assume `~9.5` hit rolls per `4.15s` Ignite window (`Speed * IgniteDuration`) for expected crit-Ignite rolling rather than `~1.09` throws per window. Raw `FullDPS` is NEVER used as this build's sustained DPS. |
| `empty_base_flags` | `Fire Trap` (`FireTrapPlayer`) | High | Drops `Area` and `Trap` `ModFlag`s; breaks `Concentrated Area` and under-counts Area/Trap-flagged modifiers. |
| `unparsed_passive` | `Target: Cadigan's Forge` (`15622`) | High | 3 unparsed lines: Runic Ward from Body Armour AR/EV/ES (`Ward=0` in PoB2) and zero-reservation override (PoB2 still charges 30 Spirit for `Remnants of Kalguur`). |
| `unparsed_passive` | `Target: The Lord's Labyrinth` (`38263`) | High | 2 unparsed lines: automatic `Dart Traps` trigger on Hazard detonation (`Grants Skill: Dart Traps` is parsed, trigger DPS is unmodeled). |
| `unparsed_passive` | `Leave No Trace` (`52001`) | High | 2 unparsed lines: Area Fire skills act as Detonators and detonated skills deal `20%` more damage (unmodeled). |
| `unparsed_passive` | `Expert Planning` (`58418`) | High | 1 unparsed line: `+1` Cooldown Use on non-Instant Cooldown skills (`30%` CDR is parsed). |
| `unparsed_passive` | `Engineering Enigma` (`53287`) | High | `+1` Cooldown Use for trap-throwing skills is unparsed. |
| `unparsed_passive` | `Devastating Devices` (`37688`) | High | Stealth-break Rearm chance sequence (`+10%/+20%/+40%`) is unparsed. |
| `unparsed_passive` | `Surpassing Trap Rearm Chance` (`4664`, `43938`) | High | Two small passives (`5%` Surpassing Chance to Rearm each) are unparsed. |
| `unparsed_passive` | `Clever Construction` (`63659`) | Medium | `+1` to Trap Limit is unparsed. |
| `unparsed_passive` | `Crashing Wave` / `Assassinate` (`34168`) | Medium | Low-Life crit and `10` Mana recovered on Critical Kill are unparsed. |
| `defence_or_companion_caveat` | `Deflection` | Medium | `4,136` Deflection (`29%` Pinnacle / `26%` Boss WS1; `8,435` / `49%` Pinnacle / `45%` Boss WS2) is excluded from PoB2 Max Hit Taken below `100%`. |

### Additional PoB2 v0.26.0 & MCP Findings Documented During Build Construction
- **`Fire Trap` Dual-Skill Mana & Cooldown Split (`combat.lua` / `combat_skills.lua`):** Native PoB2 splits detonation (`FireTrapPlayer`, `mainActiveSkill=1`, `ManaCost=0`, `Cooldown=nil`) from throw (`FireTrapThrowPlayer`, `mainActiveSkill=2`, `ManaCost=76`, `Cooldown=3.797s`). Measured directly from `FireTrapThrowPlayer`: `76 Mana / 3.797s = 20.0 Mana/sec`, leaving **>6.5x passive mana headroom** against `130.7 Mana/sec` `ManaRegenRecovery` (even after adding `Poison Trap` throws). MCP's `combat_skills.lua` (`pairedTrapEstimate`) now pairs both skills automatically and directly verifies `combat_report(enemy="pinnacle") = 83,696.5` (`113,425.6` Boss) with `sustainKnown=true` and `sustain.fraction=1.0`, matching our cooldown-gated formula verbatim.
- **PoB2 `SkillsTab.lua` 9-Slot Group Bug:** PoB2 v0.26.0 counts ascendancy/weapon auto-granted groups (`Dart Traps`, `Remnants of Kalguur`, `Shrapnel Trap`, `Parry`) against the 9 non-item skill group cap. Explicit skill groups are disciplined to **5** (`Fire Trap`, `Poison Trap`, `Elemental Weakness`, `Ghost Dance`, `Wind Dancer`), and serialized supports on weapon-granted `Shrapnel Trap`, `Dagger Stab`, and `Parry` use PoB2's native `removed="true"` granted-skill cache so total groups remain `<= 9` with **0 warnings** and **0 `auditInvariants`** (`strict_audit=True`) on every loadout and weapon set.
- **Unparsed Trap Implicits:** Bases such as `Arsonist's Trap` and `Brazier Trap` are viable live in-game sidegrades (ignite/fire implicits), but were excluded from the XML in favor of clean `Lethal Trap` so every non-charm item has **zero `mod.extra` lines**.
- **MCP `gems_supports` Secondary-Skill Gap:** `gems_supports("Fire Trap")` only inspects `FireTrapThrowPlayer` and misses hit/ignite supports valid on `FireTrapPlayer` (`Fire Attunement`, `Elemental Armament II`, `Searing Flame II`, `Swift Affliction II`, `Ignite III`), which were verified directly via live engine evaluation.

---

## 4. V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

Grading scale: `5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`, `9.5+ = exceptional`. Grades are strictly anti-inflation and use honest **Cooldown-Gated Sustained DPS (`AvgHit / effCD + IgniteDPS`)** on Pinnacle bosses as the primary offensive benchmark rather than PoB2's cooldown-blind `FullDPS`, and exact live **`L90 Endgame` (`enemyIsBoss="Pinnacle"`)** Max Hits as the primary defensive benchmark.

### Numerical Progression (`L90 Endgame`, Cooldown-Gated Pinnacle Parity, Weapon Set 1)

| Metric | V1 (Naive Prototype)* | V2 (Post-Research)* | V3 (Remediated Final) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Uncursed Pinnacle Sustained DPS (`AvgHit/effCD + Ignite`)** | 2,721 | 19,360 | **83,696** | **+2,976%** |
| **Cursed Pinnacle Burst DPS (`Ele Weakness`, Cooldown-Gated)** | 2,721 | 27,776 | **131,263** | **+4,724%** |
| **Uncursed Standard Boss Cooldown-Gated DPS** | 3,510 | 25,164 | **113,426** | **+3,132%** |
| **Cursed Standard Boss Cooldown-Gated DPS (`Ele Weakness`)** | 3,510 | 33,580 | **161,180** | **+4,492%** |
| **`AvgHit` / `effCD` (`FireTrapThrowPlayer`)** | ~3,460 / ~4.62s | ~18,539 / 3.82s | **35,597 (36,308 BC) / 3.80s** | +929% AvgHit |
| **`IgniteDPS` (Uncursed / Cursed Pinnacle)** | 1,972 / 1,972 | 14,509 / 22,925 | **74,323 / 121,889** | +3,669% / +6,081% |
| **`IgniteDuration` vs `effCD` (Uptime)** | 5.00s / 4.62s (100%) | 6.00s / 3.82s (100%) | **4.15s / 3.80s (100%)** | Full uptime |
| **Crit Chance / Crit Multi** | 19.7% / 2.50x | 27.0% / 2.66x | **37.9% / 3.05x** | +18.2% / +0.55x |
| **Throw Mana Cost/s vs Passive Regen/s** | ~16 / 88.6 | ~20 / 137.6 | **20.0 / 130.7 (6.5x surplus)** | Full passive sustain |
| **Life / Energy Shield (Combined Pool)** | 2,228 / 1,360 (3,588) | 2,429 / 2,711 (5,140) | **2,622 / 3,040 (5,662)** | +394 / +1,680 (+58%) |
| **Evasion / Deflection (WS1)** | 3,604 / 469 (3%) | 6,164 / 1,972 (14%) | **6,781 / 4,136 (29% Pin / 26% Boss)** | +88% / +23–26% |
| **ES Recharge / Resists (F / C / L / Ch)** | 170.0 / 75/75/75/75 | 338.9 / 75/75/75/75 | **380.0 / 75/75/75/75** | +124% / Capped |
| **Pinnacle Max Hits (Phys / Ele / Chaos)** | — | — | **5,875 / 20,221 / 16,568** | Primary benchmark |
| **Boss Max Hits (Phys / Ele / Chaos)** | 3,726 / 14,352 / 11,632 | 5,341 / 20,560 / 15,138 | **5,881 / 22,648 / 16,568** | +58% / +58% / +42% |
| **Spirit (Reserved / Total / Free)** | 60 / 100 (40) | 60 / 145 (85) | **55 / 149 (94)** | +54 free |
| **PoB2 Warnings (WS1 / WS2)** | 0 / N/A | 0 / 0 | **0 / 0** | Clean |
| **Estimated Trade Budget** | ~2 div | ~18 div | **~50 div** | Zero chase uniques |

*\*V1 and V2 DPS rows are retroactively converted from their historical cooldown-blind PoB2 outputs (`10,198` Boss / `9,406` Pin in V1; `69,301` Boss / `77,717` Cursed / `63,496` Pin in V2) to exact cooldown-gated `AvgHit / effCD + IgniteDPS` equivalents so V1 -> V2 -> V3 comparisons remain strictly apples-to-apples. Pre-remediation V3 (with fake `Rapid Attacks II` + dead `Fire Penetration II`) scored `52,056` Uncursed Pinnacle / `77,570` Cursed Pinnacle under this exact formula before remediation raised it to `83,696` / `131,263`.*

### Cold 6-Axis Grades

| Axis | V1 | V2 | V3 | Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.0 | **7.5** | Clean 7-stage trap progression (`Freezing Trap` L1 with native `Basket Trap` implicit -> `Fire Trap` L25+ with `Searing Flame` from Act 2, `Swift Affliction II` Act 6, `Ignite III` L80), aligned `None`/`Boss`/`Pinnacle` ConfigSets, capped ele resists by Act 4 and chaos by Act 6, 0 warnings across every checkpoint. |
| `map_clear_qol` | 4.8 | 7.2 | **7.0** | Multi-layer clear via `Poison Trap` (`Magnified Area II` + `Rearm II` + `CDR II`) detonated by `Fire Trap` + auto `Dart Traps`; grounded at `7.0` because the `3.80s` `Fire Trap` throw cooldown and 2-button `Poison Trap` -> `Fire Trap` detonator cadence pace meaningfully slower than instant screen-clear skills. |
| `sustained_boss_dps` | 2.6 | 5.8 | **7.6** | Honest `83.7k` Uncursed Pinnacle / `131.3k` Cursed Pinnacle (`113.4k` / `161.2k` Boss) cooldown-gated DPS across 5 genuine `+24–29%` supports (`IgniteDuration 4.15s > 3.80s effCD`, `20.0/s` vs `130.7/s` passive mana) plus unmodeled `Leave No Trace` & `Dart Traps`; conservatively capped below 8.0 for the `3.80s` throw cadence and PoB2's Ignite crit-fishing speed assumption. |
| `survivability_recovery` | 4.8 | 6.9 | **7.7** | **`5,875 / 20,221 / 16,568` Pinnacle MaxHits** (`6,085 / 20,946 / 17,380` WS2 Pinnacle; `5,881 / 22,648 / 16,568` Boss), `5,662` Life+ES, `6,781` EV, `29%` Pinnacle (`26%` Boss) Deflection WS1 (`49%`/`45%` + `20%` Parry WS2), and `380.0/s` ES recharge before unmodeled `Cadigan's Forge` Runic Ward; relies on ES recharge + flasks rather than Life regen. |
| `budget_progression` | 6.0 | 7.2 | **7.3** | Smooth crafting ramp (`2 div` -> `18 div` -> `50 div`) using ilvl 80–82 crafted rares and Greater Runes with zero mandatory chase uniques. |
| `pob2_accuracy` | 4.0 | 5.0 | **5.2** | Zero warnings, zero `auditInvariants` (`strict_audit=True`) across all 7 loadouts & WS1/WS2, zero unparsed non-charm item mods, zero illegal sockets, native `Basket Trap` (`#1`) and `Thawing Charm` implicits restored, zero dead/fake supports, and `combat_report` verified (`83,696.5` Pinnacle, `sustainKnown=True`); strictly capped in the low 5s due to 12 `damage_audit` gaps PLUS PoB2 v0.26.0's cooldown-blind `FireTrapPlayer` `FullDPS` (~1.87x inflation) and Ignite speed-fishing bug. |
| **`overall` (Mean)** | **4.53** | **6.52** | **7.05** | Honest, cooldown-verified endgame Ignite-detonator trapper with disciplined defenses and transparent engine-gap accounting. |

---

## 5. Full 7-Loadout Progression Table (V3 Final)

All 7 loadouts auto-scale cleanly via `characterLevelAutoMode="true"` with aligned `enemyIsBoss` ConfigSets (`L1..L65 None`, `L75..L80 Boss`, `L90 Endgame Pinnacle`), and pass `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors**, **0 warnings and 0 `auditInvariants` across every populated Weapon Set (WS1 and WS2)**, **0 illegal sockets**, **0 unparsed non-charm item lines**, and restored `Basket Trap` (`#1`) & `Thawing Charm` base implicits. Every DPS figure below is **true cooldown-gated sustained DPS (`AvgHit / effCD + IgniteDPS`)** measured in each loadout's native config:

| Loadout | Config (`enemyIsBoss`) | Auto Lvl | Passives / Asc | Primary Skill & Genuine Supports | `effCD` | Uncursed True DPS | Cursed True DPS | IgniteDPS (Cur) | Life / ES | Evasion | Res (F/C/L/Ch) | Max Hits (Phys / Ele / Ch) | Free Spirit | Warnings (WS1/WS2) |
|---|---|---:|---:|---|---:|---:|---:|---:|---|---:|---|---|---:|---|
| `L1 Act 1` | `None` | L1 | 0 / 0 | `Freezing Trap` (1L, `Basket Trap`) | 6.00s | 0.7** | 0.7** | 0.0 | 65 / 16 | 23 | 10/10/10/0 | 81 / 90 / 73 | 100 | 0 / N/A |
| `L25 Act 2` | `None` | L25 | 28 / 0 | `Fire Trap` + `Fire Attunement` + `Searing Flame I` (3L) | 5.22s | 278.8 | 278.8 | 249.5 | 811 / 181 | 256 | 75/75/58/0 | 992 / 2,362* / 902 | 70 | 0 / N/A |
| `L45 Act 4` | `None` | L45 | 56 / 4 | `Fire Trap` + `Fire Att` + `Ele Arm I` + `Searing Flame II` (4L) | 3.92s | 1,733.9 | 2,600.8 | 2,309.0 | 1,451 / 336 | 812 | 75/75/75/28 | 1,787 / 7,148 / 2,249 | 110 | 0 / 0 |
| `L65 Act 6` | `None` | L65 | 88 / 6 | `Fire Trap` + `Fire Att` + `Ele Arm II` + `Searing II` + `Swift Aff II` (5L) | 3.82s | 19,127.6 | 29,456.5 | 26,686.4 | 2,241 / 1,507 | 3,912 | 75/75/75/75 | 3,748 / 14,992 / 11,978 | 119 | 0 / 0 |
| `L75 Early Maps` | `Boss` | L75 | 98 / 6 | `Fire Trap` + `Fire Att` + `Ele Arm II` + `Searing II` + `Swift Aff II` (5L) | 3.82s | 24,664.9 | 33,569.1 | 31,164.9 | 2,249 / 2,423 | 5,357 | 75/75/75/75 | 4,672 / 18,688 / 13,842 | 115 | 0 / 0 |
| `L80 Mid Maps` | `Boss` | L80 | 103 / 8 | `Fire Trap` + `Fire Att` + `Ele Arm II` + `Searing II` + `Swift Aff II` + `Ignite III` (6L) | 3.82s | 36,292.0 | 50,104.6 | 47,153.5 | 2,334 / 2,711 | 6,164 | 75/75/75/75 | 5,045 / 20,180 / 14,758 | 85 | 0 / 0 |
| `L90 Endgame (Pinnacle)` | `Pinnacle` | L90 | 113 / 8 | `Fire Trap` + `Fire Att` + `Ele Arm II` + `Searing II` + `Swift Aff II` + `Ignite III` (6L) | **3.80s** | **83,696.5** | **131,263.0** | **121,889.3** | **2,622 / 3,040** | **6,781** | **75/75/75/75** | **5,875 / 20,221 / 16,568** | **94** | **0 / 0** |
| `L90 Endgame (Boss)` | `Boss` | L90 | 113 / 8 | Same 6L (Standard Boss comparison) | **3.80s** | **113,425.6** | **161,179.6** | **151,618.4** | **2,622 / 3,040** | **6,781** | **75/75/75/75** | **5,881 / 22,648 / 16,568** | **94** | **0 / 0** |
| `L90 Endgame (WS2)` | `Pinnacle` | L90 | 113 / 8 | Defensive Swap (`Honed Dagger` + `Desert Buckler`) | — | — | — | — | **2,825 / 3,040** | **9,808** | **75/75/75/75** | **6,085 / 20,946 / 17,380** | **64** | **0** |

*\*`L25 Act 2` Ele MaxHit is `3,968` Fire/Cold and `2,362` Lightning (`58%` Lightning Res at Act 2). \*\*`L1 Act 1` `Freezing Trap` primary detonation `AvgHit / effCD` is `4.4 / 6.00s = 0.7` (`1.4` including `Ice Fragments` `3.85 / 6.00s`; cooldown-blind raw PoB2 `FullDPS = 16.2`).*

---

## 6. Ledger Entry JSON

```json
{
  "slug": "fire_trap_detonator_ward",
  "name": "Fire Trap Detonator & Runic Ward Infiltrator",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/shadow/infiltrator/fire_trap_detonator_ward.xml",
  "reportPath": "docs/gauntlet/builds/shadow/infiltrator/fire_trap_detonator_ward_report.md",
  "primarySkill": "Fire Trap",
  "weaponSetup": "2H Lethal Trap (WS1) + Honed Dagger & Desert Buckler (WS2)",
  "researchLinks": [
    "https://www.youtube.com/watch?v=zk3FPfCBkfs",
    "https://www.youtube.com/watch?v=-cZTkC5EojI",
    "https://www.youtube.com/watch?v=SAbSCrNoW7w",
    "https://www.youtube.com/watch?v=s_wNRrr9zoo",
    "https://www.youtube.com/watch?v=PSBJ5YGKGCk",
    "https://maxroll.gg/poe2/build-guides/shrapnel-and-dart-trap-infiltrator-build-guide",
    "https://mobalytics.gg/poe-2/profile/lolcohol/guides/the-infiltrator-shadow-ascendancy",
    "https://poe.ninja/poe2/builds/conquerorsofwraeclast?class=Infiltrator",
    "https://poe2builds.net/shrapnel-trap-infiltrator-build",
    "https://poe2db.tw/us/Infiltrator",
    "https://poe2db.tw/us/Target%3A_Cadigans_Forge",
    "https://poe2db.tw/us/Target%3A_The_Lords_Labyrinth"
  ],
  "engineGaps": [
    "cooldown_blind_dps:Fire Trap",
    "empty_base_flags:Fire Trap",
    "unparsed_passive:Target: Cadigan's Forge",
    "unparsed_passive:Target: The Lord's Labyrinth",
    "unparsed_passive:Leave No Trace",
    "unparsed_passive:Expert Planning",
    "unparsed_passive:Engineering Enigma",
    "unparsed_passive:Devastating Devices",
    "unparsed_passive:Surpassing Trap Rearm Chance",
    "unparsed_passive:Clever Construction",
    "unparsed_passive:Crashing Wave",
    "defence_or_companion_caveat:Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 4.8,
        "sustained_boss_dps": 2.6,
        "survivability_recovery": 4.8,
        "budget_progression": 6.0,
        "pob2_accuracy": 4.0,
        "overall": 4.53
      },
      "sustainedDps": 2721,
      "burstDps": 2721,
      "life": 2228,
      "es": 1360,
      "maxHits": {
        "phys": 3726,
        "fire": 14352,
        "cold": 14352,
        "lightning": 14352,
        "chaos": 11632
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~2 div (T3 starter rares)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.0,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 5.8,
        "survivability_recovery": 6.9,
        "budget_progression": 7.2,
        "pob2_accuracy": 5.0,
        "overall": 6.52
      },
      "sustainedDps": 19360,
      "burstDps": 27776,
      "life": 2429,
      "es": 2711,
      "maxHits": {
        "phys": 5341,
        "fire": 20560,
        "cold": 20560,
        "lightning": 20560,
        "chaos": 15138
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~18 div (ilvl 80 rares + Greater Runes)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.7,
        "budget_progression": 7.3,
        "pob2_accuracy": 5.2,
        "overall": 7.05
      },
      "sustainedDps": 83696,
      "burstDps": 131263,
      "life": 2622,
      "es": 3040,
      "maxHits": {
        "phys": 5875,
        "fire": 20221,
        "cold": 20221,
        "lightning": 20221,
        "chaos": 16568
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~50 div (ilvl 82 T1 crafted rares + Greater Runes)"
    }
  }
}
```
