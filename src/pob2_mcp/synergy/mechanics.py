"""Deterministic PoE2 1.0 skill mechanics classifier and synergy package helpers."""

from __future__ import annotations

import re
from typing import Any


def enabler(skill: str, supports: tuple[str, ...] | list[str] = (), role: str = "enabler", note: str = "") -> dict[str, Any]:
    """Build a structured parallel enabler entry for a synergy package."""
    return {"skill": skill, "supports": list(supports), "role": role, "note": note}


def protected(support: str, on_skill: str, reason: str) -> dict[str, str]:
    """Build a protected non-DPS-bar enabler support record."""
    return {"support": support, "onSkill": on_skill, "reason": reason}


def spirit_item(
    skill: str, spirit: int = 30, supports: tuple[str, ...] | list[str] = (), level_note: str = "", note: str = ""
) -> dict[str, Any]:
    """Build a structured persistent Spirit aura/buff recommendation."""
    return {"skill": skill, "spirit": spirit, "supports": list(supports), "levelNote": level_note, "note": note}


def pkg(
    id: str, ascendancies: list[str] | tuple[str, ...], classes: list[str] | tuple[str, ...],
    skills: list[str] | tuple[str, ...], tags: list[str] | tuple[str, ...], title: str,
    clear_loop: list[str] | tuple[str, ...], boss_loop: list[str] | tuple[str, ...],
    parallel_enablers: list[dict[str, Any]] | tuple[dict[str, Any], ...] = (),
    protected_supports: list[dict[str, str]] | tuple[dict[str, str], ...] = (),
    spirit_stack: list[dict[str, Any]] | tuple[dict[str, Any], ...] = (),
    companion_and_unique_kits: list[str] | tuple[str, ...] = (),
    weapon_set_hints: list[str] | tuple[str, ...] = (),
    anti_synergies: list[str] | tuple[str, ...] = (),
    notes: list[str] | tuple[str, ...] = (),
) -> dict[str, Any]:
    """Construct a normalized PoE2 1.0 synergy package dict."""
    return {
        "id": id, "ascendancies": list(ascendancies), "classes": list(classes),
        "skills": list(skills), "tags": [t.lower() for t in tags], "title": title,
        "clearLoop": list(clear_loop), "bossLoop": list(boss_loop),
        "parallelEnablers": list(parallel_enablers), "protectedSupports": list(protected_supports),
        "spiritStack": list(spirit_stack), "companionAndUniqueKits": list(companion_and_unique_kits),
        "weaponSetHints": list(weapon_set_hints), "antiSynergies": list(anti_synergies), "notes": list(notes),
    }


