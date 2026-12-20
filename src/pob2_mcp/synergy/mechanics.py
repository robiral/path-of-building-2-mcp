"""Deterministic PoE2 1.0 skill mechanics classifier and synergy package helpers."""

from __future__ import annotations

import re
from typing import Any

from .hints import PROTECTED_HINTS as _PROTECTED_HINTS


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
    ("bleed", (), ("SkillConsumesBleed", "SkillConsumesBleeding"), (r"inflict\w*\s+bleeding", r"caus\w*\s+bleeding", r"attacks_inflict_bleeding_on_hit", r"base_chance_to_inflict_bleeding", r"aggravat\w*\s+bleed", r"\bperforate\b", r"\brake\b", r"exsanguinate", r"blood boil"), (r"bleeding enem", r"bleeding target", r"while_bleeding", r"blood_loss", r"blood loss", r"blood hunt", r"haemocrystals", r"open wound", r"bloodthirst", r"herald of blood")),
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

_SUPPORT_HINTS = {
    "ancestral crescendo": "Ancestrally boosts the Final Strike of a supported combination. Check the Ancestrally Boosted hit separately.",
    "breaking pin": "Breaks Armour on hitting targets Pinned by the supported skill.",
    "eroding sands": "Sand Disks from supported skills break Armour on hit.",
    "rending apex": "Final Strike hits break Armour.",
    "blinding potency": "Increases Blind effect. Requires a Blind source.",
    "surprise attack": "Inflicts Blind on hit against targets on full Life.",
    "blindside": "Improves critical hits against Blinded targets. Cannot inflict Blind.",
    **{f"armour demolisher{tier}": "Increases Armour Break from the supported skill." for tier in ("", " i", " ii")},
}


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


_CREATION = {
    "blood_stance": r"places you in ready stance, or blood stance|gain blood stance",
    "sand_stance": r"enter ready stance after use, or sand stance|enter blood and sand stance",
    "bleed": r"(?:inflict(?:s|ing)?|causing) bleeding",
    "freeze": r"potent at freezing enemies", "shock": r"dealing shocking hits",
    "electrocute": r"build up electrocution|contribute to electrocution buildup|electrocuting targets",
    "exposure": r"inflicts? (?:elemental|cold|fire|lightning) exposure",
    "armour_break": r"break enemy armour", "wither": r"withers enemies",
    "rage": r"immediately gaining rage", "ignite": r"ignites everything",
    "flame_wall_proj": r"projectiles fired through the wall .*?deal added fire damage",
    "bell": r"the bell damages enemies on impact and can be hit",
    "necrotic_poison": r"inflicts necrotic poison",
    **{f"{kind}_charge": rf"(?:grants?|gain)(?: you)? (?:a |an )?{kind} charge" for kind in ("frenzy", "power", "endurance")},
    **{f"{kind}_infusion": rf"(?:leaves|leaving) behind a {kind} infusion" for kind in ("cold", "fire", "lightning")},
}
_USE = {
    "ready_stance": r"(?:from|used in|skill in) ready stance",
    "blood_stance": r"(?:from|in) blood stance", "sand_stance": r"(?:from|in|from blood stance or) sand stance",
    "rage": r"spend(?:s|ing)? (?:all )?rage|strengthens your rage",
    **{state: r"when you freeze, electrocute or pin an enemy" for state in ("freeze", "electrocute", "pin")},
    **{f"{kind}_infusion": rf"consumes? a {kind} infusion" for kind in ("cold", "fire", "lightning")},
}


def _empower_target(raw: dict[str, Any], types: set[str]) -> str | None:
    if "EmpowersOtherSkill" in types:
        desc = (raw.get("description") or "").lower()
        if "empowering subsequent melee attacks" in desc:
            return "melee"
        if "empowers subsequent slams" in desc:
            return "slam"
    return None


