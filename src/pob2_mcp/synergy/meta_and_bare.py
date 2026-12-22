"""Meta-skill shared 5-socket ceiling and bare granted-skill auditors."""

from __future__ import annotations

from typing import Any

META_SHARED_SOCKET_CAP = 5

_STANDALONE_ATTACK_METAS = frozenset({
    "pounce", "hand of chayula", "hollow form", "weaver's trap",
})
_COMPANION_METAS = frozenset({
    "summon squire", "dead ringer", "demon magus", "keeper of the flame", "spirit vessel",
})
_COMPANION_LABEL_TOKENS = ("squire", "companion", "minion")
_PASSIVE_AURA_SKIP = frozenset({
    "discipline", "purity of fire", "purity of ice", "purity of lightning",
    "malice", "impurity", "transience", "life remnants", "sorcery ward", "blood of the arena",
})


def _matches_meta_req_types(active_types: set[str], req_types: list[str]) -> bool:
    if not req_types:
        return True
    if not any(tok in ("AND", "OR", "NOT") for tok in req_types):
        return any(tok in active_types for tok in req_types)
    stack: list[bool] = []
    for tok in req_types:
        if tok == "AND" and len(stack) >= 2:
            b, a = stack.pop(), stack.pop()
            stack.append(a and b)
        elif tok == "OR" and len(stack) >= 2:
            b, a = stack.pop(), stack.pop()
            stack.append(a or b)
        elif tok == "NOT" and stack:
            stack.append(not stack.pop())
        else:
            stack.append(tok in active_types)
    return any(stack) if stack else False


def audit_meta_skills(raw_mech: dict[str, Any]) -> dict[str, Any]:
    """Audit all enabled Meta skills for 5-socket over-cap, bare groups, and split companions."""
    enabled = [g for g in (raw_mech.get("groups") or []) if g.get("enabled", True)]
    main_actives = {
        (a.get("name") or "").casefold()
        for g in enabled if g.get("main")
        for a in (g.get("socketedActives") or []) if a.get("name")
    }

    meta_groups: list[dict[str, Any]] = []
    issues: list[dict[str, Any]] = []
    companions: list[tuple[dict[str, Any], str, bool, list[str]]] = []

    for group in enabled:
        if group.get("isMeta") is not True:
            continue
        actives = list(group.get("socketedActives") or [])
        supports = list(group.get("socketedSupports") or [])
        base = actives[0] if actives else {}
        base_name = base.get("name") or group.get("label") or f"Group {group.get('index')}"
        extra_actives = [a["name"] for a in actives[1:] if a.get("name")]
        sup_names = [s["name"] for s in supports if s.get("name")]
        raw_count = group.get("nonBaseGemCount")
        non_base = int(raw_count) if isinstance(raw_count, int) else (len(extra_actives) + len(sup_names))

        base_types = set(base.get("skillTypes") or ())
        base_tags = {t.lower() for t in (base.get("tags") or ())}
        is_standalone = base_name.lower() in _STANDALONE_ATTACK_METAS or "Attack" in base_types
        is_companion = (
            base_name.lower() in _COMPANION_METAS
            or "CreatesCompanion" in base_types
            or "companion" in base_tags
        )

        meta_groups.append({
            "groupIndex": group.get("index"),
            "skill": base_name,
            "source": group.get("source"),
            "weaponSets": list(group.get("weaponSets") or []),
            "socketedActives": extra_actives,
            "socketedSupports": sup_names,
            "nonBaseGemCount": non_base,
            "maxSharedSockets": META_SHARED_SOCKET_CAP,
            "remainingSockets": META_SHARED_SOCKET_CAP - non_base,
            "isCompanion": is_companion,
            "isStandaloneAttack": is_standalone,
        })

        if non_base > META_SHARED_SOCKET_CAP:
            issues.append({
                "groupIndex": group.get("index"),
                "skill": base_name,
                "rule": "meta_socket_cap_exceeded",
                "severity": "critical",
                "nonBaseGemCount": non_base,
                "maxSharedSockets": META_SHARED_SOCKET_CAP,
                "reason": (
                    f"Meta skill '{base_name}' has {non_base} shared gems "
                    f"({len(extra_actives)} active + {len(sup_names)} support), exceeding the "
                    f"{META_SHARED_SOCKET_CAP}-socket ceiling by {non_base - META_SHARED_SOCKET_CAP}."
                ),
            })

        if len(actives) <= 1:
            severity = "medium" if is_standalone else "high"
            reason = (
                f"Standalone Attack Meta skill '{base_name}' has 0 socketed skills; "
                f"socketing a compatible skill activates its Meta trigger within the {META_SHARED_SOCKET_CAP}-socket cap."
                if is_standalone
                else f"Meta skill '{base_name}' has 0 socketed active skills; "
                f"socket a compatible active skill inside '{base_name}' (up to {META_SHARED_SOCKET_CAP} shared sockets)."
            )
            issues.append({
                "groupIndex": group.get("index"),
                "skill": base_name,
                "rule": "bare_meta_skill",
                "severity": severity,
                "reason": reason,
            })

        if is_companion:
            companions.append((group, base_name, bool(extra_actives), list(group.get("metaReqSkillTypes") or [])))

    seen_splits: set[tuple[Any, Any]] = set()
    for comp_group, comp_name, comp_has_active, comp_reqs in companions:
        comp_idx = comp_group.get("index")
        for other in enabled:
            other_idx = other.get("index")
            if other_idx == comp_idx or other.get("source") is not None or other.get("isMeta") is True:
                continue
            other_actives = list(other.get("socketedActives") or [])
            if not other_actives:
                continue
            label = other.get("label") or ""
            label_match = any(tok in label.lower() for tok in _COMPANION_LABEL_TOKENS)
            dup_match = (
                not other.get("main")
                and not comp_has_active
                and any(
                    (a.get("name") or "").casefold() in main_actives
                    and _matches_meta_req_types(set(a.get("skillTypes") or ()), comp_reqs)
                    for a in other_actives
                )
            )
            if (label_match or dup_match) and (comp_idx, other_idx) not in seen_splits:
                seen_splits.add((comp_idx, other_idx))
                other_skill = other_actives[0].get("name") or label
                issues.append({
                    "groupIndex": other_idx,
                    "metaGroupIndex": comp_idx,
                    "skill": other_skill,
                    "metaSkill": comp_name,
                    "label": label,
                    "rule": "split_companion_meta_group",
                    "severity": "high",
                    "reason": (
                        f"Player-socketed group '{label or other_skill}' (group {other_idx}) splits '{other_skill}' "
                        f"out of Meta companion '{comp_name}', burning 1 of the 9 active skill slots instead of "
                        f"sharing '{comp_name}'s {META_SHARED_SOCKET_CAP} sockets."
                    ),
                })

    return {
        "ok": not any(i["severity"] == "critical" for i in issues),
        "totalMetaSkills": len(meta_groups),
        "groups": meta_groups,
        "issues": issues,
    }


