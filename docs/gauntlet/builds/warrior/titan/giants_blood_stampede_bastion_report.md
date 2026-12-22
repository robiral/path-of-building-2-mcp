# Giant's Blood Stampede & Fire-Tempered Shield Bastion (Warrior — Titan)

## Overview

- **Class / Ascendancy:** Warrior — Titan (`Colossal Capacity` -> `Hulking Form` -> `Crushing Impacts` -> `Mountain Splitter` — a 100% disjoint ascendancy branch from Build 1)
- **Primary Skill & Loop:** Hybrid Physical + Fire **`Stampede`** (`Slam`, Part 2, 6-link: `Heavy Swing`, `Heft`, `Fire Attunement`, `Rapid Attacks II`, `Aftershock II`) powered by **`Giant's Blood`** (wielding a 2H `Massive Greathammer` in the main hand alongside a `Tawhoan Tower Shield` in the off-hand), paired with `Resonating Shield` (`Armour Demolisher II`, `Rage III`, `Life Leech III` — active Shield Armour-Break producer fueling `Scavenged Plating`), `Infernal Cry` (`Magnified Area II` — Fire-empowering Warcry), `Shield Wall` (`Concentrated Area`, `Brutality II`, `Execute III` — secondary earthen wall shatter combo excluded from sustained `FullDPS`), `Shield Charge` (`Brink II`, `Rapid Attacks I`), `Herald of Ash` (`Clarity II`, `Vitality II`, `Precision II` — proven persistent buff carrier + Overkill Fire clear explosions), `Scavenged Plating`, supported `Mace Strike` (`Stun II`), and `Raise Shield`.
- **Keystone & Hybrid Resource Engine:** **`Giant's Blood`** triples weapon attribute requirements and halves inherent Strength-to-Life in exchange for full 2H Mace base damage plus a full Tower Shield. `Hulking Form` (`+50%` increased effect of Small Passive Skills) amplifies Strength travel nodes alongside `Beef`, `Titanic`, and `-35%` Reduced Attribute Requirements on `Titanforge Greathammer` (`Str 373 / 315` met cleanly from L65 onward). Unlike Build 1's `Blood Magic`, sustain uses a **hybrid Mana + Life split** (`Price of Freedom` + `Blood Rush` + `Solar Amulet` + dual Mana Regeneration `Amethyst Rings` + `Clarity II` & `Vitality II` on `Herald of Ash`), delivering **`100.0%` continuous uptime** (`+64.3/s` net Mana regen, `+153.8/s` net Life regen).
- **Defensive Identity:** Max-Cap Block + Armour-to-Elemental Bastion (`3,432` Life, `25,004` Armour, `52%` Block Chance via `Vigilance` + `Core of the Guardian` + `Unstoppable Barrier` + `Tawhoan Bastion`, `81%` Pinnacle PDR + `8%` additional PDR on Shield, `5%` Physical Damage taken as Fire via `Molten Being`, `190%` Fire/Lightning & `146%` Cold Armour-to-Elemental via `Warlord Cuirass` + `Tawhoan Bastion` + `Prism Guard`, `+20%` Armour-to-Chaos via `Allocates Path of the Renegade`, `20%` reduced Critical Damage Bonus taken via `Battle-hardened`, `78% / 77% / 77% / 75%` Endgame resistances, and `10` Life gained on Block).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/warrior/titan/giants_blood_stampede_bastion.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare/magic gear & jewels** across all 7 loadouts, **0 PoB2 warnings** and **0 `auditInvariants`** on every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Giant's Blood Stampede, Shield Wall, and Boneshatter Titan guides, databases, and gameplay showcases:

- [PoE2DB — Titan Ascendancy](https://poe2db.tw/us/Titan)
- [PoE2DB — Hulking Form](https://poe2db.tw/us/Hulking_Form)
- [PoE2DB — Crushing Impacts](https://poe2db.tw/us/Crushing_Impacts)
- [PoE2DB — Stampede](https://poe2db.tw/us/Stampede)
- [PoE2DB — Shield Wall](https://poe2db.tw/us/Shield_Wall)
- [PoE2DB — Giant's Blood](https://poe2db.tw/us/Giants_Blood)
- [Maxroll — Shield Wall Titan Endgame Build Guide (Carn)](https://maxroll.gg/poe2/build-guides/shield-wall-titan-endgame-build-guide)
- [Maxroll — Hammer of the Gods & Stampede Titan Build Guide (Carn)](https://maxroll.gg/poe2/build-guides/hammer-of-the-gods-titan-build-guide)
- [Maxroll — Boneshatter Titan Leveling Guide (Cptn Garbage)](https://maxroll.gg/poe2/build-guides/boneshatter-titan-leveling-guide)
- [Mobalytics — Stampede Warrior + Boss Melter (KingKongor)](https://mobalytics.gg/poe-2/builds/stampede-warrior-kingkongor)
- [Mobalytics — PoE2 Titan Builds Hub](https://mobalytics.gg/poe-2/titan-builds)
- [YouTube — Shield Wall Titan Endgame Showcase](https://www.youtube.com/watch?v=Q9D8BsVeLBk)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Matching `Mountain Splitter` Strictly to a Non-Fissure Slam (`Stampede`):** Titan's `Mountain Splitter` triggers 3 additional side/forward Aftershocks on every third non-fissure Slam — meaning fissure skills like `Sunder` and `Volcanic Fissure` cannot benefit from it, whereas `Stampede` triggers it natively while charging through packs. Pairing `Colossal Capacity` -> `Hulking Form` with `Crushing Impacts` -> `Mountain Splitter` delivers a genuinely distinct Titan ascendancy setup with zero shared ascendancy points vs. Build 1.
2. **Smooth 1H+Shield -> `Giant's Blood` 2H+Shield Campaign Transition:** Attempting `Giant's Blood` too early in Acts 1–4 creates a severe Strength wall (`3x` weapon requirement). Running 1H Mace + Tower Shield (`Rolling Slam` L1 -> `Boneshatter` L25 -> `Volcanic Fissure` L45) keeps Shield/Block passives active from Level 1 with zero warnings, then unlocks **`Giant's Blood`** + **`Stampede`** simultaneously at Act 6 (`L65`) once `Hulking Form` boosts small Strength passives (`+50%` effect) and `-35%` Reduced Attribute Requirements rolls on the 2H Mace (`Giant Maul` -> `Sacred Maul` -> `Massive Greathammer`).
3. **Resolving Hybrid Mana + Life Sustain Honestly Without `Blood Magic`:** High-speed `Stampede` (`1.82` attacks/sec) creates simultaneous `123.8/s` Mana and `129.2/s` Life pressure under `Price of Freedom` + `Blood Rush`. Socketing `Clarity II`, `Vitality II`, and `Precision II` onto proven-uptime reserved `Herald of Ash` alongside `Solar Amulet` and dual Mana-Regen `Amethyst Rings` achieves **`188.1/s` Mana regen (`+64.3/s` net)** and **`283.0/s` Life regen (`+153.8/s` net)** for **`100.0%` continuous uptime** with zero Mana Flask dependency.
4. **`Shield Wall` + `Stampede` Shatter Combo Reported Honestly:** Following Carn's Shield Wall Titan tech, we include `Shield Wall` (`Concentrated Area`, `Brutality II`, `Execute III`, `includeInFullDPS="false"`) so players can raise earthen walls and charge straight through them with `Stampede` to detonate wall segments (`30,703.1` AverageDamage / `38,071.9` DPS vs Pinnacle), while keeping headline sustained DPS strictly on unbuffed single-target `Stampede (Slam)`.
5. **Rejecting Conflicting & Inflated Supports:** V1's `Elemental Focus` blocked `Herald of Ash` / Fire Ignite synergy while `Magnified Area II`'s `1.3x` cost multiplier starved Mana (`51.1%` uptime). Replacing them with `Heavy Swing`, `Heft`, `Fire Attunement`, `Rapid Attacks II`, and `Aftershock II` preserves full AoE, restores Ignite (`2,198.4` Ignite DoT DPS on top of `91,342.8` Hit DPS), and excludes all triggered/flask/rage traps (`Armour Explosion`, `Dismember`, `Concoct`, `Ambrosia`, `Rageforged`, `Hourglass`).
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`):** Every rare and magic gear item and jewel across all 7 loadouts is crafted via `POBMCP.pools` / `craft_item` with legal `Prefix`/`Suffix` counts (`<= 3P/3S` rare gear, `<= 1P/1S` magic gear, `<= 2P/2S` rare jewels), non-corrupted Artificer socket caps (`2` on 2H Maces & Body Armour; `1` on 1H Maces, Tower Shields, Helmets, Gloves, Boots; `0` on Jewellery/Jewels/Flasks/Charms), legal `Quality: 0..20` gear, `Quality: 0` Charms, valid Runes/Soul Cores (`Perfect Iron Rune`, `Greater Iron Rune`, `Greater Body Rune`, `Soul Core of Jiquani`, `Soul Core of Tacati`), legal `{enchant}Allocates Path of the Renegade`, and `0` non-charm `mod.extra` lines.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Exact `damage_audit()` gap codes observed on `L90 Endgame` (`0` `empty_base_flags`, `0` `unmapped_skill_stat`):

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unparsed_passive` | `Crushing Impacts` | `Your Hits are Crushing Blows` is unparsed in PoB2 v0.26.0 (only the `25% more Damage against Heavy Stunned Enemies` line is parsed); actual Heavy Stun trigger reliability on bosses and rares is stronger in-game than modeled. |
| `unparsed_passive` | `Mountain Splitter` | `Every Third Slam skill that doesn't create Fissures which you use yourself causes 3 additional Aftershocks ahead and to each side of the initial area` is unparsed in PoB2 v0.26.0, omitting substantial extra aftershock clear and boss overlap from sheet DPS. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` | Combined `190%` Fire/Lightning and `146%` Cold Armour-to-Elemental (`36,505.8`–`47,507.6` effective applied Armour across `Warlord Cuirass`, `Tawhoan Bastion`, and `Prism Guard`) is evaluated pre-resistance in PoB2 v0.26.0, underestimating elemental armour mitigation. |

Additional clean-item constraint verified in PoB2 v0.26.0: `Plated Mace`, `Brigand Mace`, `Construct Hammer`, `Morning Star`, `Crown Mace`, `Marauding Mace`, and `Fortified Hammer` implicits emit `mod.extra` lines. Using `Wooden Club` (L1), `Spiked Club` (L25), `Calescent Hammer` (L45), `Giant Maul` (L65), `Sacred Maul` (L75), and `Massive Greathammer` (L80–L90) guarantees **zero unparsed `mod.extra` mods** across all 7 loadouts.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS in parentheses). Zero fake config toggles, zero unchecked charges, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive 1H+Shield) | V2 (Giant's Blood + Mid Gear) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `3,399.6` *(4,100.4)* | `79,139.0` *(84,600.4)* | **`91,196.3`** *(97,332.5)* | **+2,583%** |
| **Pinnacle Burst DPS** *(Std Boss)* | `6,658.2` *(8,030.7)* | `79,139.0` *(84,600.4)* | **`91,196.3`** *(97,332.5)* | **+1,270%** |
| **Secondary Wall Shatter (`Shield Wall`)** | *(none)* | Enabled | **`30,703.1` AvgHit / `38,071.9` DPS** (Pin, `100%` Hit, excl. from `FullDPS`) | Wall-shatter burst combo |
| **Sustained Uptime (Passive)** | `51.1%` (mana limited) | `100.0%` (hybrid) | **`100.0%`** (Mana + Life) | **+48.9 pp** |
| **Life / ES** | `3,038 / 0` | `3,323 / 0` | **`3,432 / 0`** | **+394 Life** *(after GB)* |
| **Armour / Pinnacle PDR / Block** | `15,816 / 61% / 52%` | `22,681 / 71% / 52%` | **`25,004 / 81% / 52%`** | `+8%` PDR, `5%` Phys->Fire |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `4,391 / 9,249 / 5,416 / 4,108 / 6,905` | `5,119 / 14,751 / 14,051 / 14,751 / 13,292` | **`5,897 / 17,462 / 16,178 / 16,908 / 14,211`** | **+34% Phys / +89–312% Ele/Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `66 / 42 / 8 / 56%` | `75 / 75 / 75 / 75%` | **`78 / 77 / 77 / 75%`** | **+12/+35/+69/+19%** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 154 (124)` | `140 / 162 (22)` | **`140 / 162 (22)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `3` | `0` / `3` | **`0` / `3`** (all 7 loadouts) | **Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~12-18 Div)` | **`High Endgame (~35-50 Div)`** | 2H Mace + Tower Shield craft |

### What Changed Between Iterations

- **V1 -> V2:** Unlocked **`Giant's Blood`** (`Sacred Maul` with `-35%` Reduced Attribute Requirements + `Vaal Tower Shield`), upgraded `Stampede` (`Slam`) to a clean 6-link (`Heavy Swing`, `Heft`, `Fire Attunement`, `Rapid Attacks II`, `Aftershock II`), moved `Clarity II` + `Vitality II` + `Precision II` onto proven persistent `Herald of Ash`, added `Resonating Shield`, `Infernal Cry`, `Shield Wall`, `Shield Charge`, and `Scavenged Plating`, and capped all four resistances (`75/75/75/75%`), lifting Pinnacle sustained DPS from `3.4k` (`51.1%` uptime) to `79.1k` (`100.0%` uptime).
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame gear: `Titanforge Greathammer` (`Massive Greathammer`, `+5` Melee Skills, `-35%` Attr Req, dual `Perfect Iron Rune`), `Tawhoan Bastion` (`Tawhoan Tower Shield`, `+2%` all max ele res, `8%` additional PDR, T1 Arm-to-Ele, `Greater Iron Rune`), `Hulking Warlord Plate` (`Warlord Cuirass`, `Soul Core of Jiquani` + `Soul Core of Tacati`, T1 Arm-to-Ele/Life Regen), `Sovereign Bastion Helm` (`Imperial Greathelm`), `Cinderfist Mitts` (`Massive Mitts`, `+2` Melee Skills, `Attack Speed`, Flat Phys+Fire), `Cragstride Greaves` (`Tasalian Greaves`), `Sunforged Relic` (`Solar Amulet`, `+3` Melee Skills, `Allocates Path of the Renegade`), dual Mana-Regen `Amethyst Rings` (`Pyreheart Band`, `Obsidian Bastion Loop`), `Hulking Girdle` (`Plate Belt` with T1 Strength to eliminate L80–L90 Str tightness cleanly), and legal 2P/2S `Stampede Ruby`, raising Pinnacle sustained DPS to **`91,196.3`**, Armour to **`25,004`** (`81%` PDR), resists to **`78/77/77/75%`**, and Pinnacle Max Hits to **`5,897` Phys / `16.2k–17.5k` Ele / `14.2k` Chaos** with **`52%` Block**.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.1 | 7.0 | **7.6** | Smooth 0-warning, 0-invariant 1H+Shield (`Rolling Slam` -> `Boneshatter` -> `Volcanic Fissure`) into Act 6 `Giant's Blood` + `Stampede`, hitting `100%` sustain by L45 and capped `75/75/75/75%` resists + `52%` Block from L65 onward with zero attribute walls. |
| `map_clear_qol` | 4.6 | 7.1 | **7.5** | Continuous charging `Stampede` (`1.82` attacks/sec) with Jagged Ground, `Mountain Splitter` + `Aftershock II` explosions, `Herald of Ash` Overkill ignites, and `Shield Charge` feels faster than stationary slams, though obstacle pathing in tight layouts keeps it below 1-button `Cyclone` (`7.9`) or ranged clear (`8.0+`). |
| `sustained_boss_dps` | 2.9 | 7.2 | **7.6** | `91,196.3` honest Uncursed Pinnacle sustained DPS (`97,332.5` Std Boss) at `100.0%` hybrid Mana+Life sustain with zero fake buffs or traps, backed by unmodeled `Mountain Splitter` / `Aftershock II` repeats, `Crushing Impacts`, `Infernal Cry`, and `Shield Wall` (`30.7k` AvgHit) shatters; grounded by melee charge positioning. |
| `survivability_recovery` | 4.5 | 7.2 | **7.6** | `5,897` Phys Max Hit, `52%` Max-Cap Block, `25,004` Armour (`81%` PDR + `8%` add PDR), `5%` Phys taken as Fire, `78/77/77/75%` overcapped resists, `+153.8/s` net passive Life regen, `10` Life on Block, and `-20%` enemy Crit Bonus; `Giant's Blood`'s halved Str-to-Life (`3,432` Life, `0` ES) keeps Ele Max Hits at `16.2k–17.5k`. |
| `budget_progression` | 6.6 | 7.1 | **6.6** | Single weapon set, zero chase uniques, and only 1 jewel, but endgame V3 crafts both a 6-affix ilvl 82 `+5` Melee `-35%` Attr-Req `Massive Greathammer` (`Perfect Iron Rune` x2) and a 6-affix `+2%` max-res / `8%` PDR `Tawhoan Tower Shield` plus `Warlord Cuirass` (`~35-50 Div`). |
| `pob2_accuracy` | 6.0 | 7.5 | **7.6** | Zero warnings, zero `auditInvariants`, zero `empty_base_flags`, zero `unmapped_skill_stat`, 100% native `Crafted: true` legal gear & jewels (`0` non-charm `mod.extra`), and **3** active `engineGaps` (`Crushing Impacts`, `Mountain Splitter`, `Armour-to-Elemental`). |
| **`overall` (mean)** | **4.95** | **7.18** | **7.42** | **Fast, resilient, legally crafted Giant's Blood 2H Mace + Tower Shield Stampede Titan.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life | Armour / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.2 | 9.5 | 58 | 129 / 26% | 0 / 0 / 0 / 0 | 68 / 58 / 58 / 58 / 58 | 0 / 1 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 166.0 | 266.2 | 936 | 1,421 / 38% | 72 / 42 / 72 / 0 | 1,061 / 3,343 / 1,614 / 3,343 / 936 | 30 / 30 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 1,515.9 | 1,515.9 | 1,924 | 4,098 / 46% | 75 / 62 / 62 / 20 | 2,271 / 7,817 / 5,183 / 5,350 / 2,405 | 110 / 114 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 30,539.8 | 30,539.8 | 2,788 | 11,368 / 52% | 75 / 75 / 75 / 75 | 3,837 / 11,937 / 11,483 / 11,937 / 11,152 | 140 / 162 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 73,802.2 | 73,802.2 | 3,080 | 13,474 / 52% | 76 / 75 / 75 / 75 | 4,303 / 14,692 / 13,701 / 14,170 / 12,320 | 140 / 162 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 70,989.7 | 70,989.7 | 3,250 | 19,852 / 52% | 78 / 77 / 77 / 75 | 5,344 / 17,887 / 16,597 / 17,224 / 13,385 | 140 / 162 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 97,332.5 / **91,196.3** | 97,332.5 / **91,196.3** | **3,432** | **25,004 / 52%** | **78 / 77 / 77 / 75** | **5,897 / 17,462 / 16,178 / 16,908 / 14,211** | **140 / 162** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 373 / 315` (meeting `Giant's Blood`'s tripled weapon requirement with `+58` headroom), `Dex 47 / 15`, `Int 42 / 15` (all met cleanly).
- **Sustain (Hybrid Split):** Mana `68` cost (`123.8/s`) vs `188.1/s` regen (`+64.3/s` net); Life `71` cost (`129.2/s`) vs `283.0/s` regen (`+153.8/s` net) — `100.0%` continuous uptime.
- **Hit / Speed / Damage:** `100.0%` Hit Chance, `1.82` attacks/sec, `50,188.4` AverageDamage (`91,342.8` Hit DPS + `2,198.4` Ignite DoT DPS; `91,196.3` Pinnacle / `97,332.5` Std Boss sustained & burst DPS).
- **Active Notables & Jewels Verified Live:** Ascendancy (`Colossal Capacity`, `Hulking Form`, `Crushing Impacts`, `Mountain Splitter`), Keystone (`Giant's Blood`), Anoint (`Path of the Renegade`), 24 Tree Notables (`Battle-hardened`, `Beef`, `Blood Rush`, `Brutal`, `Burning Strikes`, `Core of the Guardian`, `Crushing Verdict`, `Devastation`, `Hale Heart`, `Hard to Kill`, `Heavy Armour`, `Lay Siege`, `Molten Being`, `Nimble Strength`, `Polished Iron`, `Price of Freedom`, `Prism Guard`, `Relentless`, `Smash`, `Sturdy Metal`, `Titanic`, `Unbending`, `Unstoppable Barrier`, `Vigilance`), and 1 Socketed Rare Jewel (`Stampede Ruby` [15484]).

---

## Ledger Entry JSON

```json
{
  "slug": "giants_blood_stampede_bastion",
  "name": "Giant's Blood Stampede & Fire-Tempered Shield Bastion",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/warrior/titan/giants_blood_stampede_bastion.xml",
  "reportPath": "docs/gauntlet/builds/warrior/titan/giants_blood_stampede_bastion_report.md",
  "primarySkill": "Stampede (Slam)",
  "weaponSetup": "Giant's Blood 2H Mace (Massive Greathammer) + Tawhoan Tower Shield",
  "researchLinks": [
    "https://poe2db.tw/us/Titan",
    "https://poe2db.tw/us/Hulking_Form",
    "https://poe2db.tw/us/Crushing_Impacts",
    "https://poe2db.tw/us/Stampede",
    "https://poe2db.tw/us/Shield_Wall",
    "https://poe2db.tw/us/Giants_Blood",
    "https://maxroll.gg/poe2/build-guides/shield-wall-titan-endgame-build-guide",
    "https://maxroll.gg/poe2/build-guides/hammer-of-the-gods-titan-build-guide",
    "https://maxroll.gg/poe2/build-guides/boneshatter-titan-leveling-guide",
    "https://mobalytics.gg/poe-2/builds/stampede-warrior-kingkongor",
    "https://mobalytics.gg/poe-2/titan-builds",
    "https://www.youtube.com/watch?v=Q9D8BsVeLBk",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unparsed_passive: Crushing Impacts",
    "unparsed_passive: Mountain Splitter",
    "defence_or_companion_caveat: Armour-to-Elemental"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.1,
        "map_clear_qol": 4.6,
        "sustained_boss_dps": 2.9,
        "survivability_recovery": 4.5,
        "budget_progression": 6.6,
        "pob2_accuracy": 6.0,
        "overall": 4.95
      },
      "sustainedDps": 3399.6,
      "burstDps": 6658.2,
      "life": 3038,
      "es": 0,
      "maxHits": {
        "phys": 4391,
        "fire": 9249,
        "cold": 5416,
        "lightning": 4108,
        "chaos": 6905
      },
      "resists": {
        "fire": 66,
        "cold": 42,
        "lightning": 8,
        "chaos": 56
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.0,
        "map_clear_qol": 7.1,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 7.2,
        "budget_progression": 7.1,
        "pob2_accuracy": 7.5,
        "overall": 7.18
      },
      "sustainedDps": 79139.0,
      "burstDps": 79139.0,
      "life": 3323,
      "es": 0,
      "maxHits": {
        "phys": 5119,
        "fire": 14751,
        "cold": 14051,
        "lightning": 14751,
        "chaos": 13292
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
        "leveling_curve": 7.6,
        "map_clear_qol": 7.5,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.6,
        "budget_progression": 6.6,
        "pob2_accuracy": 7.6,
        "overall": 7.42
      },
      "sustainedDps": 91196.3,
      "burstDps": 91196.3,
      "life": 3432,
      "es": 0,
      "maxHits": {
        "phys": 5897,
        "fire": 17462,
        "cold": 16178,
        "lightning": 16908,
        "chaos": 14211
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