def _state_evidence(raw: dict[str, Any], types: set[str], corpus: str) -> dict[str, Any]:
    desc = (raw.get("description") or "").lower()
    creators = {"EntersReadiedStance": "ready_stance", "AppliesCurse": "curse", "CreatesBell": "bell",
                "CreatesFissure": "fissure", "CreatesCompanion": "companion_ally", "CreatesGasCloud": "gas_cloud"}
    made = {state: t for t, state in creators.items() if t in types}
    used = {state: t for state, _, ct, *_ in _STATE_RULES for t in ct if t in types and t.startswith(("SkillConsumes", "ConsumesFully"))}
    if "consume the freeze" in desc:
        used["freeze"] = "consume the freeze"
    for patterns, target in ((_CREATION, made), (_USE, used)):
        for state, pattern in patterns.items():
            if match := re.search(r"\b(?:" + pattern + r")\b", desc):
                target[state] = match.group()
    for guard, state in _NEGATIVE_STAT_GUARD:
        if guard in corpus:
            made.pop(state, None)
    support = {}
    if raw.get("support"):
        made, used = {}, {}
        if any("support_pin_physical_damage_can_pin" in (ss.get("stats") or ()) for ss in raw.get("statSets") or ()):
            support["pin"] = "Supported physical hits can build Pin"
    return {"productionEvidence": made, "useEvidence": used, "supportEvidence": support}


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
    evidence = _state_evidence(raw_inspect, types, corpus)
    role = _classify_role(raw_inspect, tags, types, list(evidence["productionEvidence"] or evidence["supportEvidence"]), list(evidence["useEvidence"]), triggers, mech_scales)

    name_low = (raw_inspect.get("name") or "").lower()
    enabler_reason = _SUPPORT_HINTS.get(name_low) or _PROTECTED_HINTS.get(name_low)
    empty_flags = bool((raw_inspect.get("blindSpots") or {}).get("emptyBaseFlags"))
    protected_flag = enabler_reason is not None or role in {"enabler", "curse_mark", "warcry", "aura_buff", "support_enabler"}
    if protected_flag and enabler_reason is None:
        if raw_inspect.get("support"):
            enabler_reason = "Check support compatibility and activation conditions"
        elif empty_flags:
            enabler_reason = "Has empty PoB2 baseFlags; utility/enabler value is hidden from single-skill DPS"
        else:
            enabler_reason = f"Review {role.replace('_', ' ')} activation and requirements"

    return {
        "empowerTarget": _empower_target(raw_inspect, types),
        **evidence, "candidateFields": ["produces", "consumes", "triggers"],
        "role": role, "produces": prod_list, "consumes": cons_list, "triggers": triggers,
        "scalesWith": scales_with, "protectedEnabler": protected_flag,
        "enablerReason": enabler_reason if protected_flag else None,
    }


def _profile_parts(item: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    name = item.get("skill") or item.get("name") or ""
    mech = item["mechanics"] if "mechanics" in item and isinstance(item["mechanics"], dict) else item
    return name, mech


def _chain_states(mechanics: dict[str, Any]) -> tuple[set[str], set[str]]:
    return set(mechanics.get("productionEvidence") or ()), set(mechanics.get("useEvidence") or ())


def match_producer_consumer(profile: dict[str, Any], candidate_profiles: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Rank programmatic producer<->consumer synergy edges for any PoB2 skill."""
    q_name, q = _profile_parts(profile)
    q_prod, q_cons = _chain_states(q)
    q_scale, q_dmg = set(q.get("scalesWith") or ()), set(q.get("scalesWith") or ()) & _DAMAGE_TYPES
    edges: list[tuple[int, dict[str, Any]]] = []

    for cand in candidate_profiles:
        c_name, c = _profile_parts(cand)
        if not c_name or c_name.casefold() == q_name.casefold():
            continue
        c_prod, c_cons = _chain_states(c)
        c_dmg = set(c.get("scalesWith") or ()) & _DAMAGE_TYPES
        fwd, rev, amp = sorted(q_prod & c_cons), sorted(c_prod & q_cons), []
        if "projectile" in q_scale and "flame_wall_proj" in c_prod:
            amp.append("flame_wall_proj")
        if ("melee" in q_scale or "strike" in q_scale) and "bell" in c_prod:
            amp.append("bell")
        if c.get("empowerTarget") in q_scale and "attack" in q_scale:
            amp.append("warcry_empower")
        if (q_dmg & {"fire", "cold", "lightning"}) and "exposure" in c_prod and (q_dmg & c_dmg):
            amp.append("exposure")
        if q_dmg and "curse" in c_prod and (q_dmg & c_dmg):
            amp.append("curse")

        shared = sorted(set(fwd) | set(rev) | set(amp))
        if not shared:
            continue
        if rev and fwd:
            direction, reason = "bidirectional", f"Potential interaction on {', '.join(shared)}"
        elif rev:
            direction, reason = "producer_for_query", f"{c_name} can provide {', '.join(rev)} for {q_name}"
        elif fwd:
            direction, reason = "query_enables", f"{q_name} can provide {', '.join(fwd)} for {c_name}"
        else:
            direction, reason = "amplifier", f"{c_name} may amplify {q_name} via {', '.join(amp)}"
        edges.append((len(rev) * 4 + len(fwd) * 3 + len(amp) * 2, {"skill": c_name, "activation": "unknown", "direction": direction, "sharedStates": shared, "reason": reason}))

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
