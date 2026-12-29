# Gauntlet errata

Use these notes alongside the [scoreboard](SCOREBOARD.md). The [ledger](ledger.json) retains the published scores and measurements. Where an XML preview and a report disagree, compare the same loadout, weapon set and enemy before using either value.

## Fire Trap timing

The [Infiltrator report](builds/shadow/infiltrator/fire_trap_detonator_ward_report.md) gives an endgame example. These are the paired timings from the [saved build](builds/shadow/infiltrator/fire_trap_detonator_ward.xml) in PoB2 v0.26.0, weapon set 1. The automatic combat report used mapping through L65, boss at L75–80 and pinnacle at L90.

| Level | Ignite duration (s) | Throw cooldown (s) |
| ---: | ---: | ---: |
| 25 | 5.000 | 5.217 |
| 45 | 5.000 | 3.922 |
| 65 | 4.500 | 3.822 |
| 75 | 5.400 | 3.822 |
| 80 | 4.154 | 3.822 |
| 90 | 4.154 | 3.797 |

Only L25 has a shorter ignite than the interval between recovered throws. Longer duration alone cannot establish continuous uptime. The paired estimate divides hit damage by the throw cooldown and adds the engine’s ignite DPS. The engine uses the faster detonation rate when estimating ignite chance, active stacks and the strongest ignite. A duration multiplier alone cannot reconcile the two rates. Read the published totals as estimates.

## Arithmetic and resource limits

| Build | How to read the figures |
| --- | --- |
| [Plant Oracle](builds/druid/oracle/unseen_path_inevitable_crit_plant_oracle.xml) | Combined DPS already includes the DoT. Hit DPS of 111,113.35 plus 9,992.30 DoT gives 121,105.65. Bleed (9,985.26) and ignite (7.04) make up that DoT. |
| [Ice Shot Ritualist](builds/huntress/ritualist/ice_shot_three_ring_crit_ritualist_report.md) | Evasion increased from 10,566 to 11,381 (+815, or 7.71%). Evade chance rose from 53% to 55% (+2 percentage points). |
| [Primal Strikes](builds/huntress/spirit_walker/primal_strikes_idolatry_buckler_spirit_walker_report.md) | Each elemental resistance rose from 76% to 77% (+1 point). Chaos rose from 0% to 75% (+75 points). The buckler’s +2% maximum elemental resistance is an item modifier. |
| [Stampede](builds/warrior/titan/giants_blood_stampede_bastion_report.md) | Armour rose from 15,816 to 25,004 (+9,188). Pinnacle physical damage reduction rose from 61% to 81% (+20 points). Block stayed at 52%. |
| [Ice Strike](builds/monk/invoker/ice_strike_sunder_grace_invoker.xml) and [Tempest Flurry](builds/monk/invoker/hollow_palm_tempest_flurry_coc_invoker.xml) | Grace contributes 141 Spirit, from 1,603 evasion divided by 20 and 488 ES divided by 8, each rounded down. Quest rewards add 100. Reserving 210 or 223 leaves 31 or 18 respectively. |
| [Tempest Flurry](builds/monk/invoker/hollow_palm_tempest_flurry_coc_invoker_report.md) | At 338.6 damage per pulse, 1,693.2 DPS implies about five pulses/s. At 0.592 triggers/s, one pulse per trigger would give 200.45 DPS. Actual pulse overlap remains unmeasured. |
| [Lightning Arrow](builds/ranger/deadeye/lightning_arrow_tailwind_far_shot_deadeye_report.md) | Treat the ten-stack figures (156,827.6 and 188,511.6 DPS) as conditional burst. At 3.089 attacks/s and 62 mana each, demand is 191.52/s against 177.0/s recovery, a deficit of 14.52/s. |
| [Blade of Night V2](builds/shadow/assassin/blade_of_night_crit_assassin_report.md) | Passive recovery covers 125.4 ÷ 162.4 = 77.2% of mana demand. The deficit is 37.0/s. |
| [Mortar Cannon](builds/mercenary/gemling_legionnaire/mortar_cannon_thaumaturgy_implants_gemling_report.md) | Three summons every 12.01 s at 76 mana each cost 18.98/s, leaving 33.02/s of 52. At 54 each they cost 13.49/s. Confirm the summoning cost before relying on either budget. |
| [Exsanguinate V1](builds/witch/blood_mage/exsanguinate_blood_barbs_blood_mage_report.md) | The historical 17,278.8 DPS is a burst figure. Passive life recovery of 37.1/s against 738.8/s cost leaves a 701.7/s deficit. A sustained figure requires a replay. |

## Checkpoint and equipment notes

