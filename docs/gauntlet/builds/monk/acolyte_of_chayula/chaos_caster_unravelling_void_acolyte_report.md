# Chaos Spell Caster Unravelling & Grasp of the Void Acolyte of Chayula (Monk — Acolyte of Chayula)

## Overview

- **Class / Ascendancy:** Monk — Acolyte of Chayula (`classId=10`, `ascId=3`, Start `74`: `24475 -> 59759 [Chayula's Gift]` + `1347 -> 50098 [Waking Dream] -> 47344 -> 3781 [Threads of Chaos]` with **`<VariantOverride effectId="42427" nodeId="3781"/>` -> `Unravelling`** + `25885 -> 31116 [Grasp of the Void]`, exact **8 pts**, **`0` unparsed passives**). Deliberately avoids `Archon of Chayula` (disabled on Wand/`None`) and `Sap of Nightmares` (wasted on Chaos DoT).
- **Primary Skill & Loop:** Pure Chaos Spell DoT 1H Wand + Focus **`Essence Drain`** (Level 30 Q20 via `+4` Chaos Spell `Chayula's Unravelling`, `+1` All Spell `Grasp of the Abyss`, `+3` All Spell `Threadweaver Talisman`, `+1` Chaos `Chaos Mastery`, `+1` Chaos `{enchant}Allocates Dark Entries`; `statSetIndex="2"` `Damage over Time`, 6-link: `Considered Casting`, `Swift Affliction II`, `Deliberation`, `Chaos Mastery`, `Heavy Projectiles II` — zero redundant `Elemental Penetration` on Chaos skills!). Paired with secondary skills (`includeInFullDPS="false"`): **`Dark Effigy`** (`enableGlobal2="true"`, `mainActiveSkill="2"` `Vile Effusion`, 6-link: `Controlled Destruction`, `Withering Touch`, `Heavy Projectiles I`, `Concentrated Area`, `Overabundance II` — **`29,934.9` Uncursed** [`9,325.5` AvgDmg] / **`41,310.1` Cursed `Despair`** [`12,869.2` AvgDmg] Pinnacle DPS at `1.07/s` for 1 totem's 3-projectile burst, with `Overabundance II` enabling `2` totems in live play), **`Contagion`** (`Magnified Area II`, `Prolonged Duration II`, `Rapid Casting II` — spreads `Essence Drain` across packs on kill), disabled-by-default **`Despair`** (`enabled="false"` in XML so headline Pinnacle DPS is strictly uncursed; `Decaying Hex`, `Heightened Curse`, `Focused Curse`), **`Blasphemy`** (`enableGlobal2="true"`, `Temporal Chains`, `Magnified Area I`), **`Withering Presence`** (`Clarity II`), **`Convalescence`** (`enableGlobal2="true"`, `Prolonged Duration I`), tree-granted **`Into the Breach`** (`Tree:50098`) & **`Void Illusion`** (`Tree:31116` — supports `None`/Wand cleanly!), and weapon-granted **`Wither`** (`Primordial Wand`).
- **Ascendancy & Sustain Synergy (`Chayula's Gift` + `Grasp of the Void` + `Unravelling` + Native Passive Mana Engine):**
  - **`Threads of Chaos [3781]` (`<VariantOverride effectId="42427" nodeId="3781"/>` -> `Unravelling`):** Verified live on reload from disk across `L65 Act 6`–`L90 Endgame`, replacing default unparsed `Weaving Fire (63530)` (`0` `unparsed_passive`) so Chaos damage cycles Freeze/Ignite/Shock capability every 2 seconds in live play (`conditionUnravelling` kept honestly OFF/unset in XML!).
  - **`Chayula's Gift [59759]`** doubles Chaos Resistance, grants `+10%` Max Chaos Resistance (`85%` -> **`87%`** with dual `Biostatic Rings`), and shifts **`20%` of Physical Damage taken to Chaos**, dramatically fortifying Pure ES Physical Max Hit without needing Witch's `Eternal Life`!
  - **`Grasp of the Void [31116]`** (`Void Illusion`) supports Wand/`None` cleanly, leaving a decoy clone on dodge roll that erupts in Chaos damage, while **`Waking Dream [50098]`** (`Into the Breach`) is explicitly guarded by `<Input name="purpleFlameStacks" number="0"/>` on `L45`–`L90` (**`0` `purple_flame_default_inflation`**!).
  - **Native Monk Passive Mana Engine (No `Soulless Form` Needed):** Stacking `1,629` Max Mana with `Clarity II`, `Arcane Blossom` (`15%` Mana Recovery Rate), `Open Mind`, `Conservative Casting`, `Efficient Casting`, `Insightfulness`, `Flow State`, `Step Like Mist`, `Potent Incantation` (lowers ED cast speed while adding `30%` Spell Dmg!), `68%` Mana Regen on Wand/Focus/Amulet/Rings, and `Sapphire [32671]` yields **`456.8/s` passive Mana Regeneration vs `112.6/s` continuous ED cast cost (`+344.2/s` net surplus, `100.0%` passive sustain)**!
- **Defensive Identity:** Pure Energy Shield + `Chayula's Gift` Chaos-shift fortress stacking **`8,861` Energy Shield** and **`2,180` Life** (`0` Deflection/Armour-to-Ele caveats; `Heavy Buffer` excluded because Monk lacks `Eternal Life`), delivering **`12,959` Physical / `42,465` Elemental / `50,850` Chaos** live Pinnacle Maximum Hits, **`1,661.4/s` ES Recharge (`2.65s` delay)** on `Sacramental Robe` + `Soul Bloom` + `Essence Infusion` + `Tasalian Focus` + `Convalescence` instant recharge on demand, **`77% / 77% / 77% / 87%`** heavily overcapped resistances (`+127 / +127 / +83 / +143%` overcap), `Blasphemy + Temporal Chains` permanent slow aura, ES-scaled Stun & Ailment Threshold (`Dampening Shield` + `Sapphire [47055]`), `1.348x` Movement Speed, and `2/2` Charms (`Thawing` + `Staunching` on `Heavy Belt`).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/monk/acolyte_of_chayula/chaos_caster_unravelling_void_acolyte.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, verified `<VariantOverride effectId="42427" nodeId="3781"/>` on `L65`–`L90`, **100% native PoB2 `Crafted: true` legal rare gear & jewels** verified `valid == True` by `validate_item` across all 7 loadouts, `{enchant}Allocates Dark Entries`, **0 PoB2 warnings**, **0 `auditInvariants`**, **0 blank gem slots**, **0 `purple_flame_default_inflation`**, and **0 `unsupported_default_attack`**).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Acolyte of Chayula Chaos Spell Caster mechanics (`Chayula's Gift`, `Grasp of the Void`, `Void Illusion`, `Threads of Chaos`, `Unravelling`, `Waking Dream`), Chaos DoT `Essence Drain` / `Contagion` / `Dark Effigy` scaling, and community endgame guides:

- [PoE2DB — Acolyte of Chayula Ascendancy](https://poe2db.tw/us/Acolyte_of_Chayula)
- [PoE2DB — Chayula's Gift](https://poe2db.tw/us/Chayulas_Gift)
- [PoE2DB — Grasp of the Void](https://poe2db.tw/us/Grasp_of_the_Void)
- [PoE2DB — Void Illusion](https://poe2db.tw/us/Void_Illusion)
- [PoE2DB — Threads of Chaos](https://poe2db.tw/us/Threads_of_Chaos)
- [PoE2DB — Unravelling](https://poe2db.tw/us/Unravelling)
- [PoE2DB — Waking Dream](https://poe2db.tw/us/Waking_Dream)
- [PoE2DB — Essence Drain](https://poe2db.tw/us/Essence_Drain)
- [PoE2DB — Contagion](https://poe2db.tw/us/Contagion)
- [PoE2DB — Dark Effigy](https://poe2db.tw/us/Dark_Effigy)
- [PoE2DB — Despair](https://poe2db.tw/us/Despair)
- [PoE2DB — Primordial Wand](https://poe2db.tw/us/Primordial_Wand)
- [Maxroll — Essence Drain Chaos DoT Build Guide](https://maxroll.gg/poe2/build-guides/essence-drain-lich-build-guide)
- [Mobalytics — Acolyte of Chayula Monk Builds](https://mobalytics.gg/poe-2/builds/monk/acolyte-of-chayula)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Verifying `<VariantOverride effectId="42427" nodeId="3781"/>` (`Unravelling`) Over Unparsed `Weaving Fire`:** Leaving `Threads of Chaos [3781]` at its default `Weaving Fire (63530)` produces `unparsed_passive: Threads of Chaos` (verified directly in our naive V1 snapshot). Applying `variants={"3781": 42427}` persists `<VariantOverride effectId="42427" nodeId="3781"/>` across `L65`, `L75`, `L80`, and `L90`, reloading cleanly as **`Unravelling` (`Grants Unravelling`)** with **`0` `unparsed_passive`** — while keeping `conditionUnravelling` honestly OFF/unset in XML rather than forcing a permanently active Freeze/Ignite/Shock state.
2. **Purging DoT Traps & Unparsed `Event Horizon [52191]`:** Naive V1 socketed hit-only `Controlled Destruction` (`+0.0%` to `Essence Drain`'s `Damage over Time`!) and `Rapid Casting I` (raises Mana/s cost with zero DoT gain), leaving `Essence Drain` at `3,015.7` DPS with a `-19.4/s` Mana deficit. Replacing them with the verified DoT 6-link (`Considered Casting`, `Swift Affliction II`, `Deliberation`, `Chaos Mastery`, `Heavy Projectiles II`), deliberately excluding unparsed `Event Horizon [52191]` and `Heavy Buffer [27491]` (`5%` ES bypass hurts non-Eternal-Life Monk Max Hits), and adding `Potent Incantation` + `Arcane Intensity` (`3%` Spell Dmg per `100` Max Mana -> `+48%` Spell Dmg on `1,629` Mana!) + `Wither Away` lifted strictly uncursed `Essence Drain` DoT to **`88,690.4` Pinnacle DPS** with **`+344.2/s` net passive Mana surplus**!
3. **Strict Uncursed Headline Honesty (`Despair` Disabled in XML & Zero `Blasphemy` Inflation):** `Despair` (`Decaying Hex`, `Heightened Curse`, `Focused Curse`) is kept **`enabled="false"`** in all saved loadouts, and live reload testing with `Blasphemy [Temporal Chains]` toggled OFF confirmed `ed_no_blasphemy == 88,690.4` — proving our **`88,690.4`** headline is **100.0% uncursed**. Enabling `Despair` on bosses in live play raises `Essence Drain` DoT to **`122,392.8` Pinnacle DPS** (`+38.0%`) and `Dark Effigy` (`Vile Effusion`) from **`29,934.9` Uncursed** to **`41,310.1` Cursed** Pinnacle DPS per totem (`2` totems via `Overabundance II`), before `Wither Away` / `Withering Presence` / `Withering Touch` (`+56%` Withered Magnitude from `Primordial Wand` `36%` + `Fenumus' Rune of Draining` `20%`, plus `20%` from `Wither Away` = `76%` total Withered Magnitude!) Wither stacks!
4. **Strict `purpleFlameStacks = 0` & Clean Wand/Focus Hygiene:** Writing `<Input name="purpleFlameStacks" number="0"/>` on `L45`–`L90` prevents PoB2's default 10-stack inflation (`0` `purple_flame_default_inflation`). On `L1`–`L45` (`Withered Wand`), the auto-granted `Chaos Bolt` weapon group is cleanly disabled (`enabled="false"`), while `L65`–`L90` equip clean **`Primordial Wand`** (`Grants Skill: Wither`, `0` `mod.extra`, `socketCap = 1`, `Perfect Iron Rune` `60%` Spell Dmg — avoiding `Hedgewitch Assandra's Rune of Wisdom`, which fails `validate_item`) + **`Tasalian Focus`** (`socketCap = 1`, `Perfect Iron Rune`), yielding **`0` `unsupported_default_attack`** across all 7 loadouts.

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

All four allocated Acolyte of Chayula ascendancy notables (`Chayula's Gift`, `Waking Dream`, `Unravelling [3781 -> 42427]`, `Grasp of the Void`), anointed `Dark Entries`, all 22 active passive-tree notables, `Essence Drain`, `Dark Effigy`, `Contagion`, `Blasphemy`, and all supports parse cleanly (`0` `unparsed_passive`, `0` `purple_flame_default_inflation`, `0` `empty_base_flags`, `0` `defence_or_companion_caveat`), leaving **3 irreducible Ascendancy tree-granted skill `engineGaps`** on `L90 Endgame`:

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unmapped_skill_stat` | `Into the Breach` | Tree-granted `Into the Breach` (`Tree:50098`, `Waking Dream`) has unmapped remnant-spawn/pickup stats in PoB2 `v0.26.0`. Explicit `purpleFlameStacks = 0` prevents phantom inflation (`0` `purple_flame_default_inflation`). |
| `unmapped_skill_stat` | `Void Illusion` | Tree-granted `Void Illusion` (`Tree:31116`, `Grasp of the Void`) has unmapped dodge-roll clone creation stats in PoB2 `v0.26.0`; clone decoy and explosion add real live-play safety/clear with zero sheet inflation. |
| `unmapped_skill_stat` | `""` (`ExplodeVoidIllusionPlayer`) | Secondary explosion skill granted alongside `Void Illusion` (`Tree:31116`) has an empty display `name == ""` in PoB2 `Data/Skills/other.lua` (emitted verbatim as `unmapped_skill_stat: ` by `damage_audit()`); zero sheet DPS inflation. |

*(Transparent Secondary-Skill & Condition Disclosure: `Despair` is kept `enabled="false"` in XML [`122,392.8` Cursed Pinnacle ED DoT when enabled]; `Dark Effigy` `Vile Effusion` [`includeInFullDPS="false"`] adds **`29,934.9` Uncursed / `41,310.1` Cursed (`Despair`)** Pinnacle DPS per totem's 3-projectile burst at `1.07/s`, with `Overabundance II` enabling `2` totems in live play; `conditionUnravelling` is kept unset/OFF and `Wither` stacks are assumed `0` in the headline.)*

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All headline metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` with `purpleFlameStacks = 0`, `conditionUnravelling` unset, and `Despair` disabled (`enabled="false"`). Zero fake config toggles, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS (`ED` DoT, Uncursed)** *(Std Boss)* | `3,015.7` *(3,015.7)* | `46,475.2` *(46,475.2)* | **`88,690.4`** *(88,690.4)* | **+2,841%** |
| **Pinnacle Burst DPS (`ED` DoT)** *(Cursed Pin `Despair`)* | `3,015.7` *(—)* | `46,475.2` *(—)* | **`88,690.4`** *(122,392.8 Cursed `Despair`)* | **+2,841%** |
| **Secondary Boss Totem (`Dark Effigy` `Vile Effusion`)** | 2L Starter | Full 6L | **`29,934.9` Uncursed (`9,325.5` Avg) / `41,310.1` Cursed (`12,869.2` Avg) Pin DPS** (`1.07/s`, 1 totem's 3-proj burst; `2` totems via `Overabundance II`; excl. FullDPS) | Full boss totem |
| **Sustained Uptime (Native Passive Mana)** | `82.8%` (`93.4/s` vs `112.8/s`, `-19.4/s`) | `100.0%` (`413.3/s` vs `85.3/s`, `+328.0/s`) | **`100.0%`** (`456.8/s` vs `112.6/s`, **`+344.2/s` net**) | **+363.6/s net Mana** |
| **Life / Energy Shield / Mana** | `2,132 / 1,921 / 905` | `2,161 / 8,267 / 1,602` | **`2,180 / 8,861 / 1,629`** (`1,661.4/s` ES Rech, `2.65s` delay) | **+6,940 ES** |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `4,606 / 5,477 / 5,477 / 4,178 / 15,463` | `12,125 / 37,243 / 37,243 / 37,243 / 41,963` | **`12,959 / 42,465 / 42,465 / 42,465 / 50,850`** | **+181% Phys / +675–916% Ele / +229% Ch** |
| **Resists (Fire / Cold / Light / Chaos)** | `29 / 29 / 6 / 80%` | `75 / 75 / 75 / 85%` | **`77 / 77 / 77 / 87%`** (`+127/+127/+83/+143%` OC) | **+48/+48/+71/+7%** |
| **Spirit (Reserved / Total / Unreserved)** | `30 / 113 (83)` | `135 / 163 (28)` | **`135 / 163 (28)`** | `>= 0` clean |
| **PoB2 Warnings / Invariants / Engine Gaps** | `0` / `2` / `4` | `0` / `0` / `3` | **`0` / `0` / `3`** (`3781 -> 42427 Unravelling` live!) | **Strict-Audit Clean** |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~15-20 Div)` | **`High Endgame (~35-50 Div)`** | Single-set Wand+Focus |

### What Changed Between Iterations

- **V1 -> V2:** Applied `<VariantOverride effectId="42427" nodeId="3781"/>` (`Unravelling`), eliminating `unparsed_passive: Threads of Chaos`; purged hit-only `Controlled Destruction` and `Rapid Casting I` from `Essence Drain` (`statSetIndex="2"`) and built clean 6-link `Essence Drain` (`Considered Casting`, `Swift Affliction II`, `Deliberation`, `Chaos Mastery`, `Heavy Projectiles II`) + 6-link `Dark Effigy` (`enableGlobal2="true"`, `mainActiveSkill="2"`) + `Contagion` + disabled `Despair` + `Blasphemy [Temporal Chains]` + `Withering Presence [Clarity II]` + `Convalescence`; swapped starter `Withered Wand` to clean `Primordial Wand` (`0` `unsupported_default_attack`, `0` `orphaned_mechanic`); routed the Monk/Witch ES + Mana Regen + Chaos tree (`Arcane Blossom`, `Arcane Intensity`, `Wither Away`, `Dreamcatcher`, `Illuminated Crown`, `Void`, `Spiral into Insanity`, `Soul Bloom`, `Essence Infusion`, `{enchant}Allocates Dark Entries`) — surging Pinnacle ED DoT `15.4x` (`3,015.7` -> `46,475.2`), ES `4.3x` (`1,921` -> `8,267`), and Phys/Ele/Chaos Max Hits to `12,125 / 37,243 / 41,963` with `+328.0/s` net Mana surplus.
- **V2 -> V3:** Upgraded all 10 gear slots to native `Crafted: true` ilvl 82 endgame rares: `Chayula's Unravelling` (`Primordial Wand`, `+4` Chaos Spell, `84%` More Spell, `+45` Mana, `+33` Int, `68%` Mana Regen, `36%` Withered Magnitude, `Perfect Iron Rune` `60%` Spell Dmg), `Grasp of the Abyss` (`Tasalian Focus`, `239` ES, `+1` All Spell, `21%` More Spell, `27%` ES Recharge Rate, `68%` Mana Regen, `Perfect Iron Rune`), `Shroud of the Void` (`Sacramental Robe`, `967` ES, `23%` ES Recharge Rate implicit, `2x Perfect Iron Rune`), `Diadem of Unravelling` (`Ancestral Tiara`, `473` ES, `+36` Int, `Perfect Iron Rune`), `Voiddrinker Grips` (`Sirenscale Gloves`, `Fenumus' Rune of Draining` `+20%` Withered Magnitude), `Nightstep Sandals` (`Sekhema Sandals`, `35%` MS, `203` ES, `Perfect Iron Rune`), `Threadweaver Talisman` (`Solar Amulet`, `+50` Spirit, `+3` All Spell, `44%` Spell Dmg, `49%` ES, `68%` Mana Regen, `{enchant}Allocates Dark Entries`), dual `Biostatic Rings` (`+2%` All Max Res, `39%` Chaos Dmg + `68%` Mana Regen each), `Heavy Belt` (`2` Charm Slots), and two 4-mod `Sapphire` jewels (`[32671]` & `[47055]`) — reaching **`88,690.4`** strictly Uncursed Pinnacle ED DoT (`122,392.8` Cursed `Despair`), **`8,861` ES (`1,661.4/s` recharge @ `2.65s`)**, **`77/77/77/87%`** Max Res, and **`12,959` Phys / `42,465` Ele / `50,850` Chaos** Pinnacle Max Hits with `0` warnings and `0` invariants across all 7 loadouts.

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Cold-Grading Anchor Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.2 | 7.4 | **7.7** | Exceptionally smooth 0-warning, 0-invariant 7-stage curve: `Essence Drain + Contagion` online at L1, `Dark Effigy` + `75/75/72/0%` res + `100%` passive Mana sustain by Act 2 (`L25`), `75/75/75/82%` + `2.7k` ES by Act 4 (`L45`), and `75/75/75/85%` + `7.2k` ES + `Unravelling` by Act 6 (`L65`). |
| `map_clear_qol` | 5.4 | 7.0 | **7.2** | `Contagion` + `Essence Drain` DoT proliferation backed by `Blasphemy [Temporal Chains]` slow aura and `Void Illusion` dodge-roll clone decoy at `1.348x` MS clears packs safely while kiting, while lacking Witch Lich's `Rupture the Soul` corpse explosions and `Blink` keeps it squarely in the `7.0–7.3` 2-button prolif band. |
| `sustained_boss_dps` | 2.6 | 7.0 | **7.5** | **`88,690.4`** strictly Uncursed Pinnacle sustained ED DoT (`+344.2/s` net passive Mana surplus without `Soulless Form`), rising to **`122,392.8`** Cursed `Despair` ED DoT alongside **`29,934.9` Uncursed / `41,310.1` Cursed** `Dark Effigy` `Vile Effusion` per totem (`2` totems via `Overabundance II`), `76%` total Withered Magnitude (`Wither Away` + Wand + Rune), and unmodeled `Unravelling` Chaos ailments. |
| `survivability_recovery` | 3.8 | 7.6 | **8.0** | **`8,861` ES + `2,180` Life** delivering **`12,959` Phys / `42,465` Ele / `50,850` Chaos** Pinnacle Max Hits with **zero defensive caveats** (`Chayula's Gift` `20%` Phys-as-Chaos @ `87%` Chaos Res + heavily overcapped `77/77/77/87%` resists), **`1,661.4/s` ES Recharge (`2.65s` delay) + `Convalescence`**, `Blasphemy [Temporal Chains]`, ES-scaled Stun/Ailment Threshold, and `2/2` Charms; `0%` Block/EV/Armour keeps it honestly capped at `8.0`. |
| `budget_progression` | 7.0 | 7.1 | **6.7** | Zero chase uniques, single weapon set (`Primordial Wand + Tasalian Focus`), and a strong `46.5k` ED V2 mid-endgame bridge, while V3 crafts full ilvl 82 6-affix rares (`+4` Chaos / `84%` More Spell Wand, `967`-ES `Sacramental Robe`, `+3` Spell `Solar Amulet`, dual `Biostatic Rings`, 6 `Perfect Iron Runes`, `Fenumus' Rune of Draining`, and 2x 4-mod Sapphires, `~35–50 Div`). |
| `pob2_accuracy` | 5.0 | 7.4 | **7.4** | `0` warnings, `0` `auditInvariants`, `0` blank gem slots, `0` `purple_flame_default_inflation`, `0` `unparsed_passive`, verified `<VariantOverride effectId="42427" nodeId="3781"/>` -> `Unravelling` live reload, `Despair` disabled in XML, and 100% `validate_item`-clean `Crafted: true` gear across all 7 loadouts; docked `-1.6` from `9.0` for the **3** irreducible Ascendancy tree-granted `unmapped_skill_stat` gaps (`Into the Breach`, `Void Illusion`, empty-name `ExplodeVoidIllusionPlayer`) plus cycling `Unravelling` ailment state kept honestly OFF. |
| **`overall` (mean)** | **4.83** | **7.25** | **7.42** | **Ultra-durable, 87%-Chaos-Res, 88.7k uncursed Chaos DoT & Unravelling Void Acolyte.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, 0 `auditInvariants`, 0 blank gem slots, and 0 `validate_item` failures**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Boss / Pin) | Burst DPS (Boss / Pin) | Life / ES / Mana | ES Rech (Delay) | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Charms (Eq/Cap, Belt) | Warn / Inv |
|---|---:|---:|---:|---|---:|---:|---|---:|---:|---|---:|---|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 7.8 / 7.8 | 7.8 / 7.8 | `42 / 40 / 56` | `5.0/s (4.00s)` | 0 / 0 / 0 / 0 | 82 / 82 / 82 / 82 / 62 | 0 / 1 | `0/0` (`None`) | 0 / 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 187.6 / 187.6 | 187.6 / 187.6 | `774 / 473 / 522` | `59.1/s (4.00s)` | 75 / 75 / 72 / 0 | 1,247 / 4,988 / 4,988 / 4,454 / 1,011 | 30 / 30 | `1/2` (`Rawhide Belt`) | 0 / 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 3,348.6 / 3,348.6 | 3,348.6 / 3,348.6 | `1,342 / 2,675 / 727` | `334.4/s (4.00s)` | 75 / 75 / 75 / 82 | 4,607 / 16,068 / 16,068 / 16,068 / 14,886 | 60 / 114 | `2/2` (`Double Belt`) | 0 / 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 16,004.3 / 16,004.3 | 16,004.3 / 16,004.3 | `1,852 / 7,235 / 1,351` | `1,067.2/s (2.65s)` | 75 / 75 / 75 / 85 | 10,566 / 36,348 / 36,348 / 36,348 / 36,463 | 126 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 50,791.5 / 50,791.5 | 50,791.5 / 50,791.5 | `1,978 / 7,748 / 1,507` | `1,404.3/s (2.65s)` | 77 / 77 / 77 / 87 | 11,415 / 42,287 / 42,287 / 42,287 / 45,015 | 135 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 66,053.1 / 66,053.1 | 66,053.1 / 66,053.1 | `2,048 / 8,614 / 1,571` | `1,561.3/s (2.65s)` | 77 / 77 / 77 / 87 | 12,515 / 46,357 / 46,357 / 46,357 / 48,885 | 135 / 163 | `2/2` (`Heavy Belt`) | 0 / 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 88,690.4 / **88,690.4** | 88,690.4 / **88,690.4** | **`2,180 / 8,861 / 1,629`** | **`1,661.4/s (2.65s)`** | **77 / 77 / 77 / 87** | **12,959 / 42,465 / 42,465 / 42,465 / 50,850** | **135 / 163** | **`2/2` (`Heavy Belt`)** | **0 / 0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes, Spirit, `VariantOverride` & Config Guard:** `Str 12 / 10`, `Dex 26 / 25`, `Int 342 / 157`; Spirit `135 / 163` (`28` unreserved); `Deflection = 0 (0%)`. `<VariantOverride effectId="42427" nodeId="3781"/>` persisted in XML on `L65`, `L75`, `L80`, `L90` and verified live on reload as **`Unravelling` (`42427`, `Grants Unravelling`)**. `purpleFlameStacks = 0` persisted in XML on `L45`, `L65`, `L75`, `L80`, `L90`; `conditionUnravelling` unset/OFF across all 7 loadouts; `Despair` `enabled="false"` across all loadouts.
- **Native Passive Mana Sustain:** `1,629` Max Mana; `99` Mana cost (`112.6/s` at `1.137` casts/s) vs **`456.8/s` passive Mana Regeneration** (`+344.2/s` net surplus, `sustainKnown = True`, `100.0%` unconditional uptime, `0` LifeCost, `0` ESCost).
- **Damage, Curse & Secondary Totem Separation:** Strictly uncursed `Essence Drain` (`statSetIndex="2"`) Pinnacle DoT = **`88,690.4`** (identical with `Blasphemy [Temporal Chains]` ON or OFF -> `88,690.4`); Cursed `Despair` Pinnacle ED DoT = **`122,392.8`** (`+38.0%`). Secondary `Dark Effigy` (`enableGlobal2="true"`, `mainActiveSkill="2"` `Vile Effusion`, `includeInFullDPS="false"`) = **`29,934.9` Uncursed (`9,325.5` AvgDmg) / `41,310.1` Cursed (`Despair`, `12,869.2` AvgDmg)** Pinnacle DPS at `1.07/s` for 1 totem's 3-projectile burst (`Overabundance II` enables `2` totems in live play).
- **Exact L90 Gear Implicits / Enchants / Runes / Jewels (all `validate_item == True`):**
  - `Chayula's Unravelling` (`Primordial Wand`, ilvl 82, Q20, `socketCap = 1`, `0` `mod.extra`): implicit `Grants Skill: Level 1 Wither`; rune `Perfect Iron Rune` (`60%` Spell Dmg); `+4` Chaos Spell, `84%` More Spell, `+45` Mana, `+33` Int, `68%` Mana Regen, `36%` Withered Magnitude.
  - `Grasp of the Abyss` (`Tasalian Focus`, ilvl 82, Q20, `239` ES, `socketCap = 1`): rune `Perfect Iron Rune`; `+1` All Spell, `21%` More Spell, `99%` ES, `27%` ES Recharge Rate, `68%` Mana Regen, `+44%` Cold Res.
  - `Shroud of the Void` (`Sacramental Robe`, ilvl 82, Q20, `967` ES): implicit `23% increased Energy Shield Recharge Rate`; runes `2x Perfect Iron Rune`; `+124` ES, `151%` ES, `+44%` Fire/Cold/Light Res.
  - `Diadem of Unravelling` (`Ancestral Tiara`, ilvl 82, Q20, `473` ES): rune `Perfect Iron Rune`; `+71` ES, `99%` ES, `+176` Life, `+36` Int, `+44%` Fire/Light Res.
  - `Voiddrinker Grips` (`Sirenscale Gloves`, ilvl 82, Q20, `134` ES): rune `Fenumus' Rune of Draining` (`20%` Withered Magnitude); `+58` ES, `+156` Life, `+121` Mana, `+44%` Fire/Cold Res, `+27%` Chaos Res.
  - `Nightstep Sandals` (`Sekhema Sandals`, ilvl 82, Q20, `203` ES): rune `Perfect Iron Rune`; `35%` MS, `+58` ES, `+156` Life, `+44%` Fire/Cold/Light Res.
  - `Threadweaver Talisman` (`Solar Amulet`, ilvl 82): implicit `+13 to Spirit`, enchant `{enchant}Allocates Dark Entries`; `+50` Spirit, `44%` Spell Dmg, `49%` ES, `+3` All Spell, `+18%` All Ele Res, `68%` Mana Regen.
  - Dual `Biostatic Rings` (ilvl 82): implicit `+1% to all maximum Resistances` each (`39%` Chaos Dmg, `+136` Life, `+177` Mana, `68%` Mana Regen, `+27%` Chaos Res each; `+44%` Fire Res / `+16%` All Ele Res).
  - `Heavy Belt` (ilvl 82): implicits `Has 2 Charm Slot`, `25% increased Stun Threshold` (`+176` Life, `+121` Mana, `+44%` Cold/Light Res, `+27%` Chaos Res; `Thawing Charm` + `Staunching Charm`).
  - Socketed Rare Jewels (2): `[32671]` `Sapphire` (`11%` Chaos Dmg, `17%` ES, `12%` Mana Regen, `9%` Skill Effect Duration), `[47055]` `Sapphire` (`11%` Chaos Dmg, `46%` Focus ES, `11%` ES->Stun Threshold, `11%` ES->Ailment Threshold).
- **Active Passives Verified Live:** Ascendancy (4, 8 pts): `Chayula's Gift [59759]`, `Waking Dream [50098]`, `Threads of Chaos [3781]` (`VariantOverride 42427` -> `Unravelling`), `Grasp of the Void [31116]`. Keystones (0). Anoint: `Dark Entries [63074]`. Active Tree Notables (22): `Arcane Blossom`, `Arcane Intensity`, `Conservative Casting`, `Dampening Shield`, `Dreamcatcher`, `Efficient Casting`, `Essence Infusion`, `Flow State`, `Illuminated Crown`, `Insightfulness`, `Lingering Horror`, `Melding`, `Mindful Awareness`, `Open Mind`, `Potent Incantation`, `Pure Energy`, `Raw Power`, `Soul Bloom`, `Spiral into Insanity`, `Step Like Mist`, `Void`, `Wither Away`.

---

## Ledger Entry JSON

```json
{
  "slug": "chaos_caster_unravelling_void_acolyte",
  "name": "Chaos Spell Caster Unravelling & Grasp of the Void Acolyte of Chayula",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/monk/acolyte_of_chayula/chaos_caster_unravelling_void_acolyte.xml",
  "reportPath": "docs/gauntlet/builds/monk/acolyte_of_chayula/chaos_caster_unravelling_void_acolyte_report.md",
  "primarySkill": "Essence Drain (Damage over Time)",
  "weaponSetup": "1H Chaos Wand (Primordial Wand) + Focus (Tasalian Focus)",
  "researchLinks": [
    "https://poe2db.tw/us/Acolyte_of_Chayula",
    "https://poe2db.tw/us/Chayulas_Gift",
    "https://poe2db.tw/us/Grasp_of_the_Void",
    "https://poe2db.tw/us/Void_Illusion",
    "https://poe2db.tw/us/Threads_of_Chaos",
    "https://poe2db.tw/us/Unravelling",
    "https://poe2db.tw/us/Waking_Dream",
    "https://poe2db.tw/us/Essence_Drain",
    "https://poe2db.tw/us/Contagion",
    "https://poe2db.tw/us/Dark_Effigy",
    "https://poe2db.tw/us/Despair",
    "https://poe2db.tw/us/Primordial_Wand",
    "https://maxroll.gg/poe2/build-guides/essence-drain-lich-build-guide",
    "https://mobalytics.gg/poe-2/builds/monk/acolyte-of-chayula",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unmapped_skill_stat: Into the Breach",
    "unmapped_skill_stat: Void Illusion",
    "unmapped_skill_stat: "
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.2,
        "map_clear_qol": 5.4,
        "sustained_boss_dps": 2.6,
        "survivability_recovery": 3.8,
        "budget_progression": 7.0,
        "pob2_accuracy": 5.0,
        "overall": 4.83
      },
      "sustainedDps": 3015.7,
      "burstDps": 3015.7,
      "life": 2132,
      "es": 1921,
      "maxHits": {
        "phys": 4606,
        "fire": 5477,
        "cold": 5477,
        "lightning": 4178,
        "chaos": 15463
      },
      "resists": {
        "fire": 29,
        "cold": 29,
        "lightning": 6,
        "chaos": 80
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 7.4,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.0,
        "survivability_recovery": 7.6,
        "budget_progression": 7.1,
        "pob2_accuracy": 7.4,
        "overall": 7.25
      },
      "sustainedDps": 46475.2,
      "burstDps": 46475.2,
      "life": 2161,
      "es": 8267,
      "maxHits": {
        "phys": 12125,
        "fire": 37243,
        "cold": 37243,
        "lightning": 37243,
        "chaos": 41963
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 85
      },
      "budget": "Mid Endgame (~15-20 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.7,
        "map_clear_qol": 7.2,
        "sustained_boss_dps": 7.5,
        "survivability_recovery": 8.0,
        "budget_progression": 6.7,
        "pob2_accuracy": 7.4,
        "overall": 7.42
      },
      "sustainedDps": 88690.4,
      "burstDps": 88690.4,
      "life": 2180,
      "es": 8861,
      "maxHits": {
        "phys": 12959,
        "fire": 42465,
        "cold": 42465,
        "lightning": 42465,
        "chaos": 50850
      },
      "resists": {
        "fire": 77,
        "cold": 77,
        "lightning": 77,
        "chaos": 87
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
