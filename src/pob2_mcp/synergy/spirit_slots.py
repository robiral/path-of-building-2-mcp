"""Spirit budget, skill-slot cap, Lineage limit, and utility gem-level analysis."""

from __future__ import annotations

from typing import Any

CAMPAIGN_SPIRIT_NOTE = "100 base campaign Spirit: Act 1 +30, Act 3 +30, Interlude 3 +40"
SLOT_CAP_NOTE = (
    "Base 9 active skill slots (+1 per Unset Ring, +2 Gemling Legionnaire Gem Studded). "
    "Item- and tree-granted skills (fromItem/fromTree: e.g. Sigil of Power, Summon Squire, "
    "Called Shots, Life Remnants) do not consume active skill slots."
)
MAX_CHARM_SLOTS = 3
SACRED_FLOW_PER_EMPTY_CHARM = 40
ENDGAME_CAP_ENEMY_LEVEL = 79
ATTR_KEYS = ("Str", "Dex", "Int")

_ASCENDANCY_SPIRIT_RULES: tuple[tuple[str, str, str], ...] = (
    ("Tactician", "A Solid Plan", "50% less Spirit reservation on persistent buff skills (0.5x multiplier)."),
    ("Smith of Kitava", "Tribute to Utula", "+30% increased maximum Spirit."),
    ("Shaman", "Sacred Flow", "+40 Spirit per empty Charm slot, capped at +120 Spirit (CharmLimit = 3)."),
    ("Invoker", "Lead me through Grace...", "Grants Spirit from Body Armour Evasion/ES; cannot gain Spirit from equipment."),
    ("Infernalist", "Beidat's Will", "Reserves 25% of maximum Life for +1 maximum Spirit per 25 maximum Life."),
)

_UTILITY_QUALITY_NOTES: dict[str, str] = {
    "Combat Frenzy": "20% quality grants +10% chance to gain an additional Frenzy Charge at any gem level.",
    "Wind Dancer": "20% quality grants +1 maximum Gale Force stage at any gem level.",
    "Blink": "20% quality improves cooldown utility without raising INT requirements.",
    "Orb of Storms": "20% quality improves bolt utility without high INT investment.",
    "Profane Ritual": "20% quality improves charge/ritual utility without high INT investment.",
    "Flame Wall": "20% quality boosts utility scaling without high INT investment.",
    "Unearth": "20% quality improves utility scaling without heavy INT investment.",
    "Sniper's Mark": "20% quality scales Mark utility while keeping DEX requirements manageable.",
    "Voltaic Mark": "20% quality scales shock Mark utility while keeping DEX/INT requirements manageable.",
    "Freezing Mark": "20% quality scales freeze Mark utility while keeping DEX/INT requirements manageable.",
    "Herald of Blood": "20% quality boosts bleed explosion utility without straining off-attribute caps.",
    "Herald of Ice": "20% quality boosts shatter utility without straining off-attribute caps.",
    "Herald of Thunder": "20% quality boosts bolt utility without straining off-attribute caps.",
    "Herald of Ash": "20% quality boosts overkill ignite utility without straining off-attribute caps.",
    "Herald of Plague": "20% quality boosts poison spread utility without straining off-attribute caps.",
    "Scavenged Plating": "20% quality scales armour buff utility without high STR requirements.",
    "Ghost Dance": "20% quality scales Ghost Shroud utility without high DEX/INT requirements.",
    "Grim Feast": "20% quality scales Remnant utility without high INT requirements.",
    "Charge Regulation": "20% quality scales charge buff utility at any gem level.",
}


def _int(value: Any, default: int = 0) -> int:
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else default


def _gem_reqs(row: dict[str, Any]) -> dict[str, int]:
    return {attr: _int(row.get(f"req{attr}")) for attr in ATTR_KEYS}


def _fits_attrs(reqs: dict[str, int], attrs: dict[str, int]) -> bool:
    return all(reqs[a] <= attrs[a] for a in ATTR_KEYS if reqs[a] > 0)


