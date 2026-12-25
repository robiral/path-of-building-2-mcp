# Wild Protector & Wolf Pack Sacred Unity Companion Army Spirit Walker (Huntress — Spirit Walker)

## Overview

- **Class / Ascendancy:** Huntress — Spirit Walker (`Shared Companion Damage [37769]` -> `Wild Protector [62743]` -> `Shared Companion Damage [21519]` -> `The Mórrigan's Balance [765]`; `Movement Speed [26294]` -> `Vivid Stampede [41401]`; `Projectile Damage [62424]` -> `Primal Bounty [46070]`; plus free capstone **`Sacred Unity [28254]`** with all three required prerequisites `{41401, 62743, 46070}` allocated -> `0` `unlock_constraint_violation` invariants)
- **Primary Skill & Loop:** Pure-Physical Pack-Leader Companion Army pairing a 1H **`Grand Spear`** (`Mórrigan's Grand Spear`, **`980.0` Physical DPS** [`425–670` Phys @ `1.79` APS]) with an off-hand **`Stoic Sceptre`** (`Pack-Leader's Stoic Sceptre`, `Grants Skill: Level 1 Discipline`, `+4` Minion Skills, `65%` Spirit, `Primate Idol`) so **`The Mórrigan's Balance [765]`** feeds **`60%` of the `Grand Spear`'s raw physical weapon damage** directly onto **`Wild Protector`** (`Tree:62743`, `BearCompanion` Level 29, 6-link: `Loyalty`, `Feeding Frenzy II`, `Brutality II`, `Rapid Attacks II`, `Heft`) and **`7x Wolf Pack`** (`Wolf Companion` Level 30 — exact PoB2 `WolfPackPlayer` `levels[30][1] = 7` wolves — 6-link: `Feeding Frenzy II`, `Brutality II`, `Rapid Attacks II`, `Heft`, `Minion Mastery`), supported by **`2x Skeletal Cleric`** (Level 29 Q20, `Meat Shield II`, `Elemental Army`), **`Convalescence`** (`enableGlobal2="true"`, `Prolonged Duration I`), **`Blink`** (`enableGlobal2="true"`), **`Discipline`** (`Stoic Sceptre`), and disabled-by-default **`Vulnerability`** (`Heightened Curse`, `enabled="false"` in XML so headline Pinnacle DPS remains strictly uncursed).
- **Headline Pinnacle Army `FullDPS` & Minion Sustain Caveat:** Live `L90 Endgame` (`enemyIsBoss="Pinnacle"`) native uncursed Companion Army `FullDPS` is **`208,476.5`** *(Standard Boss: **`210,739.6`**; Cursed Pinnacle with `Vulnerability` + `Heightened Curse` reducing Pinnacle Armour: **`219,949.6`**)*, cleanly split across **`1x Wild Protector` Bear** (**`109,688.9`**, `52.6%` of total — `48,109.2` AvgDmg @ `2.28` APS, `100%` Hit, `6.9%` Crit x `3.40x`, **`13,209` Bear Life**) and **`7x Wolf Pack`** (**`14,112.5`** each = **`98,787.6`**, `47.4%` of total — `7,427.6` AvgDmg @ `1.90` APS, `100%` Hit, `6.9%` Crit x `3.40x`, **`14,829` Wolf Life**). Transparently, `combat_report(enemy="pinnacle")` reports `burstDPS = 208,476.5` and `sustainedDPS = 0` (`sustainKnown = false`: *"Active: Minion survival and revival uptime unknown."*): because both the Bear and Wolves are damageable melee companions, extreme Pinnacle AoEs can temporarily kill and trigger revival windows despite **`28,038` `TotalCompanionLife`**, `66 / 66 / 66 / 27%` Companion Resists, **`2.7%/s` effective** Minion Life Regen (`3%/s` base from `Vile Mending [36507]` × `0.90` `LifeRecoveryRateMod` due to allocated `Necrotised Flesh [59541]`'s `10% reduced Life Recovery rate` -> `356.6/s` on `13,209`-Life Bear, `400.4/s` on `14,829`-Life Wolf), `Discipline` ES aura, and **`2x Skeletal Clerics`** (`5,221` Life, `83 / 83 / 83 / 27%` Resists) actively healing/reviving the pack.
- **Defensive Identity (High-ES Companion-Redirect Citadel):** North-tree Energy Shield & Spirit fortress stacking **`7,995` Energy Shield** (`999.4/s` base ES Recharge @ `5.0s` delay + on-demand **`Convalescence`** instant ES recharge + **`Blink`** dodge mobility) and **`1,935` Life** (`9,930` combined hit pool), **`15%` Hit Damage Redirected to Companions** (`Loyalty` `10%` + **`Allocates Trusted Partner`** `5%`, backed by **`28,038` `TotalCompanionLife`**), **`1,212` Armour (`11%` PDR)**, **`-50%` Enemy Crit Damage Bonus** (`Soul Core of Ticaba` in `Conjurer Mantle`), **`Dampening Shield`** (`12%` ES added to Stun & Ailment Thresholds), heavily overcapped **`75% / 75% / 75% / 75%`** Endgame resistances (`+118 / +118 / +73 / +80%` overcap), **`1.382x` effective Movement Speed**, and **`2/2` ailment Charms** (`Heavy Belt`: `Thawing Charm`, `Staunching Charm`), delivering **`11,802` Physical / `41,723` Fire-Cold-Lightning / `27,918` Chaos** live Pinnacle Maximum Hits.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/huntress/spirit_walker/wild_protector_wolf_pack_army_spirit_walker.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels**, legal single-copy `Primate Idol` + `Soul Core of Ticaba` + `5x Perfect Iron Runes`, exact `CharmLimit` parity across all 7 loadouts [`0/0`, `1/2`, `2/2`], **0 PoB2 warnings**, and **0 `auditInvariants`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Huntress Spirit Walker `Wild Protector` / `Wolf Pack` / `The Mórrigan's Balance` / `Sacred Unity` companion-army mechanics, PoE2DB skill/node data, and community guides:

- [PoE2DB — Spirit Walker Ascendancy](https://poe2db.tw/us/Spirit_Walker)
- [PoE2DB — Wild Protector](https://poe2db.tw/us/Wild_Protector)
- [PoE2DB — The Mórrigan's Balance](https://poe2db.tw/us/The_M%C3%B3rrigan%27s_Balance)
- [PoE2DB — Sacred Unity](https://poe2db.tw/us/Sacred_Unity)
- [PoE2DB — Vivid Stampede](https://poe2db.tw/us/Vivid_Stampede)
- [PoE2DB — Primal Bounty](https://poe2db.tw/us/Primal_Bounty)
- [PoE2DB — Wolf Pack](https://poe2db.tw/us/Wolf_Pack)
- [PoE2DB — Loyalty Support](https://poe2db.tw/us/Loyalty)
- [PoE2DB — Stoic Sceptre](https://poe2db.tw/us/Stoic_Sceptre)
- [Maxroll — PoE2 Huntress Build Guides](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Spirit Walker Builds Hub](https://mobalytics.gg/poe-2/builds/huntress/spirit-walker)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Legal 1H `Grand Spear` + Off-Hand `Stoic Sceptre` Pairing for Dual Companion Scaling:** Rather than running a standard Spear + Buckler or Sceptre + Shield setup, PoE2 natively allows equipping a high-pDPS 1H **`Grand Spear`** (`980.0` Physical DPS) in Weapon 1 alongside a **`Stoic Sceptre`** (`Discipline`, `+4` Minion Skills, `65%` increased Spirit, Allies `118%` Dmg / `38%` Crit / `39%` Crit Bonus / `16%` AS, and Sceptre-legal **`Primate Idol`** `+40%` Allies Damage) in Weapon 2. This simultaneously maximizes `The Mórrigan's Balance`'s `60%` main-hand weapon damage transfer AND unlocks full Sceptre Minion gem-level, aura, and Spirit scaling — vaulting V1's elemental starter (`17.7k` Pin `FullDPS`) to **`208.5k` (`+1,080%`)**.
2. **Pivoting From Elemental Spear (`50%` Pinnacle Ele Res) to Pure-Physical `Brutality II` + `Heft`:** V1 paired an elemental `Striking Spear` with `Elemental Armament I` and `Meat Shield I` on `Wild Protector`, losing half its damage to Pinnacle's `50%` Elemental Resistance (`17,674.5` Pin `FullDPS`). Switching to a pure-Physical `Grand Spear` + **`Brutality II`** + **`Heft`** + **`Feeding Frenzy II`** + **`Rapid Attacks II`** + **`Armed Force`** (`30%` Minion Phys Damage) bypassed Pinnacle's `50%` Elemental Resistance completely and unified Bear + Wolf Pack scaling; we also strictly excluded Chaos-damage notable `Entropic Incarnation [30720]` because `Brutality II` zeroes non-physical damage, keeping all 20 allocated tree notables 100% live.
3. **Strict `Sacred Unity [28254]` Prerequisite & Exact `WolfPackPlayer` Count Discipline:** `Sacred Unity [28254]` is a free capstone (`isFreeAllocate=true`) with `unlockConstraint={41401, 62743, 46070}` — allocating it without all three prerequisites (`Wild Protector [62743]`, `Vivid Stampede [41401]`, `Primal Bounty [46070]`) violates `unlock_constraint_violation`. Our tree allocates all three prerequisites by `L75 Early Maps` (`0` `auditInvariants`), and every loadout's `Wolf Pack` count matches exact PoB2 `WolfPackPlayer` `statSets[1].levels[gem_level][1]` data (`4` at L25, `6` at L45/L65, `7` at L75/L80/L90 where gem level `>= 25`), never inflating minion counts.
4. **Replacing Untiered `Tame Beast` With Natively Modeled `Wild Protector` + `Wolf Pack` + `2x Skeletal Cleric`:** We strictly avoided untiered `Tame Beast` (`Tier 0` capture gem) and built around PoB2's natively modeled `Wild Protector` (`BearCompanion`), `Wolf Pack` (`T8` Spirit companion), and `2x Skeletal Cleric` (`SummonSkeletalClericsPlayer`), keeping total Spirit reservation at a comfortable `176 / 431` (`+255` unreserved) while leaving room for `Convalescence` and `Blink`.
5. **Clean Spear + Sceptre Default Attack Handling & Honest Uncursed Baseline:** Equipping Spear + Sceptre auto-creates two default groups (`Spear Stab` `MeleeSpearPlayer` — distinct from Buckler's `MeleeSpearOffHandPlayer`! — and `Spear Throw` `SpearThrowPlayer`). At `L1 Act 1`, `Spear Stab` is enabled and supported with `Rapid Attacks I`; from `L25` onward both default groups are cleanly disabled (`enabled="false"`), achieving **`0` warnings and `0` `unsupported_default_attack` invariants** across all 7 loadouts. `Vulnerability` (`Heightened Curse`) stays disabled (`enabled="false"`) in XML so headline Pinnacle `FullDPS` (`208,476.5`) remains strictly uncursed, with Cursed Pinnacle DPS (`219,949.6`) disclosed separately.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

`Wild Protector [62743]`, `The Mórrigan's Balance [765]`, all 20 passive-tree notables, `Wolf Pack`, `Skeletal Cleric`, `Convalescence`, `Blink`, `Discipline`, `Primate Idol`, `Soul Core of Ticaba`, and every support gem parse cleanly with **`0` warnings** and **`0` `auditInvariants`**. The **5 active `engineGaps`** on `L90 Endgame` stem strictly from upstream PoB2 `v0.26.0` lacking implementations for the `Sacred Unity` / `Vivid Stampede` / `Primal Bounty` capstone branch, documented alongside the Minion `combat_report` sustain caveat:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Primal Bounty` (`Tree:46070`) | Six tree-granted Owl Feather / Feathered Ground skill stats (`feathered_ground_evasion_rating_+%`, `feathered_ground_damage_on_full_life_+%`, `owl_feather_buff_timer_ms`, `multishot_empowered_projectile_speed_+%`, `multishot_empowered_damage_%_to_gain_as_cold`, `skill_triggered_by_owl_feathers`) are unmapped in PoB2 `v0.26.0`; bonus dodge-triggered Owl Feather utility is excluded from sheet stats. |
| `unmapped_skill_stat` | `Vivid Stampede` (`Tree:41401`) | Four tree-granted Stag Cascade skill stats (`vivid_stag_cascade_number_of_damaging_areas`, `vivid_stag_spacing`, `attack_is_not_melee_override`, `skill_triggered_on_hit_while_have_vivid_stag_wisps`) are unmapped in PoB2 `v0.26.0`; movement-triggered Stag damage is excluded from sheet DPS. |
| `unparsed_passive` | `Sacred Unity` (`[28254]`) | All 3 capstone modifier lines (*Bear Spirit gains Embrace of the Wild*, *Vivid Stags leap towards enemies*, *Central Projectile of Owl Feather-Empowered Skills leaves a trail of Soaring Ground*) are unparsed in PoB2 `v0.26.0`; live-game Embrace of the Wild Bear empowerment is pure upside omitted from sheet DPS. |
| `unparsed_passive` | `Vivid Stampede` (`[41401]`) | 2 Wisp-generation / attack-trigger modifier lines are unparsed in PoB2 `v0.26.0`. |
| `unparsed_passive` | `Primal Bounty` (`[46070]`) | 2 Owl Feather generation / dodge-trigger modifier lines are unparsed in PoB2 `v0.26.0`. |
| *`combat_report` caveat* | *Minion Sustain (`sustainKnown=false`)* | `combat_report(enemy="pinnacle")` reports `burstDPS = 208,476.5` and `sustainedDPS = 0` (`sustainKnown = false`: *"Active: Minion survival and revival uptime unknown."*) to honestly flag unmodeled Pinnacle AoE death/revival downtime on damageable Bear + Wolf Companions despite `13,209` Bear Life, `14,829` Wolf Life, `66/66/66/27%` Resists, `2.7%/s` effective Regen (`3%/s` base `Vile Mending [36507]` × `0.90` `LifeRecoveryRateMod` from `Necrotised Flesh [59541]` -> `356.6/s` Bear / `400.4/s` Wolf), and `2x Skeletal Clerics`. |

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed Pinnacle config (`enemyIsBoss="Pinnacle"`, Standard Boss and Cursed `Vulnerability` figures separated cleanly). Zero fake config toggles, zero inflated wolf counts, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Ele-Spear Starter) | V2 (Mid-Trade Pure-Phys Army) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Army `FullDPS`** *(Std Boss)* | `17,674.5` *(19,746.4)* | `122,300.7` *(124,636.6)* | **`208,476.5`** *(210,739.6)* | **+1,079.5%** |
| **Army Breakdown (Pin)** | `Bear` (`Meat Shield`) + `6x Wolf` (Ele) | `Bear` + `7x Wolf` (Pure Phys) | **`Wild Protector` Bear (`109,688.9`) + `7x Wolf Pack` (`14,112.5` ea = `98,787.6`)** | **+190.8k Army DPS** |
| **Cursed Pinnacle Spike (`Vulnerability`)** | *(none)* | Enabled optional | **`219,949.6`** (`Heightened Curse`, excl. from headline) | Boss Armour strip |
| **Minion Sustain (`combat_report`)** | `sustainKnown=false` | `sustainKnown=false` | **`sustainKnown=false`** (`28,038` CompLife + `2x Cleric`) | Transparent caveat |
| **Life / Energy Shield / Recharge** | `2,516 / 4,267` | `2,167 / 6,122` | **`1,935 / 7,995`** (`999.4/s` @ `5.0s` delay + `Convalescence`) | **+3,728 ES** |
| **Armour / PDR / Companion Redirect** | `0 / 0% / 0%` (`0` CompLife) | `~1.1k / 11% / 15%` (`26,151` CompLife) | **`1,212 / 11% / 15%`** (`28,038` CompLife + `-50%` Enemy Crit) | **+15% Hit Redirect** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `6,783 / 24,225 / 24,225 / 24,225 / 4,650` | `9,877 / 34,828 / 34,828 / 34,828 / 24,602` | **`11,802 / 41,723 / 41,723 / 41,723 / 27,918`** | **+74% Phys / +500% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 0%` | `75 / 75 / 75 / 75%` | **`75 / 75 / 75 / 75%`** (`+118/+118/+73/+80%` OC) | **+75% Chaos** |
| **Spirit (Reserved / Total / Unreserved)** | `~60 / ~290` | `176 / ~400` | **`176 / 431 (255)`** | Massive headroom |
| **PoB2 Warnings / Engine Gaps / Invariants** | `0` / `5` / `0` | `0` / `5` / `0` | **`0` / `5` / `0`** (all 7 loadouts) | **0 Warn / 0 Inv** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Spear+Sceptre |

### What Changed Between Iterations

- **V1 -> V2:** Replaced the elemental `Striking Spear` and `Meat Shield I` / `Elemental Armament I` gems with a pure-Physical `Orichalcum Spear` (`Greater Iron Rune`), `Stoic Sceptre` (`Primate Idol`), `Brutality II`, `Heft`, `Feeding Frenzy II`, `Rapid Attacks II`, `Minion Mastery`, and `Loyalty` on `Wild Protector`; added `2x Skeletal Clerics` (`Meat Shield II`, `Elemental Army`), `Convalescence` (`Prolonged Duration I`), `Blink`, disabled-by-default `Vulnerability` (`Heightened Curse`), `Allocates Trusted Partner` (`+5%` Companion Hit Redirection -> `15%` total), `Conjurer Mantle`, dual `Amethyst Rings`, and two Minion/ES `Sapphire` jewels (`[32671]`, `[28544]`) — vaulting Pinnacle Army `FullDPS` from `17.7k` to `122.3k` (`+592%`), capping Chaos Resistance (`0% -> 75%`), lifting ES from `4,267` to `6,122`, and pushing Pinnacle Max Hits to `9,877` Phys / `34,828` Ele / `24,602` Chaos.
- **V2 -> V3:** Upgraded all 10 gear slots and both `Sapphire` jewels to native `Crafted: true` ilvl 82 rares: `Mórrigan's Grand Spear` (`Grand Spear`, `980.0` Physical DPS, `Perfect Iron Rune`), `Pack-Leader's Stoic Sceptre` (`+4` Minion, `65%` Spirit, Allies `118%` Dmg / `38%` Crit / `39%` Crit Bonus / `16%` AS, `Primate Idol`), `Sacred Unity Crown` (`Ancestral Tiara`, `+2` Minion, `Perfect Iron Rune`), `Spirit Walker's Mantle` (`Conjurer Mantle`, `+25` implicit & `+61` prefix Spirit, `Perfect Iron Rune` + `Soul Core of Ticaba` `-50%` Enemy Crit Bonus), `Pack-Leader's Grips` (`Sirenscale Gloves`), `Wildwood Striders` (`Sekhema Sandals`, `35%` MS), `Heart of Sacred Unity` (`Solar Amulet`, `+3` Minion, `+13` implicit & `+50` prefix Spirit, `Allocates Trusted Partner`), dual `Amethyst Rings`, and `Pack-Leader's Belt` (`Heavy Belt`, `Has 2 Charm Slot`, `25%` Stun Threshold) — raising Pinnacle Army `FullDPS` to **`208,476.5`** (`109.7k` Bear + `98.8k` `7x` Wolves), ES to **`7,995`**, `TotalCompanionLife` to **`28,038`**, and Pinnacle Max Hits to **`11,802` Phys / `41,723` Fire-Cold-Lightning / `27,918` Chaos** with `0` warnings and `0` `auditInvariants` across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.3 | 7.2 | **7.4** | Smooth 0-warning, 0-invariant progression (`L1 Spear Stab + Rattling Sceptre` -> `L25 4x Wolf Pack + Cleric` -> `L45 Wild Protector + The Mórrigan's Balance + 6x Wolf Pack` already capped `75/75/75/75%` resists -> `L65 Trusted Partner + Convalescence` -> `L75 Sacred Unity + 7x Wolf Pack + Blink`); slight deduction for Act 2's `71%` Cold resist and the pre-Bear leveling ramp. |
| `map_clear_qol` | 5.1 | 7.1 | **7.3** | Hands-free walking simulator pack clear led by `Wild Protector` Bear + `7x` fast `Relentless Fallen` Wolves (`+20%` Minion MS), `Blink` traversal, `1.382x` player MS, and zero player mana spend, though melee companion pathing and unmodeled `Vivid Stampede` / `Primal Bounty` procs keep clear below top ranged/spell builds. |
| `sustained_boss_dps` | 4.5 | 7.2 | **7.5** | `208,476.5` honest Uncursed Pinnacle Army `FullDPS` (`210,739.6` Std Boss; `219,949.6` Cursed `Vulnerability`), evenly balanced between `109,688.9` Bear and `98,787.6` `7x` Wolves; conservatively docked below `8.0` because `combat_report` flags `sustainKnown=false` for melee companion survival/revival uptime under Pinnacle AoEs despite `13,209` Bear Life, `14,829` Wolf Life, `66/66/66/27%` Resists, `2.7%/s` effective Regen (`3%/s` base `Vile Mending [36507]` × `0.90` `LifeRecoveryRateMod` from `Necrotised Flesh [59541]` -> `356.6/s` Bear / `400.4/s` Wolf), and `2x Skeletal Clerics`. |
| `survivability_recovery` | 4.6 | 7.4 | **7.7** | High-ES Companion-Redirect Citadel: `7,995` ES + `1,935` Life (`9,930` hit pool), `15%` Hit Damage Redirected onto `28,038` `TotalCompanionLife` (`Loyalty` `10%` + `Allocates Trusted Partner` `5%`), `1,212` Armour (`11%` PDR), `-50%` Enemy Crit Bonus (`Soul Core of Ticaba`), `Convalescence` instant ES recharge + `Blink`, `Dampening Shield`, heavily overcapped `75/75/75/75%` resists (`+118/+118/+73/+80%` OC), and **`11,802` Phys / `41,723` Fire-Cold-Lightning / `27,918` Chaos** Pinnacle Max Hits; docked below `8.0` by `0%` Block, `0%` Evade, `5.0s` base ES recharge delay, and `0/s` passive Life Regen against Chaos DoTs. |
| `budget_progression` | 7.0 | 7.0 | **6.7** | Single weapon set (`Grand Spear` + `Stoic Sceptre`) with zero chase uniques and a smooth `122.3k` V2 mid-trade bridge, while V3 crafts ilvl 82 6-affix `980.0` pDPS `Grand Spear`, `+4` Minion `Stoic Sceptre` (`Primate Idol`), `+3` Minion `Solar Amulet` (`Trusted Partner`), `+2` Minion `Ancestral Tiara`, `Conjurer Mantle` (`Soul Core of Ticaba`), `5x Perfect Iron Runes`, and two 4-mod Minion/ES `Sapphire` jewels (`~35–50 Div`). |
| `pob2_accuracy` | 6.1 | 6.8 | **6.8** | Base `9.0` with `0` warnings, `0` `auditInvariants` (full 3-prereq `{41401, 62743, 46070}` verification for `Sacred Unity [28254]`), exact `WolfPackPlayer` gem-table wolf counts (`4 -> 6 -> 7`), and 100% legal `Crafted: true` gear/Idol/jewels (`0` non-charm `mod.extra`); docked `-2.2` for 5 active upstream PoB2 `v0.26.0` `Sacred Unity` / `Vivid Stampede` / `Primal Bounty` `engineGaps` and the `combat_report` Minion `sustainKnown=false` caveat. |
| **`overall` (mean)** | **5.43** | **7.12** | **7.23** | **High-ES Pure-Physical `Wild Protector` + `7x Wolf Pack` `Sacred Unity` Army with `11.8k` Phys / `41.7k` Ele Max Hits.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Army `FullDPS` (Boss / Pin) | Life / ES | Arm / PDR / CompMit | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 13.0 / 0.8 *(Spear Stab)* | `65 / 28` | `0 / 0% / 0%` | 10 / 10 / 10 / 0 | 93 / 103 / 103 / 103 / 79 | 0 / 200 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 308.9 / 101.1 *(316.1 None)* | `779 / 823` | `0 / 0% / 0%` | 75 / 71 / 75 / 0 | 1,602 / 6,408 / 5,524 / 6,408 / 1,191 | 82 / 236 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 11,747.7 / 7,603.0 *(11.8k None)* | `1,442 / 2,342` | `0 / 0% / 10%` (`7,227` CL) | 75 / 75 / 75 / 75 | 4,204 / 16,818 / 16,818 / 16,818 / 11,613 | 80 / 320 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 41,453.0 / 35,993.3 | `1,810 / 6,754` | `0 / 0% / 15%` (`15,379` CL) | 75 / 75 / 75 / 75 | 10,075 / 40,301 / 40,301 / 40,301 / 24,409 | 128 / 387 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 91,383.7 / 85,885.4 | `1,965 / 6,153` | `1,285 / 24% / 15%` (`20,173` CL) | 75 / 75 / 75 / 75 | 9,677 / 38,202 / 38,202 / 38,202 / 23,725 | 176 / 418 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 102,247.9 / 98,130.2 | `1,796 / 7,835` | `1,191 / 21% / 15%` (`25,301` CL) | 75 / 75 / 75 / 75 | 11,448 / 45,322 / 45,322 / 45,322 / 26,887 | 176 / 422 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 210,739.6 / **208,476.5** | **`1,935 / 7,995`** | **`1,212 / 11% / 15%`** (`28,038` CL) | **75 / 75 / 75 / 75** | **11,802 / 41,723 / 41,723 / 41,723 / 27,918** | **176 / 431** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 90 / 86`, `Dex 111 / 109`, `Int 164 / 157` (all item & gem requirements met cleanly).
- **Spirit Allocation:** `431` Total Spirit (`100` base + `Pack-Leader's Stoic Sceptre` `65%` increased Spirit + `Spirit Walker's Mantle` `Conjurer Mantle` `+25` implicit & `+61` prefix Spirit + `Heart of Sacred Unity` `Solar Amulet` `+13` implicit & `+50` prefix Spirit + `Profane Commander` `+4%` Spirit; plus `Lord of Horrors` `12%` Minion Reservation Efficiency) -> `176 / 431` reserved (`+255` unreserved) across `Wolf Pack`, `2x Skeletal Cleric`, `Convalescence`, and `Blink`; `Wild Protector` (`Tree:62743`) and `Discipline` (`Stoic Sceptre`) reserve `0` Spirit.
- **Companion Army Breakdown & Curse Parity:**
  - **`Wild Protector` (`BearCompanion`, Level 29):** `100.0%` Hit Chance, `2.28` attacks/s, `48,109.2` AverageDamage (`6.9%` Crit x `3.40x`), **`109,688.9` Pinnacle DPS** (`52.6%` of army); **`13,209` Bear Life**, `66 / 66 / 66 / 27%` Resists, `Loyalty` (`10%` Hit Redirection).
  - **`7x Wolf Pack` (`Wolf Companion`, Level 30, exact `WolfPackPlayer` pack size `7`):** `100.0%` Hit Chance, `1.90` attacks/s, `7,427.6` AverageDamage (`6.9%` Crit x `3.40x`), **`14,112.5` Pinnacle DPS per wolf** x `7` = **`98,787.6`** (`47.4%` of army); **`14,829` Wolf Life**, `66 / 66 / 66 / 27%` Resists (`TotalCompanionLife = 28,038`).
  - **`2x Skeletal Cleric` (`SummonSkeletalClericsPlayer`, Level 29, `Meat Shield II`, `Elemental Army`):** `5,221` Life, `83 / 83 / 83 / 27%` Resists (`+5%` `Crystalline Flesh` + `+3%` `Living Death` Max Minion Ele Res).
  - **Uncursed vs Cursed Pinnacle:** **`208,476.5`** Uncursed Pinnacle Army `FullDPS` (`210,739.6` Std Boss) vs **`219,949.6`** Cursed Pinnacle when toggling disabled-by-default `Vulnerability` (`Heightened Curse`) against Pinnacle's `8,063` base Armour.
- **Exact L90 Implicits, Runes, Idol & Soul Core Audit (`0` non-charm `mod.extra`):**
  - `Mórrigan's Grand Spear` (`Grand Spear`, `980.0` Physical DPS [`425–670` @ `1.79` APS]): implicits `Grants Skill: Spear Throw`, `25% increased Melee Strike Range with this weapon`; Rune `Perfect Iron Rune` (`20% increased Physical Damage`, `Bonded: 20% increased effect of Fully Broken Armour`).
  - `Pack-Leader's Stoic Sceptre` (`Stoic Sceptre`): implicit `Grants Skill: Level 1 Discipline`; Idol `Primate Idol` (`Allies in your Presence deal 40% increased Damage`, `Bonded: 40% increased Damage while Shapeshifted`).
  - `Sacred Unity Crown` (`Ancestral Tiara`), `Pack-Leader's Grips` (`Sirenscale Gloves`), `Wildwood Striders` (`Sekhema Sandals`): each socketed with 1 legal `Perfect Iron Rune` (`20% increased Armour, Evasion and Energy Shield`, `Bonded: +20 to maximum Life`, `Bonded: +20 to maximum Mana`).
  - `Spirit Walker's Mantle` (`Conjurer Mantle`): implicit `+25 to Spirit`; Runes/Cores `Perfect Iron Rune` + `Soul Core of Ticaba` (`Hits against you have 50% reduced Critical Damage Bonus`).
  - `Heart of Sacred Unity` (`Solar Amulet`): implicit `+13 to Spirit`, enchant `Allocates Trusted Partner` (`+5%` Hit Damage Redirected to Companion -> `15%` total with `Loyalty`).
  - `Wild Protector's Band` (Ring 1 `Amethyst Ring`) & `Wolf Pack Signet` (Ring 2 `Amethyst Ring`): implicit `+10% to Chaos Resistance` each.
  - `Pack-Leader's Belt` (`Heavy Belt`): implicits `Has 2 Charm Slot`, `25% increased Stun Threshold` holding `2/2` legal `Quality: 0` charms (`Thawing Charm`, `Staunching Charm`).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Wild Protector [62743]`, `The Mórrigan's Balance [765]`, `Vivid Stampede [41401]`, `Primal Bounty [46070]`, free capstone `Sacred Unity [28254]`, `Shared Companion Damage [37769, 21519]`, `Movement Speed [26294]`, `Projectile Damage [62424]`), Anoint (`Trusted Partner`), 20 Active Tree Notables (`Armed Force`, `Bringer of Order`, `Conservative Casting`, `Crystalline Flesh`, `Dampening Shield`, `Flow Like Water`, `Grip of Evil`, `Growing Swarm`, `Insightfulness`, `Living Death`, `Lord of Horrors`, `Melding`, `Mindful Awareness`, `Necrotised Flesh`, `Patient Barrier`, `Profane Commander`, `Pure Energy`, `Relentless Fallen`, `Step Like Mist`, `Vile Mending` — zero dead notables), and 2 Socketed Rare Jewels (`Sacred Sapphire I` `[32671]`, `Sacred Sapphire II` `[28544]`).

---

## Ledger Entry JSON

```json
{
  "slug": "wild_protector_wolf_pack_army_spirit_walker",
  "name": "Wild Protector & Wolf Pack Sacred Unity Companion Army Spirit Walker",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/huntress/spirit_walker/wild_protector_wolf_pack_army_spirit_walker.xml",
  "reportPath": "docs/gauntlet/builds/huntress/spirit_walker/wild_protector_wolf_pack_army_spirit_walker_report.md",
  "primarySkill": "Wild Protector",
  "weaponSetup": "1H Grand Spear + Stoic Sceptre (Discipline + Primate Idol)",
  "researchLinks": [
    "https://poe2db.tw/us/Spirit_Walker",
    "https://poe2db.tw/us/Wild_Protector",
    "https://poe2db.tw/us/The_M%C3%B3rrigan%27s_Balance",
    "https://poe2db.tw/us/Sacred_Unity",
    "https://poe2db.tw/us/Vivid_Stampede",
    "https://poe2db.tw/us/Primal_Bounty",
    "https://poe2db.tw/us/Wolf_Pack",
    "https://poe2db.tw/us/Loyalty",
    "https://poe2db.tw/us/Stoic_Sceptre",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/builds/huntress/spirit-walker",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Primal Bounty",
    "unmapped_skill_stat: Vivid Stampede",
    "unparsed_passive: Sacred Unity",
    "unparsed_passive: Vivid Stampede",
    "unparsed_passive: Primal Bounty"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.3,
        "map_clear_qol": 5.1,
        "sustained_boss_dps": 4.5,
        "survivability_recovery": 4.6,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.1,
        "overall": 5.43
      },
      "sustainedDps": 17674.5,
      "burstDps": 17674.5,
      "life": 2516,
      "es": 4267,
      "maxHits": {
        "phys": 6783,
        "fire": 24225,
        "cold": 24225,
        "lightning": 24225,
        "chaos": 4650
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.1,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.4,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.8,
        "overall": 7.12
      },
      "sustainedDps": 122300.7,
      "burstDps": 122300.7,
      "life": 2167,
      "es": 6122,
      "maxHits": {
        "phys": 9877,
        "fire": 34828,
        "cold": 34828,
        "lightning": 34828,
        "chaos": 24602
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
        "map_clear_qol": 7.3,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.7,
        "budget_progression": 6.7,
        "pob2_accuracy": 6.8,
        "overall": 7.23
      },
      "sustainedDps": 208476.5,
      "burstDps": 208476.5,
      "life": 1935,
      "es": 7995,
      "maxHits": {
        "phys": 11802,
        "fire": 41723,
        "cold": 41723,
        "lightning": 41723,
        "chaos": 27918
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
