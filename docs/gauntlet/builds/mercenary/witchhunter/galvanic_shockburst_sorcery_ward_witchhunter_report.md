# Galvanic Shards / Shockburst Sorcery Ward Witchhunter (Mercenary — Witchhunter)

## Overview

- **Class / Ascendancy:** Mercenary — Witchhunter (`Obsessive Rituals [38601]` -> `Ceremonial Ablution [6935]` -> `Pitiless Killer [61973]` -> `Zealous Inquisition [37078]`)
- **Primary Skill & Loop:** Crossbow Lightning Crit **`Galvanic Rounds`** (PoB2 `v0.26.0` canonical name for *Galvanic Shards*; Level 20 Q20 scaled to **Level 28** via `+5` All Projectile Skills `Intricate Crossbow` and `+3` All Projectile Skills `Solar Amulet`; 6-link: `Lightning Attunement`, `Elemental Armament II`, `Deliberation`, `Rapid Attacks II`, `Heavy Projectiles II`) paired with **`Shockburst Shards`** (PoB2 `v0.26.0` canonical name for *Shockburst Rounds*; `includeInFullDPS="false"`, Level 28 5-link with `Lightning Attunement`, `Elemental Armament II`, `Lightning Exposure`, `Rapid Attacks II` — **`11,005.2`** per-shard Pinnacle DPS [`5,737.2` AvgDmg at `1.822/s`, firing 8 shotgunning shards + Shock-detonating pulses in live play] and Lightning Exposure applier), **`Wind Dancer`** (`Precision II`, `Clarity II`, `Vitality II` — natively `maintained` in `combat_options.lua`), **`Herald of Thunder`** (`includeInFullDPS="false"`, `Lightning Attunement`, `Elemental Armament II`, `Cannibalism I` — pack-clear lightning bolts and life-on-kill), tree-granted **`Sorcery Ward`** (`Tree:38601`, natively `maintained` in `combat_options.lua`), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 8 Q20 [`reqInt = 48 <= 62`], `Heightened Curse`, `Focused Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed). PoB2's auto-created Crossbow default-attack group (`Crossbow Shot` / `MeleeCrossbowPlayer`) is cached cleanly with `Rapid Attacks I` via PoB2's native `removed="true"` pattern for **0 `unsupported_default_attack` invariants** across all 7 loadouts.
- **Ascendancy & Sorcery Ward Engine (`Obsessive Rituals` + `Ceremonial Ablution` + `Pitiless Killer` + `Zealous Inquisition`):** Three of four Witchhunter ascendancy notables parse 100% natively in PoB2 `v0.26.0` (`Zealous Inquisition` has 1 unparsed bonus-chance line against Undead and Demons). **`Obsessive Rituals [38601]`** applies `50% less Armour and Evasion Rating` to grant **`Sorcery Ward`**, while **`Ceremonial Ablution [6935]`** converts the ward from elemental-only into an all-damage protective barrier covering **Physical, Fire, Cold, Lightning, and Chaos hits** (`sharedElementalAegis == 0`). By scaling hybrid Armour/Evasion gear (`Death Mail`, `Gladiatorial Helm`, `Blacksteel Gauntlets`, `Blacksteel Sabatons`) and Armour/EV tree clusters (`Battle-hardened`, `General's Bindings`, `Saqawal's Hide`, `Saqawal's Talon`, `Sturdy Metal`), the build reaches **`6,770` Armour (`42%` PDR)** + **`5,315` Evasion (`37%` Evade)** = **`3,626` `sharedAegis`** baseline (**`4,104` `sharedAegis`** at 3 `Wind Dancer` stacks) — strictly **`<= 5,000`** in every state so zero `sorcery_ward_uncapped` inflation occurs. **`Pitiless Killer [61973]`** adds native `Culling Strike` (`10,051.7` live `CullingDPS`, `+5.26%` effective damage), and **`Zealous Inquisition [37078]`** provides `10%` on-kill `100%`-monster-life Physical explosions for map clear.
- **Defensive Identity:** **`2,373` Life** layered behind **`3,626` All-Damage `Sorcery Ward`** (`4,104` at 3 `Wind Dancer` stacks), **`78% / 78% / 78% / 76%`** overcapped Maximum Resistances (`+7 / +12 / +14 / +15%` overcap at `L90 Endgame` via `Biostatic Ring`'s `+1%` All Max Res + `Soul Core of Puhuarte` / `Tzamoto` / `Xopec`), **`6,868` Physical / `23,996` Elemental / `24,996` Chaos** live Pinnacle Maximum Hits, **`6,770` Armour (`42%` PDR)**, **`5,315` Evasion (`37%`)**, **`3,827` Deflection Rating (`27%` Deflect Chance, conservatively excluded from Max Hits by PoB2 `v0.26.0`)**, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Catalysis`** (`5%` Phys taken as Random Element), **`117.7/s` Life Regeneration** (`Vitality II` + `Aegis Mail` + `Hard to Kill` + `Relentless`) + `10.1/s` Physical Attack Life Leech + `Cannibalism I`, **`Ritual Girdle`** (`Heavy Belt`, `Has 3 Charm Slot` & `25% increased Stun Threshold` implicits) with `Thawing`, `Staunching`, and `Amethyst` Charms, and **`1.334x` movement speed** (with `Intricate Crossbow`'s `13%` reduced skill-use movement penalty).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/mercenary/witchhunter/galvanic_shockburst_sorcery_ward_witchhunter.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewel** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Mercenary Witchhunter `Galvanic Shards` / `Shockburst Rounds` & `Sorcery Ward` community guides, gameplay showcases, PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Witchhunter Ascendancy](https://poe2db.tw/us/Witchhunter)
- [PoE2DB — Sorcery Ward](https://poe2db.tw/us/Sorcery_Ward)
- [PoE2DB — Obsessive Rituals](https://poe2db.tw/us/Obsessive_Rituals)
- [PoE2DB — Ceremonial Ablution](https://poe2db.tw/us/Ceremonial_Ablution)
- [PoE2DB — Pitiless Killer](https://poe2db.tw/us/Pitiless_Killer)
- [PoE2DB — Zealous Inquisition](https://poe2db.tw/us/Zealous_Inquisition)
- [PoE2DB — Galvanic Shards](https://poe2db.tw/us/Galvanic_Shards)
- [PoE2DB — Shockburst Rounds](https://poe2db.tw/us/Shockburst_Rounds)
- [Maxroll — PoE2 Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Mercenary Builds Hub](https://mobalytics.gg/poe-2/mercenary-builds)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Witchhunter Galvanic Shards & Shockburst Rounds Sorcery Ward Search](https://www.youtube.com/results?search_query=poe2+witchhunter+galvanic+shards+shockburst+rounds+sorcery+ward)

### Gameplay-Driven Reconsiderations

1. **Enforcing the Hard `Sorcery Ward <= 5,000` Cap (Zero `sorcery_ward_uncapped` Inflation):** PoE2 1.0 hard-caps `Sorcery Ward` at `5,000`, whereas PoB2 `v0.26.0` does not parse `aegis_unique_shield_max_value_unscalable_cap` (`sharedAegis = ceil(0.30 * (Armour + Evasion))` after `Obsessive Rituals`'s `50% less`). Keeping post-reduction `Armour + Evasion` at `6,770 + 5,315 = 12,085` yields **`3,626` `sharedAegis`** baseline and **`4,104` `sharedAegis`** even at full `3` `Wind Dancer` stacks — strong enough for `6,868` Phys / `23,996` Ele / `24,996` Chaos Max Hits while remaining strictly below `5,000` in every combat state (`0` `sorcery_ward_uncapped` gap).
2. **Canonical Clean Crossbow Progression (Zero `mod.extra` Traps, Zero Cannon-on-Ammo Conflict):** PoB2 `v0.26.0` leaves unparsed `mod.extra` lines on all 10 extra-bolt/reload Crossbow bases (`Dyad`, `Runeforged Dyad`, `Piercing`, `Twin`, `Dedalian`, `Esoteric`, `Runemastered Dyad`, `Elegant`, `Gemini`, `Extravagant`), and `Trarthan Cannon` explicitly forbids firing Ammunition skills (`Cannot load or fire Ammunition`). Progressing strictly through clean native bases (`Makeshift` -> `Varnished` -> `Taut` -> `Bleak` -> `Engraved` -> **`Intricate Crossbow`** at `1.65` base APS + `13%` reduced skill-use MS penalty) delivers zero `mod.extra` errors and superior rapid-fire `Galvanic Rounds` responsiveness (`11.507/s` firing speed, `27`-bolt magazine, `0.309s` reload).
3. **Purging Unmapped Ammo Supports (`Fresh Clip`, `Multishot`) & Stripping Phantom `Load` DPS:** Naive V1 socketed `Fresh Clip`, which triggers `unmapped_skill_stat` in PoB2 `v0.26.0`, and did not account for PoB2's Crossbow Ammo quirk where `CalcOffence.lua:1422` zeroes active bolt Mana cost while adding phantom `Load Galvanic Rounds` DPS (`+16,543.8`) onto raw `FullDPS` (`217,576.8`). Switching to 100% cleanly parsed supports (`Lightning Attunement`, `Elemental Armament II`, `Deliberation`, `Rapid Attacks II`, `Heavy Projectiles II`) and reporting CP9a `combat_report(enemy="pinnacle")` strips the phantom `Load` DPS cleanly to an honest **`201,033.0`** while verifying real recovered reload Mana sustain (`58.2/s` passive regen vs `16.2/s` reload cost = **`+42.0/s` surplus, `100.0%` uptime**).
4. **Capping Pure-Tree Lightning Penetration (`54%`) + Solving V1 Defenses & Overcapped Max Res:** Naive V1 had `0%` Lightning Penetration (`11,996.1` Pinnacle DPS), `62%` Lightning / `0%` Chaos resist, a `Herald of Thunder` Dexterity warning, and an uncached `Crossbow Shot` invariant. Routing **`54%` pure-tree Lightning Penetration** (`Surging Currents [42065]` + `Storm Surge [61921]` + 4x `6%` travel nodes), `Lightning Rod` (`30%` Lucky Lightning Hits), `Biostatic Ring` (`+1%` All Max Res), and the three elemental Soul Cores (`Puhuarte`, `Tzamoto`, `Xopec`) + `Soul Core of Ticaba` lifts Uncursed Pinnacle DPS by **`+1,575.8%`** (`11,996.1 -> 201,033.0`), caps resistances at **`78/78/78/76%`**, and boosts Chaos Max Hit from `4,429` to **`24,996`**.
5. **Honest Range-Accuracy Disclosure (`enemyDistance`) & Secondary `Shockburst Shards` Disclosure:** `Galvanic Rounds` maintains **`100%` Hit Chance (`201,033.0` Pinnacle DPS)** from point-blank (`dist=0`) out to **`enemyDistance = 60`** (`3,531` Accuracy via `Eagle Eye`, `Careful Aim`, and `Precision II`), tapering to `87%` Hit (`169,990.6`) at `dist=80` and `63%` Hit (`116,535.1`) at `dist=100` — fitting `Galvanic Rounds`' mid-range beam cone naturally. Secondary `Shockburst Shards` (`includeInFullDPS="false"`) is reported separately (`11,005.2` per-shard Pinnacle DPS) without padding headline DPS.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Three of four allocated Witchhunter Ascendancy notables (`Obsessive Rituals`, `Ceremonial Ablution`, `Pitiless Killer`), all 22 active passive-tree notables, `Anoint: Unquenchable Iron`, `Galvanic Rounds` supports, `Shockburst Shards` supports, `Wind Dancer`, and `Herald of Thunder` parse cleanly (`0` `empty_base_flags`, `0` `sorcery_ward_uncapped`, `0` `penetration_floor_caveat`), leaving **4 active `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Sorcery Ward` | PoB2 `v0.26.0` does not parse `aegis_unique_shield_max_value_unscalable_cap` (`5,000` hard cap) or `aegis_recharge_delay_ms`. Verified manually: our `sharedAegis` is **`3,626`** baseline and **`4,104`** at 3 `Wind Dancer` stacks (strictly `<= 5,000`), so zero shield inflation occurs. |
| `unparsed_passive` | `Zealous Inquisition` | 1 unparsed modifier line (`Chance is doubled against Undead and Demons`); the core `10%` 100%-life Phys explosion is natively modeled as `On Kill Monster Explosion` (`source="Explode"`) and excluded from single-target boss DPS. |
| `defence_or_companion_caveat` | `Deflection` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`3,827` rating = `27%` Deflect Chance) from Maximum Hit Taken below `100%`. Live-game hit mitigation against deflected hits exceeds our conservative Max Hit figures. |
| `crossbow_ammo_zero_mana_and_phantom_dps` | `Crossbow Ammo` | PoB2 `v0.26.0` zeroes Crossbow Ammo bolt Mana cost (`CalcOffence.lua:1422`) and adds phantom `Load Galvanic Rounds` DPS (`+16,543.8`) onto raw `FullDPS` (`217,576.8`). CP9a `combat_report(enemy="pinnacle")` strips the phantom Load DPS to honest **`201,033.0`** and recovers the true `38`-Mana reload cost (`16.20/s` vs `58.2/s` passive regen). |

*(Note: Shock magnitude, `Herald of Thunder` procs, `Zealous Inquisition` corpse explosions, and secondary `Shockburst Shards` shotgunning/pulses are conservatively excluded from headline `combat_report` DPS for strict honesty.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, raw PoB2 `FullDPS`, `enemyDistance` sensitivity, and secondary `Shockburst Shards` separated cleanly). Zero fake config toggles, zero inflated `windDancerStacks`, zero unchecked Shock toggles, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Galvanic Rounds`)** *(Std Boss)* | `11,996.1` *(16,388.7)* | `150,483.5` *(151,003.7)* | **`201,033.0`** *(201,693.1; raw FullDPS `217,576.8`)* | **+1,575.8%** |
| **Pinnacle Burst DPS (`Galvanic Rounds`)** *(Cursed)* | `11,996.1` *(—)* | `150,483.5` *(—)* | **`201,033.0`** *(201,033.0 — `54%` Pen floors `50%->26%` at `0%`)* | **+1,575.8%** |
| **Secondary Skill (`Shockburst Shards`, `includeInFullDPS=false`)** | Unlinked starter | Linked 5L (`Lightning Exposure`) | **`11,005.2` per-shard Pin DPS** (`5,737.2` AvgDmg, `1.822/s`, 8 shards + Pulse) | Dedicated boss burst |
| **Sustained Uptime (Recovered Reload Mana)** | `100.0%` (`25.6/s` vs `7.3/s`) | `100.0%` (`51.6/s` vs `14.0/s`) | **`100.0%`** (`58.2/s` vs `16.2/s`, **`+42.0/s` net**, `0/s` degen) | **+32.6/s Regen** |
| **Speed / Crit / AvgDmg / Mag & Reload** | `8.77/s` / `7.60%` x `2.00` / `1,300.0` / `18` (`0.36s`) | `11.42/s` / `16.81%` x `2.55` / `12,515.1` / `27` (`0.262s`) | **`11.507/s` / `17.16%` x `2.57` / `16,596.8` / `27` (`0.309s`)** | **+1,177% AvgDmg** |
| **Life / Sorcery Ward (`sharedAegis`) / Mana** | `2,657 / 1,772 (0 Ele) / 639` | `2,823 / 2,956 (0 Ele) / 623` | **`2,373 / 3,626 (4,104 WD3, 0 Ele) / 668`** | **+104.6% Ward (<=5k)** |
| **Armour / Evasion / Deflection / MS** | `2,848 (23%)` / `3,057 (25%)` / `0` / `1.315x` | `5,519 (38%)` / `4,333 (32%)` / `1,993 (15%)` / `1.286x` | **`6,770 (42%)` / `5,315 (37%)` / `3,827 (27%)` / `1.334x`** | **+138% Arm / +74% EV** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `4,697 / 15,818 / 15,818 / 10,802 / 4,429` | `6,519 / 20,639 / 20,639 / 19,928 / 23,116` | **`6,868 / 23,996 / 23,996 / 23,996 / 24,996`** | **+46% Phys / +464% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 62 / 0%` | `75 / 75 / 74 / 75%` | **`78 / 78 / 78 / 76%`** (`+7/+12/+14/+15%` OC) | **+3/+3/+16/+76%** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 162 (132)` | `135 / 162 (27)` | **`155 / 163 (8)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `1` / `1` / `4` | `0` / `0` / `4` | **`0` / `0` / `4`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Crossbow |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Fresh Clip` unmapped support trap and upgraded `Galvanic Rounds` to clean 6-link (`Lightning Attunement`, `Elemental Armament II`, `Deliberation`, `Rapid Attacks II`, `Heavy Projectiles II`); linked `Shockburst Shards` 5L (`Lightning Exposure`), `Wind Dancer` (`Precision II`, `Clarity II`, `Vitality I`), and `Herald of Thunder` (`Cannibalism I`); cached `Crossbow Shot` (`removed="true"` + `Rapid Attacks I`) to eliminate the `unsupported_default_attack` invariant; routed **`54%` pure-tree Lightning Penetration** (`Surging Currents`, `Storm Surge`, 4x `6%` travel nodes), `Lightning Rod`, `Specialised Shots`, `Rapid Reload`, `Allocates Unquenchable Iron`, and hybrid Armour/EV wheels; fixed the `Herald of Thunder` Dexterity warning via `AttributeOverride` rebalancing; upgraded to ilvl 78 `Engraved Crossbow` + mid-trade rares + 1 `Emerald` jewel — jumping Pinnacle sustained DPS from `12.0k` to `150.5k`, Sorcery Ward from `1,772` to `2,956`, and Chaos Max Hit from `4,429` to `23,116`.
- **V2 -> V3:** Upgraded `Engraved Crossbow` to ilvl 82 **`Stormbreaker Repeater`** (`Intricate Crossbow`, `+5` Proj Skills, `178%` Phys, flat Phys + T1 Lightning, `19%` AS, `65%` Crit, `2x Perfect Iron Rune`); crafted triple-Armour/EV-prefix **`Aegis Mail`** (`Death Mail`, `1,730` Arm / `1,603` EV, `26%` EV-to-Deflection, `35.8/s` Life Regen, `Perfect Iron Rune` + `Soul Core of Ticaba`), **`Inquisitor's Visor`** (`Gladiatorial Helm`, `Soul Core of Tzamoto`), **`Voltaic Grips`** (`Blacksteel Gauntlets`, `9.83%` Leech, `Soul Core of Puhuarte`), **`Warded Sabatons`** (`Blacksteel Sabatons`, `35%` MS, `Soul Core of Xopec`), **`Stormward Pendant`** (`Solar Amulet`, `+3` Proj, `+50` Spirit, `Allocates Unquenchable Iron`), **`Galvanic Biostatic Seal`** (`Biostatic Ring`, `+1%` All Max Res), **`Tempest Amethyst Loop`** (`Amethyst Ring`), **`Ritual Girdle`** (`Heavy Belt`, `3` Charm Slots), and **`Stormfang Emerald`** (`[31683]`) + disabled Level 8 Q20 `Elemental Weakness` (`reqInt = 48 <= 62`, `0` warnings even if toggled on) — reaching **`201,033.0`** Uncursed Pinnacle sustained DPS, **`78/78/78/76%`** overcapped Max Resists, **`3,626` `sharedAegis`** (`4,104` at 3 `Wind Dancer` stacks, strictly `<= 5,000`), and **`6,868` Phys / `23,996` Ele / `24,996` Chaos** Pinnacle Max Hits with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.5** | Smooth 0-warning, 0-invariant monotone curve (`L1 Fragmentation Rounds` -> `L25 Galvanic Rounds + Wind Dancer` -> `L45 Obsessive Rituals + Ceremonial Ablution [833 Ward] + Shockburst Shards + Herald of Thunder` -> `L65 Pitiless Killer + capped 75/75/75/75% res + 42.4k Pin DPS` -> `L75 Zealous Inquisition + 121.0k Pin DPS`) with legal belt-matched Charms (`0/0 -> 1/2 -> 2/2 -> 3/3`); docked slightly for transitional L25 `66%` Cold / `0%` Chaos and L45 `20%` Chaos resists before L65. |
| `map_clear_qol` | 5.6 | 7.9 | **8.2** | Rapid `11.507/s` 27-bolt `Galvanic Rounds` lightning beams chaining into `Herald of Thunder` + `Zealous Inquisition` (`10%` 100%-life Phys explosions) at `1.334x` movement speed with `Intricate Crossbow`'s `13%` reduced skill-use MS penalty and `0.309s` reloads (`100%` Hit Chance out to `dist=60`); grounded inside the `8.0–8.5` ranged-clear band given reload rhythm and `dist=80..100` accuracy taper (`87%..63%`). |
| `sustained_boss_dps` | 4.5 | 7.4 | **7.7** | **`201,033.0`** honest Uncursed Pinnacle sustained DPS (`201,693.1` Std Boss; `190,981.4` base + `10,051.7` `Pitiless Killer` Culling, `54%` pure-tree Pen, `Lightning Rod` Lucky hits) at verified `100.0%` passive Mana sustain (`58.2/s` regen vs `16.2/s` recovered reload cost, `+42.0/s` surplus), backed by `11,005.2` per-shard `Shockburst Shards` (`includeInFullDPS="false"`) and unmodeled Shock; anchored cleanly at the upper `40k–200k` (`7.0–7.9`) band. |
| `survivability_recovery` | 4.8 | 7.2 | **7.7** | `2,373` Life + **`3,626` All-Damage `Sorcery Ward`** (`4,104` at 3 `Wind Dancer` stacks, strictly `<= 5,000`) delivering **`6,868` Phys / `23,996` Ele / `24,996` Chaos** Pinnacle Max Hits with overcapped **`78/78/78/76%`** Max Res, `6,770` Armour (`42%` PDR), `5,315` EV (`37%`), `3,827` Deflection (`27%`), `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `Catalysis`, `117.7/s` Life Regen + `10.1/s` Leech + `Cannibalism I` + 3 Charms; grounded at `7.7` inside `7.5–7.9` noting `2,373` base Life during Ward recharge windows. |
| `budget_progression` | 7.0 | 7.1 | **6.7** | Single weapon set (`Intricate Crossbow`) with zero chase uniques or Lineage supports and a `150.5k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`+5` Proj Crossbow, `+3` Proj `Solar Amulet`, `Biostatic Ring`, triple-prefix `Death Mail`, `Perfect Iron Runes`, 4 Soul Cores, and 1 4-mod `Emerald` jewel, `~35–50 Div`). |
| `pob2_accuracy` | 6.0 | 7.4 | **7.4** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / 100%-legal `Crafted: true` gear across all 7 loadouts and zero `sorcery_ward_uncapped` inflation, docked `-1.6` (`-0.4` x 4) for `4` active `engineGaps` (`unmapped_skill_stat: Sorcery Ward`, `unparsed_passive: Zealous Inquisition`, `defence_or_companion_caveat: Deflection`, `crossbow_ammo_zero_mana_and_phantom_dps: Crossbow Ammo`). |
| **`overall` (mean)** | **5.48** | **7.37** | **7.53** | **High-DPS, 78%-max-res, strictly-capped Sorcery Ward Galvanic & Shockburst Witchhunter.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / Ward / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 0.4 / 0.0 | 0.9 / 0.1 | `50 / 0 / 48` | 0 / 0 / 0 / 0 | 50 / 50 / 50 / 50 / 50 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 296.0 / 163.1 | 296.0 / 163.1 | `842 / 0 / 154` *(102 ES)* | 75 / 66 / 75 / 0 | 1,024 / 3,776 / 2,776 / 3,776 / 893 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 2,517.2 / 1,732.9 | 2,517.2 / 1,732.9 | `1,480 / 833 / 320` *(138 ES)* | 75 / 75 / 75 / 20 | 2,603 / 9,804 / 9,804 / 9,804 / 2,978 | 80 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 43,688.0 / 42,435.3 | 43,688.0 / 42,435.3 | `2,534 / 2,528 / 649` | 75 / 75 / 75 / 75 | 5,737 / 20,248 / 20,248 / 20,248 / 20,248 | 135 / 162 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 122,590.8 / 120,987.6 | 122,590.8 / 120,987.6 | `2,613 / 2,954 / 540` | 75 / 75 / 75 / 75 | 6,314 / 22,268 / 22,268 / 22,268 / 22,268 | 135 / 162 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 149,660.1 / 148,504.7 | 149,660.1 / 148,504.7 | `2,434 / 3,215 / 572` | 78 / 78 / 75 / 76 | 6,444 / 25,677 / 25,677 / 22,596 / 23,538 | 155 / 163 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 201,693.1 / **201,033.0** | 201,693.1 / **201,033.0** | **`2,373 / 3,626 / 668`** | **78 / 78 / 78 / 76** | **6,868 / 23,996 / 23,996 / 23,996 / 24,996** | **155 / 163** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### `Galvanic Rounds` `enemyDistance` Accuracy Sensitivity (`L90 Endgame`, Pinnacle)

| `enemyDistance` | Hit Chance | Pinnacle Sustained DPS | Delta vs Point-Blank |
|---:|---:|---:|---:|
| `0` – `60` | `100%` | **`201,033.0`** | `0.00%` |
| `80` | `87%` | `169,990.6` | `-15.44%` |
| `100` (Max Range) | `63%` | `116,535.1` | `-42.03%` |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 101 / 86`, `Dex 176 / 157`, `Int 62 / 5` (and `48 <= 62` with `0` warnings even when disabled Level 8 Q20 `Elemental Weakness` is toggled on); Spirit `155 / 163` (`8` unreserved). All item & gem requirements met cleanly across all 7 loadouts.
- **Sustain (`Life` / `Mana` / `Sorcery Ward`):** `668` Max Mana; **`58.2/s` gross/net Mana Regeneration** (`ManaRegen == ManaRegenRecovery`, `0/s` Mana degen, `0%` `ManaPercentPerSecondCost`) vs **`16.20/s` recovered continuous `Galvanic Rounds` reload cost** (`38` Mana per 27-bolt magazine across `2.038s` firing + `0.309s` reload = `2.347s` cycle) = **`+42.0/s` net passive Mana surplus (`100.0%` uptime)**. Life recovery combines **`117.7/s` gross/net Life Regeneration** (`LifeRegen == LifeRegenRecovery`, `0` `LifeCost` / `0` `LifePerSecondCost` / `0` `LifePercentPerSecondCost`), **`10.1/s` Physical Attack Life Leech** (`Voltaic Grips` `9.83%` Leech), and `Cannibalism I` (`Herald of Thunder`).
- **Node-by-Node Penetration (`54%`) & Curse Parity:** Pure-tree **`54%` Lightning Penetration** (`0%` from supports) sums exactly from `[42065]` Notable `Surging Currents` (`15%`) + `[61921]` Notable `Storm Surge` (`15%` Lightning, `8%` Cold) + 4x Normal `Lightning Penetration` travel nodes (`[30372]`, `[31345]`, `[38215]`, `[55400]` at `6%` each = `24%`). Because Pinnacle bosses have `50%` base Elemental Resistance and `54%` Penetration already floors positive resistance at `0%`, toggling disabled Level 8 Q20 `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) keeps Pinnacle DPS unchanged at **`201,033.0`** with `0` warnings (`reqInt = 48 <= 62`) and zero `penetration_floor_caveat`.
- **Exact L90 `Sorcery Ward` & Item Implicit / Rune / Enchant Audit:**
  - `Sorcery Ward` (`Tree:38601` + `Ceremonial Ablution [6935]`): `Aegis Mail` (`Death Mail`, `1,730` Arm / `1,603` EV), `Inquisitor's Visor` (`Gladiatorial Helm`, `733` Arm / `669` EV), `Voltaic Grips` (`Blacksteel Gauntlets`, `246` Arm / `224` EV), `Warded Sabatons` (`Blacksteel Sabatons`, `568` Arm / `518` EV) + `Ritual Girdle` (`+348` Arm) -> **`6,770` final Armour (`42%` PDR)** + **`5,315` final Evasion (`37%`)** = **`3,626` `sharedAegis`** (`4,104` at 3 `Wind Dancer` stacks; `sharedElementalAegis == 0`; strictly `<= 5,000`).
  - Exact L90 Implicits / Enchants / Runes: `Stormbreaker Repeater` (`Intricate Crossbow`: `13% reduced Movement Speed Penalty from using Skills while moving`; runes `Perfect Iron Rune` x2), `Aegis Mail` (`Death Mail`: runes `Perfect Iron Rune` + `Soul Core of Ticaba` [`50%` reduced Enemy Crit Damage Bonus]), `Inquisitor's Visor` (`Gladiatorial Helm`: rune `Soul Core of Tzamoto` [`+2%` Max Cold Res]), `Voltaic Grips` (`Blacksteel Gauntlets`: rune `Soul Core of Puhuarte` [`+2%` Max Fire Res]), `Warded Sabatons` (`Blacksteel Sabatons`: rune `Soul Core of Xopec` [`+2%` Max Lightning Res]), `Stormward Pendant` (`Solar Amulet`: `+13 to Spirit`; enchant `Allocates Unquenchable Iron` [`18%` Phys as Extra Lightning]), `Galvanic Biostatic Seal` (`Biostatic Ring`: `+1% to all maximum Resistances`), `Tempest Amethyst Loop` (`Amethyst Ring`: `+10% to Chaos Resistance`), `Ritual Girdle` (`Heavy Belt`: `Has 3 Charm Slot`, `25% increased Stun Threshold`), and 1 socketed rare jewel (`Stormfang Emerald` `Emerald` `[31683]`: `12%` Lightning Dmg, `18%` Crit Dmg Bonus, `4%` Attack Speed, `12%` Crossbow Dmg).
  - Static XML `<Gem>` Audit: `110` total `<Gem>` elements across all 7 loadouts, **`0` user blank `<Gem nameSpec=""/>` slots** (only PoB2's auto-generated `source="Explode"` `skillId="EnemyExplode"` from `Zealous Inquisition`).
- **Active Notables Verified Live:** Ascendancy (`Obsessive Rituals [38601]`, `Ceremonial Ablution [6935]`, `Pitiless Killer [61973]`, `Zealous Inquisition [37078]`), Anoint (`Unquenchable Iron`), and 22 Active Tree Notables (`Battle-hardened`, `Blur`, `Careful Aim`, `Catalysis`, `Eagle Eye`, `Essence of the Storm`, `General Electric`, `General's Bindings`, `Hard to Kill`, `Harness the Elements`, `Honed Instincts`, `Lightning Rod`, `Precision Salvo`, `Rapid Reload`, `Relentless`, `Remorseless`, `Saqawal's Hide`, `Saqawal's Talon`, `Specialised Shots`, `Storm Surge`, `Sturdy Metal`, `Surging Currents`).

---

## Ledger Entry JSON

```json
{
  "slug": "galvanic_shockburst_sorcery_ward_witchhunter",
  "name": "Galvanic Shards / Shockburst Sorcery Ward Witchhunter",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/mercenary/witchhunter/galvanic_shockburst_sorcery_ward_witchhunter.xml",
  "reportPath": "docs/gauntlet/builds/mercenary/witchhunter/galvanic_shockburst_sorcery_ward_witchhunter_report.md",
  "primarySkill": "Galvanic Rounds",
  "weaponSetup": "2H Crossbow (Intricate Crossbow)",
  "researchLinks": [
    "https://poe2db.tw/us/Witchhunter",
    "https://poe2db.tw/us/Sorcery_Ward",
    "https://poe2db.tw/us/Obsessive_Rituals",
    "https://poe2db.tw/us/Ceremonial_Ablution",
    "https://poe2db.tw/us/Pitiless_Killer",
    "https://poe2db.tw/us/Zealous_Inquisition",
    "https://poe2db.tw/us/Galvanic_Shards",
    "https://poe2db.tw/us/Shockburst_Rounds",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/mercenary-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+witchhunter+galvanic+shards+shockburst+rounds+sorcery+ward"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Sorcery Ward",
    "unparsed_passive: Zealous Inquisition",
    "defence_or_companion_caveat: Deflection",
    "crossbow_ammo_zero_mana_and_phantom_dps: Crossbow Ammo"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.6,
        "sustained_boss_dps": 4.5,
        "survivability_recovery": 4.8,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.0,
        "overall": 5.48
      },
      "sustainedDps": 11996.1,
      "burstDps": 11996.1,
      "life": 2657,
      "es": 0,
      "maxHits": {
        "phys": 4697,
        "fire": 15818,
        "cold": 15818,
        "lightning": 10802,
        "chaos": 4429
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 62,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.9,
        "sustained_boss_dps": 7.4,
        "survivability_recovery": 7.2,
        "budget_progression": 7.1,
        "pob2_accuracy": 7.4,
        "overall": 7.37
      },
      "sustainedDps": 150483.5,
      "burstDps": 150483.5,
      "life": 2823,
      "es": 0,
      "maxHits": {
        "phys": 6519,
        "fire": 20639,
        "cold": 20639,
        "lightning": 19928,
        "chaos": 23116
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 74,
        "chaos": 75
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 8.2,
        "sustained_boss_dps": 7.7,
        "survivability_recovery": 7.7,
        "budget_progression": 6.7,
        "pob2_accuracy": 7.4,
        "overall": 7.53
      },
      "sustainedDps": 201033.0,
      "burstDps": 201033.0,
      "life": 2373,
      "es": 0,
      "maxHits": {
        "phys": 6868,
        "fire": 23996,
        "cold": 23996,
        "lightning": 23996,
        "chaos": 24996
      },
      "resists": {
        "fire": 78,
        "cold": 78,
        "lightning": 78,
        "chaos": 76
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