_STATE_RULES: tuple[tuple[str, tuple[str, ...], tuple[str, ...], tuple[str, ...], tuple[str, ...]], ...] = (
    ("frenzy_charge", (), ("SkillConsumesFrenzyChargesOnUse",), (r"(?:gain\w*|grant\w*)\s+(?:\w+\s+){0,2}frenzy charge", r"skill_grant_x_frenzy_charges", r"combat frenzy", r"sniper's mark", r"frenzy_charge_per_rage_consumed"), (r"(?:consum\w*|expend\w*|spend\w*)\s+(?:\w+\s+){0,2}frenzy", r"charge regulation")),
    ("power_charge", (), ("SkillConsumesPowerChargesOnUse",), (r"(?:gain\w*|grant\w*)\s+(?:\w+\s+){0,2}power charge", r"profane ritual", r"killing palm", r"power charge\w*\s+on ", r"unwilling offering"), (r"(?:consum\w*|expend\w*)\s+(?:\w+\s+){0,2}power charge", r"charged staff", r"falling thunder", r"flicker strike", r"charge regulation")),
    ("endurance_charge", (), ("SkillConsumesEnduranceChargesOnUse",), (r"(?:gain\w*|grant\w*)\s+(?:\w+\s+){0,2}endurance charge", r"skill_grant_x_endurance_charges", r"endurance charge\w*\s+on "), (r"(?:consum\w*|expend\w*)\s+(?:\w+\s+){0,2}endurance", r"active_skill_requires_x_endurance_charges", r"charge regulation")),
    ("rage", (), ("ConsumesRage",), (r"(?:gain\w*|generat\w*|grant\w*)\s+(?:\w+\s+){0,3}\brage\b", r"rage_on_hit", r"gain_x_rage", r"grant_x_rage", r"rage_regeneration", r"\bmaul\b", r"\bbloodthirst\b", r"raging cry"), (r"(?:consum\w*|spend\w*)\s+(?:\w+\s+){0,4}\brage\b", r"per_rage_consumed", r"\bberserk\b", r"walking calamity")),
    ("glory", ("CanGainGlory",), (), (r"(?:gain\w*|build\w*|generat\w*)\s+(?:\w+\s+){0,2}\bglory\b", r"generates_.*_glory", r"\bglory\b\s+per", r"war banner", r"dread banner", r"defiance banner"), (r"(?:consum\w*|requires|using|maximum)\s+(?:\w+\s+){0,2}\bglory\b", r"active_skill_requires_x_glory", r"hammer of the gods", r"ancestral cry", r"\bapocalypse\b", r"walking calamity", r"liberator's chariot", r"\bsandblast\b", r"war banner", r"dread banner", r"defiance banner")),
    ("valour", (), (), (r"(?:gain\w*|generat\w*)\s+(?:\w+\s+){0,2}\bvalour\b", r"honourbound"), (r"consum\w*\s+(?:\w+\s+){0,2}\bvalour\b", r"consumes_x_valour", r"honourbound")),
    ("combo", (), ("ComboStacking",), (r"(?:build\w*|gain\w*)\s+(?:\w+\s+){0,2}\bcombo\b",), (r"combo_stack", r"required_number_of_combo", r"consum\w*\s+(?:\w+\s+){0,2}\bcombo\b", r"tempest bell", r"mantra of destruction")),
    ("darkness", (), (), (r"gain\w*\s+(?:\w+\s+){0,2}\bdarkness\b", r"blade of night", r"grim bargain", r"cloak of darkness", r"grasp of darkness"), (r"consum\w*\s+(?:\w+\s+){0,2}\bdarkness\b", r"\beclipse\b", r"per\s+\bdarkness\b")),
    ("ready_stance", ("EntersReadiedStance",), ("ReadiedSkill",), (), (r"from_readied_stance", r"from readied stance", r"maintains_readied_stance")),
    ("blood_stance", (), ("ConsumesCoating",), (r"blood\s+(?:and\s+sand\s+)?stance",), (r"blood_coated_", r"(?:in|from)\s+blood stance", r"consumes_coating")),
    ("sand_stance", (), ("ConsumesCoating",), (r"sand\s+stance", r"sand\s+disk"), (r"sand_coated_", r"(?:in|from)\s+sand stance", r"consumes_coating")),
    ("sand_disk", ("CreatesSandDisk",), (), (r"is_sand_disk_stat_set",), (r"detonat\w*\s+(?:\w+\s+){0,2}sand\s+disk",)),
    ("blind", (), (), (r"chance_to_blind_on_hit", r"blind_on_hit", r"\bblind(?:s|ing)?\s+(?:enemies|targets|on hit)", r"flash grenade", r"surprise attack"), (r"blinded\s+(?:enem|target)", r"vs_blinded_enemies", r"a_blinded_enemy", r"\bblindside\b", r"sand and death")),
    ("parried", ("AppliesParried",), ("SkillConsumesParried",), (r"base_skill_applies_parry",), (r"consume_parried", r"parried target", r"parried enem", r"when_applying_parry")),
    ("pin", (), (), (r"support_pin_physical_damage_can_pin", r"pin buildup", r"pinning\s+(?:enem|target)", r"siege cascade", r"\bentangle\b"), (r"pinned enem", r"pinned_enemies", r"targets pinned", r"against pinned", r"breaking pin", r"combat frenzy")),
    ("heavy_stun", (), (), (r"\bcrushing_blow\b", r"heavy stun(?:ning)?\s+(?:them|enemies|targets)", r"will heavy stun", r"cause a heavy stun", r"heavily stun\b", r"significant stun buildup", r"seismic cry"), (r"heavily stunned", r"currently heavy stunned", r"against heavy.?stunned", r"per_heavy_stun", r"hammer of the gods")),
    ("primed_stun", (), (), (r"\bbrink\b", r"cannot_cause_stun_but_allow_stun_buildup", r"cannot themselves heavy stun"), (r"primed for\s+(?:heavy\s+)?stun", r"\bcrushing_blow\b", r"\bboneshatter\b")),
    ("freeze", (), ("SkillConsumesFreeze",), (r"\bfreezes?\b", r"\bfreezing\b", r"permafrost", r"ice strike", r"shattering palm", r"chaotic freeze"), (r"consum\w*\s+(?:\w+\s+){0,2}freeze", r"frozen enem", r"shatter\w*\s+(?:\w+\s+){0,2}frozen", r"fragmentation rounds", r"glacial cascade", r"combat frenzy", r"cast on elemental ailment", r"cast_on_freeze", r"\bsnap\b")),
    ("shock", (), ("SkillConsumesShock",), (r"\bshock\b", r"\bshocking\b", r"galvanic", r"voltaic", r"plasma blast", r"orb of storms", r"lightning arrow", r"\bspark\b"), (r"consum\w*\s+(?:\w+\s+){0,2}\bshock\b", r"shocked enem", r"shockburst", r"lightning conduit", r"cast on elemental ailment", r"cast_on_shock")),
    ("electrocute", (), (), (r"\belectrocut\w+",), (r"electrocuted enem", r"combat frenzy")),
    ("ignite", (), ("SkillConsumesIgnite",), (r"\bignites?\b", r"\bigniting\b", r"flame wall", r"infernal cry", r"incinerate", r"firestorm", r"oil grenade", r"temper weapon"), (r"consum\w*\s+(?:\w+\s+){0,2}\bignite\b", r"ignited enem", r"cast on elemental ailment", r"cast_on_ignite")),
    ("bleed", (), ("SkillConsumesBleeding",), (r"inflict\w*\s+bleeding", r"caus\w*\s+bleeding", r"attacks_inflict_bleeding_on_hit", r"base_chance_to_inflict_bleeding", r"aggravat\w*\s+bleed", r"\bperforate\b", r"\brake\b", r"exsanguinate", r"blood boil"), (r"bleeding enem", r"bleeding target", r"while_bleeding", r"blood_loss", r"blood loss", r"blood hunt", r"haemocrystals", r"open wound", r"bloodthirst", r"herald of blood")),
    ("poison", (), (), (r"burst of poison", r"inflict\w*\s+(?:\w+\s+)?poison", r"poisons_without_hit", r"\bpoisoning\b", r"gas arrow", r"gas grenade", r"viper strike", r"toxic growth", r"poisonburst"), (r"poisoned enem", r"consum\w*\s+(?:\w+\s+){0,2}poison", r"plague bearer", r"toxic growth", r"acidic concoction", r"herald of plague", r"\bcorrosion\b")),
    ("necrotic_poison", (), (), (r"necrotic poison", r"acidic concoction"), (r"necrotic poison", r"dark effigy")),
    ("armour_break", (), ("ConsumesFullyBrokenArmour",), (r"(?<!fully\s)\bbreak(?:s|ing)?\s+(?:target\s+)?armour", r"armour broken when hit", r"break_x_armour", r"x_armour_break", r"armour_break_for_%", r"armour piercing", r"armour breaker", r"\bcorrosion\b", r"rending apex", r"eroding sands", r"breaking pin", r"shattering parry"), (r"fully broken armour", r"broken armour", r"consume_enemy_fully_broken_armour", r"high velocity rounds", r"\bsunder\b", r"exploit weakness")),
    ("impale", (), (), (r"\bimpales?\b", r"\bimpaling\b", r"ethereal knives", r"whirling blades"), (r"impaled enem", r"extract\w*\s+(?:\w+\s+){0,2}impale", r"maligaro's extraction")),
    ("wither", (), (), (r"\bwither\w*",), (r"\bwithered\b", r"essence drain", r"dark effigy", r"soulrend")),
    ("decay", (), (), (r"\bdecay\w*", r"herald of chayula"), (r"dark effigy", r"chaos\s+damage over time")),
    ("exposure", (), (), (r"\bexposure\b", r"frost bomb", r"infernal hound", r"ruzhan"), (r"exposed enem",)),
    ("curse", ("AppliesCurse",), (), (r"\bcurse\b", r"despair", r"elemental weakness", r"temporal chains", r"vulnerability", r"enfeeble", r"blasphemy"), (r"cursed enem", r"dark effigy", r"decaying hex")),
    ("mark", ("Mark",), (), (r"\bmark\b", r"sniper's mark", r"voltaic mark", r"assassin's mark", r"bloodhound's mark", r"freezing mark", r"called shots"), (r"marked enem", r"trigger\w*\s+(?:\w+\s+){0,2}mark", r"consum\w*\s+(?:\w+\s+){0,2}mark", r"spiral volley", r"\bsnipe\b")),
    ("fire_infusion", (), (), (r"fire.?infusion", r"living bomb"), (r"consumes_a_fire_infusion", r"fire.?infused", r"\bcomet\b", r"firestorm", r"ball lightning")),
    ("cold_infusion", (), (), (r"cold.?infusion", r"frost bomb"), (r"consumes_a_cold_infusion", r"cold.?infused", r"\bspark\b", r"ice nova")),
    ("lightning_infusion", (), (), (r"lightning.?infusion", r"orb of storms"), (r"consumes_a_lightning_infusion", r"lightning.?infused", r"\barc\b", r"ball lightning")),
    ("remnant", (), (), (r"\bremnant\b", r"life remnants", r"mana remnants", r"into the breach", r"siphon elements", r"grim feast"), (r"consum\w*\s+(?:\w+\s+){0,2}remnant", r"pick up\s+(?:\w+\s+){0,2}remnant", r"blood reservoir")),
    ("chilled_ground", (), (), (r"chilled.?ground", r"frostbolt", r"frost wall", r"frost bomb"), (r"chilled.?ground\s+burst", r"navira")),
    ("shocked_ground", (), (), (r"shocked.?ground", r"storm lance", r"thunderstorm", r"whirling slash"), (r"shocked.?ground\s+pick", r"\btwister\b")),
    ("ignited_ground", (), (), (r"ignited.?ground", r"oil grenade", r"flame wall"), (r"ignited.?ground\s+detonat", r"explosive shot")),
    ("jagged_ground", (), (), (r"jagged.?ground", r"earthquake", r"earthshatter"), (r"jagged.?ground\s+erupt", r"shockwave totem", r"seismic cry")),
    ("fissure", ("CreatesFissure",), (), (r"\bfissure\b", r"branching fissures", r"\bsunder\b", r"glacial cascade"), (r"erupt\w*\s+(?:\w+\s+){0,2}fissure", r"fissure\s+erupt", r"shockwave totem", r"seismic cry", r"infernal cry")),
    ("gas_cloud", (), (), (r"gas.?cloud", r"gas grenade", r"gas arrow", r"poison cloud"), (r"detonat\w*\s+(?:\w+\s+){0,2}gas", r"ignit\w*\s+(?:\w+\s+){0,2}gas", r"explosive shot", r"flame wall", r"explosive grenade")),
    ("bell", ("IsTempestBell",), (), (r"tempest bell", r"bell_hit_limit", r"hollow focus"), (r"strike\s+(?:\w+\s+){0,2}bell", r"ice strike", r"tempest flurry", r"storm wave", r"whirling assault")),
    ("orb_lightning", (), (), (r"orb of storms", r"lightning rod", r"lightning_rod"), (r"chains?\s+to\s+(?:\w+\s+){0,2}rod", r"lightning_rod", r"\bspark\b", r"\barc\b", r"lightning arrow")),
    ("flame_wall_proj", (), (), (r"flame wall", r"projectiles?\s+(?:\w+\s+){0,3}pass through"), (r"raging spirits", r"\bspark\b", r"lightning arrow", r"gas arrow")),
    ("companion_ally", ("CreatesCompanion",), (), (r"\bcompanion\b", r"summon squire", r"tame beast", r"wild protector", r"manifest weapon", r"infernal hound"), (r"allies in your presence", r"romira's requital", r"\bloyalty\b")),
    ("minion_offering", ("CreatesMinion",), (), (r"\bskeletal\b", r"raging spirits", r"\bunearth\b", r"\bskeleton\b"), (r"\boffering\b", r"pain offering", r"soul offering", r"bone offering", r"\bmuster\b")),
    ("corpse", (), (), (r"create\w*\s+(?:\w+\s+){0,2}corpse", r"\bunearth\b", r"spawn\w*\s+(?:\w+\s+){0,2}corpse"), (r"consum\w*\s+(?:\w+\s+){0,2}corpse", r"detonate dead", r"profane ritual", r"raise zombie")),
    ("stealth", (), (), (r"\bstealth\b", r"\bshroud\b", r"veil of night"), (r"from stealth", r"while in stealth", r"ethereal knives", r"\beclipse\b")),
    ("trap_hazard", ("ThrowsTrap", "TriggeredByTrap", "Hazard"), (), (r"\btrap\b", r"\bhazard\b", r"\bcaltrops\b", r"weaver's trap", r"dart traps"), (r"detonat\w*\s+(?:\w+\s+){0,2}trap", r"trigger\w*\s+(?:\w+\s+){0,2}trap", r"concussive trap")),
)

