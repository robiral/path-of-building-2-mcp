"""Multi-weapon-set verification, attribute/Spirit trap detection, and WS1/WS2/WS3 role planning."""

from __future__ import annotations

from typing import Any

ATTR_KEYS = ("Str", "Dex", "Int")
BASE_WS_PASSIVE_BUDGET = 24
MASTER_AT_ARMS_WS_BUDGET = 30
WITCHHUNTER_WS_BUDGET = 100

_SAFETY_CHECKLIST: tuple[str, ...] = (
    "Meet Str/Dex/Int requirements on every active weapon set so swapping never disables gear or gems.",
    "Lock persistent Spirit buffs/minions to Set 1 (weaponSets=[1]) whenever Set 2 swaps off a Sceptre or Spirit offhand.",
    "Never route mandatory Keystones or Jewel Sockets through weapon-set passives (PoB2 forces those to global set 0).",
)

_ROLE_TEMPLATES: dict[str, tuple[tuple[int, str, str, tuple[str, ...], str, str], ...]] = {
    "master_at_arms_triple": (
        (1, "clear_stance_setup", "Map clear, mobility, Pin/charge generation, and stance cycling.",
         ("Rending Dash", "Sandblast", "Combat Frenzy"), "area, attack speed, and mobility",
         "Fast clear weapon pair matching shared attribute requirements."),
        (2, "boss_payoff", "Single-target boss burst, bleed aggravation, and stance payoff.",
         ("Perforate", "Bloodied Blade", "Exploit Weakness"), "bleed, crit, and single-target damage",
         "High-hit-damage bossing weapon pair."),
        (3, "utility_banner_debuff", "Manifold Master 3rd set for Banner planting, Parry/Warcry, or Curse setup.",
         ("War Banner", "Parry", "Vulnerability"), "Banner, Warcry, and Curse duration/effect",
         "Utility shield/offhand or debuff swap with zero attribute drops."),
    ),
    "witchhunter_dual_tree": (
        (1, "clear_setup_branch", "Pack clear, Grenade/Bolt priming, Armour Break, and AoE coverage.",
         ("Gas Grenade", "Permafrost Bolts", "Galvanic Rounds"), "Weapon Master AoE, reload, and ailment buildup",
         "Clear Crossbow with reload/attack speed; keep Dex/Str balanced across sets."),
        (2, "boss_detonator_branch", "Single-target detonation and boss melt with Weapon Master dual-tree.",
         ("Explosive Shot", "Fragmentation Rounds", "Shockburst Shards"), "Weapon Master single-target hit, crit, and penetration",
         "High-DPS boss Crossbow matching WS1 attribute floors."),
    ),
    "duelist_knight": (
        (1, "clear_parry_setup", "Clear, mobility, Parry/Shattering Parry, Sandblast Haemocrystals, and Frenzy setup.",
         ("Rending Dash", "Parry", "Sandblast"), "clear speed, Parry, and Pin/charge setup",
         "Clear sword + buckler/parry offhand; guard Str/Dex floors against Lv20 Berserk."),
        (2, "boss_perforate_payoff", "Boss payoff with Perforate Blood Stance, Exploit Weakness, and War Banner.",
         ("Perforate", "War Banner", "Berserk"), "bleed magnitude, boss damage, and Banner duration",
         "High-physical boss weapon; never drop Str/Dex below equipped gem thresholds."),
    ),
    "warcry_slam": (
        (1, "clear_stun_buildup", "Map clear, stun priming, Shield Wall, and fast pack clearing.",
         ("Boneshatter", "Rolling Slam", "Shield Wall"), "attack speed, area, and stun buildup",
         "Fast clear Mace or Mace+Shield."),
        (2, "warcry_boss_slam", "Exerted Warcry cries and heavy boss Slam nuke window.",
         ("Infernal Cry", "Seismic Cry", "Hammer of the Gods"), "Warcry speed/cooldown/power and Slam aftershocks",
         "High-base-damage two-hand Mace or Warcry-scaling swap."),
    ),
    "caster_sigil_curse": (
        (1, "primary_spell_dps", "Primary spell casting, clear, and persistent Spirit reservations.",
         ("Spark", "Essence Drain", "Orb of Storms"), "cast speed, spell damage, and crit",
         "Wand + Focus or Sceptre; lock persistent Spirit skills to Set 1 if swapping off Sceptre."),
        (2, "sigil_curse_debuff", "Chiming Staff Sigil of Power (0 skill slots), L18+ Curse, and L18+ Frost Bomb exposure.",
         ("Sigil of Power", "Elemental Weakness", "Frost Bomb"), "Curse effect/area and Skill Effect Duration",
         "Chiming Staff (+spell levels/duration); verify Int/Spirit stay valid on swap."),
    ),
    "general_clear_boss": (
        (1, "clear_setup_mobility", "Fast map clear, mobility, debuff/mark priming, and charge generation.",
         ("Clear primary skill", "Mobility/Mark enabler"), "clear coverage, speed, and setup uptime",
         "Clear-focused weapon pair."),
        (2, "boss_payoff_debuff", "Boss burst payoff, L18+ Curse/debuff, Warcry, Banner, or Sigil of Power swap.",
         ("Boss payoff skill", "Curse / Banner / Warcry"), "boss damage, debuff effect, or duration",
         "Boss/debuff weapon swap preserving all Str/Dex/Int and Spirit thresholds."),
    ),
}


