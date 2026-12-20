# PoE2 1.0 Full-Ascendancy Build Gauntlet Scoreboard

## Overview

- **Game Version:** Path of Exile 2 `1.0` (*Conquerors of Wraeclast*)
- **Engine:** Path of Building 2 `v0.26.0` (tree `1_0`, 10 classes, 27 ascendancies)
- **MCP Upgrade Commits:** CP1 `7ab5428` (Engine Gap Detector, Support Trap Guard & QoL Search, 1.0 Weapon Profiles, `characterLevelAutoMode` Sync & Weapon-Set Switching); CP3 `424dc04` (Multi-Endgame Stages, Opt-In Quest Passive Books, Attribute/Basetype Realism, Build-Audit Invariants, Paired Trap & `showAverage` Combat, Crafting Socket-Cap & Charm Legality)
- **Progress:** `7/27 ascendancies, 14/14 Batch 1–2 builds completed (CP1 7ab5428; CP2 Batch 1 8 builds + quantitative 6-axis rubric anchoring; CP3 424dc04 MCP realism/invariants/crafting upgrade; CP4 Batch 1 strict_audit=True retrofit & Batch 2 Warrior 6-build gauntlet)`
- **Source of Truth:** `docs/gauntlet/ledger.json` (verified by `tests/test_gauntlet_builds.py`)

## PoB2 v0.26.0 `characterLevelAutoMode="true"` Passive Point Table

Every gauntlet XML MUST set `<Build characterLevelAutoMode="true">` and allocate exact quest-inclusive passive point totals so PoB2 auto-scales each loadout to its target character level on reload and loadout switch:

| Loadout | Passive Points | Target Auto-Level | Quest Points Active | PoB2 `EstimatePlayerProgress` Calculation |
|---|---:|---:|---:|---|
| `L1 Act 1` | 0 | L1 | 0 | `max(0 + 1 - 0, 1) = 1 <= 12` |
| `L25 Act 2` | 28 | L25 | 4 | `max(28 + 1 - 4, 12) = 25 <= 28` |
| `L45 Act 4` | 56 | L45 | 12 | `max(56 + 1 - 12, 44) = 45 <= 51` |
| `L65 Act 6` | 88 | L65 | 24 | `max(88 + 1 - 24, 62) = 65` |
| `L75 Early Maps` | 98 | L75 | 24 | `98 + 1 - 24 = 75` |
| `L80 Mid Maps` | 103 | L80 | 24 | `103 + 1 - 24 = 80` |
| `L90 Endgame` | 113 | L90 | 24 | `113 + 1 - 24 = 90` |

**Why these exact point counts (`Build.lua:84-103,1040-1043` + `QuestRewards.lua`):**
PoE2 1.0 grants **24 total quest passive points** across Acts 1–6 (Act 1 = 4 pts up to AreaLevel 12, Act 2 = 8 pts with Deshar AreaLevel = 28, Act 3 = 12 pts up to Aggorat AreaLevel 44, Act 4 = 16 pts up to AreaLevel 51, Act 5 Interludes = 22 pts up to AreaLevel 64, Act 6 Epilog = 24 pts). PoB2's `EstimatePlayerProgress` iterates `self.acts` and stops at the first act where `level <= self.acts[act + 1].level`. Consequently, at `L25` (`<= 28` Deshar AreaLevel) only Act 1's 4 quest points are subtracted (`28 + 1 - 4 = 25`); at `L45` (`<= 51` Act 4 AreaLevel) Act 3's 12 quest points are subtracted (`56 + 1 - 12 = 45`); and from `L65` onward all 24 quest points are active (`passivePoints = targetLevel + 23`).

## Cold 6-Axis Grading Rubric (0.0–10.0)

Grades are cold-evaluated per version (`v1` -> `v2` -> `v3`) against real PoE2 1.0 gameplay footage, community benchmarks, and native PoB2 `v0.26.0` numbers without grade inflation:

| Axis Key | Dimension | Evaluation Criteria |
|---|---|---|
| `leveling_curve` | Leveling Curve (L1–L65) | Smooth Act 1–6 damage/defense ramp, early gem access, zero attribute or mana walls, clean ascendancy power spikes |
| `map_clear_qol` | Map Clear & QoL | Pack coverage, strike/AoE/chain/prolif feel, button cadence, mobility, targeting reliability verified against live PoE2 1.0 footage |
| `sustained_boss_dps` | Sustained Boss DPS & Uptime Realism | True Boss/Pinnacle sustained DPS with genuine resource sustain, zero flask-drain traps, and no fake conditional padding |
| `survivability_recovery` | Survivability & Recovery | Phys/Ele/Chaos max hits, capped `>= 75/75/75/75%` Endgame resists, block/deflection/avoidance, reliable Life/ES/Mana recovery |
| `budget_progression` | Budget Progression & Item Realism | Realistic starter -> early maps -> endgame gear ladder with honest rare/unique acquisition costs |
| `pob2_accuracy` | PoB2 Mechanical Accuracy | `0` PoB2 warnings across every loadout and populated weapon set, explicit `damage_audit.engineGaps` accounting, zero custom-mod cheating |

**Anti-Inflation Calibration Anchors:**
- `0.0–3.9`: Broken, unviable, or inflated via unmodeled traps / fake config toggles.
- `4.0–5.9` (**5.0 = Playable Average**): Functional campaign-to-maps build with noticeable friction or trade-offs.
- `6.0–7.9` (**7.0 = Strong Endgame Build**): Reliable T15+ mapper and boss killer on realistic gear with manageable weaknesses.
- `8.0–9.4` (**8.5+ = Meta-Defining**): Standout clear, bossing, and defensive synergy backed by PoE2 1.0 gameplay evidence and clean PoB2 math.
- `9.5–10.0` (**9.5+ = Exceptional**): Benchmark archetype with near-zero structural flaws from Act 1 through Pinnacle bosses.