_STANCE_PRODUCER_TYPES = frozenset(("EntersReadiedStance",))
_REQ_TO_CONSUME: tuple[tuple[str, str], ...] = (("CreatesSandDisk", "sand_disk"), ("AppliesParried", "parried"))
_MECHANIC_SCALER_RULES: tuple[tuple[tuple[str, ...], tuple[str, ...]], ...] = (
    (("armour_break",), (r"armour_break_amount_\+%", r"on_fully_armour_breaking")),
    (("blind",), (r"blind_effect_\+%",)),
    (("bleed",), (r"damage_taken_while_bleeding_\+%", r"base_bleed_duration_\+%")),
    (("rage",), (r"rage_effect_\+%",)),
)

_NEGATIVE_STAT_GUARD: tuple[tuple[str, str], ...] = (
    ("never_freeze", "freeze"), ("cannot_freeze", "freeze"), ("cannot_break_armour", "armour_break"),
    ("base_cannot_apply_parried", "parried"), ("never_shock", "shock"), ("cannot_shock", "shock"),
    ("never_ignite", "ignite"), ("cannot_ignite", "ignite"), ("cannot_cause_bleeding", "bleed"),
    ("cannot_inflict_blind", "blind"), ("cannot_stun", "heavy_stun"),
    ("cannot_cause_stun_but_allow_stun_buildup", "heavy_stun"),
)
_DAMAGE_TYPES = frozenset(("fire", "cold", "lightning", "chaos", "physical"))

