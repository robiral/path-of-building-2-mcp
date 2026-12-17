"""Optional, class-specific PoE2DB normal modifier weights."""

import asyncio
import html
import json
import re
import threading
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from http.client import HTTPException

from .net import NetError, fetch

_ROOT = "https://poe2db.tw/us/"
_HOSTS = frozenset({"poe2db.tw"})
_CLASSES = {
    name: name.replace(" ", "_") + "s"
    for name in (
        "Ring", "Amulet", "Belt", "Quiver", "Claw", "Dagger", "Wand", "Sceptre",
        "Spear", "Flail", "Bow", "Crossbow", "Trap", "Talisman", "Charm",
        "One Hand Sword", "One Hand Axe", "One Hand Mace",
        "Two Hand Sword", "Two Hand Axe", "Two Hand Mace",
    )
}
_CLASSES.update(Staff="Staves", Focus="Foci")
_ARMOUR = {"Helmet": "Helmets", "Gloves": "Gloves", "Boots": "Boots", "Body Armour": "Body_Armours"}
_DEFENCES = ("str", "dex", "int", "str_dex", "str_int", "dex_int", "str_dex_int")
_RING_FAMILIES = {
    "EvasionRating": "IncreasedEvasionRating",
    "LifeLeechPermyriad": "LifeLeech",
    "ManaLeechPermyriad": "ManaLeech",
}
_BOW_FAMILIES = {
    ("prefix", "LocalColdDamage"): ("LocalAddedColdDamage([1-9]|10__)", "ColdDamage"),
    ("prefix", "LocalFireDamage"): ("LocalAddedFireDamage([1-9]|10_)", "FireDamage"),
    ("prefix", "LocalLightningDamage"): ("LocalAddedLightningDamage([1-9]|10)", "LightningDamage"),
    ("prefix", "LocalPhysicalDamage"): ("LocalAddedPhysicalDamage[1-9]", "PhysicalDamage"),
    ("prefix", "LocalAccuracyRating"): ("LocalIncreasedAccuracy([1-8]|9_|10)", "IncreasedAccuracy"),
    ("suffix", "AdditionalArrowChanceCanExceed100%"): ("AdditionalArrowChance[1-4]", "AdditionalArrows"),
    ("suffix", "AdditionalFrenzyChargeChance"): ("ChanceForAdditionalFrenzy1", "AdditionalChargeChance"),
    ("suffix", "DamagingAilmentEffect"): ("DamagingAilmentMagnitude[12]", "AilmentEffect"),
    ("suffix", "GlobalIncreaseProjectileSkillGemLevelWeapon"): (
        "GlobalProjectileSkillGemLevelWeapon[2-5]", "IncreaseSocketedGemLevel",
    ),
    ("suffix", "LifeGainPerTargetLocal"): ("LifeGainPerTargetLocal[1-4]", "LifeGainPerTarget"),
    ("suffix", "LifeLeechLocalPermyriad"): ("LifeLeechLocal[2-5]", "LifeLeech"),
    ("suffix", "ManaLeechLocalPermyriad"): ("ManaLeechLocal[2-5]", "ManaLeech"),
    ("suffix", "LocalCriticalStrikeMultiplier"): ("LocalCriticalMultiplier[1-6]", "CriticalStrikeMultiplier"),
    ("suffix", "LocalIncreasedAttackSpeed"): ("LocalIncreasedAttackSpeed[1-5]", "IncreasedAttackSpeed"),
    ("suffix", "LocalCriticalStrikeChance"): (
        "LocalIncreasedCriticalStrikeChance[1-6]", "CriticalStrikeChanceIncrease",
    ),
    ("suffix", "LocalLightRadiusAndAccuracy"): ("LocalLightRadiusAndAccuracy[1-3]", "LightRadiusAndAccuracy"),
    ("suffix", "MovementVelocityPenaltyWhilePerformingAction"): (
        "ReducedMovementSpeedPenalty1", "MovementVelocityPenalty",
    ),
}
_SHIELDS = {
    "str_shield": "Tower_Shields", "dex_shield": "Bucklers",
    "str_dex_shield": "Targes", "str_int_shield": "Crest_Shields",
}
_JEWELS = {
    "Metadata/Items/Jewels/Jewel" + radius + stat: prefix + name
    for radius, prefix in (("", ""), ("Radius", "Time-Lost_"))
    for stat, name in (("Str", "Ruby"), ("Dex", "Emerald"), ("Int", "Sapphire"), ("Diamond", "Diamond"))
}
_lock = threading.Lock()
_cache = {}
_retry_at = 0.0


def _slug(pool):
    kind = pool["baseType"]
    tags = pool["baseTags"]
    if kind in _ARMOUR:
        variants = [v for v in _DEFENCES if v + "_armour" in tags]
        if len(variants) == 1 and (variants[0] != "str_dex_int" or kind == "Body Armour"):
            return _ARMOUR[kind] + "_" + variants[0]
        return None
    if kind == "Jewel":
        return _JEWELS.get(pool["baseId"])
    if kind == "Staff" and "warstaff" in tags:
        return "Quarterstaves"
    if kind in ("Shield", "Flask"):
        choices = _SHIELDS if kind == "Shield" else {"life_flask": "Life_Flasks", "mana_flask": "Mana_Flasks"}
        variants = [slug for tag, slug in choices.items() if tag in tags]
        return variants[0] if len(variants) == 1 else None
    return _CLASSES.get(kind)