**Hard Completion Gates (`tests/test_gauntlet_builds.py`):**
- `<Build characterLevelAutoMode="true">` verified both in XML and engine `build_info()["levelAutoMode"]`.
- Every `L<N>` loadout auto-scales to exact `sharedLevel == N`.
- `0` PoB2 warnings on EVERY loadout and EVERY populated weapon set (`weaponSet = 1`, `2`, and `3` if populated).
- **Native Rare/Magic Affix Legality (CP2-R1 Validator):** Every non-unique, non-normal, non-flask/charm item and jewel MUST be `Crafted: true` with legal `itemLevel` (`1..100`), legal `Quality` (`0..20`), zero corrupted/mirrored/sanctified/fractured/desecrated/custom mods, exact `POBMCP.pools` + `POBMCP.crafting.make` explicit-line parity (`<= 3P/3S` rare gear, `<= 1P/1S` magic gear, `<= 2P/2S` rare jewels, matching raw vs parsed `Prefix`/`Suffix` counts), legal socketed Runes/Soul Cores, valid Amulet anoints (`Allocates ...`), and zero unparsed non-charm `mod.extra` lines.
- **Non-Corrupted Artificer Socket Cap (`2` for 2H weapons & Body Armour; `1` for 1H weapons, Shields/Bucklers, Focus, Helmets, Gloves, Boots; `0` for Jewellery/Jewels/Flasks/Charms/Quivers) & `L90 Endgame` `enemyIsBoss == "Pinnacle"` Gate (`CP2-S1`):** Enforced across every non-corrupted item and every Endgame loadout so reported DPS and `maxHits` reflect true Pinnacle parity without illegal multi-socket 1H weapons.
- **Build-Audit Invariants & Trailing-Whitespace Gate (`CP3 424dc04` / `CP4-E` `strict_audit=True` default):** Every consolidated XML MUST have `0` trailing whitespace (`[ \t]+$`) on every line and `0` `damage_audit()["auditInvariants"]` findings across all four invariant codes: `0` `unlock_constraint_violation`, `0` `orphaned_mechanic`, `0` `meta_socket_limit_exceeded`, and `0` `unsupported_default_attack`.
- Endgame loadout achieves `>= 75%` Fire, Cold, Lightning, and Chaos resistance, `SpiritUnreserved >= 0`, met attribute requirements, and clean `damage_audit()` with `engineGaps` logged.
- Sibling `<stem>_report.md` exists and records canonical direct research URLs (zero opaque grounding-API redirect URLs, enforced by `FORBIDDEN_REDIRECT_HOST` in `tests/test_gauntlet_builds.py` across both `ledger.json` and `*_report.md`), `engineGaps`, and `v1 -> v2 -> v3` cold grades + honest uncursed Pinnacle DPS parity.

### Quantitative 6-Axis Cold-Grading Anchor Rubric (Batches 1–8)

To keep Batches 1–8 and independent blind evaluators calibrated on identical objective bands, every V3 axis score MUST anchor to the following quantitative criteria:

| Axis Key | Quantitative Anchor Bands (PoE2 1.0 & PoB2 `v0.26.0`) |
|---|---|
| `leveling_curve` | L1–L65 skill transitions, capped resists, zero attribute walls, and `0` warnings across all 7 milestones (`7.0–7.7` = smooth 0-warning campaign with minor early friction; `5.0` = average campaign with noticeable mana/gear hurdles). |
| `map_clear_qol` | Explicit PoE2 1.0 clear archetype bands: `8.0–8.5` = instant ranged screen-clear or 1-button high-MS Cyclone with Herald chains; `7.6–7.9` = continuous 1-button Cyclone/Herald clear below peak ranged/high-MS speed; `7.0–7.5` = melee strike/AoE/dash or 2-button detonator/prolif clear without instant screen-wide range; `6.5–6.9` = slower melee cadence or combo-positioned AoE clear. |
| `sustained_boss_dps` | **Always anchored on Uncursed Pinnacle headline sustained DPS** (`combat_report(enemy="pinnacle")` or verified true cooldown-gated `AvgHit / effCD + AilmentDPS`, zero fake buffs/flask traps, verified `100%` sustain; Cursed, conditional, and WS2 burst figures are reported separately and never conflated): `6.0–6.9` = `20k–40k` Uncursed Pinnacle sustained DPS; `7.0–7.9` = `40k–200k` Uncursed Pinnacle sustained DPS (grounded by melee/DoT/cooldown cadence); `8.5+` = effortless high-uptime meta Pinnacle melting. |
| `survivability_recovery` | Live `L90 Endgame` (`enemyIsBoss="Pinnacle"`) MaxHit + avoidance + recovery bands (`>= 75/75/75/75%` resists mandatory): `7.5–7.9` = `~5,000+` Phys / `18k+` Ele Max Hits (or max-cap Block/Guard + overcapped max-res layering) with layered Block/ES/EV+Deflection/Recovery; `6.5–7.4` = `3,000–4,900` Phys / `11k–17k` Ele Max Hits with avoidance or Armour-to-Ele trade-offs; `<6.5` = lower-pool pure-avoidance frames lacking Block/ES/Armour backup. |
| `budget_progression` | Explicit league-start vs multi-weapon-set 6-affix ilvl 82 crafted-rare cost anchors: `7.5+` = pure 1-set affordable league-start; `7.0–7.4` = single-weapon-focus / zero-chase-unique mid-trade; `6.0–7.0` = 6-affix multi-weapon-set ilvl 82 crafted rares, Greater/Perfect Runes, Soul Cores, and multi-4-mod jewels (~40–65 Div). |
| `pob2_accuracy` | Base **`9.0`** for 0-warning / 0-fake-config / 100%-legal `Crafted: true` XMLs (0 illegal sockets, 0 non-charm `mod.extra`, 0 broken/trap supports), **minus `0.3–0.5` per active `empty_base_flags` / `missing_final_strike` / unparsed core ascendancy notable / unmapped core skill or support stat / `cooldown_blind_dps` or `showAverage` blind spot** — explaining why heavily unparsed PoE2 1.0 ascendancies (e.g., Master at Arms, Infiltrator) score `4.5–6.7` despite spotless XML craftsmanship. |

