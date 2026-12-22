"""Hybrid cross-skill synergy query engine combining PoE2 1.0 packages and live PoB2 introspection."""

from __future__ import annotations

import copy
from collections.abc import Callable
from typing import Any

from ..engine import PobError
from .interactions import interaction_mechanics, matching_profile
from .mechanics import (
    extract_skill_blind_spots,
    match_producer_consumer,
)
from .rules_caster import CASTER_PACKAGES, CROSS_TAG_PACKAGES
from .rules_martial import MARTIAL_PACKAGES

ALL_PACKAGES: tuple[dict[str, Any], ...] = (
    *MARTIAL_PACKAGES,
    *CASTER_PACKAGES,
    *CROSS_TAG_PACKAGES,
)

# INVARIANT: Keep probe pool ascendancy-neutral (never include ascendancy-named skills like Mirage Deadeye).
_MECHANICAL_PROBE_POOL: tuple[str, ...] = (
    "Combat Frenzy", "Rending Dash", "Parry", "Bloodied Blade", "Sandblast", "Perforate",
    "Infernal Cry", "Seismic Cry", "Boneshatter", "Hammer of the Gods", "Sunder", "Shield Wall",
    "Gas Grenade", "Oil Grenade", "Explosive Shot", "Explosive Grenade", "Armour Piercing Rounds", "High Velocity Rounds",
    "Permafrost Bolts", "Fragmentation Rounds", "Galvanic Rounds", "Shockburst Shards",
    "Frost Bomb", "Frost Wall", "Orb of Storms", "Flame Wall", "Spark", "Elemental Weakness", "Despair",
    "Vulnerability", "Sniper's Mark", "Tempest Bell", "Ice Strike", "Charged Staff",
    "Contagion", "Essence Drain", "Dark Effigy", "Withering Presence", "Pain Offering",
    "Unearth", "Detonate Dead", "Cast on Elemental Ailment", "Cast on Critical",
    "Blood Hunt", "Rake", "Summon Squire",
)


def enrich_skill_inspect(raw_inspect: dict[str, Any]) -> dict[str, Any]:
    """Return a shallow copy of skill_inspect output enriched with mechanics and blind-spot notes."""
    out = dict(raw_inspect)
    out["mechanics"] = interaction_mechanics(raw_inspect)
    out["blindSpotNotes"] = extract_skill_blind_spots(raw_inspect)
    return out


def _norm(value: str | None) -> str:
    return (value or "").strip().casefold()


def _package_mentions_skill(package: dict[str, Any], skill_low: str) -> int:
    if any(_norm(s) == skill_low for s in package["skills"]):
        return 6
    enabler_skills = [e["skill"] for e in package["parallelEnablers"]]
    spirit_skills = [s["skill"] for s in package["spiritStack"]]
    if any(_norm(s) == skill_low for s in (*enabler_skills, *spirit_skills)):
        return 3
    if any(skill_low in _norm(s) for s in package["skills"]):
        return 2
    return 0


def match_curated_packages(
    skill: str | None = None,
    ascendancy: str | None = None,
    tag: str | None = None,
) -> list[dict[str, Any]]:
    """Pure-Python curated package lookup; never leaks other ascendancies when ascendancy is set."""
    s_low, a_low, t_low = _norm(skill), _norm(ascendancy), _norm(tag).replace(" ", "_")
    if not (s_low or a_low or t_low):
        return []

    scored: list[tuple[int, int, dict[str, Any]]] = []
    for idx, package in enumerate(ALL_PACKAGES):
        pkg_ascs = [_norm(a) for a in package["ascendancies"]]
        is_cross = len(pkg_ascs) == 0
        if a_low and not is_cross and a_low not in pkg_ascs:
            continue

        score = 0
        asc_hit = bool(a_low and a_low in pkg_ascs)
        skill_hit = _package_mentions_skill(package, s_low) if s_low else 0
        tag_hit = bool(t_low and (t_low in package["tags"] or t_low.replace("_", " ") in package["tags"]))

        if asc_hit:
            score += 10
        if skill_hit:
            score += skill_hit
        if tag_hit:
            score += 4

        if a_low and is_cross and not (skill_hit or tag_hit):
            continue
        if score > 0:
            scored.append((score, -idx, package))

    scored.sort(key=lambda row: (-row[0], -row[1]))
    return [copy.deepcopy(row[2]) for row in scored]


def _safe_call(engine_call: Callable[..., Any], method: str, **kwargs: Any) -> Any:
    try:
        return engine_call(method, **kwargs)
    except (PobError, KeyError, RuntimeError, TypeError, ValueError):
        return None


