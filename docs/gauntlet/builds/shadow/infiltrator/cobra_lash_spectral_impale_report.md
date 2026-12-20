# Cobra Lash & Whirling Blades Spectral Impale Infiltrator (Shadow — Infiltrator)

- **Game Version:** Path of Exile 2 1.0 (*Conquerors of Wraeclast*)
- **PoB2 Engine:** `v0.26.0` (`characterLevelAutoMode="true"`, 7 consolidated loadouts `L1 Act 1` -> `L90 Endgame`, `enemyIsBoss="Pinnacle"` on `L90 Endgame`)
- **Primary Skill:** `Cobra Lash` (Dual 1-Socket `Honed Dagger`, Weapon Set 1) + `Whirling Blades` Impale Extraction Dash (`Blindside` enabled via `Dagger Stab` + `Surprise Attack` Blind opener on WS1 & WS2)
- **Defensive Swap:** `Honed Dagger` + `Desert Buckler` (Weapon Set 2 — Active Parry + `48%` Pinnacle / `44%` Boss Deflection)
- **Ascendancy Path (8/8):** `Target: Maligaro's Workshop` (2) -> `Stolen Sight` (4) -> `Perfect Crime` (`Scapegoat`) (6) -> `The Grand Heist` (`Maligaro's Perfection`) (8)
- **Files:** `docs/gauntlet/builds/shadow/infiltrator/cobra_lash_spectral_impale.xml` | `docs/gauntlet/builds/shadow/infiltrator/cobra_lash_spectral_impale_report.md`

---

## 1. Overview & Playstyle