- **Anti-Inflation Hard Gate:** **`Reported - Blind <= 0.75` on every axis (`0` inflated axes allowed across all 6 axes of every build).** Any axis exceeding `+0.75` over an independent blind review fails sign-off and MUST be recalibrated before commit.

## Batch 1 Detailed Scoreboard (Duelist & Shadow — 8 Build Slots)

| Ascendancy | Slot | Build / Archetype | Primary Skill | Weapon Setup | V1 -> V2 -> V3 Overall | V3 Sustained Pinnacle DPS | Life / ES | Endgame Resists (F/C/L/Ch) | Warnings | Status | Owner |
|---|---:|---|---|---|---|---:|---|---|---:|---|---|
| Duelist / Knight | 1 | Charged Slash Bastion Knight ([Report](builds/duelist/knight/charged_slash_bastion_report.md) \| [XML](builds/duelist/knight/charged_slash_bastion.xml)) | `Charged Slash` | 1H Sword (`Machete`) + Armoured Tower Shield | 4.38 -> 6.52 -> **7.13** | `39,932.3` *(Boss: 40,123.4)* | `3,402 / 0` | `78 / 77 / 78 / 75%` | 0 | completed | CP2-B / CP2-R2 / CP4-A1 |
| Duelist / Knight | 2 | Cyclone Vaal Bannerlord & Honourbound Knight ([Report](builds/duelist/knight/cyclone_vaal_honourbound_report.md) \| [XML](builds/duelist/knight/cyclone_vaal_honourbound.xml)) | `Cyclone` | 2H `Hungering Longsword` (WS1) + 2H `Greatsword` (WS2 `Worldcutter`) | 4.40 -> 6.58 -> **6.95** | `36,005.1` *(Boss: 37,043.1; WS2 Cyclone: 39,925.2 Pin / 40,813.2 Boss; WS2 Worldcutter: 40,071.7 AvgDmg / 77,450.5 TotalDPS)* | `3,136 / 0` | `76 / 75 / 76 / 75%` | 0 | completed | CP2-B / CP2-R2 / CP4-A1 |
| Duelist / Master at Arms | 1 | Perforate (Drill) Blood Loss & Crimson Assault Bleed ([Report](builds/duelist/master_at_arms/perforate_blood_loss_bleed_report.md) \| [XML](builds/duelist/master_at_arms/perforate_blood_loss_bleed.xml)) | `Perforate (Drill)` | WS1: 2H Phys `Greatsword` / WS2: 2H `Balanced Longsword` / WS3: `Machete` + Tower Shield | 4.55 -> 6.20 -> **6.77** | `213,583.9` *(Boss: 216,094.6; WS2: 137,827.4 Pin)* | `4,041 / 0` *(4,266 WS3)* | `75 / 75 / 75 / 75%` | 0 | completed | CP2-C / CP2-R3 / CP4-A1 |
| Duelist / Master at Arms | 2 | Brinerot Warband Dual Swords Cyclone & Charged Slash ([Report](builds/duelist/master_at_arms/brinerot_cyclone_charged_slash_report.md) \| [XML](builds/duelist/master_at_arms/brinerot_cyclone_charged_slash.xml)) | `Cyclone` | WS1: Dual Ele `Sabres` / WS2: 2H `Balanced Longsword` / WS3: Dual Crit `Kopis` | 4.60 -> 6.03 -> **6.50** | `30,882.7` *(Boss: 31,825.0; WS2: 29,304.4 Pin)* | `3,364 / 0` | `75 / 75 / 75 / 75%` | 0 | completed | CP2-C / CP2-R3 / CP4-A1 |
| Shadow / Assassin | 1 | Blade of Night Perma-Eclipse Crit Assassin ([Report](builds/shadow/assassin/blade_of_night_crit_assassin_report.md) \| [XML](builds/shadow/assassin/blade_of_night_crit_assassin.xml)) | `Blade of Night` | Dual Daggers (`Honed Dagger` WS1 / `Hexed Blade` WS2) | 4.42 -> 6.92 -> **6.93** | `23,127.0` *(Boss: 23,513.9; WS2: 22,634.9 Pin; Native: 27,611.6)* | `2,620 / 2,458` | `75 / 75 / 75 / 75%` | 0 | completed | CP2-D / CP2-R4 / CP2-S2 / CP4-A2 |
| Shadow / Assassin | 2 | Viper Strike Buckler Parry Poison Assassin ([Report](builds/shadow/assassin/viper_strike_poison_assassin_report.md) \| [XML](builds/shadow/assassin/viper_strike_poison_assassin.xml)) | `Viper Strike` | 1H `Honed Dagger` + `Desert Buckler` (WS1 Parry) / Dual Daggers (WS2) | 4.65 -> 7.17 -> **6.97** | `45,643.2` *(Hit + 1-Stack Poison; Cursed Pin (Despair; Withered=0): 59,284.9; Boss: 45,898.7 / 59,540.4 Cursed)* | `3,083 / 7` | `75 / 75 / 75 / 78%` | 0 | completed | CP2-D / CP2-R4 / CP2-S2 / CP4-A2 |
| Shadow / Infiltrator | 1 | Fire Trap Detonator & Runic Ward Infiltrator ([Report](builds/shadow/infiltrator/fire_trap_detonator_ward_report.md) \| [XML](builds/shadow/infiltrator/fire_trap_detonator_ward.xml)) | `Fire Trap` | 2H `Lethal Trap` (WS1) + `Honed Dagger` & `Desert Buckler` (WS2) | 4.53 -> 6.52 -> **7.05** | `83,696` *(CD-gated `AvgHit/3.80s + Ignite`; Cursed Pin: 131,263; Boss: 113,426 / 161,180 Cursed)* | `2,622 / 3,040` *(2,825 WS2)* | `75 / 75 / 75 / 75%` | 0 | completed | CP2-E / CP2-R5 / CP2-S3 / CP4-A2 |
| Shadow / Infiltrator | 2 | Cobra Lash & Whirling Blades Spectral Impale Infiltrator ([Report](builds/shadow/infiltrator/cobra_lash_spectral_impale_report.md) \| [XML](builds/shadow/infiltrator/cobra_lash_spectral_impale.xml)) | `Cobra Lash` | Dual `Honed Daggers` (WS1) + `Honed Dagger` & `Desert Buckler` (WS2) | 4.30 -> 6.53 -> **6.65** | `28,067` *(Cursed Pin: 31,514; Boss: 28,577 / 32,025 Cursed)* | `2,597 / 2,280` *(2,799 WS2)* | `75 / 75 / 75 / 75%` | 0 | completed | CP2-E / CP2-R5 / CP2-S3 / CP4-A2 |