def _inspect_cached(
    engine_call: Callable[..., Any],
    cache: dict[str, dict[str, Any] | None],
    name: str,
) -> dict[str, Any] | None:
    key = _norm(name)
    if key not in cache:
        cache[key] = _safe_call(engine_call, "skill_inspect", skill=name, includeLevelCurve=False)
    return cache[key]


def _availability_record(name: str, raw: dict[str, Any] | None) -> dict[str, Any]:
    if raw is None:
        return {
            "name": name,
            "availability": "unverified",
            "verified": False,
            "isLineage": False,
            "fromItemOrTree": False,
            "tier": None,
        }
    is_lineage = bool(raw.get("isLineage"))
    tier = raw.get("tier") or 0
    from_item_or_tree = tier == 0 and not is_lineage
    availability = "isLineage" if is_lineage else ("fromItemOrTree" if from_item_or_tree else "verified")
    return {
        "name": raw.get("name") or name,
        "availability": availability,
        "verified": True,
        "isLineage": is_lineage,
        "fromItemOrTree": from_item_or_tree,
        "tier": tier,
    }


def _collect_package_gems(package: dict[str, Any]) -> list[str]:
    names: list[str] = []
    seen: set[str] = set()

    def add(name: str) -> None:
        low = _norm(name)
        if low and low not in seen:
            seen.add(low)
            names.append(name)

    for s in package["skills"]:
        add(s)
    for row in package["parallelEnablers"]:
        add(row["skill"])
        for sup in row.get("supports") or ():
            add(sup)
    for row in package["protectedSupports"]:
        add(row["support"])
        add(row["onSkill"])
    for row in package["spiritStack"]:
        add(row["skill"])
        for sup in row.get("supports") or ():
            add(sup)
    return names