_PROTECTED_HINTS: tuple[tuple[str, str], ...] = (
    ("breaking pin", "Breaks enemy Armour on Hit against targets Pinned by supported skills"),
    ("pin", "Generates Pin buildup to feed Combat Frenzy / lockdown loops without adding sheet DPS"),
    ("charge profusion", "Scales GeneratesCharges skills for extra Frenzy/Power/Endurance charges"),
    ("brink", "Prevents accidental Heavy Stun so Boneshatter can trigger on Primed targets"),
    ("haemocrystals", "Triggers Bleed-consuming crystal bursts unmodeled on single-skill DPS bars"),
    ("ancestral crescendo", "Ancestrally Boosts combo Final Strike payoffs unmodeled in PoB2 single-skill DPS"),
    ("crescendo", "Repeats combo Final Strike payoffs twice in succession"),
    ("shattering parry", "Converts Parry into Armour Break setup for Exploit Weakness"),
    ("exploit weakness", "Consumes Fully Broken Armour for +40% more damage"),
    ("uruk's smelting", "Amplifies Armour Break by +70% more and adds permanent +5-20% Phys dmg taken on Full Break; requires an Armour Break source"),
    ("armour demolisher", "Amplifies Armour Break inflicted by supported skills; requires an Armour Break source"),
    ("eroding sands", "Causes Sand Disks (CreatesSandDisk skills) to Break Armour on Hit"),
    ("rending apex", "Causes combo Final Strike hits to Break Armour"),
    ("blinding potency", "Increases Blind Effect inflicted by supported skills; requires a Blind source"),
    ("surprise attack", "Inflicts Blind on Hit against targets on full Life"),
    ("blindside", "Grants +15% more Crit Chance and Crit Damage vs Blinded targets; cannot inflict Blind"),
    ("open wound", "Adds +15% increased Physical damage taken against Bleeding enemies"),
    ("romira's requital", "Redirects hits and recoups Life through Companion presence"),
    ("bloodthirst", "Generates Rage on Melee Hit against Bleeding targets (unmapped in PoB2 SkillStatMap)"),
    ("corrosion", "Strips enemy Armour from Poison hits to enable Armour-Break payoffs"),
    ("combat frenzy", "Generates Frenzy/Power Charges from Freeze, Electrocute, or Pin (0 sheet DPS)"),
    ("rending dash", "Mobility Pin/Culling enabler maintaining Ready Stance"),
    ("parry", "Enables Parried consumption payoffs and Shattering Parry windows"),
    ("orb of storms", "Triggers extra lightning chains on nearby Lightning skill casts"),
    ("flame wall", "Adds flat Fire damage to passing projectiles and spawns Raging Spirits"),
    ("frost bomb", "Applies Cold Exposure, Cold Infusion, and Chilled Ground"),
    ("tempest bell", "Multiplies melee strike hits via combo-summoned shockwave resonance"),
    ("pain offering", "Buffs minion and spell burst windows via skeletal sacrifice"),
    ("infernal cry", "Empowers subsequent melee slams with extra Fire damage and combust explosions"),
    ("seismic cry", "Empowers slams with aftershocks and Heavy Stun amplification"),
    ("summon squire", "Zero-Spirit Meta companion carrying aura uniques and up to 5 shared sockets"),
    ("war banner", "Glory-powered Banner aura granting Attack damage, speed, and Accuracy"),
    ("withering presence", "Stacks Withered chaos-damage-taken debuff passively in Presence"),
)