*All 8 Batch 1 builds report honest uncursed Pinnacle sustained DPS and live Pinnacle `maxHits` (`L90 Endgame` `enemyIsBoss="Pinnacle"`) in the headline column (with Standard Boss, Cursed, and WS2 figures separated parenthetically) and are verified end-to-end by `tests/test_gauntlet_builds.py` under `strict_audit=True` (`characterLevelAutoMode="true"`, exact `L1..L90` auto-levels, `0` warnings and `0` `auditInvariants` across every loadout and populated weapon set, `0` trailing XML whitespace, 100% native `Crafted: true` + `POBMCP.pools` legal rare/magic gear & jewels, legal non-corrupted Artificer socket caps, capped Endgame resists, zero unparsed non-charm `mod.extra` lines, and zero opaque grounding-API redirects).*

## Batch 1 Cold 6-Axis Grade Breakdown (V3)

| Build (`slug`) | `leveling_curve` | `map_clear_qol` | `sustained_boss_dps` | `survivability_recovery` | `budget_progression` | `pob2_accuracy` | **`overall`** | `engineGaps` (Count & Highlights) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `charged_slash_bastion` | 7.4 | 7.2 | 7.0 | 7.8 | 6.7 | 6.7 | **7.13** | **7:** `empty_base_flags` (`Charged Slash`), unmapped `Ancestral Call II`, unparsed `Lead the Crusade` / `Righteous Bastion` / `Staggering Wounds`, `Armour-to-Elemental` & `Companion` caveats |
| `cyclone_vaal_honourbound` | 7.2 | 7.9 | 6.8 | 6.9 | 6.3 | 6.6 | **6.95** | **7:** `empty_base_flags` (`Cyclone`), unparsed `Honourbound` / `Lead the Crusade` / `Staggering Wounds` / `Glory Generation`, `Armour-to-Elemental` & `Deflection` caveats |
| `perforate_blood_loss_bleed` | 7.3 | 6.8 | 7.7 | 6.9 | 6.3 | 5.6 | **6.77** | **11:** `empty_base_flags` & `missing_final_strike` (`Perforate`), unmapped `Perforate` (quality) & `Open Wound II`, unparsed `Conviction` / `Defensive Styles` (`Abundance`) / `Manifold Master` / `Traditions of Combat` / `Staggering Wounds`, `Armour-to-Elemental` & `Deflection` caveats |
| `brinerot_cyclone_charged_slash` | 7.3 | 8.1 | 6.5 | 6.4 | 6.1 | 4.6 | **6.50** | **9:** `empty_base_flags` (`Cyclone`), all 4 Brinerot Warband notables (`Tsoatha's Blessing`, `Lightning Strikes`, `Deadly Current`, `The Storm Lord`), `Perpetual Motion`, `Manifold Master`, `Armour-to-Elemental` & `Deflection` |
| `blade_of_night_crit_assassin` | 7.4 | 7.3 | 6.5 | 7.7 | 6.5 | 6.2 | **6.93** | **6:** `empty_base_flags` (`Blade of Night`), unparsed `Dark Fortune` / `Reaper's Touch` / `Darkness Effect` / `Ambush Damage`, `Deflection` caveat |
| `viper_strike_poison_assassin` | 7.7 | 7.1 | 7.4 | 6.6 | 7.3 | 5.7 | **6.97** | **8:** `empty_base_flags` (`Viper Strike`), unmapped `Bursting Plague`, unparsed `Lethal Venom` / `Into the Shadows` / `Dark Fortune` / `Reaper's Touch` / `Reduced Enemy Detection Range`, `Deflection` caveat *(native `showAverage` flag; CP3 `combat_skills.lua` computes `45,643.2` directly)* |
| `fire_trap_detonator_ward` | 7.5 | 7.0 | 7.6 | 7.7 | 7.3 | 5.2 | **7.05** | **12:** `cooldown_blind_dps` (`Fire Trap` detonation `FullDPS` ~1.87x inflated over `AvgHit/3.80s + Ignite`; CP3 `combat_skills.lua` computes `83,696.5` directly), `empty_base_flags` (`Fire Trap`), unparsed `Target: Cadigan's Forge` / `Target: The Lord's Labyrinth` / `Leave No Trace` / `Expert Planning` / `Engineering Enigma` / `Devastating Devices` / `Surpassing Trap Rearm Chance` / `Clever Construction` / `Crashing Wave`, `Deflection` |
| `cobra_lash_spectral_impale` | 7.4 | 8.2 | 6.4 | 7.2 | 6.1 | 4.6 | **6.65** | **19** *(24 raw nodes)*: `empty_base_flags` (`Cobra Lash`), unparsed `Target: Maligaro's Workshop` / `The Grand Heist` / `Perfect Crime` / `Shade Life` / `Stolen Sight` + Shadow Impale/Poison wheel, `Deflection` |

