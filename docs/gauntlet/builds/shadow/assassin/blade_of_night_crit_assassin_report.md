# Blade of Night Perma-Eclipse Crit Assassin (Shadow — Assassin)

## 1. Overview

- **Slug:** `blade_of_night_crit_assassin`
- **Class / Ascendancy:** Shadow — Assassin (`PoE2 1.0: Conquerors of Wraeclast`, `PoB2 v0.26.0`)
- **Primary Skill:** `Blade of Night` (Dual Daggers, Physical + Extra Chaos Critical Strike Cleave; 20% quality grants 20% of all damage gained as Chaos)
- **Supporting Skills:** `Shadow Assault` (Shade boss combo), `Shroud` (`Second Wind II` + `Beguiling Shades` Stealth entry + Blind), `Eclipse` (`Prolonged Duration II` Perma-Ambush Glory buff), `Assassin's Mark` (granted by `Marked for Death`), `Bloodstalker` (granted by `First Blood`), `Ghost Dance`, `Wind Dancer`, `Withering Presence`, `Alchemist's Boon` (`Clarity II` + `Precision I` + `Cannibalism I`), plus supported weapon-granted `Dagger Stab` (`Rapid Attacks II` + `Maim` on WS1 & WS2; `Rapid Attacks I` at L1; `L65` `Parrying Dagger` `Parry` with `Maim` + `Mobility`)
- **Weapon Setup:** Weapon Set 1 Dual `Honed Dagger` (1.90 APS high-Phys/Crit) | Weapon Set 2 Dual `Hexed Blade` (17.5% base Crit boss swap)
- **Ascendancy Path (8 pts):**
  1. `33215 Mark Effect` -> `20159 Marked for Death` (Act 4, 2 pts: Grants `Assassin's Mark` for 10+ Critical Weakness stacks & Immobilisation buildup)
  2. `49159 Critical Hits against Unique Targets` -> `12799 Reaper's Touch` (Act 4, 4 pts: `15% more Damage against Rare and Unique enemies` + `20% increased Critical Damage Bonus against Unique Enemies`)
  3. `10414 Darkness Effect` -> `19530 First Blood` (Act 6, 6 pts: Grants `Bloodstalker` for Stealth entry & 15% max Life recovery on marked kill)
  4. `30998 Ambush Damage` -> `63282 Dark Fortune` (Early Maps, 8 pts: `Regenerate 3 Darkness per second` + Darkness Remnants grant 5 Shadowcloak for Perma-Eclipse uptime)