def _validate_package(
    engine_call: Callable[..., Any],
    cache: dict[str, dict[str, Any] | None],
    package: dict[str, Any],
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    validation: dict[str, dict[str, Any]] = {}
    ref_spots: list[dict[str, Any]] = []
    for name in _collect_package_gems(package):
        raw = _inspect_cached(engine_call, cache, name)
        validation[name] = _availability_record(name, raw)
        if raw is not None and not raw.get("support"):
            spots = extract_skill_blind_spots(raw)
            if any(s["severity"] == "warning" for s in spots):
                ref_spots.append({"skill": raw.get("name") or name, "notes": spots})

    for row in package["parallelEnablers"]:
        row["availability"] = validation[row["skill"]]["availability"]
        row["supportAvailability"] = {s: validation[s]["availability"] for s in row.get("supports") or ()}
    for row in package["protectedSupports"]:
        row["availability"] = validation[row["support"]]["availability"]
        row["isLineage"] = validation[row["support"]]["isLineage"]
    for row in package["spiritStack"]:
        row["availability"] = validation[row["skill"]]["availability"]
        row["supportAvailability"] = {s: validation[s]["availability"] for s in row.get("supports") or ()}
    package["catalogValidation"] = validation
    return package, ref_spots


def _dedup_strings(groups: list[list[str]]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for items in groups:
        for text in items:
            if text not in seen:
                seen.add(text)
                out.append(text)
    return out


def _read_active_context(
    engine_call: Callable[..., Any],
    ascendancy: str | None,
) -> tuple[dict[str, Any] | None, str | None, str | None, list[str], dict[str, Any] | None]:
    info = _safe_call(engine_call, "build_info")
    loadout = _safe_call(engine_call, "catalog_loadout")
    if not info and not loadout:
        return None, None, None, [], None

    active_asc = (info or {}).get("ascendancy")
    if ascendancy and active_asc and active_asc != "None" and _norm(active_asc) != _norm(ascendancy):
        return {"matchesRequestedAscendancy": False}, None, None, [], None

    socketed: list[str] = []
    for grp in (loadout or {}).get("skills") or ():
        if grp.get("enabled"):
            for gem in (grp.get("gems") or ())[:1]:
                if gem.get("enabled") and gem.get("name"):
                    socketed.append(gem["name"])
    active_main = (info or {}).get("mainSkill") or (socketed[0] if socketed else None)
    ctx = {
        "matchesRequestedAscendancy": True,
        "className": (info or {}).get("className"),
        "ascendancy": active_asc,
        "level": (info or {}).get("level"),
        "mainSkill": active_main,
        "socketedSkills": socketed,
        "weaponSet": (loadout or {}).get("weaponSet"),
        "weaponSetCount": (loadout or {}).get("weaponSetCount"),
        "slotUsage": (loadout or {}).get("slotUsage"),
    }
    build_spots = _safe_call(engine_call, "audit_blind_spots")
    usable_asc = active_asc if active_asc and active_asc != "None" else None
    return ctx, usable_asc, active_main, socketed, build_spots


def query_synergies(
    engine_call: Callable[..., Any],
    skill: str | None = None,
    ascendancy: str | None = None,
    tag: str | None = None,
    include_active_build: bool = True,
) -> dict[str, Any]:
    """Run live hybrid synergy discovery combining curated PoE2 1.0 packages and PoB2 introspection."""
    cache: dict[str, dict[str, Any] | None] = {}
    active_ctx: dict[str, Any] | None = None
    active_asc: str | None = None
    active_main: str | None = None
    socketed: list[str] = []
    active_spots: dict[str, Any] | None = None

    if include_active_build:
        active_ctx, active_asc, active_main, socketed, active_spots = _read_active_context(engine_call, ascendancy)

    eff_asc = ascendancy or active_asc
    eff_skill = skill or active_main

    queried_raw = _inspect_cached(engine_call, cache, eff_skill) if eff_skill else None
    def mechanics(raw: dict[str, Any]) -> dict[str, Any]:
        effect = None
        if raw.get("grantedEffectId") == "ExplosiveShotAmmoPlayer":
            effect = _inspect_cached(engine_call, cache, "ExplosiveShotPlayer")
        return interaction_mechanics(raw, effect)

    queried_mech = mechanics(queried_raw) if queried_raw else None
    queried_spots = extract_skill_blind_spots(queried_raw) if queried_raw else []

    matched = match_curated_packages(skill=eff_skill, ascendancy=eff_asc, tag=tag)
    validated_packages: list[dict[str, Any]] = []
    ref_spots_by_skill: dict[str, dict[str, Any]] = {}
    for package in matched:
        v_pkg, ref_spots = _validate_package(engine_call, cache, package)
        validated_packages.append(v_pkg)
        for spot in ref_spots:
            ref_spots_by_skill.setdefault(spot["skill"], spot)

    protected_enablers: list[dict[str, Any]] = []
    seen_prot: set[tuple[str, str]] = set()
    for package in validated_packages:
        for row in package["protectedSupports"]:
            key = (_norm(row["support"]), _norm(row["onSkill"]))
            if key not in seen_prot:
                seen_prot.add(key)
                protected_enablers.append(dict(row, source="package"))

    if queried_raw and not queried_raw.get("support"):
        live_sups = _safe_call(engine_call, "gems_supports", skill=queried_raw["name"], includeLineage=True, limit=100)
        for row in (live_sups or {}).get("supports") or ():
            roles = row.get("enablerRoles") or []
            if not roles:
                continue
            key = (_norm(row["name"]), _norm(queried_raw["name"]))
            if key not in seen_prot and len(protected_enablers) < 20:
                seen_prot.add(key)
                protected_enablers.append({
                    "support": row["name"],
                    "onSkill": queried_raw["name"],
                    "roles": roles,
                    "isLineage": bool(row.get("isLineage")),
                    "availability": "isLineage" if row.get("isLineage") else "verified",
                    "reason": f"Live compatible enabler support ({', '.join(roles)})",
                    "source": "live_catalog",
                })

    chains: list[dict[str, Any]] = []
    if queried_raw and queried_mech:
        pool_names = list(dict.fromkeys((*socketed, *_MECHANICAL_PROBE_POOL)))
        candidates: list[dict[str, Any]] = []
        for cand_name in pool_names:
            raw = _inspect_cached(engine_call, cache, cand_name)
            if raw is not None:
                candidates.append(matching_profile(raw.get("name") or cand_name, mechanics(raw)))
        chains = match_producer_consumer(matching_profile(queried_raw["name"], queried_mech), candidates)[:12]

        socketed_names = {_norm(name) for name in socketed}
        for chain in chains:
            chain["source"] = "socketed" if _norm(chain["skill"]) in socketed_names else "suggested"

    spirit_stack: list[dict[str, Any]] = []
    seen_spirit: set[str] = set()
    for package in validated_packages:
        for row in package["spiritStack"]:
            key = _norm(row["skill"])
            if key not in seen_spirit:
                seen_spirit.add(key)
                spirit_stack.append(row)

    return {
        "query": {"skill": eff_skill, "ascendancy": eff_asc, "tag": tag},
        "activeContext": active_ctx,
        "queryMechanics": queried_mech,
        "packages": validated_packages,
        "producerConsumerChains": chains,
        "protectedEnablers": protected_enablers,
        "recommendedSpiritStack": spirit_stack,
        "companionAndUniqueKits": _dedup_strings([p["companionAndUniqueKits"] for p in validated_packages]),
        "weaponSetHints": _dedup_strings([p["weaponSetHints"] for p in validated_packages]),
        "antiSynergies": _dedup_strings([p["antiSynergies"] for p in validated_packages]),
        "blindSpots": {
            "queriedSkill": queried_spots,
            "referencedSkills": list(ref_spots_by_skill.values())[:10],
            "activeBuild": active_spots,
        },
    }