def _ascendancy_spirit_notes(ascendancy: str, notables: set[str], charms: dict[str, Any]) -> list[dict[str, Any]]:
    charm_limit, empty_charms = _int(charms.get("limit"), 1), _int(charms.get("empty"))
    effective_empty = max(0, min(empty_charms, MAX_CHARM_SLOTS))
    notes: list[dict[str, Any]] = []
    for asc_name, notable, effect in _ASCENDANCY_SPIRIT_RULES:
        allocated = notable in notables
        if ascendancy != asc_name and not allocated:
            continue
        entry: dict[str, Any] = {"ascendancy": asc_name, "notable": notable, "allocated": allocated, "effect": effect}
        if notable == "Sacred Flow":
            entry.update({
                "charmLimit": charm_limit, "charmLimitCap": MAX_CHARM_SLOTS,
                "emptyCharms": empty_charms, "effectiveEmptyCharms": effective_empty,
                "spiritBonus": effective_empty * SACRED_FLOW_PER_EMPTY_CHARM,
                "maxSpiritBonus": MAX_CHARM_SLOTS * SACRED_FLOW_PER_EMPTY_CHARM,
            })
        notes.append(entry)
    return notes


def _group_reservations(groups: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for grp in groups:
        s_flat, s_pct, sup_flat = _int(grp.get("spiritFlat")), float(grp.get("spiritPercent") or 0), _int(grp.get("supportSpiritFlat"))
        if s_flat <= 0 and s_pct <= 0 and sup_flat <= 0:
            continue
        gems = grp.get("gems") or []
        active = next((g.get("name") for g in gems if not g.get("support") and g.get("name")), None)
        skill_name = active or (gems[0].get("name") if gems else "") or grp.get("label") or ""
        rows.append({
            "index": _int(grp.get("index")), "label": grp.get("label") or skill_name,
            "skill": skill_name, "enabled": bool(grp.get("enabled")),
            "weaponSets": list(grp.get("weaponSets") or []), "spiritFlat": s_flat,
            "spiritPercent": s_pct, "supportSpiritFlat": sup_flat,
            "reservationMultiplier": float(grp.get("reservationMultiplier") or 1),
        })
    return rows


def _highest_other_attr_reqs(groups: list[dict[str, Any]]) -> dict[str, int]:
    peaks = {attr: 0 for attr in ATTR_KEYS}
    for grp in groups:
        for gem in (grp.get("gems") or []) if grp.get("enabled") else ():
            if gem.get("enabled") and not gem.get("support"):
                for attr in ATTR_KEYS:
                    peaks[attr] = max(peaks[attr], _int(gem.get(f"req{attr}")))
    return peaks


def _evaluate_cap_floor(gem: dict[str, Any], enemy_level: int) -> dict[str, Any] | None:
    cap = gem.get("targetLevelCap")
    if enemy_level >= ENDGAME_CAP_ENEMY_LEVEL and isinstance(cap, (int, float)) and 0 < cap < enemy_level:
        curve = sorted(gem.get("levelCurve") or [], key=lambda r: _int(r.get("level")))
        rec_level = 18
        for row in curve:
            row_cap = row.get("targetLevelCap")
            if isinstance(row_cap, (int, float)) and (row_cap == 0 or row_cap >= enemy_level):
                rec_level = max(18, _int(row.get("level"), 18))
                break
        cur_level = _int(gem.get("level"), 1)
        return {
            "gem": gem["name"], "rule": "endgame_cap_floor_l18", "severity": "critical",
            "currentLevel": cur_level, "currentCap": int(cap), "enemyLevel": enemy_level,
            "recommendedLevel": rec_level, "recommendedQuality": 20,
            "reason": (
                f"Never down-level '{gem['name']}' below L{rec_level} against enemy level {enemy_level}: "
                f"at L{cur_level} its target-level cap is {int(cap)}, causing it to fail on endgame targets. "
                f"Use L{rec_level} + 20% quality to clear the cap without L19-20 cost/attribute spikes."
            ),
        }
    return None


def _evaluate_minion_level(gem: dict[str, Any], effective_level: int) -> dict[str, Any] | None:
    if not gem.get("isMinionReservation"):
        return None
    curve = sorted(gem.get("levelCurve") or [], key=lambda r: _int(r.get("level")))
    spirit_rows = [r for r in curve if isinstance(r.get("spiritReservationFlat"), (int, float))]
    if not spirit_rows:
        return None
    l1_row = spirit_rows[0]
    l20_row = next((r for r in spirit_rows if _int(r.get("level")) == 20), spirit_rows[-1])
    usable = [r for r in spirit_rows if _int(r.get("levelRequirement")) <= effective_level]
    best_row = usable[-1] if usable else spirit_rows[0]
    cur_level, rec_level = _int(gem.get("level"), 1), _int(best_row.get("level"), 1)
    if cur_level >= rec_level:
        return None
    cur_spirit = _int(gem.get("spiritFlat"))
    if cur_spirit <= 0:
        cur_row = next((r for r in spirit_rows if _int(r.get("level")) == cur_level), l1_row)
        cur_spirit = _int(cur_row.get("spiritReservationFlat"))
    l1_spirit, l20_spirit = _int(l1_row.get("spiritReservationFlat")), _int(l20_row.get("spiritReservationFlat"))
    max_spirit = _int(best_row.get("spiritReservationFlat"))
    savings = max(0, cur_spirit - max_spirit)
    l1_to_l20_pct = round((l1_spirit - l20_spirit) / l1_spirit * 100.0, 1) if l1_spirit > 0 else 0.0
    return {
        "gem": gem["name"], "rule": "minion_max_level_spirit", "severity": "high",
        "currentLevel": cur_level, "recommendedLevel": rec_level,
        "currentSpirit": cur_spirit, "maxLevelSpirit": max_spirit, "spiritSavings": savings,
        "l1Spirit": l1_spirit, "l20Spirit": l20_spirit, "l1ToL20ReductionPct": l1_to_l20_pct,
        "reason": (
            f"Never keep persistent minion '{gem['name']}' at low level (L{cur_level}, {cur_spirit} Spirit): "
            f"Spirit drops {l1_to_l20_pct:.1f}% from L1 ({l1_spirit}) to L20 ({l20_spirit}), saving "
            f"{savings} Spirit/minion at L{rec_level} ({max_spirit}); critical for summoners and Abyssal Lich Umbral Well."
        ),
    }


def _has_target_cap_stat(gem: dict[str, Any]) -> bool:
    return gem.get("targetLevelCap") is not None or any(
        row.get("targetLevelCap") is not None for row in (gem.get("levelCurve") or [])
    )


def _evaluate_low_level_utility(
    gem: dict[str, Any], attrs: dict[str, int], dominant_attr: str, other_peaks: dict[str, int],
) -> dict[str, Any] | None:
    name = gem.get("name") or ""
    quality_note = _UTILITY_QUALITY_NOTES.get(name)
    if not quality_note or gem.get("support") or gem.get("isMinionReservation") or _has_target_cap_stat(gem):
        return None
    curve = sorted(gem.get("levelCurve") or [], key=lambda r: _int(r.get("level")))
    if not curve:
        return None
    cur_level, cur_qual, cur_reqs = _int(gem.get("level"), 1), _int(gem.get("quality")), _gem_reqs(gem)
    l20_reqs = _gem_reqs(next((r for r in curve if _int(r.get("level")) == 20), curve[-1]))
    cur_deficit, l20_deficit = not _fits_attrs(cur_reqs, attrs), not _fits_attrs(l20_reqs, attrs)
    off_attr_pressure = any(
        (cur_reqs[a] > 0 or l20_reqs[a] > 0)
        and (a != dominant_attr or any(other_peaks[o] >= 100 for o in ATTR_KEYS if o != a))
        and (cur_reqs[a] >= 100 or (attrs[a] > 0 and cur_reqs[a] >= 0.75 * attrs[a]) or l20_reqs[a] > attrs[a])
        for a in ATTR_KEYS
    )
    safe_rows = [r for r in curve if _fits_attrs(_gem_reqs(r), attrs)]
    sweet_spot = [r for r in safe_rows if 10 <= _int(r.get("level")) <= 12]
    target_row = sweet_spot[-1] if sweet_spot else (safe_rows[-1] if safe_rows else curve[0])
    rec_level, rec_reqs = _int(target_row.get("level"), min(cur_level, 10)), _gem_reqs(target_row)
    should_downlevel = (cur_deficit or l20_deficit or off_attr_pressure) and cur_level > rec_level
    attr_savings = {a: cur_reqs[a] - rec_reqs[a] for a in ATTR_KEYS if cur_reqs[a] > rec_reqs[a]} if should_downlevel else {}

    if should_downlevel and attr_savings:
        saved_text = ", ".join(f"-{v} {k}" for k, v in attr_savings.items())
        return {
            "gem": name, "rule": "low_level_utility_20q", "severity": "high" if cur_deficit else "medium",
            "currentLevel": cur_level, "currentQuality": cur_qual, "recommendedLevel": rec_level,
            "recommendedQuality": 20, "attrSavings": attr_savings,
            "reason": (
                f"Keep utility gem '{name}' at L{rec_level} + 20% quality instead of L{cur_level} "
                f"(saves {saved_text} against off-attribute pressure). {quality_note}"
            ),
        }
    if cur_qual < 20:
        return {
            "gem": name, "rule": "low_level_utility_20q", "severity": "low",
            "currentLevel": cur_level, "currentQuality": cur_qual, "recommendedLevel": cur_level,
            "recommendedQuality": 20, "attrSavings": {},
            "reason": f"Upgrade '{name}' from {cur_qual}% to 20% quality while keeping L{cur_level}. {quality_note}",
        }
    return None


def _attach_mechanic_audit(
    result: dict[str, Any], warnings: list[dict[str, Any]], mech_audit: dict[str, Any],
) -> None:
    meta = mech_audit.get("metaSocketAudit") or {}
    for row in (*meta.get("issues", ()), *mech_audit.get("orphanedPassives", ()), *mech_audit.get("orphanedSupports", ())):
        if row.get("severity") == "critical":
            warnings.append({"rule": row.get("rule") or "mechanic_critical", "severity": "critical", "message": row.get("reason") or ""})
    result["metaSocketAudit"] = meta
    result["bareGrantedSkills"] = list(mech_audit.get("bareGrantedSkills") or [])
    result["mechanicConsistency"] = {
        k: mech_audit[k]
        for k in ("ok", "hasCriticalIssues", "activeProducers", "orphanedPassives", "orphanedSupports", "orphanedSkillsAndConfig")
    }
    if meta.get("ok") is False or mech_audit.get("hasCriticalIssues") is True:
        result["ok"] = False


def analyze_spirit_and_slots(
    raw_audit: dict[str, Any],
    target_level: int | None = None,
    enemy_level: int = 82,
    mech_audit: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Audit Spirit budget, skill-slot cap, Lineage limits, and utility gem levels."""
    ascendancy, char_level = raw_audit.get("ascendancy") or "", _int(raw_audit.get("level"), 1)
    effective_level = target_level if target_level is not None else char_level
    raw_attrs = raw_audit.get("attributes") or {}
    attrs = {a: _int(raw_attrs.get(a)) for a in ATTR_KEYS}
    dominant_attr = max(ATTR_KEYS, key=lambda a: (attrs[a], -ATTR_KEYS.index(a)))

    raw_spirit = raw_audit.get("spirit") or {}
    total_spirit, reserved_spirit = _int(raw_spirit.get("total")), _int(raw_spirit.get("reserved"))
    unreserved_spirit = _int(raw_spirit.get("unreserved"), total_spirit - reserved_spirit)
    deficit = max(0, -unreserved_spirit)
    required_spirit = total_spirit - unreserved_spirit

    groups, notables = list(raw_audit.get("groups") or []), set(raw_audit.get("allocatedNotables") or [])
    charms = raw_audit.get("charms") or {}
    raw_slots = raw_audit.get("slots") or {}
    used_slots, max_slots = _int(raw_slots.get("used")), _int(raw_slots.get("max"), 9)

    lineage_equipped = list(raw_audit.get("lineageSupports") or [])
    lineage_by_name = {row["name"]: row for row in lineage_equipped if row.get("name")}
    duplicates = sorted(
        set(raw_audit.get("duplicateLineage") or [])
        | {name for name, row in lineage_by_name.items() if _int(row.get("count")) > 1}
    )

    warnings: list[dict[str, Any]] = []
    if unreserved_spirit < 0:
        warnings.append({
            "rule": "spirit_over_budget", "severity": "critical",
            "message": f"Spirit over budget by {deficit} (requires {required_spirit} / total {total_spirit}).",
        })
    if used_slots > max_slots:
        warnings.append({
            "rule": "skill_slot_over_cap", "severity": "critical",
            "message": f"Active skill slots over cap ({used_slots}/{max_slots}; {used_slots - max_slots} excess).",
        })
    for name in duplicates:
        row = lineage_by_name.get(name, {})
        count, indices = _int(row.get("count"), 2), list(row.get("groupIndices") or [])
        warnings.append({
            "rule": "duplicate_lineage_support", "severity": "critical", "gem": name,
            "count": count, "groupIndices": indices,
            "message": f"Duplicate Lineage Support '{name}' ({count}x in groups {indices}); MaxLineageCount = 1.",
        })

    other_peaks = _highest_other_attr_reqs(groups)
    recommendations: list[dict[str, Any]] = []
    for grp in groups:
        for gem in (grp.get("gems") or []) if grp.get("enabled") else ():
            if not gem.get("enabled"):
                continue
            for rec in (
                _evaluate_cap_floor(gem, enemy_level),
                _evaluate_minion_level(gem, effective_level),
                _evaluate_low_level_utility(gem, attrs, dominant_attr, other_peaks),
            ):
                if rec:
                    recommendations.append(rec)
                    if rec["severity"] in ("critical", "high"):
                        warnings.append({"rule": rec["rule"], "severity": rec["severity"], "gem": rec["gem"], "message": rec["reason"]})

    charm_limit = _int(charms.get("limit"), 1)
    effective_limit = min(charm_limit, MAX_CHARM_SLOTS)
    equipped = _int(charms.get("equipped"))
    available = max(0, effective_limit - equipped)
    excess = max(0, equipped - effective_limit)
    if excess:
        warnings.append({
            "rule": "charm_slot_over_cap", "severity": "critical",
            "message": f"Equipped charms exceed capacity ({equipped}/{effective_limit}). Active charms are unknown.",
        })
    result: dict[str, Any] = {
        "className": raw_audit.get("className"), "ascendancy": ascendancy,
        "level": char_level, "targetLevel": effective_level, "enemyLevel": enemy_level,
        "spirit": {
            "total": total_spirit, "reserved": reserved_spirit, "unreserved": unreserved_spirit,
            "required": required_spirit, "deficit": deficit, "status": "over_budget" if unreserved_spirit < 0 else "ok",
            "campaignSpiritNote": CAMPAIGN_SPIRIT_NOTE,
            "groupReservations": _group_reservations(groups),
            "ascendancyModifiers": _ascendancy_spirit_notes(ascendancy, notables, charms),
        },
        "slots": {
            "used": used_slots, "max": max_slots, "remaining": max_slots - used_slots,
            "overCap": used_slots > max_slots, "excludedFromCap": list(raw_slots.get("excludedFromCap") or []),
            "capNote": SLOT_CAP_NOTE,
        },
        "lineage": {"maxPerName": 1, "equipped": lineage_equipped, "duplicates": duplicates, "hasDuplicates": bool(duplicates)},
        "charms": {
            "limit": charm_limit, "effectiveLimit": effective_limit, "equipped": equipped,
            "nativeEmpty": charms.get("nativeEmpty", charms.get("empty")),
            "empty": available, "available": available, "excess": excess,
        },
        "gemLevelRecommendations": recommendations,
        "warnings": warnings,
        "ok": not any(w["severity"] == "critical" for w in warnings),
    }
    if mech_audit is not None:
        _attach_mechanic_audit(result, warnings, mech_audit)
    return result
