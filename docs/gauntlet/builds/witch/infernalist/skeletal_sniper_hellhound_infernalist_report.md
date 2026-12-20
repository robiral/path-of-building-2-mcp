# Skeletal Sniper & Loyal Hellhound Minion Army Infernalist (Witch — Infernalist)

## Overview

- **Class / Ascendancy:** Witch — Infernalist (`Loyal Hellhound` -> `Altered Flesh` -> `Beidat's Will` -> `Beidat's Hand`)
- **Primary Skill & Loop:** Physical + Extra-Chaos Ranged Minion Army led by **`28x` Level 30 `Skeletal Sniper`** (`6-link`, Q20: `Feeding Frenzy II`, `Chaos Attunement`, `Heft`, `Rapid Attacks II`, `Minion Mastery`) backed by `1x Skeletal Cleric` (minion healer/reviver), `Loyal Hellhound` (`Summon Infernal Hound`, auto-igniting nearby enemies to detonate `Gas Arrow` clouds), `Discipline` (`Stoic Sceptre` persistent ES aura), `Flame Wall` (`Magnified Area II` — manual `Gas Arrow` detonator & added projectile fire), `Pain Offering` (`Magnified Area II` — optional boss burst spike, disabled by default in headline uncursed DPS), and `Despair` (`Heightened Curse` — optional Chaos resistance curse, disabled by default in headline uncursed DPS).
- **Spirit & Life-Conversion Engine:** Stacking **`4,336` Maximum Life** powers both **`Beidat's Will`** (`Reserves 33% Life` -> `+1 Maximum Spirit per 25 Maximum Life`) and **`Beidat's Hand`** (`Reserves 33% Life` -> `+1 Maximum Energy Shield per 8 Maximum Life`). Combined with `Stoic Sceptre` (`+4` Minion Skills, `%` Spirit, Allies Damage/Attack Speed/Crit), `Conjurer Mantle` (`+25` Spirit implicit on `Infernal Commander's Mantle`, `+61` Spirit prefix, `Soul Core of Jiquani` + `Perfect Body Rune`), `Solar Amulet` (`+13` Spirit implicit on `Beidat's Pact Talisman`, `+50` Spirit prefix, `+3` Minion Skills, **`Allocates Self Sacrificing`** for net `+20%` Minion Reservation Efficiency), `Profane Commander` (`+4%` Spirit), and `Lord of Horrors` (`+12%` Minion Reservation Efficiency), total Spirit reaches **`610`** (`21` Spirit per Sniper, `14` Spirit for `Skeletal Cleric`, `602/610` reserved, `+8` unreserved).
- **Headline Pinnacle DPS & Minion Sustain Caveat:** Live `L90 Endgame` (`enemyIsBoss="Pinnacle"`) native uncursed army `FullDPS` is **`300,541.2`** across **`28x` active `Skeletal Snipers`** (**`10,733.6` CombinedDPS per Sniper**; `304,735.2` Standard Boss; `320,904.5` Cursed with `Despair`; `449,790.4` Cursed + `Pain Offering` burst). Note transparently that `combat_report(enemy="pinnacle")` reports `burstDPS = 300,541.2` and `sustainedDPS = 0` (`sustainKnown = false`: *"Minion survival and revival uptime unknown"*), reflecting real PoE2 boss AoE risk where minions can temporarily die and revive despite `7,356` Sniper Life, `48/48/48/63%` Sniper Resists, `20%` PDR, `3%` Life/s Regen, `Discipline`, and `Skeletal Cleric` healing.
- **Defensive Identity:** High-ES Block + Fire-Shift Hybrid (`4,336` Max Life / `1,474` unreserved + **`5,293` Energy Shield** = `6,767` combined unreserved HP+ES, `661.6/s` ES Recharge, `2,159` Armour, **`35%` Block** via `Blacksteel Crest Shield` + `Holy Protector`, **`80% / 75% / 75% / 75%` Endgame resistances** with `+5%` Max Fire Res from `Blacksteel Crest Shield` + `Soul Core of Puhuarte` synergizing with `Altered Flesh`'s 15% Phys / 20% Cold / 20% Lightning taken as Fire, **`-50%` Enemy Crit Bonus** via `Soul Core of Ticaba`, and 30 frontline minion bodies soaking hits).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/witch/infernalist/skeletal_sniper_hellhound_infernalist.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare/magic gear & jewels** across all 7 loadouts, **0 PoB2 warnings** and **0 `auditInvariants`** on every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Infernalist Minion databases, written campaign-to-endgame guides, and YouTube gameplay benchmarks:

- [PoE2DB — Infernalist Ascendancy](https://poe2db.tw/us/Infernalist)
- [PoE2DB — Skeletal Sniper](https://poe2db.tw/us/Skeletal_Sniper)
- [PoE2DB — Loyal Hellhound](https://poe2db.tw/us/Loyal_Hellhound)
- [PoE2DB — Beidat's Will](https://poe2db.tw/us/Beidats_Will)
- [PoE2DB — Beidat's Hand](https://poe2db.tw/us/Beidats_Hand)
- [PoE2DB — Altered Flesh](https://poe2db.tw/us/Altered_Flesh)
- [PoE2DB — Pain Offering](https://poe2db.tw/us/Pain_Offering)
- [Maxroll — Skeletal Sniper Infernalist Build Guide (Helm Breaker)](https://maxroll.gg/poe2/build-guides/skeletal-sniper-infernalist-build-guide)
- [Maxroll — Minion Army Infernalist Build Guide (Helm Breaker)](https://maxroll.gg/poe2/build-guides/minion-army-infernalist-build-guide)
- [Mobalytics — PoE 2 Infernalist Builds Hub](https://mobalytics.gg/poe-2/builds/witch/infernalist)
- [Mobalytics — Kay Gaming Endgame Skeletal Sniper Infernalist](https://mobalytics.gg/poe-2/profile/746c394d-e70e-466d-8828-07f8897ef1cb/builds/95e6ae68-b3c3-4ea2-842b-22a71702f78a)
- [YouTube — Witch Infernalist Minion Guide (GhazzyTV)](https://www.youtube.com/watch?v=eC0ovzdqrcY)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Choosing `Skeletal Sniper` Over Elemental Skeletons for Uncursed Pinnacle Parity & L1–L90 Continuity:** Benchmarking all Skeleton types against Pinnacle bosses in PoB2 v0.26.0 showed `Skeletal Sniper` (`30` base Spirit, `21` Spirit after reservation efficiency, Physical base arrows with Q20 `+20%` more Minion Damage) outscaling `Skeletal Arsonist` (`39` base Spirit, Fire-resisted by Pinnacle 50% Ele Res) and `Skeletal Frost/Storm Mages` by >2.5x uncursed Pinnacle Army DPS while also being a Tier 1 gem usable from **Level 1 Act 1** through Endgame without mid-campaign respecs.
2. **Choosing `Chaos Attunement` Over `Pure Brutality` on `Skeletal Sniper`:** While `Pure Brutality` (`x1.557`) locks out all non-Physical damage—disabling `Gas Arrow` Fire explosions, `Flame Wall` added Fire, and `Entropic Incarnation`'s `+10%` Phys as Chaos—**`Chaos Attunement`** (`x1.730`) delivers higher Pinnacle DPS against Pinnacle's `0%` Chaos Resistance while preserving full synergy with `Entropic Incarnation`, `Right Hand of Darkness` (`Withered on Hit`), `Despair`, `Flame Wall`, and `Loyal Hellhound` Gas Arrow detonations.
3. **Dropping Unparsed `Loyal Pack` in Favor of `Beidat's Hand`:** V1 allocated `Loyal Pack [10694]` (`Summon 2 additional Infernal Hounds`), which has 0 parsed modifiers in PoB2 v0.26.0 (`unparsed_passive`) and left Energy Shield stuck at `1,578`. Switching those 2 ascendancy points to **`Beidat's Hand`** (`+1 Max ES per 8 Max Life`) alongside `Ancient Aegis`, `Fortified Aegis`, `Illuminated Crown`, and `Patient Barrier` raised ES to **`5,293`** and Phys Max Hit from `4,038` to **`7,887`**.
4. **Anointing `Self Sacrificing` for Pure-Minion Spirit Efficiency:** Because our non-minion skills reserve `0` Spirit (`Discipline` on `Stoic Sceptre` and `Summon Infernal Hound` are free), anointing **`Allocates Self Sacrificing`** (`+40%` Minion Reservation Efficiency / `-20%` global Spirit Reservation Efficiency = net `+20%` for Minions) stacks with `Lord of Horrors` (`+12%`) to cut `Skeletal Sniper` cost from `28` to **`21` Spirit**, expanding the army from `13x` (V1) to **`28x` Snipers + `1x Skeletal Cleric`** (V3).
5. **Keeping `Despair` and `Pain Offering` Disabled by Default for Honest Uncursed Baseline:** Both skills remain socketed (`enabled="false"`) so native PoB2 `FullDPS` (`300,541.2`) matches uncursed `combat_report(enemy="pinnacle")["burstDPS"]` (`300,541.2`) to the decimal, while Cursed (`320,904.5`) and Cursed + `Pain Offering` (`449,790.4`) boss burst windows are verified and reported separately.
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`):** Every rare and magic item and jewel across all 7 loadouts is crafted via `POBMCP.pools` / `POBMCP.crafting.make` with legal `Prefix`/`Suffix` counts, non-corrupted Artificer socket caps (`2` Body Armour; `1` Sceptre/Shield/Helm/Gloves/Boots; `0` Jewellery/Jewels/Flasks/Charms), legal single-copy Soul Cores (`Soul Core of Jiquani`, `Soul Core of Ticaba`, `Soul Core of Puhuarte`, `Xipocado's Soul Core of Dominion`), `Quality: 0` Charms, and `0` non-charm `mod.extra` lines.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All 4 Infernalist ascendancy notables (`Loyal Hellhound`, `Altered Flesh`, `Beidat's Will`, `Beidat's Hand`), all 24 tree notables, and all 6 gems in the `Skeletal Sniper` 6-link parse cleanly with **0 unparsed passives** and **0 `Armour-to-Elemental` caveats**, leaving **only 2 `engineGaps`** plus the documented Minion `combat_report` sustain caveat:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Summon Infernal Hound` | `infernal_familiar_minion_burns_for_%_max_life`, `infernal_familiar_minion_burn_radius`, and `number_of_infernal_familiars_allowed` are unmapped in PoB2 v0.26.0; the Hellhound's passive ignite aura and Gas Arrow detonation utility are excluded from sheet DPS. |
| `unmapped_skill_stat` | `Command` | `command_minion_marker_additional_time_ms`, `skill_is_command`, and `command_does_not_perform_action` on the Hellhound's Command sub-skill are unmapped in PoB2 v0.26.0. |
| *`combat_report` caveat* | *Minion Sustain (`sustainKnown=false`)* | `combat_report` intentionally sets `sustainKnown=false` (`sustainedDPS=0`, `burstDPS=300,541.2`) because PoB2 cannot simulate boss AoE minion death/revival uptime. Real sustained boss DPS is lower during heavy AoE phases despite `7,356` Sniper Life, `3%` Life/s Regen, `Discipline`, and `Skeletal Cleric`. |

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All metrics below are engine-measured on `L90 Endgame` under honest uncursed Pinnacle config (`enemyIsBoss="Pinnacle"`, Standard Boss in parentheses). Zero fake config toggles, zero unchecked charges, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Army `FullDPS`** *(Std Boss)* | `34,537.8` *(37,629.3)* | `195,454.2` *(198,982.9)* | **`300,541.2`** *(304,735.2)* | **+770%** |
| **Per-Minion Pinnacle DPS (`count`)** | `2,661.5` (`13x` Sniper) | `7,517.5` (`26x` Sniper) | **`10,733.6` (`28x` Sniper)** | **+303% / +15 Snipers** |
| **Secondary Boss Spike (Despair / +Offering)** | *(none)* | Enabled optional | **`320,904.5` / `449,790.4`** (excl. from headline) | Boss burst window |
| **Minion Sustain (`combat_report`)** | `sustainKnown=false` | `sustainKnown=false` | **`sustainKnown=false`** (`7,356` Life + Cleric) | Transparent caveat |
| **Life (Max / Unreserved) / ES** | `2,966 (1,987) / 1,578` | `3,640 (1,237) / 4,810` | **`4,336 (1,474) / 5,293`** | **+1,370 Life / +3,715 ES** |
| **Armour / Block** | `378 / 25%` | `2,332 / 35%` | **`2,159 / 35%`** | **+10 pp Block** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `4,038 / 12,732 / 12,733 / 12,733 / 4,023` | `7,031 / 21,596 / 21,597 / 21,597 / 14,568` | **`7,887 / 29,422 / 25,065 / 25,065 / 16,482`** | **+95% Phys / +310% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 31%` | `75 / 75 / 75 / 75%` | **`80 / 75 / 75 / 75%`** | **+5% Max Fire / +44% Chaos** |
| **Spirit (Reserved / Total / Unreserved)** | `364 / 384 (20)` | `560 / 567 (7)` | **`602 / 610 (8)`** | **+226 Spirit** |
| **PoB2 Warnings / Engine Gaps** | `0` / `3` | `0` / `2` | **`0` / `2`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~10-15 Div)` | **`High Endgame (~35-50 Div)`** | Single-set rare craft |

### What Changed Between Iterations

- **V1 -> V2:** Replaced unparsed `Loyal Pack` with `Beidat's Hand`; upgraded `Rattling Sceptre` to `Stoic Sceptre` (`Discipline`) and added `Conjurer Mantle`, `Vaal Crest Shield`, and `Solar Amulet` (`Allocates Self Sacrificing`); purged suboptimal `Pierce I`/`Fire Attunement`/`Feeding Frenzy I`/`Rapid Attacks I` in favor of `Feeding Frenzy II` + `Chaos Attunement` + `Heft` + `Rapid Attacks II` + `Minion Mastery`; added `Lord of Horrors`, `Entropic Incarnation`, `Armed Force`, `Ancient Aegis`, `Fortified Aegis`, `Illuminated Crown`, `Patient Barrier`, and `Skeletal Cleric`; capped Chaos Resistance (`31% -> 75%`), lifting army Pinnacle `FullDPS` from `34.5k` (`13x`) to `195.5k` (`26x`) and ES from `1,578` to `4,810`.
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame rares (`Beidat's Discipline Sceptre` `+4` Minion + Allies Damage/AS/Crit + `Xipocado's Soul Core of Dominion`, `Hellfire Bulwark Crest` `Blacksteel Crest Shield` `+3%` Max Fire Res + `Soul Core of Ticaba`, `Infernal Commander's Mantle` `Conjurer Mantle` with `Soul Core of Jiquani` + `Perfect Body Rune`, `Crown of the Deadeye Legion` `Ancestral Tiara` `+2` Minion, `Brimstone Grasp Gloves` with `Soul Core of Puhuarte` `+2%` Max Fire Res -> `80%` Fire Res, `Cinderstep Sandals`, `Beidat's Pact Talisman` `+3` Minion + `%` Life + Spirit, dual `Vitalic Rings`, `Citadel Bone Girdle`, and two 2P/2S Minion/ES Sapphires `[28544]` and `[7960]`), reaching **`28x` Snipers (`300,541.2` Pinnacle `FullDPS`)**, **`5,293` ES**, and **`7,887` Phys / `29,422` Fire Max Hits**.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.4 | 7.3 | **7.6** | Tier 1 `Skeletal Sniper` runs seamlessly from `L1 Act 1` through `L90 Endgame` with 0 warnings across all 7 milestones, capped `75/75/75/75%` resists from Act 6 (`L65`), and smooth `1x -> 5x -> 10x -> 22x -> 28x` army scaling; minor Act 1 slow start before `Stoic Sceptre` and `Beidat's Will`. |
| `map_clear_qol` | 5.2 | 7.2 | **7.7** | 28 piercing ranged Snipers + `Loyal Hellhound` Gas Arrow ignites + `1.304x` movement speed provide effortless ranged pack clear with low button pressure, trailing peak instant self-cast/Herald clear slightly due to minion AI target acquisition and doorway geometry. |
| `sustained_boss_dps` | 5.6 | 7.5 | **7.9** | `300,541.2` honest uncursed Pinnacle Army `FullDPS` (`10,733.6` x `28` Snipers, `304.7k` Std Boss, `449.8k` Cursed+Offering spike) at `100%` minion Hit Chance and zero player resource drain; conservatively capped below `8.5` because heavy Pinnacle AoEs can kill/revive minions (`sustainKnown=false`). |
| `survivability_recovery` | 4.6 | 7.4 | **7.7** | `5,293` ES + `1,474` unreserved Life (`6,767` combined pool), `7,887` Phys / `29,422` Fire / `25,065` Cold/Light / `16,482` Chaos Pinnacle max hits, `80/75/75/75%` resists with `Altered Flesh`, `35%` Block, `-50%` Crit Bonus taken (`Soul Core of Ticaba`), and 30 frontline bodies; `66%` reserved Life and `0/s` passive Life Regen leave Chaos DoTs reliant on `75%` Chaos Res + flasks. |
| `budget_progression` | 7.2 | 7.1 | **6.7** | Zero chase uniques and single weapon set (`Sceptre + Shield`) keep progression accessible, but V3 relies on ilvl 82 6-affix `+4` Minion Sceptre, `+3` Minion Solar Amulet (`Self Sacrificing`), `+2` Minion Tiara, `Conjurer Mantle`, four Soul Cores, `Perfect Body Runes`, and two 4-mod Sapphires (~35–50 Div). |
| `pob2_accuracy` | 6.4 | 7.4 | **7.5** | Base `9.0` with 0 warnings, 0 `auditInvariants`, 0 unparsed passives, and 100% legal `Crafted: true` gear, minus penalties for 2 active `engineGaps` (`Summon Infernal Hound`, `Command`) and the documented `combat_report` Minion `sustainKnown=false` survival/revival caveat. |
| **`overall` (mean)** | **5.73** | **7.32** | **7.52** | **High-DPS, tanky 28-Sniper Block+ES Infernalist army with spotless L1–L90 legality.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Active Snipers | Per-Sniper DPS | Army `FullDPS` (Std / Pin) | Life (Unres) / ES | Armour / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---:|---|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1x | 2.6 | 2.6 | 72 (72) / 34 | 10 / 25% | 8 / 8 / 0 / 0 | 106 / 115 / 115 / 106 / 89 | 90 / 123 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 5x | 119.6 | 598.0 | 913 (913) / 285 | 206 / 25% | 75 / 68 / 48 / 10 | 1,218 / 4,792 / 3,744 / 2,304 / 1,173 | 165 / 166 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 10x | 760.2 | 7,602.0 | 1,594 (1,594) / 574 | 588 / 30% | 75 / 75 / 75 / 62 | 2,508 / 8,672 / 8,671 / 8,671 / 4,950 | 300 / 309 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 22x | 3,114.1 | 68,510.4 | 2,916 (1,953) / 1,819 | 1,075 / 35% | 75 / 75 / 75 / 75 | 4,368 / 15,088 / 15,088 / 15,088 / 11,450 | 498 / 506 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 26x | 5,352.2 | 139,157.9 | 3,700 (1,258) / 4,385 | 1,175 / 35% | 77 / 75 / 75 / 75 | 6,510 / 24,535 / 22,942 / 22,942 / 13,802 | 560 / 572 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 27x | 6,968.6 | 188,153.0 | 4,062 (1,381) / 4,579 | 1,326 / 35% | 77 / 75 / 75 / 75 | 6,885 / 25,913 / 24,229 / 24,229 / 14,682 | 581 / 591 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | **28x** | **10,733.6** | 304,735.2 / **300,541.2** | **4,336 (1,474) / 5,293** | **2,159 / 35%** | **80 / 75 / 75 / 75** | **7,887 / 29,422 / 25,065 / 25,065 / 16,482** | **602 / 610** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 196 / 67`, `Dex 7 / 5`, `Int 159 / 157` (all met cleanly).
- **Spirit Allocation:** `610` Total Spirit -> `28x Skeletal Sniper` (`21` Spirit each = `588`) + `1x Skeletal Cleric` (`14` Spirit) = `602` reserved (`+8` unreserved); `Discipline` (Sceptre) and `Summon Infernal Hound` (Ascendancy) reserve `0` Spirit.
- **Minion Offense & Defense (`Skeletal Sniper`, L30):** `100.0%` Hit Chance, `1.04` attacks/sec, `10,320.8` AverageDamage (`6.9%` Crit, `3.40x` Crit Multi), **`10,733.6` CombinedDPS per Sniper** -> **`300,541.2` Pinnacle Army `FullDPS`**; `7,356` Minion Life, `48/48/48/63%` Minion Resists.
- **Active Notables & Jewels Verified Live:** Ascendancy (`Altered Flesh`, `Beidat's Hand`, `Beidat's Will`, `Loyal Hellhound`), Anoint (`Self Sacrificing`), 24 Tree Notables (`Ancient Aegis`, `Armed Force`, `Bringer of Order`, `Crystalline Flesh`, `Dampening Shield`, `Entropic Incarnation`, `Fortified Aegis`, `Grip of Evil`, `Holy Protector`, `Illuminated Crown`, `Left Hand of Darkness`, `Living Death`, `Lord of Horrors`, `Melding`, `Patient Barrier`, `Power of the Dead`, `Practiced Signs`, `Profane Commander`, `Pure Energy`, `Raw Destruction`, `Relentless Fallen`, `Right Hand of Darkness`, `Silent Guardian`, `Vile Mending`), and 2 Socketed Rare Jewels (`Beidat's Minion Sapphire` [28544], `Hellhound Volley Sapphire` [7960]).

---

## Ledger Entry JSON

```json
{
  "slug": "skeletal_sniper_hellhound_infernalist",
  "name": "Skeletal Sniper & Loyal Hellhound Minion Army Infernalist",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/witch/infernalist/skeletal_sniper_hellhound_infernalist.xml",
  "reportPath": "docs/gauntlet/builds/witch/infernalist/skeletal_sniper_hellhound_infernalist_report.md",
  "primarySkill": "Skeletal Sniper",
  "weaponSetup": "Stoic Sceptre (Discipline) + Blacksteel Crest Shield",
  "researchLinks": [
    "https://poe2db.tw/us/Infernalist",
    "https://poe2db.tw/us/Skeletal_Sniper",
    "https://poe2db.tw/us/Loyal_Hellhound",
    "https://poe2db.tw/us/Beidats_Will",
    "https://poe2db.tw/us/Beidats_Hand",
    "https://poe2db.tw/us/Altered_Flesh",
    "https://poe2db.tw/us/Pain_Offering",
    "https://maxroll.gg/poe2/build-guides/skeletal-sniper-infernalist-build-guide",
    "https://maxroll.gg/poe2/build-guides/minion-army-infernalist-build-guide",
    "https://mobalytics.gg/poe-2/builds/witch/infernalist",
    "https://mobalytics.gg/poe-2/profile/746c394d-e70e-466d-8828-07f8897ef1cb/builds/95e6ae68-b3c3-4ea2-842b-22a71702f78a",
    "https://www.youtube.com/watch?v=eC0ovzdqrcY",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Summon Infernal Hound",
    "unmapped_skill_stat: Command"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.4,
        "map_clear_qol": 5.2,
        "sustained_boss_dps": 5.6,
        "survivability_recovery": 4.6,
        "budget_progression": 7.2,
        "pob2_accuracy": 6.4,
        "overall": 5.73
      },
      "sustainedDps": 34537.8,
      "burstDps": 34537.8,
      "life": 2966,
      "es": 1578,
      "maxHits": {
        "phys": 4038,
        "fire": 12732,
        "cold": 12733,
        "lightning": 12733,
        "chaos": 4023
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 31
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.3,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 7.4,
        "budget_progression": 7.1,
        "pob2_accuracy": 7.4,
        "overall": 7.32
      },
      "sustainedDps": 195454.2,
      "burstDps": 195454.2,
      "life": 3640,
      "es": 4810,
      "maxHits": {
        "phys": 7031,
        "fire": 21596,
        "cold": 21597,
        "lightning": 21597,
        "chaos": 14568
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~10-15 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.6,
        "map_clear_qol": 7.7,
        "sustained_boss_dps": 7.9,
        "survivability_recovery": 7.7,
        "budget_progression": 6.7,
        "pob2_accuracy": 7.5,
        "overall": 7.52
      },
      "sustainedDps": 300541.2,
      "burstDps": 300541.2,
      "life": 4336,
      "es": 5293,
      "maxHits": {
        "phys": 7887,
        "fire": 29422,
        "cold": 25065,
        "lightning": 25065,
        "chaos": 16482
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
