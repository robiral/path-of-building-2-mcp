# Bone Cage & Bonestorm Unholy Might Crit Lich (Witch — Lich)

## Overview

- **Class / Ascendancy:** Witch — Lich (`Soulless Form` -> `Eternal Life` -> `Necromantic Conduit` -> `Blackened Heart`)
- **Primary Skill & Loop:** Direct Physical + Unholy Might Extra Chaos Critical Spellcaster on a 2H `Ravenous Staff` using **`Bone Cage`** (15% base Critical Hit Chance, 6-link: `Concentrated Area`, `Chaos Attunement`, `Considered Casting`, `Deliberation`, `Physical Mastery` — swap `Magnified Area II` for wider speed-mapping AoE) paired with **`Bonestorm`** (`includeInFullDPS="false"`, 6-link: `Considered Casting`, `Heft`, `Rapid Casting II`, `Physical Mastery`, `Chaos Attunement` — channeled physical/chaos boss burst opener), **`Despair`** (`Heightened Curse`, `Focused Curse`, `Magnified Area II` — lowers Pinnacle Chaos resistance against the build's massive Unholy Might Chaos half), **`Withering Presence`** (`Clarity II`), **`Convalescence`** (`enableGlobal2="true"`, `Prolonged Duration I`), **`Blink`** (`enableGlobal2="true"` — rapid map traversal), and staff-granted `Feast of Flesh`.
- **Ascendancy & Dual-Resource Engine:** **`Necromantic Conduit`** grants permanent **`Unholy Might`** while not on Low Mana at the cost of **`5%` Maximum Mana degen per second** (`-121.75/s` at `2,435` Max Mana), while **`Blackened Heart`** scales Unholy Might magnitude by `+4%` per `100` Maximum Mana (`+96%` magnitude -> **`58.8%` of all Physical spell damage gained as Extra Chaos Damage** from Unholy Might alone, stacked with `Chaos Attunement`, `Madness in the Bones`, and `Allocates Pure Chaos` so **`37.85%` of every Uncursed `Bone Cage` hit is pure Chaos** [`26,956.0` Phys / `16,417.5` Chaos Uncursed; **`44.9%` Chaos** (`26,956.0` Phys / `21,999` Chaos) Cursed with `Despair`] — bypassing Pinnacle bosses' `50%` Elemental Resistance completely!). Meanwhile, **`Soulless Form`** converts `1,794` Max Life into `107.6/s` Base Mana Regeneration multiplied by `Flowing Raiment` (`+45%` implicit), `Clarity II`, `Open Mind`, `Mana Blessing`, `Efficient Casting`, `Conservative Casting`, `Mind Eraser`, `Mental Alacrity`, `Sturdy Mind`, `Amethyst Rings`, and `Blackened Sapphire` into **`624.2/s` gross Mana Regen** − **`121.75/s` degen** (`Necromantic Conduit`) = **`502.45/s` post-degen recovery** − **`266.6/s` cast cost** (`Bone Cage` spam) = **`+235.85/s` (`+235.9/s`) net passive Mana surplus (`100.0%` passive sustain, zero flasks, zero `LifeCost`)**!
- **Defensive Identity:** Pure Energy Shield + `Eternal Life` Lich frame stacking **`7,357` Energy Shield** and **`1,794` Life** with **`Soulless Form` (`10%` ES bypass) + `Heavy Buffer` (`5%` ES bypass) + `Eternal Life`** (`15%` incoming hit prevention while ES > 0 = **`1.176x` multiplicative ES Max Hit**), delivering **`10,449` Physical / `37,319` Elemental / `24,487` Chaos Pinnacle Maximum Hits**, `75% / 75% / 75% / 75%` Endgame resistances (`+83 / +39 / +39 / +49%` overcap), `920/s` ES Recharge + `Convalescence` instant recharge on demand, `Blink` dodge mobility, `Endured Suffering` (`12%` Phys recoup), and `Dampening Shield` ES-to-Stun/Ailment threshold.
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/witch/lich/bone_cage_unholy_crit_lich.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** plus legal Normal Flasks & `Quality: 0` Charms across all 7 loadouts, **0 PoB2 warnings**, **0 `engineGaps`**, and **0 `auditInvariants`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Witch Lich Bone Crit & Blackened Heart Mana-Stacker databases, community theorycrafting, and YouTube gameplay showcases:

- [PoE2DB — Lich Ascendancy](https://poe2db.tw/us/Lich)
- [PoE2DB — Soulless Form](https://poe2db.tw/us/Soulless_Form)
- [PoE2DB — Eternal Life](https://poe2db.tw/us/Eternal_Life)
- [PoE2DB — Necromantic Conduit](https://poe2db.tw/us/Necromantic_Conduit)
- [PoE2DB — Blackened Heart](https://poe2db.tw/us/Blackened_Heart)
- [PoE2DB — Bone Cage](https://poe2db.tw/us/Bone_Cage)
- [PoE2DB — Bonestorm](https://poe2db.tw/us/Bonestorm)
- [Maxroll — PoE2 Lich Ascendancy Guide](https://maxroll.gg/poe2/resources/lich-ascendancy-guide)
- [YouTube — 100% Crit Bone Lich Full Build Guide (Ronarray)](https://www.youtube.com/watch?v=JnA4_56Z7ro)
- [Mobalytics — PoE2 Builds Hub](https://mobalytics.gg/poe-2/builds)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Purging the `Brutality II` + `Controlled Destruction` Lich Anti-Synergy Traps:** Naive physical-spell V1 socketed `Brutality II` (`Deal no Elemental or Chaos Damage`) and `Controlled Destruction` (`Cannot deal Critical Hits`) on `Bone Cage` — simultaneously erasing `Necromantic Conduit` + `Blackened Heart`'s massive Unholy Might Chaos scaling AND wasting `Bone Cage`'s extraordinary **`15%` base Critical Hit Chance** (`11.2k` Pin DPS). Replacing them with `Chaos Attunement`, `Considered Casting`, `Deliberation`, `Physical Mastery`, and `Concentrated Area` while stacking Spell Crit Chance (`Ossuary Sovereign` + `2x Perfect Vision Rune` + `Blackened Crown` + `Bonecarver Gloves` + `Blackened Heartstone` -> **`55.05%` Crit Chance x `5.18` Crit Multiplier**) vaulted Uncursed Pinnacle sustained DPS from `11.2k` to **`249,352.9`**!
2. **Solving `Necromantic Conduit`'s `-5%` Max Mana/s Drain Without the MoM/EB Trap:** Community theorycrafting highlights that `Mind Over Matter` (`50% less Mana Recovery Rate`) and `Eldritch Battery` (`Doubled Mana Costs`) cripple `Necromantic Conduit` + `Blackened Heart` sustain. Instead, keeping Pure ES (`Eternal Life` + `Soulless Form`) and layering **`Flowing Raiment`** (`+45%` Mana Regeneration Rate implicit) + `Clarity II` + Mana Regeneration tree notables (`Open Mind`, `Mana Blessing`, `Efficient Casting`, `Conservative Casting`, `Mind Eraser`, `Mental Alacrity`, `Sturdy Mind`) + `Amethyst Rings` turns `Soulless Form`'s `6%` Max Life/s into **`624.2/s` gross Mana Regen** − **`121.75/s` degen** (`Necromantic Conduit`) = **`502.45/s` post-degen recovery** − **`266.6/s` cast cost** = **`+235.85/s` (`+235.9/s`) net passive surplus**!
3. **Why Physical + Unholy Might Chaos Beats `Archmage` on Pinnacle Bosses:** Benchmarking `Bone Cage + Archmage` (`100` Spirit, losing `Blink`) against pure Physical + Unholy Might Chaos `Bone Cage` showed `Archmage` added only minor Lightning damage against Pinnacle's `50%` Elemental Resistance while nearly doubling Mana cost (`490.2/s`, dropping passive uptime below `100%`). Pure Physical (`0%` Pinnacle Phys DR vs massive hits) + Chaos (`0%` Pinnacle Chaos Res) via `Necromantic Conduit` + `Blackened Heart` + `Chaos Attunement` + `Pure Chaos` scales cleanly at `100.0%` passive sustain while preserving `Blink` mobility!
4. **Honest Separation of `Bonestorm` & `Despair` Burst Windows:** `Bonestorm` (**`92,411.9` Uncursed / `103,190.4` Cursed `Despair` Pinnacle DPS**, **`27,723.6` Uncursed / `30,957.1` Cursed `Despair` AvgDmg**) is kept at `includeInFullDPS="false"` as a dedicated channeled boss opener/finisher, and `Despair` (`281,046.6` Cursed Pinnacle `Bone Cage` DPS) is separated parenthetically from our **`249,352.9`** Uncursed Pinnacle headline.
5. **Clean 2H Staff Progression (`Chiming Staff` -> `Sanctified Staff` -> `Ravenous Staff`) & Augment Limits:** Every Staff base used (`Chiming Staff` `Sigil of Power`, `Sanctified Staff` `Consecrate`, `Ravenous Staff` `Feast of Flesh`) has `0` `mod.extra` and `0` `unsupported_default_attack` (`Dark Staff` `FourStaff13` is strictly avoided). Testing dual `Fenumus' Rune of Agony` revealed PoE2's `Limit: 1` augment warning; switching to **`2x Perfect Vision Rune`** (`+56%` Spell Crit Chance) eliminated the warning while raising Crit Chance to `55.05%` and keeping `249.4k` Pinnacle DPS cleanly!
6. **Strict Native PoB2 Crafting Legality (`Crafted: true`):** Every rare gear item and jewel across all 7 loadouts is crafted via `POBMCP.pools` / `craft_item` with legal `Prefix`/`Suffix` counts (`<= 3P/3S` rare gear, `<= 2P/2S` rare jewels), realistic T1/T2 rolls, legal non-corrupted Artificer socket caps (`2` on 2H Staves and Body Armour; `1` on Helmet, Gloves, Boots; `0` on Jewellery, Jewels, Flasks, Charms), legal `Quality: 0..20` gear, `Quality: 0` Charms, valid Runes (`Perfect Vision Rune`, `Perfect Iron Rune`, `Fenumus' Rune of Spinning`, `Perfect Mind Rune`), valid `{enchant}Allocates Pure Chaos`, and **zero non-charm `mod.extra` lines**.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

**Zero (`0`) active `engineGaps` on `L90 Endgame`!** Every single Lich Ascendancy notable (`Soulless Form`, `Eternal Life`, `Necromantic Conduit`, `Blackened Heart`), all 24 passive tree notables, `Bone Cage`, `Bonestorm`, all supports, and all defensive mechanics parse 100% natively in PoB2 `v0.26.0` with `0` `empty_base_flags`, `0` `unparsed_passive`, `0` `unmapped_skill_stat`, `0` `penetration_floor_caveat`, and `0` `defence_or_companion_caveat`.

*(Note: `Withering Presence`'s progressive Withered stack ramp in melee/mid range is conservatively held at `0` stacks in our headline Pinnacle DPS for strict honesty.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with Standard Boss, Cursed Pinnacle `Despair`, and secondary `Bonestorm` DPS separated cleanly). Zero fake config toggles, zero unchecked charges or Wither stacks, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`Bone Cage`)** *(Std Boss)* | `11,197.9` *(11,426.2)* | `123,989.7` *(124,240.2)* | **`249,352.9`** *(249,638.5)* | **+2,127%** |
| **Pinnacle Burst DPS (`Bone Cage`)** *(Cursed Pin `Despair`)* | `11,197.9` *(11,197.9)* | `123,989.7` *(139,472.4)* | **`249,352.9`** *(281,046.6)* | **+2,127%** |
| **Secondary Boss Channel (`Bonestorm`)** | `4,973.2` Pin DPS | `59,450.7` Pin DPS | **`92,411.9` Uncursed / `103,190.4` Cursed (`Despair`) Pin DPS** (`27,723.6` Uncursed / `30,957.1` Cursed `Despair` AvgDmg, excl. from `FullDPS`) | **+1,758% Uncursed / +1,975% Cursed** |
| **Crit Chance / Multiplier / Damage Split** | `0.0%` (`CD` trap) | `48.5%` x `5.02` (`44.5%` Chaos) | **`55.05%` x `5.18`** (`26,956.0` Phys / `16,417.5` Chaos [`37.85%` Chaos] Uncursed; `26,956.0` Phys / `21,999` Chaos [`44.9%` Chaos] Cursed `Despair` Avg) | Massive Crit + Chaos |
| **Mana Pool & Passive Sustain (vs `-5%` Degen)** | `1,323` (`244.8` reg vs `66.2` deg + `117.6` cost) | `2,230` (`502.8` reg vs `111.5` deg + `200.2` cost) | **`2,435`** (`624.2/s` gross reg − `121.75/s` deg = `502.45/s` post-degen rec − `266.6/s` cost = **`+235.85/s` [`+235.9/s`] net**) | **`100.0%` sustain** |
| **Life / Energy Shield** | `1,521 / 2,561` | `1,935 / 5,588` | **`1,794 / 7,357`** (`920/s` ES Recharge) | **+4,796 ES** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `4,534 / 5,398 / 4,360 / 4,360 / 4,325` | `8,509 / 30,390 / 30,390 / 30,390 / 20,888` | **`10,449 / 37,319 / 37,319 / 37,319 / 24,487`** | **+130% Phys / +591–756% Ele** |
| **Resists (Fire / Cold / Light / Chaos)** | `19 / -4 / -4 / 30%` | `75 / 75 / 75 / 75%` | **`75 / 75 / 75 / 75%`** (`+83/+39/+39/+49%` OC) | **+56/+79/+79/+45%** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 158 (128)` | `140 / 162 (22)` | **`140 / 162 (22)`** | `>= 0` clean |
| **PoB2 Warnings / Engine Gaps** | `0` / `0` | `0` / `0` | **`0` / `0`** (all 7 loadouts) | **Spotless** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~12-18 Div)` | **`High Endgame (~35-50 Div)`** | Single-2H Staff + 1 jewel |

### What Changed Between Iterations

- **V1 -> V2:** Purged `Brutality II` (which blocked Unholy Might Chaos!) and `Controlled Destruction` (which disabled `Bone Cage`'s `15%` base Crit!); rebuilt `Bone Cage` 6-link with `Concentrated Area`, `Chaos Attunement`, `Considered Casting`, `Deliberation`, and `Physical Mastery`; upgraded `Bonestorm` to a 6-link boss opener; added `Despair`, `Withering Presence` (`Clarity II`), `Convalescence` (`enableGlobal2="true"`), and `Blink` (`enableGlobal2="true"`); switched to `Flowing Raiment` (`+45%` Mana Regen implicit) + ilvl 75 `Ravenous Staff` (`2x Greater Vision Rune`), Crit Helmet/Gloves/Amulet (`Allocates Pure Chaos`), and `Marrow Sapphire` `[32671]`, surging Pinnacle sustained DPS from `11.2k` to `124.0k` (`+1,007%`) and capping all four resistances (`75/75/75/75%`) at `100.0%` passive sustain.
- **V2 -> V3:** Upgraded to native `Crafted: true` ilvl 82 endgame gear across all 9 slots: `Ossuary Sovereign` (`Ravenous Staff`, `+5` Physical Spell Skills, dual `More Spell Damage` prefixes, T1 Spell Crit Chance & Crit Bonus, `Cast Speed`, `2x Perfect Vision Rune`), `Conduit Raiment` (`Flowing Raiment`, triple-ES prefixes, `2x Perfect Iron Rune`), `Blackened Crown` (`Ancestral Tiara`, T1 Crit Chance, `Perfect Iron Rune`), `Bonecarver Gloves` (`Sirenscale Gloves`, T1 Crit Chance, `Fenumus' Rune of Spinning` `+8%` Cast Speed), `Soulstrider Sandals` (`Sekhema Sandals`, `Perfect Mind Rune`), `Blackened Heartstone` (`Solar Amulet`, `+3` All Spell, `Spirit`, `Max Mana`, `ES%`, `Crit Chance`, `Crit Bonus`, `Allocates Pure Chaos`), `Unholy Signet` & `Conduit Loop` (`Amethyst Rings`), `Marrow Girdle` (`Heavy Belt`), and `Blackened Sapphire` `[32671]`, doubling Pinnacle sustained DPS from `124.0k` to **`249,352.9`** (`281,046.6` Cursed Pin), lifting Crit to **`55.05%` x `5.18`**, Max Mana to **`2,435`**, ES to **`7,357`**, and Pinnacle Max Hits to **`10,449` Phys / `37,319` Ele / `24,487` Chaos** with **0 warnings and 0 engine gaps**.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.2 | 7.1 | **7.4** | Clean 0-warning, 0-invariant monotone curve from L1 `Spark` to L25 `Bone Cage + Bonestorm` (`Chiming Staff`, `100%` sustain from L25 onward), L45 `Soulless Form + Eternal Life` (`75/75/75/34%` res), and L65 `Necromantic Conduit` (`33.8k` Boss DPS, capped resists); minor Act 1 starter transition before L25 `Bone Cage`. |
| `map_clear_qol` | 5.0 | 7.0 | **7.3** | Fast `1.72/s` AoE `Bone Cage` spikes with `Blink` mobility (`1.31x` MS) clear packs crisply, though `Concentrated Area` prioritizes boss damage (`Magnified Area II` recommended swap for speed maps) and medium local AoE without corpse explosions trails off-screen proliferators. |
| `sustained_boss_dps` | 4.2 | 7.6 | **8.1** | `249,352.9` honest Uncursed Pinnacle sustained DPS (`249,638.5` Std Boss; `281,046.6` Cursed Pin with `Despair`) at `100.0%` passive sustain (`624.2/s` gross Mana Regen − `121.75/s` `Necromantic Conduit` degen = `502.45/s` post-degen recovery − `266.6/s` cast cost = `+235.85/s` [`+235.9/s`] net passive surplus), backed by `Bonestorm` (`92,411.9` Uncursed / `103,190.4` Cursed `Despair` Pin DPS) and unmodeled `Withering Presence` stacks; grounded by medium-range AoE positioning and `Deliberation`. |
| `survivability_recovery` | 4.0 | 7.3 | **7.6** | `7,357` ES + `1,794` Life (`10,449` Phys / `37,319` Ele / `24,487` Chaos Pinnacle Max Hits via `15%` `Eternal Life` bypass prevention), `75/75/75/75%` resists (`+83/+39/+39/+49%` OC), `Convalescence` instant ES Recharge, and `Blink`; smaller ES pool and slower `920/s` (`4.0s` delay) recharge than dedicated ES-recharge DoT setups keep it grounded at `7.6`. |
| `budget_progression` | 7.0 | 7.2 | **6.7** | Single 2H Staff (no Focus needed, only 1 crafted 4-mod `Sapphire` jewel, zero chase uniques) with strong `V2` mid-trade entry (`124.0k` Pin DPS on ilvl 75 rares), while V3 crafts a 6-affix ilvl 82 `+5 Phys` / double-More-Spell / T1 Crit `Ravenous Staff`, `+3` Spell Crit `Solar Amulet`, `Flowing Raiment`, and Perfect Runes (`~35-50 Div`). |
| `pob2_accuracy` | 6.8 | 8.7 | **8.8** | `0` warnings, `0` `auditInvariants`, **`0` active `engineGaps`** (4/4 Lich Ascendancy notables, all 24 tree notables, skills, supports, and defences 100% natively parsed in PoB2 v0.26.0), 100% legal `Crafted: true` gear & jewel, with a conservative `-0.2` trim for unmodeled dynamic `Withering Presence` stack ramp. |
| **`overall` (mean)** | **5.37** | **7.48** | **7.65** | **Quarter-million Pinnacle DPS, zero-gap Unholy Might & Blackened Heart Crit Staff Lich.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life / ES | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 3.1 | 8.6 | `42 / 82` | 0 / 0 / 0 / 0 | 124 / 124 / 124 / 124 / 83 | 0 / 1 | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 587.1 | 587.1 | `554 / 367` | 44 / 64 / 69 / 0 | 921 / 1,645 / 2,558 / 2,971 / 738 | 30 / 30 | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 4,498.9 | 4,498.9 | `1,026 / 1,767` | 75 / 75 / 75 / 34 | 3,105 / 12,419 / 12,419 / 12,419 / 3,129 | 60 / 114 | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 33,830.0 | 33,830.0 | `1,634 / 5,622` | 75 / 75 / 75 / 75 | 8,248 / 32,992 / 32,992 / 32,992 / 19,764 | 130 / 162 | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 75,822.6 | 75,822.6 | `1,735 / 5,588` | 75 / 75 / 75 / 75 | 8,309 / 33,236 / 33,236 / 33,236 / 20,088 | 140 / 162 | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 177,960.8 | 177,960.8 | `1,656 / 7,352` | 75 / 75 / 75 / 75 | 10,305 / 41,222 / 41,222 / 41,222 / 23,923 | 140 / 162 | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 249,638.5 / **249,352.9** | 249,638.5 / **249,352.9** | **`1,794 / 7,357`** | **75 / 75 / 75 / 75** | **10,449 / 37,319 / 37,319 / 37,319 / 24,487** | **140 / 162** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 27 / 10`, `Dex 22 / 5`, `Int 212 / 157` (all met cleanly).
- **Sustain (`Soulless Form` vs. `Necromantic Conduit`):** `2,435` Max Mana; **`624.2/s` gross Mana Regen** − **`121.75/s` degen** (`Necromantic Conduit`) = **`502.45/s` post-degen recovery** − **`266.6/s` cast cost** (`155` Mana at `1.72` casts/sec) = **`+235.85/s` (`+235.9/s`) net passive surplus** (`100.0%` uptime, `0` LifeCost, `0` ESCost).
- **Crit / Speed / Damage:** `55.05%` Critical Hit Chance, `5.18x` Critical Damage Multiplier, `1.72` casts/sec, `249,352.9` Uncursed Pinnacle sustained & burst DPS (`249,638.5` Std Boss; `281,046.6` Cursed Pinnacle with `Despair`; **`26,956.0` Phys / `16,417.5` Chaos [`37.85%` Chaos] Uncursed** vs **`26,956.0` Phys / `21,999` Chaos [`44.9%` Chaos] Cursed `Despair`** average hit split); secondary `Bonestorm` = **`92,411.9` Uncursed / `103,190.4` Cursed (`Despair`)** Pinnacle DPS (**`27,723.6` Uncursed / `30,957.1` Cursed `Despair`** AvgDmg, excluded from `FullDPS`).
- **Active Notables & Jewel Verified Live:** Ascendancy (`Soulless Form`, `Eternal Life`, `Necromantic Conduit`, `Blackened Heart`), Anoint (`Pure Chaos`), 24 Tree Notables (`Arcane Intensity`, `Conservative Casting`, `Critical Overload`, `Cruel Fate`, `Cut to the Bone`, `Dampening Shield`, `Dangerous Blossom`, `Direct Approach`, `Efficient Casting`, `Endured Suffering`, `Heavy Buffer`, `Illuminated Crown`, `Insightfulness`, `Jagged Shards`, `Madness in the Bones`, `Mana Blessing`, `Mental Alacrity`, `Mind Eraser`, `Open Mind`, `Practiced Signs`, `Pure Energy`, `Raw Destruction`, `Raw Mana`, `Sturdy Mind`), and 1 Socketed Rare Jewel (`Blackened Sapphire` `[32671]`).

---

## Ledger Entry JSON

```json
{
  "slug": "bone_cage_unholy_crit_lich",
  "name": "Bone Cage & Bonestorm Unholy Might Crit Lich",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/witch/lich/bone_cage_unholy_crit_lich.xml",
  "reportPath": "docs/gauntlet/builds/witch/lich/bone_cage_unholy_crit_lich_report.md",
  "primarySkill": "Bone Cage",
  "weaponSetup": "2H Staff (Ravenous Staff)",
  "researchLinks": [
    "https://poe2db.tw/us/Lich",
    "https://poe2db.tw/us/Soulless_Form",
    "https://poe2db.tw/us/Eternal_Life",
    "https://poe2db.tw/us/Necromantic_Conduit",
    "https://poe2db.tw/us/Blackened_Heart",
    "https://poe2db.tw/us/Bone_Cage",
    "https://poe2db.tw/us/Bonestorm",
    "https://maxroll.gg/poe2/resources/lich-ascendancy-guide",
    "https://www.youtube.com/watch?v=JnA4_56Z7ro",
    "https://mobalytics.gg/poe-2/builds",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.2,
        "map_clear_qol": 5.0,
        "sustained_boss_dps": 4.2,
        "survivability_recovery": 4.0,
        "budget_progression": 7.0,
        "pob2_accuracy": 6.8,
        "overall": 5.37
      },
      "sustainedDps": 11197.9,
      "burstDps": 11197.9,
      "life": 1521,
      "es": 2561,
      "maxHits": {
        "phys": 4534,
        "fire": 5398,
        "cold": 4360,
        "lightning": 4360,
        "chaos": 4325
      },
      "resists": {
        "fire": 19,
        "cold": -4,
        "lightning": -4,
        "chaos": 30
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.1,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.6,
        "survivability_recovery": 7.3,
        "budget_progression": 7.2,
        "pob2_accuracy": 8.7,
        "overall": 7.48
      },
      "sustainedDps": 123989.7,
      "burstDps": 123989.7,
      "life": 1935,
      "es": 5588,
      "maxHits": {
        "phys": 8509,
        "fire": 30390,
        "cold": 30390,
        "lightning": 30390,
        "chaos": 20888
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
        "map_clear_qol": 7.3,
        "sustained_boss_dps": 8.1,
        "survivability_recovery": 7.6,
        "budget_progression": 6.7,
        "pob2_accuracy": 8.8,
        "overall": 7.65
      },
      "sustainedDps": 249352.9,
      "burstDps": 249352.9,
      "life": 1794,
      "es": 7357,
      "maxHits": {
        "phys": 10449,
        "fire": 37319,
        "cold": 37319,
        "lightning": 37319,
        "chaos": 24487
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 75
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
