"""Offline checks for verified PoE2DB bow families."""

import asyncio
import json

from pob2_mcp import poe2db

_CASES = [
    ("AdditionalArrowChance1", "AdditionalArrowChanceCanExceed100%", "AdditionalArrows",
     "suffix", 46, "of Surplus", "400",
     "Bow Attacks have +(25-50)% Surpassing chance to fire an additional Projectile"),
    ("ChanceForAdditionalFrenzy1", "AdditionalFrenzyChargeChance", "AdditionalChargeChance",
     "suffix", 50, "of Frenzy", 1,
     "(30-50)% chance when you gain a Frenzy Charge to gain an additional Frenzy Charge"),
    ("DamagingAilmentMagnitude1", "DamagingAilmentEffect", "AilmentEffect",
     "suffix", 55, "of Slow Demise", 1,
     "(20-30)% increased Magnitude of Damaging Ailments you inflict"),
    ("GlobalProjectileSkillGemLevelWeapon2", "GlobalIncreaseProjectileSkillGemLevelWeapon", "IncreaseSocketedGemLevel",
     "suffix", 18, "of the Fletcher", "750",
     "+1 to Level of all Projectile Skills"),
    ("LifeGainPerTargetLocal1", "LifeGainPerTargetLocal", "LifeGainPerTarget",
     "suffix", 8, "of Rejuvenation", "1000",
     "Grants 2 Life per Enemy Hit"),
    ("LifeLeechLocal2", "LifeLeechLocalPermyriad", "LifeLeech",
     "suffix", 21, "of the Locust", "1000",
     "Leeches (6-6.9)% of Physical Damage as Life"),
    ("LocalAddedColdDamage10__", "LocalColdDamage", "ColdDamage",
     "prefix", 81, "Crystalising", "80",
     "Adds (72-81) to (110-123) Cold Damage"),
    ("LocalAddedFireDamage10_", "LocalFireDamage", "FireDamage",
     "prefix", 81, "Carbonising", "80",
     "Adds (88-101) to (133-154) Fire Damage"),
    ("LocalAddedLightningDamage1", "LocalLightningDamage", "LightningDamage",
     "prefix", 1, "Humming", "1200",
     "Adds 1 to (4-6) Lightning Damage"),
    ("LocalAddedPhysicalDamage1", "LocalPhysicalDamage", "PhysicalDamage",
     "prefix", 1, "Glinting", "1000",
     "Adds (1-2) to (4-5) Physical Damage"),
    ("LocalCriticalMultiplier1", "LocalCriticalStrikeMultiplier", "CriticalStrikeMultiplier",
     "suffix", 8, "of Ire", "1000",
     "+(10-11)% to Critical Damage Bonus"),
    ("LocalIncreasedAccuracy9_", "LocalAccuracyRating", "IncreasedAccuracy",
     "prefix", 76, "Amazon's", "200",
     "+(451-550) to Accuracy Rating"),
    ("LocalIncreasedAttackSpeed1", "LocalIncreasedAttackSpeed", "IncreasedAttackSpeed",
     "suffix", 1, "of Skill", "1000",
     "(5-7)% increased Attack Speed"),
    ("LocalIncreasedCriticalStrikeChance1", "LocalCriticalStrikeChance", "CriticalStrikeChanceIncrease",
     "suffix", 1, "of Menace", 1,
     "(10-16)% increased Critical Hit Chance"),
    ("LocalLightRadiusAndAccuracy1", "LocalLightRadiusAndAccuracy", "LightRadiusAndAccuracy",
     "suffix", 8, "of Shining", "1000",
     "+(10-20) to Accuracy Rating 5% increased Light Radius"),
    ("ManaLeechLocal2", "ManaLeechLocalPermyriad", "ManaLeech",
     "suffix", 21, "of the Parched", "1000",
     "Leeches (5-5.9)% of Physical Damage as Mana"),
    ("ReducedMovementSpeedPenalty1", "MovementVelocityPenaltyWhilePerformingAction", "MovementVelocityPenalty",
     "suffix", 55, "of Unencumbrance", 1,
     "(10-20)% reduced Movement Speed Penalty from using Skills while moving"),
]


def test_bow_families(monkeypatch):
    monkeypatch.setattr(poe2db, "_cache", {})
    monkeypatch.setattr(poe2db, "_retry_at", 0.0)
    rows = []
    mods = []
    for mod_id, group, family, kind, level, name, weight, text in _CASES:
        rows.append(dict(Name=name, Level=str(level), ModFamilyList=[family], str=text,
                         ModGenerationTypeID="1" if kind == "prefix" else "2",
                         DropChance=weight, spawn_no=["bow"]))
        mods.append(dict(id=mod_id, group=group, kind=kind, level=level, affix=name, lines=[text]))
    page = dict(baseitem=dict(href="Bows"), normal=rows)
    monkeypatch.setattr(poe2db, "fetch", lambda *a, **kw: ("new ModsView(" + json.dumps(page) + ")").encode())

    def enrich(items):
        return asyncio.run(poe2db.enrich(dict(baseType="Bow", baseTags=["bow"], mods=items)))

    result = enrich(mods)
    assert result["coverage"]["unknownReasons"] == {"unverified DropChance encoding": 4}
    for mod, row in zip(result["mods"], rows, strict=True):
        weight = row["DropChance"]
        assert mod.get("poe2dbWeight") == (int(weight) if isinstance(weight, str) else None)
        assert poe2db._key(mod, "Crossbows")[1] == mod["group"]
    first = mods[0]
    assert not enrich([dict(first, id="Other1")])["coverage"]["matched"]
    assert enrich([dict(first, lines=["different range"])])["coverage"]["conflicts"] == 1
    assert enrich([first, first])["coverage"]["unknownReasons"] == {"ambiguous modifier": 2}
