"""Live inspection must preserve activation conditions and support targets."""

from pob2_mcp.synergy.mechanics import classify_skill_mechanics
from pob2_mcp.synergy.rules_martial import SQUIRE


def test_enabler_hints():
    def hint(name):
        return classify_skill_mechanics({"name": name})["enablerReason"]

    crystals = hint("Haemocrystals")
    assert "consum" not in crystals.lower()
    assert "cannot inflict Bleeding" in crystals and "yourself" in crystals
    assert "Fully Broken Armour" in hint("Exploit Weakness")
    assert "Stun" not in hint("Exploit Weakness")
    assert "Ancestrally Boosted" in hint("Ancestral Crescendo")
    assert "repeat" not in hint("Ancestral Crescendo").lower()
    for name in ("Charge Profusion", "Charge Profusion I", "Charge Profusion II"):
        assert "chance" in hint(name)
    assert "random" in hint("Charge Profusion II")
    assert "random" not in hint("Charge Profusion I")
    assert "Raging Spirits" not in hint("Flame Wall")
    assert "Elemental Exposure" in hint("Frost Bomb")
    assert "Skeleton" in hint("Pain Offering")
    assert "maximum Glory" in hint("War Banner")
    assert "cannot Heavy Stun" in hint("Brink II")
    assert "duration" in hint("Open Wound II") and "duration" not in hint("Open Wound")
    assert "less damage" in hint("Deep Cuts II")
    assert hint("Summon Squire") == SQUIRE
    primary, alternative = SQUIRE.split("Alternatively")
    assert "5 shared sockets" in primary and "sword" in primary
    assert "Romira's Requital on Summon Squire" in primary
    assert "Ancestral Crescendo, Deep Cuts II and Open Wound II on Perforate" in primary
    assert "mace" in alternative and "Leap Slam" in alternative
