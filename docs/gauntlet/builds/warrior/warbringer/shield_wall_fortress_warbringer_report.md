# Shield Wall Fortress Warbringer (Warrior — Warbringer)

## Overview

- **Class / Ascendancy:** Warrior — Warbringer (`Renly's Training` -> `Turtle Charm` -> `Anvil's Weight` -> `Warcaller's Bellow`)
- **Primary Skill & Loop:** `Shield Wall` (1H Mace `Flanged Mace` + triple-Armour `Tawhoan Tower Shield` with `1,746` Shield Armour; Level 29 `Shield Wall` via `+4` 1H Mace / `+2` Gloves / `+3` Amulet) paired with zero-cooldown `Fortifying Cry` (`Raging Cry` + `Magnified Area II` + `Prolonged Duration II`) and `Seismic Cry` (`Magnified Area I` + `Second Wind II`) via `Warcaller's Bellow` to shatter walls and detonate corpses, `Shield Charge` (`Vanguard II` + `Impact Shockwave` + `Stun II`) for mobile wall-ramming and stun, `Magma Barrier` (retaliatory molten bursts on Block), `Scavenged Plating` (fed continuously by `Anvil's Weight` Armour Break), `Time of Need` + `Vitality II`, `Raise Shield`, and supported `Mace Strike` (`Life Leech II`).
- **Defensive Identity:** Fortress max-cap Block (`75%` Effective Block Chance with `Renly's Training` + `Turtle Charm`, allowing you to Block **all** incoming hit types including AoE boss slams), `3,828` Life, `11,855` Armour (`63%` PDR), `8%` additional Physical Damage Reduction (`Tawhoan Citadel`), `80% / 79% / 79% / 77%` overcapped Endgame resistances (`Tawhoan Citadel` `+2%` all max ele res + `2x Biostatic Ring` + `Prism Guard` + `Citadel Ruby`), stacked Armour-to-Elemental mitigation (`+98%` all-elemental from `Fortress Ornate Plate` + `Tawhoan Citadel`, plus `+40%` Fire via `Topotante's Soul Core of Dampening` and `+40%` Lightning via `Zalatl's Soul Core of Insulation`), and `421.3/s` passive Life Regeneration vs `265.8/s` `Blood Magic` Life Cost (**`+155.5/s` net**).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/warrior/warbringer/shield_wall_fortress_warbringer.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100 total items: 69 native PoB2 `Crafted: true` legal rare gear & jewels + 31 normal starter/flask/charm bases**, **0 PoB2 warnings** and **0 `auditInvariants`** on every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Warbringer Shield Wall & Warcry community guides, skill databases, and ladder benchmarks:

- [Maxroll — Shield Wall Warbringer Build Guide (cArn)](https://maxroll.gg/poe2/build-guides/shield-wall-warbringer-build-guide)
- [Maxroll — Corrupting Cry Warbringer Guide (Cptn Garbage)](https://maxroll.gg/poe2/build-guides/corrupting-cry-warbringer-guide)
- [PoE2DB — Warbringer Ascendancy](https://poe2db.tw/us/Warbringer)
- [PoE2DB — Shield Wall](https://poe2db.tw/us/Shield_Wall)
- [PoE2DB — Fortifying Cry](https://poe2db.tw/us/Fortifying_Cry)
- [PoE2DB — Seismic Cry](https://poe2db.tw/us/Seismic_Cry)
- [PoE2DB — Renly's Training](https://poe2db.tw/us/Renlys_Training)
- [PoE2DB — Turtle Charm](https://poe2db.tw/us/Turtle_Charm)
- [PoE2DB — Anvil's Weight](https://poe2db.tw/us/Anvils_Weight)
- [PoE2DB — Warcaller's Bellow](https://poe2db.tw/us/Warcallers_Bellow)
- [Mobalytics — PoE2 Warbringer Builds Index](https://mobalytics.gg/poe-2/builds/warbringer)
- [Mobalytics — Corrupting Cry Warbringer (Skadoosh)](https://mobalytics.gg/poe-2/builds/corrupting-cry-warbringer-skadoosh)
- [YouTube — RealmGaming TV (PoE2 Warrior & Warbringer Showcases)](https://www.youtube.com/@RealmGaming_TV)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Shield Armour Scaling + Zero-Cooldown Warcry Detonation (cArn 1.0 Loop):** Unlike standard Mace attacks that depend on weapon DPS, `Shield Wall` carries `SkillType.ShieldSkill` and `SkillType.NonWeaponAttack`, scaling base Physical Damage directly off **Shield Armour** (`5–7` flat Phys per `15` Shield Armour) and `+ to Level of all Melee Skills`. Crafting a triple-Armour `Tawhoan Tower Shield` (`1,746` Armour with `Perfect Iron Rune`, `+273` flat Armour, `151%` inc Armour) paired with `+4` Melee `Flanged Mace`, `+2` Melee `Massive Mitts`, and `+3` Melee `Solar Amulet` reaches **Level 29 `Shield Wall`** (`71,258.1` Average Damage per cast). `Warcaller's Bellow` removes Warcry cooldowns so `Fortifying Cry` and `Seismic Cry` can instantly shatter placed walls and explode nearby corpses on demand.
2. **All-Hit `75%` Block Cap via `Renly's Training` + `Turtle Charm`:** `Renly's Training` sets Shield base Block Chance to `40%`, and `Turtle Charm` enables blocking all hit types (including normally unblockable AoE boss slams) at a `25%` less Block Chance trade-off. Combining `Unstoppable Barrier`, `Vigilance`, `Lay Siege`, `Greatest Defence`, `Citadel Ruby` (`6%` Block + `29%` Defences from Equipped Shield), and `Warcaller Ruby` (`6%` Block) reaches PoE2's exact **`75%` Effective Block Cap** on `L75 Early Maps` onward — giving massive real survivability on top of `5,210` Phys / `16.6k–18.4k` Ele/Chaos Pinnacle Max Hits.
3. **Purging Three Support Traps (`Fortress I`, `Hit and Run`, `Close Combat II`):**
   - `Fortress I` (tested in V1) imposes a `-48.5%` single-segment penalty that devastated boss throughput (`1,707.7` burst / `312.3` sustained).
   - `Hit and Run` inflates PoB2 sheet speed by `+40%` unconditionally despite requiring `100` units of movement before each cast in live gameplay — rejected.
   - `Close Combat II` drops off at `combat_report`'s default `enemyDistance = 20` on wall placement — replaced with `Rapid Attacks II`, which is `100%` distance-independent and tightens the `Shield Wall` -> Warcry shatter cadence to `1.37` casts/sec.
   - All triggered-skill padding traps (`Armour Implosion`, `Armour Explosion`, `Dismember`, `Deadly Resolve`) and flask-drain/sacrifice traps (`Concoct`, `Ambrosia`, `Extraction`, `Rageforged`, `Hourglass`) were audited and excluded.
4. **Blood Magic (`51749`) Passive Sustain:** V1 suffered `18.3%` Mana uptime (`169.0/s` cost vs `30.9/s` regen), and V2 still sat at `94.0%` sustain before finishing `Ornate Plate` + Life Regen scaling. V3 combines `Blood Magic`, `Price of Freedom`, `Blood Rush`, `Hard to Kill`, `Ornate Plate` (`2%` Life Regen implicit), `Idol of Eeshta` (`15%` Cost Efficiency), `Time of Need` (`Vitality II`), and dual `9%` Life Regen Rate Ruby jewels for `421.3/s` passive Life Regeneration against `265.8/s` Life Cost (**`+155.5/s` net**, **`100.0%` sustain `frac = 1.000`**).
5. **Clean Weapon Base (`Flanged Mace`) & Active Armour Break Producer (`Anvil's Weight`):** PoB2 `v0.26.0` emits an unparsed `mod.extra` line on `Fortified Hammer`'s Jagged Ground implicit; choosing `Flanged Mace` guarantees zero `mod.extra` while still rolling T1 `+4` Melee Skills. Warbringer's `Anvil's Weight` breaks Armour on every Physical hit from L65 onward (with `Armour Breaker` bridging L25–L45), keeping `Scavenged Plating` 100% fed (`0` `orphaned_mechanic` across all 7 loadouts).
6. **100% Native PoB2 `Crafted: true` Item Legality:** All 69 rare gear items and Ruby jewels across all 7 loadouts are crafted via native `POBMCP.pools` / `craft_item` (`<= 3P/3S` rare gear, `<= 2P/2S` rare jewels, strict non-corrupted Artificer socket caps: `2` on Body Armour, `1` on 1H Mace, Tower Shield, Helmet, Gloves, Boots, `0` on Jewellery/Jewels/Flasks/Charms, valid `Quality: 0..20` gear, `Quality: 0` Charms, valid Runes/Soul Cores, valid Amulet `{enchant}Allocates Dangerous Blossom`, `0` non-charm `mod.extra`, and `req.level <= stage_level` at every stage).

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

`Shield Wall` ships with full `{attack, shieldAttack, melee, area}` base flags (`0` `empty_base_flags`), and three of four Warbringer ascendancy notables (`Renly's Training`, `Turtle Charm`, `Anvil's Weight`) parse with zero unparsed lines. Exact `damage_audit()` gap codes on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Shield Wall` | `Shield Wall`'s 20% quality stat (`shield_wall_damage_+%_final_when_slammed`, `+40%` more damage when shattered by a Slam/Warcry) is unmapped in PoB2 `v0.26.0`, so live slammed wall detonations hit materially harder than static sheet DPS. |
| `unparsed_passive` | `Warcaller's Bellow` | The line `Warcries do not expend their Cooldown when used` is unparsed in PoB2 `v0.26.0` (while its corpse-explosion `Explode` trigger is auto-granted); zero-cooldown `Fortifying Cry` / `Seismic Cry` detonation cadence is not reflected in static sheet DPS. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` | Combined Armour-to-Elemental layering (`+49%` Shield + `+49%` Body Armour = `+98%` all-elemental, plus `+40%` Fire via `Topotante's Soul Core of Dampening` and `+40%` Lightning via `Zalatl's Soul Core of Insulation`) is caveated in PoB2's elemental max-hit calculation. |

**Additional PoB2 `v0.26.0` Note:** PoB2's `96,794.2` uncursed Pinnacle sustained DPS reflects single-cast `Shield Wall` hit throughput (`71,258.1` Avg Damage at `1.37` casts/sec) without adding `Fortifying Cry` Guard/Empowered attack overlap, multi-segment wall detonation overlap, `Warcaller's Bellow` corpse explosions, or `Magma Barrier` on-block retaliation damage.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with Standard Boss `combat_report(enemy="boss")` reported parenthetically). Zero unchecked charges, zero fake Shock/Flasks, zero custom config modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `312.3` *(332.4)* | `66,435.6` *(66,648.1)* | **`96,794.2`** *(97,023.5)* | **+30,894%** |
| **Pinnacle Burst DPS** *(Std Boss)* | `1,707.7` | `70,668.8` | **`96,794.2`** *(97,023.5)* | **+5,568%** |
| **Sustained Uptime (Passive)** | `18.3%` (Mana starved) | `94.0%` (Blood Magic) | **`100.0%`** (Blood Magic) | **+81.7 pp** |
| **Life / ES** | `3,661 / 0` | `3,367 / 0` | **`3,828 / 0`** | **+167 Life** |
| **Armour / PDR / Block** | `12,847 / — / 66%` | `8,999 / — / 75%` | **`11,855 / 63% / 75%`** | **+9 pp Block (Cap)** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `4,668 / 13,075 / 10,103 / 13,075 / 6,537` | `4,105 / 13,189 / 12,960 / 12,960 / 13,468` | **`5,210 / 18,440 / 17,643 / 17,740 / 16,643`** | **+12% Phys / +35–75% Ele / +155% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 64 / 75 / 44%` | `75 / 75 / 75 / 75%` | **`80 / 79 / 79 / 77%`** | **+5 / +15 / +4 / +33%** |
| **Life Regen vs. Cost (Endgame)** | `69.0/s` *(Mana 30.9 vs 169/s)* | `311.5/s` vs `259.8/s` | **`421.3/s` vs `265.8/s` (`+155.5/s`)** | Full passive sustain |
| **PoB2 Warnings** | `0` | `0` | **`0`** (all 7 loadouts) | Clean |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~45-60 Div)`** | Smooth 3-tier ramp |

### What Changed Between Iterations

- **V1 -> V2:** Purged the `Fortress I` `-48.5%` single-segment trap and Mana-starved starter links (`18.3%` uptime). Switched to `Blood Magic` (`51749`) + `Resolute Technique` (`44017`), rebuilt the 6-link around `Brutality II`, `Concentrated Area`, `Heavy Swing`, `Heft`, and `Rapid Attacks II`, added `Fortifying Cry` + `Seismic Cry` + `Shield Charge` + `Time of Need` (`Vitality II`), capped `75%` Effective Block and `75/75/75/75%` resists (`Greater Storm Rune` on Boots), and upgraded to a triple-Armour `Vaal Tower Shield` — lifting Pinnacle sustained DPS from `312.3` to **`66,435.6`** (`94.0%` sustain).
- **V2 -> V3:** Upgraded shield to `Tawhoan Citadel` (`Tawhoan Tower Shield`, ilvl 82, **`1,746` Armour**, `Perfect Iron Rune`, `8%` add PDR, `+2%` all max ele res, `+49%` Armour-to-Ele), weapon to `Bastion Sceptre-Maul` (`Flanged Mace`, `+4` Melee Skills, `Perfect Iron Rune`), `Fortress Ornate Plate` (`Soul Core of Jiquani` + `Soul Core of Tacati`, `+49%` Armour-to-Ele), `Warcaller Greathelm` (`Imperial Greathelm`, `Idol of Eeshta` `15%` Cost Efficiency), `Rampart Gauntlets` (`+2` Melee, `Topotante's Soul Core of Dampening`), `Bulwark Greaves` (`35%` MS, `Zalatl's Soul Core of Insulation`), `Turtle Charm Pendant` (`+3` Melee, `{enchant}Allocates Dangerous Blossom`), dual `Biostatic Rings` (`+1%` all max res each), and two active ilvl 82 Ruby jewels (`Citadel Ruby` in socket `15484` + `Warcaller Ruby` in socket `11753`). Lifted Pinnacle sustained DPS to **`96,794.2`** (`100.0%` sustain with `+155.5/s` net Life Regen), `3,828` Life, `11,855` Armour (`63%` PDR), `75%` Block Cap, `80/79/79/77%` resists, and `5,210` Phys / `18,440` Fire Max Hits.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`, `9.5+ = exceptional`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 7.0 | **7.5** | Smooth L1->L90 transition (`Rolling Slam` -> `Shield Wall` at L25 -> `68%` Block at L45 -> capped `77–80%` resists & `Blood Magic` from L65 onward, `0` warnings and `0` invariants on all 7 loadouts); minor Act 2 Mana friction (`frac = 0.32`) before L45 `Blood Rush` caps it cleanly inside `7.0–7.7`. |
| `map_clear_qol` | 4.0 | 6.8 | **7.2** | `Shield Wall` + zero-cooldown `Fortifying Cry` / `Seismic Cry` detonation (with `Warcaller's Bellow` corpse pops) + `Shield Charge` + `Magma Barrier` delivers snappy mobile 2-button melee detonator clear, solidly inside the `7.0–7.5` melee/2-button detonator band. |
| `sustained_boss_dps` | 2.0 | 6.9 | **7.4** | **`96,794.2`** honest uncursed Pinnacle sustained DPS (`97,023.5` Std Boss) at `100.0%` Blood Magic sustain with zero fake buffs/distance traps and real unmodeled slammed-wall detonation upside, grounded cleanly in the middle of the `7.0–7.9` (`40k–200k`) band. |
| `survivability_recovery` | 5.2 | 7.1 | **7.9** | **`5,210` Phys / `18,440` Fire / `17,643` Cold / `17,740` Light / `16,643` Chaos** Pinnacle Max Hits, **`75%` all-hit `Turtle Charm` Block Cap**, `3,828` Life, `11,855` Armour (`63%` PDR + `8%` add PDR), `80/79/79/77%` overcapped resists, and `+155.5/s` net passive Life Regen — top of the `7.5–7.9` Fortress band (capped below `8.0` by `0` ES and Armour-to-Ele large-hit scaling). |
| `budget_progression` | 6.5 | 7.0 | **6.6** | Single-weapon-set progression with strong league-start Tower Shield scaling, but V3 endgame requires a triple-Armour + `+2%` max-res + `8%` PDR `Tawhoan Tower Shield` (`1,746` Armour), `+9` combined Melee Skills across Mace/Gloves/Amulet, dual `Biostatic Rings`, Soul Cores, and two 4-mod Ruby jewels (`~45–60 Div`), fitting `6.0–7.0`. |
| `pob2_accuracy` | 4.8 | 7.0 | **7.3** | Base `9.0` (0 warnings, 0 invariants, 0 `empty_base_flags`, 100% legal `Crafted: true` gear/jewels, 3/4 Warbringer ascendancy notables parsed cleanly) minus `~1.7` for 3 active `engineGaps` (`Shield Wall` quality slammed stat, `Warcaller's Bellow` zero-CD warcry line, `Armour-to-Elemental`) plus unmodeled wall-shatter & `Fortifying Cry` overlap. |
| **`overall` (mean)** | **4.58** | **6.97** | **7.32** | **Endgame-fortress `75%` all-hit Block + zero-cooldown Warcry Shield Wall Warbringer.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life | Arm / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 1.1 | 4.8 | 58 | 129 / 26% | 0 / 0 / 0 / 0 | 68 / 58 / 58 / 58 / 58 | 0 / 1 | 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 187.3 | 583.0 | 1,010 | 1,417 / 34% | 75 / 56 / 72 / 0 | 1,135 / 4,040 / 2,295 / 3,607 / 1,010 | 30 / 30 | 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 2,903.1 | 3,950.3 | 1,930 | 3,954 / 68% | 75 / 75 / 75 / 14 | 2,266 / 7,720 / 7,720 / 7,720 / 2,244 | 110 / 155 | 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 31,333.3 | 31,333.3 | 2,939 | 9,404 / 72% | 77 / 76 / 76 / 76 | 3,688 / 12,778 / 12,246 / 12,246 / 12,246 | 130 / 162 | 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 65,136.0 | 65,136.0 | 3,259 | 12,363 / 75% | 78 / 77 / 77 / 77 | 4,214 / 16,109 / 15,769 / 15,461 / 14,170 | 130 / 162 | 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 73,995.6 | 73,995.6 | 3,480 | 11,745 / 75% | 78 / 77 / 77 / 77 | 4,407 / 17,059 / 16,665 / 16,368 / 15,130 | 130 / 162 | 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 97,023.5 / **96,794.2** | 97,023.5 / **96,794.2** | **3,828** | **11,855 / 75%** | **80 / 79 / 79 / 77** | **5,210 / 18,440 / 17,643 / 17,740 / 16,643** | **130 / 163** | **0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 304 / 157`, `Dex 45 / 10`, `Int 50 / 48` (all met with margin).
- **Sustain (`Blood Magic`):** Life `194` cost (`265.8/s`) vs `421.3/s` passive Life Regeneration (`+155.5/s` net); Mana `0` cost (`frac = 1.000`, `sustainKnown = true`).
- **Hit / Speed / Shield / Mobility:** `100.0%` Hit Chance (`Resolute Technique`), `1.37` casts/sec (`71,258.1` Avg Damage, Level 29 `Shield Wall`), `1,746` Shield Armour (`Tawhoan Citadel`), `75%` Effective Block Chance (all-hit `Turtle Charm` cap), `+24.2%` Effective Movement Speed (`Tasalian Greaves` `35%` MS minus Armour/Shield penalty).
- **Key Passive Nodes & Active Jewels (Verified in Live L90 Tree):** Keystones `Blood Magic`, `Resolute Technique`; Ascendancy `Renly's Training`, `Turtle Charm`, `Anvil's Weight`, `Warcaller's Bellow`; Notables `Brutal`, `Relentless`, `Devastation`, `Smash`, `Hard to Kill`, `Price of Freedom`, `Blood Rush`, `Cruel Methods`, `Unstoppable Barrier`, `Vigilance`, `Lay Siege`, `Greatest Defence`, `Prism Guard`, `Battle Fever`, `Battle-hardened`, `Goring`, `Reverberating Impact`, `Sturdy Metal`, `Unbending`, plus Amulet anoint `Dangerous Blossom`; 2 active Jewel Sockets (`15484` `Citadel Ruby`: `6%` Block Chance, `29%` Defences from Equipped Shield, `9%` Life Regen Rate, `+1%` Max Fire Res; `11753` `Warcaller Ruby`: `6%` Block Chance, `11%` Melee Damage, `9%` Life Regen Rate, `17%` Warcry Speed).
- **Item Legality & Audit Invariants:** All 69 rare items & jewels pass strict native `Crafted: true` / `POBMCP.pools` validation (`0` errors, `0` non-charm `mod.extra`, `0` `auditInvariants`, `req.level <= stage_level` across all 7 loadouts).

---

## Ledger Entry JSON

```json
{
  "slug": "shield_wall_fortress_warbringer",
  "name": "Shield Wall Fortress Warbringer",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/warrior/warbringer/shield_wall_fortress_warbringer.xml",
  "reportPath": "docs/gauntlet/builds/warrior/warbringer/shield_wall_fortress_warbringer_report.md",
  "primarySkill": "Shield Wall",
  "weaponSetup": "1H Mace (Flanged Mace) + Tawhoan Tower Shield",
  "researchLinks": [
    "https://maxroll.gg/poe2/build-guides/shield-wall-warbringer-build-guide",
    "https://maxroll.gg/poe2/build-guides/corrupting-cry-warbringer-guide",
    "https://poe2db.tw/us/Warbringer",
    "https://poe2db.tw/us/Shield_Wall",
    "https://poe2db.tw/us/Fortifying_Cry",
    "https://poe2db.tw/us/Seismic_Cry",
    "https://poe2db.tw/us/Renlys_Training",
    "https://poe2db.tw/us/Turtle_Charm",
    "https://poe2db.tw/us/Anvils_Weight",
    "https://poe2db.tw/us/Warcallers_Bellow",
    "https://mobalytics.gg/poe-2/builds/warbringer",
    "https://mobalytics.gg/poe-2/builds/corrupting-cry-warbringer-skadoosh",
    "https://www.youtube.com/@RealmGaming_TV",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Shield Wall",
    "unparsed_passive: Warcaller's Bellow",
    "defence_or_companion_caveat: Armour-to-Elemental"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 4.0,
        "sustained_boss_dps": 2.0,
        "survivability_recovery": 5.2,
        "budget_progression": 6.5,
        "pob2_accuracy": 4.8,
        "overall": 4.58
      },
      "sustainedDps": 312.3,
      "burstDps": 1707.7,
      "life": 3661,
      "es": 0,
      "maxHits": {
        "phys": 4668,
        "fire": 13075,
        "cold": 10103,
        "lightning": 13075,
        "chaos": 6537
      },
      "resists": {
        "fire": 75,
        "cold": 64,
        "lightning": 75,
        "chaos": 44
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.0,
        "map_clear_qol": 6.8,
        "sustained_boss_dps": 6.9,
        "survivability_recovery": 7.1,
        "budget_progression": 7.0,
        "pob2_accuracy": 7.0,
        "overall": 6.97
      },
      "sustainedDps": 66435.6,
      "burstDps": 70668.8,
      "life": 3367,
      "es": 0,
      "maxHits": {
        "phys": 4105,
        "fire": 13189,
        "cold": 12960,
        "lightning": 12960,
        "chaos": 13468
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.4,
        "survivability_recovery": 7.9,
        "budget_progression": 6.6,
        "pob2_accuracy": 7.3,
        "overall": 7.32
      },
      "sustainedDps": 96794.2,
      "burstDps": 96794.2,
      "life": 3828,
      "es": 0,
      "maxHits": {
        "phys": 5210,
        "fire": 18440,
        "cold": 17643,
        "lightning": 17740,
        "chaos": 16643
      },
      "resists": {
        "fire": 80,
        "cold": 79,
        "lightning": 79,
        "chaos": 77
      },
      "budget": "High Endgame (~45-60 Div)"
    }
  }
}
```
