# Primal Strikes & Wild Protector Idolatry Spear-Buckler Spirit Walker (Huntress — Spirit Walker)

## Overview

- **Class / Ascendancy:** Huntress — Spirit Walker (`Shared Companion Damage [37769]` -> `Wild Protector [62743]` -> `Shared Companion Damage [21519]` -> `The Mórrigan's Balance [765]`; `Spirit [5733]` -> `Idolatry [56489]`; `Companion Life and Area [45228]` + `Movement Speed [26294]` — all 8 allocated ascendancy points 100% natively parsed in PoB2 `v0.26.0`)
- **Primary Skill & Loop:** Physical/Lightning-Converted (`40%` Phys-to-Lightning on `Normal Strikes`, `+60%` -> `100%` on `Spirits`, `+20%` -> `60%` on `Final Strike`) 1H `Temple Spear` + `Desert Buckler` **`Primal Strikes`** (Level 20 Q20 scaled to **Level 29** via `+4` Melee Skills `Stormcaller's Temple Spear`, `+3` Melee Skills `Spirit Walker's Talisman` `Solar Amulet`, and `+2` Melee Skills `Primal Strike Wraps` `Secured Wraps`; 6-link: `Elemental Armament II`, `Lightning Attunement`, `Close Combat II`, `Concentrated Area`, `Rapid Attacks II`) paired with ranged-clear **`Lightning Spear`** (5-link: `Elemental Armament II`, `Lightning Attunement`, `Rapid Attacks II`, `Lightning Exposure`, `includeInFullDPS="false"` — **`52,427.6`** CombinedDPS screen-clearing spear throw), **`Wild Protector`** (`Tree:62743`, `BearCompanion` 6-link: `Loyalty`, `Feeding Frenzy II`, `Elemental Armament II`, `Rapid Attacks II`, `Heft`, `includeInFullDPS="false"` — **`19,456.6`** Pinnacle DPS & `3,320` Bear Life), **`Wolf Pack`** (Level 20 Q0, 4-link: `Feeding Frenzy II`, `Elemental Armament II`, `Rapid Attacks II`, `includeInFullDPS="false"` — `1,699.3`/wolf across 6 wolves & `3,479` Wolf Life), **`Wind Dancer`** (`Clarity II`, `Precision II`), **`Herald of Thunder`** (`Elemental Armament II`, `Lightning Attunement`), **`Convalescence`** (`enableGlobal2="true"`, `Prolonged Duration I` — instant ES recharge on demand), and disabled-by-default **`Elemental Weakness`** (`enabled="false"`, `Heightened Curse` — kept disabled in XML so headline Pinnacle DPS remains strictly uncursed).
- **Two-Way Companion-Player Synergy (`Idolatry` + `Inspiring Ally` + `The Mórrigan's Balance`):** Rather than splitting scaling between player attacks and companions, **`Inspiring Ally [16150]`** (*Increases and Reductions to Companion Damage also apply to you*) mirrors **`Idolatry [56489]`** (`6` clean socketed Idols = **`+60%` increased Companion Damage** + **`+12%` Skill Reservation Efficiency**), `Shared Companion Damage` (`+20%`), Companion Damage tree nodes (`+60%` across `39495`, `39986`, `46386`, `57933`, `34702`), and both `Idolater's Emerald` jewels (`+17%` each = `+34%`) directly onto the player's `Primal Strikes` and `Lightning Spear` hits, while **`The Mórrigan's Balance [765]`** feeds **`60%`** of `Stormcaller's Temple Spear`'s attack damage straight onto `Wild Protector` (`BearCompanion`) and `Wolf Pack`. Meanwhile, `Idol of Eeshta` (`15%` Cost Efficiency), `Conservative Casting` (`20%` Mana Regen + `15%` Mana Cost Efficiency), `Open Mind` (`25%`), `Step Like Mist` (`15%`), `Flow State` (`15%`), `Insightfulness` (`12%`), `Clarity II`, `Stormbound Mnemonic Loop` (`Mnemonic Ring`, `5%` Max Mana implicit + `68%` Mana Regen), `Tempest Spirit Ring` (`68%` Mana Regen), and `Spirit Walker's Talisman` (`68%` Mana Regen) deliver **`312.2/s` passive Mana Regeneration** (`0/s` Mana degen) against **`264.8/s` continuous `Primal Strikes` Mana cost** (`73` Mana at `3.63` attacks/s) for **`+47.4/s` net passive Mana surplus (`100.0%` unconditional sustain, zero flasks, `0` `LifeCost`)**.
- **Defensive Identity (6-Idol EV/ES Buckler Hybrid + `Loyalty` Companion Mitigation):** Layered **`2,686` Life + `2,840` Energy Shield** (`5,526` pool), **`3,700` Evasion (`29%` Evade)**, **`30%` Buckler Block** (`Spiritguard Buckler` `Desert Buckler` + `Idol of Silk` `+15%` Block while Companion in Presence), **`10%` Hit Damage Redirected to Companion** (`Loyalty` backed by **`6,799` `TotalCompanionLife`** across Bear + Wolf Pack), **`5%` Physical Damage Taken as Random Element** (`Catalysis`), overcapped **`77% / 77% / 77% / 75%`** Endgame resistances (`+2%` all Max Ele Res on `Spiritguard Buckler`, `+47 / +2 / +47 / +43%` overcap after `-20%` `Idol of the Sycophant` and `-4%` non-Idol Boots Rune penalty), **`Convalescence`** instant ES recharge (`355.0/s` base recharge @ `4.0s` delay), **`Dampening Shield`** ES-to-Stun/Ailment threshold, **`1.455x` effective Movement Speed**, and **`3/3` ailment Charms** (`Wildwood Heavy Belt` `Has 2 Charm Slot` + `Idol of Maxarius` `+1 Charm Slot` = `CharmLimit 3` with `Thawing`, `Staunching`, and `Amethyst` Charms) delivering **`6,374` Physical / `23,615` Fire-Cold-Lightning / `18,249` Chaos** live Pinnacle Maximum Hits.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/huntress/spirit_walker/primal_strikes_idolatry_buckler_spirit_walker.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels**, 6 verified `mod.extra`-clean Idols + legal `Perfect Iron Rune` on Boots, exact `CharmLimit` parity across all 7 loadouts [`0/0`, `1/2`, `2/2`, `3/3`], **0 PoB2 warnings**, **0 `engineGaps`**, and **0 `auditInvariants`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Huntress Spirit Walker `Primal Strikes` / `Lightning Spear` companion-hybrid mechanics, PoE2DB node/skill verification, and community build showcases:

- [PoE2DB — Spirit Walker Ascendancy](https://poe2db.tw/us/Spirit_Walker)
- [PoE2DB — Wild Protector](https://poe2db.tw/us/Wild_Protector)
- [PoE2DB — The Mórrigan's Balance](https://poe2db.tw/us/The_M%C3%B3rrigan%27s_Balance)
- [PoE2DB — Idolatry](https://poe2db.tw/us/Idolatry)
- [PoE2DB — Primal Strikes](https://poe2db.tw/us/Primal_Strikes)
- [PoE2DB — Lightning Spear](https://poe2db.tw/us/Lightning_Spear)
- [PoE2DB — Wolf Pack](https://poe2db.tw/us/Wolf_Pack)
- [PoE2DB — Loyalty Support](https://poe2db.tw/us/Loyalty)
- [Maxroll — PoE2 Huntress Build Guides](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Spirit Walker Builds Hub](https://mobalytics.gg/poe2/builds/huntress/spirit-walker)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Pivoting From Unparsed `Vivid Stampede` + Suboptimal `Elemental Focus` to 100%-Parsed `Idolatry` + `Inspiring Ally`:** Naive V1 spent points on `Vivid Stampede [41401]` (triggering 2 `engineGaps`) and socketed `Elemental Focus` on `Primal Strikes` (all three `PrimalStrikesPlayer` statSets carry innate `never_shock`, so `Primal Strikes` cannot inflict Shock while `Lightning Spear` / `Herald of Thunder` apply Shock for `Final Strike` to consume; `Elemental Focus` only blocks minor Ignite from `Idol of the Sycophant` and is outperformed by `Close Combat II` / `Concentrated Area` / `Rapid Attacks II`), landing at just `11,834.2` Uncursed Pinnacle sustained DPS with `0%` Chaos Resistance. Replacing `Elemental Focus` with `Elemental Armament II`, `Lightning Attunement`, `Close Combat II`, `Concentrated Area`, and `Rapid Attacks II`, routing **`Idolatry [56489]`** + **`Inspiring Ally [16150]`** + **`Coming Calamity [28044]`** (`40%` Lightning Damage with `Herald of Thunder`), and anointing **`Allocates Lightning Rod`** (`30%` Lucky Lightning Hits) vaulted Uncursed Pinnacle sustained DPS to **`107,088.6`** (`+804.9%`, **`134,001.8`** Native `CombinedDPS` with Bear Companion in Presence) while reaching **`0` `engineGaps`**.
2. **Physical + Flat-Lightning `Temple Spear` Dominance Over Pure Tri-Elemental Spears:** Live PoB2 benchmarking of `Temple Spear` (`+20` Spirit implicit, clean `0` `mod.extra`) proved that crafting `178% increased Physical Damage` + `Adds 38 to 64 Physical Damage` + `Adds 11 to 231 Lightning Damage` (`123.4k` baseline test) beat pure Tri-Elemental (`105.8k`) and `Phys% + Flat Light + WED` (`107.8k`) by `+14–16%` because `Primal Strikes` `statSets[1]` (`Normal Strikes`) converts **`40%`** of Physical damage to Lightning (leaving `60%` Physical; `Spirits` adds `+60%` for `100%` and `Final Strike` adds `+20%` for `60%`), letting converted + flat Lightning inherit our full **`54%` Lightning Penetration** against Pinnacle's `50%` Elemental Resistance while feeding high raw Physical + Lightning attack damage to `Wild Protector` and `Wolf Pack` via `The Mórrigan's Balance`.
3. **Strict Clean-Idol Verification (`0` Non-Charm `mod.extra` & ZERO Clean Boots Idols):** Live `Item` parsing of all 31 PoB2 `v0.26.0` Idols confirmed that many Idols carry unparsed `Bonded:` lines (and **zero** clean Boots Idols exist: `Idol of Grold`, `Idol of Oak`, and `Idol of Yeena` all emit `mod.extra`). We strictly socketed **6 verified clean Idols** (`Idol of the Sycophant` Spear, `Idol of Silk` Buckler, `Idol of Eeshta` Helmet, `Idol of Maxarius` + `Panther Idol` Body Armour, `Idol of Sirrius` Gloves) plus a legal `Perfect Iron Rune` on Boots, cleanly overcapping both `Idol of the Sycophant`'s `-20%` and `Idolatry`'s `-4%` non-Idol resistance penalties to `77 / 77 / 77 / 75%` (`+47 / +2 / +47 / +43%` overcap).
4. **Eliminating Accidental `Stacking Toxins` Transit & Securing Both Emerald Sockets (`31683`, `32671`):** Our Step 4 live tree audit initially caught the shortest-path router passing through dead Poison notable `Stacking Toxins [63759]` to reach Jewel Socket `[33989]`. Rerouting Jewel Socket 2 to `[32671]` (1 point directly off `Conservative Casting [34300]`) eliminated `Stacking Toxins` completely, kept **all 24 active tree notables 100% live**, and activated both 4-mod `Idolater's Emerald` jewels (`+34%` Crit Multi, `+8%` Attack Speed, `+34%` Companion Damage mirrored via `Inspiring Ally`, `+9%` Lightning Pen, `+12%` Spear Damage).
5. **Clean Spear + Buckler Default Attack Handling & Honest Uncursed Baseline:** Equipping Spear + Buckler auto-creates three default groups (`Spear Stab` `MeleeSpearOffHandPlayer`, `Spear Throw` `SpearThrowPlayer`, and `Parry` `ParryPlayer`). At `L1 Act 1`, `Spear Stab` is enabled and supported with `Rapid Attacks I` while `Spear Throw`/`Parry` are disabled; from `L25` onward all three default groups are cleanly disabled (`enabled="false"`), achieving **`0` warnings and `0` `unsupported_default_attack` invariants** across all 7 loadouts. `Elemental Weakness` (`Heightened Curse`) stays disabled (`enabled="false"`) in XML so headline Pinnacle DPS remains strictly uncursed (`107,088.6` `combat_report` / `134,001.8` Native `CombinedDPS`), with Cursed Pinnacle DPS (`153,124.2` at `-15%` enemy Elemental Res: `50% - 25%` `Primal Strikes` Exposure `- 40%` `Elemental Weakness + Heightened Curse`) disclosed separately.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 8 Spirit Walker ascendancy points, all 24 active passive-tree notables, `Primal Strikes`, `Lightning Spear`, `Wild Protector` (`BearCompanion`), `Wolf Pack` (`quality="0"`), `Wind Dancer`, `Herald of Thunder`, `Convalescence`, all 6 clean Idols, and every support gem parse 100% cleanly in PoB2 `v0.26.0` — yielding **`0` `engineGaps`** and **`0` `auditInvariants`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| *(None — `0` active `engineGaps`)* | `L90 Endgame` | `0` `unparsed_passive`, `0` `unmapped_skill_stat`, `0` `empty_base_flags`, `0` `penetration_floor_caveat`, `0` `defence_or_companion_caveat` (`multiplierNearbyAlly=1` reflects active `BearCompanion` & `Wolf Pack`, `0` `Deflection` rating inflation). |

*(Transparency notes: (1) `combat_report(enemy="pinnacle")` conservatively excludes `Wild Protector` as an unmaintained companion buff, reducing `Primal Strikes` from `134,001.8` Native `CombinedDPS` [with Bear Companion in Presence] to **`107,088.6`** headline sustained DPS — we anchor all headline reporting and grading strictly on the conservative `107,088.6` figure; (2) secondary `Lightning Spear` [`52,427.6`], `Wild Protector` Bear [`19,456.6`], `Wolf Pack` [`1,699.3`/wolf], `Primal Strikes` Spirits/Final Strike bonus procs, and Shock magnitude [applied by `Lightning Spear` / `Herald of Thunder`, since `Primal Strikes` carries innate `never_shock`] are excluded from headline `FullDPS`.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with Standard Boss, Native `CombinedDPS` with Companion in Presence, Cursed `Elemental Weakness`, and secondary `Lightning Spear` / `Wild Protector` / `Wolf Pack` figures separated cleanly). Zero fake config toggles, zero unchecked Shock/charge checkboxes, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Starter) | V2 (Mid-Trade `Idolatry`) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Primal Strikes`)** *(Std Boss)* | `11,834.2` *(12,293.1)* | `81,444.6` *(82,504.5)* | **`107,088.6`** *(108,419.4)* | **+804.9%** |
| **Native `CombinedDPS` w/ Bear in Presence** *(Cursed Pin)* | `14,427.3` *(none)* | `102,003.6` *(opt)* | **`134,001.8`** *(153,124.2 Cursed `Ele Weak`)* | **+828.8%** |
| **Secondary Skills (Excl. from `FullDPS`)** | `Wind Dancer` only | `Lightning Spear` + `Bear` + `Wolf Pack` | **`Lightning Spear` `52,427.6` \| `Bear` `19,456.6` \| `Wolf` `1,699.3` ea** | Full hybrid kit |
| **Sustained Uptime (Passive Mana)** | `100.0%` (`185.5/s` vs `116.8/s`) | `100.0%` (`281.1/s` vs `236.1/s`, `+45.0/s`) | **`100.0%`** (`312.2/s` vs `264.8/s`, **`+47.4/s` net**, `0/s` degen) | **100% Unconditional** |
| **Attack Speed / Crit / AvgDmg** | `1.95/s` / `8.2%` x `2.00` / `7,399` | `3.47/s` / `8.15%` x `2.32` / `29,360.0` | **`3.63/s` / `8.25%` x `2.34` / `36,905.8`** | **+86% APS / +399% Hit** |
| **Life / Energy Shield / Evasion / Block** | `2,780 / 961 / 2,410 / 26%` | `2,624 / 2,653 / 3,342 (27%) / 29%` | **`2,686 / 2,840 / 3,700 (29%) / 30%`** (`6,799` CompLife, `10%` Mit) | **+1,879 ES + Loyalty** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,884 / 13,856 / 13,856 / 13,856 / 3,261` | `6,049 / 13,326 / 13,326 / 20,940 / 18,289` | **`6,374 / 23,615 / 23,615 / 23,615 / 18,249`** | **+64% Phys / +460% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `76 / 76 / 76 / 0%` | `59 / 59 / 75 / 76%` *(pre-ilvl82 Sycophant dip)* | **`77 / 77 / 77 / 75%`** (`+47 / +2 / +47 / +43%` OC) | **+75% Chaos / +2% Max Ele** |
| **Spirit (Reserved / Total / Unreserved)** | `70 / 150 (80)` | `166 / 192 (26)` | **`166 / 193 (27)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps / Invariants** | `0` / `2` / `0` | `0` / `0` / `0` | **`0` / `0` / `0`** (all 7 loadouts) | **Spotless** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Spear+Buckler |

### What Changed Between Iterations

- **V1 -> V2:** Replaced unparsed `Vivid Stampede` with **`Idolatry [56489]`** + 6 verified clean Idols (`Idol of the Sycophant`, `Idol of Silk`, `Idol of Eeshta`, `Idol of Maxarius`, `Panther Idol`, `Idol of Sirrius`) feeding **`Inspiring Ally [16150]`**; replaced suboptimal `Elemental Focus` (which only blocks minor `Idol of the Sycophant` Ignite — `Primal Strikes` carries innate `never_shock`, while `Lightning Spear` / `Herald of Thunder` apply Shock for `Final Strike` to consume — and is outperformed by `Close Combat II` / `Concentrated Area` / `Rapid Attacks II`) and rebuilt `Primal Strikes` 6-link (`Elemental Armament II`, `Lightning Attunement`, `Close Combat II`, `Concentrated Area`, `Rapid Attacks II`); linked `Loyalty` onto `Wild Protector`, added `Lightning Spear` 5L clear, `Herald of Thunder`, `Wolf Pack`, and `Convalescence`, anointed `Allocates Lightning Rod`, and upgraded to ilvl 76 mid-trade gear (`Striking Spear`, `Ancient Buckler`, `Ancestral Tiara`, `Falconer's Jacket`, `Mnemonic Ring`, `Amethyst Ring`, 2x `Emerald` jewels) — jumping Pinnacle sustained DPS from `11.8k` to `81.4k` (`+588%`) and Chaos Resistance from `0%` to `76%`, though `Idol of the Sycophant`'s `-20%` Elemental Resistance penalty left Fire/Cold at `59%` on mid-trade rolls.
- **V2 -> V3:** Upgraded all 10 gear slots and both Emeralds (`[31683]`, `[32671]`) to native `Crafted: true` ilvl 82 rares: `Stormcaller's Temple Spear` (`+20` Spirit, `178%` Phys + `38–64` Phys + `11–231` Light, `+4` Melee, `28%` AS, `65%` Crit, `Idol of the Sycophant`), `Spiritguard Buckler` (`Desert Buckler`, `+2%` all Max Ele Res, `30%` Block, `Idol of Silk`), `Idolater's Crown` (`Ancestral Tiara`, `Idol of Eeshta`), `Wildwood Falconer Coat` (`Falconer's Jacket`, `Idol of Maxarius` + `Panther Idol`), `Primal Strike Wraps` (`Secured Wraps`, `+2` Melee, `16%` AS, `Idol of Sirrius`), `Windstep Boots` (`Daggerfoot Shoes`, `35%` MS, `Perfect Iron Rune`), `Spirit Walker's Talisman` (`Solar Amulet`, `+3` Melee, `+50` Spirit, `Allocates Lightning Rod`), `Stormbound Mnemonic Loop` + `Tempest Spirit Ring`, and `Wildwood Heavy Belt` (`Has 2 Charm Slot`, `+1` from `Idol of Maxarius` = `3/3` Charms) — capping all four resists at **`77 / 77 / 77 / 75%`** (`+47 / +2 / +47 / +43%` OC), lifting Uncursed Pinnacle sustained DPS to **`107,088.6`** (`134,001.8` Native `CombinedDPS` w/ Bear in Presence), and pushing Pinnacle Max Hits to **`6,374` Phys / `23,615` Ele / `18,249` Chaos** with `0` warnings, `0` `engineGaps`, and `0` `auditInvariants` across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.2 | 7.2 | **7.5** | Smooth 0-warning, 0-invariant progression (`L1 Lightning Spear + Spear Stab` -> `L25 Primal Strikes + Wind Dancer` at `75/75/75/0%` res -> `L45 Wild Protector + The Mórrigan's Balance + Herald of Thunder` -> `L65 Idolatry + 6 clean Idols + capped 75/75/75/75% res`) with `100%` passive sustain from L25 onward and legal belt+Idol Charms (`0/0 -> 1/2 -> 2/2 -> 3/3`); docked slightly for Act 4's transitional `52%` Chaos resist and the L65 6-Idol pivot. |
| `map_clear_qol` | 5.4 | 7.4 | **7.5** | Crisp `3.63` APS melee/area `Primal Strikes` paired with `52,427.6` DPS 5L `Lightning Spear` ranged clear, `Herald of Thunder` shock chains, `1.455x` Movement Speed, and Bear + 6 Wolf Companions cleaning stragglers; squarely at the top of the `7.0–7.5` melee/2-button hybrid clear band without 1-button instant off-screen clear. |
| `sustained_boss_dps` | 4.2 | 7.3 | **7.6** | `107,088.6` honest Uncursed Pinnacle sustained DPS (`108,419.4` Std Boss) via `combat_report(enemy="pinnacle")` at verified `100.0%` passive Mana sustain (`312.2/s` regen vs `264.8/s` cost, `+47.4/s` surplus), backed by `134,001.8` Native `CombinedDPS` w/ Bear in Presence (`153,124.2` Cursed `Elemental Weakness + Heightened Curse`), `19,456.6` Bear DPS, and `1,699.3/wolf` `Wolf Pack` DPS; firmly mid-band inside `40k–200k` (`7.0–7.9`). |
| `survivability_recovery` | 4.0 | 6.3 | **7.5** | Layered `2,686` Life + `2,840` ES (`5,526` pool), `3,700` EV (`29%` Evade), `30%` Buckler Block, `10%` `Loyalty` Companion Hit Redirection onto `6,799` `TotalCompanionLife`, `5%` `Catalysis` Phys-as-Ele, overcapped `77/77/77/75%` resists, `Convalescence` instant ES recharge, `Dampening Shield`, and `3/3` ailment Charms delivering **`6,374` Phys / `23,615` Ele / `18,249` Chaos** Pinnacle Max Hits; anchored conservatively at `7.5` due to `0` Armour, `0/s` passive Life Regen, and `4.0s` ES recharge delay. |
| `budget_progression` | 6.8 | 7.0 | **6.6** | Single weapon set (`Temple Spear` + `Desert Buckler`) with zero chase uniques or Lineage supports and a strong `81.4k` V2 bridge, while V3 crafts ilvl 82 6-affix rares (`+4` Melee `Temple Spear`, `+2%` Max Ele Res `Desert Buckler`, `+3` Melee `Solar Amulet`, `+2` Melee `Secured Wraps`, 6 clean Idols, `Perfect Iron Rune`, and two 4-mod `Emerald` jewels, `~35–50 Div`). |
| `pob2_accuracy` | 7.0 | 8.6 | **8.7** | Base `9.0` with `0` warnings, `0` `auditInvariants`, `0` `engineGaps`, `0` `empty_base_flags`, `0` `unparsed_passive`, `0` `unmapped_skill_stat`, `0` `Deflection` inflation, and 100% legal `Crafted: true` gear, Idols, and jewels (`0` non-charm `mod.extra`); conservatively docked `-0.3` for `combat_report`'s exclusion of `Wild Protector` presence buffs and unmodeled `Primal Strikes` Spirits/Final Strike cadence. |
| **`overall` (mean)** | **5.43** | **7.30** | **7.57** | **Zero-gap 6-Idol `Idolatry` + `Inspiring Ally` Spear-Buckler Spirit Walker with verified 100% passive sustain.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Native `FullDPS` | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.9 / 0.3 | 8.4 | `65 / 16 / 50` | 10 / 10 / 10 / 0 | 81 / 90 / 90 / 90 / 73 | 0 / 100 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 264.2 / 153.4 | 387.8 | `880 / 125 / 481` | 75 / 75 / 75 / 0 | 1,005 / 4,020 / 4,020 / 4,020 / 943 | 40 / 100 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 1,281.7 / 934.1 | 2,506.6 | `1,491 / 887 / 889` | 75 / 75 / 75 / 52 | 2,642 / 10,569 / 10,569 / 10,569 / 4,478 | 80 / 195 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 17,174.7 / 16,490.7 | 22,171.0 | `2,087 / 1,856 / 1,274` | 75 / 75 / 75 / 75 | 4,381 / 17,524 / 17,524 / 17,524 / 13,400 | 89 / 248 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 38,336.7 / 37,295.0 | 48,664.8 | `2,298 / 2,318 / 1,560` | 77 / 77 / 75 / 77 | 5,129 / 22,300 / 22,300 / 20,516 / 16,700 | 89 / 192 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 70,057.3 / 68,714.1 | 86,735.2 | `2,407 / 2,717 / 1,562` | 77 / 77 / 75 / 77 | 5,693 / 24,754 / 24,754 / 22,773 / 18,191 | 89 / 192 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 108,419.4 / **107,088.6** | **134,001.8** | **`2,686 / 2,840 / 1,686`** | **77 / 77 / 77 / 75** | **6,374 / 23,615 / 23,615 / 23,615 / 18,249** | **166 / 193** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 116 / 86`, `Dex 160 / 157`, `Int 165 / 157` (all item & gem requirements met cleanly).
- **Sustain (`Idol of Eeshta` + `Conservative Casting` + `Clarity II`):** `1,686` Max Mana; **`312.2/s` gross Mana Regeneration** (`312.2/s` `ManaRegenRecovery`, `0/s` Mana degen) vs **`264.8/s` continuous `Primal Strikes` cost** (`73` Mana at `3.63` attacks/s) = **`+47.4/s` net passive Mana surplus (`100.0%` uptime)**; `LifeCost = 0`, `LifePerSecondCost = 0`, `LifePercentPerSecondCost = 0`, `LifeRegen = 0`.
- **Damage, Penetration & Curse Parity:** Level 29 `Primal Strikes` (`3.63` attacks/s, `100.0%` Hit, `8.25%` Crit x `2.34x`, `36,905.8` AverageDamage) delivers **`107,088.6`** Uncursed Pinnacle sustained DPS (`108,419.4` Std Boss) via `combat_report`, **`134,001.8`** Native `CombinedDPS` with `Wild Protector` Bear Companion in Presence (`133,870.8` Hit + `131.0` Ignite), and **`153,124.2`** Cursed Pinnacle `CombinedDPS` (`152,923.3` Hit + `200.9` Ignite) when toggling disabled-by-default L20 Q20 `Elemental Weakness` + `Heightened Curse` (`50%` Pinnacle base Ele Res `- 25%` [`Primal Strikes` `Final Strike` Exposure: `floor(50% * 0.50)`] `- 40%` [`Elemental Weakness` + `Heightened Curse`] = **`-15%`** effective Pinnacle Ele Res). Secondary skills (all `includeInFullDPS="false"`): **`Lightning Spear`** `52,427.6` CombinedDPS (`22,622.9` AvgDmg @ `2.32` APS, `45` Mana), **`Wild Protector` (`BearCompanion`)** `19,456.6` Pinnacle DPS (`10,809.2` AvgDmg @ `1.80` APS, `3,320` Bear Life), and **`Wolf Pack`** `1,699.3` Pinnacle DPS per wolf (`3,479` Wolf Life; `TotalCompanionLife = 6,799`).
- **Node-by-Node Lightning Penetration Audit (`54%` Total; `12%` Fire/Cold):** `Surging Currents [42065]` (`15%` Lightning Pen) + `Primal Sundering [50884]` (`12%` Elemental Pen) + three `Lightning Penetration` travel nodes (`[30372]`, `[31345]`, `[55400]`, `3 x 6% = 18%` Lightning Pen) + `Idolater's Emerald I [31683]` (`9%` Lightning Pen) = **`54%` Lightning Penetration** (`0%` from supports), cleanly saturating Pinnacle's `50%` Lightning Resistance at `0%` with zero wasted `Elemental Penetration` support slot.
- **Exact L90 Implicits & Clean Idols Audit (`6` Clean Idols + `1` Legal Boots Rune, `0` non-charm `mod.extra`):**
  - `Stormcaller's Temple Spear` (`Temple Spear`): implicits `Grants Skill: Spear Throw`, `+20 to Spirit`; Idol `Idol of the Sycophant` (`Gain 20% of Damage as Extra Damage of a random Element`, `-20% to all Elemental Resistances`).
  - `Spiritguard Buckler` (`Desert Buckler`): implicit `Grants Skill: Parry`; Idol `Idol of Silk` (`15% increased Block chance while your Companion is in your Presence`).
  - `Idolater's Crown` (`Ancestral Tiara`): Idol `Idol of Eeshta` (`15% increased Cost Efficiency`).
  - `Wildwood Falconer Coat` (`Falconer's Jacket`): implicit `5% increased Movement Speed`; Idols `Idol of Maxarius` (`+1 Charm Slot`) + `Panther Idol` (`+10% of Armour also applies to Chaos Damage`).
  - `Primal Strike Wraps` (`Secured Wraps`): Idol `Idol of Sirrius` (`8% increased Attack Speed`).
  - `Windstep Boots` (`Daggerfoot Shoes`): Rune `Perfect Iron Rune` (`20% increased Armour, Evasion and Energy Shield`; Boots have zero clean Idols in PoB2 `v0.26.0`, incurring `-4%` all Ele Res under `Idolatry`, cleanly overcapped).
  - `Spirit Walker's Talisman` (`Solar Amulet`): implicit `+13 to Spirit`, enchant `Allocates Lightning Rod`.
  - `Stormbound Mnemonic Loop` (Ring 1 `Mnemonic Ring`): implicit `5% increased maximum Mana` (Ring 1 only).
  - `Tempest Spirit Ring` (Ring 2 `Amethyst Ring`): implicit `+10% to Chaos Resistance` (Ring 2 only).
  - `Wildwood Heavy Belt` (`Heavy Belt`): implicits `Has 2 Charm Slot`, `25% increased Stun Threshold` (`2` + `1` from `Idol of Maxarius` = `CharmLimit 3` holding `Thawing`, `Staunching`, and `Amethyst` Charms).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Wild Protector [62743]`, `The Mórrigan's Balance [765]`, `Idolatry [56489]` + `Shared Companion Damage [37769, 21519]`, `Spirit [5733]`, `Companion Life and Area [45228]`, `Movement Speed [26294]`), Anoint (`Lightning Rod`), 24 Active Tree Notables (`Blur`, `Bond of the Owl`, `Catalysis`, `Combat Alchemy`, `Coming Calamity`, `Conservative Casting`, `Dampening Shield`, `Essence of the Storm`, `Falcon Technique`, `Flow Like Water`, `Flow State`, `General Electric`, `Harness the Elements`, `Insightfulness`, `Inspiring Ally`, `Life from Death`, `Mindful Awareness`, `Open Mind`, `Primal Instinct`, `Primal Sundering`, `Pure Energy`, `Rapid Strike`, `Step Like Mist`, `Surging Currents` — zero dead notables), and 2 Socketed Rare Jewels (`Idolater's Emerald I` `[31683]`, `Idolater's Emerald II` `[32671]`).

---

## Ledger Entry JSON

```json
{
  "slug": "primal_strikes_idolatry_buckler_spirit_walker",
  "name": "Primal Strikes & Wild Protector Idolatry Spear-Buckler Spirit Walker",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/huntress/spirit_walker/primal_strikes_idolatry_buckler_spirit_walker.xml",
  "reportPath": "docs/gauntlet/builds/huntress/spirit_walker/primal_strikes_idolatry_buckler_spirit_walker_report.md",
  "primarySkill": "Primal Strikes",
  "weaponSetup": "1H Temple Spear + Desert Buckler (6-Idol Idolatry)",
  "researchLinks": [
    "https://poe2db.tw/us/Spirit_Walker",
    "https://poe2db.tw/us/Wild_Protector",
    "https://poe2db.tw/us/The_M%C3%B3rrigan%27s_Balance",
    "https://poe2db.tw/us/Idolatry",
    "https://poe2db.tw/us/Primal_Strikes",
    "https://poe2db.tw/us/Lightning_Spear",
    "https://poe2db.tw/us/Wolf_Pack",
    "https://poe2db.tw/us/Loyalty",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe2/builds/huntress/spirit-walker",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.2,
        "map_clear_qol": 5.4,
        "sustained_boss_dps": 4.2,
        "survivability_recovery": 4.0,
        "budget_progression": 6.8,
        "pob2_accuracy": 7.0,
        "overall": 5.43
      },
      "sustainedDps": 11834.2,
      "burstDps": 11834.2,
      "life": 2780,
      "es": 961,
      "maxHits": {
        "phys": 3884,
        "fire": 13856,
        "cold": 13856,
        "lightning": 13856,
        "chaos": 3261
      },
      "resists": {
        "fire": 76,
        "cold": 76,
        "lightning": 76,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 7.3,
        "survivability_recovery": 6.3,
        "budget_progression": 7.0,
        "pob2_accuracy": 8.6,
        "overall": 7.3
      },
      "sustainedDps": 81444.6,
      "burstDps": 81444.6,
      "life": 2624,
      "es": 2653,
      "maxHits": {
        "phys": 6049,
        "fire": 13326,
        "cold": 13326,
        "lightning": 20940,
        "chaos": 18289
      },
      "resists": {
        "fire": 59,
        "cold": 59,
        "lightning": 75,
        "chaos": 76
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.5,
        "budget_progression": 6.6,
        "pob2_accuracy": 8.7,
        "overall": 7.57
      },
      "sustainedDps": 107088.6,
      "burstDps": 107088.6,
      "life": 2686,
      "es": 2840,
      "maxHits": {
        "phys": 6374,
        "fire": 23615,
        "cold": 23615,
        "lightning": 23615,
        "chaos": 18249
      },
      "resists": {
        "fire": 77,
        "cold": 77,
        "lightning": 77,
        "chaos": 75
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
