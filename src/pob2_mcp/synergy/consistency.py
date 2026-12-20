"""Ground-truth mechanic consistency auditor and before-vs-after edit-impact differ."""

from __future__ import annotations

import re
from typing import Any

from .mechanics import classify_skill_mechanics
from .meta_and_bare import audit_bare_granted_skills, audit_meta_skills

_CONDITIONAL_SUPPORTS = frozenset({"shattering parry", "eroding sands", "breaking pin", "rending apex", "corrosion"})
_DIRECT_SUPPORT_PRODUCERS: tuple[tuple[tuple[str, ...], str], ...] = (
    (("pin",), "pin"), (("surprise attack",), "blind"), (("rage", "bloodthirst"), "rage"),
    (("maim",), "maim"), (("bleed", "lacerate"), "bleed"), (("poison", "envenom", "bursting plague"), "poison"),
    (("ignite", "ignition", "combustion"), "ignite"), (("shock", "conduction"), "shock"),
    (("freeze", "glaciation", "chaotic freeze"), "freeze"), (("electrocute",), "electrocute"),
    (("impale", "impaling blade"), "impale"), (("wither", "withering touch"), "wither"),
)
_MOD_PRODUCER_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = tuple(
    (m, re.compile(p)) for m, p in (
        ("blind", r"(?:chance to|attacks?|hits?)\s+(?:\w+\s+){0,2}blind\b|\bblind(?:s)?\s+(?:enemies|targets)\s+(?:on hit|in your presence)"),
        ("armour_break", r"\bbreak(?:s|ing)?\s+(?:\d+%?\s+(?:of\s+)?)?(?:enemy\s+|target\s+)?armour\b|\barmour\s+broken\s+on\s+hit\b"),
        ("pin", r"(?:chance to|can|attacks?)\s+(?:\w+\s+){0,2}\bpin\b|\bpin\s+enemies\b"),
        ("poison", r"(?:chance to|attacks?|hits?|can)\s+(?:\w+\s+){0,2}\bpoison\b(?:\s+on\s+hit)?"),
        ("bleed", r"(?:chance to\s+(?:inflict\s+)?|attacks?\s+inflict\s+|causes?\s+)\bbleed(?:ing)?\b"),
        ("ignite", r"(?:chance to|can|attacks?|hits?)\s+(?:\w+\s+){0,2}\bignite\b"),
        ("shock", r"(?:chance to|can|attacks?|hits?)\s+(?:\w+\s+){0,2}\bshock\b"),
        ("freeze", r"(?:chance to|can|attacks?|hits?)\s+(?:\w+\s+){0,2}\bfreeze\b"),
        ("electrocute", r"(?:can|chance to)\s+electrocut\w*"),
        ("rage", r"\bgain\s+\d*\s*rage\s+on\b|\bregenerate\s+.*\brage\b|\bgrants?\s+.*\brage\b"),
        ("frenzy_charge", r"\bgain\s+(?:a|an|\d+)\s+frenzy charge|\bchance to gain a frenzy charge"),
        ("power_charge", r"\bgain\s+(?:a|an|\d+)\s+power charge|\bchance to gain a power charge"),
        ("endurance_charge", r"\bgain\s+(?:a|an|\d+)\s+endurance charge|\bchance to gain an endurance charge"),
        ("impale", r"(?:chance to|attacks?|hits?)\s+(?:\w+\s+){0,2}\bimpale\b"),
        ("maim", r"(?:chance to|attacks?|hits?)\s+(?:\w+\s+){0,2}\bmaim\b"),
        ("wither", r"(?:inflict|apply|chance to inflict)\s+wither(?:ed)?\b|\bwithered\s+on\s+hit\b"),
        ("curse", r"\bcurse\s+enemies\s+with\b|\btriggers?\s+.*\bcurse\b"),
    )
)
_DEFENSIVE_LINE_RE = re.compile(
    r"\bon you\b|\bagainst you\b|\binflicted on you\b|\bthreshold\b|\bavoid\b|\bunaffected by\b|\bimmune to\b|"
    r"\bcannot be (?:blinded|bleeding|poisoned|ignited|frozen|chilled|shocked|electrocuted|cursed|pinned|maimed)\b"
)
_PASSIVE_MECHANIC_RULES: tuple[tuple[str, tuple[str, ...], re.Pattern[str]], ...] = tuple(
    (m, r, re.compile(p)) for m, r, p in (
        ("sand_stance", ("sand_stance",), r"\bin sand stance\b|\benter a sand stance\b|\bchampion of sarn\b"),
        ("blood_stance", ("blood_stance",), r"\bin blood stance\b|\benter a blood stance\b|\bchampion of theopolis\b"),
        ("ready_stance", ("ready_stance",), r"\bready stance\b|\breadied stance\b"),
        ("blind", ("blind",), r"\bblind effect\b|\bblinded enem|\bblinded target|\bblinding\b|\bvs\.? blinded\b|\bper blinded\b"),
        ("block", ("block",), r"\bblock chance\b|\bchance to block\b|\bif you have blocked\b|\bwhen you block\b|\brecently blocked\b|\bblocked recently\b"),
        ("armour_break", ("armour_break",), r"\barmour break\b|\bfully broken armour\b|\bbroken armour\b|\bbreak armour\b|\bbreak\s+\d+%\s+(?:increased|more)\s+armour\b"),
        ("pin", ("pin",), r"\bpin buildup\b|\bpinned enem|\bpinned target|\bpin duration\b|\bpinning\b"),
        ("bleed", ("bleed",), r"\bbleeding\b|\bbleed magnitude\b|\bbleed duration\b|\baggravate bleeding\b|\bdamage with bleeding\b"),
        ("poison", ("poison",), r"\bpoison(?:ed|ing)?\b"),
        ("ignite", ("ignite",), r"\bignite(?:d|s)?\b|\bigniting\b"),
        ("freeze", ("freeze",), r"\bfreeze buildup\b|\bfreeze duration\b|\bfrozen enem|\bfrozen target|\bshatter\b"),
        ("chill", ("chill", "freeze", "chilled_ground"), r"\bchill effect\b|\bchill duration\b|\bchilled enem|\bchilled target|\bchill magnitude\b"),
        ("shock", ("shock",), r"\bshock chance\b|\bshock magnitude\b|\bshock duration\b|\bshocked enem|\bshocked target"),
        ("electrocute", ("electrocute",), r"\belectrocut\w+"),
        ("impale", ("impale",), r"\bimpale\b|\bimpaled\b|\bimpaling\b"),
        ("curse", ("curse",), r"\bcurse(?:d|s)?\b"),
        ("mark", ("mark",), r"\bmark(?:ed|s)?\s+(?:enem|target|skill|effect|duration|magnitude)"),
        ("banner", ("banner",), r"\bbanners?\b"),
        ("companion_ally", ("companion_ally",), r"\bcompanions?\b"),
        ("totem", ("totem",), r"\btotems?\b"),
        ("minion", ("minion", "minion_offering", "companion_ally"), r"\bminions?\b"),
        ("warcry", ("warcry",), r"\bwarcry\b|\bwarcries\b"),
        ("parried", ("parried",), r"\bparry\b|\bparried\b"),
        ("frenzy_charge", ("frenzy_charge",), r"\bper frenzy charge\b|\bmaximum frenzy charge|\bfrenzy charge duration\b|\bwith frenzy charges\b"),
        ("power_charge", ("power_charge",), r"\bper power charge\b|\bmaximum power charge|\bpower charge duration\b|\bwith power charges\b"),
        ("endurance_charge", ("endurance_charge",), r"\bper endurance charge\b|\bmaximum endurance charge|\bendurance charge duration\b|\bwith endurance charges\b"),
        ("rage", ("rage",), r"\bmaximum rage\b|\brage effect\b|\bper rage\b|\bwhile you have rage\b|\binherent loss of rage\b"),
    )
)
_LOCAL_SCALERS = {
    "armour demolisher": "armour_break", "armour demolisher i": "armour_break",
    "armour demolisher ii": "armour_break", "uruk's smelting": "armour_break",
    "breaking pin": "pin", "blinding potency": "blind",
}
_CROSS_CONSUMERS = {"haemocrystals": "bleed", "exploit weakness": "armour_break", "blindside": "blind", "sand and death": "blind"}
_SKILL_CONSUMERS: dict[str, tuple[tuple[str, ...], str]] = {
    "berserk": (("rage",), "rage"), "blood hunt": (("bleed",), "bleed"),
    "high velocity rounds": (("armour_break",), "armour_break"),
    "combat frenzy": (("pin", "freeze", "electrocute"), "pin/freeze/electrocute"),
    "charged staff": (("power_charge",), "power_charge"), "falling thunder": (("power_charge",), "power_charge"),
    "flicker strike": (("power_charge",), "power_charge"),
}
_CONFIG_REQUIREMENTS: dict[str, tuple[tuple[str, ...], str]] = {
    "conditionEnemyBlinded": (("blind",), "blind"), "conditionEnemyPinned": (("pin",), "pin"),
    "conditionPinnedEnemyRecently": (("pin",), "pin"), "conditionEnemyArmourBroken": (("armour_break",), "armour_break"),
    "conditionEnemyBleeding": (("bleed",), "bleed"), "conditionBleedAggravated": (("bleed",), "bleed"),
    "conditionEnemyPoisoned": (("poison",), "poison"), "conditionEnemyShocked": (("shock",), "shock"),
    "conditionEnemyFrozen": (("freeze",), "freeze"), "conditionEnemyIgnited": (("ignite",), "ignite"),
    "conditionEnemyElectrocuted": (("electrocute",), "electrocute"), "bannerPlanted": (("banner", "glory"), "banner"),
    "parryActive": (("parried",), "parried"), "useFrenzyCharges": (("frenzy_charge",), "frenzy_charge"),
    "usePowerCharges": (("power_charge",), "power_charge"), "useEnduranceCharges": (("endurance_charge",), "endurance_charge"),
    "multiplierRage": (("rage",), "rage"), "multiplierWitheredStackCount": (("wither",), "wither"),
    "companionInPresence": (("companion_ally",), "companion_ally"),
}