_SCALE_TAGS = (
    "attack", "spell", "melee", "projectile", "area", "slam", "strike", "physical", "fire", "cold",
    "lightning", "chaos", "bleed", "poison", "minion", "companion", "totem", "grenade", "bow",
    "crossbow", "sword", "spear", "quarterstaff", "warcry", "curse", "mark", "trap", "duration",
)


def _skill_corpus(raw: dict[str, Any]) -> str:
    parts = [raw.get("name") or "", raw.get("description") or "", *(raw.get("tags") or ()), *(raw.get("skillTypes") or ())]
    for ss in raw.get("statSets") or ():
        parts.extend((ss.get("label") or "", *(ss.get("stats") or ())))
        parts.extend(str(pair.get("stat") or "") for pair in (ss.get("constantStats") or ()))
    return " ".join(parts).lower()


def _negative_blocked_states(raw: dict[str, Any], corpus: str) -> set[str]:
    sets: list[set[str]] = []
    for ss in raw.get("statSets") or ():
        names = {str(s).lower() for s in (ss.get("stats") or ())}
        names.update(str(pair.get("stat") or "").lower() for pair in (ss.get("constantStats") or ()))
        sets.append(names)
    if not sets:
        return {state for neg, state in _NEGATIVE_STAT_GUARD if neg in corpus}
    damaging = [s for s in sets if "base_deal_no_damage" not in s and "display_statset_no_hit_damage" not in s]
    active = damaging or sets
    return {state for neg, state in _NEGATIVE_STAT_GUARD if all(neg in s for s in active)}


