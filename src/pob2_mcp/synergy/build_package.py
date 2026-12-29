"""Synergy plan builder, stage intelligence probes, and rollback-safe enabler socketing."""

from __future__ import annotations

import asyncio
from typing import Any

from ..engine import PobEngine, PobError
from .graph import match_curated_packages, query_synergies
from .spirit_slots import _UTILITY_QUALITY_NOTES, analyze_spirit_and_slots

_ATTR_KEYS, _MAX_SYNERGY_GROUPS, _SYNERGY_PREFIX = ("Str", "Dex", "Int"), 5, "synergy:"
_STAGE_KEYS = ("stats", "combat", "failures", "points", "active", "level", "skill", "ascendancy")
_MINION_SKIP_REASON = "Minion active skill sets sustainKnown=false in PoB2 boss sustain model"


def _offline_synergy_plan(ascendancy: str, skill: str) -> dict[str, Any]:
    pkgs = match_curated_packages(skill=skill, ascendancy=ascendancy)
    prot = {(r["support"].casefold(), r["onSkill"].casefold()): {**r, "source": "package"} for p in pkgs for r in p["protectedSupports"]}
    spirit = {r["skill"].casefold(): r for p in pkgs for r in p["spiritStack"]}
    return {
        "query": {"skill": skill, "ascendancy": ascendancy, "tag": None}, "activeContext": None, "packages": pkgs,
        "producerConsumerChains": [], "protectedEnablers": list(prot.values()), "recommendedSpiritStack": list(spirit.values()),
        "companionAndUniqueKits": list(dict.fromkeys(x for p in pkgs for x in p["companionAndUniqueKits"])),
        "weaponSetHints": list(dict.fromkeys(x for p in pkgs for x in p["weaponSetHints"])),
        "antiSynergies": list(dict.fromkeys(x for p in pkgs for x in p["antiSynergies"])),
        "blindSpots": {"queriedSkill": [], "referencedSkills": [], "activeBuild": None},
    }


async def build_synergy_plan(ascendancy: str, skill: str, engine: Any | None = None) -> dict[str, Any]:
    """Build a synergy plan using a real PobEngine when present or pure-Python curated rules."""
    if isinstance(engine, PobEngine):
        try:
            return await asyncio.to_thread(query_synergies, engine.call, skill=skill, ascendancy=ascendancy, include_active_build=False)
        except (KeyError, PobError):
            pass
    return _offline_synergy_plan(ascendancy, skill)


async def _probe(engine: Any, method: str, **kwargs: Any) -> Any:
    try:
        return await engine.acall(method, **kwargs)
    except (KeyError, PobError):
        return None


async def attach_stage_intelligence(engine: Any, stage: dict[str, Any], ascendancy: str, skill: str) -> None:
    """Attach read-only PoB2 blind-spot and Spirit/slot audit telemetry to a generated stage."""
    del ascendancy, skill
    if (spots := await _probe(engine, "audit_blind_spots")) is not None:
        stage["blindSpots"] = spots
    if (raw_audit := await _probe(engine, "audit_spirit_slots")) is not None:
        stage["spiritAudit"] = analyze_spirit_and_slots(raw_audit, target_level=stage.get("level"), enemy_level=int(stage.get("level") or 82))


def _screen_candidate(
    inspected: dict[str, Any] | None, raw_audit: dict[str, Any], prior: dict[str, Any] | None, level: int, is_buff: bool, note: str
) -> tuple[int, int, int, str | None]:
    slots = raw_audit.get("slots") or {}
    if prior is None and int(slots.get("used") or 0) >= int(slots.get("max") or 9):
        return 0, 0, 0, "Skill slot cap reached"
    if inspected is None or inspected.get("support") or int(inspected.get("tier") or 0) <= 0:
        return 0, 0, 0, "Not a standalone socketable active gem"
    tags = {str(t).casefold() for t in (inspected.get("tags") or ())}
    curve = sorted(inspected.get("levelCurve") or (), key=lambda r: int(r.get("level") or 0))
    sp_rows = [int(r["spiritReservationFlat"]) for r in curve if isinstance(r.get("spiritReservationFlat"), (int, float))]
    if tags & {"minion", "minions"} or "CreatesMinion" in (inspected.get("skillTypes") or ()) or (len(sp_rows) >= 2 and sp_rows[-1] < sp_rows[0]):
        return 0, 0, 0, _MINION_SKIP_REASON
    eligible = [r for r in curve if int(r.get("level") or 0) >= max(1, int(inspected.get("tier") or 1))]
    attrs = raw_audit.get("attributes") or {}
    has_cap, note_low, dom = any(r.get("targetLevelCap") is not None for r in curve), note.casefold(), max(_ATTR_KEYS, key=lambda a: int(attrs.get(a) or 0))
    is_util = not has_cap and (is_buff or (inspected.get("name") or "") in _UTILITY_QUALITY_NOTES or "low-level" in note_low or "l10-12" in note_low)
    off_attr = bool(eligible) and any(int(eligible[-1].get(f"req{a}") or 0) > 0 and (a != dom or int(eligible[-1].get(f"req{a}") or 0) > int(attrs.get(a) or 0)) for a in _ATTR_KEYS)
    cap_lvl = min(level, 12) if (is_util and (off_attr or "low-level" in note_low or "l10-12" in note_low)) else level
    fitting = [r for r in eligible if int(r.get("level") or 0) <= cap_lvl and int(r.get("levelRequirement") or 0) <= level
               and all(int(r.get(f"req{a}") or 0) <= int(attrs.get(a) or 0) for a in _ATTR_KEYS)]
    if not fitting:
        return 0, 0, 0, "Attributes or level requirement unmet"
    chosen = fitting[-1]
    gem_lvl, spirit_flat = int(chosen["level"]), int(chosen.get("spiritReservationFlat") or 0)
    quality = 20 if (is_util and gem_lvl <= 12) or (has_cap and gem_lvl >= 18 and "20q" in note_low) else 0
    unreserved, prior_spirit = int((raw_audit.get("spirit") or {}).get("unreserved") or 0), int(prior.get("spiritFlat") or 0) if prior else 0
    if spirit_flat - prior_spirit > unreserved:
        return 0, 0, 0, "Insufficient unreserved Spirit"
    return gem_lvl, quality, unreserved + prior_spirit - spirit_flat, None