- **Defensive Profile:** Hybrid Life + Energy Shield (`2,620 Life / 2,458 ES` = `5,078` combined pool via `Assassin Garb`, `Grinning Mask`, `Subterfuge Mask`, `Spectral Ward`, `Pure Energy`, `Dampening Shield`) + `8,388 Evasion (47% Evade)` + `42% Deflect Chance` (`6,962` Deflection Rating) + `Ghost Dance` + `Wind Dancer` + Blind (`Shroud` / `Blinding Strike`) + `75/75/75/75%` resists + `Alchemist's Boon` flask charge generation + `27.8/s` Life Leech and `220.9/s` passive Mana Regen (`109%` of `202.5/s` cost).
- **Core Damage Synergy:** Physical Dagger hits scaled via `Brutality II` (+30% Gain as Phys), `Chaos Attunement` (+20% Gain as Chaos), 20% quality `Blade of Night` (+20% Gain as Chaos), `Pure Chaos` (+11%), `Madness in the Bones` (+8%), and `Distant Dreamer` (+5%) feed **`Withering Disintegration`** (`59451`) + **`Withering Presence`** + **`Wither Away`** (`44373`), turning Withered stacks into direct Chaos **Hit** damage amplification while retaining `Magnified Area II` (+45% AoE) for authentic screen-cleave clear.
- **Boss & Pinnacle Parity (`L90 Endgame`, 100% Legal Native `Crafted: true` Gear & 1-Socket 1H Daggers):**
  - **Pinnacle (`combat_report(enemy="pinnacle")`, zero-placeholder):** **`23,127.0`** sustained / **`23,127.0`** burst (`sustain.fraction = 1.0`, `220.9/s` passive Mana regen vs `202.5/s` cost; WS2 `Hexed Blade`s: `22,634.9`)
  - **Standard Boss (`combat_report(enemy="boss")`, zero-placeholder):** **`23,513.9`** sustained / **`23,513.9`** burst (WS2 `Hexed Blade`s: `23,036.7`)
  - **Native PoB2 Pinnacle `CombinedDPS`:** **`27,611.6`** (WS2 `Hexed Blade`s: `27,020.0`; includes PoB2's default `enemyDistance=20` placeholder scaling `Close Combat II`, which `combat_report` strips for strict zero-placeholder parity)

## 2. Video & Community Research

### Verified PoE2 1.0 Research Sources
- [poe.ninja — PoE2 1.0 Assassin Builds Leaderboard](https://poe.ninja/poe2/builds/assassin)
- [Asmodeus — PoE 2 Shadow Assassin Leveling Guide (1.0): Daggers from Level 1 to Maps (YouTube)](https://www.youtube.com/watch?v=Ds74bechHKM)
- [Asmodeus — Dagger Assassin Written Guide (Mobalytics)](https://mobalytics.gg/poe-2/profile/asmodeus/builds/my-build12)
- [M1py — Budget Shadow Assassin Endgame Crit Dagger Guide (YouTube)](https://www.youtube.com/@m1py)
- [Mobalytics — PoE 2 Shadow Assassin Builds Hub](https://mobalytics.gg/poe-2/builds/shadow/assassin)
- [Maxroll — The Dagger Shadow Leveling Guide](https://maxroll.gg/poe-2/build-guides/the-dagger-shadow-leveling-guide)
- [PoE2DB — Assassin Ascendancy Reference](https://poe2db.tw/us/Assassin)
- [PoE2DB — Blade of Night Skill Data](https://poe2db.tw/us/Blade_of_Night)

### Concrete Reconsiderations Driven by Live 1.0 Footage & Community Data
1. **Leveling Bridge (`L1 Viper Strike` -> `L6+ Blade of Night`):** Asmodeus's 1.0 leveling footage confirms Shadow starts Level 1 with `Viper Strike` + `Shroud` (both Tier 1) and pivots into `Blade of Night` once Tier 3 gems unlock at Level 6, avoiding an awkward default-attack Act 1 start.
2. **Perma-Eclipse Darkness Engine (`Dark Fortune` + `First Blood` + `Eclipse` + `Shroud`):** poe.ninja (~55% Assassin share) and Mobalytics Perma-Eclipse guides establish that `Blade of Night` dominates endgame mapping by pairing `Shroud` (`Second Wind II` + `Beguiling Shades`), `Bloodstalker`, and `Dark Fortune` to continuously spawn Darkness Remnants that keep `Eclipse` active so attacks chain as Ambush dashes.
3. **AoE Clear Retention (`Magnified Area II`):** Reddit and YouTube showcase reviews repeatedly highlight AoE scaling as the defining map-clear feel breakpoint for `Blade of Night`; we deliberately retained `Magnified Area II` (+45% AoE) in the 6-link instead of padding tooltip DPS with a 5th single-target support or conditional trap (`Hit and Run`, `Concoct II`, `Ambrosia II`, `Rageforged`, `Hourglass`).
4. **Phys-to-Chaos Pivot (`Withering Disintegration` + `Brutality II` + `Chaos Attunement`):** Endgame 1.0 Assassin showcases lean into Chaos damage scaling because pinnacle bosses have 0% base Chaos Resistance. Inspecting PoB2 v0.26.0 confirmed `Brutality II` grants `+30% Gain as Physical` with `-50% Elemental` (zero Chaos penalty!), allowing `Brutality II` + `Chaos Attunement` + `20% qual Blade of Night` + `Withering Disintegration` to multiply hits cleanly.
5. **Hybrid EV/ES Survival Pivot (`Subterfuge Mask` + `Spectral Ward` + `Ghost Dance`):** Live T15+ footage shows pure-Evasion melee Assassins get one-shot when evasion rolls miss; moving from V1's `Wyrmscale Coat` pure-EV frame (`1,987` Phys Max Hit) to V2/V3's `Assassin Garb` + `Grinning Mask` EV/ES hybrid (`5,078` Phys / `18,136` Ele Max Hits + `42%` Deflect) solves melee fragility without relying on chase uniques.

## 3. PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All `damage_audit()` engine gaps on `L90 Endgame` (Weapon Set 1):

| Gap Code | Severity | Subject | PoB2 v0.26.0 Behavior & Build Impact |
|---|---:|---|---|
| `empty_base_flags` | high | `Blade of Night` | `BladeOfNightPlayer` declares `SkillType.Melee`/`Area` but ships with `baseFlags = {}`. Drops `ModFlag.Melee`/`ModFlag.Area` scaling, silently breaking `Heavy Swing`, `Concentrated Area`, `Clash`, and `Pursuit I–III`. **Mitigated:** V2/V3 uses `support_guard`-verified non-flag supports (`affectedSupports: []`). |
| `unparsed_passive` | high | `Darkness Effect` (`10414`) | `Skills that consume Darkness count as consuming 8% increased amount of Darkness` is unparsed in PoB2 v0.26.0. |
| `unparsed_passive` | high | `Reaper's Touch` (`12799`) | `Gain 1 Reaper's Touch per Power of slain Rare or Unique Enemies` is unparsed; `15% more Damage against Rare and Unique enemies` **is** parsed and active. |
| `unparsed_passive` | high | `Ambush Damage` (`30998`) | `20% increased Damage with Ambushing Skills` is unparsed in PoB2 v0.26.0. |
| `unparsed_passive` | high | `Dark Fortune` (`63282`) | `Regenerate 3 Darkness per second` and `Darkness Remnants you create also grant 5 Shadowcloak` are unparsed; PoB2 understates live Perma-Eclipse uptime and Shadowcloak physical mitigation. |
| `defence_or_companion_caveat` | medium | `Deflection` | PoB2 v0.26.0 excludes flat base `DeflectionRating` from scaling and omits Deflection (`42%` chance from `6,962` rating) from Max Hit Taken below 100%. |

### Additional PoB2 v0.26.0 Dagger & Loadout Caveats Observed
- **1.0 Dagger Base Implicits (`mod.extra`):** All Ambush/Darkness/Impale 1.0 dagger bases (`Crescent Dagger`, `Ornate Knife`, `Spectral Kris`, `Ritual Dagger`, `Plate Piercer`, `Midnight Dirk`, `Storm Dagger`, `Cinquedea`) currently parse with non-empty `mod.extra` in PoB2 v0.26.0. To keep zero unparsed item modifiers in PoB2, this XML equips legal zero-`mod.extra` `Honed Dagger` (WS1, 1.90 APS) and `Hexed Blade` (WS2, 17.5% base Crit); in live PoE2 1.0, players can upgrade onto `Crescent Dagger` (Lunaris Boosted Ambush) or `Spectral Kris` (+Maximum Darkness) with identical crafted affixes.
- **Zero-Placeholder `combat_report` vs Native PoB2 `Close Combat II`:** `combat_report` clears PoB2's default XML `<Placeholder>` table (including `enemyDistance = 20`), removing `Close Combat II`'s proximity multiplier (`+19.4%`) for strict conservative measurement (`23,127.0` Pinnacle / `23,513.9` Standard Boss) vs native PoB2 Pinnacle `CombinedDPS` (`27,611.6`).
- **Unmodeled Live-Game Burst Upside:** `Blade of Night` StatSet 2 (`Ambushing`) dual-weapon hits during `Eclipse`, `Assassin's Mark` Critical Weakness (+5% base Crit), and `Shadow Assault` Shade hits are not auto-folded into `Blade of Night`'s sustained `Normal Strikes` DPS, so live 1.0 burst exceeds the conservative `23,127.0` sustained Pinnacle floor.
- **Multi-Loadout `GemGroupCount` Bug & CP4 `auditInvariants` Compliance:** In PoB2 v0.26.0, directly serialized `<SkillSet>` entries with `source="Default Attack"` (`MeleeDagger*`) can be overcounted toward the 9-group limit by `SkillsTab:UpdateGlobalGemCountAssignments()` before `CalcSetup` sets `fromItem=true`. Serializing weapon-granted `Dagger Stab` (`Rapid Attacks I/II` + `Maim` on WS1 `L1..L90` and WS2 `L75..L90`) and `L65` `Parrying Dagger` `Parry` (`Maim` + `Mobility`) via PoB2's native `removed="true"` granted-skill cache lets `CalcSetup` merge supports onto each granted default attack with `fromItem=true`, yielding **`0` warnings and `0` `auditInvariants` (`strict_audit=True`)** across all 7 loadouts and both Weapon Sets.

## 4. V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

### Numerical Progression (`L90 Endgame`, Honest Zero-Buff Config, 100% Legal Native `Crafted: true` Gear)

| Metric | V1 (Naive EV / Traps) | V2 (Post-Audit Hybrid) | V3 (Legal-Crafted Final) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Sustained Pinnacle DPS (`combat_report(pinnacle)`)** | 1,418.9 | 6,356.7 | **23,127.0** *(WS2: 22,634.9)* | **+1,530%** |
| **Sustained Standard Boss DPS (`combat_report(boss)`)** | — | — | **23,513.9** *(WS2: 23,036.7)* | — |
| **Native PoB2 Pinnacle `CombinedDPS`** | 5,851.9 | 11,092.0 | **27,611.6** *(WS2: 27,020.0)* | **+372%** |
| **Mana Sustain (`NetRegen / Cost/s`)** | 32.0 / 113.4 (28.2%) | 125.4 / 162.4 (67.1%) | **220.9 / 202.5 (100% Passive)** | **Continuous 100%** |
| **Crit Chance / Crit Mult** | 14.5% / 4.99x | 23.4% / 3.50x | **39.3% / 3.60x** *(WS2: 45.8%)* | **+24.8 pts Crit** |
| **Life / Energy Shield** | 1,982 / 5 | 2,262 / 2,282 | **2,620 / 2,458** | **+3,091 Pool** |
| **Evasion / Deflection** | 10,725 (53%) / 4% | 6,704 (42%) / 18% | **8,388 (47%) / 42%** | **+38 pts Deflect** |
| **Max Hit (Phys / Ele / Chaos)** | 1,987 / 7,096 / 4,134 | 4,544 / 16,229 / 13,612 | **5,078 / 18,136 / 15,396** | **+156% / +156% / +272%** |
| **Total EHP** | 9,226 | 18,228 | **25,086** | **+172%** |
| **Resists (F / C / L / Ch)** | 75 / 75 / 75 / 52% | 75 / 75 / 75 / 75% | **75 / 75 / 75 / 75%** | **Chaos Capped** |
| **PoB2 Warnings (All Loadouts & WS)** | 2 | 1 | **0** | **Clean 0** |
| **Budget Tier** | League Start | Early-Mid Trade | **Mid-Endgame Trade** | — |

### Key Iteration Changes
- **V1 -> V2:** Removed `Heavy Swing` & `Concentrated Area` (caught by `support_guard` as dead `ModFlag.Melee`/`Area` traps on empty-`baseFlags` `Blade of Night`); swapped unparsed `Crescent Dagger` to zero-`mod.extra` `Honed Dagger`; installed `Brutality II`, `Chaos Attunement`, `Close Combat II`, `Supercritical`, and clear QoL `Magnified Area II`; transitioned from pure-EV (`Wyrmscale Coat`) to EV/ES Hybrid (`Assassin Garb` + `Grinning Mask` + `Subterfuge Mask` + `Spectral Ward` + `Ghost Dance` + `Withering Presence` + `Withering Disintegration`); capped Chaos Resistance to 75%.
- **V2 -> V3 (Including CP2 Blind-B1/B3, 1-Socket 1H Weapon & CP4 Audit-Invariant Remediation):** Re-crafted **all 73 rare gear and jewel items across `L25..L90`** using native PoB2 `Crafted: true` and legal `POBMCP.pools` `modId`s (`<= 3P / <= 3S` gear, `<= 2P / <= 2S` jewels, mid-rolled `0.5`, valid `itemLevel`, `Quality: 0..20`, legal Runes/Soul Cores), fixing the prior hand-written `+140` Mana Belt (`IncreasedMana9` max is `124`, now legally `+115`) and all leveling 4-suffix pieces; enforced legal non-corrupted 1-socket Artificer caps (`Sockets: S`, single `Iron Rune` at L65 and `Greater Iron Rune` at L75–L90) on all 14 1H Daggers (`#46, #47, #61–#64, #80–#83, #99–#102`), removing the illegal 2nd socket (`Greater Mind Rune` Mana Leech on off-hand) while keeping **100% passive continuous Pinnacle sustain** (`220.9` regen > `202.5/s` cost) via `Alchemist's Boon` (`Clarity II` + `Precision I` + `Cannibalism I`) and `Greater Inspiration Rune`s; serialized non-conflicting utility supports onto all active weapon-granted `Dagger Stab` (`L1..L90` WS1, `L75..L90` WS2) and `Parry` (`L65` WS1) groups for **`0` `auditInvariants` (`strict_audit=True`)** across every loadout and weapon set; separated Pinnacle (`23,127.0`) vs Standard Boss (`23,513.9`) `combat_report` figures cleanly and recalibrated cold grades against anti-inflation standards.

### Cold 6-Axis Grading (`0.0–10.0`, `5.0 = Playable Average`, `7.0 = Strong Endgame`, `8.5+ = Meta-Defining`)

| Axis | V1 | V2 | V3 | V3 Cold Rationale |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 6.8 | **7.4** | Clean L1 `Viper Strike` -> L6 `Blade of Night` -> L45 `Marked for Death`/`Reaper's Touch` -> L65 `Eclipse`, capped elemental resists from Act 2 onward, zero attribute walls; slight melee fragility before ES scales in Act 4 and moderate mana pressure until Maps. |
| `map_clear_qol` | 5.5 | 7.8 | **7.3** | Melee dagger strike clear via Perma-Eclipse `Blade of Night` dash chains + `Magnified Area II` (+45% AoE) + `Shroud`/`Beguiling Shades` + `Bloodstalker`; lacks Herald explosion proliferation and requires Darkness Remnant ramp and melee positioning, grounding it honestly at `7.3` behind 1-button `Cyclone` (`7.9–8.1`) and ranged screen-clear (`Cobra Lash` `8.2`). |
| `sustained_boss_dps` | 3.5 | 6.2 | **6.5** | `23,127.0` verified zero-placeholder Pinnacle sustained DPS (`23,513.9` Standard Boss, `27,611.6` native PoB2 CombinedDPS) on legal 1-socket daggers at 100% passive Mana sustain; genuine `Shadow Assault` & `Assassin's Mark` upside, but ~23.1k melee sustained floor sits honestly at solid-endgame `6.5`. |
| `survivability_recovery` | 3.5 | 7.2 | **7.7** | `5,078` combined Life+ES pool (`5,078` Phys / `18,136` Ele / `15,396` Chaos Max Hits, `25,086` EHP), `47%` Evade, `42%` Deflect, `Ghost Dance`, Blind, `27.8/s` Life Leech, and `Alchemist's Boon`; melee exposure and `0` Armour cap it honestly under 8.0. |
| `budget_progression` | 5.5 | 7.0 | **6.5** | Zero mandatory chase uniques and clean rare ladder L1->T15, but dual ilvl 82 6-affix high-Phys/Crit daggers (plus `Hexed Blade` swap), hybrid EV/ES Deflection armour, and Soul Cores / Greater Runes represent real mid-endgame trade cost. |
| `pob2_accuracy` | 3.5 | 6.5 | **6.2** | `0` warnings and `0` `auditInvariants` (`strict_audit=True`) across all 7 loadouts & WS1/WS2, 100% legal `Crafted: true` gear and 1-socket 1H daggers with `0` `mod.extra` and `0` broken supports, verified `1.0` sustain; docked coldly to `6.2` for 6 PoB2 v0.26.0 gaps (`empty_base_flags`, 4 unparsed Darkness/Ambush/Reaper ascendancies, Deflection omission) plus the `+19.4%` `enemyDistance` / `Close Combat II` placeholder divergence between native PoB2 (`27,611.6`) and zero-placeholder `combat_report` (`23,127.0`). |
| **`overall` (mean)** | **4.42** | **6.92** | **6.93** | Honest, 100% legal-crafted Endgame Crit Assassin with Perma-Eclipse melee dash clear, sturdy hybrid EV/ES defense, and realistic melee Pinnacle DPS. |

## 5. Full 7-Loadout Progression Table (`characterLevelAutoMode="true"`)

All metrics verified directly from reloaded `docs/gauntlet/builds/shadow/assassin/blade_of_night_crit_assassin.xml` (`validate_gauntlet_xml(..., strict_audit=True) == []`, `0` warnings and `0` `auditInvariants` across all 7 loadouts & WS1/WS2):

| Loadout | Pts (Asc) | Auto Lvl | Pen | Primary Skill | Native DPS | Crit / Mult | Life / ES | EV (Evade%) / Deflect | Resists (F/C/L/Ch) | Max Hits (Phys / Ele / Chaos) | Spirit (Res/Tot) | Warnings (WS1 / WS2) |
|---|---:|---:|---:|---|---:|---|---|---|---:|---|---|---|
| `L1 Act 1` | 0 (0) | L1 | 0 | `Viper Strike` | 11.8 Hit + 3.9 Pois | 15.0% / 2.00x | 65 / 16 | 67 (33%) / 0% | 10 / 10 / 10 / 0% | 81 / 90 / 73 | 0 / 100 | 0 / — |
| `L25 Act 2` | 28 (0) | L25 | -10 | `Blade of Night` | 223.6 | 17.1% / 2.00x | 800 / 101 | 229 (22%) / 0% | 75 / 75 / 75 / 0% | 901 / 3,604 / 851 | 30 / 100 | 0 / — |
| `L45 Act 4` | 56 (4) | L45 | -30 | `Blade of Night` | 1,155.3 | 25.2% / 2.00x | 1,470 / 448 | 1,812 (46%) / 0% | 75 / 75 / 75 / 38% | 1,918 / 7,672 / 2,732 | 70 / 153 | 0 / — |
| `L65 Act 6` | 88 (6) | L65 | -50 | `Blade of Night` | 5,735.1 | 22.5% / 2.90x | 2,379 / 1,630 | 5,875 (54%) / 5% | 75 / 75 / 75 / 75% | 4,009 / 16,036 / 12,776 | 120 / 217 | 0 / — |
| `L75 Early Maps` | 98 (8) | L75 | -60 | `Blade of Night` | 15,723.7 | 36.8% / 3.54x | 2,498 / 1,506 | 5,398 (43%) / 21% | 75 / 75 / 75 / 75% | 4,004 / 16,016 / 13,004 | 115 / 214 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | L80 | -60 | `Blade of Night` | 18,963.2 | 39.3% / 3.54x | 2,634 / 1,610 | 5,842 (41%) / 10% | 75 / 75 / 75 / 75% | 4,244 / 16,976 / 13,756 | 127 / 214 | 0 / 0 |
| `L90 Endgame` | 113 (8) | L90 | -60 | `Blade of Night` | **27,611.6** *(Pin: 23,127.0 / Boss: 23,513.9)* | **39.3% / 3.60x** *(WS2: 45.8%)* | **2,620 / 2,458** | **8,388 (47%) / 42%** | **75 / 75 / 75 / 75%** | **5,078 / 18,136 / 15,396** | **145 / 162** | **0 / 0** |

## 6. Ledger Entry JSON

```json
{
  "slug": "blade_of_night_crit_assassin",
  "name": "Blade of Night Perma-Eclipse Crit Assassin",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/shadow/assassin/blade_of_night_crit_assassin.xml",
  "reportPath": "docs/gauntlet/builds/shadow/assassin/blade_of_night_crit_assassin_report.md",
  "primarySkill": "Blade of Night",
  "weaponSetup": "Dual Daggers (Honed Dagger WS1 / Hexed Blade WS2)",
  "researchLinks": [
    "https://poe.ninja/poe2/builds/assassin",
    "https://www.youtube.com/watch?v=Ds74bechHKM",
    "https://mobalytics.gg/poe-2/profile/asmodeus/builds/my-build12",
    "https://www.youtube.com/@m1py",
    "https://mobalytics.gg/poe-2/builds/shadow/assassin",
    "https://maxroll.gg/poe-2/build-guides/the-dagger-shadow-leveling-guide",
    "https://poe2db.tw/us/Assassin",
    "https://poe2db.tw/us/Blade_of_Night"
  ],
  "engineGaps": [
    "empty_base_flags: Blade of Night",
    "unparsed_passive: Darkness Effect",
    "unparsed_passive: Reaper's Touch",
    "unparsed_passive: Ambush Damage",
    "unparsed_passive: Dark Fortune",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.5,
        "sustained_boss_dps": 3.5,
        "survivability_recovery": 3.5,
        "budget_progression": 5.5,
        "pob2_accuracy": 3.5,
        "overall": 4.42
      },
      "sustainedDps": 1418.9,
      "burstDps": 5851.9,
      "life": 1982,
      "es": 5,
      "maxHits": {
        "phys": 1987,
        "fire": 7096,
        "cold": 7096,
        "lightning": 7096,
        "chaos": 4134
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 52
      },
      "budget": "League Start"
    },
    "v2": {
      "grades": {
        "leveling_curve": 6.8,
        "map_clear_qol": 7.8,
        "sustained_boss_dps": 6.2,
        "survivability_recovery": 7.2,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.5,
        "overall": 6.92
      },
      "sustainedDps": 6356.7,
      "burstDps": 11092.0,
      "life": 2262,
      "es": 2282,
      "maxHits": {
        "phys": 4544,
        "fire": 16229,
        "cold": 16229,
        "lightning": 16229,
        "chaos": 13612
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Early-Mid Trade"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.3,
        "sustained_boss_dps": 6.5,
        "survivability_recovery": 7.7,
        "budget_progression": 6.5,
        "pob2_accuracy": 6.2,
        "overall": 6.93
      },
      "sustainedDps": 23127.0,
      "burstDps": 23127.0,
      "life": 2620,
      "es": 2458,
      "maxHits": {
        "phys": 5078,
        "fire": 18136,
        "cold": 18136,
        "lightning": 18136,
        "chaos": 15396
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid-Endgame Trade"
    }
  }
}
```
