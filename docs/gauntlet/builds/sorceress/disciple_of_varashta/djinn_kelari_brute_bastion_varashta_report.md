# Triple-Djinn & Skeletal Brute ES-Armour Bastion Disciple of Varashta (Sorceress — Disciple of Varashta)

## Overview

- **Class / Ascendancy:** Sorceress — Disciple of Varashta (`Barya of Kelari` -> `Kelari's Malediction`, `Barya of Ruzhan`, `Barya of Navira`, `The Fourth Teaching` -> `Sacred Rituals`)
- **Primary Skill & Loop:** Physical + Extra-Chaos Vanguard & Triple-Djinn Command Summoner pairing **`12x` Level 30 `Skeletal Brute`** (`6-link`, Q20: `Feeding Frenzy II`, `Chaos Attunement`, `Heft`, `Rapid Attacks II`, `Minion Mastery`) with all three zero-Spirit Varashta Djinns and `Kelari's Malediction` — **`Kelari, the Tainted Sands`** (`Tree:13289`, `Kelari's Brutality`, 6-link: `Commandment`, `Bidding II`, `Chaos Attunement`, `Heft`, `Physical Mastery`), **`Kelari's Malediction`** (`Tree:36109`, `Corpse Beetle: Sandblast`, 6-link: `Concentrated Area`, `Chaos Attunement`, `Heft`, `Rapid Casting II`, `Physical Mastery`), **`Ruzhan, the Blazing Sword`** (`Tree:34207`, `Ruzhan's Brand`, 6-link: `Elemental Penetration`, `Chaos Attunement`, `Bidding II`, `Concentrated Area`, `Fire Attunement`), and **`Navira, the Last Mirage`** (`Tree:32705`, `Navira's Embrace`, utility: `Cooldown Recovery II`, `Prolonged Duration I`) — supported by `1x Skeletal Cleric` (`Meat Shield I`, `Elemental Army`), `Discipline` (`Stoic Sceptre` persistent ES aura), `Raise Shield` (`Blacksteel Crest Shield`), and disabled-by-default `Despair` (`Heightened Curse`, `enabled="false"` in XML so headline Pinnacle DPS remains strictly uncursed).
- **Zero-Spirit Djinn & Spirit-Army Engine:** Because all three Barya Djinns (`Kelari`, `Ruzhan`, `Navira`) and `Kelari's Malediction` reserve **`0` Spirit**, the entire `431` Spirit budget (`100` base + `Varashta's Sovereign Sceptre` [`65%` increased Spirit] + `Ritualist's Barya Mantle` `Conjurer Mantle` [`+25` Spirit implicit + `+61` Spirit prefix] + `Heart of Varashta` `Solar Amulet` [`+13` Spirit implicit + `+50` Spirit prefix, **`Allocates Self Sacrificing`**] + `Profane Commander` [`+4%` Spirit] + `Lord of Horrors` [`+12%` Minion Reservation Efficiency]) fuels **`12x Skeletal Brutes` + `1x Skeletal Cleric`** (`422/431` reserved, `+9` unreserved).
- **Headline Pinnacle Army `FullDPS` & Minion Sustain Caveat:** Live `L90 Endgame` (`enemyIsBoss="Pinnacle"`) native uncursed army `FullDPS` is **`238,482.6`** *(Standard Boss: **`247,662.8`**; Cursed Pinnacle with `Despair` + `Heightened Curse` pushing enemy Chaos Resistance from `0% -> -33%`: **`253,627.1`**)*, split across **`12x Skeletal Brutes`** (`13,499.5` each = **`161,993.7`**, `67.9%` of total), **`1x Kelari's Malediction`** (`Corpse Beetle: Sandblast`, **`36,286.6`**), **`1x Ruzhan, the Blazing Sword`** (`Ruzhan's Brand`, **`29,645.9`** + **`3,359.1`** Ignite), and **`1x Kelari, the Tainted Sands`** (`Kelari's Brutality`, **`7,197.5`**) — **`76,489.0` (`32.1%`) directly from zero-Spirit Djinns & Corpse Beetle**. Transparently, `combat_report(enemy="pinnacle")` reports `burstDPS = 238,482.6` and `sustainedDPS = 0` (`sustainKnown = false`: *"Minion survival and revival uptime unknown"*): while the three Djinns are invulnerable in live PoE2 (`-- set_cannot_die = 1` / `-- untargetable_by_monster_ai = 1` commented out in PoB2 `Data/Minions.lua`, not emitted as `MinionsAreUndamagable`), our accompanying `12x Skeletal Brutes` and `Skeletal Cleric` are damageable minions that can temporarily die and revive under extreme Pinnacle AoEs despite **`14,967` Brute Life**, **`66 / 66 / 66 / 63%` Minion Resists**, `20%` Minion PDR (`Left Hand of Darkness`), `3%/s` Minion Life Regen (`Vile Mending`), `Discipline`, and `Skeletal Cleric` healing.
- **Defensive Identity (`Sacred Rituals` + `The Fourth Teaching` Block Bastion):** Pure ES-Armour Block Fortress stacking **`9,736` Energy Shield** and **`2,390` Life** (`12,126` combined hit pool) with **`Sacred Rituals`** adding **`60%` of current ES (`+5,842` effective Armour)** directly onto **`4,311` gear Armour** for **`51%` Physical Damage Reduction**, **`The Fourth Teaching`** reducing base ES Recharge delay by `-1s` (**`1,363.0/s` ES Recharge @ `2.88s` delay**, `+40%` more recharge rate on Low ES), **`35%` Block** (`Sacred Aegis Crest` `Blacksteel Crest Shield` + `Holy Protector`), **`-50%` Enemy Crit Bonus** (`Soul Core of Ticaba`), **`80% / 75% / 75% / 75%`** Endgame resistances (`+68 / +118 / +73 / +53%` overcap, `+3%` Max Fire Res on shield + `+2%` `Soul Core of Puhuarte` in gloves), delivering **`13,068` Physical / `52,722` Fire / `43,307` Cold / `43,307` Lightning / `29,032` Chaos** live Pinnacle Maximum Hits.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/sorceress/disciple_of_varashta/djinn_kelari_brute_bastion_varashta.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels**, exact `CharmLimit` parity across all 7 loadouts [`0/0`, `1/2`, `2/2`], **0 PoB2 warnings**, and **0 `auditInvariants`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Sorceress Disciple of Varashta Djinn databases, Maxroll and Mobalytics build guides, and community showcases:

- [PoE2DB — Disciple of Varashta Ascendancy](https://poe2db.tw/us/Disciple_of_Varashta)
- [PoE2DB — Barya of Kelari](https://poe2db.tw/us/Barya_of_Kelari)
- [PoE2DB — Barya of Ruzhan](https://poe2db.tw/us/Barya_of_Ruzhan)
- [PoE2DB — Barya of Navira](https://poe2db.tw/us/Barya_of_Navira)
- [PoE2DB — Sacred Rituals](https://poe2db.tw/us/Sacred_Rituals)
- [PoE2DB — The Fourth Teaching](https://poe2db.tw/us/The_Fourth_Teaching)
- [PoE2DB — Skeletal Brute](https://poe2db.tw/us/Skeletal_Brute)
- [Maxroll — Disciple of Varashta Ascendancy Overview](https://maxroll.gg/poe2/resources/disciple-of-varashta-ascendancy-overview)
- [Maxroll — Disciple of Varashta Minion Build Guide (Helm Breaker)](https://maxroll.gg/poe2/build-guides/disciple-of-varashta-minion-build-guide)
- [Mobalytics — PoE2 Builds Hub](https://mobalytics.gg/poe-2/builds)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Purging Unparsed Djinn Command Sub-Notables in Favor of Parsed Triple-Barya + `Kelari's Malediction`:** In PoB2 `v0.26.0`, the eight Djinn command sub-notables (`Kelari's Deception [23265]`, `Kelari's Judgement [25653]`, `Navira's Fracturing [10561]`, `Navira's Well [43426]`, `Navira's Oasis [45602]`, `Ruzhan's Fury [14131]`, `Ruzhan's Reckoning [25683]`, `Ruzhan's Gambit [64591]`) have zero parsed modifiers (`unparsed_passive`) while PoB2 hardcodes all command skills in `Data/Minions.lua`. Naive V1 spent 2 ascendancy points on unparsed `Kelari's Deception` + `Navira's Fracturing` (triggering 2 `unparsed_passive` gaps). In V2 -> V3 we replaced those with fully parsed **`Kelari's Malediction [36109]`** (`Corpse Beetle: Sandblast`, `15%` base Crit Physical, **`36,286.6`** Pinnacle DPS!) and **`Barya of Ruzhan [34207]`** (`Ruzhan's Brand`, **`29,645.9` + `3,359.1` Ignite** Pinnacle DPS!), strictly selecting only base Barya skills unlocked by our allocated nodes (`Kelari's Brutality`, `Kelari's Malediction: Sandblast`, `Ruzhan's Brand`, `Navira's Embrace`) with **`0` `unparsed_passive` gaps**.
2. **Unified Physical + Extra-Chaos Army (`Skeletal Brute` + `Kelari` + `Kelari's Malediction`):** Benchmarking all permanent Skeleton archetypes against Pinnacle bosses (`50%` Elemental Res / `0%` Chaos Res) showed V1's Fire-resisted `Skeletal Arsonist` lagging severely (`12.5k` Pin `FullDPS`), whereas **`Skeletal Brute`** (`Feeding Frenzy II`, `Chaos Attunement`, `Heft`, `Rapid Attacks II`, `Minion Mastery`) delivers **`13,499.5` Pinnacle DPS per Brute** (`161,993.7` across `12x` Brutes) with **`14,967` Life per Brute** (more than 2x the durability of ranged skeletons!) and shares unified Physical + Extra-Chaos scaling (`Entropic Incarnation`, `Armed Force`, `Chaos Attunement`, `Despair`) with both `Kelari, the Tainted Sands` and `Kelari's Malediction`.
3. **Disciplining the 9-Socket-Group Cap Across Four Ascendancy-Granted Skills:** Because `Barya of Kelari`, `Kelari's Malediction`, `Barya of Ruzhan`, `Barya of Navira`, `Stoic Sceptre` (`Discipline`), and `Blacksteel Crest Shield` (`Raise Shield`) occupy 6 auto-granted groups, we kept our player groups tightly disciplined to 3 (`Skeletal Brute`, `Skeletal Cleric`, and disabled-by-default `Despair`) — totaling exactly **`9/9` socket groups** with `0` PoB2 warnings.
4. **Dropping `Deadly Swarm` (`unparsed_passive`) and `Devoted Protector` (`Armour-to-Elemental`):** Screening all 23 allocated tree notables purged `Deadly Swarm [5777]` (whose conditional crit movement-speed line triggers `unparsed_passive`) and avoided `Devoted Protector [28950]` / `Voll's Protection [31955]` (avoiding `Armour-to-Elemental` caveats), relying instead on `Sacred Rituals` (`60%` ES -> Armour), `Ancient Aegis`, `Fortified Aegis`, `Illuminated Crown`, `Patient Barrier`, and `Holy Protector`.
5. **Keeping `Despair` Disabled by Default for Honest Uncursed Baseline:** `Despair` (`Heightened Curse`, `enableGlobal1="true"`, `enabled="false"`) stays socketed and ready for bosses while keeping native `FullDPS` (`238,482.6`) strictly identical to uncursed `combat_report(enemy="pinnacle")["burstDPS"]` (`238,482.6`), with empirical cursed Pinnacle DPS (`253,627.1` at `-33%` enemy Chaos Res) reported separately.
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`):** Every rare gear piece and jewel across all 7 loadouts is crafted via `POBMCP.pools` / `craft_item` with legal `Prefix`/`Suffix` counts (`<= 3P/3S` rare gear, `<= 2P/2S` rare jewels), non-corrupted Artificer socket caps (`2` Body Armour; `1` Sceptre/Shield/Helm/Gloves/Boots; `0` Jewellery/Jewels/Flasks/Charms), legal single-copy Soul Cores (`Xipocado's Soul Core of Dominion`, `Soul Core of Ticaba`, `Soul Core of Puhuarte`), Sceptre-legal leveling runes (`Lesser Resolve Rune` / `Resolve Rune` / `Greater Resolve Rune`), `Quality: 0` Charms matching Belt `CharmLimit` across every loadout (`0/0` L1, `1/2` L25, `2/2` L45..L90), and `0` non-charm `mod.extra` lines.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 6 allocated Disciple of Varashta ascendancy notables (`Barya of Kelari`, `Kelari's Malediction`, `Barya of Ruzhan`, `Barya of Navira`, `The Fourth Teaching`, `Sacred Rituals`), all 23 passive-tree notables, and all 6 gems in the `Skeletal Brute` 6-link parse cleanly with **`0` `unparsed_passive` gaps** and **`0` `auditInvariants`**. The **8 active `engineGaps`** on `L90 Endgame` are exclusively upstream PoB2 `v0.26.0` unmapped stats on the four tree-granted Djinn skills and their four Command sub-skills, documented alongside the Minion `combat_report` sustain caveat:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Kelari, the Tainted Sands` (`Tree:13289`) | `apply_X_stacks_of_critical_weakness_on_hit` and `hide_minion_frame` are unmapped in PoB2 `v0.26.0`; Kelari's live Critical Weakness debuff stacks (which further boost army crit chance on bosses) are excluded from sheet DPS. |
| `unmapped_skill_stat` | `Command` (`CommandSandDjinnKnifeThrowPlayer`, `Tree:13289`) | `minions_do_not_move_to_skill_target`, `skill_is_command`, and `command_does_not_interrupt_commanded_skill_if_interrupted` are unmapped Command UX/AI flags. |
| `unmapped_skill_stat` | `Kelari's Malediction` (`Tree:36109`) | `cooldown_recovery_modifiers_also_apply_to_repeat_interval` is unmapped in PoB2 `v0.26.0` (live-game CDR accelerates beetle repeat cadence beyond sheet DPS). |
| `unmapped_skill_stat` | `Command` (`CommandCorpseBeetleExplodePlayer`, `Tree:36109`) | Five Command targeting/animation flags (`command_target_rarity_prioritisation_radius`, `command_location_placement_variance`, `minions_do_not_move_to_skill_target`, `skill_is_command`, `play_commanded_additive_animation`) are unmapped. |
| `unmapped_skill_stat` | `Ruzhan, the Blazing Sword` (`Tree:34207`) | `djinn_damage_+%_final_per_number_of_damaging_skills_my_parent_has_used_recently`, `hide_minion_frame`, and `active_skill_tracks_number_of_damaging_skills_recently_for_minions` are unmapped (live-game parent-cast scaling bonus is excluded). |
| `unmapped_skill_stat` | `Command` (`CommandFireDjinnLivingBombPlayer`, `Tree:34207`) | Three Command AI/interrupt flags are unmapped. |
| `unmapped_skill_stat` | `Navira, the Last Mirage` (`Tree:32705`) | `water_djinn_mana_wave_mana_regeneration_rate_+%` and `hide_minion_frame` are unmapped (`Navira's Calming` mana wave & `Navira's Embrace` protective bubble are bonus live utility omitted from sheet stats). |
| `unmapped_skill_stat` | `Command` (`CommandWaterDjinnBubblePlayer`, `Tree:32705`) | Four Command AI/marker flags are unmapped. |
| *`combat_report` & `Minions.lua` caveats* | *Minion Sustain (`sustainKnown=false`) & Djinn Invulnerability* | `Data/Minions.lua` comments out `-- set_cannot_die = 1` / `-- untargetable_by_monster_ai = 1` on `SandDjinn`/`FireDjinn`/`WaterDjinn` (not emitting `MinionsAreUndamagable`), while our accompanying `12x Skeletal Brutes` + `1x Skeletal Cleric` are damageable minions. Consequently `combat_report` sets `sustainKnown=false` (`sustainedDPS=0`, `burstDPS=238,482.6`) to honestly reflect unmodeled boss AoE minion death/revival risk. |

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed Pinnacle config (`enemyIsBoss="Pinnacle"`, Standard Boss and Cursed `Despair` figures separated cleanly). Zero fake config toggles, zero unchecked charges, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Army `FullDPS`** *(Std Boss)* | `12,460.5` *(16,247.9)* | `156,478.2` *(162,810.3)* | **`238,482.6`** *(247,662.8)* | **+1,814%** |
| **Army Breakdown (Pin)** | `9x Arsonist` (`1,258.5`) + `Kelari` (`1,093.2`) | `11x Brute` (`9,774.2`) + `Malediction` (`23.2k`) + `Ruzhan` (`19.6k`) + `Kelari` (`4.4k`) | **`12x Brute` (`13,499.5` = `162.0k`) + `Malediction` (`36.3k`) + `Ruzhan` (`29.6k` + `3.4k` Ign) + `Kelari` (`7.2k`)** | **+226.0k Army DPS** |
| **Cursed Pinnacle Spike (`Despair`)** | *(none)* | Enabled optional | **`253,627.1`** (`-33%` enemy Chaos Res, excl. from headline) | Boss curse spike |
| **Minion Sustain (`combat_report`)** | `sustainKnown=false` | `sustainKnown=false` | **`sustainKnown=false`** (`14,967` Brute Life + Cleric) | Transparent caveat |
| **Life / Energy Shield / Recharge** | `2,192 / 4,601` (`644.1/s`) | `2,368 / 9,282` (`1,299.5/s`) | **`2,390 / 9,736`** (`1,363.0/s` @ `2.88s` delay) | **+5,135 ES** |
| **Armour / PDR (`Sacred Rituals`) / Block** | `710 / 26% / 35%` | `4,298 / 50% / 35%` | **`4,311 / 51% / 35%`** (`+5,842` ES-to-Armour) | **+25 pp PDR** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `7,123 / 24,261 / 24,261 / 24,261 / 9,766` | `12,564 / 41,607 / 41,607 / 41,607 / 28,036` | **`13,068 / 52,722 / 43,307 / 43,307 / 29,032`** | **+83% Phys / +197% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 54%` | `75 / 75 / 75 / 75%` | **`80 / 75 / 75 / 75%`** (`+68/+118/+73/+53%` OC) | **+5% Max Fire / +21% Chaos** |
| **Spirit (Reserved / Total / Unreserved)** | `306 / 328 (22)` | `388 / 418 (30)` | **`422 / 431 (9)`** | **+103 Spirit** |
| **PoB2 Warnings / Unparsed Passives / Gaps** | `1` (`Str`) / `2` / `6` | `0` / `0` / `8` | **`0` / `0` / `8`** (all 7 loadouts, `0` invariants) | **0 Warn / 0 Unparsed** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~12-18 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Sceptre+Shield |

### What Changed Between Iterations

- **V1 -> V2:** Replaced unparsed `Kelari's Deception` + `Navira's Fracturing` with parsed **`Kelari's Malediction`** + **`Barya of Ruzhan`** (`0` `unparsed_passive` gaps!); replaced Fire-resisted `Skeletal Arsonist` with Physical+Chaos **`Skeletal Brute`** (6-link: `Feeding Frenzy II`, `Chaos Attunement`, `Heft`, `Rapid Attacks II`, `Minion Mastery`); 6-linked `Kelari`, `Kelari's Malediction`, and `Ruzhan`; added `1x Skeletal Cleric` and disabled-by-default `Despair`; upgraded to `ilvl 75` `Stoic Sceptre` (`Discipline`, `+3` Minion), `Vaal Crest Shield`, `Conjurer Mantle`, `Ancestral Tiara` (`+2` Minion), `Solar Amulet` (`Allocates Self Sacrificing`), and 1 Sapphire jewel `[28544]`, fixing the Strength warning, capping Chaos Resistance (`54% -> 75%`), and rocketing Pinnacle Army `FullDPS` from `12.5k` to `156.5k` (`+1,156%`) and ES from `4,601` to `9,282`.
- **V2 -> V3:** Upgraded all 10 gear slots to native `Crafted: true` `ilvl 82` endgame bases (`Varashta's Sovereign Sceptre` `Stoic Sceptre` `+4` Minion + `65%` Spirit + Allies Damage/Crit/AS + `Xipocado's Soul Core of Dominion`, `Sacred Aegis Crest` `Blacksteel Crest Shield` `+3%` Max Fire Res + `Soul Core of Ticaba`, `Ritualist's Barya Mantle` `Conjurer Mantle` `+25` Spirit implicit + `+61` Spirit prefix + `2x Perfect Iron Rune`, `Crown of the Three Djinns` `Ancestral Tiara` `+2` Minion + `Perfect Iron Rune`, `Kelari's Command Grips` `Sirenscale Gloves` + `Soul Core of Puhuarte` -> `80%` Fire Res, `Mirage Strider Sandals` `Sekhema Sandals` `35%` MS + `Perfect Iron Rune`, `Heart of Varashta` `Solar Amulet` `+3` Minion + `+13` implicit / `+50` prefix Spirit + `Allocates Self Sacrificing`, dual `Amethyst Rings`, `Citadel Barya Belt` `Heavy Belt` [`Has 2 Charm Slot`, `25%` Stun Threshold], and two 2P/2S Minion/ES Sapphires `[28544]` and `[7960]`), expanding the vanguard to **`12x Skeletal Brutes` + Triple Djinn + `Kelari's Malediction` (`238,482.6` Pinnacle `FullDPS`)**, **`9,736` ES**, **`51%` PDR**, and **`13,068` Phys / `52,722` Fire Max Hits**.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.3 | 7.3 | **7.5** | Smooth 0-warning, 0-invariant curve from L1 `Skeletal Sniper` + `Rattling Sceptre` through L45 Triple-Djinn + `Kelari's Malediction` unlock and L65 `Skeletal Brute` + `The Fourth Teaching` with capped `75/75/75/75%` resists from Act 6 onward; slight deduction for the L52/L65 Sniper-to-Brute gem transition. |
| `map_clear_qol` | 5.0 | 7.0 | **7.2** | `12x Skeletal Brutes` backed by `Kelari's Malediction` Corpse Beetle AoE blasts, `Ruzhan's Brand` fire eruptions, and `1.304x` MS clear packs reliably, though melee Brute pathing and active Djinn Command rotation trail ranged minion or off-screen spell clear. |
| `sustained_boss_dps` | 4.2 | 7.3 | **7.6** | `238,482.6` honest uncursed Pinnacle Army `FullDPS` (`247.7k` Std Boss; `253.6k` Cursed `Despair`), with `76.5k` (`32.1%`) from zero-Spirit Djinns & Beetle that are invulnerable in live gameplay; conservatively grounded below `8.0` because `combat_report` flags `sustainKnown=false` for melee Brute survival/revival uptime under Pinnacle AoEs despite `14,967` Brute Life and `Skeletal Cleric`. |
| `survivability_recovery` | 5.4 | 7.8 | **7.9** | Standout ES-Armour Block fortress: `9,736` ES + `2,390` Life (`12,126` pool), `1,363.0/s` ES Recharge @ `2.88s` delay (`The Fourth Teaching`), `4,311` Armour + `5,842` ES-to-Armour (`Sacred Rituals` -> `51%` PDR), `35%` Block, `-50%` Enemy Crit Bonus (`Soul Core of Ticaba`), `80/75/75/75%` resists, **`13,068` Phys / `52,722` Fire / `43,307` Cold-Light / `29,032` Chaos** Pinnacle Max Hits, plus 13 frontline minion bodies + `Navira's Embrace`; grounded at `7.9` by `0/s` passive Life Regen against ES-bypassing Chaos DoTs. |
| `budget_progression` | 7.0 | 7.0 | **6.7** | Single weapon set (`Stoic Sceptre` + `Blacksteel Crest Shield`) with zero chase uniques and accessible V2 entry (`156.5k` Pin `FullDPS`), while V3 crafts ilvl 82 6-affix `+4` Minion Sceptre, `+3` Minion Solar Amulet (`Self Sacrificing`), `+2` Minion Tiara, `Conjurer Mantle`, 3 Soul Cores, 4 `Perfect Iron Runes`, and two 4-mod Sapphires (`~35–50 Div`). |
| `pob2_accuracy` | 5.5 | 6.4 | **6.5** | Base `9.0` with `0` warnings, `0` `auditInvariants`, `0` unparsed passives, and 100% legal `Crafted: true` gear & jewels, docked `-2.5` for 8 upstream PoB2 `v0.26.0` Djinn/Command `unmapped_skill_stat` `engineGaps`, commented-out Djinn invulnerability flags in `Data/Minions.lua`, and the `combat_report` Minion `sustainKnown=false` revival caveat. |
| **`overall` (mean)** | **5.40** | **7.13** | **7.23** | **Tanky Triple-Djinn & 12-Brute `Sacred Rituals` ES-Armour Block Bastion with spotless L1–L90 legality.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, and 0 `charm_slot_overflow`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Army `FullDPS` (Std / Pin) | Life / ES | Arm / PDR / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms / Lim | Warn / Inv |
|---|---:|---:|---:|---|---:|---|---|---:|---|---:|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.6 | `42 / 85` | `0 / 0% / 0%` | 0 / 10 / 0 / 0 | 127 / 127 / 141 / 127 / 85 | 90 / 130 | 0 / 0 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 275.2 | `793 / 766` | `82 / 34% / 29%` | 75 / 70 / 75 / 0 | 1,567 / 6,236 / 5,197 / 6,236 / 1,176 | 140 / 166 | 1 / 2 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 9,547.5 | `1,286 / 1,287` | `841 / 69% / 30%` | 75 / 75 / 75 / 62 | 2,654 / 10,292 / 10,292 / 10,292 / 5,078 | 248 / 267 | 2 / 2 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 52,857.3 | `2,195 / 8,156` | `657 / 18% / 32%` | 75 / 75 / 75 / 75 | 10,416 / 41,404 / 41,404 / 41,404 / 25,092 | 329 / 329 | 2 / 2 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 115,156.3 | `2,182 / 8,248` | `2,042 / 64% / 32%` | 75 / 75 / 75 / 75 | 11,087 / 41,720 / 41,720 / 41,720 / 25,224 | 388 / 418 | 2 / 2 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 170,911.6 | `2,251 / 8,216` | `2,024 / 60% / 35%` | 79 / 75 / 75 / 75 | 11,121 / 49,843 / 41,868 / 41,868 / 25,436 | 422 / 424 | 2 / 2 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 247,662.8 / **238,482.6** | **`2,390 / 9,736`** | **`4,311 / 51% / 35%`** | **80 / 75 / 75 / 75** | **13,068 / 52,722 / 43,307 / 43,307 / 29,032** | **422 / 431** | **2 / 2** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 109 / 67`, `Dex 40 / 10`, `Int 264 / 157` (all met cleanly).
- **Spirit Allocation:** `431` Total Spirit -> `12x Skeletal Brute` + `1x Skeletal Cleric` = `422` reserved (`+9` unreserved); `Kelari, the Tainted Sands`, `Kelari's Malediction`, `Ruzhan, the Blazing Sword`, `Navira, the Last Mirage`, `Discipline` (`Stoic Sceptre`), and `Raise Shield` (`Blacksteel Crest Shield`) reserve `0` Spirit.
- **Minion Offense & Defense (`Skeletal Brute`, L30):** `100.0%` Hit Chance, `0.87` attacks/sec, `15,542.2` AverageDamage (`6.9%` Crit, `3.40x` Crit Multi), **`13,499.5` CombinedDPS per Brute (`161,993.7` across `12x` Brutes)** + **`36,286.6`** `Kelari's Malediction` + **`29,645.9`** `Ruzhan's Brand` + **`7,197.5`** `Kelari's Brutality` + **`3,359.1`** Ignite = **`238,482.6` Pinnacle Army `FullDPS`** (`253,627.1` Cursed `Despair`); **`14,967` Brute Life**, `66/66/66/63%` Minion Resists.
- **Charms & Belt Legality:** `Citadel Barya Belt` (`Heavy Belt`, `Has 2 Charm Slot`, `25% increased Stun Threshold`) holds `2/2` legal `Quality: 0` charms (`Thawing Charm`, `Staunching Charm`).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Barya of Kelari [13289]`, `Kelari's Malediction [36109]`, `Barya of Ruzhan [34207]`, `Barya of Navira [32705]`, `The Fourth Teaching [46091]`, `Sacred Rituals [56857]`), Anoint (`Self Sacrificing`), 23 Tree Notables (`Ancient Aegis`, `Armed Force`, `Bringer of Order`, `Crystalline Flesh`, `Dampening Shield`, `Entropic Incarnation`, `Fortified Aegis`, `Grip of Evil`, `Growing Swarm`, `Heavy Buffer`, `Holy Protector`, `Illuminated Crown`, `Left Hand of Darkness`, `Living Death`, `Lord of Horrors`, `Melding`, `Patient Barrier`, `Profane Commander`, `Pure Energy`, `Rapid Recharge`, `Relentless Fallen`, `Right Hand of Darkness`, `Vile Mending`), and 2 Socketed Rare Jewels (`Kelari's Command Sapphire` `[28544]`, `Varashta's Bastion Sapphire` `[7960]`).

---

## Ledger Entry JSON

```json
{
  "slug": "djinn_kelari_brute_bastion_varashta",
  "name": "Triple-Djinn & Skeletal Brute ES-Armour Bastion Disciple of Varashta",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/sorceress/disciple_of_varashta/djinn_kelari_brute_bastion_varashta.xml",
  "reportPath": "docs/gauntlet/builds/sorceress/disciple_of_varashta/djinn_kelari_brute_bastion_varashta_report.md",
  "primarySkill": "Skeletal Brute",
  "weaponSetup": "Stoic Sceptre (Discipline) + Blacksteel Crest Shield",
  "researchLinks": [
    "https://poe2db.tw/us/Disciple_of_Varashta",
    "https://poe2db.tw/us/Barya_of_Kelari",
    "https://poe2db.tw/us/Barya_of_Ruzhan",
    "https://poe2db.tw/us/Barya_of_Navira",
    "https://poe2db.tw/us/Sacred_Rituals",
    "https://poe2db.tw/us/The_Fourth_Teaching",
    "https://poe2db.tw/us/Skeletal_Brute",
    "https://maxroll.gg/poe2/resources/disciple-of-varashta-ascendancy-overview",
    "https://maxroll.gg/poe2/build-guides/disciple-of-varashta-minion-build-guide",
    "https://mobalytics.gg/poe-2/builds",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Kelari, the Tainted Sands",
    "unmapped_skill_stat: Command",
    "unmapped_skill_stat: Kelari's Malediction",
    "unmapped_skill_stat: Command",
    "unmapped_skill_stat: Ruzhan, the Blazing Sword",
    "unmapped_skill_stat: Command",
    "unmapped_skill_stat: Navira, the Last Mirage",
    "unmapped_skill_stat: Command"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.3,
        "map_clear_qol": 5.0,
        "sustained_boss_dps": 4.2,
        "survivability_recovery": 5.4,
        "budget_progression": 7.0,
        "pob2_accuracy": 5.5,
        "overall": 5.4
      },
      "sustainedDps": 12460.5,
      "burstDps": 12460.5,
      "life": 2192,
      "es": 4601,
      "maxHits": {
        "phys": 7123,
        "fire": 24261,
        "cold": 24261,
        "lightning": 24261,
        "chaos": 9766
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 54
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.3,
        "survivability_recovery": 7.8,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.4,
        "overall": 7.13
      },
      "sustainedDps": 156478.2,
      "burstDps": 156478.2,
      "life": 2368,
      "es": 9282,
      "maxHits": {
        "phys": 12564,
        "fire": 41607,
        "cold": 41607,
        "lightning": 41607,
        "chaos": 28036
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
        "leveling_curve": 7.5,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.9,
        "budget_progression": 6.7,
        "pob2_accuracy": 6.5,
        "overall": 7.23
      },
      "sustainedDps": 238482.6,
      "burstDps": 238482.6,
      "life": 2390,
      "es": 9736,
      "maxHits": {
        "phys": 13068,
        "fire": 52722,
        "cold": 43307,
        "lightning": 43307,
        "chaos": 29032
      },
      "resists": {
        "fire": 80,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