def _int(value: Any, default: int = 0) -> int:
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else default


def _extract_context(
    raw_sets: dict[str, Any],
    loadout: dict[str, Any] | None,
    synergy_hint: dict[str, Any] | None,
    archetype: str | None,
) -> dict[str, Any]:
    hint_ctx = (synergy_hint or {}).get("activeContext") or {}
    loadout_skills = (loadout or {}).get("skills") or []
    notables = {p.get("name", "") for p in ((loadout or {}).get("passives") or []) if isinstance(p, dict)}
    skills: list[str] = []
    main_skill = hint_ctx.get("mainSkill") or ""
    for grp in loadout_skills:
        if not isinstance(grp, dict) or not grp.get("enabled", True):
            continue
        first_name = next((g.get("name", "") for g in (grp.get("gems") or []) if isinstance(g, dict) and g.get("name")), "")
        if first_name:
            skills.append(first_name)
            if grp.get("main") and not main_skill:
                main_skill = first_name
    weapon_types = [
        str(weapons[k])
        for entry in (raw_sets.get("sets") or [])
        for weapons in (entry.get("weapons") or {},)
        for k in ("mainHandType", "offHandType")
        if weapons.get(k)
    ]
    return {
        "className": hint_ctx.get("className") or (loadout or {}).get("className") or "",
        "ascendancy": hint_ctx.get("ascendancy") or (loadout or {}).get("ascendancy") or "",
        "mainSkill": main_skill, "skills": skills, "notables": notables,
        "weaponTypes": weapon_types, "archetype": archetype or "",
    }


def _budget_tier_note(ws_budget: int, ws_count: int, ctx: dict[str, Any]) -> str:
    asc, notables = ctx["ascendancy"].casefold(), ctx["notables"]
    if ws_budget >= WITCHHUNTER_WS_BUDGET or asc == "witchhunter" or "Weapon Master" in notables:
        return "Witchhunter Weapon Master: up to 100 weapon-set passive points for a full dual-tree WS1/WS2 split."
    if ws_budget >= MASTER_AT_ARMS_WS_BUDGET or ws_count >= 3 or asc == "master at arms" or "Manifold Master" in notables:
        return "Master at Arms Manifold Master: 30 weapon-set passive points across 3 weapon sets."
    return (
        f"Standard PoE2 budget: {BASE_WS_PASSIVE_BUDGET} weapon-set passive points "
        f"({MASTER_AT_ARMS_WS_BUDGET} Master at Arms Manifold Master; {WITCHHUNTER_WS_BUDGET} Witchhunter Weapon Master)."
    )