def _parse(body, slug):
    page = body.decode("utf-8")
    marker = "new ModsView("
    if page.count(marker) != 1:
        raise NetError("Missing or ambiguous PoE2DB modifier table")
    data, _ = json.JSONDecoder().raw_decode(page.partition(marker)[2].lstrip())
    if not isinstance(data, dict) or not isinstance(data.get("baseitem"), dict):
        raise NetError("Invalid PoE2DB modifier table")
    base = data["baseitem"]
    actual = base.get("href")
    if base.get("cn") == "Jewel":
        actual = _JEWELS.get(base.get("ItemType"))
    elif actual in _ARMOUR.values():
        tag = data["opt"]["tags"]
        actual += "_" + tag.removesuffix("_armour")
    if actual != slug:
        raise NetError("PoE2DB item class or defence mismatch")
    rows = data.get("normal")
    if not isinstance(rows, list) or not rows or len(rows) > 10000:
        raise NetError("Invalid PoE2DB normal modifier list")
    index = defaultdict(list)
    for row in rows:
        families = row["ModFamilyList"]
        kind = {"1": "prefix", "2": "suffix"}[row["ModGenerationTypeID"]]
        if not isinstance(families, list) or not isinstance(row["spawn_no"], list):
            raise NetError("Invalid PoE2DB family or spawn tags")
        if len(families) != 1:
            continue
        if not re.fullmatch("[0-9]{1,3}", str(row["Level"])):
            raise NetError("Invalid PoE2DB modifier level")
        key = (kind, families[0], int(row["Level"]), row["Name"])
        index[key].append((_text(row["str"]), row.get("DropChance"), set(row["spawn_no"])))
    return dict(index)


def _text(value):
    if not isinstance(value, str) or len(value) > 16384:
        raise NetError("Invalid PoE2DB modifier text")
    plain = html.unescape(re.sub(r"<[^<>]*>", "", re.sub(r"<br\s*/?>", " ", value)))
    return " ".join(plain.replace("\u2014", "-").replace("\u2013", "-").split())


def _snapshot(slug):
    global _retry_at
    with _lock:
        previous = _cache.get(slug)
        if previous and previous[0] > time.monotonic():
            return previous
        if time.monotonic() < _retry_at:
            raise NetError("PoE2DB in backoff")
        try:
            body = fetch(_ROOT + slug, _HOSTS, timeout=8, max_bytes=4 * 1024 * 1024)
        except NetError as error:
            if getattr(error.__cause__, "code", None) == 429:
                headers = error.__cause__.headers or {}
                delay = headers.get("Retry-After", "")
                seconds = int(delay) if re.fullmatch("[0-9]{1,9}", delay) else 60
                _retry_at = time.monotonic() + max(60, seconds)
            raise
        index = _parse(body, slug)
        snapshot = (time.monotonic() + 900, datetime.now(timezone.utc).isoformat(), index)
        if len(_cache) >= 16:
            _cache.pop(next(iter(_cache)))
        _cache[slug] = snapshot
        return snapshot


def _key(mod, slug):
    group = mod["group"]
    if slug == "Bows":
        alias = _BOW_FAMILIES.get((mod["kind"], group))
        if alias and re.fullmatch(alias[0], mod["id"]):
            group = alias[1]
    family = _RING_FAMILIES.get(group) if slug == "Rings" else None
    if family and re.fullmatch(family + "[0-9]+", mod["id"]):
        group = family
    return mod["kind"], group, mod.get("level"), mod["affix"]


def _match(mod, candidates, tags, duplicate):
    if not candidates:
        return "no matching family, kind, level and name"
    lines = " ".join(" ".join(mod["lines"]).split())
    matches = [(weight, spawn) for text, weight, spawn in candidates if text and text == lines]
    if not matches:
        return "modifier text or range conflict"
    if len(matches) != 1 or duplicate:
        return "ambiguous modifier"
    weight, spawn = matches[0]
    if not tags.intersection(spawn):
        return "spawn tag conflict"
    if not isinstance(weight, str) or not re.fullmatch("[1-9][0-9]{0,8}", weight):
        return "unverified DropChance encoding"
    mod["poe2dbWeight"] = int(weight)
    return None


async def enrich(pool: dict) -> dict:
    """Copy a native pool and attach only verified single-source supplemental weights."""
    slug = _slug(pool)
    mods = [dict(mod) for mod in pool["mods"]]
    observed = None
    failure = None
    index = {}
    if pool.get("source", "normal") != "normal":
        failure = "Only normal modifiers are supported"
    elif slug and mods:
        try:
            _, observed, index = await asyncio.to_thread(_snapshot, slug)
        except NetError as error:
            failure = str(error)
        except (OSError, HTTPException, ValueError, RecursionError, TypeError, KeyError, AttributeError):
            failure = "Unavailable or malformed PoE2DB response"
    elif not slug:
        failure = "Unsupported item class or variant"
    reasons = Counter()
    tags = set(pool["baseTags"]) - {"default"}
    counts = Counter((_key(mod, slug), tuple(mod["lines"])) for mod in mods)
    for mod in mods:
        mod.pop("poe2dbWeight", None)
        mod.pop("poe2dbReason", None)
        key = _key(mod, slug)
        duplicate = counts[key, tuple(mod["lines"])] > 1
        reason = failure or _match(mod, index.get(key), tags, duplicate)
        if reason:
            mod["poe2dbReason"] = reason
            reasons[reason] += 1
    matched = len(mods) - sum(reasons.values())
    coverage = dict(
        source=_ROOT + slug if slug else None, observedAt=observed, version="unknown",
        total=len(mods), matched=matched, complete=bool(mods) and matched == len(mods),
        conflicts=sum(n for reason, n in reasons.items() if "conflict" in reason or "ambiguous" in reason),
        unknownReasons=dict(reasons),
    )
    return dict(pool, mods=mods, coverage=coverage)
