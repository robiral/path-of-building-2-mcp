# PoE2 Cross-Skill Synergies & Combo Engine

Path of Exile 2 builds are multi-skill state machines rather than isolated one-button skills.
Use `inspect_skill`, `find_synergies`, `audit_spirit_and_slots` and `suggest_weapon_swap`
before editing socket groups, passives or weapon swaps against PoB2 v0.26.0.

## Multi-Skill State Machines & Protected Enablers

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

- **Ailment & hazard detonators**: `Rolling Slam`/`Leap Slam` (`Brink I`/`Brink II`) -> `Boneshatter`; `Shield Wall` -> 0-CD Warcries; `Gas`/`Oil`/`Explosive Grenade` -> `Explosive Shot`; `Permafrost Bolts` -> `Fragmentation Rounds`; `Galvanic Rounds` -> `Shockburst Shards`; `Contagion` + `Essence Drain` + `Despair` (`Decaying Hex`) -> `Dark Effigy`.
- **Elemental & ground multipliers**: `Flame Wall` + projectiles, `Orb of Storms` / `Lightning Rod` + Lightning hits, `Frost Bomb` + Cold payoffs, `Tempest Bell` + Quarterstaff strikes, `Thunderstorm` + Plant/Elemental skills.

**Never strip non-DPS-bar enabler supports** (`Pin`, `Charge Profusion II`, `Ancestral Crescendo`,
`Haemocrystals`, `Shattering Parry`, `Exploit Weakness`, `Bloodthirst`, `Brink I`/`Brink II`,
`Corrosion`, `Decaying Hex`, `Muster`, `Commandment`) simply because single-skill sheet DPS does
not rise. When updating skills via `assemble_build`, pass `gems.preserveSecondary=true` or
`gems.addGroups=[...]` so secondary enabler and aura groups remain intact.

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

Always inspect `blindSpots` from `inspect_skill`, `find_synergies`, `damage_audit` and `combat_report`:
- **Empty `baseFlags = {}`**: Skills such as `Perforate`, `Bloodied Blade`, `Rending Dash`, `Sandblast`,
  `Summon Squire`, `War Banner`, `Mana Tempest`, `Cast on Elemental Ailment`, `Pain Offering`,
  `Herald of Plague`, `Plague Bearer` and `Tame Beast` report 0 or incomplete native DPS in PoB2 v0.26.0.
- **Multi-`statSet` skills**: `Perforate`, `Storm Lance`, `Gas Grenade`, `Blood Hunt`, `Tempest Bell`
  and `Flame Wall` split mechanics across multiple stat sets; never judge them on StatSet 1 alone.
- **Unmapped mods**: `unmappedPassives`, `unmappedItemMods` and `unmappedSkillStats` receive zero PoB2
  credit; report those gaps explicitly alongside verified numbers.