def _line_produces(low: str) -> set[str]:
    if _DEFENSIVE_LINE_RE.search(low):
        return set()
    return {mech for mech, pat in _MOD_PRODUCER_PATTERNS if pat.search(low)}


def _matches_support_prefix(low_name: str, prefixes: tuple[str, ...]) -> bool:
    return any(low_name == p or low_name.startswith(f"{p} ") for p in prefixes)


def _cannot_cause_bleeding(active: dict[str, Any]) -> bool:
    stat_sets = active.get("statSets") or []
    if not stat_sets:
        return False
    sets: list[set[str]] = []
    for ss in stat_sets:
        names = {str(s).lower() for s in (ss.get("stats") or ())}
        names.update(str(p.get("stat") or "").lower() for p in (ss.get("constantStats") or ()))
        sets.append(names)
    damaging = [s for s in sets if "base_deal_no_damage" not in s and "display_statset_no_hit_damage" not in s]
    return all("cannot_cause_bleeding" in s for s in (damaging or sets))


def _extract_producers(raw_mech: dict[str, Any]) -> tuple[set[str], dict[str, set[str]], set[str], set[str], bool]:
    by_group, build_wide, active_consumers, has_attack_hit = {}, set(), set(), False
    for group in raw_mech.get("groups") or []:
        if not group.get("enabled", True):
            continue
        g_prods: set[str] = set()
        actives, supports = list(group.get("socketedActives") or []), list(group.get("socketedSupports") or [])
        for act in actives:
            mc = classify_skill_mechanics(act)
            g_prods.update(mc["produces"])
            active_consumers.update(mc["consumes"])
            types, tags = set(act.get("skillTypes") or ()), {t.lower() for t in (act.get("tags") or ())}
            name_low = (act.get("name") or "").lower()
            has_attack_hit = has_attack_hit or "Attack" in types or "attack" in tags
            for flag, state in (
                ("Warcry" in types or mc["role"] == "warcry", "warcry"),
                ("SummonsTotem" in types or mc["role"] == "totem", "totem"),
                ("CreatesMinion" in types or "minion" in tags, "minion"),
                ("CreatesCompanion" in types or "companion" in tags, "companion_ally"),
                ("Banner" in types or "banner" in name_low, "banner"),
                ("cold" in tags and bool(types & {"Damage", "Hit", "Attack", "Spell"}), "chill"),
            ):
                if flag:
                    g_prods.add(state)

        applied = [s for s in supports if s.get("appliedTo")]
        for sup in applied:
            s_low = (sup.get("name") or "").lower()
            if s_low not in _CONDITIONAL_SUPPORTS:
                g_prods.update(classify_skill_mechanics(sup)["produces"])
                for prefixes, state in _DIRECT_SUPPORT_PRODUCERS:
                    if _matches_support_prefix(s_low, prefixes):
                        g_prods.add(state)
        for sup in applied:
            s_low = (sup.get("name") or "").lower()
            if s_low not in _CONDITIONAL_SUPPORTS:
                continue
            applied_names = set(sup.get("appliedTo") or ())
            applied_types = {t for a in actives if a.get("name") in applied_names for t in (a.get("skillTypes") or ())}
            if (
                (s_low == "shattering parry" and ("AppliesParried" in applied_types or "parried" in g_prods))
                or (s_low == "eroding sands" and ("CreatesSandDisk" in applied_types or "sand_disk" in g_prods))
                or (s_low == "breaking pin" and "pin" in g_prods)
                or (s_low == "rending apex" and "PerformsFinalStrike" in applied_types)
                or (s_low == "corrosion" and "poison" in g_prods)
            ):
                g_prods.add("armour_break")

        by_group[str(group.get("index"))] = g_prods
        build_wide.update(g_prods)

    from_gear: set[str] = set()
    for line in [ln for m in (raw_mech.get("itemMods") or []) for ln in (m.get("lines") or [])]:
        from_gear.update(_line_produces(line.lower()))
    for line in [ln for n in (raw_mech.get("allocatedPassives") or []) for ln in (n.get("stats") or [])]:
        from_gear.update(_line_produces(line.lower()))
    # INVARIANT: Use exact passive block chance; Dual-Sword Parry/ActiveBlock never satisfies passive Block nodes.
    if float(raw_mech.get("baseBlockChance") or 0) > 0 or float(raw_mech.get("effectiveBlockChance") or 0) > 0:
        from_gear.add("block")
    build_wide.update(from_gear)
    return build_wide, by_group, from_gear, active_consumers, has_attack_hit


