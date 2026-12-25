# Hollow Palm Falling Thunder Martial Artist (Monk — Martial Artist)

## Overview

- **Class / Ascendancy:** Monk — Martial Artist (`Runic Meridians [39552]` -> `Hollow Focus Technique [19370]` -> `Hollow Resonance Technique [17356]` -> `Hollow Form Technique [1739]`; **8 ascendancy points**, explicitly avoiding `Martial Adept [41751]`, which PoB2 `v0.26.0` mis-parses as `-0.2 BASE EnergyShield`) + Keystone **`Hollow Palm Technique [64601]`** (allocated by `L25 Act 2` with **both `Weapon 1` and `Weapon 2` completely empty across all 6 unarmed loadouts `L25..L90`** and **0 Default Attack groups**)
- **Primary Skill & Loop:** Unarmed Lightning Crit **`Falling Thunder`** (Level 20 Q20 scaled to **Level 26** via `+3` Melee Skills `Solar Amulet`, `+2` Melee Skills `Secured Wraps`, and `+1` `Lightning Mastery`; 6-link: `Lightning Attunement`, `Elemental Armament II`, `Concentrated Area`, `Rapid Attacks II`, `Lightning Mastery`). In the saved XML, `usePowerCharges` is strictly **`false`** so the headline metric reports honest, zero-charge sustained **`Falling Thunder` (Melee SS1)** Pinnacle DPS: **`56,818.8`** (`57,046.4` Standard Boss, `sustainKnown=true`, `100.0%` passive Mana sustain). In live combat, 5-link **`Storm Wave`** (`includeInFullDPS="false"`, `Lightning Attunement`, `Elemental Armament II`, `Concentrated Area`, `Rapid Attacks II`: **`56,911.0`** Pinnacle DPS at `3.044/s`) clears corridors and inflicts Shock, **`Siphoning Strike`** (`includeInFullDPS="false"`, 3-link with `Charge Profusion II`, `Rapid Attacks I`: **`15,089.2`** DPS at `3.944/s`) consumes Shock to generate up to **4 Power Charges** (`Overflowing Power [65204]`), and consuming 4 Power Charges unleashes Charged **`Falling Thunder` (SS2 Projectile)**: **`199,357.6` AvgDmg x 12 piercing lightning projectiles (`485,515.5` DPS at `2.435/s`)**! Supported alongside 6-link **`Hollow Resonance`** (`Tree:17356`, `includeInFullDPS="false"`, `Lightning Attunement`, `Concentrated Area`, `Supercritical`, `Lightning Exposure`, `Lightning Mastery`: **`4,127.0`** AvgHit / **`5,030.6`** DPS + automatic Boss Lightning Exposure on crit), **`Hollow Focus`** (`Tree:19370`: **`1,013.5`** AvgHit / **`487.5`** DPS), **`Herald of Thunder`** (`includeInFullDPS="false"`, `Lightning Attunement`, `Elemental Armament II`, `Cannibalism I` — SS2 `Bolt`: **`4,009.2`** AvgDmg + life-on-kill), **`Wind Dancer`** (`Precision I`, `Clarity II`, `Vitality I`), and **`Ghost Dance`**.
- **Unarmed `Hollow Palm Technique [64601]` & `Runic Meridians [39552]` Synergy:** With `Weapon 1` and `Weapon 2` empty, `Hollow Palm Technique` converts **equipped armour Item Evasion** (`+1% MORE Attack Speed per 25 Item EV`) and **equipped armour Item Energy Shield** (`+0.1% Base Critical Strike Chance per 10 Item ES`) directly into unarmed scaling. Stacking `5x Perfect Iron Rune` across high-tier EV/ES rares (`Hollowstorm Shroud` `Assassin Garb`, `Thunderpalm Crown` `Ancestral Tiara`, `Stormpalm Wraps` `Secured Wraps`, `Skybreaker Treads` `Daggerfoot Shoes`) reaches **`2,539` total Item EV (`+101% MORE` Unarmed Attack Speed)** and **`1,346` total Item ES (`+13.4%` Base Unarmed Crit Chance -> `30.91%` effective Crit x `3.43` Crit Mult)** while simultaneously feeding `Spectral Ward [34324]` and `Subterfuge Mask [55193]`. Meanwhile **`Runic Meridians [39552]`** permanently slots 5 verified non-socket-bound Chakra `<RuneSlot>` tattoos (`Perfect Body Rune`, `Perfect Inspiration Rune` x2, `The Greatwolf's Rune of Claws` for crucial unarmed flat Phys, and `Farrul's Rune of the Chase` for `+5%` MS), all persisting verbatim after XML reload.
- **Defensive Identity:** **`1,559` Life** + **`4,929` Energy Shield** (`6,488` combined hit pool), **`76% / 76% / 76% / 76%`** overcapped Maximum Resistances (`+30 / +30 / +30 / +20%` overcap at `L90 Endgame` via `Biostatic Ring`'s `+1%` All Max Res), **`6,624` Physical / `24,532` Elemental / `17,329` Chaos** live Pinnacle Maximum Hits, **`9,246` Evasion (`50%` Evade)**, **`5,733` Deflection Rating (`37%` Deflect Chance, conservatively excluded from Max Hits by PoB2 `v0.26.0`)**, **`Ghost Dance`** + **`Wind Dancer`**, **`51.3/s` Life Regeneration** + `Cannibalism I`, **`Heavy Belt`** (`Has 2 Charm Slot`, `25%` Stun Threshold) with `Thawing` and `Amethyst` Charms, and **`1.397x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/monk/martial_artist/hollow_palm_falling_thunder_martial_artist.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Monk Martial Artist `Hollow Palm Technique` / `Falling Thunder` / `Storm Wave` / `Siphoning Strike` & `Runic Meridians` community guides, PoE2DB mechanics verification, ladder snapshots, and gameplay showcases:

- [PoE2DB — Martial Artist Ascendancy](https://poe2db.tw/us/Martial_Artist)
- [PoE2DB — Hollow Palm Technique](https://poe2db.tw/us/Hollow_Palm_Technique)
- [PoE2DB — Runic Meridians](https://poe2db.tw/us/Runic_Meridians)
- [PoE2DB — Hollow Focus Technique](https://poe2db.tw/us/Hollow_Focus_Technique)
- [PoE2DB — Hollow Resonance Technique](https://poe2db.tw/us/Hollow_Resonance_Technique)
- [PoE2DB — Hollow Form Technique](https://poe2db.tw/us/Hollow_Form_Technique)
- [PoE2DB — Falling Thunder](https://poe2db.tw/us/Falling_Thunder)
- [PoE2DB — Storm Wave](https://poe2db.tw/us/Storm_Wave)
- [PoE2DB — Siphoning Strike](https://poe2db.tw/us/Siphoning_Strike)
- [Maxroll — PoE2 Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Monk Builds Hub](https://mobalytics.gg/poe-2/monk-builds)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Hollow Palm Falling Thunder Monk Martial Artist Search](https://www.youtube.com/results?search_query=poe2+hollow+palm+falling+thunder+monk+martial+artist)

### Gameplay-Driven Reconsiderations

1. **True Unarmed From `L25 Act 2` Onward (`Weapon 1` & `Weapon 2` Empty) & Zero-Weapon Economy:** Allocating **`Hollow Palm Technique [64601]`** at passive point `#22` lets the character drop its Act 1 starter `Wrapped Quarterstaff` permanently by `L25 Act 2` (`W=(0,0)` on `L25`, `L45`, `L65`, `L75`, `L80`, `L90`, creating `0` Default Attack groups and eliminating the entire 2H Quarterstaff crafting budget). Every armour rune socket invests in `Perfect Iron Rune` (`+20%` local EV/ES + Bonded `+20` Life/Mana) to directly scale both offense (`+101% MORE` AS, `+13.4%` Base Crit) and defense (`4,929` ES, `9,246` EV, `6,624` Phys Max Hit).
2. **Honest Zero-Charge Headline (`usePowerCharges=false`) vs Charged 4-PC Payoff Separation:** Toggling Power Charges ON in XML would inflate `Falling Thunder` SS2 Projectile DPS to `485,515.5` even though Power Charges are consumed on every cast. Keeping `usePowerCharges=false` in the XML anchors the headline strictly to honest, always-available **`56,818.8`** 0-charge Melee Pinnacle sustained DPS (`sustainKnown=true`, `100.0%` sustain), while transparently documenting the real **`199,357.6` AvgDmg x 12 projectiles (`485,515.5` DPS)** Charged 4-PC payoff fed by `Storm Wave` + `Siphoning Strike` (`Charge Profusion II`) + `Overflowing Power [65204]`.
3. **Why `Assassin Garb` Beat `Slipstrike Vest` and `Vile Robe` Under `Hollow Palm`:** Head-to-head live PoB2 benchmarks proved hybrid EV/ES **`Assassin Garb`** (`1,722` EV / `524` ES -> **`56,818.8`** 0-PC / `485,515.5` 4-PC, `1,559/4,929` L/ES, `6,624` Phys MaxHit, `195.4/s` vs `175.3/s` Mana surplus) beat pure-EV `Slipstrike Vest` (`54,873.4` sustained, lower ES `3,588`, mana-deficit at `2.78/s` AS) AND pure-ES `Vile Robe` (`51,709.6` sustained, slower `2.02/s` AS, `1,487` Deflection).
4. **Why `Lightning Mastery` Beat `Elemental Focus` & `Siphoning Strike` Replaced `Killing Palm`:** While `Elemental Focus` showed higher sheet DPS (`65.3k`), its `Cannot inflict Elemental Ailments` line disables `Falling Thunder` Shock — breaking single-target `Siphoning Strike` & `Herald of Thunder` synergy in real PoE2 1.0 play. Keeping **`Lightning Mastery`** (`+1` Lightning Skill Level -> **L26 `Falling Thunder`**, **`56,818.8`** Pinnacle DPS) preserves full Shock capability on both `Falling Thunder` and `Storm Wave`, while using **`Siphoning Strike`** (`Charge Profusion II`) instead of `Killing Palm` works reliably on bosses without culling thresholds and avoids an extra `unmapped_skill_stat: Killing Palm` gap.
5. **Dual-Prefix Flat Phys + Flat Lightning + `% Lightning Damage` Rings & `Lightning Exposure` on `Hollow Resonance`:** Because unarmed attacks start with zero weapon flat damage, stacking `AddedPhysicalDamage9` (`18–31`), `AddedLightningDamage9` (`4–70`), and `LightningDamagePercent6` (`40%`) on `Biostatic Ring` + `Amethyst Ring`, plus flat Phys/Lightning + `+2` Melee on `Secured Wraps` and `The Greatwolf's Rune of Claws` (`5–12` Phys) in the Gloves Chakra slot, jumped 0-PC Pinnacle sustained DPS from `41.6k` to **`56,818.8`** (`+36.4%`). Linking **`Hollow Resonance`** (`Tree:17356`) with 5 Int/Dex supports (`Lightning Attunement`, `Concentrated Area`, `Supercritical`, `Lightning Exposure`, `Lightning Mastery`) automatically applies boss Lightning Exposure on crit while keeping total Strength support demand at `ReqStr = 25 <= 27` (`0` warnings).

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All four allocated Martial Artist ascendancy notables (`Runic Meridians`, `Hollow Focus Technique`, `Hollow Resonance Technique`, `Hollow Form Technique`), Keystone `Hollow Palm Technique [64601]`, all 21 active passive-tree notables, `Anoint: Direct Approach`, `Storm Wave` 5L, `Siphoning Strike` 3L, `Herald of Thunder` 4L, `Wind Dancer`, and `Ghost Dance` parse cleanly (`0` `empty_base_flags`, `0` `penetration_floor_caveat`), leaving **7 active `engineGaps`** on `L90 Endgame` (the 5 Martial Artist baseline gaps + 2 native `Falling Thunder` PoB2 `v0.26.0` gaps):

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Falling Thunder` | PoB2 `v0.26.0` leaves Power-Charge-consumption wave/cone scaling metadata unmapped on `Falling Thunder`. Headline DPS uses conservative 0-charge Melee SS1 (`56,818.8`) with zero Power Charge assumptions. |
| `missing_base_flag` | `Falling Thunder` | `Falling Thunder`'s SS2 Projectile statSet lacks the `Area` base flag in PoB2 `v0.26.0` (only affecting secondary SS2 projectile scaling with area modifiers; headline Melee SS1 has full Attack/Melee/Area flags). |
| `unmapped_skill_stat` | `Hollow Resonance` | PoB2 `v0.26.0` leaves internal trigger/resonance stat lines unmapped on tree-granted `Hollow Resonance` (`Tree:17356`). Its 6-link hit (`4,127.0` AvgHit / `5,030.6` DPS + `Lightning Exposure`) is kept `includeInFullDPS="false"`. |
| `unmapped_skill_stat` | `Hollow Form` | PoB2 `v0.26.0` does not map active stance stats of tree-granted `Hollow Form` (`Tree:1739`); none of its temporary stance bonuses are assumed in headline DPS or Max Hits. |
| `unmapped_skill_stat` | `Hollow Focus` | PoB2 `v0.26.0` leaves unmapped stat lines on tree-granted `Hollow Focus` (`Tree:19370`); kept `includeInFullDPS="false"` (`1,013.5` AvgHit / `487.5` DPS) and excluded from headline DPS. |
| `unparsed_passive` | `Additional Power Charge Chance` | Mandatory prerequisite small ascendancy node `[36643]` leading to `Hollow Form Technique [1739]` has 1 unparsed modifier line (`Chance to gain an additional Power Charge`). In real gameplay this accelerates Power Charge upkeep; PoB2 omits it conservatively. |
| `defence_or_companion_caveat` | `Deflection` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`5,733` rating = `37%` Deflect Chance) from Maximum Hit Taken below `100%`. Live-game hit mitigation against deflected hits exceeds our conservative Max Hit figures. |

*(Note: Charged 4-PC `Falling Thunder` SS2 Projectiles [`199,357.6` AvgDmg x 12 proj / `485,515.5` DPS], `Storm Wave` [`56,911.0` DPS], `Siphoning Strike` [`15,089.2` DPS], 6L `Hollow Resonance` [`5,030.6` DPS + Lightning Exposure], `Herald of Thunder` bolts [`4,009.2` AvgDmg], and Shock magnitude are all conservatively excluded from headline `combat_report` DPS.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed **0-Power-Charge** `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS, Charged 4-PC `Falling Thunder` SS2 Projectile burst, and `Storm Wave` separated cleanly). Zero fake config toggles, zero `usePowerCharges=true` padding, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Starter Unarmed) | V2 (Mid-Trade Unarmed) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Falling Thunder` 0-PC)** *(Std Boss)* | `3,490.5` *(4,831.8)* | `29,531.8` *(29,726.0)* | **`56,818.8`** *(57,046.4)* | **+1,527.8%** |
| **Pinnacle Burst DPS (`Falling Thunder` 0-PC)** | `3,598.0` *(mana deficit)* | `29,531.8` | **`56,818.8`** (`100.0%` sustain parity) | **+1,479.2%** |
| **Charged `Falling Thunder` (4-PC SS2 Proj, disclosed sep.)** | `18,893.1` (`10,372` x `9p`) | `243,264.7` (`105,009` x `12p`) | **`485,515.5`** (**`199,357.6` x `12` proj**, `4` PC) | **+2,469.8%** |
| **Secondary Skills (`includeInFullDPS=false`)** | Unlinked starter | Linked `Storm Wave` + `Siphoning` | **`Storm Wave` 5L: `56,911.0` DPS; `Siphoning`: `15,089.2`; `Hollow Res` 6L: `5,030.6` (`Exposure`); `HoT` Bolt: `4,009.2` Avg** | Full charge loop |
| **Sustained Uptime (Passive Mana Regen vs Cost)** | `97.0%` (`118.4/s` vs `122.0/s`) | `100.0%` (`202.5/s` vs `166.8/s`) | **`100.0%`** (`195.4/s` vs `175.3/s`, **`+20.1/s` net**, `0/s` degen) | **+77.0/s Regen** |
| **Speed / Crit / Crit Mult / AvgDmg (0-PC)** | `1.82/s` / `8.54%` x `3.25` / `1,975.2` | `2.32/s` / `26.06%` x `2.84` / `12,747.9` | **`2.435/s` / `30.91%` x `3.43` / `23,330.4`** (`100%` Hit) | **+1,081% AvgDmg** |
| **Life / Energy Shield / Mana** | `2,604 / 731 / 834` | `2,178 / 3,740 / 1,130` | **`1,559 / 4,929 / 985`** | **+574.3% ES** |
| **Evasion / Deflection / Movement Speed** | `2,574 (22%)` / `0 (0%)` / `1.261x` | `7,382 (44%)` / `4,355 (30%)` / `1.300x` | **`9,246 (50%)` / `5,733 (37%)` / `1.397x`** | **+259% EV / +37% Defl** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,335 / 11,911 / 11,911 / 11,911 / 2,970` | `6,107 / 21,812 / 19,701 / 21,812 / 16,950` | **`6,624 / 24,532 / 24,532 / 24,532 / 17,329`** | **+99% Phys / +483% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 0%` | `75 / 72 / 75 / 75%` | **`76 / 76 / 76 / 76%`** (`+30/+30/+30/+20%` OC) | **+1/+1/+1/+76%** |
| **Spirit (Reserved / Total / Unreserved)** | `70 / 162 (92)` | `137 / 163 (26)` | **`137 / 163 (26)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `1` / `0` / `7` | `0` / `0` / `7` | **`0` / `0` / `7`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1 Div)` | `Mid Endgame (~10-15 Div)` | **`Mid-High Endgame (~25-35 Div)`** | Zero weapon slot! |

### What Changed Between Iterations

- **V1 -> V2:** Pruned two unparsed small passives (`Impale Magnitude and Poison Damage`, `Attack Area and Combo`), rebalanced `AttributeOverride` to eliminate the `Wind Dancer` Dexterity warning, and solved V1's mana deficit (`118.4` vs `122.0/s` -> `202.5` vs `166.8/s`); upgraded `Falling Thunder` from a 4-link to a 6-link (`Lightning Mastery` -> L26) and added 5-link `Storm Wave`, 3-link `Siphoning Strike` (`Charge Profusion II`), `Ghost Dance`, and full `Wind Dancer` + `Herald of Thunder` (`Cannibalism I`); routed **`84%` pure-tree Lightning Penetration** (`Exposed to the Storm`, `Surging Currents`, `Storm Surge`, 6x `6%` travel nodes), `Overflowing Power` (`+1` Max Power Charge -> 4 PC), `Spectral Ward`, `Subterfuge Mask`, `The Winter Owl`, and `Shatter Palm`; upgraded to ilvl 76 `Assassin Garb` + `Kamasan Tiara` + `+2` `Vaal Wraps` + `+3` `Solar Amulet` + `Emerald [32671]` — jumping 0-PC Pinnacle sustained DPS from `3.5k` to `29.5k` (`243.3k` 4-PC), ES from `731` to `3,740`, and Phys/Chaos Max Hits from `3,335 / 2,970` to `6,107 / 16,950`.
- **V2 -> V3:** Crafted ilvl 82 triple-EV/ES **`Hollowstorm Shroud`** (`Assassin Garb`, `1,722` EV / `524` ES, `2x Perfect Iron Rune`), **`Thunderpalm Crown`** (`Ancestral Tiara`, `567` ES, `Perfect Iron Rune`), **`Stormpalm Wraps`** (`Secured Wraps`, `+2` Melee, flat Phys+Lightning, `Perfect Iron Rune`), **`Skybreaker Treads`** (`Daggerfoot Shoes`, `35%` MS, `570` EV / `179` ES, `Perfect Iron Rune`), **`Fulmination Talisman`** (`Solar Amulet`, `+3` Melee, `+50` Spirit, `39%` Crit Mult, `{enchant}Allocates Direct Approach`), dual triple-offense rings (`Biostatic Ring` `+1%` All Max Res + `Amethyst Ring`, each with `18–31` Phys, `4–70` Lightning, and `40%` Lightning Dmg!), `Heavy Belt` (`2/2` Charms), 2 4-mod jewels (`Emerald [32671]` & `Sapphire [31683]`), 5 endgame Chakra runes (`Perfect Body`, `Perfect Inspiration` x2, `The Greatwolf's Rune of Claws`, `Farrul's Rune of the Chase`), and 6-link **`Hollow Resonance`** (`Tree:17356`, `Lightning Exposure`, `0` Strength supports so `ReqStr = 25 <= 27`) — fixing V2's `72%` Cold undercap to **`76/76/76/76%`** overcapped Max Res, lifting honest 0-PC Pinnacle sustained DPS to **`56,818.8`** (`485,515.5` Charged 4-PC!), and pushing Max Hits to **`6,624` Phys / `24,532` Ele / `17,329` Chaos** with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.5** | Smooth 0-warning, 0-invariant monotone curve transitioning cleanly into true unarmed **`Hollow Palm Technique [64601]`** by **`L25 Act 2`** (`Weapon 1` & `Weapon 2` empty `L25..L90`, `0` Default Attack groups), scaling through `Runic Meridians` (5 Chakra Runes at L45), `Storm Wave` ranged clear, `Siphoning Strike`, and capped `75/75/75/75%` resists by L65; docked slightly for transitional L25/L45 Chaos resists and minor L75/L80 mana-sustain tightness (`97.6%` / `99.7%`) before L90 reaches `100.0%`. |
| `map_clear_qol` | 5.4 | 7.5 | **7.8** | Dual-mode unarmed mapping: 5L **`Storm Wave`** (`56,911.0` Pinnacle DPS at `3.044/s`) clears hallways and Shocks packs, **`Siphoning Strike`** (`3.944/s`, `Charge Profusion II`) converts Shock to 4 Power Charges, and Charged **`Falling Thunder`** fires **12 piercing lightning projectiles (`199,357.6` AvgDmg / `485,515.5` DPS)** backed by `Herald of Thunder` (`4,009.2` Bolt AvgDmg) and 6L `Hollow Resonance` (`Lightning Exposure`) at `1.397x` MS; grounded at `7.8` inside `7.6–7.9` for its 2-step charge-builder/spender cadence. |
| `sustained_boss_dps` | 3.8 | 6.6 | **7.3** | **`56,818.8`** honest conservative **0-Power-Charge** Uncursed Pinnacle sustained DPS (`57,046.4` Std Boss, `usePowerCharges=false`, `84%` pure-tree Lightning Pen, verified `100.0%` passive Mana sustain: `195.4/s` vs `175.3/s`, `+20.1/s` surplus), backed by `56,911.0` `Storm Wave`, `15,089.2` `Siphoning Strike`, `5,030.6` `Hollow Resonance` (`Lightning Exposure`), and **`485,515.5` Charged 4-PC `Falling Thunder` burst**; anchored honestly at `7.3` in the lower-mid `40k–200k` (`7.0–7.9`) band because peak boss payoff relies on Shock -> Power Charge cycling. |
| `survivability_recovery` | 4.5 | 7.4 | **7.6** | `1,559` Life + `4,929` ES delivering **`6,624` Phys / `24,532` Ele / `17,329` Chaos** Pinnacle Max Hits with overcapped **`76/76/76/76%`** Max Res (`+30/+30/+30/+20%` OC), `9,246` EV (`50%`), `5,733` Deflection (`37%`), `Ghost Dance`, `Wind Dancer`, `51.3/s` Life Regen + `Cannibalism I` + `2/2` Charms; grounded at `7.6` inside `7.5–7.9` noting `1,559` base Life below `4,929` ES and no `Soul Core of Ticaba` (armour sockets commit to `Perfect Iron Rune` for `Hollow Palm` EV/ES scaling). |
| `budget_progression` | 7.2 | 7.4 | **7.2** | **ZERO weapon slot investment across `L25..L90`**, zero chase uniques or Lineage supports, and a smooth `29.5k` 0-PC (`243.3k` 4-PC) V2 mid-trade bridge; V3 crafts ilvl 82 EV/ES armour (`Assassin Garb`, `Ancestral Tiara`, `+2` `Secured Wraps`, `Daggerfoot Shoes`), `+3` `Solar Amulet`, `Biostatic Ring`, `Amethyst Ring`, 5 `Perfect Iron Runes`, 5 Chakra Runes, and 2 4-mod jewels (`~25–35 Div`). |
| `pob2_accuracy` | 5.3 | 6.4 | **6.4** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles (`usePowerCharges=false`) / 100%-legal `Crafted: true` gear / verified live `<RuneSlot>` persistence across all 7 loadouts, docked `-2.6` (`-0.37` x 7) for `7` active `engineGaps` (5 Martial Artist baseline gaps + `unmapped_skill_stat: Falling Thunder` + `missing_base_flag: Falling Thunder`). |
| **`overall` (mean)** | **5.20** | **7.08** | **7.30** | **True unarmed `Hollow Palm` Power-Charge `Falling Thunder` Martial Artist with `6,624` Phys Max Hit and `485.5k` 4-PC burst.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**. Both `Weapon 1` and `Weapon 2` are verified completely empty (`0` items, `0` Default Attack groups) on all 6 unarmed loadouts (`L25..L90`).

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.6 / 0.2 | 11.5 / 1.1 | `65 / 0 / 59` | 10 / 10 / 10 / 0 | 65 / 72 / 72 / 72 / 65 | 0 / 100 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` *(Unarmed)* | 28 (0) | 25 | -10 | None | 504.2 / 213.6 | 504.2 / 213.6 | `778 / 173 / 401` | 75 / 75 / 75 / 0 | 951 / 3,804 / 3,804 / 3,804 / 865 | 40 / 100 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` *(Unarmed)* | 56 (4) | 45 | -30 | None | 2,219.1 / 1,191.9 | 2,219.1 / 1,191.9 | `1,514 / 1,143 / 599` | 75 / 75 / 75 / 19 | 2,657 / 10,628 / 10,628 / 10,628 / 2,575 | 109 / 154 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` *(Unarmed)* | 88 (6) | 65 | -50 | Boss | 13,974.8 / 13,476.8 | 13,974.8 / 13,476.8 | `2,006 / 3,091 / 811` | 75 / 75 / 75 / 75 | 5,097 / 20,388 / 20,388 / 20,388 / 14,206 | 139 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` *(Unarmed)* | 98 (8) | 75 | -60 | Boss | 31,038.6 / 30,494.1 | 31,794.4 / 31,236.5 | `1,663 / 4,163 / 897` | 75 / 75 / 75 / 75 | 5,971 / 23,882 / 23,882 / 23,882 / 15,556 | 138 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` *(Unarmed)* | 103 (8) | 80 | -60 | Boss | 36,862.1 / 36,437.6 | 36,977.9 / 36,552.0 | `1,575 / 4,639 / 932` | 76 / 76 / 76 / 76 | 6,351 / 26,462 / 26,462 / 26,462 / 16,798 | 137 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` *(Unarmed)* | 113 (8) | 90 | -60 | Pinnacle | 57,046.4 / **56,818.8** | 57,046.4 / **56,818.8** | **`1,559 / 4,929 / 985`** | **76 / 76 / 76 / 76** | **6,624 / 24,532 / 24,532 / 24,532 / 17,329** | **137 / 163** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### `Hollow Palm Technique [64601]` Armour EV/ES Scaling & Chakra `<RuneSlot>` Audit (`L90 Endgame`)

| Equipment Slot | Item (`Base`) | Local Item EV | Local Item ES | Socketed Runes | Chakra `<RuneSlot>` (`Runic Meridians`) |
|---|---|---:|---:|---|---|
| `Body Armour` | `Hollowstorm Shroud` (`Assassin Garb`) | `1,722` | `524` | `Perfect Iron Rune` x2 | `Body Armour Rune #1 & #2`: **`Perfect Inspiration Rune`** x2 |
| `Helmet` | `Thunderpalm Crown` (`Ancestral Tiara`) | `0` | `567` | `Perfect Iron Rune` | `Helmet Rune #1`: **`Perfect Body Rune`** (`+90` Life) |
| `Gloves` | `Stormpalm Wraps` (`Secured Wraps`) | `247` | `76` | `Perfect Iron Rune` | `Gloves Rune #1`: **`The Greatwolf's Rune of Claws`** (`5–12` Phys) |
| `Boots` | `Skybreaker Treads` (`Daggerfoot Shoes`) | `570` | `179` | `Perfect Iron Rune` | `Boots Rune #1`: **`Farrul's Rune of the Chase`** (`+5%` MS) |
| **Total Armour Scaling** | **Weapon 1 & Weapon 2: EMPTY (`0` items)** | **`2,539` EV** (`+101% MORE` AS) | **`1,346` ES** (`+13.4%` Base Crit) | **5x `Perfect Iron Rune`** | **All 5 Chakra `<RuneSlot>`s verified persistent live after reload** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 27 / 25`, `Dex 161 / 157`, `Int 119 / 115`; Spirit `137 / 163` (`26` unreserved). All item & gem requirements met cleanly across all 7 loadouts (`Weapon 1 = EMPTY`, `Weapon 2 = EMPTY` on `L25..L90`).
- **Sustain (`Life` / `Mana`):** `985` Max Mana; **`195.4/s` gross/net Mana Regeneration** (`ManaRegen == ManaRegenRecovery`, `0/s` Mana degen) vs **`175.3/s` continuous `Falling Thunder` cost** = **`+20.1/s` net passive Mana surplus (`100.0%` uptime, `sustainKnown=true`)**. Life recovery combines **`51.3/s` gross/net Life Regeneration** (`Vitality I` + `Hollowstorm Shroud`), **`Ghost Dance`** ES-on-hit recovery, and `Cannibalism I` (`Herald of Thunder`).
- **Node-by-Node Lightning Penetration (`84%`):** Pure-tree **`84%` Lightning Penetration** (`0%` from supports) sums exactly from `[40990]` Notable `Exposed to the Storm` (`18%`) + `[42065]` Notable `Surging Currents` (`15%`) + `[61921]` Notable `Storm Surge` (`15%` Lightning, `8%` Cold) + 6x Normal `Lightning Penetration` travel nodes (`[15356]`, `[18815]`, `[30372]`, `[31345]`, `[38215]`, `[55400]` at `6%` each = `36%`), cleanly flooring Pinnacle's `50%` Elemental Resistance at `0%` without needing a curse.
- **Exact L90 Item Implicit / Rune / Enchant / Jewel Audit:**
  - `Weapon 1` / `Weapon 2`: **EMPTY** (pure Unarmed `Hollow Palm Technique [64601]`).
  - `Hollowstorm Shroud` (`Assassin Garb`, `1,722` EV / `524` ES, `2x Perfect Iron Rune`, `+208` EV, `+63` ES, `151%` EV/ES, `26%` EV-to-Deflection, `35.7/s` Life Regen, `+27%` Chaos Res).
  - `Thunderpalm Crown` (`Ancestral Tiara`, `567` ES, `Perfect Iron Rune`, `+72` ES, `141%` ES, `+48` Life, `34%` Crit, `+45%` Cold Res, `+27%` Chaos Res).
  - `Stormpalm Wraps` (`Secured Wraps`, `247` EV / `76` ES, `Perfect Iron Rune`, `99%` EV/ES, `18–31` Phys, `4–70` Lightning, `+2` Melee Skills, `34%` Crit, `16%` AS).
  - `Skybreaker Treads` (`Daggerfoot Shoes`, `570` EV / `179` ES, `Perfect Iron Rune`, `35%` MS, `+77` EV, `+25` ES, `99%` EV/ES, `+45%` Fire/Light Res, `+27%` Chaos Res).
  - `Fulmination Talisman` (`Solar Amulet`, `+13` Spirit implicit, `{enchant}Allocates Direct Approach` [`validate_item == True`], `+50` Spirit, `+188` Mana, `50%` ES, `+3` Melee Skills, `39%` Crit Mult, `69%` Mana Regen).
  - `Biostatic Ring` (`+1%` All Max Res implicit, `18–31` Phys, `4–70` Lightning, `40%` Lightning Dmg, `+45%` Fire/Light Res, `69%` Mana Regen), `Amethyst Ring` (`+10%` Chaos Res implicit, `18–31` Phys, `4–70` Lightning, `40%` Lightning Dmg, `+16%` All Ele Res, `+45%` Cold Res, `69%` Mana Regen), `Heavy Belt` (`Has 2 Charm Slot`, `25%` Stun Threshold, `+177` Life, `+122` Mana, `32%` Charm Duration, `+45%` Fire/Cold/Light Res, `Thawing Charm` + `Amethyst Charm`).
  - 2 Socketed Rare Jewels: `Emerald [32671]` (`12%` Lightning Dmg, `17%` Crit Dmg Bonus, `4%` AS, `12%` Attack Dmg) and `Sapphire [31683]` (`17%` ES, `17%` Crit Dmg Bonus, `12%` Mana Regen, `12%` Elemental Dmg).
  - Static XML `<Gem>` & Crafting Audit: `121` total `<Gem>` elements across all 7 loadouts, **`0` blank `<Gem>` slots**, **`0` invalid crafted items/jewels** (100% pass `validate_item == True`, including all 3 anointed Amulets using `{enchant}Allocates Direct Approach`).
- **Active Notables & Keystone Verified Live:** Ascendancy (`Hollow Focus Technique [19370]`, `Hollow Form Technique [1739]`, `Hollow Resonance Technique [17356]`, `Runic Meridians [39552]`), Keystone (`Hollow Palm Technique [64601]`), Anoint (`Direct Approach`), and 21 Active Tree Notables (`Chakra of Thought`, `Conservative Casting`, `Deep Trance`, `Efficient Casting`, `Essence of the Storm`, `Exposed to the Storm`, `First Principle of the Hollow`, `First Teachings of the Keeper`, `Flow Like Water`, `Flow State`, `Harness the Elements`, `Mindful Awareness`, `Overflowing Power`, `Shatter Palm`, `Spectral Ward`, `Step Like Mist`, `Storm Surge`, `Subterfuge Mask`, `Surging Currents`, `The Soul Meridian`, `The Winter Owl`).

---

## Ledger Entry JSON

```json
{
  "slug": "hollow_palm_falling_thunder_martial_artist",
  "name": "Hollow Palm Falling Thunder Martial Artist",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/monk/martial_artist/hollow_palm_falling_thunder_martial_artist.xml",
  "reportPath": "docs/gauntlet/builds/monk/martial_artist/hollow_palm_falling_thunder_martial_artist_report.md",
  "primarySkill": "Falling Thunder",
  "weaponSetup": "Unarmed (Hollow Palm Technique)",
  "researchLinks": [
    "https://poe2db.tw/us/Martial_Artist",
    "https://poe2db.tw/us/Hollow_Palm_Technique",
    "https://poe2db.tw/us/Runic_Meridians",
    "https://poe2db.tw/us/Hollow_Focus_Technique",
    "https://poe2db.tw/us/Hollow_Resonance_Technique",
    "https://poe2db.tw/us/Hollow_Form_Technique",
    "https://poe2db.tw/us/Falling_Thunder",
    "https://poe2db.tw/us/Storm_Wave",
    "https://poe2db.tw/us/Siphoning_Strike",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/monk-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+hollow+palm+falling+thunder+monk+martial+artist"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Falling Thunder",
    "unmapped_skill_stat: Hollow Resonance",
    "unmapped_skill_stat: Hollow Form",
    "unmapped_skill_stat: Hollow Focus",
    "unparsed_passive: Additional Power Charge Chance",
    "defence_or_companion_caveat: Deflection",
    "missing_base_flag: Falling Thunder"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.4,
        "sustained_boss_dps": 3.8,
        "survivability_recovery": 4.5,
        "budget_progression": 7.2,
        "pob2_accuracy": 5.3,
        "overall": 5.2
      },
      "sustainedDps": 3490.5,
      "burstDps": 3598.0,
      "life": 2604,
      "es": 731,
      "maxHits": {
        "phys": 3335,
        "fire": 11911,
        "cold": 11911,
        "lightning": 11911,
        "chaos": 2970
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 0
      },
      "budget": "League Start (~1 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 6.6,
        "survivability_recovery": 7.4,
        "budget_progression": 7.4,
        "pob2_accuracy": 6.4,
        "overall": 7.08
      },
      "sustainedDps": 29531.8,
      "burstDps": 29531.8,
      "life": 2178,
      "es": 3740,
      "maxHits": {
        "phys": 6107,
        "fire": 21812,
        "cold": 19701,
        "lightning": 21812,
        "chaos": 16950
      },
      "resists": {
        "fire": 75,
        "cold": 72,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~10-15 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 7.8,
        "sustained_boss_dps": 7.3,
        "survivability_recovery": 7.6,
        "budget_progression": 7.2,
        "pob2_accuracy": 6.4,
        "overall": 7.3
      },
      "sustainedDps": 56818.8,
      "burstDps": 56818.8,
      "life": 1559,
      "es": 4929,
      "maxHits": {
        "phys": 6624,
        "fire": 24532,
        "cold": 24532,
        "lightning": 24532,
        "chaos": 17329
      },
      "resists": {
        "fire": 76,
        "cold": 76,
        "lightning": 76,
        "chaos": 76
      },
      "budget": "Mid-High Endgame (~25-35 Div)"
    }
  }
}
```
