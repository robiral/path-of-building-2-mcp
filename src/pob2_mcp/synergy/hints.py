"""Conditional skill and support advice shared by live inspection and build packages."""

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