def _pick_supports(sup_data: dict[str, Any], requested: list[str], lineage: set[str], free_spirit: int, reserved: int = 0) -> tuple[list[str], set[str]]:
    by_name = {row["name"].casefold(): row for row in (sup_data.get("supports") or ()) if row.get("name")}
    cap, valid, fams, added_lin, spent = int((sup_data.get("limits") or {}).get("slots") or 2), [], set(), set(), 0
    for name in requested:
        row = by_name.get(name.casefold())
        if not row or len(valid) + reserved >= cap:
            continue
        fam, lin_key, extra = (row.get("family") or row["name"]).casefold(), row["name"].casefold(), int(row.get("spiritReservationFlat") or 0)
        if fam in fams or spent + extra > free_spirit or (row.get("isLineage") and (lin_key in lineage or lin_key in added_lin)):
            continue
        fams.add(fam)
        spent += extra
        added_lin.update((lin_key,) if row.get("isLineage") else ())
        valid.append(row["name"])
    return valid, added_lin


def _candidates(plan: dict[str, Any]) -> list[tuple[str, list[str], str, bool, str]]:
    if plan.get("packages"):
        pkg = plan["packages"][0]
        return [
            *((r["skill"], list(r.get("supports") or ()), r.get("role") or "enabler", False, r.get("note") or "") for r in (pkg.get("parallelEnablers") or ())),
            *((r["skill"], list(r.get("supports") or ()), "spirit_buff", True, f"{r.get('levelNote') or ''} {r.get('note') or ''}") for r in (pkg.get("spiritStack") or ())),
        ]
    return [(r["skill"], [], r.get("direction") or "enabler", False, r.get("reason") or "") for r in (plan.get("producerConsumerChains") or ())]


def _snap(grp: dict[str, Any], role: str = "enabler") -> dict[str, Any] | None:
    gems = [g for g in (grp.get("gems") or ()) if g.get("enabled")]
    if not gems:
        return None
    first = gems[0]
    snap = {"skill": first["name"], "supports": [g["name"] for g in gems[1:] if g.get("support", True)],
            "gemLevel": int(first.get("level") or 1), "quality": int(first.get("quality") or 0),
            "label": grp.get("label") or f"{_SYNERGY_PREFIX}{first['name']}", "role": role}
    if payloads := [g["name"] for g in gems[1:] if g.get("support") is False]:
        snap["socketedSkills"] = payloads
    return snap


def _existing_state(raw_audit: dict[str, Any], stage: dict[str, Any], skill: str) -> tuple[set[str], dict[str, dict[str, Any]], set[str]]:
    non_syn, existing_syn, lineage = {skill.casefold(), stage["gems"]["groups"][0]["skill"].casefold()}, {}, set()
    for grp in raw_audit.get("groups") or ():
        gems = [g for g in (grp.get("gems") or ()) if g.get("enabled")] if grp.get("enabled") else []
        if not gems:
            continue
        if (grp.get("label") or "").startswith(_SYNERGY_PREFIX):
            existing_syn[gems[0]["name"].casefold()] = grp
        else:
            non_syn.add(gems[0]["name"].casefold())
            lineage.update(g["name"].casefold() for g in gems if g.get("isLineage"))
    return non_syn, existing_syn, lineage