## Batch 2 Detailed Scoreboard (Warrior — 6 Build Slots)

| Ascendancy | Slot | Build / Archetype | Primary Skill | Weapon Setup | V1 -> V2 -> V3 Overall | V3 Sustained Pinnacle DPS | Life / ES | Endgame Resists (F/C/L/Ch) | Warnings | Status | Owner |
|---|---:|---|---|---|---|---:|---|---|---:|---|---|
| Warrior / Titan | 1 | Sunder Earthbreaker & Ancestral Slam Colossus ([Report](builds/warrior/titan/sunder_earthbreaker_titan_report.md) \| [XML](builds/warrior/titan/sunder_earthbreaker_titan.xml)) | `Sunder (Wave)` | 2H Mace (`Massive Greathammer`) | 4.93 -> 7.17 -> **7.42** | `83,498.3` *(Boss: 83,647.0; Hammer of the Gods Glory Finisher: 118,832.5 AvgHit / 98,987.5 DPS Pin)* | `4,592 / 0` | `78 / 75 / 75 / 75%` | 0 | completed | CP4-B |
| Warrior / Titan | 2 | Giant's Blood Stampede & Fire-Tempered Shield Bastion ([Report](builds/warrior/titan/giants_blood_stampede_bastion_report.md) \| [XML](builds/warrior/titan/giants_blood_stampede_bastion.xml)) | `Stampede (Slam)` | Giant's Blood 2H Mace (`Massive Greathammer`) + `Tawhoan Tower Shield` | 4.95 -> 7.18 -> **7.42** | `91,196.3` *(Boss: 97,332.5; Shield Wall Shatter: 30,703.1 AvgHit / 38,071.9 DPS Pin)* | `3,432 / 0` | `78 / 77 / 77 / 75%` | 0 | completed | CP4-B |
| Warrior / Warbringer | 1 | Ancestral Sunder Totem Warbringer ([Report](builds/warrior/warbringer/ancestral_sunder_totem_warbringer_report.md) \| [XML](builds/warrior/warbringer/ancestral_sunder_totem_warbringer.xml)) | `Ancestral Warrior Totem (Sunder)` | 2H Mace (`Massive Greathammer`) | 4.55 -> 6.83 -> **7.23** | `188,931.1` *(1 Totem; Boss: 189,085.2)* | `3,657 / 0` | `80 / 77 / 77 / 77%` | 0 | completed | CP4-C |
| Warrior / Warbringer | 2 | Shield Wall Fortress Warbringer ([Report](builds/warrior/warbringer/shield_wall_fortress_warbringer_report.md) \| [XML](builds/warrior/warbringer/shield_wall_fortress_warbringer.xml)) | `Shield Wall` | 1H Mace (`Flanged Mace`) + `Tawhoan Tower Shield` | 4.58 -> 6.97 -> **7.32** | `96,794.2` *(Boss: 97,023.5)* | `3,828 / 0` | `80 / 79 / 79 / 77%` | 0 | completed | CP4-C |
| Warrior / Smith of Kitava | 1 | Sunder Tempered Forge & Blood Magic Smith ([Report](builds/warrior/smith_of_kitava/sunder_tempered_forge_report.md) \| [XML](builds/warrior/smith_of_kitava/sunder_tempered_forge.xml)) | `Sunder` | 2H Mace (`Massive Greathammer`) + Normal `Ornate Plate` | 5.38 -> 7.10 -> **7.50** | `155,648.7` *(Boss: 166,888.6)* | `3,739 / 0` | `83 / 83 / 83 / 75%` | 0 | completed | CP4-D |
| Warrior / Smith of Kitava | 2 | Shield Wall Avatar of Fire & Heat of the Forge Smith ([Report](builds/warrior/smith_of_kitava/shield_wall_forged_bastion_report.md) \| [XML](builds/warrior/smith_of_kitava/shield_wall_forged_bastion.xml)) | `Shield Wall` | 1H Mace (`Molten Hammer`) + `Tawhoan Tower Shield` + Normal `Warlord Cuirass` | 5.33 -> 7.15 -> **7.43** | `88,376.9` *(Boss: 91,885.3)* | `3,293 / 0` | `86 / 86 / 86 / 75%` | 0 | completed | CP4-D |

*All 6 Batch 2 Warrior builds report honest uncursed Pinnacle sustained DPS and live Pinnacle `maxHits` (`L90 Endgame` `enemyIsBoss="Pinnacle"`) at verified `100.0%` passive sustain (with Standard Boss and secondary Glory/Wall-shatter figures separated parenthetically) and pass `tests/test_gauntlet_builds.py` under `strict_audit=True` (`characterLevelAutoMode="true"`, exact `L1..L90` auto-levels, `0` warnings and `0` `auditInvariants` across every loadout, `0` trailing XML whitespace, 100% native `Crafted: true` legal rare/magic gear & jewels plus legal `Rarity: NORMAL` `Smith's Masterwork` Body Armours, legal non-corrupted Artificer socket caps, capped Endgame resists, `0` non-charm `mod.extra`, and `0` opaque redirects).*

## Batch 2 Cold 6-Axis Grade Breakdown (V3)

