# Viper Strike Buckler Parry Poison Assassin (Shadow — Assassin)

## 1. Overview

- **Slug:** `viper_strike_poison_assassin`
- **Class / Ascendancy:** Shadow — Assassin (`PoE2 1.0: Conquerors of Wraeclast`, `PoB2 v0.26.0`)
- **Primary Skill:** `Viper Strike` (1H Dagger + Evasion Buckler, 100% Poison on Hit, `+120%` more Poison Magnitude + `+50%` more at 20% quality; avoids the `-30%` Dual-Wield hit penalty to maximize single-hit Poison magnitude)
- **Supporting Skills:** `Viper's Bite` (converts Poisons into Necrotic Poison & summons Serpents), `Duplicity` (`Dagger & Parrying Shield` Parry into Stealth + Shade), `Despair` (`Heightened Curse` + `Focused Curse` Chaos resistance shred), `Herald of Plague` (Poison proliferation on kill + activates `Agonising Calamity` +40% Chaos Damage + `Clarity I` + `Precision I`), `Plague Bearer` (`Magnified Area II` + `Vitality I` stored-Poison AoE Nova clear), `Withering Presence` (Withered debuff), `Wind Dancer` (+30% more Evasion Rating), `Into The Shadows` (granted by `Into the Shadows`), plus serialized weapon-granted `Dagger Stab` (`Rapid Attacks II` + `Maim` on WS1 & WS2) and `Parry` (`Shattering Parry` + `Mobility` on WS1)
- **Weapon Setup:** Weapon Set 1 **1H `Honed Dagger` + `Desert Buckler`** (Grants `Parry` with `Shattering Parry` + `Mobility`, `25%` Block, `+3%` Max Chaos Res, `14,286` Evasion, `64%` Deflection) | Weapon Set 2 **Dual `Honed Daggers`** (`Dagger Stab` with `Rapid Attacks II` + `Maim`, multi-stack / pack swap, `0` warnings, `0` `auditInvariants`)
- **Ascendancy Path (8 pts — distinct 1st/2nd trial choices & pathing from Build 1):**
  1. `42596 Poison Damage` -> `22050 Lethal Venom` (Act 4, 2 pts: `Poisons you inflict deal Damage 30% faster` + `12% increased Magnitude of Poison` + 50% re-infliction into unscalable 16s Necrotic Poison on expiry)
  2. `25344 Reduced Enemy Detection Range` -> `11312 Into the Shadows` (Act 4, 4 pts: Grants `Into The Shadows` + `Veil of Night` / `Elusive Shade` Deflect-in-Stealth synergy)
  3. `49159 Critical Hits against Unique Targets` -> `12799 Reaper's Touch` (Act 6, 6 pts: `15% more Damage against Rare and Unique enemies` — scales both Hit & Poison)
  4. `40007 Movement Speed while Stealthed` -> `63282 Dark Fortune` (Early Maps, 8 pts: `Regenerate 3 Darkness per second` + Darkness Remnants grant 5 Shadowcloak, pathed directly from `Into the Shadows`)