- [Icestorm](builds/sorceress/stormweaver/icestorm_tempest_caller_stormweaver.xml) has 55% exposure at L75, 57% at L80 and 58% at L90. The L75 entry of 85.4k belongs with 55%.
- [Sunder Warbringer](builds/warrior/warbringer/ancestral_sunder_totem_warbringer.xml) uses separate Sunder and Shockwave Totem groups at L45. The first Ancestral Warrior Totem group linked to Sunder appears at L65.
- Both Tactician builds, [Ballista](builds/mercenary/tactician/artillery_siege_ballista_pin_tactician.xml) and [Supporting Fire](builds/mercenary/tactician/solid_plan_supporting_fire_aura_tactician.xml), link Rapid Attacks I to Default Attack from L1. Maim starts at L45.
- [Arc Infernalist](builds/witch/infernalist/demon_form_archmage_arc_infernalist.xml) has two Tacati runes at L65, in gloves #37 and boots #38, and one each at L75, L80 and L90. The duplicate alone does not establish an illegal loadout.
- [Lightning Spear](builds/huntress/amazon/lightning_spear_accuracy_crit_amazon_report.md) reports 30.47% crit. Perfect Vision supplies +150 accuracy. The rune’s extra point of attack crit requires Bonded, so the reported figure alone cannot establish that contribution.
- The [Shaman export](builds/druid/shaman/druidic_champion_elemental_caster_shaman.xml) assigns level-80 armour at L65 and five level-80 items at L75. Across nine builds, 18 equipped slots exceed the checkpoint level. Check required character level before following the gear lists.
- [Brinerot](builds/duelist/master_at_arms/brinerot_cyclone_charged_slash.xml) illustrates an early quest-reward issue. At L1, L25 and L45, available quest Spirit is at most 0, 30 and 60. Removing future rewards alone would change the reported free Spirit from 100, 40 and 13 to 0, −30 and −27. These are budget checks before changing reservations.

## Saved data that needs verification

- [Thunderstorm](builds/druid/shaman/druidic_champion_elemental_caster_shaman.xml) saves −49 free Spirit while its [L90 table](builds/druid/shaman/druidic_champion_elemental_caster_shaman_report.md) gives 220 − 169 = 51. Six builds have negative free Spirit in their previews. A preview’s combined DPS and a report’s sustained DPS measure different quantities.
- [Charged Slash](builds/duelist/knight/charged_slash_bastion.xml) saves 9,831 armour against 10,362 reported. [Cyclone](builds/duelist/knight/cyclone_vaal_honourbound.xml) saves 6,160 against 6,962. [Brinerot](builds/duelist/master_at_arms/brinerot_cyclone_charged_slash.xml) and [Perforate](builds/duelist/master_at_arms/perforate_blood_loss_bleed.xml) each save 23 free Spirit against 83 and 58 respectively. [Viper Strike](builds/shadow/assassin/viper_strike_poison_assassin.xml) saves 13,571 evasion against 14,286.
- [Ice Shot Ritualist](builds/huntress/ritualist/ice_shot_three_ring_crit_ritualist.xml) saves 65 Life and a physical maximum hit of 65. The ledger gives 2,501 and 5,664. All four active selectors already point to set 7. Check the reloaded stats before using the preview.
- [Perforate](builds/duelist/master_at_arms/perforate_blood_loss_bleed.xml) pairs `DefianceBannerReservationPlayer` with `ScavengedPlating` at L45–90. The matching variant ID is `DefianceBanner`.
- [Viper Strike](builds/shadow/assassin/viper_strike_poison_assassin.xml) references jewels #71, #90 and #109 at node 31683 at L75, L80 and L90. The allocation lists omit that node. Confirm socket allocation before counting jewel benefits, including similar references in [Cobra Lash](builds/shadow/infiltrator/cobra_lash_spectral_impale.xml) and [Fire Trap](builds/shadow/infiltrator/fire_trap_detonator_ward.xml).
- In [Blackflame](builds/sorceress/chronomancer/blackflame_fireball_phased_recoup_chronomancer.xml), [Comet](builds/sorceress/chronomancer/comet_time_freeze_chronomancer.xml), [Djinn](builds/sorceress/disciple_of_varashta/djinn_kelari_brute_bastion_varashta.xml) and [Exsanguinate](builds/witch/blood_mage/exsanguinate_blood_barbs_blood_mage.xml), 23 normal charm entries and two Attuned Wands list zero implicits. Verify the charm triggers and Mana Drain grants on reload.

The scoreboard’s numerical sustained boss DPS bands leave 8.0–8.4 unspecified. Five published grades fall in that range. The bands alone cannot reproduce those grades.