def _select_profile(ws_count: int, ws_budget: int, ctx: dict[str, Any]) -> str:
    tokens = " ".join([
        ctx["className"], ctx["ascendancy"], ctx["mainSkill"],
        ctx["archetype"], *ctx["skills"], *ctx["weaponTypes"],
    ]).casefold()
    if ws_count >= 3 or "master at arms" in tokens or "Manifold Master" in ctx["notables"]:
        return "master_at_arms_triple"
    if ws_budget >= WITCHHUNTER_WS_BUDGET or "witchhunter" in tokens or "Weapon Master" in ctx["notables"]:
        return "witchhunter_dual_tree"
    if any(k in tokens for k in ("knight", "perforate", "bloodied blade", "sandblast", "parry")):
        return "duelist_knight"
    if any(k in tokens for k in ("titan", "warbringer", "smith of kitava", "slam", "warcry", "hammer of the gods", "mace")):
        return "warcry_slam"
    if any(k in tokens for k in (
        "stormweaver", "chronomancer", "varashta", "lich", "infernalist", "blood mage",
        "oracle", "shaman", "spark", "essence drain", "contagion", "wand", "staff", "sceptre", "spell",
    )):
        return "caster_sigil_curse"
    return "general_clear_boss"


def _plan_entry(row: tuple[int, str, str, tuple[str, ...], str, str], ws_budget: int) -> dict[str, Any]:
    set_num, role, primary_use, rec_skills, focus, guidance = row
    return {
        "set": set_num, "role": role, "primaryUse": primary_use,
        "recommendedSkills": list(rec_skills),
        "passiveFocus": f"Up to {ws_budget} WS{set_num} points in {focus}.",
        "weaponGuidance": guidance,
    }


def _build_role_plan(profile: str, ws_count: int, ws_budget: int, synergy_hint: dict[str, Any] | None) -> dict[str, Any]:
    rows = list(_ROLE_TEMPLATES[profile][: max(ws_count, 2)])
    if ws_count >= 3 and len(rows) < 3:
        rows.append(_ROLE_TEMPLATES["master_at_arms_triple"][2])
    return {
        "profile": profile,
        "sets": [_plan_entry(row, ws_budget) for row in rows],
        "synergyHints": list((synergy_hint or {}).get("weaponSetHints") or []),
        "safetyChecklist": list(_SAFETY_CHECKLIST),
    }


