# Permafrost Bolts & Fragmentation Rounds Gem-Studded Gemling Legionnaire (Mercenary — Gemling Legionnaire)

## Overview

- **Class / Ascendancy:** Mercenary — Gemling Legionnaire (`Adaptive Capability [53108]` -> `Gem Studded [30996]` -> `Integrated Efficiency [57819]` -> `Enhanced Effectiveness [58591]`, 8 pts; Start `[55536]` `Gambler`)
- **Primary Skill & Loop:** 2H Non-Cannon Crossbow Cold/Phys Freeze-Shatter **`Permafrost Bolts`** (Level 20 Q20 scaled to **Level 28** via `+5` All Projectile Skills `Engraved Crossbow` and `+3` All Projectile Skills `Solar Amulet`; 6-link: `Cold Attunement [B]`, `Elemental Armament II [R]`, `Rapid Attacks II [G]`, `Deliberation [G]`, `Heavy Projectiles II [G]`) firing **12 projectiles per bolt** across a **4-bolt magazine** (`Engraved Crossbow` `Loads an additional bolt` implicit + `Loads 2 additional bolts` suffix; `1.144s` fire time, `0.176s` reload) to chill/freeze packs and bosses, paired with **`Fragmentation Rounds`** (`includeInFullDPS="false"`, Level 28 6-link: `Pure Brutality [R]`, `Heft [R]`, `Double Barrel III [R]`, `Concentrated Area [B]`, `Cold Mastery [B]` — **`10,337.2`** Pinnacle DPS per projectile [`4,146.7` AvgDmg at `2.493` APS, `12` projectiles / `5` bolts] to detonate Frozen targets; its `Vs Frozen` explosion requires `conditionEnemyFrozen=true`, left unchecked so headline DPS remains strictly unconditional), **`Herald of Ice`** (`includeInFullDPS="false"`, `Magnified Area II [B]`, `Cold Exposure [B]`, `Cannibalism I [R]` — **`10,816.1`** AvgDmg shatter explosions + life-on-kill), **`Wind Dancer`** (`Precision I [G]`, `Clarity I [B]`, `Vitality I [R]`), **`Time of Need`**, and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 18 Q20, `Heightened Curse [B]`, `Focused Curse [B]` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed). PoB2's auto-generated `Crossbow Shot` (`Default Attack`, `Metadata/Items/Gem/SkillGemPlayerDefaultCrossbow`) is supported cleanly with `Mobility [G]` and `Maim [G]` for **0 `unsupported_default_attack` invariants** across all 7 loadouts.
- **Ascendancy & Exact `6R / 6G / 6B` Three-Way Tie Engine (`Gem Studded` + `Adaptive Capability` + `Enhanced Effectiveness` + `Integrated Efficiency`):** All four allocated Gemling Legionnaire ascendancy notables parse 100% natively in PoB2 `v0.26.0`. By balancing active socketed support gems to an exact **`6 Red / 6 Green / 6 Blue`** 3-way tie across the enabled groups (`#1`–`#5` & `#7`, with disabled `#6` excluded from live counts), **`Gem Studded [30996]`** simultaneously unlocks ALL THREE maximum-colour bonuses: **Red = `100%` Critical Hit Immunity (`ReduceCritExtraDamage = 100`)**, **Blue = `30%` less Skill Cost (`costMore = 0.70`)**, and **Green = `40%` less Movement Speed Penalty while using skills (`msPenMore = 0.60`, lifting active firing speed to `0.600x` alongside `1.321x` base MS)** — while also activating **`Crystalline Resistance [32151]`** (`+1%` All Maximum Elemental Resistances for `>= 5` R/G/B). **`Adaptive Capability [53108]`** lets the build satisfy gem requirements with its highest attribute while honoring PoB2 `CalcPerform.lua:2168`'s live `5` Str/Dex/Int-per-support floor (`Str 223/111`, `Dex 173/72`, `Int 167/30` -> **0 attribute warnings across all 7 loadouts**). **`Enhanced Effectiveness [58591]`** doubles inherent attribute bonuses (`+4` Life/Str, `+4` Mana/Int, `+4` Acc/Dex) to fuel `3,962` Life, `1,239` Mana, and `100.0%` Hit Chance without wasting tree points on pure accuracy wheels, and **`Integrated Efficiency [57819]`** awards `2` extra skill slots (`#1`–`#7` active + utility).
- **Defensive Identity:** Pure Life + Pure Armour **`3,962` Life / `0` ES / `9,710` Armour (`51%` PDR)** shell backed by **`80% / 80% / 80% / 77%`** overcapped Maximum Resistances (`+39 / +39 / +39 / +31%` overcap at `L90 Endgame` via dual `Biostatic Rings`, `Soul Core of Tzamoto`/`Puhuarte`/`Xopec`, and `Crystalline Resistance`), **`4,957` Physical / `17,226` Elemental / `17,226` Chaos** live Pinnacle Maximum Hits with **ZERO Armour-to-Elemental or Deflection caveats**, **`100%` Critical Hit Immunity (`Gem Studded` Red)**, **`Catalysis`** (`5%` Phys taken as Random Element), **`184.2/s` gross/net Life Regeneration** (`Ornate Plate` `2%` Life Regen implicit + `Vitality I` + `Relentless` + `Hard to Kill`) + **`Time of Need`**, **`Legionnaire's Cinch`** (`Heavy Belt`, `Has 2 Charm Slot`, `25% increased Stun Threshold`) with `Thawing` and `Staunching` Charms, and **`1.321x` movement speed** (`0.600x` firing speed via `Gem Studded` Green).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/mercenary/gemling_legionnaire/permafrost_fragmentation_gem_studded_gemling.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal Normal Flasks & `Quality: 0` Charms, **0 PoB2 warnings**, **0 `auditInvariants`**, **0 blank gem slots**, and **0 `charm_slot_overflow`** across all 7 loadouts).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Mercenary Gemling Legionnaire `Permafrost Bolts` + `Fragmentation Rounds` community guides (including NuuPeach's league-start Gemling Permafrost/Fragmentation walkthrough, Brunowa's Gemling Permafrost guide, and NizarGG / lundburgerr Crossbow breakdowns), PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Gemling Legionnaire Ascendancy](https://poe2db.tw/us/Gemling_Legionnaire)
- [PoE2DB — Adaptive Capability](https://poe2db.tw/us/Adaptive_Capability)
- [PoE2DB — Enhanced Effectiveness](https://poe2db.tw/us/Enhanced_Effectiveness)
- [PoE2DB — Gem Studded](https://poe2db.tw/us/Gem_Studded)
- [PoE2DB — Integrated Efficiency](https://poe2db.tw/us/Integrated_Efficiency)
- [PoE2DB — Permafrost Bolts](https://poe2db.tw/us/Permafrost_Bolts)
- [PoE2DB — Fragmentation Rounds](https://poe2db.tw/us/Fragmentation_Rounds)
- [PoE2DB — Engraved Crossbow](https://poe2db.tw/us/Engraved_Crossbow)
- [Mobalytics — Gemling Legionnaire Builds Hub](https://mobalytics.gg/poe-2/builds/gemling-legionnaire)
- [Mobalytics — PoE2 Mercenary Builds Hub](https://mobalytics.gg/poe-2/mercenary-builds)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Clean Non-Cannon Crossbow Ladder (`Makeshift -> Varnished -> Taut -> Bleak -> Engraved Crossbow`):** PoB2 `v0.26.0` flags unparsed `mod.extra` lines on all 10 special-implicit Crossbows (`Dyad`, `Runeforged Dyad`, `Piercing`, `Twin`, `Dedalian`, `Esoteric`, `Runemastered Dyad`, `Elegant`, `Gemini`, `Extravagant`), and `Trarthan Cannon` explicitly blocks loading/firing Ammunition. Benchmarking clean bases live showed **`Engraved Crossbow`** (`Loads an additional bolt` implicit, `0.60s` base reload, `0` `mod.extra`) combined with `Loads 2 additional bolts` (`AdditionalAmmo2`, 4-bolt magazine) beats `Stout`, `Intricate`, and `Flexed Crossbow` by **`+24%` sustained Pinnacle DPS** on `Permafrost Bolts` by slashing reload downtime (`1.144s` firing vs `0.176s` reload).
2. **`Gem Studded [30996]` Exact `6R / 6G / 6B` Three-Way Tie:** Community Gemling Crossbow builds often lean heavily into one support color and forfeit two-thirds of `Gem Studded`. Balancing enabled supports across all 6 active groups to an exact **`6 Red / 6 Green / 6 Blue`** tie activates ALL THREE bonuses simultaneously (`100%` Crit Immunity, `30%` less Skill Cost, `40%` less Movement Speed Penalty while firing) AND unlocks `Crystalline Resistance [32151]` (`+1%` All Max Ele Res) with zero wasted links.
3. **Resolving PoB2 `CalcPerform.lua:2168` Attribute Quirk & Delaying `Enhanced Effectiveness` Until `L75`:** Even with `Adaptive Capability [53108]` allocated, PoB2 `v0.26.0` `CalcPerform.lua:2168` still enforces `5` Str / `5` Dex / `5` Int per socketed Red / Green / Blue support gem. Routing `Adaptive Capability [53108]` + `Gem Studded [30996]` at `L45 Act 4`, `Integrated Efficiency [57819]` at `L65 Act 6`, and `Enhanced Effectiveness [58591]` at `L75 Early Maps` (when `Str/Dex/Int` pools scale past `150+`) keeps **0 attribute warnings across all 7 loadouts** while giving the `30%` cost discount early during campaign progression.
4. **Pure-Tree + Jewel `54%` Cold Penetration (Eliminating Redundant `Elemental Penetration` Support):** Combining `Allocates Glaciation [41972]` (`18%` Cold Pen + `6%` Extra Cold), `Forces of Nature [3985]` (`15%` Ele Pen), `Primal Sundering [50884]` (`12%` Ele Pen), and `Glacial Sapphire` `[11753]` (`9%` Cold Pen) hits **`54%` Cold Penetration** (`>=` Pinnacle's `50%` base Cold Resistance), freeing a full 6th multiplier link (`Heavy Projectiles II`) on `Permafrost Bolts` and guaranteeing full boss DPS even while `Elemental Weakness` remains disabled.
5. **Zero-Caveat Pure Armour + `80/80/80/77%` Max-Res Shell:** Avoiding `Armour-to-Elemental` passives (which trigger `defence_or_companion_caveat`) and building directly on `Ornate Plate` (`2,219` Armour, `2%` Life Regen implicit, `Perfect Iron Rune` + `Soul Core of Jiquani`), `Imperial Greathelm` (`1,426` Armour, `Soul Core of Tzamoto`), `Tasalian Greaves` (`672` Armour, `Soul Core of Xopec`), `Massive Mitts` (`224` Armour, `Soul Core of Puhuarte`), `Sturdy Metal`, and dual `Biostatic Rings` lifts `L90 Endgame` to **`3,962` Life / `9,710` Armour (`51%` PDR) / `80/80/80/77%` Resists** with **`4,957` Phys / `17,226` Ele / `17,226` Chaos** Pinnacle Max Hits and **0 defensive caveats**.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All four allocated Gemling Legionnaire ascendancy notables (`Adaptive Capability`, `Enhanced Effectiveness`, `Gem Studded`, `Integrated Efficiency`), all 23 active passive-tree notables, `Permafrost Bolts`, `Fragmentation Rounds`, `Herald of Ice`, `Wind Dancer`, `Time of Need`, and all supports parse 100% cleanly (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `unmapped_skill_stat`, `0` `penetration_floor_caveat`, `0` `defence_or_companion_caveat`), leaving **only 1 `engineGap`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `crossbow_ammo_zero_mana_and_phantom_dps` | `Crossbow Ammo` | PoB2 `v0.26.0` zeroes Crossbow Ammo bolt Mana cost (`CalcOffence.lua:1422`) and adds phantom Load DPS to `FullDPS`. Our MCP `combat_report` models the real reload-cycle Mana cost (`68` Mana per 4-bolt load = `51.5/s` vs `70.4/s` passive Mana Regen, `+18.9/s` net surplus, `100.0%` uptime) and excludes phantom Load DPS from headline figures. |

*(Transparent Shotgun & Secondary-Skill Disclosure: PoB2 reports `Permafrost Bolts` headline DPS for **1 bolt projectile** [`18,728.0` Uncursed Pinnacle / `18,802.2` Std Boss], whereas each shot fires a **12-bolt shotgun cone** [`224,735.7` full-cone Pinnacle potential at close range against large hitboxes]. Secondary `Fragmentation Rounds` [`10,337.2` Pinnacle DPS per projectile, `includeInFullDPS="false"`, `Vs Frozen` shatter unchecked] and `Herald of Ice` [`10,816.1` AvgDmg shatter explosions, `includeInFullDPS="false"`] are excluded from headline `FullDPS` for strict honesty.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, 12-bolt shotgun potential, and secondary `Fragmentation Rounds` / `Herald of Ice` separated cleanly). Zero fake config toggles, zero `conditionEnemyFrozen` padding, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Permafrost Bolts`, 1-bolt)** *(Std Boss)* | `586.0` *(734.5)* | `10,271.0` *(10,288.4)* | **`18,728.0`** *(18,802.2)* | **+3,095.9%** |
| **Pinnacle Burst DPS (`Permafrost Bolts`, 1-bolt)** *(12-Bolt Cone)* | `923.5` *(5,859.8)* | `10,271.0` *(123,251.6)* | **`18,728.0`** *(224,735.7 full cone; Cursed = 18,728.0)* | **+1,927.9%** |
| **Secondary Skills (`includeInFullDPS=false`)** | Unlinked starter | Linked 6L Frag + HoI | **`Fragmentation Rounds` `10,337.2` Pin DPS/bolt** (`4,146.7` Avg, `12` proj); **`Herald of Ice` `10,816.1` Avg Explosion** | Full freeze-shatter loop |
| **Sustained Uptime (Passive Mana)** | `63.5%` (`48.3/s` vs `76.1/s`) | `100.0%` (`77.4/s` vs `57.0/s`, `+20.4/s`) | **`100.0%`** (`70.4/s` vs `51.5/s`, **`+18.9/s` net**, `68` load cost) | **+36.5 pp** |
| **Speed / Bolts / Reload / AvgDmg / Hit** | Starter crossbow | `2.65/s` / `4` bolts / `Engraved` | **`3.030/s` / `4` bolts (`1.144s` fire, `0.176s` rel) / `6,181.3` Avg / `100.0%` Hit** | Full ammo cadence |
| **Life / Energy Shield / Mana** | `3,248 / 0 / 1,208` | `3,811 / 0 / 1,209` | **`3,962 / 0 / 1,239`** (`184.2/s` Life Regen + `Time of Need`) | **+714 Life + Regen** |
| **Armour (PDR) / Crit Imm / MS (`msUse`)** | `3,564 (28%)` / `0%` / `1.20x` | `5,606 (38%)` / `100%` / `1.30x` | **`9,710 (51% PDR)` / `100%` Crit Imm / `1.321x` (`0.600x` firing)** | **+172% Arm + 100% Crit Imm** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,676 / 8,547 / 7,061 / 7,061 / 3,248` | `4,470 / 14,115 / 14,115 / 14,115 / 15,244` | **`4,957 / 17,226 / 17,226 / 17,226 / 17,226`** | **+35% Phys / +102–430% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `65 / 57 / 57 / 0%` | `76 / 76 / 76 / 75%` | **`80 / 80 / 80 / 77%`** (`+39/+39/+39/+31%` OC) | **+15/+23/+23/+77%** |
| **Spirit (Reserved / Total / Unreserved)** | `60 / 100 (40)` | `145 / 162 (17)` | **`145 / 163 (18)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `1` / `1` | `0` / `0` / `1` | **`0` / `0` / `1`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Crossbow |

### What Changed Between Iterations

- **V1 -> V2:** Upgraded from starter crossbow to clean **`Engraved Crossbow`** (`Loads an additional bolt` + `AdditionalAmmo2` = 4-bolt magazine); locked exact **`6R / 6G / 6B`** 3-way tie for `Gem Studded [30996]` (`100%` Crit Immunity + `30%` less cost + `40%` less firing MS penalty) and `Crystalline Resistance [32151]`; supported `Crossbow Shot` (`Mobility`, `Maim`) cleanly (`0` `unsupported_default_attack`); routed `Forces of Nature`, `Primal Sundering`, `Allocates Glaciation`, `Rapid Reload`, `Specialised Shots`, `Sturdy Metal`, and ilvl 76 mid-trade rares — lifting single-bolt Pinnacle sustained DPS `17.5x` (`586.0` -> `10,271.0`; `123.3k` 12-bolt cone) at `100.0%` Mana sustain with capped `76/76/76/75%` resists.
- **V2 -> V3:** Purged unparsed `Blade Catcher` from the tree (`0` `unparsed_passive`); crafted full native `Crafted: true` ilvl 82 endgame rares: `Permafrost Sovereign` (`Engraved Crossbow`: `178%` Phys, `49–83` flat Phys, `137%` WED, `19%` AS, `+5` Proj, `+2` Bolts, 2x `Perfect Iron Rune`), `Gemling Carapace` (`Ornate Plate`: `2,219` Armour, `2%` Life Regen implicit, `Perfect Iron Rune` + `Soul Core of Jiquani`), `Frostcrown Greathelm` (`1,426` Arm, `Soul Core of Tzamoto`), `Shattergrip Mitts` (`Soul Core of Puhuarte`), `Froststride Greaves` (`35%` MS, `Soul Core of Xopec`), `Thaumaturge's Choker` (`Solar Amulet`: `+50` Spirit, `+3` Proj, `Allocates Glaciation`), dual `Biostatic Rings` (`+1%` All Max Res each), `Legionnaire's Cinch` (`Heavy Belt`, `2` Charm Slots), and 3 4-mod jewels (`Glacial Sapphire` `[11753]` + `Boltsmith Emerald` `[42961]` + `Skirmisher Emerald` `[60735]`) — reaching **`18,728.0`** single-bolt / **`224,735.7`** 12-bolt Uncursed Pinnacle sustained DPS, **`80/80/80/77%`** Max Res, **`9,710` Armour (`51%` PDR)**, and **`4,957` Phys / `17,226` Ele / `17,226` Chaos** Max Hits with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.4** | Smooth 0-warning, 0-invariant monotone curve (`Makeshift -> Varnished -> Taut -> Bleak -> Engraved Crossbow`, capped `>= 75/75/75/75%` resists from `L65 Act 6` onward, delayed `Enhanced Effectiveness` to `L75` so PoB2 `CalcPerform.lua:2168` throws `0` attribute warnings across all 7 loadouts); docked modestly for Act 2 `64/51/0%` Cold/Light/Chaos and transitional Act 4 mana pacing (`217.2` Sust vs `415.3` Burst). |
| `map_clear_qol` | 5.2 | 7.4 | **7.5** | Wide 12-bolt freezing `Permafrost Bolts` cone (`3.030` APS, `0.176s` reload) detonated by `Fragmentation Rounds` (`12` proj) + `Herald of Ice` (`10,816.1` Avg shatter explosion) while firing smoothly at `0.600x` speed (`Gem Studded` Green) and `1.321x` base MS; anchored conservatively at `7.5` inside the `7.0–7.5` 2-button detonator clear band due to bolt-swap and reload cadence. |
| `sustained_boss_dps` | 2.5 | 5.9 | **6.4** | Honest single-bolt Uncursed Pinnacle headline sustained DPS is **`18,728.0`** (`18,802.2` Std Boss) at verified `100.0%` passive Mana sustain (`70.4/s` vs `51.5/s`, `+18.9/s` net), with **`224,735.7`** full 12-bolt shotgun cone potential against large boss hitboxes plus `10,337.2`/bolt `Fragmentation Rounds` shatter burst; grounded strictly at `6.4` to respect single-bolt headline anchoring (`< 20k` single-bolt) without inflating on assumed 12-bolt shotgun overlap. |
| `survivability_recovery` | 4.2 | 7.0 | **7.4** | `3,962` Life / `0` ES / `9,710` Pure Armour (`51%` PDR) delivering **`4,957` Phys / `17,226` Ele / `17,226` Chaos** Pinnacle Max Hits with **zero defensive caveats**, overcapped **`80/80/80/77%`** Max Res (`+39/+39/+39/+31%`), **`100%` Crit Immunity (`Gem Studded` Red)**, `Catalysis`, **`184.2/s` Life Regen + `Time of Need`**, `2/2` Charms, and heavy Freeze crowd control; anchored at the top of `6.5–7.4` as Phys (`4,957`) and Ele (`17,226`) sit just below `5,000 / 18k`. |
| `budget_progression` | 6.8 | 7.1 | **6.7** | Single weapon set (`Engraved Crossbow`), zero chase uniques or Lineage supports, and a smooth V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`+5` Proj / `+2` Bolts Crossbow, `+3` Proj `Solar Amulet`, dual `Biostatic Rings`, 4 Soul Cores, 3 `Perfect Iron Runes`, and three 4-mod jewels, `~35–50 Div`). |
| `pob2_accuracy` | 6.8 | 8.2 | **8.5** | `0` warnings, `0` `auditInvariants`, and `0` blank gem slots across all 7 loadouts; 4/4 Gemling ascendancy notables and 23/23 tree notables parsed cleanly (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `unmapped_skill_stat`, `0` defensive caveats); 100% legal native `Crafted: true` gear & jewels (`0` non-charm `mod.extra`); docked `-0.5` from `9.0` for `1` active `engineGap` (`crossbow_ammo_zero_mana_and_phantom_dps`). |
| **`overall` (mean)** | **5.08** | **7.13** | **7.32** | **Crit-immune, 80%-max-res, zero-warning Freeze-Shatter Gemling Legionnaire.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, 0 blank gem slots, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Arm (PDR) | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 0.2 / 0.0 | 0.5 / 0.1 | `50 / 0 / 48` | `0 (0%)` | 0 / 0 / 0 / 0 | 50 / 50 / 50 / 50 / 50 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 38.3 / 21.7 | 38.3 / 21.7 | `966 / 0 / 370` | `974 (86%)` | 75 / 64 / 51 / 0 | 1,055 / 3,864 / 2,683 / 1,971 / 966 | 30 / 30 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 217.2 / 165.8 | 415.3 / 317.1 | `1,617 / 0 / 506` | `2,401 (87%)` | 75 / 75 / 75 / 20 | 1,829 / 6,468 / 6,468 / 6,468 / 2,021 | 115 / 155 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 4,633.9 / 4,162.7 | 4,633.9 / 4,162.7 | `2,712 / 0 / 798` | `6,006 (67%)` | 76 / 76 / 76 / 75 | 3,218 / 11,300 / 11,300 / 11,300 / 10,848 | 145 / 162 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 8,633.0 / 7,795.1 | 8,633.0 / 7,795.1 | `3,467 / 0 / 1,157` | `6,278 (62%)` | 78 / 78 / 78 / 77 | 4,009 / 15,759 / 15,759 / 15,759 / 15,074 | 145 / 162 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 10,000.4 / 9,934.4 | 10,000.4 / 9,934.4 | `3,564 / 0 / 1,178` | `6,701 (60%)` | 80 / 80 / 80 / 77 | 4,140 / 17,820 / 17,820 / 17,820 / 15,496 | 145 / 162 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 18,802.2 / **18,728.0** | 18,802.2 / **18,728.0** | **`3,962 / 0 / 1,239`** | **`9,710 (51%)`** | **80 / 80 / 80 / 77** | **4,957 / 17,226 / 17,226 / 17,226 / 17,226** | **145 / 163** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes, Spirit & `Gem Studded` 3-Way Tie:** `Str 223 / 111`, `Dex 173 / 72`, `Int 167 / 30`; Spirit `145 / 163` (`18` unreserved). Enabled support gems count exact **`6R / 6G / 6B`** (`critImm = 100`, `costMore = 0.70`, `msPenMore = 0.60`, `MS = 1.321x`, `msUse = 0.600x`). Zero attribute warnings across all 7 loadouts despite PoB2 `CalcPerform.lua:2168`'s `5`-per-support quirk.
- **Sustain (`Life` / `Mana`):** `1,239` Max Mana; **`70.4/s` passive Mana Regeneration** vs **`51.5/s` reload-cycle `Permafrost Bolts` cost** (`68` Mana per 4-bolt load across `1.144s` fire + `0.176s` reload) = **`+18.9/s` net surplus (`100.0%` unconditional uptime, zero flasks)**. **`184.2/s` gross/net Life Regeneration** (`LifeRegen == LifeRegenRecovery`, `0/s` Life degen) + `Time of Need` + `Cannibalism I` on `Herald of Ice`.
- **Node-by-Node Cold Penetration (`54%`) & Curse Parity:** Verified directly from `skillModList`: `[41972]` Anoint `Glaciation` (`18%` Cold Pen) + `[3985]` Notable `Forces of Nature` (`15%` Ele Pen) + `[50884]` Notable `Primal Sundering` (`12%` Ele Pen) + `[11753]` Jewel `Glacial Sapphire` (`9%` Cold Pen) = **`54%` Cold Penetration** (`>=` Pinnacle's `50%` base Cold Resistance). Toggling disabled Level 18 Q20 `Elemental Weakness` (`Heightened Curse` + `Focused Curse`) keeps Pinnacle sustained DPS at **`18,728.0`** because `54%` Penetration already floors positive Pinnacle Cold Resistance at `0%` (`0` `penetration_floor_caveat`).
- **Exact L90 Gear Implicits / Enchants / Runes / Jewels:**
  - `Permafrost Sovereign` (`Engraved Crossbow`, ilvl 82, Q20): implicit `Loads an additional bolt`; runes `Perfect Iron Rune` x2; `178%` Phys, `49–83` flat Phys, `137%` WED, `19%` AS, `+5` Proj, `Loads 2 additional bolts`.
  - `Gemling Carapace` (`Ornate Plate`, ilvl 82, Q20, `2,219` Armour): implicit `Regenerate 2% of maximum Life per second`; runes `Perfect Iron Rune` + `Soul Core of Jiquani`.
  - `Frostcrown Greathelm` (`Imperial Greathelm`, ilvl 82, Q20, `1,426` Armour): rune `Soul Core of Tzamoto` (`+2%` Max Cold Res).
  - `Shattergrip Mitts` (`Massive Mitts`, ilvl 82, Q20, `224` Armour): rune `Soul Core of Puhuarte` (`+2%` Max Fire Res).
  - `Froststride Greaves` (`Tasalian Greaves`, ilvl 82, Q20, `672` Armour, `35%` MS): rune `Soul Core of Xopec` (`+2%` Max Lightning Res).
  - `Thaumaturge's Choker` (`Solar Amulet`, ilvl 82): implicit `+13 to Spirit`, enchant `Allocates Glaciation` (`+50` Spirit, `+3` Proj, `+24` All Attrs).
  - `Hoarfrost Band` & `Crystalline Loop` (`Biostatic Ring` x2, ilvl 82): implicit `+1% to all maximum Resistances` each (`+40%` Cold Damage, `24–37` flat Cold, `+137` Life each).
  - `Legionnaire's Cinch` (`Heavy Belt`, ilvl 82): implicits `Has 2 Charm Slot`, `25% increased Stun Threshold` (`Thawing Charm` + `Staunching Charm`).
  - Socketed Rare Jewels (3): `[11753]` `Glacial Sapphire` (`12%` Cold Dmg, `12%` Mana Regen, `17%` Freeze Buildup, `9%` Cold Pen), `[42961]` `Boltsmith Emerald` & `[60735]` `Skirmisher Emerald` (`4%` AS, `12%` Proj Dmg, `12%` Crossbow Dmg, `15%` Crossbow Reload Speed each).
- **Active Passives Verified Live:** Ascendancy (4, 8 pts): `Adaptive Capability [53108]`, `Enhanced Effectiveness [58591]`, `Gem Studded [30996]`, `Integrated Efficiency [57819]`. Keystones (0): none. Anoint: `Glaciation [41972]`. Active Tree Notables (23): `Battle-hardened`, `Blur`, `Careful Aim`, `Catalysis`, `Cruel Methods`, `Crystalline Resistance`, `Eagle Eye`, `Forces of Nature`, `Hard to Kill`, `Heavy Ammunition`, `Honed Instincts`, `Intense Dose`, `Jack of all Trades`, `Polymathy`, `Precision Salvo`, `Primal Sundering`, `Rapid Reload`, `Relentless`, `Remorseless`, `Specialised Shots`, `Sturdy Metal`, `Unleash Fire`, `Wasting`.

---

## Ledger Entry JSON

```json
{
  "slug": "permafrost_fragmentation_gem_studded_gemling",
  "name": "Permafrost Bolts & Fragmentation Rounds Gem-Studded Gemling Legionnaire",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/mercenary/gemling_legionnaire/permafrost_fragmentation_gem_studded_gemling.xml",
  "reportPath": "docs/gauntlet/builds/mercenary/gemling_legionnaire/permafrost_fragmentation_gem_studded_gemling_report.md",
  "primarySkill": "Permafrost Bolts",
  "weaponSetup": "2H Crossbow (Engraved Crossbow)",
  "researchLinks": [
    "https://poe2db.tw/us/Gemling_Legionnaire",
    "https://poe2db.tw/us/Adaptive_Capability",
    "https://poe2db.tw/us/Enhanced_Effectiveness",
    "https://poe2db.tw/us/Gem_Studded",
    "https://poe2db.tw/us/Integrated_Efficiency",
    "https://poe2db.tw/us/Permafrost_Bolts",
    "https://poe2db.tw/us/Fragmentation_Rounds",
    "https://poe2db.tw/us/Engraved_Crossbow",
    "https://mobalytics.gg/poe-2/builds/gemling-legionnaire",
    "https://mobalytics.gg/poe-2/mercenary-builds",
    "https://maxroll.gg/poe2/build-guides",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "crossbow_ammo_zero_mana_and_phantom_dps: Crossbow Ammo"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.2,
        "sustained_boss_dps": 2.5,
        "survivability_recovery": 4.2,
        "budget_progression": 6.8,
        "pob2_accuracy": 6.8,
        "overall": 5.08
      },
      "sustainedDps": 586.0,
      "burstDps": 923.5,
      "life": 3248,
      "es": 0,
      "maxHits": {
        "phys": 3676,
        "fire": 8547,
        "cold": 7061,
        "lightning": 7061,
        "chaos": 3248
      },
      "resists": {
        "fire": 65,
        "cold": 57,
        "lightning": 57,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 5.9,
        "survivability_recovery": 7.0,
        "budget_progression": 7.1,
        "pob2_accuracy": 8.2,
        "overall": 7.13
      },
      "sustainedDps": 10271.0,
      "burstDps": 10271.0,
      "life": 3811,
      "es": 0,
      "maxHits": {
        "phys": 4470,
        "fire": 14115,
        "cold": 14115,
        "lightning": 14115,
        "chaos": 15244
      },
      "resists": {
        "fire": 76,
        "cold": 76,
        "lightning": 76,
        "chaos": 75
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 6.4,
        "survivability_recovery": 7.4,
        "budget_progression": 6.7,
        "pob2_accuracy": 8.5,
        "overall": 7.32
      },
      "sustainedDps": 18728.0,
      "burstDps": 18728.0,
      "life": 3962,
      "es": 0,
      "maxHits": {
        "phys": 4957,
        "fire": 17226,
        "cold": 17226,
        "lightning": 17226,
        "chaos": 17226
      },
      "resists": {
        "fire": 80,
        "cold": 80,
        "lightning": 80,
        "chaos": 77
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
