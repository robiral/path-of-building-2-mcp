# Mortar Cannon Explosive Grenade Thaumaturgy & Bolstering Implants Gemling Legionnaire (Mercenary — Gemling Legionnaire)

## Overview

- **Class / Ascendancy:** Mercenary — Gemling Legionnaire (`Essence of Virtue [11641]` -> `Advanced Thaumaturgy [14429]` -> `Implanted Gems [60287]` with `<VariantOverride effectId="32952" nodeId="60287"/>` -> **`Bolstering Implants`** `+2` Strength Skills -> `Gem Studded [30996]`, 8 pts; Start `[55536]` `Gambler`)
- **Primary Skill & Loop:** Meta-Totem Grenade Commander **`Mortar Cannon`** (Level 23 Q26; **`ActiveTotemLimit = 3`**, **`TotemDuration = 12.01s`**, **`TotemLife = 3,181`**, `54` Summon Mana) housing strictly **`5` non-meta socketed gems** (`0` `meta_socket_limit_exceeded`): **`Explosive Grenade`** (Level 20 Q20 scaled to **Level 31 Q26** via `+5` All Projectile Skills `Trarthan Cannon`, `+3` All Projectile Skills `Solar Amulet`, `+2` Strength Skills `Bolstering Implants`, `+1` Grenade Skills `Jiquani's Soul Core of Munitions`, and `+6%` Quality from 3 Gemling minor quality nodes; `AvgDmg = 84,213.1`, `0.774` casts/s, `1.292s` cooldown, **`4` projectiles per salvo**, **`9,741.5` unexposed Ignite DPS (`15,120.1` exposed via `Oil Grenade`)**, **`100.0%` Hit Chance** via `Resolute Technique`) + 4 supports (`Payload [G]`, `Concentrated Area [B]`, `Fire Attunement [R]`, `Elemental Armament II [R]`). Paired with secondary utility skills (`includeInFullDPS="false"`): **`Oil Grenade`** (Level 32 Q26: `Potent Exposure [B]`, `Magnified Area II [B]`, `Fire Mastery [B]`, `Cooldown Recovery II [G]`, `Prolonged Duration II [R]` — **`23,901.6`** Pinnacle DPS, `1.35s` CD, and `-13%` extra Fire Exposure from `Advanced Thaumaturgy` Q26), **`Flash Grenade`** (Level 31 Q26: `Adhesive Grenades II [G]`, `Short Fuse I [R]` — **`18,862.4`** Pinnacle DPS, `1.95s` CD, blind/stun utility), **`Time of Need`** (Level 22 Q26: `Vitality II [R]`, `Clarity II [B]` — grants `+26%` Global Life Regeneration Rate via `Advanced Thaumaturgy`), **`Overwhelming Presence`** (Level 22 Q26: `Precision II [G]`), tree-granted **`Virtuous Barrier`** (`Tree:11641`), supported `Crossbow Shot` (`Default Attack` + `Mobility [G]`, `0` `unsupported_default_attack`), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 10 Q20, `Heightened Curse [B]`, `Focused Curse [B]` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed).
- **Ascendancy Synergy (`Essence of Virtue` [0 ES] + `Advanced Thaumaturgy` + `Bolstering Implants` + `Gem Studded` 5R/5G/5B Tie):**
  - **`Advanced Thaumaturgy [14429]`** swaps all skills to alternate quality (`Q26` on active gems via `Q20 + 6%` from 3 Gemling quality smalls), giving **`Mortar Cannon` `+1` Totem Limit** (total **`3` active Mortar Cannons** with `Artillery Strike [58817]`), **`Explosive Grenade` `+2` Projectiles** (`4` total with `Cluster Bombs`), **`Oil Grenade` `-13%` extra Fire Exposure**, and **`Time of Need` `+26%` Global Life Regeneration Rate** (`554.8/s` Life Regen!).
  - **`Implanted Gems [60287]` (`<VariantOverride effectId="32952" nodeId="60287"/>` -> `Bolstering Implants`):** Verified live on reload from disk across `L65 Act 6`–`L90 Endgame`, adding `+2` to all Strength skill gems (`Mortar Cannon`, `Explosive Grenade`, `Oil Grenade`, `Flash Grenade`, `Time of Need`, `Overwhelming Presence`).
  - **`Essence of Virtue [11641]` (Zero-ES Clean Pattern):** Keeping **`output.EnergyShield == 0`** across all gear and passives completely avoids PoB2 `other.lua:19935`'s `Virtuous Barrier` ES bug (`0` phantom ES, **`0` `virtuous_barrier_es_bug` engineGap**!).
  - **`Gem Studded [30996]` Exact `5R / 5G / 5B` Three-Way Tie:** Balancing enabled supports across `#1`–`#5` & `#7` to exact **`5 Red / 5 Green / 5 Blue`** activates ALL THREE bonuses simultaneously (**`100%` Critical Hit Immunity**, **`30%` less Skill Cost**, **`40%` less Movement Speed Penalty while using skills** -> `msUse = 0.744x` alongside `1.283x` base MS) AND satisfies `Crystalline Resistance [32151]` (`+1%` All Max Ele Res for `>= 5` R/G/B).