def _audit_passives(raw_mech: dict[str, Any], build_wide: set[str]) -> list[dict[str, Any]]:
    orphans: list[dict[str, Any]] = []
    for node in raw_mech.get("allocatedPassives") or []:
        uc = node.get("unlockConstraint")
        if isinstance(uc, dict):
            missing, mismatch = list(uc.get("missingNodes") or []), bool(uc.get("ascendancyMismatch"))
            if missing or mismatch:
                parts = []
                if missing:
                    parts.append("missing prerequisite(s): " + ", ".join(f"{m.get('name')} ({m.get('id')})" for m in missing))
                if mismatch:
                    parts.append(f"requires ascendancy '{uc.get('ascendancy')}'")
                orphans.append({
                    "nodeId": node.get("id"), "name": node.get("name") or "", "rule": "unmet_unlock_constraint",
                    "severity": "critical", "missingPrerequisites": missing, "ascendancyMismatch": mismatch,
                    "reason": f"Allocated node '{node.get('name')}' ({node.get('id')}) fails unlockConstraint: {'; '.join(parts)}.",
                })
        stats = [s for s in (node.get("stats") or []) if s]
        if not stats or node.get("type") in {"JewelSocket", "ClassStart", "AscendancyStart"}:
            continue
        missing_mechs, dead_lines = set(), []
        for line in stats:
            low = line.lower()
            if low.startswith("grants skill:") or _DEFENSIVE_LINE_RE.search(low) or _line_produces(low):
                continue
            hits = [m for m, reqs, pat in _PASSIVE_MECHANIC_RULES if pat.search(low) and not any(r in build_wide for r in reqs)]
            if hits:
                missing_mechs.update(hits)
                dead_lines.append(line)
        if missing_mechs:
            ordered = sorted(missing_mechs)
            orphans.append({
                "nodeId": node.get("id"), "name": node.get("name") or "", "rule": "orphaned_mechanic_passive",
                "severity": "high" if len(dead_lines) >= len(stats) else "medium",
                "missingMechanics": ordered, "missingMechanic": ordered[0], "deadStats": dead_lines,
                "reason": f"Passive '{node.get('name')}' ({node.get('id')}) invests in {', '.join(ordered)} with no active producer.",
            })
    return orphans


