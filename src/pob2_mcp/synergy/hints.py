"""Conditional skill and support advice shared by live inspection and build packages."""

from typing import Any

EXPLOIT = (
    "Consumes Fully Broken Armour for more damage. The supported hit cannot break armour "
    "and the skill must not already consume Broken Armour."
)
SQUIRE = (
    "Try 5 shared sockets with a sword. Use Romira's Requital on Summon Squire and "
    "Ancestral Crescendo, Deep Cuts II and Open Wound II on Perforate. "
    "Check attributes, socket compatibility and actual Squire skill use in game. "
    "Alternatively, equip a mace for Leap Slam."
)
ROMIRA = (
    "Requires a damageable Companion. Redirects part of your hit damage to it and recoups a share "
    "as Life for you at the cost of lower companion maximum Life."
)

_CHARGE = "Charge generation has a chance to grant an additional charge."
_BRINK = "Supported melee hits build Heavy Stun faster but cannot Heavy Stun."
_DEEP_CUTS = "Supported hits deal less damage but inflict more potent Bleeding."
_WOUND = "Targets take increased Physical damage from all sources while Bleeding from the supported attack."

PROTECTED_HINTS = {
    "pin": "Physical hits build Pin. The supported skill cannot Stun.",
    "charge profusion": _CHARGE,
    "charge profusion i": _CHARGE,
    "charge profusion ii": _CHARGE + " Also has a chance to grant a charge of a random type.",
    "brink": _BRINK,
    "brink i": _BRINK,
    "brink ii": _BRINK,
    "haemocrystals": "Attacks you use yourself trigger explosive fragments on hitting a Bleeding target but cannot inflict Bleeding.",
    "ancestral crescendo": "The Final Strike of a supported combination is Ancestrally Boosted.",
    "shattering parry": "Breaks Armour when the supported skill inflicts Parried. Verify a full break separately.",
    "exploit weakness": EXPLOIT,
    "uruk's smelting": "Strengthens Armour Break. Fully breaking Armour permanently increases Physical damage taken up to a cap.",
    "open wound": _WOUND,
    "open wound ii": _WOUND + " Also increases the duration of that Bleeding.",
    "deep cuts i": _DEEP_CUTS,
    "deep cuts ii": _DEEP_CUTS,
    "romira's requital": ROMIRA,
    "bloodthirst": "Supported melee attacks generate Rage on hitting a Bleeding target.",
    "corrosion": "Poison inflicted by supported hits breaks Armour. Excludes skills that consume Fully Broken Armour.",
    "combat frenzy": "Can grant a Frenzy Charge on Freeze, Electrocute or Pin, subject to cooldown",
    "rending dash": "Can cull and preserve Ready Stance. Pin needs a separate source",
    "parry": "Blocks a Hit and retaliates, briefly increasing Attack damage taken by affected enemies.",
    "orb of storms": "Fires chaining Lightning bolts and leaves a Lightning Infusion Remnant on expiry.",
    "flame wall": "Adds Fire damage to projectiles fired through the wall by you and allies.",
    "frost bomb": "Pulses inflict Elemental Exposure. Detonation leaves a Cold Infusion.",
    "tempest bell": "Build maximum Combo with other strikes, then drop the Bell and hit it to create shockwaves.",
    "pain offering": "Skewer a Skeleton to boost nearby minions' skill speed and damage while the spike survives.",
    "infernal cry": "Nearby enemies enable melee attack empowerment. Destabilised enemies Combust on death.",
    "seismic cry": "Heavy Stun an enemy or hit a Heavy Stunned enemy with the cry to empower slams with an extra Aftershock.",
    "summon squire": SQUIRE,
    "war banner": "Attack to build maximum Glory, then plant for Attack damage, Attack speed and Accuracy.",
    "withering presence": "While active, periodically Withers enemies in your Presence.",
}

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


def enabler_hint(raw_inspect: dict[str, Any], role: str) -> tuple[bool, str | None]:
    """Return protection status and the most specific available activation advice."""
    name_low = (raw_inspect.get("name") or "").lower()
    enabler_reason = _SUPPORT_HINTS.get(name_low) or PROTECTED_HINTS.get(name_low)
    empty_flags = bool((raw_inspect.get("blindSpots") or {}).get("emptyBaseFlags"))
    protected_flag = enabler_reason is not None or role in {"enabler", "curse_mark", "warcry", "aura_buff", "support_enabler"}
    if protected_flag and enabler_reason is None:
        if raw_inspect.get("support"):
            enabler_reason = "Check support compatibility and activation conditions"
        elif empty_flags:
            enabler_reason = "Has empty PoB2 baseFlags; utility/enabler value is hidden from single-skill DPS"
        else:
            enabler_reason = f"Review {role.replace('_', ' ')} activation and requirements"
    return protected_flag, enabler_reason