def _detect_triggers(raw: dict[str, Any], corpus: str, types: set[str]) -> list[str]:
    out: set[str] = set()
    name, tags = (raw.get("name") or "").lower(), set(raw.get("tags") or ())
    if bool(types & {"TriggersOtherSkill", "Meta"}) or "meta" in tags or name.startswith(("cast on ", "fire spell on ")):
        out.add("meta_trigger")
    checks = (
        ("on_elemental_ailment", "ailment" in name or "elemental ailment" in corpus),
        ("on_critical", "on critical" in name or "on crit" in corpus),
        ("on_melee_hit", "on melee hit" in name or "fire spell on hit" in name),
        ("on_block_or_parry", "on block" in name or "parry" in name),
        ("empowers_next_attack", "warcry" in tags or "EmpowersOtherSkill" in types),
        ("on_lightning_skill_or_chain", "orb of storms" in name or "lightning rod" in name),
        ("on_projectile_pass_through", "flame wall" in name),
        ("on_melee_strike_hit", "tempest bell" in name),
        ("on_chaos_dot_debuff", "dark effigy" in name),
        ("on_hit_bleeding_enemy", "haemocrystals" in name),
    )
    for key, matched in checks:
        if matched:
            out.add(key)
    return sorted(out)


def _classify_role(
    raw: dict[str, Any], tags: set[str], types: set[str],
    produces: list[str], consumes: list[str], triggers: list[str], mech_scales: set[str],
) -> str:
    if raw.get("support"):
        return "support_enabler" if (produces or consumes or triggers or mech_scales) else "support_damage"
    name = (raw.get("name") or "").lower()
    if "companion" in tags or "CreatesCompanion" in types or "CreatesMinion" in types or ("minion" in tags and not (tags & {"attack", "spell"})):
        return "companion_minion"
    if "warcry" in tags or "Warcry" in types:
        return "warcry"
    if "curse" in tags or "mark" in tags or "AppliesCurse" in types or "Mark" in types or name == "hand of chayula":
        return "curse_mark"
    if "totem" in tags or "SummonsTotem" in types:
        return "totem"
    is_energy_trigger = "GeneratesEnergy" in types or "trigger" in tags or name.startswith(("cast on ", "fire spell on "))
    if not is_energy_trigger and (
        ("persistent" in tags and tags & {"buff", "aura", "herald", "banner"})
        or ("HasReservation" in types and not (tags & {"attack", "spell"}))
    ):
        return "aura_buff"
    if "meta_trigger" in triggers:
        return "trigger"
    desc = (raw.get("description") or "").lower()
    if consumes and ("detonat" in desc or "explod" in desc or "shatter" in desc):
        return "detonator"
    if "payoff" in tags or "PerformsFinalStrike" in types or (consumes and not produces):
        return "payoff"
    empty_flags = bool((raw.get("blindSpots") or {}).get("emptyBaseFlags"))
    if produces and (empty_flags or not (tags & {"attack", "spell"}) or bool(tags & {"travel", "duration"})):
        return "enabler"
    return "primary"


