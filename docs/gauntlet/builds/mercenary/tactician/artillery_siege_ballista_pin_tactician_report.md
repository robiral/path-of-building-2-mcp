# Artillery & Siege Ballista Pin Commander (Mercenary — Tactician)

## Overview

- **Class / Ascendancy:** Mercenary — Tactician (`Cannons, Ready! [37523]` -> `Strategic Embankments [4086]` -> `Suppressing Fire [44746]` -> `Right Where We Want Them [54838]` — exact 8-point Ballista/Pin path; `Stay Light, Use Cover [32637]` is never mixed with `Suppressing Fire [44746]`).
- **Primary Skill & Totem Commander Loop:** 4-totem **`Siege Ballista`** (`SiegeBallistaPlayer` -> `SiegeBallistaProjectilePlayer` `Explosion` statSet 2, `100%` Physical-to-Fire conversion, Level 20 Q20 scaled to **Level 28** via `+5` All Projectile Skills `Cumbrous Crossbow` and `+3` All Projectile Skills `Solar Amulet`; 6-link: `Elemental Armament II`, `Rapid Attacks II`, `Deliberation`, `Fire Attunement`, `Elemental Focus`) paired with **`Artillery Ballista`** (`includeInFullDPS="false"`, Level 28 5-link Pin/Maim/Armour-Break applier with `Rapid Attacks II`, `Concentrated Area`, `Pin II`, `Breaking Pin` — `4,303.0` 1-totem secondary Pinnacle DPS), **`Wind Dancer`** (`Precision II`, `Clarity II`, `Vitality II`), **`Herald of Ash`** (`Magnified Area II`, `Cannibalism I`), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 12 Q20, `Heightened Curse`, `Focused Curse` for `+40% Monster Elemental Resistances` map mods). PoB2's default `Crossbow Shot` (`MeleeCrossbowPlayer`) is supported with `Rapid Attacks I` and `Maim` across all 7 loadouts (`0` `unsupported_default_attack` invariants), serving as the manual Attack Projectile trigger for `Cannons, Ready! [37523]`.
- **Verified Active Totem Limit & Duration-Upkeep Sustain:** `ActiveTotemLimit = 4` (`1` base + `1` `Cannons, Ready! [37523]` + `1` `Artillery Strike [58817]` + `1` `Cumbrous Crossbow` implicit) with `count="4"` matching the exact legal cap (`Overabundance II` was tested live and does NOT raise `Siege Ballista`'s totem cap in PoB2 `v0.26.0`, so `count` is never inflated past `4`). At `TotemDuration = 14.421s` (`Trained Turrets [57785]`) and `217` Mana per summon, CP9a's Ballista totem duration-upkeep engine confirms **`sustainKnown = True`** and **`100.0%` passive Mana sustain** (`84.1/s` Mana Regen vs `60.19/s` 4-totem maintenance cost = **`+23.91/s` surplus**, zero flasks).
- **Pure-Tree `63%` Fire Penetration & Honest Conditional Separation:** Routing `Exposed to the Inferno [10423]` (`18%` + `12%` travel `[28101, 43867]` = `30%`) and `Sweeping Flame [19391]` (`15%` + `18%` travel `[12887, 14044, 40709]` = `33%`) supplies **`63%` pure-tree Fire Penetration** (`>=` Pinnacle's `50%` Fire Resistance, `0` `penetration_floor_caveat`), holding uncursed Pinnacle DPS equal to Standard Boss DPS (**`82,471.7`**). Both `conditionEnemyPinned` and `conditionEnemyImmobilised` stay `false` in the saved XML (`Siege Ballista`'s `+25.0%` Immobilised payoff and `Strategic Embankments`'s `Artillery Ballista` speed buff are disclosed separately below).
- **Defensive Identity:** **`3,167` Life** (`0` ES, `594` Mana) with **`9,632` Armour (`51%` Phys DR)**, **`7,309` Evasion (`44%` Evade)**, **`3,362` Deflection Rating (`24%` Deflect Chance)**, **`78% / 77% / 77% / 75%`** Maximum Resistances (`+39 / +0 / +2 / +26%` overcap at `L90 Endgame` via `Soul Core of Puhuarte` / `Tzamoto` / `Xopec` + `Bastion Heart` Ruby `+1%` Max Fire Res), **`4,091` Physical / `12,668` Fire / `12,181` Cold / `12,181` Lightning / `12,668` Chaos** conservative Pinnacle Maximum Hits (`20,398` EHP), near-total Enemy Crit Bonus mitigation (`Thane Mail` `-20%` + `Soul Core of Ticaba` `-50%` + `Battle-hardened` `-20%` -> `1.00084` Enemy Crit Multiplier), `Catalysis [31433]` (`5%` Phys taken as random Element), **`99.8/s` Life Regeneration** + `Cannibalism I`, **`Right Where We Want Them [54838]`** Pin action-lockdown, `Garrison Belt` (`Heavy Belt`, `Has 3 Charm Slot` & `25% increased Stun Threshold` implicits) with `Thawing`, `Staunching`, and `Amethyst` Charms, and **`1.334x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/mercenary/tactician/artillery_siege_ballista_pin_tactician.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels**, clean `Cumbrous Crossbow` with `0` `mod.extra`, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Mercenary Tactician `Artillery Ballista` / `Siege Ballista` Pin-commander guides, PoE2DB skill/ascendancy data, and ladder builds:

- [PoE2DB — Tactician Ascendancy](https://poe2db.tw/us/Tactician)
- [PoE2DB — Cannons, Ready!](https://poe2db.tw/us/Cannons,_Ready!)
- [PoE2DB — Strategic Embankments](https://poe2db.tw/us/Strategic_Embankments)
- [PoE2DB — Suppressing Fire](https://poe2db.tw/us/Suppressing_Fire)
- [PoE2DB — Right Where We Want Them](https://poe2db.tw/us/Right_Where_We_Want_Them)
- [PoE2DB — Artillery Ballista](https://poe2db.tw/us/Artillery_Ballista)
- [PoE2DB — Siege Ballista](https://poe2db.tw/us/Siege_Ballista)
- [PoE2DB — Cumbrous Crossbow](https://poe2db.tw/us/Cumbrous_Crossbow)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Tactician Builds Hub](https://mobalytics.gg/poe-2/builds/tactician)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Dual-Ballista Specialization (`Artillery Ballista` Pin/Maim + `Siege Ballista` Payoff) & PoB2 `gameId` Swap Trap:** In PoE2 1.0 `v0.26.0`, `Artillery Ballista` (`ArtilleryBallistaPlayer`, `gameId="Metadata/Items/Gems/SkillGemRipwireBallista"`) excels as the Pin/Maim/Armour-Break activator (`600%+` Pin buildup, `Pin II` + `Breaking Pin`, `includeInFullDPS="false"`), whereas `Siege Ballista` (`SiegeBallistaPlayer`, `gameId="Metadata/Items/Gems/SkillGemArtilleryBallista"`, `Explosion` statSet 2) carries `3.3x` higher base damage (`100%` Phys-to-Fire conversion + `+25%` Immobilised payoff) plus `Strategic Embankments [4086]`'s native `25% MORE Damage` aura while `Artillery Ballista` grants `+20%` Totem Speed & Placement Speed. Crucially, `Artillery Ballista`'s internal key (`SkillGemArtilleryBallista`) collides with `Siege Ballista`'s `gameId`; serializing exact `gameId` (`SkillGemRipwireBallista` for `Artillery Ballista`, `SkillGemArtilleryBallista` for `Siege Ballista`) prevents PoB2 from silently mutating `Artillery Ballista` into a duplicate `Siege Ballista`.
2. **Physical `Cumbrous Crossbow` (`+1 to Ballista Totem Limit`) Over `mod.extra` Crossbows:** Avoiding all 10 `mod.extra` crossbows (`Dyad`, `Twin`, `Piercing`, `Gemini`, `Extravagant`, etc.), a pure-Physical crafted `Cumbrous Crossbow` (`2x Perfect Iron Rune`, `+5` All Projectile Skills, `+1` Ballista Totem Limit implicit) feeds `Siege Ballista`'s `100%` Phys-to-Fire conversion AND raises `ActiveTotemLimit` from `3` to **`4`** (`+33.3%` total barrage throughput!).
3. **Avoiding `Concentrated Area` on `Siege Ballista` Due to `missing_base_flag: Artillery`:** Live `damage_audit()` confirms `SiegeBallistaProjectilePlayer` omits the `Area` base flag in PoB2 `v0.26.0` (while `Artillery Ballista` scales Area normally). Keeping `Concentrated Area` on `Artillery Ballista` and running **`Elemental Focus`** (`+25% more Elemental Damage`, `+14.6%` over `Fire Mastery` net of Ignite, `0` new gaps) alongside `Elemental Armament II`, `Rapid Attacks II`, `Deliberation`, and `Fire Attunement` on `Siege Ballista` avoids wasted Area supports and maximizes verified Hit DPS.
4. **Solving Non-`A Solid Plan` Spirit Budget Cleanly:** Without `A Solid Plan`, running `Time of Need` (`30` Spirit, `48` Int) alongside `Vitality II` (`40` Spirit) caused negative unreserved Spirit (`-22`) and Int warnings in V2 drafts. Dropping `Time of Need` and moving `Vitality II` directly onto `Wind Dancer` (`Wind Dancer` + `Precision II` + `Clarity II` + `Vitality II` = `110` Spirit; `Herald of Ash` + `Magnified Area II` + `Cannibalism I` = `45` Spirit) keeps **`155 / 163` Spirit (`+8` Unreserved)** and drops `ReqInt` to `20 <= 27` across all 7 loadouts.
5. **Respecting `ActiveTotemLimit = 4` & `Loaded Belt` Ban:** Live testing confirmed `Overabundance II` does NOT increment `ActiveTotemLimit` on `Siege Ballista` in PoB2 `v0.26.0` (`limit` remains `4`), so `count` is locked honestly at `4`. `Loaded Belt` was rejected for its `mod.extra` bolt-load implicit in favor of clean `Heavy Belt` (`Has 3 Charm Slot`, `25% increased Stun Threshold`).

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 24 active passive-tree notables, `Strategic Embankments [4086]`, `Suppressing Fire [44746]`, `Wind Dancer`, `Herald of Ash`, `Artillery Ballista`, and all supports parse cleanly (`0` `unmapped_skill_stat`, `0` `penetration_floor_caveat`, `0` `auditInvariants`). Four expected engine gaps remain active on `L90 Endgame`:

| Gap Code | Subject | Severity | Gameplay / Sheet Impact |
|---|---|---|---|
| `unparsed_passive` | `Cannons, Ready!` (`[37523]`) | `high` | Unparsed line: `"Totems only use Skills when you fire an Attack Projectile"`. PoB2 models the `+1` Totem Limit and `30% more` Totem Skill Speed natively, but does not simulate the manual firing cadence trigger (covered in gameplay by `Crossbow Shot` + `Rapid Attacks I` + `Maim`). |
| `unparsed_passive` | `Right Where We Want Them` (`[54838]`) | `high` | Unparsed line: `"Pinned enemies cannot perform actions"`. PoB2 parses `Projectile Damage builds Pin`, while the full boss action-lockdown defensive value is unmodeled in Max Hits / EHP. |
| `defence_or_companion_caveat` | `Deflection` | `medium` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`3,362.14` rating = `24%` Deflect Chance) from Maximum Hit Taken below `100%`. |
| `missing_base_flag` | `Artillery` (`SiegeBallistaProjectilePlayer`) | `high` | PoB2 `v0.26.0` gives `SiegeBallistaProjectilePlayer` (`Artillery` & `Explosion` statSets) non-empty `baseFlags` while dropping the `Area` flag — so Area damage modifiers (such as `Concentrated Area`) do not scale `Siege Ballista` in PoB2. We intentionally omit `Concentrated Area` from `Siege Ballista`'s 6L so sheet DPS stays 100% honest. |

*(Note: `Artillery Ballista`'s `4,303.0` 1-totem DPS, `Strategic Embankments`'s `Artillery Ballista` `+20%` speed aura [`91,596.3` 4-totem raw `FullDPS`], `Pinned+Immobilised` payoff [`103,092.4` conservative / `114,498.3` with `Artillery Ballista` buff], `Breaking Pin` Armour Break, and `Herald of Ash` overkill explosions are all conservatively excluded from headline `combat_report` DPS.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed, unpinned `combat_report(enemy="pinnacle")` (with `Strategic Embankments` `Artillery Ballista` buff, `Pinned+Immobilised` window, and secondary `Artillery Ballista` DPS disclosed separately). Zero custom modifiers, zero fake config toggles.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`combat_report`, 4 Totems)** *(Std Boss)* | `974.1` *(1,088.4)* | `45,173.5` *(45,715.8)* | **`82,471.7`** *(82,471.7)* | **+8,366.5%** |
| **Raw PoB2 `FullDPS` (with `Artillery Ballista` Embankment Buff)** | `974.1` | `45,173.5` | **`91,596.3`** (`4 x 22,899.1`) | **+9,303.2%** |
| **Pinned + Immobilised Window (4 Totems, Separate)** | — | — | **`103,092.4`** conservative / **`114,498.3`** w/ Embankment buff (`+25.0%` MORE) | Payoff window |
| **Secondary `Artillery Ballista` 5L (`inc=false`, 1 Totem)** | Primary (3L/5L starter) | Linked 5L (`Pin II` + `Breaking Pin`) | **`4,303.0` Pin DPS** (`3,658.8` AvgDmg, `1.168/s`) | Pin/Maim activator |
| **Sustained Uptime (Ballista Duration-Upkeep Mana)** | `100.0%` (`18.6/s` vs `16.9/s`) | `100.0%` (`70.2/s` vs `57.1/s`) | **`100.0%`** (`84.1/s` vs `60.19/s`, **`+23.91/s` surplus**, `14.421s` dur) | Zero-flask sustain |
| **Totem Limit / Speed / Crit / AvgDmg / Hit** | `3` / `1.02/s` / `5.0%` x `2.30` / `318.7` | `4` / `1.03/s` / `16.81%` x `2.82` / `10,572.9` | **`4` / `1.052/s` (`1.168/s` buffed) / `17.16%` x `2.64` / `19,605.8` / `100%`** | **+6,052% AvgDmg** |
| **Life / ES / Mana** | `2,410 / 0 / 260` | `3,058 / 0 / 540` | **`3,167 / 0 / 594`** (`99.8/s` Life Regen) | **+31.4% Life** |
| **Armour / Evasion / Deflection / MS** | `2,880` / `2,482` / `0 (0%)` / `1.190x` | `8,549` / `6,299` / `2,898 (21%)` / `1.238x` | **`9,632 (51%)` / `7,309 (44%)` / `3,362 (24%)` / `1.334x`** | **+234% Arm / +24 pp Defl** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `2,697 / 3,951 / 2,410 / 3,130 / 2,410` | `3,880 / 10,921 / 10,921 / 6,648 / 11,762` | **`4,091 / 12,668 / 12,181 / 12,181 / 12,668`** | **+52% Phys / +221–426% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `42 / 1 / 26 / 0%` | `75 / 75 / 57 / 74%` | **`78 / 77 / 77 / 75%`** (`+39 / +0 / +2 / +26%` OC) | **Capped + Max Res** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 158 (128)` | `140 / 162 (22)` | **`155 / 163 (8)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `1` / `1` / `4` | `1` / `1` / `4` | **`0` / `0` / `4`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Crossbow |

### What Changed Between Iterations

- **V1 -> V2:** Pivoted primary 6L from `Artillery Ballista` to `Siege Ballista` (`Explosion` statSet 2, `100%` Phys-to-Fire, `count=4` via `Cumbrous Crossbow` `+1` Ballista Limit + `Artillery Strike` + `Cannons, Ready!`), moved `Artillery Ballista` to a dedicated 5L Pin/Maim/Armour-Break activator (`Rapid Attacks II`, `Concentrated Area`, `Pin II`, `Breaking Pin`), added `Wind Dancer` (`Precision II`, `Clarity II`, `Vitality II`) + `Herald of Ash` + disabled `Elemental Weakness`, routed `63%` pure-tree Fire Penetration (`Exposed to the Inferno` + `Sweeping Flame`) + `Catalysis`, and upgraded to ilvl 78 mid-trade rares + `Bastion Ruby` `[11753]` — lifting Pinnacle sustained DPS `46.4x` from `974` to `45.2k` (`100.0%` Mana sustain).
- **V2 -> V3:** Fixed `Artillery Ballista`'s PoB2 `gameId` (`SkillGemRipwireBallista`) so both ballistas serialize cleanly without mutating; swapped `Fire Mastery` -> **`Elemental Focus`** (`+14.6%` MORE hit DPS on `Siege Ballista`), replaced redundant `Ring 2` Accuracy with T1 `Added Physical Damage` (converted 100% to Fire), anointed **`Allocates Locked On`** (`+25%` dmg vs Rare/Unique, `+15%` Accuracy, removing `Barbaric Strength`'s `+10%` Mana cost penalty), added `+33 Strength` on Helm (fixing all Str warnings across L45–L90), cached `Crossbow Shot` supports (`Rapid Attacks I`, `Maim`) cleanly across all 7 loadouts (`0` `auditInvariants`), and upgraded every slot to native `Crafted: true` ilvl 82 rares (`Siegebreaker Arbalest` `2x Perfect Iron Rune`, `Thane Mail` with `Perfect Iron Rune` + `Soul Core of Ticaba`, `Soul Core of Puhuarte` / `Tzamoto` / `Xopec`, `Bastion Heart` Ruby + `Ballista Eye` Emerald) — reaching **`82,471.7`** conservative Pinnacle sustained DPS (**`91,596.3`** with `Artillery Ballista` Embankment buff, **`103.1k–114.5k`** Pinned+Immobilised), **`78/77/77/75%`** Max Res, **`4,091` Phys / `12.2k–12.7k` Ele & Chaos** Max Hits, and **`0` warnings / `0` invariants** across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 4.8 | 7.0 | **7.3** | Clean 0-warning, 0-invariant monotone progression (`L1 Fragmentation Rounds` -> `L25 Artillery Ballista` -> `L45 Cannons, Ready! + Strategic Embankments + 2x Siege Ballista` -> `L65 Cumbrous Crossbow + Artillery Strike 4-totem spike to 40.4k DPS`) with legal belt-matched Charms (`0/0 -> 1/1 -> 2/2 -> 3/3`); docked slightly for low single-totem L25 Pin DPS and transitional `56–67%` resistances at `L65–L80` before `L90` Soul Cores. |
| `map_clear_qol` | 4.6 | 7.1 | **7.5** | 4 explosive `Siege Ballista` totems + `Artillery Ballista` Pin control + `Herald of Ash` pack overkill chains at `1.334x` movement speed; grounded honestly at `7.5` inside the `7.0–7.9` totem band because `Cannons, Ready!` requires firing an Attack Projectile (`Crossbow Shot`) to trigger volleys and totem placement (`0.385s–0.462s`) adds brief pack-setup latency. |
| `sustained_boss_dps` | 2.6 | 6.9 | **7.4** | `82,471.7` strict conservative uncursed unpinned Pinnacle sustained DPS (`combat_report`, `sustainKnown=True`, `100.0%` passive Mana sustain `84.1/s` vs `60.19/s` totem upkeep, `63%` pure-tree Fire Pen), rising to `91,596.3` with `Artillery Ballista` `Strategic Embankments` buff and `103,092.4–114,498.3` during Pinned+Immobilised windows; anchored in the lower-middle of the `40k–200k` (`7.0–7.9`) Pinnacle band. |
| `survivability_recovery` | 3.8 | 6.6 | **7.1** | `3,167` Life with `9,632` Armour (`51%` Phys DR), `7,309` Evasion (`44%` Evade), `3,362` Deflection (`24%`, excluded from Max Hits), `78/77/77/75%` Max Res, `4,091` Phys / `12,668` Fire / `12,181` Cold & Light / `12,668` Chaos Max Hits, `-90%` Enemy Crit Bonus (`1.00084x`), `Catalysis` `5%` Phys-as-Ele, `99.8/s` Life Regen + `Cannibalism I`, `Right Where We Want Them` Pin action-lockdown, 3 Charms, and safe ranged totem kiting; grounded at `7.1` given `4.1k` Phys Max Hit, `0` ES, no Leech, and `0%` Cold overcap. |
| `budget_progression` | 6.8 | 7.1 | **6.8** | Single clean `Cumbrous Crossbow` weapon set, zero chase uniques, zero Lineage supports, and a smooth `45.2k` V2 mid-trade bridge; V3 crafts full ilvl 82 6-affix rares (`+5` Proj `Cumbrous Crossbow`, `+3` Proj `+50` Spirit `Solar Amulet`, 3 `Perfect Iron Runes`, 4 Soul Cores, and two 4-mod jewels, `~35–50 Div`). |
| `pob2_accuracy` | 5.6 | 7.0 | **7.3** | `0` warnings, `0` `auditInvariants`, and `0` blank gems across all 7 loadouts, 100% legal native `Crafted: true` gear, exact `ActiveTotemLimit = 4 == count`, `63%` pure-tree Fire Pen (`0` `penetration_floor_caveat`), and `Concentrated Area` intentionally kept off `Siege Ballista`; anchored honestly from `9.0` minus `~0.425` per active gap across `4` `engineGaps` (3 high: `Cannons, Ready!`, `Right Where We Want Them`, `SiegeBallistaProjectilePlayer` `missing_base_flag: Artillery`; 1 medium: `Deflection`). |
| **`overall` (mean)** | **4.70** | **6.95** | **7.23** | **Honest 4-totem Pinning Siege/Artillery Ballista Tactician with 100% totem-upkeep sustain.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 0.4 / 0.0 | 0.9 / 0.1 | `50 / 0 / 48` | 0 / 0 / 0 / 0 | 50 / 50 / 50 / 50 / 50 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 21.5 / 5.6 | 21.5 / 5.6 | `812 / 0 / 154` | 47 / 42 / 28 / 0 | 845 / 1,532 / 1,400 / 1,128 / 812 | 30 / 30 | `1/1` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 2,836.9 / 2,026.4 | 2,836.9 / 2,026.4 | `1,566 / 0 / 244` | 63 / 39 / 75 / 20 | 1,679 / 4,232 / 2,567 / 6,264 / 1,958 | 80 / 114 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 40,395.6 / 40,395.6 | 40,395.6 / 40,395.6 | `2,600 / 0 / 477` | 75 / 75 / 56 / 75 | 3,169 / 10,400 / 10,400 / 5,909 / 10,400 | 120 / 162 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 61,961.2 / 61,961.2 | 61,961.2 / 61,961.2 | `2,884 / 0 / 520` | 76 / 65 / 67 / 75 | 3,825 / 12,017 / 8,240 / 8,739 / 11,536 | 155 / 162 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 70,800.9 / 70,800.9 | 70,800.9 / 70,800.9 | `3,024 / 0 / 541` | 76 / 65 / 67 / 75 | 3,874 / 12,600 / 8,640 / 9,164 / 12,096 | 155 / 163 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 82,471.7 / **82,471.7** | 82,471.7 / **82,471.7** | **`3,167 / 0 / 594`** | **78 / 77 / 77 / 75** | **4,091 / 12,668 / 12,181 / 12,181 / 12,668** | **155 / 163** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Separate Conditional & Secondary Ballista Disclosures (`L90 Endgame`, Pinnacle)

- **Conservative `combat_report(enemy="pinnacle")` Headline (4x `Siege Ballista`, `Artillery Ballista` Embankment buff excluded for unproven uptime):** **`82,471.7` Sustained Pinnacle DPS** (`4 x 20,617.9`, `1.052/s`, `100.0%` passive Mana sustain `84.1/s` vs `60.19/s` upkeep).
- **With `Artillery Ballista` `Strategic Embankments` Buff Active (`+20%` Speed -> `1.168/s`, `0.385s` placement):** **`91,596.3` Raw 4-Totem `FullDPS`** (`4 x 22,899.1`), or **`73,000.3`** in a `3 Siege Ballista + 1 Artillery Ballista` mixed field (`3 x 22,899.1 + 4,303.0`).
- **`conditionEnemyPinned=True` & `conditionEnemyImmobilised=True` Payoff (`+25.0%` MORE):** **`103,092.4`** conservative (4x `Siege Ballista` without Embankment speed buff) / **`114,498.3`** with `Artillery Ballista` Embankment buff active (`conditionEnemyPinned` & `conditionEnemyImmobilised` stay `false` in the saved XML).
- **Secondary `Artillery Ballista` 5L (`includeInFullDPS="false"`, 1 Totem):** **`4,303.0` Pinnacle DPS** (`3,658.8` AvgDmg, `1.168/s`), applying Pin (`Pin II` `+30%` crit chance vs Pinned) and Armour Break (`Breaking Pin`).
- **Curse Note (`Elemental Weakness` L12, `enabled="false"`):** Because `63%` pure-tree Fire Penetration already floors Pinnacle's `50%` Fire Resistance to `0%`, uncursed Pinnacle DPS equals Standard Boss DPS (`82,471.7`); `Elemental Weakness` is retained disabled as optional insurance for `+40% Monster Elemental Resistances` map modifiers.

---

## Endgame Verification Checklist (`L90 Endgame`)

- **Passive Tree (`113` pts + `8` Ascendancy, `0` Keystones, `24` Active Tree Notables):**
  - **Ascendancy (8 pts):** `Cannons, Ready! [37523]`, `Strategic Embankments [4086]`, `Suppressing Fire [44746]`, `Right Where We Want Them [54838]`.
  - **Sorted Active Tree Notables (24):** `Artillery Strike`, `Backup Plan`, `Battle-hardened`, `Blur`, `Burning Strikes`, `Careful Aim`, `Catalysis`, `Cruel Methods`, `Eagle Eye`, `Exposed to the Inferno`, `Feel no Pain`, `Fortified Location`, `Hard to Kill`, `Honed Instincts`, `Intense Dose`, `Kept at Bay`, `Pin and Run`, `Precision Salvo`, `Remorseless`, `Saqawal's Hide`, `Saqawal's Talon`, `Specialised Shots`, `Sweeping Flame`, `Trained Turrets`.
  - **Jewel Sockets (2):** `Node 11753` (`Bastion Heart`, Ruby ilvl 82: `17%` Armour, `17%` Crit Damage Bonus, `+1%` Max Fire Res, `16%` Totem Damage) and `Node 60735` (`Ballista Eye`, Emerald ilvl 82: `17%` Evasion, `17%` Crit Damage Bonus, `4%` Attack Speed, `12%` Crossbow Damage).
- **Attributes, Totems & Spirit:** `Str 170 / Req 157`, `Dex 161 / Req 157`, `Int 27 / Req 20` | `ActiveTotemLimit = 4`, `TotemDuration = 14.421s`, `TotemLife = 3,001`, `ManaCost = 217` | `Spirit 155 / 163` (`8` Unreserved).
- **Socket Groups (`0` blank gem slots across all 7 loadouts):**
  1. `Siege Ballista` (L20 Q20 -> L28, `count=4`, `inc=true`, `mas=2`, `Explosion` statSet 2): `Elemental Armament II`, `Rapid Attacks II`, `Deliberation`, `Fire Attunement`, `Elemental Focus`.
  2. `Artillery Ballista` (L20 Q20 -> L28, `count=1`, `inc=false`, `mas=2`): `Rapid Attacks II`, `Concentrated Area`, `Pin II`, `Breaking Pin`.
  3. `Wind Dancer` (L20 Q20): `Precision II`, `Clarity II`, `Vitality II`.
  4. `Herald of Ash` (L20 Q20): `Magnified Area II`, `Cannibalism I`.
  5. `Elemental Weakness` (L12 Q20, `enabled=false`): `Heightened Curse`, `Focused Curse`.
  6. `Crossbow Shot` (`Default Attack`, Weapon 1): `Rapid Attacks I`, `Maim`.
- **Gear Summary (`L90 Endgame`, 100% Native `Crafted: true` Legal Rares, Non-Corrupted Socket Caps Respected):**
  - **Weapon 1:** `Siegebreaker Arbalest` (`Cumbrous Crossbow`, ilvl 82, Q20, `2x Perfect Iron Rune`, `+1 to Ballista Totem Limit` implicit, `257%` Phys, `49-83` Phys, `+198` Acc, `19%` AS, `+5` Proj Skills, `65%` Crit).
  - **Helmet:** `Bastion Visor` (`Gladiatorial Helm`, ilvl 82, Q20, `Soul Core of Tzamoto` `+2%` Max Cold Res, `+100` Arm / `+93` EV, `99%` Arm/EV, `+177` Life, `34%` Crit, `+33` Str, `23%` EV as Deflection).
  - **Body Armour:** `Embankment Hauberk` (`Thane Mail`, ilvl 82, Q20, `Perfect Iron Rune` + `Soul Core of Ticaba` `-50%` Enemy Crit Bonus, `-20%` Enemy Crit Bonus implicit, `+168` Arm / `+159` EV, `109%` Arm/EV, `+248` Life, `+45%` Fire/Cold/Light Res).
  - **Gloves:** `Salvo Gauntlets` (`Blacksteel Gauntlets`, ilvl 82, Q20, `Soul Core of Puhuarte` `+2%` Max Fire Res, `18-31` Phys, `29-44` Fire, `+157` Life, `34%` Crit, `16%` AS, `+45%` Fire Res).
  - **Boots:** `Vanguard Sabatons` (`Blacksteel Sabatons`, ilvl 82, Q20, `Soul Core of Xopec` `+2%` Max Light Res, `35%` MS, `99%` Arm/EV, `+157` Life, `+45%` Light Res, `+27%` Chaos Res, `23%` EV as Deflection).
  - **Amulet:** `Commander's Pendant` (`Solar Amulet`, ilvl 82, `Allocates Locked On`, `+13` Spirit implicit, `+157` Life, `8%` Max Life, `+50` Spirit, `+3` Proj Skills, `40%` Crit, `68%` Mana Regen).
  - **Ring 1 & Ring 2:** `Emberpin Signet` & `Artillery Loop` (`Amethyst Ring`, ilvl 82, `+10%` Chaos Res implicit, `18-31` Phys, `29-44` Fire, `+137` Life, `+16%` All Ele Res, `+27%` Chaos Res, `68%` Mana Regen).
  - **Belt:** `Garrison Belt` (`Heavy Belt`, ilvl 82, `Has 3 Charm Slot` & `25%` Stun Threshold implicits, `+347` Arm, `+177` Life, `+122` Mana, `+36` Str, `+45%` Fire Res, `+45%` Cold Res).
  - **Charms & Flasks:** `Thawing Charm`, `Staunching Charm`, `Amethyst Charm` (`3/3`), `Ultimate Life Flask` (Q20), `Ultimate Mana Flask` (Q20).

---

## Ledger Entry JSON

```json
{
  "slug": "artillery_siege_ballista_pin_tactician",
  "name": "Artillery & Siege Ballista Pin Commander (Mercenary — Tactician)",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/mercenary/tactician/artillery_siege_ballista_pin_tactician.xml",
  "reportPath": "docs/gauntlet/builds/mercenary/tactician/artillery_siege_ballista_pin_tactician_report.md",
  "primarySkill": "Siege Ballista",
  "weaponSetup": "Cumbrous Crossbow (2H)",
  "researchLinks": [
    "https://poe2db.tw/us/Tactician",
    "https://poe2db.tw/us/Cannons,_Ready!",
    "https://poe2db.tw/us/Strategic_Embankments",
    "https://poe2db.tw/us/Suppressing_Fire",
    "https://poe2db.tw/us/Right_Where_We_Want_Them",
    "https://poe2db.tw/us/Artillery_Ballista",
    "https://poe2db.tw/us/Siege_Ballista",
    "https://poe2db.tw/us/Cumbrous_Crossbow",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/builds/tactician",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unparsed_passive: Cannons, Ready!",
    "unparsed_passive: Right Where We Want Them",
    "defence_or_companion_caveat: Deflection",
    "missing_base_flag: Artillery"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 4.8,
        "map_clear_qol": 4.6,
        "sustained_boss_dps": 2.6,
        "survivability_recovery": 3.8,
        "budget_progression": 6.8,
        "pob2_accuracy": 5.6,
        "overall": 4.7
      },
      "sustainedDps": 974.1,
      "burstDps": 974.1,
      "life": 2410,
      "es": 0,
      "maxHits": {
        "phys": 2697,
        "fire": 3951,
        "cold": 2410,
        "lightning": 3130,
        "chaos": 2410
      },
      "resists": {
        "fire": 42,
        "cold": 1,
        "lightning": 26,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.0,
        "map_clear_qol": 7.1,
        "sustained_boss_dps": 6.9,
        "survivability_recovery": 6.6,
        "budget_progression": 7.1,
        "pob2_accuracy": 7.0,
        "overall": 6.95
      },
      "sustainedDps": 45173.5,
      "burstDps": 45173.5,
      "life": 3058,
      "es": 0,
      "maxHits": {
        "phys": 3880,
        "fire": 10921,
        "cold": 10921,
        "lightning": 6648,
        "chaos": 11762
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 57,
        "chaos": 74
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 7.4,
        "survivability_recovery": 7.1,
        "budget_progression": 6.8,
        "pob2_accuracy": 7.3,
        "overall": 7.23
      },
      "sustainedDps": 82471.7,
      "burstDps": 82471.7,
      "life": 3167,
      "es": 0,
      "maxHits": {
        "phys": 4091,
        "fire": 12668,
        "cold": 12181,
        "lightning": 12181,
        "chaos": 12668
      },
      "resists": {
        "fire": 78,
        "cold": 77,
        "lightning": 77,
        "chaos": 75
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
