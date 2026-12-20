"""Resolve conditional skill interactions from PoB effect types."""

from typing import Any

from .mechanics import classify_skill_mechanics


def interaction_mechanics(raw: dict[str, Any], effect: dict[str, Any] | None = None) -> dict[str, Any]:
    """Enrich a skill with possible uses, leaving activation unknown."""
    mechanics = classify_skill_mechanics(raw)
    if raw.get("support"):
        return mechanics
    types = set((effect or raw).get("skillTypes") or ())
    used = mechanics["useEvidence"]
    if "Detonator" in types:
        used["gas_cloud"] = "Detonator"
    if "Projectile" in types:
        used["flame_wall_proj"] = "Projectile fired through the wall"
    if "IsTempestBell" in types and "successfully striking enemies" in (raw.get("description") or "").lower():
        used["combo"] = "Build Combo by successfully Striking Enemies with other skills"
    flags = [set(row.get("baseFlags") or ()) for row in (effect or raw).get("statSets") or ()]
    if types & {"Hit", "Damage"} and not (flags and all("fakeHit" in row or not row for row in flags)):
        used["bell"] = "Hit the placed Bell"
        if types & {"Strike", "MeleeSingleTarget"}:
            mechanics["interactionEvidence"] = {"combo": "Strike an enemy to build Bell Combo"}
    return mechanics


def matching_profile(name: str, mechanics: dict[str, Any]) -> dict[str, Any]:
    """Keep conditional Combo and tag-only amplifiers out of unconditional production."""
    # WHY: A melee tag would score the typed Bell interaction twice. Preserve warcry targeting separately.
    scales = set(mechanics["scalesWith"]) - {"projectile", "strike", "melee"}
    target = mechanics["empowerTarget"]
    if "melee" in mechanics["scalesWith"] and "bell" in mechanics["useEvidence"]:
        scales.add("melee_attack")
    if target == "melee":
        target = "melee_attack"
    made = {**mechanics["productionEvidence"], **mechanics.get("interactionEvidence", {})}
    profile = dict(mechanics, productionEvidence=made, scalesWith=sorted(scales), empowerTarget=target)
    return {"skill": name, "mechanics": profile}
