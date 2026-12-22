"""Regression checks for conditional synergy advice."""

from pob2_mcp.synergy.rules_caster import CASTER_PACKAGES, CROSS_TAG_PACKAGES
from pob2_mcp.synergy.rules_martial import MARTIAL_PACKAGES


def test_knight_claims():
    packages = MARTIAL_PACKAGES + CASTER_PACKAGES + CROSS_TAG_PACKAGES
    knight = next(row for row in packages if "Knight" in row["ascendancies"])
    links = {row["support"]: row for row in knight["protectedSupports"]}
    assert "chance" in links["Charge Profusion II"]["reason"]
    assert "on kill" in " ".join(knight["clearLoop"])
    assert "isolated boss" in " ".join(knight["bossLoop"])
    assert "Parried" in " ".join(knight["bossLoop"])
    assert "WS1 only" in " ".join(knight["weaponSetHints"])
    assert "WS2" in " ".join(knight["weaponSetHints"])
    assert "Blood Stance" in links["Ancestral Crescendo"]["reason"]
    assert "full break" in links["Shattering Parry"]["reason"]
    assert "Fully Broken Armour" in links["Exploit Weakness"]["reason"]
    assert links["Bloodthirst"]["onSkill"] == "Perforate"
    assert links["Romira's Requital"]["onSkill"] == "Summon Squire"
    assert all("Bloodthirst" not in row["supports"] for row in knight["spiritStack"])
    for package in packages:
        if "Rake" in package["skills"]:
            assert "Haemocrystals" not in str(package)
            assert "consume Bleeding" in " ".join(package["bossLoop"])
        if package["id"] == "cross_armour_break_payoffs":
            assert "cannot break armour" in " ".join(package["bossLoop"])
        for link in package["protectedSupports"]:
            reason = link["reason"]
            if link["support"] == "Charge Profusion II":
                assert all(word in reason for word in ("chance", "cooldown", "Pin", "Freeze", "Electrocute"))
                assert "double" not in reason.lower()
            if link["support"] == "Pin":
                assert "Stun buildup" in reason
            if link["support"] == "Ancestral Crescendo":
                assert "Ancestrally Boosted" in reason and "repeat" not in reason.lower()
            if link["support"] == "Haemocrystals":
                assert link["onSkill"] == "Sandblast"
                assert "cannot inflict Bleeding" in reason and "consume" not in reason.lower()
            if link["onSkill"] == "Summon Squire":
                assert link["support"] in {"Romira's Requital", "Meat Shield II"}
        if "Summon Squire" in package["skills"]:
            kit = " ".join(package["companionAndUniqueKits"])
            assert "5 shared sockets" in kit and "Leap Slam" in kit
            assert "Uruk's Smelting" not in str(package)
            assert "Open Wound II on Perforate" in kit
            for row in package["parallelEnablers"] + package["spiritStack"]:
                if row["skill"] == "Summon Squire":
                    assert "Open Wound II" not in row["supports"]