- **Defensive Profile:** Pure Life + Layered Avoidance & Active Parry (`3,083 Life / 7 ES`, `14,286 Evasion` = `60%` Evade, `64%` Deflect Chance from `13,286` Deflection Rating at base `40%` Deflect Effect, `25%` Buckler Block + Active `Parry` + `Duplicity` Parry->Stealth, `75/75/75/78%` resists with `+3%` Max Chaos Res on `Desert Buckler`, `31,370` Total EHP, `30.8/s` Life Regen + `Ultimate Life Flask`).
- **Core Damage Synergy:** Single-hit Physical + Chaos Dagger damage (`Honed Dagger` with legal 1-socket `Citaqualotl's Soul Core of Foulness` — live-verified strongest single-socket Poison+Hit DPS over `Soul Core of Tacati` and `Greater Iron Rune` — while WS2 Dual Daggers pair `Citaqualotl's Soul Core of Foulness` main-hand with global `Soul Core of Tacati` off-hand; scaled by `Brutality II`, `Supercritical` crit-amplified Poison, `Deadly Poison II`, `Swift Affliction II`, `Low Tolerance` +60% Magnitude on non-poisoned targets, `Dark Entries` +1 Chaos Skills, `Pure Chaos`, `Madness in the Bones`, `Distant Dreamer`, `Agonising Calamity`, `Despair`, and live-game `Withering Presence` + `Wither Away`) before counting unlimited 16-second Necrotic Poison stacks re-inflicted by `Lethal Venom` and `Viper's Bite` Serpents.
- **Boss & Pinnacle Parity (`L90 Endgame`, 100% Legal Native `Crafted: true` Gear & 1-Socket 1H Daggers):**
  - **Uncursed Pinnacle** (`Despair` & `Withering Presence` disabled; verified identical with empty placeholders): **`9,761.4` Hit + `35,881.8` Single-Stack Poison = `45,643.2` Total Sustained Pinnacle DPS** (`versions.v3.sustainedDps`; WS2 Dual Daggers: `12,044.4 + 29,058.3 = 41,102.7`)
  - **Cursed Pinnacle (Despair; Withered unconfigured = 0)** (`Despair` active; Withered stacks left unconfigured at `0`, verified identical whether `Withering Presence` is enabled or disabled): **`11,203.3` Hit + `48,081.7` Single-Stack Poison = `59,284.9` Total Pinnacle DPS** (`versions.v3.burstDps`; WS2 Dual Daggers: `13,783.4 + 38,938.2 = 52,721.6`)
  - **Standard Boss:** **`45,898.7`** uncursed (`10,016.8` Hit + `35,881.8` Poison; WS2: `41,521.9`) / **`59,540.4`** Cursed (Despair; Withered unconfigured = 0) (`11,458.7` Hit + `48,081.7` Poison; WS2: `53,140.8`)
  - **`combat_report` Verification:** Via `combat_skills.lua`'s `showAverageFallback`, `combat_report(enemy="pinnacle")` directly confirms **`45,643.2` Uncursed Pinnacle Sustained DPS** (`combat_report(enemy="boss") = 45,898.7`; WS2 `41,102.7` Pinnacle / `41,521.9` Boss) with **`sustainKnown = True`** and **`sustain.fraction = 1.0`** (`213.9/s` passive Mana regen vs `119.0/s` cost = `180%`), matching native Hit + Single-Stack Poison verbatim.

## 2. Video & Community Research

