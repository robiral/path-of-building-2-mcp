# Sunder Tempered Forge & Blood Magic Smith (Warrior — Smith of Kitava)

## Overview

- **Class / Ascendancy:** Warrior — Smith of Kitava (`Smith's Masterwork` -> `Molten Symbol` -> `Coal Stoker` -> `Forged in Flame` -> `Against the Anvil: Temper Weapon`)
- **Primary Skill & Loop:** 2H Mace `Sunder` (`Massive Greathammer`, Physical + Extra Fire Slam) powered by **`Blood Magic`** for zero-mana continuous uptime, paired with `Leap Slam` (`Rapid Attacks I` + `Impact Shockwave`) for mobility and stun engage, `Infernal Cry` (`Prolonged Duration II` + `Raging Cry`) for fire-empowered slams, `Hammer of the Gods` (`Fist of War II` + `Aftershock II` + `Execute III`) as a Glory-funded Heavy Stun boss finisher, `Armour Breaker` (`Rage III`) to prime Fully Broken Armour for Sunder's guaranteed criticals, `Herald of Ash` (`Vitality II` + `Precision II`), `Time of Need` (`Vitality I` + `Cannibalism I`), `Mace Strike` (`Life Leech II`), and Ascendancy-granted `Temper Weapon` (`Elemental Armament II` + `Magnified Area II`) to trigger Combust explosions on melee hits.
- **Defensive Identity:** Pure 2H Mace Smith of Kitava fortress combining a legal `Rarity: NORMAL` `Ornate Plate` (`Smith's Masterwork` + `Molten Symbol` `25%` Physical Hit Damage taken as Fire, stacked with `Molten Being` `5%` for **`30%` total Physical Hit Damage taken as Fire**), `Coal Stoker` + `Forged in Flame` scaling **`83% / 83% / 83% / 75%`** Endgame resistances (`+218%` Fire / `+58%` Cold & Lightning / `+42%` Chaos overcap), `3,739` Life, `5,539` Armour (`+71%` Fire/Lightning and `+101%` Cold Armour-to-Elemental), `Battle-hardened` (`-20%` enemy critical damage bonus), `7.61%` Physical Life Leech, and **`542.2/s` passive Life Regeneration** (`+356.8/s` net positive while attacking nonstop under `Blood Magic`!).
- **Consolidated Multi-Loadout XML:** `docs/gauntlet/builds/warrior/smith_of_kitava/sunder_tempered_forge.xml` (`characterLevelAutoMode="true"`, 7 complete loadouts from `L1 Act 1` to `L90 Endgame`, **62 native PoB2 `Crafted: true` legal rare gear/jewel items + 8 Normal items including all 7 `Smith's Masterwork` Normal Body Armours**, **0 PoB2 warnings** and **0 `auditInvariants`** across every loadout).

---

## Video & Community Research (PoE2 1.0 *Conquerors of Wraeclast*)

Grounded in PoE2 1.0 Smith of Kitava Warrior guides, skill databases, and campaign-to-endgame slam showcases:

- [PoE2DB — Smith of Kitava Ascendancy](https://poe2db.tw/us/Smith_of_Kitava)
- [PoE2DB — Forged in Flame](https://poe2db.tw/us/Forged_in_Flame)
- [PoE2DB — Temper Weapon](https://poe2db.tw/us/Temper_Weapon)
- [PoE2DB — Sunder](https://poe2db.tw/us/Sunder)
- [PoE2DB — Hammer of the Gods](https://poe2db.tw/us/Hammer_of_the_Gods)
- [Mobalytics — Lenek's 1.0 Flaming Warrior (Sunder Smith of Kitava)](https://mobalytics.gg/poe-2/profile/lenek/builds/flaming-warrior)
- [Mobalytics — Smith of Kitava Builds Hub](https://mobalytics.gg/poe-2/builds/smith-of-kitava)
- [Maxroll — Smith of Kitava Ascendancy Overview](https://maxroll.gg/poe2/ascendancy-guides/smith-of-kitava-ascendancy-overview)
- [Maxroll — Boneshatter Smith of Kitava Endgame Guide](https://maxroll.gg/poe2/build-guides/boneshatter-smith-of-kitava-endgame-build-guide)
- [poe.ninja — PoE2 Builds Ladder](https://poe.ninja/poe2/builds)

### Gameplay-Driven Reconsiderations

1. **Rolling Slam -> Boneshatter -> Sunder 2H Mace Progression:** Following Lenek's and Maxroll's 1.0 Warrior campaign showcases, `Rolling Slam` handles Act 1, `Boneshatter` + `Infernal Cry` + `Herald of Ash` accelerates Act 2–3 clear, and `Sunder` takes over at Act 4 (`L45`) once `Coal Stoker` solves elemental resistances and `+Melee Skills` + `Heavy Swing` + `Fire Attunement` scale massive fissure shockwaves.
2. **Solving Heavy 2H Slam Mana Drain via `Blood Magic` + `Ornate Plate`:** High-level `+10` Melee `Sunder` incurs steep per-use skill costs (`226` cost / `185.4/s` at L90) that left our naive V1 mana build stuck at `41.2%` passive uptime. Routing `Blood Magic` alongside a Normal `Ornate Plate` (`2.2%` Life Regen/s implicit), `Relentless`, `Hard to Kill`, `Hale Heart`, `Vitality II` on proven-uptime `Herald of Ash`, `Vitality I` on `Time of Need`, flat Life Regeneration on Amulet/Ring/Belt, and four `8%` Life Regeneration Rate `Ruby` jewels produces **`542.2/s` Life Regeneration (`+356.8/s` net surplus while slamming continuously)** — locking in **`100.0%` passive Pinnacle uptime without flasks or a single mana affix**.
3. **Exploiting `Coal Stoker` + `Forged in Flame` to Stack `83%` All Elemental Max Res:** Because `Coal Stoker` converts `50%` of all Fire Resistance modifiers into Cold and Lightning Resistance, stacking pure Fire Resistance suffixes (`Ruby Rings`, Belt, Boots, Helmet, Gloves) plus `+18%` All Res on Amulet overcaps all three elemental resistances above `83%` with zero Cold or Lightning suffixes needed — freeing suffix space for Chaos Resistance (`75%`, `+42%` overcap), Strength, Life Regeneration, and `+10` total Melee Skill levels (`+5` Mace, `+3` Amulet, `+2` Gloves). Meanwhile, `Forged in Flame` mirrors every `+Maximum Fire Resistance` modifier (`+2%` Gloves `Soul Core of Puhuarte`, `+2%` Amulet anoint `Unnatural Resilience` with `>= 5` Red supports, and `+4%` across four crafted `Ruby` jewels) directly onto Cold and Lightning Max Resistance (`83% / 83% / 83%`).
4. **Physical-to-Fire Mitigation (`Molten Symbol` + `Molten Being`):** Pairing `Smith's Masterwork` -> `Molten Symbol` (`25%` of Physical Damage from Hits taken as Fire) with `Molten Being` (`5%` Physical Damage taken as Fire) shifts **`30%` of incoming Physical Hit damage into our `83%` Fire Resistance**, lifting our pure-2H Physical Max Hit to **`5,643`** without a shield.
5. **Rejecting Movement-Lockout & Triggered-Padder Traps:** Support auditing rejected `Hit and Run` (requires moving between attacks — unusable for continuous boss uptime), `Rageforged`, `Hourglass`, `Concoct`, `Ambrosia`, `Extraction`, and triggered-subskill padders (`Armour Implosion`, `Armour Explosion`, `Dismember`, `Deadly Resolve`). Every support on the `Sunder` 6-link (`Heavy Swing`, `Heft`, `Fire Attunement`, `Concentrated Area`, `Rapid Attacks II`) is unconditional and natively modeled (`Magnified Area II` can be swapped in for `Concentrated Area` during speed mapping).
6. **Strict Native PoB2 Crafting Legality (`Crafted: true` + Legal Normal Body Armour):** All 62 rare/magic gear items and jewels across all 7 loadouts are crafted via native `POBMCP.crafting.make` with legal affix counts (`<= 3P/3S` rare gear, `<= 2P/2S` rare jewels), realistic T1/T2 mixes and natural roll variance, non-corrupted Artificer socket caps (`2` on 2H Maces & Normal Body Armours; `1` on Helmet, Gloves, Boots; `0` on Jewellery, Jewels, Flasks, Charms), legal `Quality: 0..20` (`Quality: 0` Charms), valid Runes/Soul Cores (`Perfect Iron Rune`, `Emergent Vigour`, `Soul Core of Jiquani`, `Perfect Body Rune`, `Soul Core of Puhuarte`, `Soul Core of Tacati`), legal `{enchant}Allocates Unnatural Resilience`, and **zero `mod.extra` lines**. (`Cultist Greathammer` was audited and excluded at L25 because its `Strikes deal Splash Damage` implicit emits `mod.extra`; `Studded Greatclub` is used cleanly instead.)

---

## PoB2 v0.26.0 Engine Gaps (`damage_audit.engineGaps`)

Exact `damage_audit()` gap codes observed on `L90 Endgame` (only **2** active gaps — all Warrior Mace skills retain full `baseFlags` in PoB2 v0.26.0):

| Gap Code | Subject | Gameplay / Sheet Impact |
|---|---|---|
| `unparsed_passive` | `Smith's Masterwork` | The restriction line `"Can only use a Normal Body Armour"` is unparsed by PoB2 (the `+200` Armour per connected notable and all connected Masterwork notables such as `Molten Symbol` parse cleanly). Enforced manually by equipping strictly `Rarity: NORMAL` Body Armours across `L45..L90`. |
| `defence_or_companion_caveat` | `Armour-to-Elemental` | Combined `+71%` Fire/Lightning (`3,932.7` effective applied Armour) and `+101%` Cold (`5,594.4` effective applied Armour) from `Prism Guard`, `Kitavan Greathelm` (`+41%`), and passive travel is evaluated by PoB2 v0.26.0 against pre-resistance hit damage, conservatively underestimating elemental armour DR. |

Unmodeled situational upside intentionally kept off the uncursed Pinnacle headline: `Armour Breaker` Fully Broken Armour guaranteed crits for `Sunder`, `Infernal Cry` empowered fire damage, `Hammer of the Gods` Heavy Stun Glory bursts, and `Temper Weapon` `Combust` AoE procs.

---

## V1 -> V2 -> V3 Iterative Deltas & Cold 6-Axis Grades

All metrics below are engine-measured on `L90 Endgame` under honest uncursed `combat_report(enemy="pinnacle")` (with `combat_report(enemy="boss")` Standard Boss DPS explicitly reported in parentheses). Zero unchecked conditions, zero curses, zero flasks, zero custom modifiers.

### Key Metrics Across Iterations (`L90 Endgame`)

| Metric | V1 (Naive Initial) | V2 (Post-Research + Audit) | V3 (Final Legal-Craft Polish) | V1 -> V3 Delta |
|---|---:|---:|---:|---:|
| **Pinnacle Sustained DPS** *(Std Boss)* | `7,939.0` *(8,747.5)* | `86,144.8` *(91,374.6)* | **`155,648.7`** *(166,888.6)* | **+1,861%** |
| **Pinnacle Burst DPS** *(Std Boss)* | `19,254.3` *(21,215.3)* | `86,144.8` *(91,374.6)* | **`155,648.7`** *(166,888.6)* | **+708%** |
| **Sustained Uptime (Passive)** | `41.2%` (mana starved) | `100.0%` (`Blood Magic`) | **`100.0%`** (`Blood Magic`, `+356.8/s` net) | **+58.8 pp** |
| **Life / ES** | `3,030 / 0` | `2,807 / 0` | **`3,739 / 0`** | **+709 Life** |
| **Armour / Block** | `3,983 / 0%` | `4,694 / 0%` | **`5,539 / 0%`** | `+30% Phys->Fire` |
| **Max Hits (Phys / Fire / Cold / Light / Chaos)** | `3,533 / 10,939 / 11,055 / 10,939 / 4,734` | `4,200 / 11,834 / 11,970 / 11,834 / 11,228` | **`5,643 / 19,080 / 19,238 / 19,080 / 14,956`** | **+60% Phys / +74% Ele / +216% Chaos** |
| **Resists (Fire / Cold / Light / Chaos)** | `75 / 75 / 75 / 36%` | `79 / 79 / 79 / 75%` | **`83 / 83 / 83 / 75%`** | **+8/+8/+8/+39%** |
| **Spirit (Reserved / Total / Unreserved)** | `100 / 158 (58)` | `155 / 162 (7)` | **`155 / 162 (7)`** | `>= 0` clean |
| **PoB2 Warnings** | `0` | `0` | **`0`** (all 7 loadouts) | `0` clean |
| **Estimated Budget** | `League Start (~1-2 Div)` | `Mid Endgame (~12-18 Div)` | **`High Endgame (~35-50 Div)`** | Single-weapon + white chest |

### What Changed Between Iterations

- **V1 -> V2:** Switched from mana-starved `Tantalum Alloy` starter setup (`41.2%` uptime, `36%` Chaos Res, 5-link `Sunder` with `Aftershock I` / `Magnified Area I`) to `Blood Magic` + `Molten Symbol` (`25%` Phys Hit taken as Fire) + Normal `Ornate Plate` + 6-link `Sunder` (`Heavy Swing`, `Heft`, `Fire Attunement`, `Concentrated Area`, `Rapid Attacks II`), added `Hammer of the Gods`, capped Chaos Resistance (`36% -> 75%`), and pushed Elemental Max Res to `79%` via `Soul Core of Puhuarte` and two `Ruby` jewels (`7.9k -> 86.1k` Pinnacle sustained DPS, `100.0%` uptime).
- **V2 -> V3:** Upgraded to native ilvl 82 crafted endgame gear and four 4-mod `+1%` Max Fire Res `Ruby` jewels (`Kitavan Heart/Anvil/Cinder/Furnace Ruby`): `Kitavan Greathammer` (`Massive Greathammer`, `255%` inc Phys, `46–78` flat Phys, `27%` IAS, `+5` Melee Skills, dual `Perfect Iron Rune`), `Kitavan Talisman` (`Solar Amulet`, `+3` Melee Skills, `+154` Life, `8%` inc max Life, `+49` Spirit, `Allocates Unnatural Resilience`), `Kitavan Mitts` (`+2` Melee Skills, `+153` Life, `15%` IAS, flat Phys+Fire, `Soul Core of Puhuarte`), `Kitavan Greathelm` (`1,073` Armour, `+221` Life, `+41%` Arm-to-Ele, `Emergent Vigour`), Normal `Ornate Plate` (`Soul Core of Jiquani` + `Perfect Body Rune`), and dual flat Phys+Fire `Ruby Rings` (`7.61%` Life Leech). Lifted Life by `+932` (`2,807 -> 3,739`), Max Ele Res to **`83/83/83%`**, Max Hits to **`5,643 / 19,080 / 19,238 / 19,080 / 14,956`**, and honest uncursed Pinnacle sustained DPS to **`155,648.7`** (`166,888.6` Std Boss).

### Anti-Inflation Cold 6-Axis Grades (`0.0–10.0`)

Anchored strictly to `docs/gauntlet/SCOREBOARD.md`'s Quantitative 6-Axis Rubric (`5.0 = playable average`, `7.0 = strong endgame`, `8.5+ = meta-defining`).

| Axis | V1 | V2 | V3 | Cold Rationale (V3) |
|---|---:|---:|---:|---|
| `leveling_curve` | 5.0 | 6.9 | **7.5** | Smooth monotone L1->L90 tree with 0 warnings and 0 `auditInvariants` across all 7 milestones; `Coal Stoker` caps Ele Res by L45 and `Blood Magic` locks in `100%` sustain + `82/82/82/75%` resists from L65 onward. Early L25–L45 mana friction (`26–32%` passive sustain before `Blood Magic`) keeps it below `8.0`. |
| `map_clear_qol` | 5.2 | 6.6 | **7.0** | `Sunder`'s propagating shockwave fissure + `Herald of Ash` overkill burns + `Leap Slam` (`Impact Shockwave`) + `Temper Weapon` (`Combust` with `Magnified Area II`) clear cleanly, though a deliberate `0.82` APS 2H Slam cadence with `Concentrated Area` on the bossing link sits at the lower end of the `7.0–7.5` melee AoE band. |
| `sustained_boss_dps` | 3.4 | 7.2 | **7.8** | `155,648.7` honest uncursed Pinnacle sustained DPS (`166,888.6` Std Boss; `146.5k` Hit + `9.2k` Ignite) at `100.0%` passive `Blood Magic` uptime with zero curses or fake toggles, plus unmodeled `Hammer of the Gods`, `Infernal Cry`, and `Armour Breaker` crit upside; grounded inside the `7.0–7.9` (`40k–200k` melee cadence) anchor band. |
| `survivability_recovery` | 4.6 | 6.8 | **7.8** | `3,739` Life, `83/83/83/75%` resists, `30%` Phys Hit taken as Fire (`Molten Symbol` + `Molten Being`), `5,643` Phys / `19,080–19,238` Ele / `14,956` Chaos Pinnacle max hits, `542.2/s` Life regen (`+356.8/s` net while attacking!), `7.61%` Life Leech, `Time of Need`, `-20%` enemy crit damage; pure 2H setup has `0%` Block and `0` ES, anchoring cleanly in `7.5–7.9`. |
| `budget_progression` | 6.5 | 7.1 | **6.8** | Single weapon focus and literal white `Ornate Plate` Body Armour beat multi-weapon-set crafts, but Endgame V3 still requires 6-affix ilvl 82 crafted rares (`+5` Melee `Massive Greathammer`, `+3` Melee `Solar Amulet`, `+2` Melee `Massive Mitts`), `Perfect Iron Runes`, Soul Cores, and four 4-mod `+1%` Max Fire Res `Ruby` jewels (`~35–50 Div`). |
| `pob2_accuracy` | 7.6 | 8.0 | **8.1** | `0` warnings and `0` `auditInvariants` across all 7 loadouts, `0` `mod.extra`, 100% native `Crafted: true` legal gear & jewels + legal Normal Body Armour, full `baseFlags` on `Sunder`, and only **2** `engineGaps` (`Smith's Masterwork` normal-chest restriction + `Armour-to-Elemental` caveat -> `9.0 - 2 * 0.45 = 8.1`). |
| **`overall` (mean)** | **5.38** | **7.10** | **7.50** | **Hard-hitting, self-sustaining, 83%-max-res 2H Blood Magic Smith of Kitava.** |

---

## Full 7-Loadout Progression Table (V3 Verified)

Every loadout auto-scales via `characterLevelAutoMode="true"` and passes `validate_gauntlet_xml(..., strict_audit=True)` with **0 errors, 0 PoB2 warnings, and 0 `auditInvariants`**.

| Loadout | Pts (Asc) | Auto Lvl | Pen | Config | Sust DPS (Std / Pin) | Burst DPS (Std / Pin) | Life | Arm / Blk | Res (F/C/L/Ch) | Max Hits (P/F/C/L/Ch) | Spirit (Res/Tot) | Warn |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---:|
| `L1 Act 1` | 0 (0) | 1 | 0 | None | 2.0 | 9.3 | 58 | 45 / 0% | 0 / 0 / 0 / 0 | 62 / 58 / 58 / 58 / 58 | 0 / 1 | 0 |
| `L25 Act 2` | 28 (0) | 25 | -10 | None | 122.3 | 475.1 | 936 | 847 / 0% | 75 / 26 / 26 / 0 | 1,014 / 3,744 / 1,265 / 1,265 / 936 | 30 / 30 | 0 |
| `L45 Act 4` | 56 (4) | 45 | -30 | None | 2,493.0 | 7,858.1 | 1,691 | 2,722 / 0% | 75 / 75 / 75 / 14 | 2,372 / 6,764 / 6,764 / 6,764 / 1,966 | 90 / 113 | 0 |
| `L65 Act 6` | 88 (6) | 65 | -50 | Boss | 48,891.6 | 48,891.6 | 2,622 | 4,151 / 0% | 82 / 82 / 82 / 75 | 3,983 / 14,690 / 14,811 / 14,690 / 10,488 | 155 / 162 | 0 |
| `L75 Early Maps` | 98 (8) | 75 | -60 | Boss | 70,692.1 | 70,692.1 | 3,031 | 4,996 / 0% | 82 / 82 / 82 / 75 | 4,657 / 17,157 / 17,300 / 17,157 / 12,124 | 155 / 162 | 0 |
| `L80 Mid Maps` | 103 (8) | 80 | -60 | Boss | 86,852.6 | 86,852.6 | 3,149 | 5,058 / 0% | 82 / 82 / 82 / 75 | 4,824 / 17,817 / 17,962 / 17,817 / 12,596 | 155 / 162 | 0 |
| `L90 Endgame` | 113 (8) | 90 | -60 | Pinnacle | 166,888.6 / **155,648.7** | 166,888.6 / **155,648.7** | **3,739** | **5,539 / 0%** | **83 / 83 / 83 / 75** | **5,643 / 19,080 / 19,238 / 19,080 / 14,956** | **155 / 162** | **0** |

### Endgame Verification Checklist (`L90 Endgame`)

- **Attributes:** `Str 314 / 163`, `Dex 17 / 15`, `Int 42 / 42` (all met).
- **Sustain (`Blood Magic`):** Mana `0` cost (`0.0/s`); Life `226` cost (`185.4/s`) vs `542.2/s` passive Life Regeneration (`+356.8/s` net positive) plus `7.61%` Physical Attack Life Leech.
- **Hit / Speed / Damage:** `100.0%` Hit Chance, `0.82` attacks/sec, `190,568.2` Average Damage, `9,165.2` Ignite DPS (`155,648.7` total Pinnacle sustained & burst DPS; `166,888.6` Standard Boss).
- **Item Legality & Unparsed Mods:** All 62 rare/magic gear items & jewels pass strict native `Crafted: true` / `POBMCP.pools` validation alongside 8 clean Normal items (`0` errors, `0` `auditInvariants`, `0` unparsed `mod.extra` mods across all 7 loadouts).

---

## Ledger Entry JSON

```json
{
  "slug": "sunder_tempered_forge",
  "name": "Sunder Tempered Forge & Blood Magic Smith",
  "status": "completed",
  "xmlPath": "docs/gauntlet/builds/warrior/smith_of_kitava/sunder_tempered_forge.xml",
  "reportPath": "docs/gauntlet/builds/warrior/smith_of_kitava/sunder_tempered_forge_report.md",
  "primarySkill": "Sunder",
  "weaponSetup": "2H Mace (Massive Greathammer) + Normal Ornate Plate",
  "researchLinks": [
    "https://poe2db.tw/us/Smith_of_Kitava",
    "https://poe2db.tw/us/Forged_in_Flame",
    "https://poe2db.tw/us/Temper_Weapon",
    "https://poe2db.tw/us/Sunder",
    "https://poe2db.tw/us/Hammer_of_the_Gods",
    "https://mobalytics.gg/poe-2/profile/lenek/builds/flaming-warrior",
    "https://mobalytics.gg/poe-2/builds/smith-of-kitava",
    "https://maxroll.gg/poe2/ascendancy-guides/smith-of-kitava-ascendancy-overview",
    "https://maxroll.gg/poe2/build-guides/boneshatter-smith-of-kitava-endgame-build-guide",
    "https://poe.ninja/poe2/builds"
  ],
  "engineGaps": [
    "unparsed_passive: Smith's Masterwork",
    "defence_or_companion_caveat: Armour-to-Elemental"
  ],
  "warningsCount": 0,
  "versions": {
    "v1": {
      "grades": {
        "leveling_curve": 5.0,
        "map_clear_qol": 5.2,
        "sustained_boss_dps": 3.4,
        "survivability_recovery": 4.6,
        "budget_progression": 6.5,
        "pob2_accuracy": 7.6,
        "overall": 5.38
      },
      "sustainedDps": 7939.0,
      "burstDps": 19254.3,
      "life": 3030,
      "es": 0,
      "maxHits": {
        "phys": 3533,
        "fire": 10939,
        "cold": 11055,
        "lightning": 10939,
        "chaos": 4734
      },
      "resists": {
        "fire": 75,
        "cold": 75,
        "lightning": 75,
        "chaos": 36
      },
      "budget": "League Start (~1-2 Div)"
    },
    "v2": {
      "grades": {
        "leveling_curve": 6.9,
        "map_clear_qol": 6.6,
        "sustained_boss_dps": 7.2,
        "survivability_recovery": 6.8,
        "budget_progression": 7.1,
        "pob2_accuracy": 8.0,
        "overall": 7.1
      },
      "sustainedDps": 86144.8,
      "burstDps": 86144.8,
      "life": 2807,
      "es": 0,
      "maxHits": {
        "phys": 4200,
        "fire": 11834,
        "cold": 11970,
        "lightning": 11834,
        "chaos": 11228
      },
      "resists": {
        "fire": 79,
        "cold": 79,
        "lightning": 79,
        "chaos": 75
      },
      "budget": "Mid Endgame (~12-18 Div)"
    },
    "v3": {
      "grades": {
        "leveling_curve": 7.5,
        "map_clear_qol": 7.0,
        "sustained_boss_dps": 7.8,
        "survivability_recovery": 7.8,
        "budget_progression": 6.8,
        "pob2_accuracy": 8.1,
        "overall": 7.5
      },
      "sustainedDps": 155648.7,
      "burstDps": 155648.7,
      "life": 3739,
      "es": 0,
      "maxHits": {
        "phys": 5643,
        "fire": 19080,
        "cold": 19238,
        "lightning": 19080,
        "chaos": 14956
      },
      "resists": {
        "fire": 83,
        "cold": 83,
        "lightning": 83,
        "chaos": 75
      },
      "budget": "High Endgame (~35-50 Div)"
    }
  }
}
```
