# Fulminating Concoction Elixirs Buckler Pathfinder (Ranger — Pathfinder)

## Overview

- **Class / Ascendancy:** Ranger — Pathfinder (`Brew Concoction [57141]` with **`<VariantOverride effectId="56618" nodeId="57141"/>`** -> **`Fulminating Concoction`** -> `Enduring Elixirs [41619]` -> `Sustainable Practices [40]` -> `Relentless Pursuit [24868]`; exact 8-point ascendancy path — dead `Traveller's Wisdom [46454]` and removed `Poisonous Concoction` explicitly excluded)
- **Primary Skill & Unarmed `[B3]` Legal Setup:** Unarmed Lightning Flask-Thrower **`Fulminating Concoction`** (Ascendancy `Tree:57141` variant `56618`, scaled to **Level 23** via `+3` All Projectile Skills `Solar Amulet`; clean 6-link with `0` unmapped support stats: `Concentrated Area`, `Lightning Attunement`, `Elemental Armament II`, `Deliberation`, `Rapid Attacks II`). Because `FulminatingConcoctionPlayer` has `weaponTypes = { ["None"] = true }`, **`Weapon 1` is strictly EMPTY (`Unarmed`) on every loadout from `L25 Act 2` through `L90 Endgame`** (transitioning cleanly from a starter `Crude Bow` + `Broadhead Quiver` + `Lightning Arrow` on `L1 Act 1` before `57141` unlocks). **`Weapon 2`** equips a clean Buckler (**`Stormaegis Buckler`**, `Desert Buckler`, `1,139` EV, `32%` base Block -> **`44%` Effective Block**) verified live in PoB2 to keep `Fulminating Concoction` 100% active (`disableReason == nil`), unlock **`Spiked Shield [36808]`** (`+50%` Shield EV + Attack Damage per 75 Shield EV), and support **`Parry`** (`Weapon 2` Default Attack with `Rapid Attacks I` -> `0` `unsupported_default_attack` invariants).
- **100% Unarmed-Legal Spirit Stack (`163/163` Spirit, ALL Active `dis = nil`):** Live PoB2 `act_dex.lua` inspection proved that `Herald of Thunder` and `Wind Dancer` require a Martial Weapon (`weaponTypes` lacks `["None"] = true`) and silently disable when Unarmed. Instead, this build deploys 100% Unarmed-compatible persistent Spirit skills: **`Alchemist's Boon`** (Level 20 Q0 + `Herbalism II` [`30%` more Life Recovery from Flasks] + `Cannibalism I` — passive Flask charge generation for `Fulminating Concoction`!), **`Ghost Dance`** (Level 20 Q20 + `Vitality II` — instant ES recovery on hit from `14,055` EV + `+41.8/s` Life Regen), and **`Convalescence`** (Level 14 Q0 [`reqInt = 115 <= 130`] — instant uninterruptible Energy Shield Recharge button), alongside disabled-by-default **`Elemental Weakness`** (`enabled="false"`, Level 14 Q20, `Heightened Curse`, `Focused Curse`).
- **Honest Sustain & Engine Gap Disclosure (`sustainKnown = false`):** `combat_report(enemy="pinnacle")` explicitly reports **`sustainKnown = false` (`sustainedDPS = 0`, warning: `"Active: Flask charge sustain unknown."`)** because PoB2 `v0.26.0` does not dynamically simulate Life Flask charge consumption vs regeneration over extended single-target Pinnacle boss fights, and **`Enduring Elixirs [41619]`** Line 2 (`Life Flask Effects do not Queue`) is unparsed in PoB2. Headline Pinnacle **Burst DPS** is **`103,133.7`** (`39,323.8` AvgDmg x `2.623` APS, `100%` HitChance, `60%` Lightning Penetration; Cursed `Elemental Weakness` Standard Boss = **`109,318.9` [`+6.0%`]**), supported in real gameplay by **`Alchemist's Boon`**, **`Fine Belt`** (`0.28` charges/s), **`Staunching [37408]`** (`0.25/s` Life Flask charges), and `30%` increased Flask Charges Gained (`Cautious Concoctions`, `Combat Alchemy`, `Arcane Alchemy`) — and penalized honestly in `sustained_boss_dps` (`6.6`) and `pob2_accuracy` (`6.6`).
- **Defensive Identity:** **`2,088` Life + `2,892` Energy Shield (`4,980` combined pool)**, **`44%` Block** (`Desert Buckler` + `Legacy of Aegis Aurora` + `Shield Expertise` + `Swift Blocking`), **`14,055` Evasion (`59%` Evade)** feeding **`Sustainable Practices [40]`**, **`78% / 80% / 80% / 79%`** overcapped Maximum Resistances (`+68 / +66 / +21 / +66%` overcap at `L90 Endgame` via `Stormaegis Buckler` `+2%` Max Ele / `+3%` Max Chaos + `Biostatic Ring` `+1%` All Max Res + `Soul Core of Tzamoto` / `Xopec`), **`5,236` Physical / `20,730` Fire / `22,464` Cold / `22,464` Lightning / `16,829` Chaos** live Pinnacle Maximum Hits, **`Soul Core of Ticaba`** (`-50%` Enemy Crit Bonus), **`77.7/s` passive Life Regeneration** + `Enduring Elixirs` / `Herbalism II` non-queued Life Flask recovery + `Cannibalism I` + `Ghost Dance` + `Convalescence` instant ES Recharge, `Relentless Pursuit` Slow immunity, `Fine Belt` (`2/2` Charms), and **`1.416x` movement speed**.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/ranger/pathfinder/fulminating_concoction_elixirs_pathfinder.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, `<VariantOverride effectId="56618" nodeId="57141"/>` verified across export -> reload -> `inspect_loadout()` on all 6 concoction loadouts `L25..L90`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** across all 58 crafted items [`validate_item` valid = `58/58`, `4/4` `{enchant}Allocates` amulets, `0` `{crafted}Allocates`], **0 PoB2 warnings**, **0 `auditInvariants`**, **0 `charm_slot_overflow`**, and exact **4 expected `engineGaps`**).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Ranger Pathfinder `Brew Concoction`, `Fulminating Concoction`, `Enduring Elixirs`, `Alchemist's Boon`, and `Sustainable Practices` community guides, gameplay showcases, PoE2DB mechanics verification, and ladder snapshots:

- [PoE2DB — Pathfinder Ascendancy](https://poe2db.tw/us/Pathfinder)
- [PoE2DB — Brew Concoction](https://poe2db.tw/us/Brew_Concoction)
- [PoE2DB — Fulminating Concoction](https://poe2db.tw/us/Fulminating_Concoction)
- [PoE2DB — Enduring Elixirs](https://poe2db.tw/us/Enduring_Elixirs)
- [PoE2DB — Sustainable Practices](https://poe2db.tw/us/Sustainable_Practices)
- [PoE2DB — Relentless Pursuit](https://poe2db.tw/us/Relentless_Pursuit)
- [PoE2DB — Alchemist's Boon](https://poe2db.tw/us/Alchemist's_Boon)
- [PoE2DB — Desert Buckler](https://poe2db.tw/us/Desert_Buckler)
- [Maxroll — PoE2 Ranger Build Guides Hub](https://maxroll.gg/poe2/build-guides)
- [Mobalytics — PoE2 Ranger Builds Hub](https://mobalytics.gg/poe-2/ranger-builds)
- [poe.ninja — PoE2 Pathfinder Builds Ladder](https://poe.ninja/poe2/builds)
- [YouTube — PoE2 Pathfinder Fulminating Concoction Build Guide Search](https://www.youtube.com/results?search_query=poe2+pathfinder+fulminating+concoction+build+guide)

### Gameplay-Driven Reconsiderations

1. **Enforcing Unarmed `Weapon 1 = EMPTY` (`[B3]`) & Discovering Buckler `Weapon 2` Synergy:** `FulminatingConcoctionPlayer` declares `weaponTypes = { ["None"] = true }`, meaning equipping ANY Bow disables `Fulminating Concoction` and equipping a Quiver without a Bow is illegal. Live PoB2 testing verified that leaving `Weapon 1` empty while equipping a **`Desert Buckler`** in `Weapon 2` keeps `Fulminating Concoction` 100% active (`disableReason == nil`), outperforms both `Tasalian Focus` and empty `Weapon 2` on DPS via **`Spiked Shield [36808]`** (`+50%` Shield EV + Attack Damage per 75 Shield EV -> `1,139` Shield EV), adds **`44%` Block** + **`+2%` Max Ele / `+3%` Max Chaos Res**, and requires zero weapon-DPS investment (`budget_progression` boost).
2. **Replacing Silently-Disabled Martial Spirit Gems (`Herald of Thunder` / `Wind Dancer`) with 100% Unarmed-Active `Alchemist's Boon` + `Ghost Dance` + `Convalescence`:** Inspecting `vendor/PathOfBuilding-PoE2/src/Data/Skills/act_dex.lua` revealed that BOTH `HeraldOfThunderPlayer` and `WindDancerPlayer` omit `["None"] = true` from `weaponTypes`, causing them to disable silently while Unarmed. Replacing them with **`Alchemist's Boon`** (`Herbalism II`, `Cannibalism I`), **`Ghost Dance`** (Q20, `Vitality II`), and **`Convalescence`** activates 100% of reserved Spirit (`163/163`, every skill `dis = nil`), jumps passive Life Regeneration from `35.9/s` to **`77.7/s`**, and supplies genuine passive Flask charge generation for `Fulminating Concoction`.
3. **Scaling Unarmed Concoction Base Damage Without a Main-Hand Weapon:** Because Unarmed Concoction has no weapon DPS rolls, damage scales multiplicatively off: (a) Gem Level (`+3` Projectile Skills `Solar Amulet` -> Level 23), (b) T1 flat Lightning Damage to Attacks on Gloves + both Rings (`4–70` x 3) + `40%` Lightning Damage on both Rings, (c) `9%` innate base crit scaled to `18.72%` x `2.75` via Helmet/Gloves/Amulet/Jewels, (d) Attack Speed (`Rapid Attacks II`, Gloves, `Idol of Sirrius`, 2x Emerald jewels -> `2.623` APS), and (e) `60%` Lightning Penetration (`Primal Sundering`, `Surging Currents`, `Forces of Nature`, and travel nodes), cleanly penetrating Pinnacle bosses' `50%` Lightning Resist down to `0%`.
4. **Honest Cursed vs Penetration Floor Behavior (`Elemental Weakness`):** Because PoE2 Elemental Penetration cannot penetrate below `0%` resistance while Curses can push resistance negative, our `60%` Lightning Penetration already zeroes uncursed Pinnacle `50%` Lightning Resist (`103,133.7` Burst DPS); toggling disabled `Elemental Weakness` (`-36%` Res) leaves Pinnacle floored at `0%` (`103,133.7`) while pushing Standard Boss (`30%` - `36%` = `-6%` Res) up to **`109,318.9` (`+6.0%`)** with `0` warnings.
5. **Purging Unparsed Flask Notables (`Grounded Chalice`, `Deep Chalice`):** Live PoB2 parsing checks showed `Grounded Chalice [19195]` and `Deep Chalice [4914]` carry unparsed `mod.extra` lines. Routing `Staunching [37408]` (`+10` Str + `0.25/s` Life Flask charges), `Cautious Concoctions`, `Combat Alchemy`, `Arcane Alchemy`, and `Spectral Ward` (Amulet anoint) keeps **0 unparsed regular tree notables** while preserving the exact 4 unavoidable Ascendancy/skill `engineGaps`.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 31 allocated regular tree notables, Anoint `Spectral Ward`, `Alchemist's Boon`, `Ghost Dance`, `Convalescence`, and all 5 `Fulminating Concoction` supports parse cleanly (`0` unparsed tree notables, `0` unmapped support stats). Exactly **4 engine gaps + 1 sustain caveat** remain and are honestly penalized in our cold grades:

- **Active `engineGaps` on `L90 Endgame` (4 total):**
  1. `unmapped_skill_stat: Fulminating Concoction` — `FulminatingConcoctionPlayer` (`Tree:57141`, variant `56618`) includes an unmapped Flask-charge/ailment stat line in PoB2 `v0.26.0`.
  2. `unparsed_passive: Enduring Elixirs` — `Enduring Elixirs [41619]` Line 2 (`Life Flask Effects do not Queue`) is unparsed in PoB2 `v0.26.0` (Line 1 parses natively).
  3. `defence_or_companion_caveat: Armour-to-Elemental` — Defensive caveat surfaced alongside `Sustainable Practices [40]`.
  4. `evasion_to_elemental: Evasion-to-Elemental` — `Sustainable Practices [40]`'s 30% Evasion-to-Elemental mitigation is conservatively omitted from PoB2's raw Elemental Max Hit calculation.
- **Critical Sustain Caveat (`combat_report`):**
  - `sustainKnown = false`, `sustainedDPS = 0`, warning `"Active: Flask charge sustain unknown."` across `L25..L90` because PoB2 `v0.26.0` cannot verify whether passive Life Flask charge recovery (`Alchemist's Boon` + `Fine Belt` `0.28/s` + `Staunching` `0.25/s` + `30%` Flask Charges Gained) fully sustains continuous `2.623` APS throws in prolonged zero-add Pinnacle encounters. Real single-target uptime will experience periodic kiting/recharging downtime and is scored strictly accordingly (`sustained_boss_dps = 6.6`, `pob2_accuracy = 6.6`).

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (`sustainedDPS = 0` due to `sustainKnown = false`; Burst DPS = `103,133.7`, with Standard Boss and Cursed `Elemental Weakness` separated cleanly). Zero fake Shock toggles, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Mid-Trade Bridge) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`combat_report`)** | `0` *(`sustainKnown=false`)* | `0` *(`sustainKnown=false`)* | **`0`** *(`sustainKnown=false`: Flask sustain unknown)* | Honest `0` |
| **Pinnacle Burst DPS (`Fulminating Concoction`)** *(Std Boss)* | `29,505.4` *(29,505.4)* | `88,066.9` *(88,066.9)* | **`103,133.7`** *(103,133.7; Cursed Boss: `109,318.9`)* | **+249.5%** |
| **Speed / Crit / AvgDmg / HitChance** | `2.314/s` / `9.0%` x `2.00` / `12,750` | `2.454/s` / `18.45%` x `2.55` / `35,882` | **`2.623/s` / `18.72%` x `2.75` / `39,323.8` (`100%`)** | **+208.4% AvgDmg** |
| **Life / Energy Shield / Mana** | `2,552 / 714 / 571` | `2,087 / 2,934 / 788` | **`2,088 / 2,892 / 812`** (`4,980` eHP) | **+305.0% ES** |
| **Block / Evasion (`Evade%`) / Life Regen / MS** | `0%` / `3,798 (29%)` / `0/s` / `1.368x` | `35%` / `14,522 (60%)` / `73.7/s` / `1.368x` | **`44%` / `14,055 (59%)` / `77.7/s` / `1.416x`** | **+44% Blk / +270% EV** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,427 / 11,887 / 11,887 / 7,321 / 2,909` | `5,279 / 18,764 / 18,764 / 18,764 / 14,216` | **`5,236 / 20,730 / 22,464 / 22,464 / 16,829`** | **+53% Phys / +479% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 57 / 0%` | `75 / 75 / 75 / 75%` | **`78 / 80 / 80 / 79%`** (`+68/+66/+21/+66%` OC) | **+3/+5/+23/+79%** |
| **Spirit (Reserved / Total / Unreserved)** | `30* / 113 (83)` *(disabled WD)* | `148 / 162 (14)` *(all active)* | **`163 / 163 (0)`** *(all 100% Unarmed-active)* | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `1` / `7` / `4` | `0` / `0` / `4` | **`0` / `0` / `4`** (all 7 loadouts clean) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~12-18 Div)` | **`Mid-High Endgame (~30-42 Div)`** | **Zero Main-Hand Weapon!** |

### What Changed Between Iterations

- **V1 -> V2:** Kept `Weapon 1` strictly EMPTY (`[B3]`) while equipping ilvl 78 **`Ancient Buckler`** in `Weapon 2` (eliminating all 7 orphaned Block/Shield invariants, unlocking `Spiked Shield`, and raising Block from `0%` to `35%` and EV from `3,798` to `14,522`); replaced silently-disabled martial `Wind Dancer` with 100% Unarmed-active **`Alchemist's Boon`** (`Herbalism I`, `Cannibalism I`), **`Ghost Dance`** (Q20, `Vitality II` -> `73.7/s` Life Regen), and **`Convalescence`**; upgraded `Fulminating Concoction` to clean 6-link (`Concentrated Area`, `Lightning Attunement`, `Elemental Armament II`, `Deliberation`, `Rapid Attacks II`), added `+3` Proj `Solar Amulet` (`{enchant}Allocates Spectral Ward`), `Fine Belt` (`2/2` Charms, passive flask charges), dual flat-Lightning `Amethyst Rings`, and 1 Emerald jewel — jumping Pinnacle Burst DPS from `29.5k` to `88.1k` (`+198%`), capping all four resists at `75/75/75/75%`, and clearing every warning and invariant.
- **V2 -> V3:** Upgraded `Weapon 2` to ilvl 82 **`Stormaegis Buckler`** (`Desert Buckler`, `1,139` EV, `Legacy of Aegis Aurora`, `+2%` Max Ele Res, `+3%` Max Chaos Res -> **`44%` Block** and **`78/80/80/79%`** Max Res!), upgraded armour/jewellery to ilvl 82 `Elixirweave Garb` (`Assassin Garb`, `Perfect Iron Rune` + `Soul Core of Ticaba`), `Voltmask Tiara` (`Ancestral Tiara`, `Soul Core of Tzamoto`), `Fulminating Wraps` (`Secured Wraps`, `Idol of Sirrius`, `+545` Acc -> `100%` HitChance), `Stormstrider Shoes` (`Daggerfoot Shoes`, `Soul Core of Xopec`, `35%` MS), `Biostatic Ring` (`+1%` All Max Res), 2x 4-mod Emerald jewels (`31683` + `60735`), `Herbalism II` on `Alchemist's Boon`, and disabled Level 14 Q20 `Elemental Weakness` — lifting Pinnacle Burst DPS to **`103,133.7`** (`109,318.9` Cursed Standard Boss), pushing Max Hits to **`5,236 / 20,730 / 22,464 / 22,464 / 16,829`**, and verifying `<VariantOverride effectId="56618" nodeId="57141"/>` + `58/58` `validate_item == True` across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.2 | **7.4** | Clean 0-warning, 0-invariant transition from `L1 Act 1` Bow `Lightning Arrow` -> `L25 Act 2` Unarmed `Fulminating Concoction` + `Ridged Buckler` + `Alchemist's Boon` -> `L45 Enduring Elixirs + Ghost Dance` -> `L65 Sustainable Practices + Convalescence + Fine Belt + 75/75/75/75% res` -> `L75 Relentless Pursuit + 44% Block` -> `L90`; docked for L25 `56%` Cold / `0%` Chaos and early Act 2–4 boss Life Flask charge management. |
| `map_clear_qol` | 5.5 | 7.5 | **7.7** | Fast `2.623` APS thrown AoE Lightning Concoctions at `1.416x` MS with `Relentless Pursuit` Slow immunity, `Alchemist's Boon` kill/passive flask refill, and `Ghost Dance` + `Convalescence` recovery; grounded at `7.7` below `8.0+` Bow/Herald screen-clear because Unarmed excludes `Herald of Thunder` / `Wind Dancer` and depends on `1.3m` AoE radius and Flask charge cadence. |
| `sustained_boss_dps` | 4.4 | 6.4 | **6.6** | **Honest `sustainKnown = false` penalty:** While Pinnacle Burst DPS reaches `103,133.7` (`109,318.9` Cursed Standard Boss, `60%` Lightning Penetration), `combat_report` explicitly reports `sustainKnown = false` (`sustainedDPS = 0`, `"Flask charge sustain unknown."`) and prolonged zero-add Pinnacle encounters drain Life Flask charges faster than passive charge-per-second recovery (`Alchemist's Boon` + `Fine Belt` `0.28/s` + `Staunching` `0.25/s`), requiring periodic kiting downtime; grounded conservatively at `6.6`. |
| `survivability_recovery` | 4.5 | 7.5 | **7.9** | Elite multi-layered survivability: **`44%` Block** + **`14,055` EV (`59%` Evade)** + **`78/80/80/79%` Max Res** + **`5,236` Phys / `20,730–22,464` Ele / `16,829` Chaos** Pinnacle Max Hits + `Sustainable Practices` EV-to-Ele mitigation + `Soul Core of Ticaba` + `77.7/s` passive Life Regen + `Enduring Elixirs` / `Herbalism II` non-queued Life Flask recovery + `Ghost Dance` + `Convalescence` instant ES Recharge + `Relentless Pursuit` Slow immunity; top of `7.5–7.9` band, grounded below `8.0` for `4,980` Life+ES pool. |
| `budget_progression` | 7.4 | 7.3 | **7.0** | Major cost advantage over weapon-craft archetypes: **`Weapon 1` is EMPTY (zero high-pDPS weapon craft required)**, scaling natively off Ascendancy gem level + `+3` Proj `Solar Amulet` + flat-Lightning Gloves/Rings + defensive `Desert Buckler` + standard EV/ES rares & 2 Emeralds (`~30–42 Div` total, `88.1k` V2 bridge). |
| `pob2_accuracy` | 5.5 | 6.6 | **6.6** | **Honest gap & sustain penalty:** Base `9.0` for `0` warnings / `0` invariants / `0` fake toggles / `58/58` `validate_item == True` / `<VariantOverride effectId="56618" nodeId="57141"/>` round-trip parity / 100% Unarmed-legal Spirit skills, docked `-2.4` for 4 active `engineGaps` (`unmapped_skill_stat: Fulminating Concoction`, `unparsed_passive: Enduring Elixirs` L2, `Armour-to-Elemental`, `Evasion-to-Elemental`) plus `combat_report` `sustainKnown = false` (`Flask charge sustain unknown.`). |
| **`overall` (mean)** | **5.38** | **7.08** | **7.20** | **Unarmed Buckler-Block, 80%-max-res, Alchemist's Boon Fulminating Concoction Pathfinder.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**. `Weapon 1` is strictly EMPTY (`itemId="0"`) on all 6 `Fulminating Concoction` loadouts (`L25..L90`).

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (`sustainKnown`) | Burst DPS (Boss / Pin) | Life / ES / Mana | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Blk / EV | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.4 / 0.2 (`true`) | 5.4 / 0.8 | `42 / 16 / 48` | 0 / 0 / 0 / 0 | 58 / 58 / 58 / 58 / 50 | 0% / 23 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (2) | 25 | -10 | None | 0 (`false`) | 1,186.0 / 680.8 | `784 / 154 / 318` | 75 / 56 / 75 / 0 | 938 / 3,752 / 2,132 / 3,752 / 861 | 23% / 433 | 30 / 30 | `1/2` (`Wide Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 0 (`false`) | 6,188.4 / 4,275.7 | `1,325 / 493 / 436` | 75 / 75 / 75 / 62 | 1,889 / 7,272 / 7,272 / 7,272 / 4,136 | 24% / 1,405 | 95 / 114 | `2/2` (`Mail Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 0 (`false`) | 37,314.8 / 37,312.5 | `1,786 / 1,763 / 651` | 75 / 75 / 75 / 75 | 3,727 / 14,469 / 14,469 / 14,469 / 10,670 | 35% / 4,645 | 148 / 163 | `2/2` (`Fine Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 0 (`false`) | 67,800.1 / 67,799.8 | `1,885 / 2,704 / 706` | 75 / 77 / 77 / 75 | 4,821 / 18,819 / 20,416 / 20,416 / 12,948 | 44% / 7,922 | 148 / 163 | `2/2` (`Fine Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 0 (`false`) | 83,788.0 / 83,788.0 | `1,946 / 2,877 / 737` | 76 / 78 / 78 / 76 | 5,071 / 20,685 / 22,513 / 22,513 / 14,102 | 44% / 10,119 | 148 / 163 | `2/2` (`Fine Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | **0** (`false`) | 103,133.7 / **103,133.7** | **`2,088 / 2,892 / 812`** | **78 / 80 / 80 / 79** | **5,236 / 20,730 / 22,464 / 22,464 / 16,829** | **44% / 14,055** | **163 / 163** | **`2/2` (`Fine Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Variant Persistence & `[B3]` Unarmed Parity:** All 6 Concoction `<Spec>` entries (`L25..L90`) persist `<VariantOverride effectId="56618" nodeId="57141"/>` across XML export -> reload -> `inspect_loadout()` (`catalog_loadout` reports `id == 57141`, `variantEffectId == 56618`, `name == "Fulminating Concoction"`). `Weapon 1` is strictly EMPTY (`itemId="0"`) on all 6 Concoction loadouts, `Fulminating Concoction` is active (`disableReason == nil`), and all 4 auxiliary skill groups (`Alchemist's Boon`, `Ghost Dance`, `Convalescence`, `Parry`) verify `disableReason == nil` while Unarmed.
- **Attributes & Spirit:** `Str 27 / 20`, `Dex 166 / 157`, `Int 130 / 115` (`0` warnings even when disabled Level 14 Q20 `Elemental Weakness` is toggled ON); Spirit **`163 / 163` (`0` unreserved, `>= 0` clean)** across `Alchemist's Boon` (`Herbalism II`, `Cannibalism I`), `Ghost Dance` (Q20, `Vitality II`), and `Convalescence` (Lv 14).
- **Sustain (`Flask` / `Mana` / `Life` / `ES`):** `Fulminating Concoction` has `0` Mana cost (`ManaPerSecondCost = 0`, `ManaRegenRecovery = 42.2/s`), consuming Life Flask charges instead (`combat_report` `sustainKnown = false`, `sustainedDPS = 0`). In-game Flask economy layers `Alchemist's Boon` Lv 20 + `Fine Belt` (`0.28/s` charges) + `Staunching` (`0.25/s` Life Flask charges) + `30%` increased Flask Charges Gained (`Cautious Concoctions`, `Combat Alchemy`, `Arcane Alchemy`) + `Enduring Elixirs` / `Herbalism II` recovery. Life & ES recovery layer **`77.7/s` passive Life Regeneration** (`Elixirweave Garb` + `Vitality II`), `Cannibalism I`, `Ghost Dance`, `Convalescence` instant ES Recharge, and **`361.5/s` ES Recharge**.
- **Exact L90 Item Implicit / Rune / Enchant Audit (`58/58` `validate_item` valid, `4/4` `{enchant}Allocates`):**
  - `Weapon 1`: **`EMPTY`** (`Unarmed`, `[B3]` hard requirement for `Fulminating Concoction`).
  - `Weapon 2`: **`Stormaegis Buckler`** (`Desert Buckler`, ilvl 82, Q20, implicit `Grants Skill: Parry`, 1 socket: **`Legacy of Aegis Aurora`**, `1,139` EV, `32%` local Block -> **`44%` Effective Block**; `30%` Block, `+260` EV, `110%` EV, `+2%` All Max Ele Res, `+3%` Max Chaos Res, `27%` Chaos Res).
  - `Body Armour`: **`Elixirweave Garb`** (`Assassin Garb`, ilvl 82, Q20, 2 sockets: `Perfect Iron Rune` + `Soul Core of Ticaba`, `1,616` EV / `490` ES; `+210` EV, `+63` ES, `152%` EV/ES, `45%` Fire Res, `27%` Chaos Res, `35.9/s` Life Regen).
  - `Helmet`: **`Voltmask Tiara`** (`Ancestral Tiara`, ilvl 82, Q20, 1 socket: `Soul Core of Tzamoto`, `526` ES; `+72` ES, `142%` ES, `+49` Life, `34%` Crit Chance, `45%` Cold Res, `45%` Light Res).
  - `Gloves`: **`Fulminating Wraps`** (`Secured Wraps`, ilvl 82, Q20, 1 socket: `Idol of Sirrius`, `113` EV / `35` ES; `4–70` Lightning, `+545` Acc, `+158` Life, `34%` Crit Chance, `16%` AS, `27%` Chaos Res).
  - `Boots`: **`Stormstrider Shoes`** (`Daggerfoot Shoes`, ilvl 82, Q20, 1 socket: `Soul Core of Xopec`, `336` EV / `103` ES; `35%` MS, `100%` EV/ES, `+158` Life, `45%` Fire Res, `45%` Cold Res, `27%` Chaos Res).
  - `Amulet`: **`Concoctionist Pendant`** (`Solar Amulet`, ilvl 82, implicit `+13` Spirit, enchant **`{enchant}Allocates Spectral Ward`**; `+89` ES, `50%` ES, `+50` Spirit, `+3` Proj Skills, `40%` Crit Chance, `39%` Crit Dmg Bonus).
  - `Ring 1` (`Biostatic Ring`, `+1%` All Max Res, `4–70` Light, `40%` Light Dmg), `Ring 2` (`Amethyst Ring`, `+10%` Chaos Res, `4–70` Light, `40%` Light Dmg, `+33` Int), `Belt` (`Fine Belt`, `Has 2 Charm Slot`, `Flasks gain 0.28 charges per Second`), `Jewel 31683` (`Emerald`), `Jewel 60735` (`Emerald`), `Ultimate Life Flask`, `Ultimate Mana Flask`, `Thawing Charm`, `Staunching Charm`.
  - Static XML `<Gem>` Audit: `89` total `<Gem>` elements across all 7 loadouts, **`0` blank `<Gem nameSpec=""/>` slots**.
- **Active Notables Verified Live:** Ascendancy (`Brew Concoction -> Fulminating Concoction [57141 / 56618]`, `Enduring Elixirs [41619]`, `Sustainable Practices [40]`, `Relentless Pursuit [24868]`), Keystones (`None`), Anoint (`Allocates Spectral Ward`), and 31 Active Tree Notables (`Agile Succession`, `Arcane Alchemy`, `Beastial Skin`, `Blur`, `Careful Aim`, `Catalysis`, `Cautious Concoctions`, `Clean Shot`, `Combat Alchemy`, `Eagle Eye`, `Escape Velocity`, `Essence of the Storm`, `Flow Like Water`, `Flow State`, `Forces of Nature`, `General Electric`, `Harness the Elements`, `Heavy Ammunition`, `Honed Instincts`, `Intense Dose`, `Life from Death`, `Mindful Awareness`, `Primal Sundering`, `Proficiency`, `Shield Expertise`, `Spiked Shield`, `Staunching`, `Step Like Mist`, `Subterfuge Mask`, `Surging Currents`, `Swift Blocking`).

---

## Ledger Entry JSON

```json
{
  "slug": "fulminating_concoction_elixirs_pathfinder",
  "name": "Fulminating Concoction Elixirs Buckler Pathfinder",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/ranger/pathfinder/fulminating_concoction_elixirs_pathfinder.xml",
  "reportPath": "docs/gauntlet/builds/ranger/pathfinder/fulminating_concoction_elixirs_pathfinder_report.md",
  "primarySkill": "Fulminating Concoction",
  "weaponSetup": "Unarmed (Empty Weapon 1) + Desert Buckler (Weapon 2)",
  "researchLinks": [
    "https://poe2db.tw/us/Pathfinder",
    "https://poe2db.tw/us/Brew_Concoction",
    "https://poe2db.tw/us/Fulminating_Concoction",
    "https://poe2db.tw/us/Enduring_Elixirs",
    "https://poe2db.tw/us/Sustainable_Practices",
    "https://poe2db.tw/us/Relentless_Pursuit",
    "https://poe2db.tw/us/Alchemist's_Boon",
    "https://poe2db.tw/us/Desert_Buckler",
    "https://maxroll.gg/poe2/build-guides",
    "https://mobalytics.gg/poe-2/ranger-builds",
    "https://poe.ninja/poe2/builds",
    "https://www.youtube.com/results?search_query=poe2+pathfinder+fulminating+concoction+build+guide"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Fulminating Concoction",
    "unparsed_passive: Enduring Elixirs",
    "defence_or_companion_caveat: Armour-to-Elemental",
    "evasion_to_elemental: Evasion-to-Elemental"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.5,
        "sustained_boss_dps": 4.4,
        "survivability_recovery": 4.5,
        "budget_progression": 7.4,
        "pob2_accuracy": 5.5,
        "overall": 5.38
      },
      "sustainedDps": 0,
      "burstDps": 29505.4,
      "life": 2552,
      "es": 714,
      "maxHits": {
        "phys": 3427,
        "fire": 11887,
        "cold": 11887,
        "lightning": 7321,
        "chaos": 2909
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 57,
        "chaos": 0
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 6.4,
        "survivability_recovery": 7.5,
        "budget_progression": 7.3,
        "pob2_accuracy": 6.6,
        "overall": 7.08
      },
      "sustainedDps": 0,
      "burstDps": 88066.9,
      "life": 2087,
      "es": 2934,
      "maxHits": {
        "phys": 5279,
        "fire": 18764,
        "cold": 18764,
        "lightning": 18764,
        "chaos": 14216
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~12-18 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.7,
        "sustained_boss_dps": 6.6,
        "survivability_recovery": 7.9,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.6,
        "overall": 7.2
      },
      "sustainedDps": 0,
      "burstDps": 103133.7,
      "life": 2088,
      "es": 2892,
      "maxHits": {
        "phys": 5236,
        "fire": 20730,
        "cold": 22464,
        "lightning": 22464,
        "chaos": 16829
      },
      "resists": {
        "fire": 78,
        "cold": 80,
        "lightning": 80,
        "chaos": 79
      },
      "budget": "Mid-High Endgame (~30-42 Div)"
    }
  }
}
```
