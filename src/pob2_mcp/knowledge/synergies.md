# PoE2 Cross-Skill Synergies & Combo Engine

Path of Exile 2 builds are multi-skill state machines rather than isolated one-button skills.
Use `inspect_skill`, `find_synergies`, `audit_spirit_and_slots`, `audit_mechanics` and
`suggest_weapon_swap` before editing socket groups, passives or weapon swaps against PoB2 v0.26.0.

## Multi-Skill State Machines & Ground-Truth Producers

### Knight mapping and isolated bosses

- **Mapping.** Rending Dash grants Frenzy Charges on kills. Pin lets physical hits build Pin
  and prevents Stun buildup from that skill. Combat Frenzy grants a charge on Pin, Freeze or
  Electrocute subject to its cooldown. Charge Profusion II adds chances for an extra charge
  and a random charge. Resonance redirects Frenzy gains to Power Charges.
- **Isolated boss.** Exclude kill charges. On WS1 only, hold Bloodied Blade for Ready Stance.
  To enter Blood Stance, spend a Frenzy Charge or hit a Parried enemy and consume Parried.
  Verify stance retention on swap. WS2 Perforate from Ready Stance skips to the Final Strike.
  Ancestral Crescendo boosts that strike. Blood Stance adds a Blood Nova on the first drill hit per enemy.
- **Armour.** Shattering Parry breaks Armour when Parried is inflicted. Check for a full break.
  Exploit Weakness consumes Fully Broken Armour for more damage. The linked hit cannot break
  Armour and must not already consume Broken Armour.
- **Bleeding.** Count the strongest bleed by default. Use Bloodthirst on a hitting melee attack
  such as Perforate for Rage against Bleeding enemies. Berserk strengthens Rage and can drain Life.
  At maximum Glory, Sandblast creates a Sand Disk without granting Sand Stance. Haemocrystals
  triggers on a self-used attack hitting a Bleeding enemy and prevents that attack from inflicting
  Bleeding. Its damage depends on remaining bleed damage. The description specifies no consumption.
- **Summon Squire.** Try a sword and 5 shared sockets. Use Romira's Requital on Summon Squire.
  Socket Perforate with Ancestral Crescendo for an Ancestrally Boosted Final Strike, Deep Cuts II
  for less damage but stronger Bleeding, and Open Wound II for longer Bleeding that increases
  Physical damage taken from all sources while it lasts. Check attributes, support compatibility
  and Squire skill use in game. Alternatively, equip a mace for Leap Slam. Romira's Requital
  redirects part of hit damage to a damageable companion, lowers its maximum Life and recoups
  some redirected damage as Life for you. Meat Shield II reduces minion damage taken and dealt.
  Uruk's Smelting needs the supported skill to fully break Armour for its capped permanent effect.

### Other combinations

Model every combo as **producer -> state -> consumer/payoff**, plus parallel buffs and debuffs:
- **Charges, stances, blind & armour break**: Pin/Freeze/Electrocute -> `Combat Frenzy` (+ `Resonance` for Power Charges). True stance producers require `EntersReadiedStance`: `Gladiator's Prowess` (Blood + Sand Stance on Frenzy Charge), `Sand Scour` (100% Blind + Sand Stance), and `Bloodied Blade` (Blood Stance). `Sandblast` creates Glory Sand Disks ONLY (never Sand Stance or Bleed). `Perforate` and `Sword Slash` consume stances rather than entering them. True Armour Break producers include `Eroding Sands` (on Sand Disk skills), `Breaking Pin` (on Pin skills), and `Shattering Parry` (on `Parry`); `Armour Demolisher I/II` and `Uruk's Smelting` scale Armour Break locally rather than producing it, and `Exploit Weakness` consumes Broken Armour only.
- **Ailment & hazard detonators**: `Rolling Slam`/`Leap Slam` (`Brink I`/`Brink II`) -> `Boneshatter`; `Shield Wall` -> 0-CD Warcries; `Gas`/`Oil`/`Explosive Grenade` -> `Explosive Shot`; `Permafrost Bolts` -> `Fragmentation Rounds`; `Galvanic Rounds` -> `Shockburst Shards`; `Contagion` + `Essence Drain` + `Despair` (`Decaying Hex`) -> `Dark Effigy`.
- **Elemental & ground multipliers**: `Flame Wall` + projectiles, `Orb of Storms` / `Lightning Rod` + Lightning hits, `Frost Bomb` + Cold payoffs, `Tempest Bell` + Quarterstaff strikes, `Thunderstorm` + Plant/Elemental skills.