async def _try_socket(engine: Any, args: dict[str, Any], stage: dict[str, Any], spec: dict[str, Any]) -> tuple[dict[str, Any] | None, dict[str, Any] | None, dict[str, Any] | None, str | None]:
    saved = await engine.acall("build_export")
    try:
        res = await engine.acall("gems_apply", addGroups=[spec], stage=args.get("stage"))
        if spec.get("socketedSkills") and (res.get("groups") or [{}])[0].get("socketedSkills") != spec["socketedSkills"]:
            raise PobError("Meta skill payload changed during socketing")
        measured = await engine.acall("generate_measure", **args)
        post_audit = await engine.acall("audit_spirit_slots")
    except (KeyError, PobError) as err:
        await engine.acall("build_load_xml", **saved)
        return None, None, None, str(err)
    ok = (not measured["failures"] and not measured["combat"].get("floorFailures")
          and not measured["combat"]["states"][0]["sustain"].get("unknown")
          and measured["combat"]["sustainedDPS"] >= stage["combat"]["sustainedDPS"] - 0.01
          and int((post_audit.get("spirit") or {}).get("unreserved") or 0) >= 0
          and int((post_audit.get("slots") or {}).get("used") or 0) <= int((post_audit.get("slots") or {}).get("max") or 9))
    if not ok:
        await engine.acall("build_load_xml", **saved)
        return None, None, None, ", ".join(measured["failures"]) or "Failed stage recheck"
    return res, measured, post_audit, None


async def apply_synergy_package(
    engine: Any, args: dict[str, Any], stage: dict[str, Any], ascendancy: str, skill: str, level: int, plan: dict[str, Any] | None = None
) -> dict[str, Any]:
    """Socket verified, rollback-safe synergy enablers and Spirit buffs onto a generated stage."""
    applied, skipped = [], []
    if (raw_audit := await _probe(engine, "audit_spirit_slots")) is None:
        stage["synergyPackage"] = {"applied": applied, "skipped": skipped, "preservedEnablers": []}
        return stage["synergyPackage"]
    plan = plan or await build_synergy_plan(ascendancy, skill, engine)
    non_syn, existing_syn, lineage = _existing_state(raw_audit, stage, skill)
    seen: set[str] = set()
    for cand, req_sups, role, is_buff, note in _candidates(plan):
        key = cand.casefold()
        if not cand or key in seen or key in non_syn or len(applied) >= _MAX_SYNERGY_GROUPS:
            continue
        seen.add(key)
        prior = existing_syn.get(key)
        inspected = await _probe(engine, "skill_inspect", skill=cand)
        gem_lvl, quality, free_spirit, reason = _screen_candidate(inspected, raw_audit, prior, level, is_buff, note)
        if reason is not None:
            skipped.append({"skill": cand, "reason": reason})
            continue
        sup_data = await _probe(engine, "gems_supports", skill=cand, level=level, stage=args.get("stage"), includeLineage=True) or {}
        payloads = []
        if "Meta" in (inspected.get("skillTypes") or ()) or "meta" in (inspected.get("tags") or ()):
            links, req_sups = req_sups, []
            for name in links:
                link = await _probe(engine, "skill_inspect", skill=name, includeLevelCurve=False)
                if link is None:
                    reason = f"Unknown Meta skill link: {name}"
                    break
                if link.get("support"):
                    req_sups.append(name)
                else:
                    payloads.append(link.get("name") or name)
            if reason:
                skipped.append({"skill": cand, "reason": reason})
                continue
        valid_sups, added_lin = _pick_supports(sup_data, req_sups, lineage, free_spirit, len(payloads))
        label, prior_snap = f"{_SYNERGY_PREFIX}{cand}", _snap(prior, role) if prior else None
        if (prior_snap and prior_snap.get("socketedSkills", []) == payloads
                and (prior_snap["gemLevel"], prior_snap["quality"], prior_snap["supports"]) == (gem_lvl, quality, valid_sups)):
            applied.append(prior_snap)
            lineage.update(added_lin)
            continue
        spec = {"skill": cand, "supports": valid_sups, "gemLevel": gem_lvl, "quality": quality, "includeInFullDPS": False, "label": label}
        if payloads:
            spec["socketedSkills"] = payloads
        res, measured, post_audit, err = await _try_socket(engine, args, stage, spec)
        if err or res is None or measured is None or post_audit is None:
            skipped.append({"skill": cand, "reason": err or "Failed stage recheck"})
            applied.extend((prior_snap,) if prior_snap else ())
            continue
        stage.update({field: measured[field] for field in _STAGE_KEYS})
        raw_audit, actual = post_audit, (res.get("groups") or [{}])[0]
        lineage.update(added_lin)
        applied.append({**({"socketedSkills": payloads} if payloads else {}),
                        "skill": actual.get("skill") or cand, "supports": list(actual.get("supports", valid_sups)),
                        "gemLevel": int(actual.get("gemLevel") or gem_lvl), "quality": int(actual.get("quality", quality)), "label": label, "role": role})
    seen_applied = {row["skill"].casefold() for row in applied}
    applied.extend(snap for key, grp in existing_syn.items() if key not in seen_applied and (snap := _snap(grp)))
    stage["synergyPackage"] = {"applied": applied, "skipped": skipped, "preservedEnablers": [row["skill"] for row in applied]}
    return stage["synergyPackage"]