- **Defensive Identity:** Pure Life + Pure Armour **`4,188` Life / `0` ES / `11,361` Armour (`54%` PDR)** bastion with **`81% / 80% / 80% / 77%`** overcapped Maximum Resistances (`+38 / +39 / +39 / +31%` overcap via dual `Biostatic Rings`, `Artillery Ruby` `+1%` Max Fire Res, `Soul Core of Tzamoto`/`Puhuarte`/`Xopec`, and `Crystalline Resistance`), **`5,117` Physical / `19,036` Fire / `18,209` Cold & Lightning / `18,209` Chaos** live Pinnacle Maximum Hits with **ZERO Armour-to-Elemental or Deflection caveats**, **`100%` Critical Hit Immunity (`Gem Studded` Red)**, **`554.8/s` gross/net Life Regeneration** (`Ornate Plate` `2%` Life Regen implicit + `Time of Need` Q26 + `Vitality II` + `Mass Rejuvenation` + `Relentless` + `Hard to Kill` + dual `9%` Regen Rate Rubies + `28.4/s` Belt Regen), **`Munitions Belt`** (`Heavy Belt`, `Has 2 Charm Slot`, `25% increased Stun Threshold`) with `Thawing` and `Staunching` Charms, and safe ranged 3-totem kiting.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/mercenary/gemling_legionnaire/mortar_cannon_thaumaturgy_implants_gemling.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, verified `<VariantOverride effectId="32952" nodeId="60287"/>` on `L65`–`L90`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal Normal Flasks & `Quality: 0` Charms, **0 PoB2 warnings**, **0 `auditInvariants`**, **0 blank gem slots**, **0 `meta_socket_limit_exceeded`**, and **0 `virtuous_barrier_es_bug`** across all 7 loadouts).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Mercenary Gemling Legionnaire `Mortar Cannon` + `Explosive Grenade` community guides (including Woolfio's Quality-stacked Mortar Cannon Gemling showcase, Lazy Exile's Cluster Grenade Mortar Cannon league starter, Path of Evening / Farham CDR Grenade Gemling guides, and Odealo's color-balanced Explosive Grenade Gemling breakdown), PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Gemling Legionnaire Ascendancy](https://poe2db.tw/us/Gemling_Legionnaire)
- [PoE2DB — Essence of Virtue](https://poe2db.tw/us/Essence_of_Virtue)
- [PoE2DB — Advanced Thaumaturgy](https://poe2db.tw/us/Advanced_Thaumaturgy)
- [PoE2DB — Implanted Gems](https://poe2db.tw/us/Implanted_Gems)
- [PoE2DB — Gem Studded](https://poe2db.tw/us/Gem_Studded)
- [PoE2DB — Mortar Cannon](https://poe2db.tw/us/Mortar_Cannon)
- [PoE2DB — Explosive Grenade](https://poe2db.tw/us/Explosive_Grenade)
- [PoE2DB — Oil Grenade](https://poe2db.tw/us/Oil_Grenade)
- [PoE2DB — Trarthan Cannon](https://poe2db.tw/us/Trarthan_Cannon)
- [Mobalytics — Gemling Legionnaire Builds Hub](https://mobalytics.gg/poe-2/builds/gemling-legionnaire)
- [Mobalytics — PoE2 Mercenary Builds Hub](https://mobalytics.gg/poe-2/mercenary-builds)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Zero-ES `Essence of Virtue` Architecture (`0` `virtuous_barrier_es_bug`):** Many community Mortar Cannon Gemlings mix EV/ES gear under `Essence of Virtue [11641]`, which triggers PoB2 `v0.26.0` `other.lua:19935`'s `Virtuous Barrier` phantom-ES bug (`virtuous_barrier_es_bug`). Committing to Pure Life + Pure Armour (`Ornate Plate`, `Imperial Greathelm`, `Massive Mitts`, `Tasalian Greaves`, `Sturdy Metal`, `ES == 0`) eliminates the ES bug completely while pushing live Pinnacle Max Hits to **`5,117` Phys / `19,036` Fire / `18,209` Cold & Lightning / `18,209` Chaos** and **`554.8/s` Life Regeneration** with zero defensive caveats.
2. **Respecting the Strict 5-Gem Meta Socket Cap & `Jiquani's Soul Core of Munitions` Limit 1:** `Mortar Cannon` is a Meta skill whose socketed gem group cannot exceed **`5` non-meta gems** (`Explosive Grenade` + `4` supports = `5`, verified **`0` `meta_socket_limit_exceeded`** across all 7 loadouts). On `Thaumaturge's Howitzer` (`Trarthan Cannon`: `30%` Grenade CDR implicit, `39%` Grenade CDR suffix, `+5` Proj, `0` `mod.extra`), socketing **1x `Jiquani's Soul Core of Munitions`** (`+1` Grenade Skills, Limit 1) + **1x `Perfect Iron Rune`** (`20%` Phys) respects the Limit-1 augment rule cleanly (`0` warnings) while lifting `Explosive Grenade` to **Level 31 Q26**.
3. **Verifying `<VariantOverride effectId="32952" nodeId="60287"/>` (`Bolstering Implants`) on Live Reload:** `Implanted Gems [60287]` defaults to a bare choice node unless persisted via `<VariantOverride effectId="32952" nodeId="60287"/>`. Applying `variants={"60287": 32952}` emits the exact XML override across `L65 Act 6`–`L90 Endgame`, reloads natively as **`Bolstering Implants` (`+2` Strength Skills)**, and boosts all six Strength gems (`Mortar Cannon`, `Explosive Grenade`, `Oil Grenade`, `Flash Grenade`, `Time of Need`, `Overwhelming Presence`) cleanly.
4. **CP9a Duration-Upkeep `combat_report` Integration & Single-Totem vs 3-Totem Honesty:** Under CP9a's Mortar Cannon duration-upkeep fix, `combat_report(enemy="pinnacle")` computes true summon-upkeep Mana (`19.0/s` upkeep for `3` totems at `54` summon Mana / `12.01s` duration vs `52.0/s` passive Mana Regen -> **`+33.0/s` net surplus, `sustainKnown = True`, `100.0%` uptime**). We report **`117,290.0`** (single-totem Uncursed Pinnacle sustained DPS) as the strict headline matching PoB2's native single-totem output, while clearly separating **`351,870.1`** Pinnacle (`364,071.7` Std Boss) across all **`3` active totems** (`ActiveTotemLimit = 3`).
5. **`Resolute Technique` + `63%` Pure-Tree Fire Penetration:** `Resolute Technique` guarantees **`100.0%` Hit Chance** on all grenade explosions without Dex/Accuracy gear suffixes, while `Exposed to the Inferno [10423]` (`18%`) + `Allocates Cremation [19715]` (`18%`) + `Forces of Nature [3985]` (`15%`) + 2x `Fire Penetration` travel nodes (`[28101]`, `[43867]`, `12%`) deliver **`63%` Fire Penetration** (`>=` Pinnacle's `50%` Fire Resistance), purging `Rage on Ignite` (`0` `unparsed_passive`) and flooring positive Pinnacle Fire Resistance for Hits (`107,548.6` Hit + `9,741.5` Ignite = **`117,290.0`/totem** unexposed/uncursed), while `-Fire Res` still scales Ignite DoT — `Oil Grenade` Exposure raises Ignite to `15,120.1` (`122,668.7` raw `FullDPS`), `Elemental Weakness` alone raises Ignite to `16,365.7` (`123,914.2`), and `Oil Grenade + Elemental Weakness` pushes Fire Resistance negative for `118,703.4` Hit + `21,796.5` Ignite = **`140,500.0`/totem**.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All four allocated Gemling Legionnaire ascendancy notables (`Essence of Virtue`, `Advanced Thaumaturgy`, `Bolstering Implants`, `Gem Studded`), `Resolute Technique`, and all 23 active passive-tree notables parse cleanly (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `virtuous_barrier_es_bug`, `0` `penetration_floor_caveat`, `0` `defence_or_companion_caveat`), leaving **2 `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `SupportMortarCannonPlayer` | Six internal Meta-totem wiring stats (`skill_disabled_unless_cloned`, `muzzle_flash_animation_index`, `meta_totem_support_mana_cost_+%_final`, `skill_used_by_totem`, `ignore_muzzle_flash_animation_name_override`, `skill_base_cooldown_is_added_to_mortar_cannon`) are unmapped in PoB2 `v0.26.0`. Core `Explosive Grenade` damage, `1.292s` cooldown, `4` projectiles, `ActiveTotemLimit = 3`, `TotemDuration = 12.01s`, and CP9a's duration-upkeep sustain (`sustainKnown = True`) all compute cleanly. |
| `unmapped_skill_stat` | `Virtuous Barrier` | Tree-granted `Virtuous Barrier` (`Tree:11641`) has unmapped buff cadence stat `base_active_skill_buff_stack_gain_frequency_ms`. Because `output.EnergyShield == 0`, `virtuous_barrier_es_bug` does NOT fire (`0` phantom ES). |

*(Transparent Multi-Totem & Secondary-Skill Disclosure: PoB2 computes `combat_report(enemy="pinnacle")` for **1 active Mortar Cannon** [`117,290.0` Uncursed Pinnacle / `121,357.2` Std Boss], whereas `ActiveTotemLimit = 3` (`Mortar Cannon` Q26 `+1` via `Advanced Thaumaturgy` + `Artillery Strike [58817]` `+1`) gives **`351,870.1` Pinnacle / `364,071.7` Std Boss** combined 3-totem potential. Secondary `Oil Grenade` [`23,901.6` Pinnacle DPS] and `Flash Grenade` [`18,862.4` Pinnacle DPS] have `includeInFullDPS="false"` and are excluded from headline DPS.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, 3-totem aggregate potential, and secondary `Oil`/`Flash Grenade` DPS separated cleanly). Zero fake config toggles, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Mortar Cannon` / 1 Totem)** *(Std Boss)* | `3,273.0` *(3,473.1)* | `68,510.0` *(70,981.9)* | **`117,290.0`** *(121,357.2)* | **+3,483.6%** |
| **Pinnacle Burst DPS (1 Totem)** *(3-Totem Potential)* | `3,273.0` *(—)* | `68,510.0` *(205,530.0)* | **`117,290.0`** *(351,870.1 Pin / 364,071.7 Boss; Oil Exp: 122,668.7; Cursed EW: 123,914.2; Exp+Cursed: 140,500.0)* | **+3,483.6%** |
| **Secondary Skills (`includeInFullDPS=false`)** | Unlinked starter | Linked Oil + Flash | **`Oil Grenade` `23,901.6` Pin DPS** (`-13%` extra Exp); **`Flash Grenade` `18,862.4` Pin DPS** | Full utility arsenal |
| **Sustained Uptime (CP9a Duration Upkeep)** | `100.0%` (`sustainKnown=True`) | `100.0%` (`sustainKnown=True`) | **`100.0%`** (`52.0/s` regen vs `19.0/s` upkeep, **`+33.0/s` net**, `76` cost / `54` summon) | Verified 100% sustain |
| **Totems / Duration / AvgDmg / CD / Proj / Ignite** | Starter setup | `3` totems / `Trarthan` | **`3` totems (`12.01s`, `3,181` Life) / `84,213.1` Avg / `1.292s` CD / `4` Proj / `9,741.5` Unexp Ignite (`15,120.1` Exp)** | Full Thaumaturgy Q26 |
| **Life / Energy Shield / Mana** | `3,317 / 0 / 781` | `4,003 / 0 / 687` | **`4,188 / 0 / 764`** (**`554.8/s` Life Regen** + `Time of Need` Q26) | **+871 Life, `0` ES** |
| **Armour (PDR) / Crit Imm / MS (`msUse`)** | `4,010 (29%)` / `0%` / `1.20x` | `6,681 (41%)` / `100%` / `1.26x` | **`11,361 (54% PDR)` / `100%` Crit Imm / `1.283x` (`0.744x` firing)** | **+183% Arm + 100% Crit Imm** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,678 / 11,846 / 4,672 / 4,199 / 3,317` | `4,586 / 15,396 / 14,826 / 14,826 / 16,012` | **`5,117 / 19,036 / 18,209 / 18,209 / 18,209`** | **+39% Phys / +61–449% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 32 / 24 / 0%` | `77 / 76 / 76 / 75%` | **`81 / 80 / 80 / 77%`** (`+38/+39/+39/+31%` OC) | **+6/+48/+56/+77%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 100 (40)` | `140 / 162 (22)` | **`140 / 163 (23)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `1` / `2` | `0` / `0` / `2` | **`0` / `0` / `2`** (`0` `virtuous_barrier_es_bug`) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Cannon |

### What Changed Between Iterations

- **V1 -> V2:** Equipped clean **`Trarthan Cannon`** (`30%` Grenade CDR implicit, `0` `mod.extra`) + `1x Jiquani's Soul Core of Munitions` (Limit 1); activated `<VariantOverride effectId="32952" nodeId="60287"/>` (`Bolstering Implants` `+2` Str Skills) and **`Advanced Thaumaturgy [14429]`** (Q26 `+1` Totem Limit on `Mortar Cannon`, `+2` Projectiles on `Explosive Grenade`, `-13%` extra Exposure on `Oil Grenade`, `+26%` Global Life Regen Rate on `Time of Need`); balanced enabled supports to exact **`5R / 5G / 5B`** (`Gem Studded [30996]` 3-way tie + `Crystalline Resistance [32151]`); supported `Crossbow Shot` (`Mobility`) cleanly (`0` `unsupported_default_attack`); routed `Artillery Strike`, `Cluster Bombs`, `Grenadier`, `Volatile Grenades`, `Repeating Explosives`, `Resolute Technique`, `Exposed to the Inferno`, `Forces of Nature`, and `Allocates Cremation` — jumping single-totem Pinnacle sustained DPS `20.9x` (`3,273.0` -> `68,510.0`; `205.5k` across 3 totems) with capped `77/76/76/75%` resists and `0` ES (`0` `virtuous_barrier_es_bug`).
- **V2 -> V3:** Purged unparsed `Rage on Ignite` (`0` `unparsed_passive`); upgraded all slots to native `Crafted: true` ilvl 82 endgame rares: `Thaumaturge's Howitzer` (`Trarthan Cannon`: `178%` Phys, `49–83` flat Phys, `137%` WED, `19%` AS, `+5` Proj, `39%` Grenade CDR, `Jiquani's Soul Core of Munitions` + `Perfect Iron Rune`), `Siegelord Plate` (`Ornate Plate`: `2,207` Armour, `2%` Life Regen implicit, `Perfect Iron Rune` + `Soul Core of Jiquani`), `Bombardier Greathelm` (`1,414` Arm, `Soul Core of Tzamoto`), `Ordnance Mitts` (`Soul Core of Puhuarte`), `Artillery Greaves` (`35%` MS, `Soul Core of Xopec`), `Bolstering Pendant` (`Solar Amulet`: `+50` Spirit, `+3` Proj, `Allocates Cremation`), dual `Biostatic Rings`, `Munitions Belt` (`Heavy Belt`, `28.4/s` Life Regen, `2` Charm Slots), and 2 4-mod Ruby jewels (`Ordnance Ruby` `[11753]` + `Artillery Ruby` `[42961]` `+1%` Max Fire Res) — reaching **`117,290.0`** single-totem / **`351,870.1`** 3-totem Uncursed Pinnacle sustained DPS, **`81/80/80/77%`** Max Res, **`4,188` Life / `0` ES / `11,361` Armour (`54%` PDR)**, **`554.8/s` Life Regen**, and **`5,117` Phys / `19,036` Fire / `18,209` Cold & Light / `18,209` Chaos** Max Hits with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.2 | 7.3 | **7.5** | Smooth 0-warning, 0-invariant monotone curve (`Makeshift` + `Explosive Grenade` -> `L25 Varnished` -> `L45 Bombard + Mortar Cannon + Advanced Thaumaturgy` -> `L65 Trarthan Cannon + Bolstering Implants` + capped `75/75/75/75%` resists) with `100.0%` Mana sustain across every single stage from `L25` onward; docked slightly for Act 2 `39/51/0%` Cold/Light/Chaos resists before `L45`. |
| `map_clear_qol` | 5.0 | 6.9 | **7.1** | Three ranged `Mortar Cannons` (`17%` Totem Placement Speed on `Ordnance Ruby`) auto-firing 4-grenade `Payload` AoE salvos while kiting at `1.283x` MS (`0.744x` firing via `Gem Studded` Green) with `Oil`/`Flash Grenade` utility; anchored conservatively at `7.1` to reflect totem-placement + grenade-detonation delay compared to instant screen-clear ranged attacks. |
| `sustained_boss_dps` | 3.8 | 7.2 | **7.6** | **`117,290.0`** honest Uncursed Pinnacle single-totem sustained DPS (`121,357.2` Std Boss; **`351,870.1`** Pinnacle / `364,071.7` Boss across **`3` active totems**) at verified `100.0%` passive Mana sustain (`52.0/s` vs `19.0/s`, `+33.0/s` net, `12.01s` Totem Duration), backed by `23,901.6` `Oil Grenade` & `18,862.4` `Flash Grenade` utility DPS (`includeInFullDPS="false"`); squarely in the middle-upper `40k–200k` (`7.0–7.9`) Pinnacle band. |
| `survivability_recovery` | 4.0 | 7.2 | **7.8** | `4,188` Life / **`0` ES** / **`11,361` Pure Armour (`54%` PDR)** delivering **`5,117` Phys / `19,036` Fire / `18,209` Cold & Light / `18,209` Chaos** Pinnacle Max Hits with **zero defensive caveats** (`0` `virtuous_barrier_es_bug`), overcapped **`81/80/80/77%`** Max Res (`+38/+39/+39/+31%`), **`100%` Crit Immunity (`Gem Studded` Red)**, **`554.8/s` Life Regeneration + `Time of Need` Q26**, `2/2` Charms, and safe 3-totem kiting; squarely in the `7.5–7.9` (`5,000+` Phys / `18k+` Ele) band. |
| `budget_progression` | 6.8 | 7.1 | **6.7** | Single weapon set (`Trarthan Cannon`), zero chase uniques or Lineage supports, and a strong `68.5k`/totem V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`+5` Proj / `39%` CDR Cannon, `+3` Proj `Solar Amulet`, dual `Biostatic Rings`, 5 Soul Cores including `Jiquani's Soul Core of Munitions`, 2 `Perfect Iron Runes`, and two 4-mod Rubies, `~35–50 Div`). |
| `pob2_accuracy` | 6.6 | 7.8 | **7.9** | `0` warnings, `0` `auditInvariants`, `0` blank gem slots, `0` `meta_socket_limit_exceeded`, and **`0` `virtuous_barrier_es_bug`** across all 7 loadouts; verified `<VariantOverride effectId="32952" nodeId="60287"/>` (`Bolstering Implants`) reload and CP9a duration-upkeep `combat_report` (`sustainKnown=True`); 4/4 ascendancy notables, `Resolute Technique`, and 23/23 tree notables parsed cleanly; docked `-1.1` from `9.0` for `2` active `engineGaps` (`SupportMortarCannonPlayer`, `Virtuous Barrier`) plus PoB2 single-totem vs 3-totem reporting. |
| **`overall` (mean)** | **5.23** | **7.25** | **7.43** | **Zero-ES, 554.8/s-regen, 3-totem Mortar Cannon & Bolstering Implants Gemling.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, 0 blank gem slots, 0 `meta_socket_limit_exceeded`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Arm (PDR) | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 3.4 / 0.3 | 3.6 / 0.3 | `50 / 0 / 48` | `0 (0%)` | 0 / 0 / 0 / 0 | 50 / 50 / 50 / 50 / 50 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 290.8 / 79.8 | 290.8 / 79.8 | `1,016 / 0 / 310` | `974 (86%)` | 75 / 39 / 51 / 0 | 1,105 / 4,064 / 1,666 / 2,073 / 1,016 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 3,015.0 / 1,795.6 | 3,015.0 / 1,795.6 | `2,022 / 0 / 460` | `2,823 (88%)` | 75 / 75 / 75 / 20 | 2,273 / 8,088 / 8,088 / 8,088 / 2,528 | 100 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 41,337.5 / 38,583.6 | 41,337.5 / 38,583.6 | `3,273 / 0 / 602` | `7,061 (71%)` | 75 / 75 / 75 / 75 | 3,870 / 13,092 / 13,092 / 13,092 / 13,092 | 140 / 162 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 59,883.4 / 57,552.1 | 59,883.4 / 57,552.1 | `3,829 / 0 / 681` | `7,394 (65%)` | 77 / 77 / 77 / 77 | 4,463 / 16,648 / 16,648 / 16,648 / 16,648 | 140 / 162 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 66,272.9 / 63,834.5 | 66,272.9 / 63,834.5 | `3,985 / 0 / 715` | `7,892 (63%)` | 80 / 80 / 80 / 77 | 4,659 / 19,925 / 19,925 / 19,925 / 17,326 | 140 / 162 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 121,357.2 / **117,290.0** | 121,357.2 / **117,290.0** | **`4,188 / 0 / 764`** | **`11,361 (54%)`** | **81 / 80 / 80 / 77** | **5,117 / 19,036 / 18,209 / 18,209 / 18,209** | **140 / 163** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes, Spirit & `Gem Studded` 3-Way Tie:** `Str 286 / 150`, `Dex 130 / 82`, `Int 108 / 46`; Spirit `140 / 163` (`23` unreserved). Enabled support gems count exact **`5R / 5G / 5B`** (`critImm = 100`, `costMore = 0.70`, `msPenMore = 0.60`, `MS = 1.283x`, `msUse = 0.744x`).
- **Totems, `VariantOverride` & Meta Socket Compliance:** `Mortar Cannon` L23 Q26 -> **`ActiveTotemLimit = 3`**, **`TotemDuration = 12.01s`**, **`TotemLife = 3,181`**, `SummonMana = 54`. Main Meta socket group holds strictly **`5` non-meta gems** (`Explosive Grenade` + `Payload`, `Concentrated Area`, `Fire Attunement`, `Elemental Armament II` -> `0` `meta_socket_limit_exceeded`). XML emits `<VariantOverride effectId="32952" nodeId="60287"/>` on `L65 Act 6`, `L75 Early Maps`, `L80 Mid Maps`, and `L90 Endgame` and reloads live as **`Bolstering Implants`**.
- **Sustain (`Life` / `Mana`):** `764` Max Mana; **`52.0/s` passive Mana Regeneration** vs **`19.0/s` CP9a Mortar Cannon duration-upkeep cost** (`76` skill cost / `54` summon Mana across `12.01s` duration) = **`+33.0/s` net surplus (`sustainKnown = True`, `100.0%` unconditional uptime, zero flasks)**. **`554.8/s` gross/net Life Regeneration** (`LifeRegen == LifeRegenRecovery`, `0/s` Life degen, **`ES == 0`** -> `0` `virtuous_barrier_es_bug`) + `Time of Need` Q26.
- **Node-by-Node Fire Penetration (`63%`) & 4-State Exposure / Curse Breakdown:** Verified directly from `skillModList`: `[10423]` Notable `Exposed to the Inferno` (`18%` Fire Pen) + `[19715]` Anoint `Cremation` (`18%` Fire Pen) + `[3985]` Notable `Forces of Nature` (`15%` Ele Pen) + `[28101]` & `[43867]` 2x Normal `Fire Penetration` travel nodes (`6%` each = `12%`) = **`63%` Fire Penetration** (`>=` Pinnacle's `50%` base Fire Resistance, `0` `penetration_floor_caveat`). Because Penetration applies only to Hits while `-Fire Resistance` scales Ignite DoT (and pushes Hit resistance negative once combined below `0%`), the 4 live `L90 Endgame` Pinnacle states (`0` warnings each) separate cleanly: **Uncursed & Unexposed** (`Oil=OFF, EW=OFF`, headline `combat_report`) = `107,548.6` Hit + `9,741.5` Ignite = **`117,290.0`/totem**; **Oil Exposed** (`Oil=ON, EW=OFF`, default XML raw `FullDPS`) = `107,548.6` Hit + `15,120.1` Ignite = **`122,668.7`/totem**; **Cursed Unexposed** (`Oil=OFF, EW=ON`) = `107,548.6` Hit + `16,365.7` Ignite = **`123,914.2`/totem** (`+6,624.2`); and **Exposed + Cursed** (`Oil=ON, EW=ON`) = `118,703.4` Hit + `21,796.5` Ignite = **`140,500.0`/totem**.
- **Exact L90 Gear Implicits / Enchants / Runes / Jewels:**
  - `Thaumaturge's Howitzer` (`Trarthan Cannon`, ilvl 82, Q20): implicits `30% increased Cooldown Recovery Rate for Grenade Skills`, `Cannot load or fire Ammunition`; runes `Jiquani's Soul Core of Munitions` (`+1` Grenade Skills, Limit 1) + `Perfect Iron Rune`; `178%` Phys, `49–83` flat Phys, `137%` WED, `19%` AS, `+5` Proj, `39%` Grenade CDR.
  - `Siegelord Plate` (`Ornate Plate`, ilvl 82, Q20, `2,207` Armour): implicit `Regenerate 2% of maximum Life per second`; runes `Perfect Iron Rune` + `Soul Core of Jiquani`.
  - `Bombardier Greathelm` (`Imperial Greathelm`, ilvl 82, Q20, `1,414` Armour): rune `Soul Core of Tzamoto` (`+2%` Max Cold Res).
  - `Ordnance Mitts` (`Massive Mitts`, ilvl 82, Q20, `224` Armour): rune `Soul Core of Puhuarte` (`+2%` Max Fire Res).
  - `Artillery Greaves` (`Tasalian Greaves`, ilvl 82, Q20, `669` Armour, `35%` MS): rune `Soul Core of Xopec` (`+2%` Max Lightning Res).
  - `Bolstering Pendant` (`Solar Amulet`, ilvl 82): implicit `+13 to Spirit`, enchant `Allocates Cremation` (`+50` Spirit, `+3` Proj, `+24` All Attrs).
  - `Pyrebrand Signet` & `Salvo Band` (`Biostatic Ring` x2, ilvl 82): implicit `+1% to all maximum Resistances` each (`+40%` Fire Damage, `29–44` flat Fire, `+137` Life each).
  - `Munitions Belt` (`Heavy Belt`, ilvl 82): implicits `Has 2 Charm Slot`, `25% increased Stun Threshold` (`28.4/s` Life Regen; `Thawing Charm` + `Staunching Charm`).
  - Socketed Rare Jewels (2): `[11753]` `Ordnance Ruby` (`12%` Fire Dmg, `9%` Life Regen Rate, `16%` Totem Dmg, `17%` Totem Placement Speed), `[42961]` `Artillery Ruby` (`+1%` Max Fire Res, `9%` Life Regen Rate, `16%` Totem Dmg, `12%` Attack Dmg).
- **Active Passives Verified Live:** Ascendancy (4, 8 pts): `Essence of Virtue [11641]`, `Advanced Thaumaturgy [14429]`, `Implanted Gems [60287]` (`VariantOverride 32952` -> `Bolstering Implants`), `Gem Studded [30996]`. Keystones (1): `Resolute Technique`. Anoint: `Cremation [19715]`. Active Tree Notables (23): `Artillery Strike`, `Authority`, `Battle-hardened`, `Blazing Arms`, `Burning Strikes`, `Cluster Bombs`, `Cruel Methods`, `Crystalline Resistance`, `Devastation`, `Exposed to the Inferno`, `Forces of Nature`, `Grenadier`, `Hard to Kill`, `Kept at Bay`, `Mass Rejuvenation`, `Multitasking`, `Relentless`, `Remorseless`, `Repeating Explosives`, `Sturdy Metal`, `Unleash Fire`, `Volatile Catalyst`, `Volatile Grenades`.

---

## Ledger Entry JSON

```json
{
  "slug": "mortar_cannon_thaumaturgy_implants_gemling",
  "name": "Mortar Cannon Explosive Grenade Thaumaturgy & Bolstering Implants Gemling Legionnaire",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/mercenary/gemling_legionnaire/mortar_cannon_thaumaturgy_implants_gemling.xml",
  "reportPath": "docs/gauntlet/builds/mercenary/gemling_legionnaire/mortar_cannon_thaumaturgy_implants_gemling_report.md",
  "primarySkill": "Mortar Cannon (Explosive Grenade)",
  "weaponSetup": "2H Crossbow (Trarthan Cannon)",
  "researchLinks": [
    "https://poe2db.tw/us/Gemling_Legionnaire",
    "https://poe2db.tw/us/Essence_of_Virtue",
    "https://poe2db.tw/us/Advanced_Thaumaturgy",
    "https://poe2db.tw/us/Implanted_Gems",
    "https://poe2db.tw/us/Gem_Studded",
    "https://poe2db.tw/us/Mortar_Cannon",
    "https://poe2db.tw/us/Explosive_Grenade",
    "https://poe2db.tw/us/Oil_Grenade",
    "https://poe2db.tw/us/Trarthan_Cannon",
    "https://mobalytics.gg/poe-2/builds/gemling-legionnaire",
    "https://mobalytics.gg/poe-2/mercenary-builds",
    "https://maxroll.gg/poe2/build-guides",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: SupportMortarCannonPlayer",
    "unmapped_skill_stat: Virtuous Barrier"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.2,
        "map_clear_qol": 5.0,
        "sustained_boss_dps": 3.8,
        "survivability_recovery": 4.0,
        "budget_progression": 6.8,
        "pob2_accuracy": 6.6,
        "overall": 5.23
      },
      "sustainedDps": 3273.0,
      "burstDps": 3273.0,
      "life": 3317,
      "es": 0,
      "maxHits": {
        "phys": 3678,
        "fire": 11846,
        "cold": 4672,
        "lightning": 4199,
        "chaos": 3317
      },
      "resists": {
        "fire": 75,
        "cold": 32,
        "lightning": 24,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 6.9,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.2,
        "budget_progression": 7.1,
        "pob2_accuracy": 7.8,
        "overall": 7.25
      },
      "sustainedDps": 68510.0,
      "burstDps": 68510.0,
      "life": 4003,
      "es": 0,
      "maxHits": {
        "phys": 4586,
        "fire": 15396,
        "cold": 14826,
        "lightning": 14826,
        "chaos": 16012
      },
      "resists": {
        "fire": 77,
        "cold": 76,
        "lightning": 76,
        "chaos": 75
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 7.1,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.8,
        "budget_progression": 6.7,
        "pob2_accuracy": 7.9,
        "overall": 7.43
      },
      "sustainedDps": 117290.0,
      "burstDps": 117290.0,
      "life": 4188,
      "es": 0,
      "maxHits": {
        "phys": 5117,
        "fire": 19036,
        "cold": 18209,
        "lightning": 18209,
        "chaos": 18209
      },
      "resists": {
        "fire": 81,
        "cold": 80,
        "lightning": 80,
        "chaos": 77
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