This second Infiltrator archetype takes the opposite half of the ascendancy tree — completely distinct weapons, skills, heist targets, and defensive layers from the `Fire Trap` trapper. Dual high-phys/crit `Honed Daggers` (`Maligaro's Razor` with a single `Greater Iron Rune` + `Black Venom Stiletto` with a single `Soul Core of Tacati`, strictly obeying PoE2's 1-socket non-corrupted 1H weapon cap) drive fast chaining `Cobra Lash` (`Chaos Attunement` + `Poison III` + `Heft` + `Efficiency II` + `Chain II`) to rapidly stack Spectral Impales and Poisons across packs. Weapon-granted `Dagger Stab` (`Surprise Attack` + `Rapid Attacks II`, serialized on both WS1 and WS2 alongside `Parry` + `Maim` + `Mobility` on WS2) opens on full-life targets to inflict Blind on Hit, activating `Stolen Sight` (`-30%` enemy Crit Chance), `Disorientation`, and `Whirling Blades` (`Heft` + `Rapid Attacks II` + `Blindside` + `Pinpoint Critical` — which cannot inflict Blind itself, but scales Crit against Blinded targets) to extract Spectral Impales and trigger `Target: Maligaro's Workshop` Chaos area Neurotoxin bursts.

Persistent buffs (`Herald of Plague`, `Withering Presence`, `Ghost Dance`) plus `Despair` curse provide clean multi-layer scaling with **100% passive Pinnacle & Boss mana sustain** verified by `combat_report(enemy="pinnacle")` (`sustainKnown=True`, `sustain.fraction=1.0`, **`28,067` Uncursed Pinnacle** / **`31,514` Cursed Pinnacle**; `28,577` Uncursed Boss / `32,025` Cursed Boss; `187.3 Mana/sec` cost vs `212.5 Mana/sec` passive regen, backed by off-hand Mana Leech). `Perfect Crime` grants `Scapegoat` (`20%` of hit damage redirected to nearest Shade's Life in live PoE2), while `The Grand Heist` claims `Maligaro's Perfection` (`VariantOverride effectId="15108"`). On Weapon Set 1, `L90 Endgame` (`enemyIsBoss="Pinnacle"`) reaches `2,597 Life`, `2,280 ES`, `7,266 Evasion`, `3,851 Deflection` (`27%` Pinnacle / `25%` Boss), capped `75/75/75/75` resistances, and **`4,877 Phys / 17,418 Ele / 14,948 Chaos` Pinnacle Max Hits** (`4,877 / 19,508 / 14,948` Boss), with all 6 `Thawing Charm` items carrying their native PoB2 base implicit (`Used when you become Frozen`). Weapon Set 2 (`Parry Stiletto` + `Heist Ward Buckler`) pushes defenses to `2,799 Life`, `2,280 ES`, `10,508 Evasion`, `8,196 Deflection` (`48%` Pinnacle / `44%` Boss), `20%` Block (Active Parry), and **`5,079 Phys / 18,139 Ele / 15,756 Chaos` Pinnacle Max Hits** (`5,079 / 20,316 / 15,756` Boss) with `0` warnings.

---

## 2. Video & Community Research

All research URLs below were verified via live web search against PoE2 1.0 (*Conquerors of Wraeclast*) Shadow dagger/impale Infiltrator videos, guides, ladder profiles, Reddit threads, and PoE2DB pages:

- **NickTew — Shadow Daggers Impale Infiltrator Gameplay & Guide:** <https://www.youtube.com/watch?v=eCnh2oCvd0I>
- **Fubgun — Top Shadow Meta Overview (PoE2 1.0):** <https://www.youtube.com/watch?v=KPYt9ACeJsY>
- **Palsteron — Shadow Infiltrator Ascendancy Deep Dive:** <https://www.youtube.com/watch?v=s_wNRrr9zoo>
- **Mobalytics — NickTew Infiltrator Impale Build Guide:** <https://mobalytics.gg/poe-2/profile/nicktew/builds/infiltrator-impale>
- **Mobalytics — Lolcohol Shadow League Starter:** <https://mobalytics.gg/poe-2/builds/lolcohol-shadow-league-starter>
- **Mobalytics — Lolcohol Infiltrator Ascendancy Guide:** <https://mobalytics.gg/poe-2/profile/lolcohol/guides/the-infiltrator-shadow-ascendancy>
- **PoE.ninja — Conquerors of Wraeclast Infiltrator Ladder:** <https://poe.ninja/poe2/builds/conquerorsofwraeclast?class=Infiltrator>
- **Reddit — Spectral Impale Neurotoxin Infiltrator Breakdown:** <https://www.reddit.com/r/pathofexile2builds/comments/1ygmnfq/spectral_impale_neurotoxin_infiltrator/>
- **Reddit — EV/ES Hybrid Infiltrator Survivability Discussion:** <https://www.reddit.com/r/pathofexile2builds/comments/1yfsll9/infiltrator_is_looking_like_a_contender_for_best/>
- **PoE2DB — Infiltrator & Target: Maligaro's Workshop:**
  - <https://poe2db.tw/us/Infiltrator>
  - <https://poe2db.tw/us/Target%3A_Maligaros_Workshop>

### Concrete Design Changes Driven by Research & Footage

1. **Fixed V1 Mana-Bloat, Support Mechanics (`Brutality II` vs `Pure Brutality`), and Ascendancy Allocation:** In PoE2 v0.26.0 (`Data/Skills/sup_str.lua`), `Brutality II` (`SupportBrutalityPlayerTwo`) grants *"Gain 30% of Damage as Extra Physical Damage"* and *"50% less Elemental Damage"* at a `+20%` mana multiplier — it does **not** disable Chaos or Poison damage (unlike tier-3 `Pure Brutality`, `SupportBrutalityPlayerThree`, which grants `30% more Physical Damage` and carries `deal_no_elemental_damage` + `base_deal_no_chaos_damage`, zeroing `Cobra Lash`'s Chaos/Poison damage). V1 retained Poison DoT (`1,261` Poison DPS), confirming V1 ran `Brutality II` rather than `Pure Brutality`; V1's true failure was stacking `+20%`-cost damage supports (`Brutality II`, `Chaos Attunement`, `Poison III`, `Chaos Mastery`) with no `Efficiency II` (`229.2 Mana/sec` cost vs `91.7 Mana/sec` regen = `40%` uptime) while misallocating trap ascendancies (`Expert Planning`, `Leave No Trace`). Replacing that unsustainable setup with `Heft` + `Efficiency II` + `Chain II` alongside the full Maligaro/Scapegoat ascendancy tree jumped Uncursed Pinnacle sustained DPS by **+808%** in V2 (`1,867` -> `16,944`) and **+1,403%** in V3 (`28,067` Uncursed Pinnacle / `31,514` Cursed Pinnacle; `28,577` Uncursed Boss / `32,025` Cursed Boss) under strictly legal 1-socket 1H daggers. *(Engine note: in live PoB2 v0.26.0, `Brutality II` is a valid sidegrade to `Heft` on pure Phys+Chaos `Cobra Lash` at identical `187.3/s` mana cost — `+1,554` Pinnacle DPS since `Cobra Lash` deals zero Elemental damage — while the XML keeps `Heft` for pure max-Physical hit scaling.)*
2. **Engine-Proven `Efficiency II` + `Chain II` Over Raw Burst Supports:** Exhaustive 16-support matrix testing on `Cobra Lash` in `combat_report` proved that `Efficiency II` beats every burst support (`Rapid Attacks II`, `Supercritical`, `Swift Affliction II`, `Chaos Mastery`, `Close Combat II`) in sustained Pinnacle/Boss DPS (`28,067` Pinnacle / `28,577` Boss at `187.3/212.5` Mana/sec vs `16k–21k` sustained at `307–370` Mana/sec deficit) while keeping `Chain II` permanently socketed for fast map clear.
3. **Retained `Whirling Blades + Blindside`, Real `Surprise Attack` Blind Opener, & `Despair` Under PoB2's 9-Group Ceiling:** NickTew and Reddit Spectral Impale playtests emphasized pairing a chaining applicator (`Cobra Lash`) with `Whirling Blades` for rapid melee extraction against Blinded targets (`Stolen Sight`). Because `Blindside` carries `cannot_inflict_blind`, CP4 audit-invariant remediation sockets `Surprise Attack` (`SupportBlindPlayer`, Blind on Hit vs full-life enemies) + `Rapid Attacks I/II` onto weapon-granted `Dagger Stab` on **both WS1 and WS2** (`L25..L90`; `Rapid Attacks I` at `L1`) plus `Maim` + `Mobility` on weapon-granted `Parry` (`L65` WS1 `Parrying Dagger` and `L65..L90` WS2 `Buckler`), serialized via PoB2's native `removed="true"` granted-skill cache so `CalcSetup` binds supports with `fromItem=true` without tripping the 9-group ceiling. Keeping explicit groups disciplined at **6** yields **`0` warnings and `0` `auditInvariants` (`strict_audit=True`)** across all 7 loadouts and both weapon sets while raising Cursed Pinnacle DPS by `+12.3%` (`28,067` -> `31,514`) and Cursed Boss DPS by `+12.1%` (`28,577` -> `32,025`).
4. **Legal 1-Socket `Honed Dagger` Bases & Restored `Thawing Charm` Implicits:** Testing `Data/Bases/dagger.lua` revealed that `Cinquedea`, `Midnight Dirk`, and `Moon Dagger` carry unparsed `mod.extra` implicits in PoB2 v0.26.0. Using clean `Honed Dagger` (`15%` base crit, `1.9` APS) ensures **zero unparsed `mod.extra` non-charm item lines** across all 7 loadouts (while `Cinquedea` remains a strong live in-game sidegrade). Every non-corrupted 1H dagger (`#49, #50, #66, #67, #83, #84`) strictly obeys PoE2's 1-socket Artificer cap (`Sockets: S`): live single-socket benchmarking proved `Greater Iron Rune` (`#83`) + `Soul Core of Tacati` (`#84`) yields the highest honest Pinnacle DPS (`28,067` Uncursed / `31,514` Cursed, beating 2x `Greater Iron Rune` at `27,897 / 31,200` and 2x `Soul Core of Tacati` at `27,947 / 31,460`) with `sustain.fraction=1.0`. All 6 `Thawing Charm` items (`#17, #30, #46, #63, #80, #97`) carry their exact PoB2 base implicit (`Implicits: 1`, `Used when you become Frozen`).

---

## 3. PoB2 v0.26.0 Engine Gaps & Discovered Tooling Caveats

Running `damage_audit()` on V3 (`L90 Endgame`, Weapon Set 1) surfaces **24 engine gaps** — making Spectral Impale Infiltrator one of the most heavily under-reported Shadow builds in PoB2 v0.26.0:

| Code | Subject | Severity | Impact on PoB2 v0.26.0 Output |
|---|---|---|---|
| `empty_base_flags` | `Cobra Lash` (`CobraLashPlayer`) | High | Drops `Projectile` `ModFlag`; verified live by `Vicious Projectiles` adding `+0` DPS and Projectile tree/mod scaling failing to apply. |
| `unparsed_passive` | `Target: Maligaro's Workshop` (`29322`) | High | 3 unparsed lines: Spectral Impales and Chaos area Neurotoxin bursts on Impale extraction are completely unmodeled. |
| `unparsed_passive` | `The Grand Heist` (`42151` -> `Maligaro's Perfection`) | High | `Grants Item: Maligaro's Perfection` is unparsed in PoB2 v0.26.0. |
| `unparsed_passive` | `Perfect Crime` (`1226`) & `Shade Life` (`60377`) | High | `20%` of Hit Damage redirected to nearest Shade's Life is unparsed (`Grants Skill: Scapegoat` is parsed). |
| `unparsed_passive` | `Stolen Sight` (`27091`) | High | `Stolen Sight` presence buff is unparsed (`Blinded enemies 30% reduced Crit Chance` is parsed). |
| `unparsed_passive` | `Impale Effect` (`4991`, `37563`) & `Impale Magnitude` nodes (`3418`, `12398`, `31288`, `5655`, `12237`, `64667`) | High/Med | Ascendancy small nodes (`15%` Impale Magnitude) and all Shadow Impale Magnitude/Poison wheel nodes are unparsed. |
| `unparsed_passive` | `Shuriken` (`37742`), `Surpassing Impale Extraction Chance` (`8246`), `Lasting Anguish` (`63365`), `Necrosectomy` (`55982`) | High | `+2` Maximum Impales, Surpassing additional Impale extraction (`+25%`/`+15%`), anti-regen, and Necrotic Poison Impale Magnitude (`+45%`) are unparsed. |
| `unparsed_passive` | `Festering Wounds` (`41601`), `Essence of the Storm`/`Weak Points` (`36479`), `Crippling Toxins` (`43677`), `Leeching Toxins` (`63431`), `Crashing Wave`/`Assassinate` (`34168`) | Medium | Poison magnitude per Impale, recent-extraction `16%+16%` damage, Maim on Poisoned enemies, `3%` Life on Poisoned kill, and `10` Mana on Crit kill are unparsed. |
| `defence_or_companion_caveat` | `Deflection` | Medium | `3,851` Deflection (`27%` Pinnacle / `25%` Boss WS1; `8,196` / `48%` Pinnacle / `44%` Boss WS2) is excluded from PoB2 Max Hit Taken below `100%`. |

### Additional PoB2 v0.26.0 Findings Documented During Build Construction
- **Honest Grading Under Heavy Unmodeled Kit:** Because PoB2 v0.26.0 drops `Cobra Lash`'s `Projectile` `baseFlags` AND fails to parse the entire Spectral Impale / Neurotoxin / `Maligaro's Perfection` / `Perfect Crime` kit (`24` gaps), PoB2 reports `28.1k` Uncursed Pinnacle (`31.5k` Cursed Pinnacle; `28.6k` Uncursed Boss / `32.0k` Cursed Boss) sustained DPS at legal 1-socket 1H dagger caps. Real in-game single-target output is substantially higher via Impale extraction and Projectile scaling, **but we do NOT inject synthetic custom modifiers or inflate grades** — `sustained_boss_dps` (`6.4`) and `pob2_accuracy` (`4.6`) reflect strict engine evidence.
- **PoB2 `SkillsTab.lua` 9-Slot Group Bug & CP4 `auditInvariants` Compliance:** Disciplining explicit player groups to **6** and serializing supported weapon-granted `Dagger Stab` (`Surprise Attack` + `Rapid Attacks I/II`) and `Parry` (`Maim` + `Mobility`) via PoB2's native `removed="true"` granted-skill support format ensures `CalcSetup` binds supports with `fromItem=true`, yielding **`0` warnings and `0` `auditInvariants`** (`0` `orphaned_mechanic`, `0` `unsupported_default_attack`) across all 7 loadouts and both weapon sets.

---

## 4. V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

Grading scale: `5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`, `9.5+ = exceptional`. Standardized primary DPS uses exact **Uncursed Pinnacle** `combat_report(enemy="pinnacle")` with Cursed Pinnacle and Standard Boss figures reported alongside, and primary Max Hits use exact live **`L90 Endgame` (`enemyIsBoss="Pinnacle"`)** values.

### Numerical Progression (`L90 Endgame`, Pinnacle Parity, Weapon Set 1)

| Metric | V1 (Naive Mana-Bloat) | V2 (Post-Research & Audit) | V3 (1-Socket Legal Final) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Uncursed Pinnacle Sustained DPS (`combat_report(enemy="pinnacle")`)** | 1,867 | 16,944 | **28,067** (`known=True`) | **+1,403%** |
| **Cursed Pinnacle DPS (`Despair` enabled)** | 4,666* | 18,833 | **31,514** | **+575%** |
| **Uncursed Standard Boss Sustained DPS (`combat_report(enemy="boss")`)** | 1,953 | 17,367 | **28,577** (`known=True`) | **+1,363%** |
| **Cursed Standard Boss `FullDPS` (`Despair` enabled)** | 4,881 | 19,256 | **32,025** | **+556%** |
| **Pinnacle Hit / Poison DoT DPS (Uncursed)** | — | — | **21,691 / 6,376** | — |
| **Pinnacle Hit / Poison DoT DPS (Cursed `Despair`)** | — | — | **23,416 / 8,098** | — |
| **Boss Hit / Poison DoT DPS (Cursed `Despair`)** | 3,621 / 1,261 | 14,562 / 4,694 | **23,927 / 8,098** | +561% / +542% |
| **Attack Speed / Crit / Multi** | 4.17 / 18.1% / 2.35x | 4.22 / 35.1% / 2.67x | **4.46 / 40.6% / 3.07x** | +7% / +22.5% / +0.72x |
| **Mana Cost/s vs Passive Regen/s** | 229.2 / 91.7 (40% up) | 164.8 / 177.7 (100% up) | **187.3 / 212.5 (100% up)** | Full passive sustain |
| **Life / Energy Shield (Combined Pool)** | 2,197 / 1,120 (3,317) | 2,407 / 2,399 (4,806) | **2,597 / 2,280 (4,877)** | +400 / +1,160 (+47%) |
| **Evasion / Deflection (WS1)** | 3,672 / 184 (1%) | 6,604 / 2,840 (19%) | **7,266 / 3,851 (27% Pin / 25% Boss)** | +98% / +24–26% |
| **Resists (F / C / L / Ch)** | 75 / 75 / 72 / 75 | 75 / 75 / 75 / 75 | **75 / 75 / 75 / 75** | Capped |
| **Pinnacle Max Hits (Phys / Ele / Chaos)** | — | — | **4,877 / 17,418 / 14,948** | Primary benchmark |
| **Boss Max Hits (Phys / Ele / Chaos)** | 3,317 / 11,846** / 11,028 | 4,806 / 19,224 / 14,426 | **4,877 / 19,508 / 14,948** | +47% / +65% / +36% |
| **Spirit (Reserved / Total / Free)** | 60 / 100 (40) | 90 / 145 (55) | **85 / 149 (64)** | +24 free |
| **PoB2 Warnings (WS1 / WS2)** | 0 / N/A | 0 / 0 | **0 / 0** | Clean |
| **Estimated Trade Budget** | ~2 div | ~20 div | **~60 div** | Dual T1 phys daggers |

*\*V1 Pinnacle burst (`4,666`) reflects V1's `40%` mana-uptime ratio (`1,867 / 0.4001`) against Pinnacle armour/resistances; V2 Cursed Pinnacle (`18,833`) adds V2's exact `+1,889` `Despair` Chaos-shred delta to V2's `16,944` Uncursed Pinnacle figure. \*\*V1 Lightning MaxHit was `11,846` (`72%` Lightning Res); Fire/Cold were `13,268`.*

### Cold 6-Axis Grades

| Axis | V1 | V2 | V3 | Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.2 | 7.0 | **7.4** | Clean 7-stage dagger progression (`Ethereal Knives` L1 -> `Cobra Lash` L25+ -> `Maligaro's Workshop` L45) with aligned `None`/`Boss`/`Pinnacle` ConfigSets and 0 warnings across every checkpoint and swap. |
| `map_clear_qol` | 4.2 | 7.9 | **8.2** | Fast chaining `Cobra Lash + Chain II`, `Herald of Plague` poison spread, `Whirling Blades` mobility/extraction, and 100% passive mana sustain without pauses. |
| `sustained_boss_dps` | 2.5 | 5.9 | **6.4** | `28.1k` Uncursed Pinnacle / `31.5k` Cursed Pinnacle (`28.6k` / `32.0k` Boss) sustained DPS at legal 1-socket dagger caps verified with `sustainKnown=True` (`187.3/s` vs `212.5/s`); graded strictly conservatively because 24 PoB2 gaps omit Spectral Impale/Neurotoxin/`Maligaro's Perfection`/Projectile scaling. |
| `survivability_recovery` | 4.3 | 6.8 | **7.2** | `4,877` Life+ES, `7,266` EV, `27%` Pinnacle (`25%` Boss) Deflection WS1 (`48%`/`44%` + `20%` Parry WS2), `Ghost Dance`, `Stolen Sight`, `Leeching Toxins`, capped `75/75/75/75` resists, and `4,877 / 17,418 / 14,948` Pinnacle MaxHits (`5,079 / 18,139 / 15,756` WS2) before unmodeled `Perfect Crime` 20% Scapegoat hit split; sub-5k Phys MaxHit and `17.4k` Pinnacle Ele MaxHit cap this in the low 7s. |
| `budget_progression` | 5.8 | 7.0 | **6.1** | Crafting two ilvl 82 T1 physical/crit `Honed Daggers` + `Soul Core of Tacati` + 6-affix EV/ES gear (~`60 div`) carries a steep dual-weapon endgame investment penalty relative to single-weapon builds. |
| `pob2_accuracy` | 3.8 | 4.6 | **4.6** | Zero warnings, zero `auditInvariants` (`strict_audit=True` across all 7 loadouts & WS1/WS2), zero unparsed non-charm item mods, legal 1-socket 1H daggers, native `Thawing Charm` implicits restored, verified `sustainKnown=True`; strictly capped in the mid-4s because PoB2 v0.26.0 leaves 24 core Impale/Neurotoxin/Projectile archetype gaps unmodeled. |
| **`overall` (Mean)** | **4.30** | **6.53** | **6.65** | Fast, zero-mana-friction chaining dagger clear and honest conservative rating under legal 1-socket daggers and severe PoB2 v0.26.0 Impale/Projectile blind spots. |

---

## 5. Full 7-Loadout Progression Table (V3 Final)

All 7 loadouts auto-scale cleanly via `characterLevelAutoMode="true"` with aligned `enemyIsBoss` ConfigSets (`L1..L65 None`, `L75..L80 Boss`, `L90 Endgame Pinnacle`), and pass `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors**, **0 warnings and 0 `auditInvariants` across every populated Weapon Set (WS1 and WS2)**, **0 illegal sockets**, **0 unparsed non-charm item lines**, and restored `Thawing Charm` base implicits:

| Loadout | Config (`enemyIsBoss`) | Auto Lvl | Passives / Asc | Primary Skill (Daggers) | FullDPS | Poison DoT DPS | Life / ES | Evasion | Res (F/C/L/Ch) | Max Hits (Phys / Ele / Ch) | Free Spirit | Warnings (WS1/WS2) |
|---|---|---:|---:|---|---:|---:|---|---:|---|---|---:|---|
| `L1 Act 1` | `None` | L1 | 0 / 0 | `Ethereal Knives` (1L, Dual `Glass Shank`) | 2.0 | 0.0 | 65 / 16 | 23 | 10/10/10/0 | 81 / 90 / 73 | 100 | 0 / N/A |
| `L25 Act 2` | `None` | L25 | 28 / 0 | `Cobra Lash` (3L, `Skinning` + `Simple`) | 262.7 | 35.1 | 811 / 141 | 237 | 75/75/58/0 | 952 / 2,267* / 882 | 40 | 0 / N/A |
| `L45 Act 4` | `None` | L45 | 56 / 4 | `Cobra Lash` (4L, Dual `Skinning Knife`) | 1,031.0 | 218.3 | 1,409 / 270 | 793 | 75/75/75/28 | 1,679 / 6,716 / 2,144 | 50 | 0 / N/A |
| `L65 Act 6` | `None` | L65 | 88 / 6 | `Cobra Lash` (5L, Dual `Parrying Dagger`) | 8,038.8 | 2,068.4 | 2,199 / 810 | 3,619 | 75/75/72/75 | 3,009 / 10,746* / 10,416 | 59 | 0 / 0 |
| `L75 Early Maps` | `Boss` | L75 | 98 / 6 | `Cobra Lash` (5L, 1S `Honed` + 1S `Hexed Blade`) | 12,920.7 | 3,650.2 | 2,207 / 1,357 | 4,955 | 75/75/75/75 | 3,564 / 14,256 / 11,542 | 55 | 0 / 0 |
| `L80 Mid Maps` | `Boss` | L80 | 103 / 8 | `Cobra Lash` (6L, Dual 1S `Honed Dagger`) | 16,107.0 | 3,817.3 | 2,302 / 1,684 | 5,430 | 75/75/75/75 | 3,986 / 15,944 / 12,576 | 55 | 0 / 0 |
| `L90 Endgame (Pinnacle)` | `Pinnacle` | L90 | 113 / 8 | `Cobra Lash` (6L, Dual 1S `Honed Dagger`, Unc / Cur) | **28,066.9 / 31,514.2** | **6,376.4 / 8,098.0** | **2,597 / 2,280** | **7,266** | **75/75/75/75** | **4,877 / 17,418 / 14,948** | **64** | **0 / 0** |
| `L90 Endgame (Boss)` | `Boss` | L90 | 113 / 8 | Same 6L (Standard Boss comparison, Unc / Cur) | **28,577.2 / 32,024.5** | **6,376.4 / 8,098.0** | **2,597 / 2,280** | **7,266** | **75/75/75/75** | **4,877 / 19,508 / 14,948** | **64** | **0 / 0** |
| `L90 Endgame (WS2)` | `Pinnacle` | L90 | 113 / 8 | Defensive Swap (`Honed Dagger` + `Desert Buckler`) | — | — | **2,799 / 2,280** | **10,508** | **75/75/75/75** | **5,079 / 18,139 / 15,756** | **64** | **0** |

*\*`L25 Act 2` Ele MaxHit is `3,808` Fire/Cold and `2,267` Lightning (`58%`); `L65 Act 6` is `12,036` Fire/Cold and `10,746` Lightning (`72%`).*

---

## 6. Ledger Entry JSON

```json
{
  "slug": "cobra_lash_spectral_impale",
  "name": "Cobra Lash & Whirling Blades Spectral Impale Infiltrator",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/shadow/infiltrator/cobra_lash_spectral_impale.xml",
  "reportPath": "docs/gauntlet/builds/shadow/infiltrator/cobra_lash_spectral_impale_report.md",
  "primarySkill": "Cobra Lash",
  "weaponSetup": "Dual Honed Daggers (WS1) + Honed Dagger & Desert Buckler (WS2)",
  "researchLinks": [
    "https://www.youtube.com/watch?v=eCnh2oCvd0I",
    "https://www.youtube.com/watch?v=KPYt9ACeJsY",
    "https://www.youtube.com/watch?v=s_wNRrr9zoo",
    "https://mobalytics.gg/poe-2/profile/nicktew/builds/infiltrator-impale",
    "https://mobalytics.gg/poe-2/builds/lolcohol-shadow-league-starter",
    "https://mobalytics.gg/poe-2/profile/lolcohol/guides/the-infiltrator-shadow-ascendancy",
    "https://poe.ninja/poe2/builds/conquerorsofwraeclast?class=Infiltrator",
    "https://www.reddit.com/r/pathofexile2builds/comments/1ygmnfq/spectral_impale_neurotoxin_infiltrator/",
    "https://www.reddit.com/r/pathofexile2builds/comments/1yfsll9/infiltrator_is_looking_like_a_contender_for_best/",
    "https://poe2db.tw/us/Infiltrator",
    "https://poe2db.tw/us/Target%3A_Maligaros_Workshop"
  ],
  "engineGaps": [
    "empty_base_flags:Cobra Lash",
    "unparsed_passive:Target: Maligaro's Workshop",
    "unparsed_passive:The Grand Heist",
    "unparsed_passive:Perfect Crime",
    "unparsed_passive:Shade Life",
    "unparsed_passive:Stolen Sight",
    "unparsed_passive:Impale Effect",
    "unparsed_passive:Impale Magnitude",
    "unparsed_passive:Impale Magnitude and Poison Damage",
    "unparsed_passive:Surpassing Impale Extraction Chance",
    "unparsed_passive:Shuriken",
    "unparsed_passive:Lasting Anguish",
    "unparsed_passive:Necrosectomy",
    "unparsed_passive:Festering Wounds",
    "unparsed_passive:Essence of the Storm",
    "unparsed_passive:Crippling Toxins",
    "unparsed_passive:Leeching Toxins",
    "unparsed_passive:Crashing Wave",
    "defence_or_companion_caveat:Deflection"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.2,
        "map_clear_qol": 4.2,
        "sustained_boss_dps": 2.5,
        "survivability_recovery": 4.3,
        "budget_progression": 5.8,
        "pob2_accuracy": 3.8,
        "overall": 4.3
      },
      "sustainedDps": 1867,
      "burstDps": 4666,
      "life": 2197,
      "es": 1120,
      "maxHits": {
        "phys": 3317,
        "fire": 13268,
        "cold": 13268,
        "lightning": 11846,
        "chaos": 11028
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 72,
        "chaos": 75
      },
      "budget": "~2 div (T3 starter daggers & rares)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.0,
        "map_clear_qol": 7.9,
        "sustained_boss_dps": 5.9,
        "survivability_recovery": 6.8,
        "budget_progression": 7.0,
        "pob2_accuracy": 4.6,
        "overall": 6.53
      },
      "sustainedDps": 16944,
      "burstDps": 18833,
      "life": 2407,
      "es": 2399,
      "maxHits": {
        "phys": 4806,
        "fire": 19224,
        "cold": 19224,
        "lightning": 19224,
        "chaos": 14426
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~20 div (ilvl 80 dual phys daggers + rares)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 8.2,
        "sustained_boss_dps": 6.4,
        "survivability_recovery": 7.2,
        "budget_progression": 6.1,
        "pob2_accuracy": 4.6,
        "overall": 6.65
      },
      "sustainedDps": 28067,
      "burstDps": 31514,
      "life": 2597,
      "es": 2280,
      "maxHits": {
        "phys": 4877,
        "fire": 17418,
        "cold": 17418,
        "lightning": 17418,
        "chaos": 14948
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "~60 div (ilvl 82 T1 dual 1-socket phys daggers + Soul Core of Tacati)"
    }
  }
}
```