**Never strip non-DPS-bar enabler supports** (`Pin`, `Charge Profusion II`, `Ancestral Crescendo`,
`Haemocrystals`, `Eroding Sands`, `Breaking Pin`, `Shattering Parry`, `Exploit Weakness`, `Bloodthirst`,
`Blinding Potency`, `Brink I`/`Brink II`, `Corrosion`, `Decaying Hex`, `Muster`, `Commandment`) simply
because single-skill sheet DPS does not rise. When updating skills via `assemble_build`, pass
`gems.preserveSecondary=true`, `gems.addGroups=[...]`, or Meta `socketedSkills` so secondary links stay intact.

## Meta 5-Socket Ceiling, Bare Granted Skills & Post-Edit Orphan Audits

- **Meta 5-socket shared ceiling**: Every PoB2 Meta skill (`Summon Squire`, `Cast on Critical`,
  `Cast on Elemental Ailment`, `Blasphemy`, `Spellslinger`, `Called Shots`, `Hand of Chayula`, etc.)
  shares **5 sockets** across socketed active skills and supports (`len(socketedSkills) + len(supports) <= 5`,
  `<= 6` total gems including the base Meta gem). Socket companion/trigger actives inside the Meta group via
  `Group.socketedSkills` in `assemble_build` instead of burning an extra player skill slot.
- **Bare weapon/item/tree-granted skills**: Usable non-Meta granted skills left at 0 supports (`Sword Slash`,
  `Parry`, `Mace Strike`, `Bow Shot`, `Sigil of Power`, `Manifest Weapon`) accept free 0-Spirit utility or
  damage supports. `audit_mechanics` and `audit_spirit_and_slots` flag them under `bareGrantedSkills` with
  live PoB2-compatible suggestions (skipping `Explode`, `Thorns`, `noSupports`, and passive Sceptre auras).
- **Post-edit orphan checks (`audit_mechanics` & `editImpact`)**: Every `assemble_build` and `what_if`
  returns `editImpact` (lost producers, newly orphaned passives/supports/consumers, resolved orphans) and
  `mechanicAudit`. `damage_audit`, `combat_report`, `audit_spirit_and_slots`, and `build_advice(intent="improve")`
  also surface `mechanicAudit` to catch unmet `unlockConstraint` prerequisites, dead mechanic passives
  (including passive Block nodes at 0% passive block even with Dual-Sword `Parry`), orphaned local-scaler or
  consumer supports, and dead combat config flags before exporting.

## Spirit Budget, 9-Slot Cap & Lineage Supports

- **Campaign Spirit**: 100 base total (Act 1 +30, Act 3 +30, Interlude 3 +40) before gear, Sceptres,
  or ascendancy rules (`A Solid Plan` 50% less persistent reservation, `Tribute to Utula` +30% Spirit,
  `Sacred Flow` +40 per empty Charm capped at +120 via `CharmLimit = 3`, `Lead me through Grace...`,
  `Beidat's Will`).
- **Active skill slots**: Base **9** slots (`+1` per Unset Ring, `+2` Gemling Legionnaire `Gem Studded`).
  Item- and tree-granted skills (`fromItem`/`fromTree`, e.g., `Sigil of Power`, `Summon Squire`,
  `Called Shots`, `Life Remnants`, `Blood Boil`, Djinn commands, `Align Fate`, `Apocalypse`) do
  **not** consume active skill slots.
- **Lineage supports (`MaxLineageCount = 1`)**: Pass `include_lineage=true` to `gems_supports` to
  inspect Lineage supports (`Dialla's Desire`, `Uruk's Smelting`, `Romira's Requital`, etc.). Each
  Lineage support name may be equipped at most **once** across the entire build.

## Three Utility Gem-Level & Quality Rules

1. **Low-Level + 20% Quality Off-Attribute Utility Tech**:
   Park off-attribute buffs and trigger enablers (`Combat Frenzy`, `Wind Dancer`, `Orb of Storms`,
   `Blink`, `Flame Wall` as a trigger/SRS battery, `Profane Ritual`, utility Marks, off-attribute
   Heralds) at the highest attribute-safe low level (typically **L10–12**) with **20% quality**.
   For example, keeping `Combat Frenzy` at L10–12 + 20q preserves `+10%` chance for an extra charge without
   demanding 157 Dex alongside Lv20 `Berserk`'s 157 Str.