def audit_bare_granted_skills(
    raw_mech: dict[str, Any], active_consumers: set[str] | None = None,
) -> list[dict[str, Any]]:
    """Flag usable bare non-Meta weapon/item/tree-granted skills with free support suggestions."""
    consumers = {c.lower() for c in (active_consumers or set())}
    findings: list[dict[str, Any]] = []
    for group in raw_mech.get("groups") or []:
        if (
            not group.get("enabled", True)
            or group.get("isBareUsable") is not True
            or group.get("isMeta") is True
            or group.get("noSupports") is True
            or group.get("source") in ("Explode", "Thorns")
            or group.get("socketedSupports")
        ):
            continue
        actives = list(group.get("socketedActives") or [])
        if not actives or actives[0].get("cannotBeSupported") is True:
            continue
        skill_name = actives[0].get("name") or group.get("label") or ""
        skill_low = skill_name.lower()
        if skill_low in _PASSIVE_AURA_SKIP or skill_low.startswith("purity of "):
            continue
        is_parry_payoff = skill_low == "parry" and "parried" in consumers
        severity = "high" if is_parry_payoff else "medium"
        reason = (
            "Active 'Parry' has 0 supports while the build consumes Parried; "
            "socket free 0-Spirit supports (e.g. Shattering Parry) for Armour Break / utility."
            if is_parry_payoff
            else f"Usable granted skill '{skill_name}' ({group.get('source')}) has 0 supports; "
            "socket free 0-Spirit utility or damage supports."
        )
        findings.append({
            "groupIndex": group.get("index"),
            "skill": skill_name,
            "source": group.get("source"),
            "slot": group.get("slot"),
            "weaponSets": list(group.get("weaponSets") or []),
            "severity": severity,
            "reason": reason,
            "suggestedSupports": list(group.get("bareSuggestions") or []),
        })
    return findings