def _sup_issue(g_idx: Any, skill: str, sup: str, rule: str, severity: str, reason: str, missing: str | None = None) -> dict[str, Any]:
    row: dict[str, Any] = {"groupIndex": g_idx, "skill": skill, "support": sup, "rule": rule, "severity": severity, "reason": reason}
    if missing is not None:
        row["missingMechanic"] = missing
    return row


def _audit_supports(raw_mech: dict[str, Any], build_wide: set[str], by_group: dict[str, set[str]]) -> list[dict[str, Any]]:
    orphans: list[dict[str, Any]] = []
    for group in raw_mech.get("groups") or []:
        if not group.get("enabled", True):
            continue
        g_idx, actives = group.get("index"), list(group.get("socketedActives") or [])
        skill = actives[0].get("name") if actives else (group.get("label") or f"Group {g_idx}")
        g_prods = by_group.get(str(g_idx), set())
        for sup_name in group.get("unappliedSupports") or []:
            orphans.append(_sup_issue(g_idx, skill, sup_name, "unapplied_support", "critical", f"Support '{sup_name}' in group {g_idx} ('{skill}') does not apply to any active skill."))
        for sup in group.get("socketedSupports") or []:
            if not sup.get("appliedTo"):
                continue
            s_name, s_low = sup.get("name") or "", (sup.get("name") or "").lower()
            linked = [a for a in actives if a.get("name") in set(sup.get("appliedTo") or ())] or actives
            if s_low in _LOCAL_SCALERS and _LOCAL_SCALERS[s_low] not in g_prods:
                req = _LOCAL_SCALERS[s_low]
                orphans.append(_sup_issue(g_idx, skill, s_name, "orphaned_local_scaler", "high", f"Support '{s_name}' scales '{req}' on '{skill}', but group {g_idx} has no local '{req}' producer.", req))
            elif s_low in {"charge profusion", "charge profusion i", "charge profusion ii"}:
                if not any("GeneratesCharges" in set(a.get("skillTypes") or ()) for a in linked) and not (g_prods & {"frenzy_charge", "power_charge", "endurance_charge"}):
                    orphans.append(_sup_issue(g_idx, skill, s_name, "orphaned_local_scaler", "high", f"Support '{s_name}' requires a charge-generating skill in group {g_idx} ('{skill}').", "generates_charges"))
            elif s_low in {"open wound", "open wound ii"}:
                blocked = bool(linked) and all(_cannot_cause_bleeding(a) for a in linked)
                no_bleed = "bleed" not in build_wide and not any("physical" in {t.lower() for t in (a.get("tags") or ())} for a in linked)
                if blocked or no_bleed:
                    orphans.append(_sup_issue(g_idx, skill, s_name, "orphaned_local_scaler", "high", f"Support '{s_name}' requires Bleeding, but linked skill '{skill}' cannot cause Bleeding.", "bleed"))
            elif s_low in _CROSS_CONSUMERS and _CROSS_CONSUMERS[s_low] not in build_wide:
                req = _CROSS_CONSUMERS[s_low]
                orphans.append(_sup_issue(g_idx, skill, s_name, "orphaned_consumer_support", "high", f"Support '{s_name}' on '{skill}' consumes '{req}', which has no producer anywhere in the build.", req))
    return orphans