def classify_skill_mechanics(raw_inspect: dict[str, Any]) -> dict[str, Any]:
    """Turn a live PoB2 skill_inspect payload into deterministic mechanical metadata."""
    tags = {t.lower() for t in (raw_inspect.get("tags") or ())}
    types = set(raw_inspect.get("skillTypes") or ())
    req_types = set(raw_inspect.get("requireSkillTypes") or ())
    add_types = set(raw_inspect.get("addSkillTypes") or ())
    corpus = _skill_corpus(raw_inspect)
    produces, consumes, explicit_produces = set(), set(), set()

    for state, p_types, c_types, p_pats, c_pats in _STATE_RULES:
        by_type = any(t in types for t in p_types)
        if by_type:
            explicit_produces.add(state)
        if by_type or any(re.search(p, corpus) for p in p_pats):
            produces.add(state)
        if any(t in types or t in add_types for t in c_types) or any(re.search(p, corpus) for p in c_pats):
            consumes.add(state)

    for req_t, state in _REQ_TO_CONSUME:
        if req_t in req_types:
            consumes.add(state)
    # INVARIANT: Only EntersReadiedStance skills produce Ready/Blood/Sand Stances; CreatesSandDisk produces sand_disk only.
    if not (types & _STANCE_PRODUCER_TYPES):
        produces.difference_update({"ready_stance", "blood_stance", "sand_stance"})
    if "ActiveBlock" in types or "always_light_stun" in corpus:
        produces.discard("heavy_stun")
    produces -= _negative_blocked_states(raw_inspect, corpus)
    if "HasReservation" in types and not (tags & {"attack", "spell"}):
        produces -= (consumes & {"freeze", "shock", "ignite", "electrocute", "pin"}) - explicit_produces
    if "GeneratesCharges" in types and not (produces & {"frenzy_charge", "power_charge", "endurance_charge"}):
        produces.add("frenzy_charge")
    if "CreatesGroundEffect" in types and not (produces & {"chilled_ground", "shocked_ground", "ignited_ground", "jagged_ground"}):
        for elem, st in (("cold", "chilled_ground"), ("lightning", "shocked_ground"), ("fire", "ignited_ground")):
            if elem in tags:
                produces.add(st)

    mech_scales: set[str] = set()
    for states, pats in _MECHANIC_SCALER_RULES:
        if any(re.search(p, corpus) for p in pats):
            mech_scales.update(states)
    if "GeneratesCharges" in req_types:
        mech_scales.update(("generates_charges", "frenzy_charge", "power_charge", "endurance_charge"))

    triggers = _detect_triggers(raw_inspect, corpus, types)
    scales_with = sorted({tag for tag in _SCALE_TAGS if tag in tags} | mech_scales)
    prod_list, cons_list = sorted(produces), sorted(consumes)
    role = _classify_role(raw_inspect, tags, types, prod_list, cons_list, triggers, mech_scales)

    name_low = (raw_inspect.get("name") or "").lower()
    enabler_reason = next((reason for key, reason in _PROTECTED_HINTS if key in name_low), None)
    empty_flags = bool((raw_inspect.get("blindSpots") or {}).get("emptyBaseFlags"))
    protected_flag = enabler_reason is not None or role in {"enabler", "curse_mark", "warcry", "aura_buff", "support_enabler"}
    if protected_flag and enabler_reason is None:
        if raw_inspect.get("support"):
            enabler_reason = f"Enables {', '.join(prod_list or cons_list or sorted(mech_scales) or triggers)} interactions outside sheet DPS"
        elif empty_flags:
            enabler_reason = "Has empty PoB2 baseFlags; utility/enabler value is hidden from single-skill DPS"
        else:
            enabler_reason = f"Provides {role.replace('_', ' ')} states ({', '.join((prod_list or triggers)[:3])})"

    return {
        "role": role, "produces": prod_list, "consumes": cons_list, "triggers": triggers,
        "scalesWith": scales_with, "protectedEnabler": protected_flag,
        "enablerReason": enabler_reason if protected_flag else None,
    }


