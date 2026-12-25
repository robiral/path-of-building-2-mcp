# Hollow Resonance Quarterstaff Crit Martial Artist (Monk — Martial Artist)

## Overview

- **Class / Ascendancy:** Monk — Martial Artist (`Runic Meridians [39552]` -> `Hollow Focus Technique [19370]` -> `Hollow Resonance Technique [17356]` -> `Hollow Form Technique [1739]`; **8 ascendancy points**, explicitly avoiding `Martial Adept [41751]`, which PoB2 `v0.26.0` mis-parses as `-0.2 BASE EnergyShield`)
- **Primary Skill & Loop:** Quarterstaff Cold Crit **`Ice Strike`** (Level 20 Q20 scaled to **Level 30** via `+5` Melee Skills `Sinister Quarterstaff`, `+3` Melee Skills `Solar Amulet`, and `+2` Melee Skills `Secured Wraps`; 6-link: `Cold Attunement`, `Elemental Armament II`, `Concentrated Area`, `Pinpoint Critical`, `Rapid Attacks II`) delivering **`109,757.4`** honest uncursed Pinnacle Sustained DPS (`109,977.2` Standard Boss; `58.01%` Crit x `2.91` Crit Multiplier at `5.229` attacks/sec -> ~3.03 crits/sec; `Ice Strike (Third Strike)` SS2: **`45,702.5`** AvgHit / **`120,020.2`** DPS). Rapid critical hits continuously trigger the ascendancy's 6-link **`Hollow Resonance`** (`Tree:17356`, `includeInFullDPS="false"`, supported with `Cold Attunement`, `Elemental Armament II`, `Concentrated Area`, `Supercritical`, `Deliberation`: **`8,905.8`** AvgHit / **`17,811.5`** DPS at `0.50s` CD) alongside **`Tempest Bell`** (`includeInFullDPS="false"`, 5-link with `Elemental Armament II`, `Concentrated Area`, `Supercritical`, `Deliberation`: **`3,264.5`** AvgHit / **`6,182.8`** DPS at `0.528s` CD), tree-granted **`Hollow Focus`** (`Tree:19370`: **`2,041.9`** AvgHit / **`982.1`** DPS at `2.079s` CD), **`Herald of Ice`** (`includeInFullDPS="false"`, 4-link with `Cold Attunement`, `Elemental Armament II`, `Cannibalism I` — SS2 `Explosion`: **`15,425.6`** AvgDmg per shatter + life-on-kill), **`Wind Dancer`** (`Precision I`, `Clarity II`, `Vitality I` — natively `maintained` in `combat_options.lua`), and **`Ghost Dance`**. PoB2's auto-created Quarterstaff default-attack group (`Quarterstaff Strike` / `MeleeQuarterstaffPlayer`) is supported with `Rapid Attacks I` across all 7 loadouts (using PoB2's native `removed="true"` cache on `L1..L80`) for **0 `unsupported_default_attack` invariants**.
- **Ascendancy & Chakra Engine (`Runic Meridians` + `Hollow Focus` + `Hollow Resonance` + `Hollow Form`):** All four allocated Martial Artist ascendancy notables parse cleanly in PoB2 `v0.26.0` (only prerequisite travel small node `[36643]` *Additional Power Charge Chance* has 1 unparsed line, disclosed transparently below). **`Runic Meridians [39552]`** unlocks five permanent non-socket-bound Chakra `<RuneSlot>` tattoos that persist verbatim across XML reload: `Helmet Rune #1` (`Perfect Body Rune`, `+90` Life), `Body Armour Rune #1` & `#2` (`Perfect Inspiration Rune` x2, `+42%` Mana Regen Rate), `Gloves Rune #1` (`The Greatwolf's Rune of Claws`, `Adds 5 to 12 Physical Damage to Attacks`), and `Boots Rune #1` (`Farrul's Rune of the Chase`, `+5%` Movement Speed). **`Hollow Focus Technique [19370]`** and **`Hollow Resonance Technique [17356]`** turn high-frequency `Ice Strike` crits into continuous AoE bell/resonance shockwaves, while **`Hollow Form Technique [1739]`** layers the ascendancy's burst defensive/offensive stance.
- **Defensive Identity:** **`2,187` Life** + **`3,412` Energy Shield** (`Spectral Ward [34324]` converting `Meridian Shroud`'s `2,937` Item EV into flat ES + `Subterfuge Mask [55193]` converting `Hollow Crown`'s `523` Item ES into flat EV), **`78% / 78% / 78% / 76%`** overcapped Maximum Resistances (`+28 / +28 / +28 / +20%` overcap at `L90 Endgame` via `Biostatic Ring`'s `+1%` All Max Res + `Soul Core of Puhuarte` / `Tzamoto` / `Xopec`), **`5,789` Physical / `23,157` Elemental / `17,013` Chaos** live Pinnacle Maximum Hits, **`11,820` Evasion (`55%` Evade)**, **`8,510` Deflection Rating (`49%` Deflect Chance, conservatively excluded from Max Hits by PoB2 `v0.26.0`)**, **`Soul Core of Ticaba`** (`50%` reduced Enemy Critical Damage Bonus), **`Ghost Dance`** + **`Wind Dancer`**, **`57.6/s` Life Regeneration** + `Cannibalism I`, **`Heavy Belt`** (`Has 2 Charm Slot`, `25%` Stun Threshold) with `Thawing` and `Amethyst` Charms, and **`1.397x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/monk/martial_artist/hollow_resonance_quarterstaff_crit_martial_artist.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `auditInvariants`**, and **0 `charm_slot_overflow`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Monk Martial Artist `Runic Meridians` / `Hollow Resonance` / `Ice Strike` & `Tempest Bell` Quarterstaff Crit community guides, PoE2DB mechanics verification, ladder snapshots, and gameplay footage:

- [PoE2DB — Martial Artist Ascendancy](https://poe2db.tw/us/Martial_Artist)
- [PoE2DB — Runic Meridians](https://poe2db.tw/us/Runic_Meridians)
- [PoE2DB — Hollow Focus Technique](https://poe2db.tw/us/Hollow_Focus_Technique)
- [PoE2DB — Hollow Resonance Technique](https://poe2db.tw/us/Hollow_Resonance_Technique)
- [PoE2DB — Hollow Form Technique](https://poe2db.tw/us/Hollow_Form_Technique)
- [PoE2DB — Ice Strike](https://poe2db.tw/us/Ice_Strike)
- [PoE2DB — Tempest Bell](https://poe2db.tw/us/Tempest_Bell)
- [PoE2DB — Sinister Quarterstaff](https://poe2db.tw/us/Sinister_Quarterstaff)
- [Maxroll — PoE2 Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Monk Builds Hub](https://mobalytics.gg/poe-2/monk-builds)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Martial Artist Monk Quarterstaff Crit Ice Strike Hollow Resonance Search](https://www.youtube.com/results?search_query=poe2+martial+artist+monk+quarterstaff+crit+ice+strike+hollow+resonance)

### Gameplay-Driven Reconsiderations

1. **Exact 8-Point Ascendancy Path & Avoiding `Martial Adept [41751]`:** In PoB2 `v0.26.0`, `Martial Adept [41751]` mis-parses its Energy Shield penalty as `-0.2 BASE EnergyShield` instead of a proper scaling mod, while `One with the River [34316]` introduces an unnecessary `unparsed_passive` gap. Committing strictly to `20437 -> 39552 (Runic Meridians)` + `34081 -> 19370 (Hollow Focus Technique) -> 57449 -> 17356 (Hollow Resonance Technique)` + `36643 -> 1739 (Hollow Form Technique)` gives 4/4 cleanly parsed ascendancy notables and keeps the build at the strict 5-gap Martial Artist floor.
2. **Global Non-Socket-Bound Chakra `<RuneSlot>` Persistence (`Runic Meridians [39552]`):** Local socket-bound runes (such as `Iron Rune`) silently reset to `"None"` when placed into Chakra `<RuneSlot>` elements on XML reload. Populating all five slots strictly with verified `canSocketInChakraSlots and not isSocketBound` runes — transitioning from Act 4 resistance/body runes (`Body`, `Desert`, `Glacial`, `Storm`, `Inspiration`) to endgame `Perfect Body Rune`, `Perfect Inspiration Rune` x2, `The Greatwolf's Rune of Claws`, and `Farrul's Rune of the Chase` — persists 100% live after XML reload and directly fixes both mana sustain (`+42%` Mana Regen) and movement speed (`1.397x`).
3. **Clean Non-`mod.extra` Quarterstaff Progression (`Sinister Quarterstaff`):** PoB2 `v0.26.0` leaves unparsed `mod.extra` lines on seven Quarterstaff bases (`Crescent`, `Slicing`, `Smooth`, `Graceful`, `Lunar`, `Razor`, `Dreaming`). Routing exclusively through clean bases (`Wrapped` -> `Gothic` -> `Reaching` -> `Barbarous` -> `Striking` -> **`Sinister Quarterstaff`** at `13%` base Crit Chance, `socketCap = 2`) with `LocalIncreasedPhysicalDamagePercent8`, `LocalAddedColdDamageTwoHand10`, `WeaponElementalDamageOnTwohandWeapon6` (`137%` Elemental Damage with Attacks), `+5` Melee Skills, `66%` local Crit, `28%` local AS, and `2x Perfect Iron Rune` beats both Tri-Physical and lower-crit staves while keeping `0` `mod.extra` errors.
4. **Purging `Close Combat II` Distance-Padding & Supporting `Hollow Resonance` (`Tree:17356`):** Testing revealed that `Close Combat II` inflates raw `CombinedDPS` by `~18%` while contributing `0%` inside `combat_report(enemy="pinnacle")` (where `enemyDistance` resets cleanly). Replacing it with unconditional **`Pinpoint Critical`** produces `100%` `combat_report == CombinedDPS` parity (`109,757.4`) AND boosts Crit Chance to **`58.01%`** (~3.03 crits/sec) to continuously ring **`Hollow Resonance`** (`Tree:17356`), which is properly linked with 5 supports (`Cold Attunement`, `Elemental Armament II`, `Concentrated Area`, `Supercritical`, `Deliberation`) -> **`8,905.8` AvgHit / `17,811.5` DPS** (persisting verbatim on XML reload, while `includeInFullDPS="false"` keeps headline DPS strictly anchored to `Ice Strike`).
5. **Dual EV/ES Cross-Scaling (`Spectral Ward` + `Subterfuge Mask`) & `78%` Overcapped Max Res:** Pairing pure-EV **`Meridian Shroud`** (`Slipstrike Vest`, `2,937` Item EV feeding `Spectral Ward [34324]` flat ES and `26%` EV-to-Deflection) with pure-ES **`Hollow Crown`** (`Ancestral Tiara`, `523` Item ES feeding `Subterfuge Mask [55193]` flat EV), `Biostatic Ring` (`+1%` All Max Res), and `Soul Core of Ticaba` / `Tzamoto` / `Puhuarte` / `Xopec` raises Pinnacle Max Hits from V1's `3,427 / 12,239 / 3,026` to **`5,789` Phys / `23,157` Ele / `17,013` Chaos** with `0` warnings across all 7 loadouts.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All four allocated Martial Artist ascendancy notables (`Runic Meridians`, `Hollow Focus Technique`, `Hollow Resonance Technique`, `Hollow Form Technique`), all 26 active passive-tree notables, `Anoint: Direct Approach`, `Ice Strike` 6L, `Tempest Bell` 5L, `Herald of Ice` 4L, `Wind Dancer`, and `Ghost Dance` parse cleanly (`0` `empty_base_flags`, `0` `penetration_floor_caveat`), leaving the strict **5 active `engineGaps`** Martial Artist floor on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Hollow Resonance` | PoB2 `v0.26.0` leaves internal trigger/resonance stat lines unmapped on the tree-granted skill `Hollow Resonance` (`Tree:17356`). Its 6-link hit (`8,905.8` AvgHit / `17,811.5` DPS at `0.50s` CD) is modeled natively and kept `includeInFullDPS="false"` so headline DPS stays purely `Ice Strike`. |
| `unmapped_skill_stat` | `Hollow Form` | PoB2 `v0.26.0` does not map the active stance stats of tree-granted `Hollow Form` (`Tree:1739`); none of its temporary stance bonuses are assumed in headline DPS or Max Hits. |
| `unmapped_skill_stat` | `Hollow Focus` | PoB2 `v0.26.0` leaves unmapped stat lines on tree-granted `Hollow Focus` (`Tree:19370`); kept `includeInFullDPS="false"` (`2,041.9` AvgHit / `982.1` DPS at `2.079s` CD) and excluded from headline DPS. |
| `unparsed_passive` | `Additional Power Charge Chance` | Mandatory prerequisite small ascendancy node `[36643]` leading to `Hollow Form Technique [1739]` has 1 unparsed modifier line (`Chance to gain an additional Power Charge`). The build does not assume any Power Charges in XML or headline calculations. |
| `defence_or_companion_caveat` | `Deflection` | PoB2 `v0.26.0` excludes flat base `DeflectionRating` from scaling and omits Deflection (`8,510` rating = `49%` Deflect Chance) from Maximum Hit Taken below `100%`. Live-game hit mitigation against deflected hits exceeds our conservative Max Hit figures. |

*(Note: `Tempest Bell` shockwaves [`6,182.8` DPS], 6-link `Hollow Resonance` crit procs [`17,811.5` DPS], `Hollow Focus` [`982.1` DPS], `Herald of Ice` shatter explosions [`15,425.6` AvgDmg], Chill/Freeze crowd control, and `Ice Strike`'s heavier Third Strike [`120,020.2` DPS] are all conservatively excluded from headline `combat_report` DPS for strict honesty.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS and secondary skills separated cleanly). Zero fake config toggles, zero inflated `windDancerStacks`, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Ice Strike`)** *(Std Boss)* | `2,779.4` *(3,859.4)* | `66,091.3` *(66,204.1)* | **`109,757.4`** *(109,977.2; 3rd Strike: `120,020.2`)* | **+3,848.9%** |
| **Pinnacle Burst DPS (`Ice Strike`)** | `2,779.4` | `66,091.3` | **`109,757.4`** (`100.0%` sustain parity) | **+3,848.9%** |
| **Secondary Skills (`includeInFullDPS=false`)** | Unlinked starter | Linked `Tempest Bell` + bare `Hollow Resonance` | **`Hollow Resonance` 6L: `17,811.5` DPS (`8,905.8` Avg); `Tempest Bell` 5L: `6,182.8` DPS; `HoI` Expl: `15,425.6` Avg** | Full resonance loop |
| **Sustained Uptime (Passive Mana Regen vs Cost)** | `100.0%` (`136.4/s` vs `115.3/s`) | `100.0%` (`278.8/s` vs `211.8/s`) | **`100.0%`** (`262.9/s` vs `230.1/s`, **`+32.8/s` net**, `0/s` degen) | **+126.5/s Regen** |
| **Speed / Crit / Crit Mult / AvgDmg** | `3.49/s` / `19.76%` x `3.50` / `795.6` | `5.04/s` / `56.63%` x `2.50` / `13,105.0` | **`5.229/s` / `58.01%` x `2.91` / `20,990.1`** (`100%` Hit) | **+2,538% AvgDmg** |
| **Life / Energy Shield / Mana** | `2,625 / 802 / 907` | `2,338 / 3,023 / 1,356` | **`2,187 / 3,412 / 1,193`** | **+325.4% ES** |
| **Evasion / Deflection / Movement Speed** | `2,785 (24%)` / `0 (0%)` / `1.300x` | `10,035 (52%)` / `6,924 (42%)` / `1.300x` | **`11,820 (55%)` / `8,510 (49%)` / `1.397x`** | **+324% EV / +49% Defl** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,427 / 12,239 / 12,239 / 12,239 / 3,026` | `5,564 / 19,873 / 18,548 / 19,873 / 16,211` | **`5,789 / 23,157 / 23,157 / 23,157 / 17,013`** | **+69% Phys / +462% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 0%` | `75 / 73 / 75 / 75%` | **`78 / 78 / 78 / 76%`** (`+28/+28/+28/+20%` OC) | **+3/+3/+3/+76%** |
| **Spirit (Reserved / Total / Unreserved)** | `70 / 162 (92)` | `137 / 162 (25)` | **`137 / 163 (26)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `1` / `1` / `4` | `0` / `0` / `5` | **`0` / `0` / `5`** (all 7 loadouts) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Quarterstaff |

### What Changed Between Iterations

- **V1 -> V2:** Fixed the `Wind Dancer` Dexterity warning via `AttributeOverride` rebalancing (`Dex 116 -> 161`) and eliminated the `unsupported_default_attack` invariant by supporting `Quarterstaff Strike` with `Rapid Attacks I`; upgraded `Ice Strike` from a 4-link to a 6-link (`Cold Attunement`, `Elemental Armament II`, `Concentrated Area`, `Pinpoint Critical`, `Rapid Attacks II`) and added 5-link `Tempest Bell`, `Ghost Dance`, `Herald of Ice` (`Cannibalism I`), and full `Wind Dancer` (`Precision I`, `Clarity II`, `Vitality I`); routed **`78%` pure-tree Cold Penetration** (`Piercing Ice`, `Storm Swell`, `Exposed to the Cosmos`, 5x `6%` Cold Pen travel nodes), `Spectral Ward`, `Subterfuge Mask`, `The Winter Owl`, `Whirling Assault`, `Martial Artistry`, `Shatter Palm`, and `Allocates Direct Approach`; upgraded to a mid-trade `Sinister Quarterstaff` + ilvl 76 EV/ES gear + 1 `Sapphire` jewel — jumping Pinnacle sustained DPS from `2.8k` to `66.1k`, ES from `802` to `3,023`, and Chaos Max Hit from `3,026` to `16,211`.
- **V2 -> V3:** Crafted ilvl 82 **`Frostbell Sovereign`** (`Sinister Quarterstaff`, `178%` Phys, `113–171` Cold, `137%` Ele Attack Dmg, `+5` Melee Skills, `66%` Crit, `28%` AS, `2x Perfect Iron Rune`), **`Meridian Shroud`** (`Slipstrike Vest`, `2,937` EV, `26%` EV-to-Deflection, `35.7/s` Life Regen, `Perfect Iron Rune` + `Soul Core of Ticaba`), **`Hollow Crown`** (`Ancestral Tiara`, `523` ES, `Soul Core of Tzamoto`), **`Resonance Grips`** (`Secured Wraps`, `+2` Melee, flat Phys+Cold, `16%` AS, `34%` Crit, `Soul Core of Puhuarte`), **`Miststep Treads`** (`Daggerfoot Shoes`, `35%` MS, `Soul Core of Xopec`), **`Chimeheart Talisman`** (`Solar Amulet`, `+3` Melee, `+50` Spirit, `39%` Crit Mult, `{enchant}Allocates Direct Approach`), `Biostatic Ring` (`+1%` All Max Res), `Amethyst Ring`, `Heavy Belt` (`2/2` Charms), 2 4-mod jewels (`Sapphire [32671]` & `Emerald [31683]`), 5 endgame Chakra runes (`Perfect Body`, `Perfect Inspiration` x2, `The Greatwolf's Rune of Claws`, `Farrul's Rune of the Chase`), and properly linked 6-link **`Hollow Resonance`** (`Tree:17356`: `8,905.8` AvgHit / `17,811.5` DPS) — fixing V2's `73%` Cold undercap to **`78/78/78/76%`** overcapped Max Res, lifting Pinnacle sustained DPS to **`109,757.4`**, and pushing Max Hits to **`5,789` Phys / `23,157` Ele / `17,013` Chaos** with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.5** | Smooth 0-warning, 0-invariant monotone curve (`L1 Wrapped` -> `L25 Gothic + Wind Dancer` -> `L45 Reaching + Runic Meridians [5 Chakra Runes] + Hollow Focus + Tempest Bell + Herald of Ice` -> `L65 Barbarous + Hollow Resonance + capped 75/75/75/75%` -> `L75..L90` full 8-pt ascendancy + `Sinister Quarterstaff`) with legal belt-matched Charms (`0/0 -> 1/2 -> 2/2`); docked slightly for transitional L25 `0%` and L45 `19%` Chaos resists before L65. |
| `map_clear_qol` | 5.5 | 7.4 | **7.6** | Fast `5.229/s` `Ice Strike` dash-strikes at `1.397x` movement speed (`Farrul's Rune of the Chase`) shattering packs into `Herald of Ice` (`15,425.6` Explosion AvgDmg) and crit-triggered 6-link `Hollow Resonance` shockwaves (`8,905.8` AvgHit at `0.50s` CD, ~3.03 crits/s); grounded honestly inside the `7.6–7.9` melee-dash + Herald/shockwave band below instant ranged screen-clear. |
| `sustained_boss_dps` | 3.5 | 7.2 | **7.5** | **`109,757.4`** honest Uncursed Pinnacle sustained DPS (`109,977.2` Std Boss; `Ice Strike (Third Strike)` `120,020.2` DPS; `78%` pure-tree Cold Pen; `58.01%` Crit x `2.91` CM) at verified `100.0%` passive Mana sustain (`262.9/s` vs `230.1/s`, `+32.8/s` surplus), backed by `Tempest Bell` 5L (`6,182.8` DPS), 6L `Hollow Resonance` (`17,811.5` DPS), and `Hollow Focus` (`982.1` DPS); anchored squarely in the middle of the `40k–200k` (`7.0–7.9`) band. |
| `survivability_recovery` | 4.6 | 7.2 | **7.7** | `2,187` Life + `3,412` ES delivering **`5,789` Phys / `23,157` Ele / `17,013` Chaos** Pinnacle Max Hits with overcapped **`78/78/78/76%`** Max Res, `11,820` EV (`55%`), `8,510` Deflection (`49%`), `Soul Core of Ticaba` (`-50%` Enemy Crit Bonus), `Ghost Dance`, `Wind Dancer`, `57.6/s` Life Regen + `Cannibalism I` + `2/2` Charms, and Cold Freeze crowd control; grounded at `7.7` inside `7.5–7.9` noting `0` Block/Armour and `2,187` base Life beneath ES. |
| `budget_progression` | 7.0 | 7.1 | **6.7** | Single weapon set (`Sinister Quarterstaff`) with zero chase uniques or Lineage supports and a `66.1k` V2 mid-trade bridge, while V3 crafts full ilvl 82 6-affix rares (`+5` Melee `Sinister Quarterstaff`, `+3` Melee `Solar Amulet`, `Biostatic Ring`, 4 Soul Cores, 5 endgame Chakra Runes, and 2 4-mod jewels, `~35–50 Div`). |
| `pob2_accuracy` | 5.8 | 7.0 | **7.0** | Base `9.0` for `0` warnings / `0` `auditInvariants` / `0` fake toggles / 100%-legal `Crafted: true` gear / verified live `<RuneSlot>` persistence across all 7 loadouts, docked `-2.0` (`-0.4` x 5) for the `5` active Martial Artist `engineGaps` (`Hollow Resonance`, `Hollow Form`, `Hollow Focus`, `Additional Power Charge Chance`, `Deflection`). |
| **`overall` (mean)** | **5.23** | **7.18** | **7.33** | **High-crit `Ice Strike` + 6L `Hollow Resonance` Quarterstaff Martial Artist with `78%` Max Res and verified Chakra persistence.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.1 / 0.2 | 9.8 / 1.1 | `65 / 0 / 59` | 10 / 10 / 10 / 0 | 65 / 72 / 72 / 72 / 65 | 0 / 100 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 293.7 / 148.8 | 293.7 / 148.8 | `831 / 212 / 412` | 75 / 75 / 75 / 0 | 1,043 / 4,172 / 4,172 / 4,172 / 937 | 40 / 100 | `1/2` (`Linen Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 2,531.1 / 1,612.7 | 2,531.1 / 1,612.7 | `1,514 / 1,290 / 689` | 75 / 75 / 75 / 19 | 2,804 / 11,216 / 11,216 / 11,216 / 2,665 | 120 / 154 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 17,670.6 / 17,579.1 | 17,670.6 / 17,579.1 | `2,342 / 3,016 / 1,124` | 75 / 75 / 75 / 75 | 5,358 / 21,432 / 21,432 / 21,432 / 15,400 | 139 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 53,576.7 / 53,200.4 | 53,576.7 / 53,200.4 | `2,162 / 3,053 / 1,277` | 75 / 75 / 75 / 75 | 5,215 / 20,860 / 20,860 / 20,860 / 14,754 | 138 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 64,062.7 / 63,744.6 | 64,062.7 / 63,744.6 | `2,056 / 3,392 / 1,116` | 78 / 78 / 78 / 76 | 5,448 / 24,764 / 24,764 / 24,764 / 15,633 | 137 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 109,977.2 / **109,757.4** | 109,977.2 / **109,757.4** | **`2,187 / 3,412 / 1,193`** | **78 / 78 / 78 / 76** | **5,789 / 23,157 / 23,157 / 23,157 / 17,013** | **137 / 163** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### `Runic Meridians [39552]` Live Chakra `<RuneSlot>` Persistence Audit

| Chakra Slot | `L45 Act 4` | `L65 Act 6` & `L75 Early Maps` | `L80 Mid Maps` & `L90 Endgame` | Live Reload Status |
|---|---|---|---|---|
| `Helmet Rune #1` | `Body Rune` | `Perfect Body Rune` | **`Perfect Body Rune`** (`+90` Life) | Verified persistent (`!= "None"`) |
| `Body Armour Rune #1` | `Desert Rune` | `Perfect Desert Rune` | **`Perfect Inspiration Rune`** (`+21%` Mana Regen) | Verified persistent (`!= "None"`) |
| `Body Armour Rune #2` | `Glacial Rune` | `Perfect Glacial Rune` | **`Perfect Inspiration Rune`** (`+21%` Mana Regen) | Verified persistent (`!= "None"`) |
| `Gloves Rune #1` | `Storm Rune` | `Perfect Storm Rune` | **`The Greatwolf's Rune of Claws`** (`Adds 5 to 12 Phys to Attacks`) | Verified persistent (`!= "None"`) |
| `Boots Rune #1` | `Inspiration Rune` | `Perfect Inspiration Rune` | **`Farrul's Rune of the Chase`** (`+5%` Movement Speed) | Verified persistent (`!= "None"`) |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes & Spirit:** `Str 32 / 30`, `Dex 161 / 157`, `Int 119 / 115`; Spirit `137 / 163` (`26` unreserved). All item & gem requirements met cleanly across all 7 loadouts.
- **Sustain (`Life` / `Mana`):** `1,193` Max Mana; **`262.9/s` gross/net Mana Regeneration** (`ManaRegen == ManaRegenRecovery`, `0/s` Mana degen) vs **`230.1/s` continuous `Ice Strike` cost** = **`+32.8/s` net passive Mana surplus (`100.0%` uptime, `sustainKnown=true`)**. Life recovery combines **`57.6/s` gross/net Life Regeneration** (`Vitality I` + `Meridian Shroud`), **`Ghost Dance`** ES-on-hit recovery, and `Cannibalism I` (`Herald of Ice`).
- **Node-by-Node Cold Penetration (`78%`):** Pure-tree **`78%` Cold Penetration** (`0%` from supports) sums exactly from `[9421]` Notable `Piercing Ice` (`15%`) + `[336]` Notable `Storm Swell` (`15%` Cold, `8%` Lightning) + `[55835]` Notable `Exposed to the Cosmos` (`18%`) + 5x Normal `Cold Penetration` travel nodes (`[4806]`, `[28086]`, `[44891]`, `[54557]`, `[57088]` at `6%` each = `30%`), cleanly flooring Pinnacle's `50%` Elemental Resistance at `0%` without relying on a curse.
- **Exact L90 Item Implicit / Rune / Enchant / Jewel Audit:**
  - `Frostbell Sovereign` (`Sinister Quarterstaff`, clean non-`mod.extra`, `2x Perfect Iron Rune`: `40%` Phys + Bonded Broken Armour effect, `178%` Phys, `113–171` Cold, `137%` Ele Attack Dmg, `+5` Melee Skills, `66%` Crit, `28%` AS).
  - `Meridian Shroud` (`Slipstrike Vest`, `2,937` EV, `Perfect Iron Rune` + `Soul Core of Ticaba` [`50%` reduced Enemy Crit Bonus], `+384` EV, `151%` EV, `26%` EV-to-Deflection, `35.7/s` Life Regen, `+27%` Chaos Res).
  - `Hollow Crown` (`Ancestral Tiara`, `523` ES, `Soul Core of Tzamoto` [`+2%` Max Cold Res], `+72` ES, `141%` ES, `+48` Life, `34%` Crit, `+45%` Cold Res, `+27%` Chaos Res).
  - `Resonance Grips` (`Secured Wraps`, `113` EV / `35` ES, `Soul Core of Puhuarte` [`+2%` Max Fire Res], `18–31` Phys, `24–37` Cold, `+157` Life, `+2` Melee Skills, `34%` Crit, `16%` AS).
  - `Miststep Treads` (`Daggerfoot Shoes`, `334` EV / `103` ES, `Soul Core of Xopec` [`+2%` Max Lightning Res], `35%` MS, `99%` EV/ES, `+157` Life, `+45%` Fire/Light Res, `+27%` Chaos Res).
  - `Chimeheart Talisman` (`Solar Amulet`, `+13` Spirit implicit, `{enchant}Allocates Direct Approach` [`validate_item == True`], `+50` Spirit, `+188` Mana, `50%` ES, `+3` Melee Skills, `39%` Crit Mult, `69%` Mana Regen).
  - `Biostatic Ring` (`+1%` All Max Res implicit, `24–37` Cold, `+137` Life, `+178` Mana, `+45%` Fire/Light Res, `69%` Mana Regen), `Amethyst Ring` (`+10%` Chaos Res implicit, `18–31` Phys, `24–37` Cold, `+137` Life, `+16%` All Ele Res, `+45%` Cold Res, `69%` Mana Regen), `Heavy Belt` (`Has 2 Charm Slot`, `25%` Stun Threshold, `+177` Life, `+122` Mana, `32%` Charm Duration, `+45%` Fire/Cold/Light Res, `Thawing Charm` + `Amethyst Charm`).
  - 2 Socketed Rare Jewels: `Sapphire [32671]` (`12%` Cold Dmg, `17%` ES, `17%` Crit Dmg Bonus, `12%` Mana Regen) and `Emerald [31683]` (`17%` EV, `17%` Crit Dmg Bonus, `4%` AS, `12%` Quarterstaff Dmg).
  - Static XML `<Gem>` & Crafting Audit: `120` total `<Gem>` elements across all 7 loadouts, **`0` blank `<Gem>` slots**, **`0` invalid crafted items/jewels** (100% pass `validate_item == True`, including all 3 anointed Amulets using `{enchant}Allocates Direct Approach`).
- **Active Notables Verified Live:** Ascendancy (`Hollow Focus Technique [19370]`, `Hollow Form Technique [1739]`, `Hollow Resonance Technique [17356]`, `Runic Meridians [39552]`), Keystones (`None`), Anoint (`Direct Approach`), and 26 Active Tree Notables (`Chakra of Thought`, `Conservative Casting`, `Dampening Shield`, `Deep Trance`, `Efficient Casting`, `Essence of the Mountain`, `Exposed to the Cosmos`, `First Principle of the Hollow`, `First Teachings of the Keeper`, `Flow Like Water`, `Flow State`, `Harness the Elements`, `Mana Blessing`, `Martial Artistry`, `Mindful Awareness`, `Open Mind`, `Piercing Ice`, `Pure Energy`, `Shatter Palm`, `Spectral Ward`, `Step Like Mist`, `Storm Swell`, `Subterfuge Mask`, `The Soul Meridian`, `The Winter Owl`, `Whirling Assault`).

---

## Ledger Entry JSON

```json
{
  "slug": "hollow_resonance_quarterstaff_crit_martial_artist",
  "name": "Hollow Resonance Quarterstaff Crit Martial Artist",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/monk/martial_artist/hollow_resonance_quarterstaff_crit_martial_artist.xml",
  "reportPath": "docs/gauntlet/builds/monk/martial_artist/hollow_resonance_quarterstaff_crit_martial_artist_report.md",
  "primarySkill": "Ice Strike",
  "weaponSetup": "2H Quarterstaff (Sinister Quarterstaff)",
  "researchLinks": [
    "https://poe2db.tw/us/Martial_Artist",
    "https://poe2db.tw/us/Runic_Meridians",
    "https://poe2db.tw/us/Hollow_Focus_Technique",
    "https://poe2db.tw/us/Hollow_Resonance_Technique",
    "https://poe2db.tw/us/Hollow_Form_Technique",
    "https://poe2db.tw/us/Ice_Strike",
    "https://poe2db.tw/us/Tempest_Bell",
    "https://poe2db.tw/us/Sinister_Quarterstaff",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/monk-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+martial+artist+monk+quarterstaff+crit+ice+strike+hollow+resonance"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Hollow Resonance",
    "unmapped_skill_stat: Hollow Form",
    "unmapped_skill_stat: Hollow Focus",
    "unparsed_passive: Additional Power Charge Chance",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.5,
        "sustained_boss_dps": 3.5,
        "survivability_recovery": 4.6,
        "budget_progression": 7.0,
        "pob2_accuracy": 5.8,
        "overall": 5.23
      },
      "sustainedDps": 2779.4,
      "burstDps": 2779.4,
      "life": 2625,
      "es": 802,
      "maxHits": {
        "phys": 3427,
        "fire": 12239,
        "cold": 12239,
        "lightning": 12239,
        "chaos": 3026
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
        "map_clear_qol": 7.4,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.2,
        "budget_progression": 7.1,
        "pob2_accuracy": 7.0,
        "overall": 7.18
      },
      "sustainedDps": 66091.3,
      "burstDps": 66091.3,
      "life": 2338,
      "es": 3023,
      "maxHits": {
        "phys": 5564,
        "fire": 19873,
        "cold": 18548,
        "lightning": 19873,
        "chaos": 16211
      },
      "resists": {
        "fire": 75,
        "cold": 73,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 7.6,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.7,
        "budget_progression": 6.7,
        "pob2_accuracy": 7.0,
        "overall": 7.33
      },
      "sustainedDps": 109757.4,
      "burstDps": 109757.4,
      "life": 2187,
      "es": 3412,
      "maxHits": {
        "phys": 5789,
        "fire": 23157,
        "cold": 23157,
        "lightning": 23157,
        "chaos": 17013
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