### Verified PoE2 1.0 Research Sources
- [poe.ninja — PoE2 1.0 Assassin Builds Leaderboard](https://poe.ninja/poe2/builds/assassin)
- [Mobalytics — PoE 2 Shadow Assassin Builds Hub](https://mobalytics.gg/poe-2/builds/shadow/assassin)
- [Asmodeus — PoE 2 Shadow Assassin Leveling Guide (1.0): Daggers from Level 1 to Maps (YouTube)](https://www.youtube.com/watch?v=Ds74bechHKM)
- [Asmodeus — Dagger Assassin Written Guide (Mobalytics)](https://mobalytics.gg/poe-2/profile/asmodeus/builds/my-build12)
- [Maxroll — The Dagger Shadow Leveling Guide](https://maxroll.gg/poe-2/build-guides/the-dagger-shadow-leveling-guide)
- [PoE2DB — Assassin Ascendancy Reference](https://poe2db.tw/us/Assassin)
- [PoE2DB — Viper Strike Skill Data](https://poe2db.tw/us/Viper_Strike)
- [PoE2DB — Viper's Bite Skill Data](https://poe2db.tw/us/Viper_S_Bite)

### Concrete Reconsiderations Driven by Live 1.0 Footage & Community Data
1. **Resolving the `Lethal Venom` vs Multi-Stack Poison Trap:** Community theorycraft on `r/PathOfExile2` / `r/pathofexile2builds` highlighted that `Lethal Venom`'s non-Necrotic lockout (`Cannot inflict non-Necrotic Poison on targets already inflicted with non-Necrotic Poison`) creates an anti-synergy if paired with `+1 max poison` investment (`Stacking Toxins` `-20%` Poison Magnitude or `Escalating Poison`). Crucially, PoB2 v0.26.0 does **not** parse the lockout line, so `Escalating Poison` falsely inflates PoB2 Poison DPS by `+50.7%`. In V2/V3 we deliberately stripped `Escalating Poison` and `Stacking Toxins`, instead leaning into single-stack cycling (`Swift Affliction II` shorter duration + `Low Tolerance` `+60%` Poison Magnitude on unpoisoned targets + `Deadly Poison II` + `Viper's Bite` Necrotic Serpent conversion). *(Players preferring multi-stack `Viper's Bite` without `Lethal Venom` can alternatively swap `Lethal Venom` for `First Blood`.)*
2. **1H Dagger + Buckler (`Parry` + `Duplicity` + `+26%` Single-Hit Poison):** Testing Dual Daggers vs 1H Dagger + `Desert Buckler` revealed `Viper Strike`'s `-30%` Dual-Wield hit penalty directly reduces single-stack Poison magnitude by ~26% while sacrificing Buckler Block (`25%`), `Parry`, `Duplicity` Parry->Stealth, `+190` Life, `+25%` EV-to-Deflection, and `+3%` Max Chaos Res. Putting Dual Daggers on Weapon Set 2 preserves the community dual-set swap without compromising main-hand boss poison hits or survivability.
3. **Rejecting `Concoct II` & `Heavy Swing` Traps:** CP1 `support_guard` caught `Concoct II` (unmodeled Life Flask charge drain on skill use) and `Heavy Swing` (`ModFlag.Melee` silently ignored on empty-`baseFlags` `Viper Strike`). Replacing them with `Brutality II` (`+30%` Gain as Phys, zero Chaos/Poison penalty), `Supercritical` (`+75%` Crit Bonus scaling Crit Poison at 0% mana mult), `Swift Affliction II`, `Deadly Poison II`, and `Bursting Plague` (real pack-clear explosion QoL) more than doubled honest Poison DPS.
4. **Chaos Conversion Breaks Physical Leech:** Engine verification in V2 revealed `Viper Strike`'s Chaos damage conversion yields `0` recovery from `Physical Attack Damage Leeched as Life/Mana`. In V3 we removed dead Physical Leech suffixes and rebuilt recovery cleanly around `213.9/s` passive Mana Regen (`180%` of the `119.0/s` cost), `Vitality I` (`30.8/s` Life Regen), `Reaping` (`1%` Life on kill), and `Ultimate Life Flask`.

## 3. PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All `damage_audit()` engine gaps on `L90 Endgame` (Weapon Set 1):

| Gap Code | Severity | Subject | PoB2 v0.26.0 Behavior & Build Impact |
|---|---:|---|---|
| `empty_base_flags` | high | `Viper Strike` | `ViperStrikePlayer` declares `SkillType.Melee`/`Area` with `baseFlags = {}`, breaking `ModFlag.Melee`/`Area` supports (`Heavy Swing`, `Concentrated Area`, `Clash`, `Pursuit I–III`). **Mitigated:** V2/V3 uses clean supports (`affectedSupports: []`). |
| `unmapped_skill_stat` | medium | `Bursting Plague` | `support_bursting_plague_store_%_poison_applied_magnitude_towards_burst` and `max_value_%_of_max_life` are unmapped in PoB2; real pack-clear explosion damage is unmodeled. |
| `unparsed_passive` | high | `Into the Shadows` (`11312`) | `Grants Skill: Into The Shadows` is parsed, while `Veil of Night` (`Deflected Hits do not break Stealth`) and `Elusive Shade` (`Deflect all Hits while in Stealth`) are unparsed. |
| `unparsed_passive` | high | `Reaper's Touch` (`12799`) | Kill-power stack line is unparsed; `15% more Damage against Rare and Unique enemies` **is** parsed. |
| `unparsed_passive` | high | `Lethal Venom` (`22050`) | `Poisons you inflict deal Damage 30% faster` **is** parsed, while the non-Necrotic lockout and 50% re-infliction into 16s Necrotic Poison are unparsed. PoB2 therefore models only single-stack baseline Poison DPS (`35,881.8` uncursed / `48,081.7` Cursed (Despair; Withered unconfigured = 0)) rather than multi-stack Necrotic boss ramp. |
| `unparsed_passive` | high | `Reduced Enemy Detection Range` (`25344`) | Stealth detection radius reduction is unparsed in PoB2 v0.26.0. |
| `unparsed_passive` | high | `Dark Fortune` (`63282`) | `Regenerate 3 Darkness per second` and `5 Shadowcloak` on Darkness Remnants are unparsed. |
| `defence_or_companion_caveat` | medium | `Deflection` | PoB2 v0.26.0 excludes flat base `DeflectionRating` from scaling and omits Deflection (`64%` Deflect Chance from `13,286` Deflection Rating, base `40%` Deflect Effect) from Max Hit Taken below 100%. |

### Additional PoB2 v0.26.0 & `combat_report` Caveat
- **`Viper Strike` `showAverage` Flag:** `ViperStrikePlayer` sets `base_skill_show_average_damage_instead_of_dps` (and triggers a Stealth Poison Nova sub-skill). Native PoB2 directly computes **Uncursed Pinnacle** `TotalDPS = 9,761.4` + `PoisonDPS = 35,881.8` (**`45,643.2`**) and **Cursed Pinnacle (Despair; Withered unconfigured = 0)** `TotalDPS = 11,203.3` + `PoisonDPS = 48,081.7` (**`59,284.9`**), and MCP's `combat_skills.lua` (`showAverageFallback`) now verifies **`45,643.2` Uncursed Pinnacle** (`45,898.7` Boss) with `sustainKnown = True` and `sustain.fraction = 1.0` (`213.9/s` regen vs `119.0/s` cost = `180%`) directly inside `combat_report`. Note that PoB2 measures `Despair` curse while Withered stacks remain unconfigured (`0`), so live-game Withered stacks from `Withering Presence` represent additional unmodeled upside rather than inflated PoB2 DPS.
- **1.0 Dagger Base Implicits (`mod.extra`):** Uses zero-`mod.extra` `Honed Dagger` in PoB2; in live PoE2 1.0, `Ornate Knife` (highest base phys damage + Lucky Ambush hits) or `Ritual Dagger` are natural endgame bases with identical affixes.

## 4. V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

### Numerical Progression (`L90 Endgame`, Honest Zero-Buff Config, 100% Legal Native `Crafted: true` Gear)

| Metric | V1 (Dual Dagger Traps) | V2 (Buckler Clean) | V3 (Legal-Crafted Final) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Uncursed Pinnacle Hit + Single-Poison DPS** | — | — | **45,643.2** *(9,761.4 Hit + 35,881.8 Pois)* | — |
| **Cursed Pinnacle (Despair; Withered unconfigured = 0) Hit + Single-Poison DPS** | 13,496.4 *(trap-inflated)* | 33,071.8 | **59,284.9** *(11,203.3 Hit + 48,081.7 Pois)* | **+339%** |
| **Standard Boss DPS (Uncursed / Cursed (Despair; Withered unconfigured = 0))** | — | — | **45,898.7 / 59,540.4** | — |
| **Mana Sustain (`NetRegen / Cost/s`)** | 46.3 / 79.0 (58.6%) | 127.5 / 100.0 (128%) | **213.9 / 119.0 (180%)** | **Continuous 100%** |
| **Crit Chance / Crit Mult** | 20.2% / 2.20x | 29.6% / 3.36x | **39.3% / 3.60x** | **+19.1 pts Crit** |
| **Life / Energy Shield** | 1,938 / 5 | 2,682 / 7 | **3,083 / 7** | **+1,145 Life** |
| **Evasion / Block / Deflection** | 6,897 (43%) / 0% / 0% | 10,956 (54%) / 29% / 45% | **14,286 (60%) / 25% / 64%** | **+17% EV / +25% Blk / +64% Defl** |
| **Max Hit (Phys / Ele / Chaos)** | 1,943 / 6,939 / 6,468 | 2,689 / 9,604 / 10,742 | **3,090 / 11,036 / 14,030** | **+59% / +59% / +117%** |
| **Total EHP** | 7,578 | 22,587 | **31,370** | **+314%** |
| **Resists (F / C / L / Ch)** | 75 / 75 / 75 / 70% | 75 / 75 / 75 / 75% | **75 / 75 / 75 / 78%** | **+3% Max Chaos** |
| **PoB2 Warnings (All Loadouts & WS)** | 0 *(with hidden traps)* | 0 | **0** | **Clean 0** |
| **Budget Tier** | League Start | Early-Mid Trade | **Mid Trade (1 Dagger)** | — |

### Key Iteration Changes
- **V1 -> V2:** Removed `Concoct II` (Life Flask trap), `Heavy Swing` (broken empty-`baseFlags`), `Escalating Poison`, and `Stacking Toxins` (live `Lethal Venom` lockout anti-synergy); pivoted Weapon Set 1 to **1H `Honed Dagger` + `Desert Buckler`** (`Parry`, `29%` Block, `45%` Deflect, `+26%` single-hit Poison base); added `Viper's Bite`, `Duplicity`, `Despair`, `Withering Presence`, `Herald of Plague`, `Plague Bearer`, `Wind Dancer`, and `Bursting Plague` QoL; capped Chaos Resistance to 75%.
- **V2 -> V3 (Including CP2 Legal-Crafting & CP4 Audit-Invariant Remediation):** Re-crafted **all 73 rare gear and jewel items across `L25..L90`** using native PoB2 `Crafted: true` and legal `POBMCP.pools` `modId`s (`<= 3P / <= 3S` gear, `<= 2P / <= 2S` jewels, mid-rolled `0.5`, valid `itemLevel`, `Quality: 0..20`, legal Runes/Soul Cores), fixing the prior 4-Prefix Buckler (now legal 3P `%EV` + `%Block` + `+Life` / 3S `Deflection` + `+3% Max Chaos Res` + `Lightning Res`), 4-Suffix Helm (now legal 3P `%EV` + `+EV` + `+Life` / 3S `Crit` + `Deflection` + `Chaos Res`), 3-Prefix Emerald Jewel (now legal 2P `Poison Mag` + `Crit Ailment Mag` / 2S `Crit Bonus` + `Faster Damaging Ailments`), and all leveling slot counts; enforced legal non-corrupted 1-socket Artificer caps (`Sockets: S`) across all 10 1H Daggers (`#46, #61, #63, #64, #80, #82, #83, #99, #101, #102`), live-testing `Citaqualotl's Soul Core of Foulness` (`45,643.2 / 59,284.9`) ahead of `Soul Core of Tacati` (`44,779.4 / 58,164.0`) and `Greater Iron Rune` (`42,868.1 / 55,496.5`) for L75–L90 WS1 (`#61, #80, #99`) and pairing `Citaqualotl's Soul Core of Foulness` + global `Soul Core of Tacati` on L90 WS2 (`#101/#102`, `52,721.6` Cursed Pinnacle). In CP4 audit-invariant remediation, replaced the 3 WS2-orphaned Shield/Parry leaf passives (`18831` Block, `49545` Parry Damage, `64851` Flashy Parrying) on `L75/L80/L90` with universal Evasion/Deflection nodes (`50437, 37695, 29843` on `L75/L80`; `53272, 14539, 38728` on `L90`) — clearing all WS2 `orphaned_mechanic` diagnostics while lifting L90 WS1 Evasion (`13,571 -> 14,286`), Deflection (`56% / 10,450 -> 64% / 13,286`), and Total EHP (`30,992 -> 31,370`) with Buckler `Parry` + `25%` Block + `Duplicity` intact — and serialized legal non-conflicting supports onto weapon-granted `Dagger Stab` (`Rapid Attacks I/II` + `Maim`) and `Parry` (`Shattering Parry` + `Maim`/`Mobility`) via PoB2's native `removed="true"` granted-skill cache so every loadout (`L1..L90`) and populated weapon set (`WS1`, `WS2`) achieves `0` warnings and `0` `auditInvariants` (`strict_audit=True`) inside PoB2's 9-skill-group cap. Measured and published honest **Uncursed Pinnacle (`45,643.2`)** and **Cursed Pinnacle (Despair; Withered unconfigured = 0) (`59,284.9`)** parity alongside Standard Boss (`45,898.7 / 59,540.4`) and recalibrated cold grades against anti-inflation standards.

### Cold 6-Axis Grading (`0.0–10.0`, `5.0 = Playable Average`, `7.0 = Strong Endgame`, `8.5+ = Meta-Defining`)

| Axis | V1 | V2 | V3 | V3 Cold Rationale |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.5 | 7.2 | **7.7** | True Level 1 `Viper Strike` + `Ethereal Knives` + Buckler start with zero skill-swap friction, clean L45 `Lethal Venom` + `Into the Shadows` spike, capped resists from Act 2 onward, and 0 warnings L1->L90; slight melee-poison ramp delay on mobile bosses. |
| `map_clear_qol` | 5.8 | 7.6 | **7.1** | Melee strike clear pacing relies on `Herald of Plague` proliferation, `Plague Bearer` AoE Nova, and `Bursting Plague` death-explosion chains (`+43.6%` total MS + `Duplicity` Parry->Stealth); solid pack pops, but grounded at `7.1` behind instant screen-clear and ranged archetypes, especially on sparse maps. |
| `sustained_boss_dps` | 3.8 | 7.3 | **7.4** | `45,643.2` verified uncursed Pinnacle Hit+Single-Stack Poison DPS (`59,284.9` Cursed Pinnacle (Despair; Withered unconfigured = 0); `45,898.7 / 59,540.4` Standard Boss) on legal 1-socket daggers with `180%` passive Mana sustain, plus live-game Withered and `Lethal Venom` / `Viper's Bite` Necrotic Poison stacking; melee DoT ramp and crit-hit dependence ground it honestly at `7.4`. |
| `survivability_recovery` | 3.5 | 6.8 | **6.6** | `3,083` Life, `60%` Evade, `64%` Deflect Chance (`13,286` Deflection Rating, base `40%` Deflect Effect), `25%` Block + Active `Parry`, `78%` Chaos Res, `31,370` EHP, `30.8/s` Life Regen; grounded coldly at `6.6` because raw `3,090` unblocked/undeflected Phys Max Hit leaves real one-shot exposure against unlucky Pinnacle slams. |
| `budget_progression` | 5.5 | 7.3 | **7.3** | Single-dagger main hand halves weapon crafting cost vs dual-dagger setups and needs zero chase uniques; still demands ilvl 82 6-affix rares (`Desert Buckler`, `Corsair Coat`, `Honed Dagger`) plus 1-socket `Citaqualotl's Soul Core of Foulness` and `Soul Core of Tacati` armour/buckler sockets. |
| `pob2_accuracy` | 3.8 | 6.8 | **5.7** | `0` warnings and `0` `auditInvariants` (`strict_audit=True`) across all 7 loadouts & WS1/WS2, 100% legal `Crafted: true` gear and 1-socket 1H daggers with `0` `mod.extra` and `0` broken/trap supports, `combat_report` verified (`45,643.2` Uncursed Pinnacle, `sustainKnown=True`, `1.0` Mana sustain); docked coldly to `5.7` for 8 PoB2 v0.26.0 engine gaps (`empty_base_flags`, native `showAverage` flag, unparsed `Lethal Venom` lockout/Necrotic ramp, unparsed `Into the Shadows`/`Dark Fortune`/`Reaper's Touch`/`Reduced Enemy Detection Range`, unmapped `Bursting Plague`, and Deflection omission). |
| **`overall` (mean)** | **4.65** | **7.17** | **6.97** | Strong, 100% legal-crafted Buckler Parry Poison Assassin with honest uncursed / Cursed (Despair; Withered unconfigured = 0) Pinnacle parity and strict cold grading for raw-Phys Max Hit and PoB2 v0.26.0 modeling gaps. |

## 5. Full 7-Loadout Progression Table (`characterLevelAutoMode="true"`)

All metrics verified directly from reloaded `docs/gauntlet/builds/shadow/assassin/viper_strike_poison_assassin.xml` (`validate_gauntlet_xml(..., strict_audit=True) == []`, `0` warnings and `0` `auditInvariants` across all 7 loadouts and both weapon sets):

| Loadout | Pts (Asc) | Auto Lvl | Pen | Primary Skill | Hit + Single-Poison DPS | Crit / Mult | Life / ES | EV (Evade%) / Block / Deflect | Resists (F/C/L/Ch) | Max Hits (Phys / Ele / Chaos) | Spirit (Res/Tot) | Warnings (WS1 / WS2) |
|---|---:|---:|---:|---|---:|---|---|---|---:|---|---|---|
| `L1 Act 1` | 0 (0) | L1 | 0 | `Viper Strike` | 8.6 + 4.7 (**13.3**) | 15.0% / 2.00x | 65 / 0 | 91 (39%) / 20% / 0% | 10 / 10 / 10 / 0% | 65 / 72 / 65 | 0 / 100 | 0 / — |
| `L25 Act 2` | 28 (0) | L25 | -10 | `Viper Strike` | 87.4 + 188.1 (**275.5**) | 17.1% / 2.00x | 853 / 23 | 632 (44%) / 20% / 0% | 75 / 75 / 75 / 0% | 876 / 3,504 / 865 | 30 / 100 | 0 / — |
| `L45 Act 4` | 56 (4) | L45 | -30 | `Viper Strike` | 227.9 + 994.4 (**1,222.3**) | 25.2% / 2.00x | 1,628 / 5 | 2,523 (54%) / 28% / 0% | 75 / 75 / 75 / 38% | 1,633 / 6,532 / 2,630 | 70 / 153 | 0 / — |
| `L65 Act 6` | 88 (6) | L65 | -50 | `Viper Strike` | 1,640.2 + 10,582.8 (**12,222.9**) | 22.5% / 2.90x | 2,558 / 7 | 5,816 (54%) / 29% / 0% | 75 / 75 / 75 / 75% | 2,565 / 10,260 / 10,246 | 150 / 217 | 0 / — |
| `L75 Early Maps` | 98 (8) | L75 | -60 | `Viper Strike` | 4,440.2 + 21,079.0 (**25,519.2**) | 29.9% / 3.54x | 2,676 / 7 | 7,335 (50%) / 25% / 26% | 75 / 75 / 75 / 75% | 2,683 / 10,732 / 10,718 | 140 / 214 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | L80 | -60 | `Viper Strike` | 5,176.4 + 24,522.8 (**29,699.2**) | 29.9% / 3.54x | 2,784 / 7 | 9,791 (53%) / 25% / 30% | 75 / 75 / 75 / 75% | 2,791 / 11,164 / 11,150 | 140 / 217 | 0 / 0 |
| `L90 Endgame` | 113 (8) | L90 | -60 | `Viper Strike` | **Uncursed Pin: 45,643.2** *(9,761.4 + 35,881.8)* / **Cursed Pin (Despair; Withered unconfigured = 0): 59,284.9** *(11,203.3 + 48,081.7)* | **39.3% / 3.60x** | **3,083 / 7** | **14,286 (60%) / 25% / 64%** | **75 / 75 / 75 / 78%** | **3,090 / 11,036 / 14,030** | **160 / 162** | **0 / 0** |

## 6. Ledger Entry JSON

```json
{
  "slug": "viper_strike_poison_assassin",
  "name": "Viper Strike Buckler Parry Poison Assassin",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/shadow/assassin/viper_strike_poison_assassin.xml",
  "reportPath": "docs/gauntlet/builds/shadow/assassin/viper_strike_poison_assassin_report.md",
  "primarySkill": "Viper Strike",
  "weaponSetup": "1H Dagger + Buckler (WS1 Parry/Block) / Dual Daggers (WS2 Swap)",
  "researchLinks": [
    "https://poe.ninja/poe2/builds/assassin",
    "https://mobalytics.gg/poe-2/builds/shadow/assassin",
    "https://www.youtube.com/watch?v=Ds74bechHKM",
    "https://mobalytics.gg/poe-2/profile/asmodeus/builds/my-build12",
    "https://maxroll.gg/poe-2/build-guides/the-dagger-shadow-leveling-guide",
    "https://poe2db.tw/us/Assassin",
    "https://poe2db.tw/us/Viper_Strike",
    "https://poe2db.tw/us/Viper_S_Bite"
  ],
  "engineGaps": [
    "empty_base_flags: Viper Strike",
    "unmapped_skill_stat: Bursting Plague",
    "unparsed_passive: Into the Shadows",
    "unparsed_passive: Reaper's Touch",
    "unparsed_passive: Lethal Venom",
    "unparsed_passive: Reduced Enemy Detection Range",
    "unparsed_passive: Dark Fortune",
    "defence_or_companion_caveat: Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.5,
        "map_clear_qol": 5.8,
        "sustained_boss_dps": 3.8,
        "survivability_recovery": 3.5,
        "budget_progression": 5.5,
        "pob2_accuracy": 3.8,
        "overall": 4.65
      },
      "sustainedDps": 13496.4,
      "burstDps": 13496.4,
      "life": 1938,
      "es": 5,
      "maxHits": {
        "phys": 1943,
        "fire": 6939,
        "cold": 6939,
        "lightning": 6939,
        "chaos": 6468
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 70
      },
      "budget": "League Start"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.2,
        "map_clear_qol": 7.6,
        "sustained_boss_dps": 7.3,
        "survivability_recovery": 6.8,
        "budget_progression": 7.3,
        "pob2_accuracy": 6.8,
        "overall": 7.17
      },
      "sustainedDps": 33071.8,
      "burstDps": 33071.8,
      "life": 2682,
      "es": 7,
      "maxHits": {
        "phys": 2689,
        "fire": 9604,
        "cold": 9604,
        "lightning": 9604,
        "chaos": 10742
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
        "leveling_curve": 7.7,
        "map_clear_qol": 7.1,
        "sustained_boss_dps": 7.4,
        "survivability_recovery": 6.6,
        "budget_progression": 7.3,
        "pob2_accuracy": 5.7,
        "overall": 6.97
      },
      "sustainedDps": 45643.2,
      "burstDps": 59284.9,
      "life": 3083,
      "es": 7,
      "maxHits": {
        "phys": 3090,
        "fire": 11036,
        "cold": 11036,
        "lightning": 11036,
        "chaos": 14030
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 78
      },
      "budget": "Mid Trade (1 Dagger)"
    }
  }
}
```