def analyze_weapon_swap(
    raw_sets: dict[str, Any],
    loadout: dict[str, Any] | None = None,
    synergy_hint: dict[str, Any] | None = None,
    archetype: str | None = None,
) -> dict[str, Any]:
    """Verify live weapon sets for attribute bricks, Spirit drops, passive budgets, and WS roles."""
    sets = list(raw_sets.get("sets") or [])
    ws_count = _int(raw_sets.get("weaponSetCount"), max(len(sets), 2))
    ws_budget = _int(raw_sets.get("wsPassiveBudget"), BASE_WS_PASSIVE_BUDGET)
    ws_shared = _int(raw_sets.get("wsPassiveShared"))

    set1 = next((s for s in sets if _int(s.get("set")) == 1), sets[0] if sets else {})
    set1_deficits = {a: _int((set1.get("attrDeficits") or {}).get(a)) for a in ATTR_KEYS}
    set1_attrs = {a: _int(set1.get(a)) for a in ATTR_KEYS}
    set1_spirit, set1_reserved = _int(set1.get("Spirit")), _int(set1.get("SpiritReserved"))

    set_summaries, attr_brick_traps, spirit_drop_traps, per_set_budget = [], [], [], []
    for entry in sets:
        set_num = _int(entry.get("set"), 1)
        deficits = {a: _int((entry.get("attrDeficits") or {}).get(a)) for a in ATTR_KEYS}
        failing_attrs = {a: v for a, v in deficits.items() if v > 0}
        spirit, spirit_reserved = _int(entry.get("Spirit")), _int(entry.get("SpiritReserved"))
        spirit_unreserved = _int(entry.get("SpiritUnreserved"), spirit - spirit_reserved)
        ws_used = _int(entry.get("wsPassiveCount"))
        disabled, warnings = list(entry.get("disabledSkills") or []), list(entry.get("warnings") or [])

        if failing_attrs:
            cross_set_brick = set_num > 1 and not any(v > 0 for v in set1_deficits.values())
            attr_drops = {a: set1_attrs[a] - _int(entry.get(a)) for a in failing_attrs if set_num > 1 and set1_attrs[a] > _int(entry.get(a))}
            deficit_text = ", ".join(f"{a} -{v}" for a, v in failing_attrs.items())
            msg = (
                f"Cross-set attribute brick on Weapon Set {set_num}: Set 1 passes, but Set {set_num} fails ({deficit_text})."
                if cross_set_brick else f"Attribute deficit on Weapon Set {set_num}: fails requirements ({deficit_text})."
            )
            attr_brick_traps.append({
                "set": set_num, "deficits": failing_attrs, "crossSetBrick": cross_set_brick,
                "attrDropsFromSet1": attr_drops, "severity": "critical", "message": msg,
            })

        spirit_drop = max(0, set1_spirit - spirit) if set_num > 1 else 0
        would_despawn = set_num > 1 and set1_reserved > 0 and spirit < set1_reserved
        if spirit_unreserved < 0 or spirit_drop > 0:
            msg = (
                f"Spirit deficit on Weapon Set {set_num} (unreserved {spirit_unreserved}; {spirit_reserved}/{spirit})."
                if spirit_unreserved < 0
                else f"Spirit drops by {spirit_drop} on Weapon Set {set_num} ({set1_spirit} -> {spirit}); lock persistent buffs to Set 1."
            )
            spirit_drop_traps.append({
                "set": set_num, "spirit": spirit, "spiritReserved": spirit_reserved,
                "spiritUnreserved": spirit_unreserved, "spiritDropFromSet1": spirit_drop,
                "overBudget": spirit_unreserved < 0, "wouldDespawnSet1Reservations": would_despawn,
                "severity": "critical" if (spirit_unreserved < 0 or would_despawn) else "high", "message": msg,
            })

        zero_warnings = (not failing_attrs) and (spirit_unreserved >= 0) and (not disabled) and (not warnings)
        set_summaries.append({
            "set": set_num, "weapons": entry.get("weapons") or {},
            "attributes": {a: _int(entry.get(a)) for a in ATTR_KEYS},
            "requirements": {a: _int(entry.get(f"Req{a}")) for a in ATTR_KEYS},
            "attrDeficits": deficits,
            "spirit": {"total": spirit, "reserved": spirit_reserved, "unreserved": spirit_unreserved},
            "wsPassiveCount": ws_used, "disabledSkills": disabled, "warnings": warnings,
            "combinedDPS": float(entry.get("combinedDPS") or 0.0), "zeroWarnings": zero_warnings,
        })
        per_set_budget.append({"set": set_num, "used": ws_used, "remaining": ws_budget - ws_used, "overBudget": ws_used > ws_budget})

    ctx = _extract_context(raw_sets, loadout, synergy_hint, archetype)
    profile = _select_profile(ws_count, ws_budget, ctx)
    return {
        "weaponSetCount": ws_count, "activeWeaponSet": _int(raw_sets.get("activeWeaponSet"), 1),
        "allSetsZeroWarnings": bool(set_summaries) and all(s["zeroWarnings"] for s in set_summaries),
        "sets": set_summaries, "attributeBrickTraps": attr_brick_traps, "spiritDropTraps": spirit_drop_traps,
        "passiveBudget": {
            "budget": ws_budget, "shared": ws_shared,
            "note": _budget_tier_note(ws_budget, ws_count, ctx), "perSet": per_set_budget,
        },
        "rolePlan": _build_role_plan(profile, ws_count, ws_budget, synergy_hint),
    }