def _audit_skills_and_config(raw_mech: dict[str, Any], build_wide: set[str], has_attack_hit: bool) -> list[dict[str, Any]]:
    orphans: list[dict[str, Any]] = []
    for group in raw_mech.get("groups") or []:
        if not group.get("enabled", True):
            continue
        for act in group.get("socketedActives") or []:
            name, low = act.get("name") or "", (act.get("name") or "").lower()
            if low in _SKILL_CONSUMERS:
                reqs, label = _SKILL_CONSUMERS[low]
                if not any(r in build_wide for r in reqs):
                    orphans.append({"kind": "skill", "source": name, "groupIndex": group.get("index"), "missingMechanic": label, "severity": "medium", "reason": f"Active skill '{name}' depends on '{label}', which has no producer in the build."})
            elif low == "sandblast" and not has_attack_hit:
                orphans.append({"kind": "skill", "source": name, "groupIndex": group.get("index"), "missingMechanic": "attack_hit", "severity": "medium", "reason": "Active skill 'Sandblast' requires Attack hits for Glory, but no Attack skill is enabled."})
    cfg = raw_mech.get("configInput") or {}
    for key, (reqs, label) in _CONFIG_REQUIREMENTS.items():
        val = cfg.get(key)
        is_on = (isinstance(val, bool) and val) or (isinstance(val, (int, float)) and not isinstance(val, bool) and val > 0)
        if is_on and not any(r in build_wide for r in reqs):
            orphans.append({"kind": "config", "source": key, "value": val, "missingMechanic": label, "severity": "medium", "reason": f"Combat config '{key}' is enabled ({val}) with no active '{label}' producer in the build."})
    return orphans


