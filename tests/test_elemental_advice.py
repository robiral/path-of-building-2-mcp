"""Verify elemental chain prerequisites across the curated packages."""

from pob2_mcp.synergy.rules_caster import CASTER_PACKAGES, CROSS_TAG_PACKAGES
from pob2_mcp.synergy.rules_martial import MARTIAL_PACKAGES


def test_elemental_advice():
    packages = {p["id"]: str(p).lower() for p in CASTER_PACKAGES + MARTIAL_PACKAGES + CROSS_TAG_PACKAGES}
    wall = packages["cross_projectile_flame_wall"]
    orb = packages["cross_lightning_orb_rod"]
    assert "passing projectiles" in wall and "detonator" in wall
    assert "lightning infusion" in orb and "expires" in orb and "chain to" in orb
    for text in packages.values():
        for claim in ("nearby lightning casts", "every lightning hit", "ignites gas clouds",
                      "ignite sniper gas", "ignited ground to detonate", "infinite necrotic poison"):
            assert claim not in text