| Build (`slug`) | `leveling_curve` | `map_clear_qol` | `sustained_boss_dps` | `survivability_recovery` | `budget_progression` | `pob2_accuracy` | **`overall`** | `engineGaps` (Count & Highlights) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `sunder_earthbreaker_titan` | 7.4 | 7.0 | 7.5 | 7.8 | 6.8 | 8.0 | **7.42** | **2:** unparsed `Earthbreaker` (`35%` Surpassing Aftershock), `Armour-to-Elemental` caveat *(zero `empty_base_flags`, zero `unmapped_skill_stat`)* |
| `giants_blood_stampede_bastion` | 7.6 | 7.5 | 7.6 | 7.6 | 6.6 | 7.6 | **7.42** | **3:** unparsed `Crushing Impacts` / `Mountain Splitter`, `Armour-to-Elemental` caveat *(zero `empty_base_flags`, zero `unmapped_skill_stat`)* |
| `ancestral_sunder_totem_warbringer` | 7.4 | 6.8 | 7.7 | 7.2 | 6.7 | 7.6 | **7.23** | **2:** unmapped `SupportAncestralWarriorTotemPlayer`, `Armour-to-Elemental` caveat *(4/4 Warbringer ascendancy notables parsed cleanly; `Wooden Wall` `TotalTotemLife` excluded from player Max Hits)* |
| `shield_wall_fortress_warbringer` | 7.5 | 7.2 | 7.4 | 7.9 | 6.6 | 7.3 | **7.32** | **3:** unmapped `Shield Wall` (Q20 slammed stat), unparsed `Warcaller's Bellow` (zero-CD warcry), `Armour-to-Elemental` caveat *(3/4 Warbringer ascendancy notables parsed cleanly)* |
| `sunder_tempered_forge` | 7.5 | 7.0 | 7.8 | 7.8 | 6.8 | 8.1 | **7.50** | **2:** unparsed `Smith's Masterwork` (Normal Body Armour restriction), `Armour-to-Elemental` caveat *(zero `empty_base_flags`, zero `unmapped_skill_stat`)* |
| `shield_wall_forged_bastion` | 7.5 | 7.3 | 7.5 | 7.9 | 6.6 | 7.8 | **7.43** | **3:** unmapped `Shield Wall` (Q20 slammed stat), unparsed `Smith's Masterwork` (Normal Body Armour restriction), `Armour-to-Elemental` caveat *(zero `empty_base_flags`; `5/5` non-meta gems in `Fire Spell on Hit`)* |

## Newly Discovered PoB2 v0.26.0 / MCP Gaps Queue (For Batch 3+)

Batches 1–2 surfaced concrete upstream PoB2 `v0.26.0` and MCP tooling gaps; CP3 (`424dc04`) resolved the highest-priority MCP items while Batch 2 Warrior documented remaining upstream PoB2 `v0.26.0` parser caveats for Batches 3–8:

| Priority | Component | Gap / Defect Observed | Status / Batch 3+ Action |
|---|---|---|---|
| **Resolved (CP3 `424dc04`)** | `combat_skills.lua` / `combat.lua` | **Dual-skill Cooldown-Detonation Traps & Non-Channel `showAverage` Blind Spots:** Paired Throw-CD (`FireTrapThrowPlayer`, `effCD=3.80s`) + Detonation (`FireTrapPlayer`) traps previously inflated `FullDPS` ~1.9–2.2x with `sustainKnown=false`, and `Viper Strike`'s `showAverage` flag returned `sustainedDPS = 0`. | **Fixed in CP3 (`424dc04`):** `combat_skills.lua` computes `AvgHit / effCD + IgniteDPS` with paired throw-skill mana-rate sustain (`Fire Trap`: `83,696.5` Pinnacle, `sustainKnown=true`) and computes `TotalDPS + TotalDotDPS` for non-channel/non-stage `showAverage` skills (`Viper Strike`: `45,643.2` Pinnacle). |
| **Resolved (CP3 `424dc04`)** | `crafting.lua` (`validate_item` / `craft_item`) | **Non-Corrupted Artificer Socket Caps, Raw Prefix/Suffix Parity, Anoint/Rune Legality & Charm Implicit `mod.extra`:** Hand-written rares could overflow affix/socket caps (`2`-socket 1H Daggers) and `roundtrip()` rejected legal Charm bases (`Thawing`, `Staunching`, `Amethyst`, `Grounding`) whose trigger text emits `mod.extra`. | **Fixed in CP3 (`424dc04`):** `crafting.lua` enforces `socketCap(base)` (`2` for 2H/Body/Trap; `1` for 1H/Shield/Focus/Helm/Gloves/Boots; `0` otherwise), raw `Prefix:`/`Suffix:` parity, `Quality == 0` on Charms, valid Runes & Amulet anoints, and exempts base-innate Charm implicit `mod.extra` lines. |
| **Resolved (CP3 `424dc04`)** | `support_guard.lua` | **Triggered-Skill `FullDPS` Padders, Unmapped `Elemental Confluence` & Trap Speed Traps:** `Armour Implosion`, `Armour Explosion`, `Dismember I/II`, `Deadly Resolve` padded `FullDPS`, `Living Lightning` zeroed main-skill DPS, `Elemental Confluence` gave `+0.0%` DPS for `+19%` Mana/s, and speed supports padded cooldown-gated traps. | **Fixed in CP3 (`424dc04`):** `support_guard.lua` guards triggered-skill padders/zeroers via `additionalGrantedEffectId1`, blocks unmapped `Elemental Confluence`, and rejects pure speed supports (`Rapid Attacks`/`Rapid Casting`) on cooldown-gated `ThrowsTrap`/`TriggeredByTrap` skills. |
| **Resolved (CP3 `424dc04`)** | `damage_audit.lua` / `audit_invariants.lua` | **Post-Audit `loadout_weapon_set()` Restore Warning (`CP2-S7`) & Build-Audit Invariants:** `damage_audit()` previously left transient warnings on subsequent `loadout_weapon_set()` calls and lacked mechanical detection for unlock constraints, orphaned mechanics, Meta 5-socket caps, and unsupported default attacks. | **Fixed in CP3 (`424dc04`) & activated in `CP4-E`:** `damage_audit.lua` unconditionally syncs `PopulateSlots(); U.recalc()` on restore and emits `auditInvariants` (`unlock_constraint_violation`, `orphaned_mechanic`, `meta_socket_limit_exceeded`, `unsupported_default_attack`), enforced by default (`strict_audit=True`) in `tests/gauntlet_checks.py`. |
| **Resolved (CP3 `424dc04`)** | `passives.lua` / `toolset_generate.py` / `attribute_budget.lua` | **24-Quest-Point Cap & Multi-Endgame Basetype/Attribute Realism:** `passives_apply` previously capped points at `level - 1` (rejecting PoE2 1.0's 24 quest points) and generator lacked multi-endgame tiers, travel-node attribute flex, and post-passive base upgrading. | **Fixed in CP3 (`424dc04`):** Added opt-in `includeQuestPoints` matching `QuestRewards.lua`, `endgame_tiers=True` stages `7..10`, `attribute_budget.lua` travel-node flex + support `+5` overhead, and `POBMCP.upgradeBases`. |
| **P1 (Open)** | PoB2 `SkillsTab.lua` / XML export | **9-Slot Auto-Granted Group Counting Bug & `removed="true"` Cache Pattern:** PoB2 counts weapon defaults and ascendancy-granted skills (`Vaal Standard`, `Honourbound Blade`, `Liberator's Chariot`, `Dart Traps`, `Remnants of Kalguur`, `Scapegoat`, `Parry`, `Fire Spell on Hit`, `Temper Weapon`, `Ancestral Spirits`) against the 9-group limit; directly serialized `source="Default Attack"` groups can overcount before `CalcSetup` sets `fromItem=true`. | Discipline explicit player groups (`<= 4–6` on heavy-granted ascendancies), strip empty auto-granted groups from inactive `<SkillSet>`s, and serialize weapon-granted default-attack supports via PoB2's native `removed="true"` `removedSocketGroupList` cache so `CalcSetup` merges them with `fromItem=true` (`0` warnings, `0` `auditInvariants`). |
| **P1 (Open)** | MCP `gems_supports` (`gems.lua`) | **Secondary-Skill & Tag-Overlap Gaps:** `compatible()` only checks primary `active.grantedEffect` (missing `FireTrapPlayer` hit/elemental supports when `Fire Trap`'s primary effect is `FireTrapThrowPlayer`), and `priority()` drops valid cross-tag supports with zero `gem.tags` overlap. | Extend `gems_supports` / `supportCandidates` to inspect secondary granted effects (`additionalGrantedEffects`) and relax strict tag-overlap filtering before Witch/Sorceress batches. |
| **P2 (Open)** | `support_guard` / `damage_audit` | **Zero-Marginal-Gain Redundant Penetration Supports:** Supports like `Fire Penetration II` (`+20%` mana mult) add `+0.0` DPS when passive-tree penetration already hits PoE2's `0%` enemy resistance floor (and can block curse negative-res hit scaling). | Flag zero-marginal-gain penetration supports (`+0.0` leave-one-out DPS against the `0%` PoE2 penetration floor) in `support_guard` / `damage_audit` for elemental Batches 3–4 (Witch, Sorceress). |
| **P2 (Open)** | PoB2 `v0.26.0` Ascendancy & Skill Parser (Batch 1–2) | **Unparsed Ascendancy Notables & Unmapped Skill/Support Stats:** **Batch 1** — Knight (`Righteous Bastion`, `Honourbound`, `Lead the Crusade`, `Glory Generation`), Master at Arms (`Tsoatha's Blessing`/`Lightning Strikes`/`Deadly Current`/`The Storm Lord`, `Manifold Master` + `allocMode` `-2` auto-level bug & `+1` bonus passive `34463`, `Conviction`, `Abundance`, `Perpetual Motion`), Assassin (`Lethal Venom`, `Into the Shadows`, `Dark Fortune`, `Darkness Effect`, `Ambush Damage`, `Reaper's Touch`), Infiltrator (`Target: Cadigan's Forge`, `Target: The Lord's Labyrinth`, `Leave No Trace`, `Expert Planning`/`Engineering Enigma`, `Target: Maligaro's Workshop`, `The Grand Heist`, `Perfect Crime`, `Stolen Sight`, Shadow Impale wheel). **Batch 2 (Warrior)** — Titan (`Earthbreaker` 35% Surpassing Aftershock, `Crushing Impacts` Crushing Blows, `Mountain Splitter` 3rd-slam 3 additional Aftershocks), Warbringer (`Warcaller's Bellow` zero-cooldown Warcries; `Wooden Wall` `TotalTotemLife` not populated into player `modDB` by `Ancestral Warrior Totem`), Smith of Kitava (`Smith's Masterwork` `"Can only use a Normal Body Armour"` restriction line — connected Masterwork nodes parse cleanly); unmapped skill/support stats on `Shield Wall` (20% quality `shield_wall_damage_+%_final_when_slammed`) and `SupportAncestralWarriorTotemPlayer`. | Continue logging all `unparsed_passive` and `unmapped_skill_stat` codes via `damage_audit.engineGaps`, never inject synthetic custom mods, and audit every Batch 3–8 ascendancy for unparsed restriction/lockout rules (e.g., `Smith's Masterwork` Normal Body Armour, `Lethal Venom` lockout) before optimizing. |
| **P2 (Open)** | PoB2 `v0.26.0` 1.0 Item Bases | **1.0 Base Implicits Emitting `mod.extra`:** Swords (`Messer`, `Khanda`, `Kalguuran Shortsword`, `Rippled Longsword`, `Flamberge`, `Claymore`), Daggers (`Crescent Dagger`, `Ornate Knife`, `Spectral Kris`, `Ritual Dagger`, `Plate Piercer`, `Midnight Dirk`, `Storm Dagger`, `Cinquedea`, `Moon Dagger`), Traps (`Arsonist's Trap`, `Brazier Trap`), Warrior Maces (`Cultist Greathammer`, `Zealot Greathammer`, `Fanatic Greathammer`, `Plated Mace`, `Brigand Mace`, `Construct Hammer`, `Morning Star`, `Crown Mace`, `Marauding Mace`, `Fortified Hammer`), and Body Armours (`Glorious Plate`, `Conqueror Plate`, `Champion Cuirass`). | Screen candidate item bases for `mod.extra == nil` (enforced by CP3 `optimize.lua` & `validate_item`) before crafting Batch 3–8 loadouts and note live-game sidegrade bases in `_report.md`. |

## Master 27-Ascendancy Tracker (Batches 1–8)

| # | Batch | ID | Class | Ascendancy | Builds | Best V3 Overall | Batch Status | Ascendancy Status |
|---:|---:|---|---|---|---:|---:|---|---|
| 1 | 1 | `duelist/knight` | Duelist | Knight | 2/2 | 7.13 | completed | completed |
| 2 | 1 | `duelist/master_at_arms` | Duelist | Master at Arms | 2/2 | 6.77 | completed | completed |
| 3 | 1 | `shadow/assassin` | Shadow | Assassin | 2/2 | 6.97 | completed | completed |
| 4 | 1 | `shadow/infiltrator` | Shadow | Infiltrator | 2/2 | 7.05 | completed | completed |
| 5 | 2 | `warrior/titan` | Warrior | Titan | 2/2 | 7.42 | completed | completed |
| 6 | 2 | `warrior/warbringer` | Warrior | Warbringer | 2/2 | 7.32 | completed | completed |
| 7 | 2 | `warrior/smith_of_kitava` | Warrior | Smith of Kitava | 2/2 | 7.50 | completed | completed |
| 8 | 3 | `witch/infernalist` | Witch | Infernalist | 0/2 | — | pending | pending |
| 9 | 3 | `witch/blood_mage` | Witch | Blood Mage | 0/2 | — | pending | pending |
| 10 | 3 | `witch/lich` | Witch | Lich | 0/2 | — | pending | pending |
| 11 | 3 | `witch/abyssal_lich` | Witch | Abyssal Lich | 0/2 | — | pending | pending |
| 12 | 4 | `sorceress/stormweaver` | Sorceress | Stormweaver | 0/2 | — | pending | pending |
| 13 | 4 | `sorceress/chronomancer` | Sorceress | Chronomancer | 0/2 | — | pending | pending |
| 14 | 4 | `sorceress/disciple_of_varashta` | Sorceress | Disciple of Varashta | 0/2 | — | pending | pending |
| 15 | 5 | `huntress/amazon` | Huntress | Amazon | 0/2 | — | pending | pending |
| 16 | 5 | `huntress/ritualist` | Huntress | Ritualist | 0/2 | — | pending | pending |
| 17 | 5 | `huntress/spirit_walker` | Huntress | Spirit Walker | 0/2 | — | pending | pending |
| 18 | 6 | `mercenary/witchhunter` | Mercenary | Witchhunter | 0/2 | — | pending | pending |
| 19 | 6 | `mercenary/gemling_legionnaire` | Mercenary | Gemling Legionnaire | 0/2 | — | pending | pending |
| 20 | 6 | `mercenary/tactician` | Mercenary | Tactician | 0/2 | — | pending | pending |
| 21 | 7 | `monk/invoker` | Monk | Invoker | 0/2 | — | pending | pending |
| 22 | 7 | `monk/acolyte_of_chayula` | Monk | Acolyte of Chayula | 0/2 | — | pending | pending |
| 23 | 7 | `monk/martial_artist` | Monk | Martial Artist | 0/2 | — | pending | pending |
| 24 | 8 | `ranger/deadeye` | Ranger | Deadeye | 0/2 | — | pending | pending |
| 25 | 8 | `ranger/pathfinder` | Ranger | Pathfinder | 0/2 | — | pending | pending |
| 26 | 8 | `druid/oracle` | Druid | Oracle | 0/2 | — | pending | pending |
| 27 | 8 | `druid/shaman` | Druid | Shaman | 0/2 | — | pending | pending |

## Per-Build Entry Schema (`ledger.json`)

Each entry appended to `ascendancies[*].builds` by CP2-F must conform to:

```json
{
  "slug": "perforate_squire_banners",
  "name": "Perforate Squire & Banners",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/duelist/knight/perforate_squire_banners.xml",
  "reportPath": "docs/gauntlet/builds/duelist/knight/perforate_squire_banners_report.md",
  "primarySkill": "Perforate",
  "weaponSetup": "1H Sword + Shield / Weapon Swap",
  "researchLinks": ["https://..."],
  "engineGaps": ["empty_base_flags: Perforate", "missing_final_strike: Perforate"],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 6.5,
        "map_clear_qol": 6.0,
        "sustained_boss_dps": 6.5,
        "survivability_recovery": 7.0,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.5,
        "overall": 6.75
      },
      "sustainedDps": 0,
      "burstDps": 0,
      "life": 0,
      "es": 0,
      "maxHits": { "phys": 0, "fire": 0, "cold": 0, "lightning": 0, "chaos": 0 },
      "resists": { "fire": 75, "cold": 75, "lightning": 75, "chaos": 75 },
      "budget": "League Start"
    },
    "v2": {},
    "v3": {}
  }
}
```