def _profile_parts(item: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    name = item.get("skill") or item.get("name") or ""
    mech = item["mechanics"] if "mechanics" in item and isinstance(item["mechanics"], dict) else item
    return name, mech


def match_producer_consumer(profile: dict[str, Any], candidate_profiles: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Rank programmatic producer<->consumer synergy edges for any PoB2 skill."""
    q_name, q = _profile_parts(profile)
    q_prod, q_cons = set(q.get("produces") or ()), set(q.get("consumes") or ())
    q_scale, q_dmg = set(q.get("scalesWith") or ()), set(q.get("scalesWith") or ()) & _DAMAGE_TYPES
    edges: list[tuple[int, dict[str, Any]]] = []

    for cand in candidate_profiles:
        c_name, c = _profile_parts(cand)
        if not c_name or c_name.casefold() == q_name.casefold():
            continue
        c_prod, c_cons = set(c.get("produces") or ()), set(c.get("consumes") or ())
        c_dmg, c_trig = set(c.get("scalesWith") or ()) & _DAMAGE_TYPES, set(c.get("triggers") or ())
        fwd, rev, amp = sorted(q_prod & c_cons), sorted(c_prod & q_cons), []
        if "projectile" in q_scale and "flame_wall_proj" in c_prod:
            amp.append("flame_wall_proj")
        if ("melee" in q_scale or "strike" in q_scale) and "bell" in c_prod:
            amp.append("bell")
        if ("slam" in q_scale or "melee" in q_scale) and "empowers_next_attack" in c_trig:
            amp.append("warcry_empower")
        if "lightning" in q_scale and "orb_lightning" in c_prod:
            amp.append("orb_lightning")
        if (q_dmg & {"fire", "cold", "lightning"}) and "exposure" in c_prod and (q_dmg & c_dmg):
            amp.append("exposure")
        if q_dmg and "curse" in c_prod and (q_dmg & c_dmg):
            amp.append("curse")
        if (q_prod & {"freeze", "shock", "ignite"}) and "on_elemental_ailment" in c_trig:
            amp.append("on_elemental_ailment")

        shared = sorted(set(fwd) | set(rev) | set(amp))
        if not shared:
            continue
        if rev and fwd:
            direction, reason = "bidirectional", f"Mutual loop on {', '.join(shared)}"
        elif rev:
            direction, reason = "producer_for_query", f"{c_name} produces {', '.join(rev)} consumed by {q_name}"
        elif fwd:
            direction, reason = "query_enables", f"{q_name} produces {', '.join(fwd)} consumed by {c_name}"
        else:
            direction, reason = "amplifier", f"{c_name} amplifies {q_name} via {', '.join(amp)}"
        edges.append((len(rev) * 4 + len(fwd) * 3 + len(amp) * 2, {"skill": c_name, "direction": direction, "sharedStates": shared, "reason": reason}))

    edges.sort(key=lambda item: (-item[0], item[1]["skill"]))
    return [row for _, row in edges]


def extract_skill_blind_spots(raw_inspect: dict[str, Any]) -> list[dict[str, Any]]:
    """Build structured PoB2 v0.26.0 blind-spot notes from skill_inspect output."""
    spots, stat_sets, name = raw_inspect.get("blindSpots") or {}, raw_inspect.get("statSets") or (), raw_inspect.get("name") or "Skill"
    notes: list[dict[str, Any]] = []
    if spots.get("emptyBaseFlags"):
        empty_labels = [ss.get("label") or name for ss in stat_sets if ss.get("emptyBaseFlags")]
        notes.append({"kind": "empty_base_flags", "severity": "warning", "detail": empty_labels,
                      "summary": f"{name} has empty PoB2 baseFlags on {len(empty_labels)} statSet(s); single-skill DPS reads 0 or omits it."})
    unmapped = list(spots.get("unmappedSkillStats") or ())
    if unmapped:
        notes.append({"kind": "unmapped_skill_stats", "severity": "warning", "detail": unmapped[:12],
                      "summary": f"{name} has {len(unmapped)} unmapped PoB2 SkillStatMap stat(s) not modeled in DPS."})
    if spots.get("multiStatSet"):
        labels = [ss.get("label") or name for ss in stat_sets]
        notes.append({"kind": "multi_stat_set", "severity": "info", "detail": labels,
                      "summary": f"{name} has {len(labels)} statSets; default StatSet 1 can understate secondary explosions/stages."})
    return notes