2. **L18 + 20% Quality Endgame Cap Floor (`enemy_level >= 79`)**:
   Never down-level **Curses** (`Elemental Weakness`, `Despair`, `Vulnerability`, `Temporal Chains`),
   **`Frost Bomb`**, or **`Thunderstorm`** below **L18** in T15+ maps. Lower gem levels carry an enemy
   target-level cap that blocks application on level 79+ bosses; L18 + 20q removes the cap (`0` uncapped
   on Curses, `100` on `Frost Bomb`) while avoiding L19–20 Mana/INT spikes.
3. **Max-Level (L20+) Persistent Skeletal Minions**:
   Never down-level persistent Skeletal Minions (`Skeletal Arsonist`, `Skeletal Reaver`, `Skeletal Sniper`,
   `Skeletal Frost/Storm Mage`). Reservation drops **60–67%** from L1 (90 Spirit) to L20 (30 Spirit),
   critical for summoners and Abyssal Lich `Umbral Well`.

## Weapon Set 1 / 2 / 3 Swap Planning

- **Passive budgets**: 24 standard weapon-set points, **30** across 3 sets for Master at Arms
  (`Manifold Master`), and **100** for Witchhunter (`Weapon Master`). Keystones, Jewel Sockets and
  ascendancy nodes remain global (weapon set 0).
- **Role split**: Use WS1 for map clear, mobility, Parry/Pin/charge generation and persistent Spirit
  buffs; use WS2 for boss payoff bursts, Warcry/Banner windows or Chiming Staff `Sigil of Power`
  (0 skill slots) + L18 Curse/Exposure; use WS3 (Master at Arms) for Banner/Parry/Curse utility.
- **Swap traps**: Always verify every set with `suggest_weapon_swap` for **Attribute Brick Traps**
  (requirements met on WS1 but failing on WS2/WS3) and **Spirit Drop Traps** (swapping off a Sceptre
  drops Spirit below reserved — lock persistent buffs to `weaponSets=[1]`).

## PoB2 v0.26.0 Calculation Blind Spots

Use `bleed_report(group=1, weapon_set=2, applications=[1, 4], hits_per_cycle=2, cycle_seconds=10)`
to compare the imported main skill with Perforate Drill. Choose the actual group and weapon set.
`nativeDrill` preserves the imported count override. `automatic` assumes continuous contact at
the gem's hit frequency. The isolated comparison follows upstream PoB fe64d19f for the attack,
melee and area flags, two-handed area bonus and Readied quality. Drill already has 400% more
bleed magnitude. Its hits do not receive the separate Final Strike's Ancestral Crescendo bonus.

The estimate assumes each specified hit applies bleed. It weights PoB's strongest bleed by time
at each live application count, including gaps. Use `landed_interval` instead for regular applications.
Check hit chance, bleed chance, contact and resources separately. Set `uses_per_cycle` for mana cost.
Only set `blood_stance_within_8s` after entering Blood Stance within eight seconds with Champion
of Theopolis allocated. This models the [Champion buff](https://poe2db.tw/us/Champion_of_Theopolis)
for the entire comparison. Ready alone does not establish that buff.
For a snapshot within [Master of the Arena](https://poe2db.tw/us/Master_of_the_Arena)'s
20 seconds, set `master_of_the_arena` alone with both Champion nodes and Master allocated.
Its 15% faster bleeds, 15% increased skill speed and 30% increased Armour and Evasion replace
both Champions. The report does not predict buff uptime.

Always inspect `blindSpots` from `inspect_skill`, `find_synergies`, `damage_audit` and `combat_report`:
- **Empty `baseFlags = {}`**: Skills such as `Perforate`, `Bloodied Blade`, `Rending Dash`, `Sandblast`,
  `Summon Squire`, `War Banner`, `Mana Tempest`, `Cast on Elemental Ailment`, `Pain Offering`,
  `Herald of Plague`, `Plague Bearer` and `Tame Beast` report 0 or incomplete native DPS in PoB2 v0.26.0.
- **Multi-`statSet` skills**: `Perforate`, `Storm Lance`, `Gas Grenade`, `Blood Hunt`, `Tempest Bell`
  and `Flame Wall` split mechanics across multiple stat sets; never judge them on StatSet 1 alone.
- **Unmapped mods**: `unmappedPassives`, `unmappedItemMods` and `unmappedSkillStats` receive zero PoB2
  credit; report those gaps explicitly alongside verified numbers.