def analyze_build_mechanics(raw_mech: dict[str, Any]) -> dict[str, Any]:
    """Audit active producers, orphaned passives/supports/skills/config, Meta sockets, and bare skills."""
    build_wide, by_group, from_gear, active_consumers, has_attack_hit = _extract_producers(raw_mech)
    passives, supports = _audit_passives(raw_mech, build_wide), _audit_supports(raw_mech, build_wide, by_group)
    skills_cfg = _audit_skills_and_config(raw_mech, build_wide, has_attack_hit)
    meta, bare = audit_meta_skills(raw_mech), audit_bare_granted_skills(raw_mech, active_consumers)
    has_crit = (not meta["ok"]) or any(x["severity"] == "critical" for x in (*passives, *supports))
    ok = (not has_crit) and not any(x["severity"] == "high" for x in (*passives, *supports))
    warnings = [r["reason"] for r in (*meta["issues"], *passives, *supports, *skills_cfg, *bare)]
    return {
        "ok": ok, "hasCriticalIssues": has_crit,
        "activeProducers": {
            "buildWide": sorted(build_wide),
            "byGroup": {k: sorted(v) for k, v in sorted(by_group.items(), key=lambda kv: int(kv[0]))},
            "fromGearAndPassives": sorted(from_gear),
        },
        "orphanedPassives": passives, "orphanedSupports": supports,
        "orphanedSkillsAndConfig": skills_cfg, "metaSocketAudit": meta,
        "bareGrantedSkills": bare, "warnings": warnings,
    }


def diff_mechanic_consistency(before_raw: dict[str, Any], after_raw: dict[str, Any]) -> dict[str, Any]:
    """Compare before-vs-after build mechanics to detect lost producers and newly orphaned investments."""
    before, after = analyze_build_mechanics(before_raw), analyze_build_mechanics(after_raw)
    b_prods, a_prods = set(before["activeProducers"]["buildWide"]), set(after["activeProducers"]["buildWide"])
    lost, gained = sorted(b_prods - a_prods), sorted(a_prods - b_prods)
    pk = lambda r: (r.get("nodeId"), r.get("rule"), tuple(r.get("missingMechanics") or ()), r.get("ascendancyMismatch", False))
    sk = lambda r: (r.get("skill"), r.get("support"), r.get("rule"), r.get("missingMechanic"))
    ck = lambda r: (r.get("kind"), r.get("source"), r.get("missingMechanic"))
    b_p, a_p = {pk(r): r for r in before["orphanedPassives"]}, {pk(r): r for r in after["orphanedPassives"]}
    b_s, a_s = {sk(r): r for r in before["orphanedSupports"]}, {sk(r): r for r in after["orphanedSupports"]}
    b_c, a_c = {ck(r): r for r in before["orphanedSkillsAndConfig"]}, {ck(r): r for r in after["orphanedSkillsAndConfig"]}
    new_p, new_s, new_c = [r for k, r in a_p.items() if k not in b_p], [r for k, r in a_s.items() if k not in b_s], [r for k, r in a_c.items() if k not in b_c]
    after_nr = {(r.get("nodeId"), r.get("rule")) for r in after["orphanedPassives"]}
    resolved = [
        *[{"category": "passive", **r} for k, r in b_p.items() if k not in a_p and (r.get("nodeId"), r.get("rule")) not in after_nr],
        *[{"category": "support", **r} for k, r in b_s.items() if k not in a_s],
        *[{"category": "consumer", **r} for k, r in b_c.items() if k not in a_c],
    ]
    warnings = ([f"Edit lost active producer(s): {', '.join(lost)}."] if lost else []) + [r["reason"] for r in (*new_p, *new_s, *new_c)]
    return {
        "hasRegressions": bool(lost or new_p or new_s or new_c), "lostProducers": lost, "gainedProducers": gained,
        "newlyOrphanedPassives": new_p, "newlyOrphanedSupports": new_s, "newlyOrphanedConsumers": new_c,
        "resolvedOrphans": resolved, "warnings": warnings,
    }
