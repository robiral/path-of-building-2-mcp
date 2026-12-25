# A Solid Plan Half-Spirit Aura & Supporting Fire Commander (Mercenary — Tactician)

## Overview

- **Class / Ascendancy:** Mercenary — Tactician (`A Solid Plan [15044]` -> `Unleash Hell! [1988]` -> `Watch How I Do It [16249]` -> `Polish That Gear [44371]` — exact 8-point path; `Stay Light, Use Cover [32637]` is deliberately omitted to stay within the 8-point Ascendancy budget).
- **Primary Skill & Commander Loop:** Pure-Physical Crossbow **`Armour Piercing Rounds`** (Level 20 Q20 scaled to **Level 29** via `+5` All Projectile Skills `Intricate Crossbow`, `+3` All Projectile Skills `Solar Amulet`, and `+1` `Physical Mastery`; 6-link: `Pure Brutality`, `Rapid Attacks II`, `Heft`, `Deliberation`, `Physical Mastery`; `mainActiveSkill="1"` so `combat_report` strips `16,738.8` phantom `Load Armour Piercing Rounds` DPS from PoB2's raw `FullDPS` and recovers exact reload-cycle Mana consumption of `25.65/s`). Paired with **`High Velocity Rounds`** (`includeInFullDPS="false"`, Level 28 5-link `Vs Armour Broken` boss finisher with `Pure Brutality`, `Heft`, `Deliberation`, `Double Barrel III` — **`111,544.5`** separate Pinnacle DPS), Ascendancy-granted **`Supporting Fire`** (`source="Tree:1988"`, `includeInFullDPS="false"`, Level 20 6-link orbital barrage with `Commandment`, `Feeding Frenzy II`, `Concentrated Area`, `Pure Brutality`, `Heft` — **`16,768.2`** separate Pinnacle DPS on a `5.016s` cooldown), and **six simultaneous half-Spirit persistent buffs** enabled by `A Solid Plan [15044]`: **`Defiance Banner`** (`Prolonged Duration II`, `bannerPlanted` kept OFF in headline), **`Wind Dancer`** (`Precision II`, `Clarity II`), **`Scavenged Plating`** (`Prolonged Duration II`, activated directly by `Armour Piercing Rounds`'s Armour Break), **`Herald of Blood`** (`Pure Brutality`, `Cannibalism I`, activating `Agonising Calamity [43088]`'s `+40%` Physical Damage), **`Overwhelming Presence`**, and **`Time of Need`** (`Vitality II`). PoB2's default `Crossbow Shot` (`MeleeCrossbowPlayer`) is cleanly supported with `Rapid Attacks I` and `Maim` across all 7 loadouts (`0` `unsupported_default_attack` invariants).
- **Ascendancy Synergy Verification (100% Native Parse — `0` `unparsed_passive`):**
  - **`A Solid Plan [15044]`** (`50% less Spirit Reservation of Persistent Buff Skills`): Cuts the 6-buff commander stack from **`272` Spirit (`-96` Unreserved Spirit deficit)** down to **`137 / 176` Spirit (`+39` Unreserved Spirit surplus)** — a live-verified **`135` Spirit reduction** enabling all six persistent skills simultaneously.
  - **`Unleash Hell! [1988]` + `Watch How I Do It [16249]`**: Grants `Supporting Fire` (`Tree:1988`, scaling `+1%` Minion Damage per Player Strength -> `+195%` at `195` Str, plus `Warlord Leader [14761]` `+40%` Allies damage and `Mass Hysteria [27108]` `+6%` Allies Attack Speed). `Watch How I Do It` adds `25%` of `Tactician's Repeater`'s weapon damage to Allies in Presence, verified live as **`+86.1%` MORE `Supporting Fire` DPS** (`9,011.3` DPS / `7,533.5` AvgDmg without `Watch How I Do It` -> **`16,768.2` DPS / `14,018.2` AvgDmg** with it).
  - **`Polish That Gear [44371]`**: Grants Deflection Rating equal to `20%` of Armour (`10,636` Armour -> `+2,127.2` Deflection Rating), verified live raising Deflection from `3,582.5` (`25%`) to **`5,709.7` (`37%` unplanted; `7,422.4` / `44%` with `Defiance Banner` planted)**, plus `100%` of Evasion (`7,788`) as extra Ailment Threshold.
- **Defensive Identity:** **`3,224` Life** (`0` ES, `851` Mana) with **`10,636` Armour (`52%` Phys DR)**, **`7,788` Evasion (`46%` Evade)**, **`5,710` Deflection Rating (`37%` Deflect Chance)**, **`78% / 77% / 77% / 75%`** Maximum Resistances (`+39 / +0 / +2 / +26%` overcap at `L90 Endgame` via `Soul Core of Puhuarte` / `Tzamoto` / `Xopec` + `Vanguard Ruby` `+1%` Max Fire Res), **`4,067` Physical / `12,896` Fire / `12,400` Cold / `12,400` Lightning / `12,896` Chaos** conservative Pinnacle Maximum Hits (`22,821` EHP, excluding Deflection and unplanted `Defiance Banner`), near-total Enemy Crit Bonus mitigation (`Thane Mail` `-20%` + `Soul Core of Ticaba` `-50%` + `Battle-hardened` `-20%` -> `1.00081` Enemy Crit Multiplier), **`173.9/s` Life Regeneration + `165.7/s` Physical Life Leech (`339.6/s` combined recovery)**, `Time of Need` curse/ailment cleanse, `Quartermaster's Belt` (`Heavy Belt`, `Has 3 Charm Slot` & `25% increased Stun Threshold` implicits) with `Thawing`, `Staunching`, and `Amethyst` Charms, and **`1.334x` movement speed** (`1.622x` with `Defiance Banner` planted) on a mobile `Intricate Crossbow` (`13%` reduced MS penalty while firing).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/mercenary/tactician/solid_plan_supporting_fire_aura_tactician.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels**, clean non-cannon `Intricate Crossbow` with `0` `mod.extra`, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Mercenary Tactician `A Solid Plan` / `Supporting Fire` / `Armour Piercing Rounds` community builds, PoE2DB skill and ascendancy verification, and ladder snapshots:

- [PoE2DB — Tactician Ascendancy](https://poe2db.tw/us/Tactician)
- [PoE2DB — A Solid Plan](https://poe2db.tw/us/A_Solid_Plan)
- [PoE2DB — Watch How I Do It](https://poe2db.tw/us/Watch_How_I_Do_It)
- [PoE2DB — Unleash Hell!](https://poe2db.tw/us/Unleash_Hell!)
- [PoE2DB — Supporting Fire](https://poe2db.tw/us/Supporting_Fire)
- [PoE2DB — Polish That Gear](https://poe2db.tw/us/Polish_That_Gear)
- [PoE2DB — Armour Piercing Rounds](https://poe2db.tw/us/Armour_Piercing_Rounds)
- [PoE2DB — High Velocity Rounds](https://poe2db.tw/us/High_Velocity_Rounds)
- [PoE2DB — Defiance Banner](https://poe2db.tw/us/Defiance_Banner)
- [PoE2DB — Scavenged Plating](https://poe2db.tw/us/Scavenged_Plating)
- [Maxroll — PoE2 Build Guides](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Tactician Builds Hub](https://mobalytics.gg/poe-2/builds/tactician)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Clean Non-Cannon `Intricate Crossbow` & Avoiding `mod.extra` Traps:** Community Tactician crossbows frequently default to `Dyad` / `Gemini` / `Twin` / `Piercing` / `Extravagant` bases or `Trarthan Cannon`, but PoB2 `v0.26.0` flags all 10 `mod.extra` crossbow bases as unparsed and `Trarthan Cannon` is illegal/counter-synergistic with standard Ammunition skills. Switching to a clean **`Intricate Crossbow`** (`L73`, `1.65` APS, `13%` reduced Movement Speed penalty while firing, `0` `mod.extra`, `2x Perfect Iron Rune`) outperformed `Stout Crossbow` in live Pinnacle DPS while delivering smoother strafing mobility. Similarly, **`Loaded Belt`** was rejected for its unparsed bolt-load implicit (`mod.extra`) in favor of a clean **`Heavy Belt`** (`Has 3 Charm Slot`, `25% increased Stun Threshold`).
2. **Exact `mainActiveSkill="1"` on Crossbow Ammo Skills & Separate `Supporting Fire` Disclosure:** Setting `mainActiveSkill="2"` on `Armour Piercing Rounds` selects the loader (`Load Armour Piercing Rounds`), causing zeroed Mana/s and phantom Load DPS. Locking `mainActiveSkill="1"` on `Armour Piercing Rounds` and `High Velocity Rounds` allows CP9a's `combat_skills.lua` to strip the `16,738.8` phantom Load DPS from `FullDPS` (`150,621.3 -> 133,882.5`) and compute true reload-cycle Mana consumption (`25.65/s` vs `74.2/s` regen = `100.0%` passive sustain). Keeping `Supporting Fire` (`Tree:1988`) at `includeInFullDPS="false"` preserves `sustainKnown=True` while disclosing its `16,768.2` separate orbital DPS honestly.
3. **True `Supporting Fire` Scaling via Strength + `Watch How I Do It` + Presence Notables:** `Supporting Fire` natively grants `+1%` Minion Damage per `1` Player Strength (`195` Str = `+195%` increased damage) and inherits `25%` of our `Intricate Crossbow`'s high flat Physical damage through `Watch How I Do It [16249]` (`+86.1%` MORE `Supporting Fire` DPS!). Routing `Warlord Leader [14761]` (`+40%` Allies damage, `+40%` Presence AoE), `Mass Hysteria [27108]` (`+6%` Attack Speed for player & Allies), and `Mass Rejuvenation [34340]` scales both our Crossbow and `Supporting Fire` simultaneously without touching any unparsed notables (`0` `unparsed_passive`).
4. **Solving `Time of Need` Intelligence Requirement Without Sacrificing Strength:** Moving `+33 Intelligence` onto `Vanguard Signet` (`Ring 1`) lifted Intelligence to `60 >= 48` across `L65–L90`, preserving `195` Strength for `Supporting Fire` and `Life` while keeping all 6 half-Spirit buffs active with `0` PoB2 attribute warnings across all 7 loadouts.
5. **Rejecting Fake Config Padding & Conditional Support Traps:** `bannerPlanted` stays `false` in the saved XML (planted `Defiance Banner` defenses are disclosed separately below), `enemyArmourBroken` is NOT artificially forced in config despite `Armour Piercing Rounds` breaking armour naturally, and lineage combo-finisher `Garukhan's Resolve` and melee-range `Close Combat II` were rejected in favor of unconditional `Pure Brutality`, `Rapid Attacks II`, `Heft`, `Deliberation`, and `Physical Mastery`.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All four allocated Tactician Ascendancy notables (`A Solid Plan`, `Watch How I Do It`, `Unleash Hell!`, `Polish That Gear`) and all 23 active passive-tree notables parse 100% cleanly (`0` `unparsed_passive`, `0` `empty_base_flags`, `0` `missing_base_flag`, `0` `penetration_floor_caveat`). Three medium engine gaps remain active on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Armour Piercing Rounds` | Quality (`Q20`) stat `armour_break_amount_+%` is unmapped in PoB2 `v0.26.0`; faster in-game Armour Break ramp (feeding `Scavenged Plating`, `Passthrough Rounds`, and `High Velocity Rounds`) is not reflected in sheet DPS. |
| `defence_or_companion_caveat` | `Deflection` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`5,709.68` rating = `37%` Deflect Chance unplanted; `7,422.44` / `44%` planted) from Maximum Hit Taken below `100%`. |
| `crossbow_ammo_zero_mana_and_phantom_dps` | `Crossbow Ammo` | PoB2 `v0.26.0` zeroes Crossbow Ammo bolt Mana cost (`CalcOffence.lua:1422`) and adds `16,738.8` phantom `Load Armour Piercing Rounds` DPS to raw `FullDPS` (`150,621.3`). `combat_report(enemy="pinnacle")` cleanly strips the phantom Load DPS to **`133,882.5`** and recovers true reload-cycle Mana cost (`25.65/s`). |

*(Note: `High Velocity Rounds` [`111,544.5` Pinnacle DPS], `Supporting Fire` [`16,768.2` Pinnacle DPS], `Herald of Blood` explosions, `Armour Break` target-armour amplification, and planted `Defiance Banner` buffs are conservatively excluded from headline `combat_report` DPS and Max Hits.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (`bannerPlanted=False`, zero custom modifiers, zero fake config toggles).

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Armour Piercing Rounds`)** *(Std Boss)* | `4,179.0` *(4,656.8)* | `76,754.7` *(78,512.0)* | **`133,882.5`** *(135,849.2)* | **+3,103.7%** |
| **Pinnacle Burst DPS (Phantom Load Stripped)** *(Raw PoB2 FullDPS)* | `4,179.0` *(—)* | `76,754.7` *(—)* | **`133,882.5`** *(raw `150,621.3`)* | **+3,103.7%** |
| **Separate `Supporting Fire` 6L (`Tree:1988`, `inc=false`)** | Unoptimized 3L | Linked 6L | **`16,768.2` Pin DPS** (`14,018.2` AvgDmg, `5.016s` CD; `+86.1%` from `Watch How I Do It`) | Full Commander volley |
| **Separate `High Velocity Rounds` 5L (`Vs Armour Broken`, `inc=false`)** | Not equipped | Linked 5L | **`111,544.5` Pin DPS** (`49,313.4` AvgDmg, `2.262/s`) | Dedicated boss finisher |
| **Sustained Uptime (Recovered Reload-Cycle Mana)** | `100.0%` (`18.6/s` vs `9.3/s`) | `100.0%` (`65.4/s` vs `21.5/s`) | **`100.0%`** (`74.2/s` vs `25.65/s`, **`+48.55/s` surplus**) | Zero-flask sustain |
| **Attack Speed / Crit / AvgDmg / Hit** | `9.82/s` / `5.00%` x `2.00` / `425.7` / `100%` | `12.93/s` / `16.81%` x `2.52` / `5,937.4` / `100%` | **`13.339/s` / `17.16%` x `2.69` / `10,036.5` / `100%`** | **+2,258% AvgDmg + Crit** |
| **Life / ES / Mana** | `2,431 / 0 / 280` | `3,270 / 0 / 690` | **`3,224 / 0 / 851`** (`173.9/s` Regen + `165.7/s` Leech) | **+32.6% Life + Leech** |
| **Armour / Evasion / Deflection / MS** | `3,055` / `2,523` / `611 (5%)` / `1.190x` | `9,220` / `6,542` / `4,853 (32%)` / `1.238x` | **`10,636 (52%)` / `7,788 (46%)` / `5,710 (37%)` / `1.334x`** | **+248% Arm / +32 pp Defl** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `2,705 / 3,985 / 2,431 / 3,157 / 2,431` | `4,019 / 11,679 / 6,813 / 7,109 / 12,577` | **`4,067 / 12,896 / 12,400 / 12,400 / 12,896`** | **+50% Phys / +224–431% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `42 / 1 / 26 / 0%` | `75 / 55 / 57 / 74%` | **`78 / 77 / 77 / 75%`** (`+39 / +0 / +2 / +26%` OC) | **Capped + Max Res** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 171 (141)` | `137 / 175 (38)` | **`137 / 176 (39)`** (6 active buffs; `135` saved by `A Solid Plan`) | **6-Aura Stack Online** |
| **PoB2 Warnings / Invariants / Engine Gaps** | `1` / `1` / `2` | `0` / `1` / `3` | **`0` / `0` / `3`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Crossbow |

### What Changed Between Iterations

- **V1 -> V2:** Replaced starter `Stout Crossbow` with ilvl 78 `Intricate Crossbow` (`2x Greater Iron Rune`), upgraded `Armour Piercing Rounds` to 6L (`Pure Brutality`, `Rapid Attacks II`, `Heft`, `Deliberation`, `Physical Mastery`), added `High Velocity Rounds` 5L (`Vs Armour Broken`), brought all 6 half-Spirit persistent buffs online (`Defiance Banner`, `Wind Dancer`, `Scavenged Plating`, `Herald of Blood`, `Overwhelming Presence`, `Time of Need` for `137/175` Spirit), added `Intelligence` on `Ring 1` (`Int 52 >= 48`) and `Life Leech` on Gloves (`94.1/s`), linked `Supporting Fire` 6L (`Commandment`, `Feeding Frenzy II`, `Concentrated Area`, `Pure Brutality`, `Heft`), and socketed `Vanguard Ruby` `[11753]` — lifting Pinnacle sustained DPS `18.4x` from `4.2k` to `76.8k` while resolving all attribute warnings.
- **V2 -> V3:** Attached supports cleanly to both `Crossbow Shot` (`Rapid Attacks I`, `Maim`) and `Supporting Fire` (`Tree:1988`) across all 7 loadouts (eliminating `unsupported_default_attack` and lifting `Supporting Fire` from unlinked to `16,768.2` DPS on `5.016s` CD); upgraded every slot to native `Crafted: true` ilvl 82 endgame rares (`Tactician's Repeater` `+5` Proj / `2x Perfect Iron Rune`, `Polished Warplate` `Thane Mail` with `Perfect Iron Rune` + `Soul Core of Ticaba`, `Soul Core of Puhuarte` / `Tzamoto` / `Xopec` across Gloves/Helm/Boots, `Tactician's Standard` `Solar Amulet` `+3` Proj / `+50` Spirit / `Allocates Barbaric Strength`, dual `Amethyst Rings`, `Quartermaster's Belt` with 3 Charms, and `Vanguard Ruby` `[11753]` + `Repeater Emerald` `[60735]`) — reaching **`133,882.5`** Uncursed Pinnacle sustained DPS, **`78/77/77/75%`** Max Res, **`37%` Deflection (`44%` planted)**, **`339.6/s`** Regen + Leech, and **`0` warnings / `0` invariants** across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.1 | **7.5** | Smooth 0-warning, 0-invariant monotone curve (`L1 Armour Piercing Rounds` -> `L25 + High Velocity Rounds + Wind Dancer` -> `L45 A Solid Plan + Unleash Hell! Supporting Fire + 4 half-Spirit buffs` -> `L65 Watch How I Do It` -> `L75 Polish That Gear + Intricate Crossbow`) with legal belt-matched Charms (`0/0 -> 1/1 -> 2/2 -> 3/3`); docked slightly for transitional `65/67%` Cold/Light resists at `L75/L80` before `L90` Soul Cores. |
| `map_clear_qol` | 5.4 | 7.6 | **8.0** | High-tempo `13.339` APS pure-physical strafing on `Intricate Crossbow` (`13%` reduced firing MS penalty) at `1.334x` movement speed (`1.622x` with `Defiance Banner`), paired with `Passthrough Rounds` armour-broken piercing, `Herald of Blood` explosions, and `Supporting Fire`'s `5.016s` AoE orbital strike; squarely at `8.0` for strong ranged mobile clearing. |
| `sustained_boss_dps` | 3.6 | 7.3 | **7.8** | `133,882.5` honest uncursed Pinnacle sustained DPS (`135,849.2` Std Boss) at verified `100.0%` reload-cycle passive Mana sustain (`74.2/s` regen vs `25.65/s` cost, `+48.55/s` surplus), reinforced by `111,544.5` `High Velocity Rounds` (`Vs Armour Broken`) boss bursts and `16,768.2` `Supporting Fire` orbital volleys (`includeInFullDPS="false"`); grounded in the upper `7.0–7.9` (`40k–200k`) Pinnacle band without unmodeled Armour-Break amplification padding. |
| `survivability_recovery` | 4.0 | 6.8 | **7.2** | `3,224` Life backed by `10,636` Armour (`52%` Phys DR), `7,788` Evasion (`46%` Evade), `5,710` Deflection (`37%` unplanted / `44%` planted via `Polish That Gear`), `78/77/77/75%` Max Res, `4,067` Phys / `12,896` Fire / `12,400` Cold & Light / `12,896` Chaos Max Hits, `-90%` Enemy Crit Bonus (`1.00081x`), `173.9/s` Regen + `165.7/s` Leech (`339.6/s` total recovery), `Time of Need`, `Scavenged Plating`, and 3 Charms; grounded at `7.2` because Phys Max Hit sits near `4.1k` with `0` ES and `0%` Cold overcap. |
| `budget_progression` | 6.8 | 7.2 | **6.7** | Single clean `Intricate Crossbow` weapon set, zero chase uniques, zero Lineage supports, and a strong `76.8k` V2 mid-trade bridge; V3 crafts full ilvl 82 6-affix rares (`+5` Proj Crossbow, `+3` Proj `+50` Spirit `Solar Amulet`, 3 `Perfect Iron Runes`, 4 Soul Cores, and two 4-mod jewels, `~35–50 Div`). |
| `pob2_accuracy` | 6.8 | 7.3 | **7.7** | `0` warnings and `0` `auditInvariants` across all 7 loadouts, 4/4 Tactician ascendancy notables and 23/23 tree notables cleanly parsed (`0` `unparsed_passive`), 100% legal native `Crafted: true` gear (`0` non-charm `mod.extra`); anchored from `9.0` minus `~0.43` per active gap across `3` medium `engineGaps` (`unmapped_skill_stat`, `Deflection`, `Crossbow Ammo`). |
| **`overall` (mean)** | **5.27** | **7.22** | **7.48** | **Clean 6-aura half-Spirit Tactician combining 133.9k Crossbow DPS with Watch-boosted Supporting Fire.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 11.0 / 0.6 | 11.0 / 0.6 | `50 / 0 / 48` | 0 / 0 / 0 / 0 | 50 / 50 / 50 / 50 / 50 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 546.2 / 114.3 | 546.2 / 114.3 | `822 / 0 / 154` | 47 / 42 / 28 / 0 | 855 / 1,551 / 1,417 / 1,142 / 822 | 30 / 30 | `1/1` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 6,691.4 / 3,385.9 | 6,691.4 / 3,385.9 | `1,530 / 0 / 244` | 63 / 63 / 75 / 20 | 1,642 / 4,135 / 4,135 / 6,120 / 1,913 | 70 / 123 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 42,523.8 / 37,097.6 | 42,523.8 / 37,097.6 | `2,610 / 0 / 685` | 75 / 75 / 63 / 74 | 3,231 / 10,440 / 10,440 / 7,054 / 10,038 | 127 / 175 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 79,349.4 / 74,599.9 | 79,349.4 / 74,599.9 | `2,952 / 0 / 774` | 76 / 65 / 67 / 75 | 3,830 / 12,300 / 8,434 / 8,945 / 11,808 | 137 / 175 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 93,600.4 / 90,006.2 | 93,600.4 / 90,006.2 | `3,135 / 0 / 796` | 76 / 65 / 67 / 75 | 3,904 / 13,063 / 8,957 / 9,500 / 12,540 | 137 / 176 | `3/3` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 135,849.2 / **133,882.5** | 135,849.2 / **133,882.5** | **`3,224 / 0 / 851`** | **78 / 77 / 77 / 75** | **4,067 / 12,896 / 12,400 / 12,400 / 12,896** | **137 / 176** | **`3/3` (`Heavy Belt`)** | **0 / 0** |

### Separate Conditional & Commander Disclosures (`L90 Endgame`, Pinnacle)

- **`Supporting Fire` 6L (`Tree:1988`, `includeInFullDPS="false"`):** **`16,768.2` Pinnacle DPS** (`14,018.2` AvgDmg per hit, `5.016s` CD, `100%` Hit Chance, `5%` Crit) with `Watch How I Do It [16249]` allocated vs `9,011.3` DPS (`7,533.5` AvgDmg) without it (**`+86.1%` MORE**).
- **`High Velocity Rounds` 5L (`Vs Armour Broken`, `includeInFullDPS="false"`):** **`111,544.5` Pinnacle DPS** (`49,313.4` AvgDmg at `2.262/s`) for consuming Broken Armour stacks on bosses.
- **`Defiance Banner` Planted ON (`bannerPlanted=True`, OFF in saved XML):** Armour `10,636 -> 13,827`, Evasion `7,788 -> 10,124`, Deflection Rating `5,710 (37%) -> 7,422 (44%)`, Physical Max Hit `4,067 -> 4,268`, Movement Speed `1.334x -> 1.622x`.
- **`A Solid Plan [15044]` Spirit Savings:** `137 / 176` Spirit reserved (`+39` free) vs `272` Spirit required (`-96` Unreserved Spirit) without `A Solid Plan` — **`135` Spirit saved**.

---

## Endgame Verification Checklist (`L90 Endgame`)

- **Passive Tree (`113` pts + `8` Ascendancy, `0` Keystones, `23` Active Tree Notables):**
  - **Ascendancy (8 pts):** `A Solid Plan [15044]`, `Watch How I Do It [16249]`, `Unleash Hell! [1988]`, `Polish That Gear [44371]` (`0` unparsed).
  - **Sorted Active Tree Notables (23):** `Agonising Calamity`, `Backup Plan`, `Battle-hardened`, `Blur`, `Careful Aim`, `Cruel Methods`, `Eagle Eye`, `Feel no Pain`, `Hard to Kill`, `Honed Instincts`, `Intense Dose`, `Mass Hysteria`, `Mass Rejuvenation`, `Passthrough Rounds`, `Precision Salvo`, `Rapid Reload`, `Relentless`, `Remorseless`, `Saqawal's Hide`, `Saqawal's Talon`, `Specialised Shots`, `Swift Flight`, `Warlord Leader`.
  - **Jewel Sockets (2):** `Node 11753` (`Vanguard Ruby`, ilvl 82: `17%` Armour, `17%` Crit Damage Bonus, `+1%` Max Fire Res, `12%` Global Phys Damage) and `Node 60735` (`Repeater Emerald`, ilvl 82: `17%` Evasion, `17%` Crit Damage Bonus, `4%` Attack Speed, `12%` Crossbow Damage).
- **Attributes & Spirit:** `Str 195 / Req 157`, `Dex 161 / Req 157`, `Int 60 / Req 48` | `Spirit 137 / 176` (`39` Unreserved).
- **Socket Groups (`0` unresolved blank gem slots across all 7 loadouts; `ThornsPlayer` is PoB2's native synthetic group from `Scavenged Plating`):**
  1. `Armour Piercing Rounds` (L20 Q20 -> L29, `inc=true`, `mas=1`): `Pure Brutality`, `Rapid Attacks II`, `Heft`, `Deliberation`, `Physical Mastery`.
  2. `High Velocity Rounds` (L20 Q20 -> L28, `inc=false`, `mas=1`, `Vs Armour Broken`): `Pure Brutality`, `Heft`, `Deliberation`, `Double Barrel III`.
  3. `Defiance Banner` (L20 Q20): `Prolonged Duration II`.
  4. `Wind Dancer` (L20 Q20): `Precision II`, `Clarity II`.
  5. `Scavenged Plating` (L20 Q20): `Prolonged Duration II`.
  6. `Herald of Blood` (L20 Q20): `Pure Brutality`, `Cannibalism I`.
  7. `Overwhelming Presence` (L20 Q20).
  8. `Time of Need` (L20 Q20): `Vitality II`.
  9. `Supporting Fire` (`Tree:1988`, L20, `inc=false`): `Commandment`, `Feeding Frenzy II`, `Concentrated Area`, `Pure Brutality`, `Heft`.
  10. `Crossbow Shot` (`Default Attack`, Weapon 1): `Rapid Attacks I`, `Maim`.
- **Gear Summary (`L90 Endgame`, 100% Native `Crafted: true` Legal Rares, Non-Corrupted Socket Caps Respected):**
  - **Weapon 1:** `Tactician's Repeater` (`Intricate Crossbow`, ilvl 82, Q20, `2x Perfect Iron Rune`, `13%` reduced MS penalty implicit, `257%` Phys, `49-83` Phys, `+198` Acc, `19%` AS, `+5` Proj Skills, `65%` Crit).
  - **Helmet:** `Commander's Helm` (`Gladiatorial Helm`, ilvl 82, Q20, `Soul Core of Tzamoto` `+2%` Max Cold Res, `+100` Arm / `+93` EV, `99%` Arm/EV, `+177` Life, `34%` Crit, `+45%` Fire Res, `23%` EV as Deflection).
  - **Body Armour:** `Polished Warplate` (`Thane Mail`, ilvl 82, Q20, `Perfect Iron Rune` + `Soul Core of Ticaba` `-50%` Enemy Crit Bonus, `-20%` Enemy Crit Bonus implicit, `+168` Arm / `+159` EV, `109%` Arm/EV, `+248` Life, `+45%` Fire/Cold/Light Res).
  - **Gloves:** `Artillery Grips` (`Blacksteel Gauntlets`, ilvl 82, Q20, `Soul Core of Puhuarte` `+2%` Max Fire Res, `99%` Arm/EV, `18-31` Phys, `+157` Life, `34%` Crit, `16%` AS, `9.81%` Phys Attack Life Leech).
  - **Boots:** `Formation Greaves` (`Blacksteel Sabatons`, ilvl 82, Q20, `Soul Core of Xopec` `+2%` Max Light Res, `35%` MS, `99%` Arm/EV, `+157` Life, `+45%` Light Res, `+27%` Chaos Res, `23%` EV as Deflection).
  - **Amulet:** `Tactician's Standard` (`Solar Amulet`, ilvl 82, `Allocates Barbaric Strength`, `+13` Spirit implicit, `+157` Life, `8%` Max Life, `+50` Spirit, `+3` Proj Skills, `40%` Crit, `+33` Str).
  - **Ring 1:** `Vanguard Signet` (`Amethyst Ring`, ilvl 82, `+10%` Chaos Res implicit, `18-31` Phys, `+440` Acc, `+137` Life, `+33` Int, `+16%` All Ele Res, `+27%` Chaos Res).
  - **Ring 2:** `Solid Plan Loop` (`Amethyst Ring`, ilvl 82, `+10%` Chaos Res implicit, `18-31` Phys, `+137` Life, `+178` Mana, `+16%` All Ele Res, `+27%` Chaos Res, `68%` Mana Regen).
  - **Belt:** `Quartermaster's Belt` (`Heavy Belt`, ilvl 82, `Has 3 Charm Slot` & `25%` Stun Threshold implicits, `+347` Arm, `+177` Life, `+122` Mana, `+36` Str, `+45%` Fire Res, `+45%` Cold Res).
  - **Charms & Flasks:** `Thawing Charm`, `Staunching Charm`, `Amethyst Charm` (`3/3`), `Ultimate Life Flask` (Q20), `Ultimate Mana Flask` (Q20).

---

## Ledger Entry JSON

```json
{
  "slug": "solid_plan_supporting_fire_aura_tactician",
  "name": "A Solid Plan Half-Spirit Aura & Supporting Fire Commander (Mercenary — Tactician)",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/mercenary/tactician/solid_plan_supporting_fire_aura_tactician.xml",
  "reportPath": "docs/gauntlet/builds/mercenary/tactician/solid_plan_supporting_fire_aura_tactician_report.md",
  "primarySkill": "Armour Piercing Rounds",
  "weaponSetup": "Intricate Crossbow (2H)",
  "researchLinks": [
    "https://poe2db.tw/us/Tactician",
    "https://poe2db.tw/us/A_Solid_Plan",
    "https://poe2db.tw/us/Watch_How_I_Do_It",
    "https://poe2db.tw/us/Unleash_Hell!",
    "https://poe2db.tw/us/Supporting_Fire",
    "https://poe2db.tw/us/Polish_That_Gear",
    "https://poe2db.tw/us/Armour_Piercing_Rounds",
    "https://poe2db.tw/us/High_Velocity_Rounds",
    "https://poe2db.tw/us/Defiance_Banner",
    "https://poe2db.tw/us/Scavenged_Plating",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/builds/tactician",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Armour Piercing Rounds",
    "defence_or_companion_caveat: Deflection",
    "crossbow_ammo_zero_mana_and_phantom_dps: Crossbow Ammo"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.4,
        "sustained_boss_dps": 3.6,
        "survivability_recovery": 4.0,
        "budget_progression": 6.8,
        "pob2_accuracy": 6.8,
        "overall": 5.27
      },
      "sustainedDps": 4179.0,
      "burstDps": 4179.0,
      "life": 2431,
      "es": 0,
      "maxHits": {
        "phys": 2705,
        "fire": 3985,
        "cold": 2431,
        "lightning": 3157,
        "chaos": 2431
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
        "leveling_curve": 7.1,
        "map_clear_qol": 7.6,
        "sustained_boss_dps": 7.3,
        "survivability_recovery": 6.8,
        "budget_progression": 7.2,
        "pob2_accuracy": 7.3,
        "overall": 7.22
      },
      "sustainedDps": 76754.7,
      "burstDps": 76754.7,
      "life": 3270,
      "es": 0,
      "maxHits": {
        "phys": 4019,
        "fire": 11679,
        "cold": 6813,
        "lightning": 7109,
        "chaos": 12577
      },
      "resists": {
        "fire": 75,
        "cold": 55,
        "lightning": 57,
        "chaos": 74
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 8.0,
        "sustained_boss_dps": 7.8,
        "survivability_recovery": 7.2,
        "budget_progression": 6.7,
        "pob2_accuracy": 7.7,
        "overall": 7.48
      },
      "sustainedDps": 133882.5,
      "burstDps": 133882.5,
      "life": 3224,
      "es": 0,
      "maxHits": {
        "phys": 4067,
        "fire": 12896,
        "cold": 12400,
        "lightning": 12400,
        "chaos": 12896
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
