"""Verify build-audit invariants, trap/showAverage combat, and support traps."""

from __future__ import annotations

import json
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec

pytestmark = pytest.mark.engine

_REPO_ROOT = Path(__file__).resolve().parent.parent
_FIRE_TRAP_XML = _REPO_ROOT / "docs/gauntlet/builds/shadow/infiltrator/fire_trap_detonator_ward.xml"
_VIPER_STRIKE_XML = _REPO_ROOT / "docs/gauntlet/builds/shadow/assassin/viper_strike_poison_assassin.xml"


def _load_custom(
    engine,
    class_name: str,
    ascendancy: str | None,
    groups: list[tuple[list[str], bool]],
    items: dict[str, str] | None = None,
    nodes: list[int] | None = None,
    level: int = 90,
) -> None:
    params = {"className": class_name, "level": level}
    if ascendancy:
        params["ascendancy"] = ascendancy
    engine.call("build_new", **params)
    root = ET.fromstring(engine.call("build_export")["xml"])
    items_el = root.find("Items")
    iset = items_el.find("ItemSet")
    for idx, (slot_name, raw) in enumerate((items or {}).items(), start=1):
        ET.SubElement(items_el, "Item", id=str(idx)).text = raw
        slot_el = iset.find(f"Slot[@name='{slot_name}']")
        if slot_el is not None:
            slot_el.set("itemId", str(idx))
        else:
            ET.SubElement(iset, "Slot", name=slot_name, itemId=str(idx))
    sset = root.find("Skills/SkillSet")
    for skill_ids, include in groups:
        grp = ET.SubElement(sset, "Skill", enabled="true", includeInFullDPS=str(include).lower())
        for sid in skill_ids:
            ET.SubElement(grp, "Gem", skillId=sid, enabled="true", level="10", quality="0")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    if nodes:
        id_list = ",".join(str(n) for n in nodes)
        lua_exec(engine, f"""
            local b = POBMCP.util.build()
            for _, id in ipairs({{{id_list}}}) do
                local n = b.spec.nodes[id]
                if n then
                    n.alloc = true
                    b.spec.allocNodes[id] = n
                end
            end
            POBMCP.util.recalc()
        """)


def _invariants(engine, code: str | None = None) -> list[dict]:
    rows = engine.call("damage_audit")["auditInvariants"]
    return [r for r in rows if code is None or r["code"] == code]


def _candidates_and_traps(engine, skill: str, level: int = 90) -> dict:
    code = f"""
        local cands, traps = POBMCP.supportCandidates(
            {{ skill = {json.dumps(skill)}, supports = {{}} }},
            {{ level = {level}, maxTier = 5, slots = 5 }}
        )
        local names = {{}}
        for _, row in ipairs(cands) do names[#names + 1] = row.gem.name end
        return require("dkjson").encode({{ candidates = names, excludedTraps = traps }})
    """
    return json.loads(lua_exec(engine, code))


def test_audit_invariants_and_trap_combat(engine):
    """Audit invariants catch constraint/orphan/meta/default defects and trap/showAverage combat works."""
    _load_custom(
        engine, "Duelist", "Knight",
        groups=[(["PerforatePlayer", "SupportBrutalityPlayerThree", "SupportBlindsidePlayer", "SupportArmourDemolisherPlayer"], True),
                (["ScavengedPlatingPlayer"], False)],
        items={"Weapon 1": "Rarity: NORMAL\nShortsword\n"},
        nodes=[55483, 479, 52684, 60, 20916, 24736, 27513, 14205],
    )
    invs = _invariants(engine)
    by_code = {}
    for row in invs:
        by_code.setdefault(row["code"], []).append(row)

    uc = {r["subject"]: r["detail"] for r in by_code.get("unlock_constraint_violation", [])}
    assert "Master of the Arena" in uc
    assert {m["id"] for m in uc["Master of the Arena"]["missingNodes"]} == {23537, 43370}
    assert "Hidden Forms" in uc and uc["Hidden Forms"]["requiredAscendancy"] == "Oracle"

    orphans = {(r["subject"], r["detail"]["mechanic"]) for r in by_code.get("orphaned_mechanic", [])}
    assert ("Blistering Sandstorm", "blind") in orphans
    assert ("Blind Effect", "blind") in orphans
    assert ("Blindside", "blind") in orphans
    assert ("Knight of Chitus", "shield_or_parry") in orphans
    assert ("Material Solidification", "armour_break") in orphans
    assert ("Scavenged Plating", "armour_break") in orphans
    assert ("Armour Demolisher I", "armour_break") in orphans
    assert ("Rage on Ignite", "ignite") in orphans
    assert ("Master of the Arena", "sand_stance") in orphans
    assert all(subj != "Blinding Strike" for subj, _ in orphans)

    defaults = {r["subject"] for r in by_code.get("unsupported_default_attack", [])}
    assert "Sword Slash" in defaults

    _load_custom(
        engine, "Duelist", "Knight",
        groups=[(["PerforatePlayer", "SupportBlindPlayer", "SupportArmourBreakPlayerTwo"], True),
                (["ChannelledSandScourPlayer"], False), (["FireballPlayer"], False)],
        items={"Weapon 1": "Rarity: NORMAL\nShortsword\n", "Weapon 2": "Rarity: NORMAL\nSplintered Tower Shield\n"},
        nodes=[23537, 43370, 55483, 52684, 60, 20916, 24736, 27513, 14205],
    )
    clean_invs = _invariants(engine)
    assert [r for r in clean_invs if r["code"] == "unlock_constraint_violation"] == []
    assert [r for r in clean_invs if r["code"] == "orphaned_mechanic"] == []
    def_names = {r["subject"] for r in clean_invs if r["code"] == "unsupported_default_attack"}
    assert "Sword Slash" in def_names and "Raise Shield" not in def_names

    _load_custom(
        engine, "Duelist", "Knight",
        groups=[(["SandblastPlayer"], True)],
        items={"Weapon 1": "Rarity: NORMAL\nShortsword\n"},
        nodes=[43370],
    )
    sand_orphans = {(r["subject"], r["detail"]["mechanic"]) for r in _invariants(engine, "orphaned_mechanic")}
    assert ("Champion of Sarn", "sand_stance") in sand_orphans

    _load_custom(
        engine, "Warrior", "Smith of Kitava",
        groups=[(["EarthquakePlayer", "SupportConcentratedAreaPlayer"], True)],
        items={"Weapon 1": "Rarity: NORMAL\nWooden Club\n"},
        nodes=[49340],
    )
    smith_report = engine.call("damage_audit")
    assert smith_report["engineGaps"] == []
    assert not any(r["subject"] == "Support Straps" for r in smith_report["auditInvariants"])

    _load_custom(
        engine, "Witch", None,
        groups=[(["MetaCastOnCritPlayer", "SparkPlayer", "FireballPlayer", "SupportRapidCastingPlayer",
                  "SupportElementalFocusPlayer", "SupportConcentratedAreaPlayer", "SupportControlledDestructionPlayer"], False)],
    )
    meta_bad = _invariants(engine, "meta_socket_limit_exceeded")
    assert len(meta_bad) == 1 and meta_bad[0]["detail"]["socketedCount"] == 6

    _load_custom(
        engine, "Witch", None,
        groups=[(["MetaCastOnCritPlayer", "SparkPlayer", "SupportRapidCastingPlayer",
                  "SupportElementalFocusPlayer", "SupportConcentratedAreaPlayer", "SupportControlledDestructionPlayer"], False)],
    )
    assert _invariants(engine, "meta_socket_limit_exceeded") == []

    _load_custom(
        engine, "Duelist", "Knight",
        groups=[(["PerforatePlayer"], True)],
        items={"Weapon 1": "Rarity: NORMAL\nShortsword\n"},
    )
    lua_exec(engine, """
        local b = POBMCP.util.build()
        for _, g in ipairs(b.skillsTab.socketGroupList) do
            if g.source == "Default Attack" and g.gemList[1] and g.gemList[1].skillId ~= "ShieldBlockPlayer" then
                table.insert(g.gemList, { gemId = "Metadata/Items/Gems/SkillGemRapidAttacksSupport", level = 1, quality = 0, enabled = true, enableGlobal1 = true, count = 1, statSet = { index = 1 }, statSetCalcs = { index = 1 } })
                b.skillsTab:ProcessSocketGroup(g)
            end
        end
        POBMCP.util.recalc()
    """)
    assert _invariants(engine, "unsupported_default_attack") == []

    engine.call("build_load_xml", xml=_VIPER_STRIKE_XML.read_text(encoding="utf-8"))
    engine.call("loadout_select", name="L90 Endgame")
    engine.call("damage_audit")
    engine.call("loadout_weapon_set", weaponSet=2)
    ws2_warnings = json.loads(lua_exec(engine, "return require('dkjson').encode(POBMCP.util.warnings())"))
    assert ws2_warnings == []
    engine.call("loadout_weapon_set", weaponSet=1)
    vs_report = engine.call("combat_report", enemy="pinnacle")
    vs_row = vs_report["states"][0]
    assert vs_report["sustainKnown"] is True
    assert vs_row["metric"] == "TotalDPS"
    assert vs_report["sustainedDPS"] == pytest.approx(
        vs_row["native"]["TotalDPS"] + vs_row["native"]["TotalDotDPS"], rel=1e-4
    )
    assert vs_report["sustainedDPS"] > 40000

    engine.call("build_load_xml", xml=_FIRE_TRAP_XML.read_text(encoding="utf-8"))
    engine.call("loadout_select", name="L90 Endgame")
    ft_report = engine.call("combat_report", enemy="pinnacle")
    ft_row = ft_report["states"][0]
    eff_cd = ft_row["cooldown"]
    assert ft_report["sustainKnown"] is True
    assert ft_row["metric"] == "PairedTrapDPS"
    assert eff_cd == pytest.approx(3.797468, rel=1e-3)
    expected_ft = ft_row["native"]["AverageDamage"] / eff_cd + ft_row["native"]["IgniteDPS"]
    assert ft_report["sustainedDPS"] == pytest.approx(expected_ft, rel=1e-4)
    assert ft_report["sustainedDPS"] < ft_row["native"]["FullDPS"] * 0.65
    mana = ft_row["sustain"]["resources"]["Mana"]
    assert mana["cost"] == 76 and mana["perSecond"] == pytest.approx(76 / eff_cd, rel=1e-3)

    _load_custom(engine, "Witch", None, groups=[(["FlameblastPlayer"], False)])
    fb_report = engine.call("combat_report")
    fb_row = fb_report["states"][0]
    assert fb_row["averageMode"] is True and fb_row["metric"] == "unavailable"
    assert fb_report["sustainedDPS"] == 0 and fb_report["sustainKnown"] is False


def test_support_guard_triggers_and_traps(engine):
    """Support guard flags triggered padder/zeroer supports, Elemental Confluence, and cooldown-trap speed traps."""
    engine.call("build_new", className="Warrior", level=90)
    eq_map = {r["name"]: r for r in engine.call("gems_supports", skill="Earthquake", stage=7, limit=300)["supports"]}
    for bad in ("Armour Implosion", "Armour Explosion", "Dismember I", "Dismember II", "Living Lightning I", "Living Lightning II"):
        assert "trap" in eq_map[bad] and eq_map[bad]["trap"], f"{bad} must be flagged"
    assert "trap" in eq_map["Elemental Confluence"]

    cyc_map = {r["name"]: r for r in engine.call("gems_supports", skill="Cyclone", stage=7, limit=300)["supports"]}
    assert "trap" in cyc_map["Deadly Resolve"]

    vs_map = {r["name"]: r for r in engine.call("gems_supports", skill="Viper Strike", stage=7, limit=300)["supports"]}
    assert "trap" not in vs_map["Bursting Plague"]

    la = _candidates_and_traps(engine, "Lightning Arrow")
    la_traps = {r["name"]: r["reason"] for r in la["excludedTraps"]}
    assert "Elemental Confluence" not in set(la["candidates"])
    assert "Elemental Confluence" in la_traps

    ft = _candidates_and_traps(engine, "Fire Trap")
    ft_traps = {r["name"]: r["reason"] for r in ft["excludedTraps"]}
    for spd in ("Rapid Attacks I", "Rapid Attacks II"):
        assert spd not in set(ft["candidates"])
        assert spd in ft_traps
    ft_map = {r["name"]: r for r in engine.call("gems_supports", skill="Fire Trap", stage=7, limit=300)["supports"]}
    assert "trap" in ft_map["Rapid Attacks II"]

    wt = _candidates_and_traps(engine, "Weaver's Trap")
    wt_traps = {r["name"]: r["reason"] for r in wt["excludedTraps"]}
    assert "Rapid Attacks II" in set(wt["candidates"]) and "Rapid Attacks II" not in wt_traps
    wt_map = {r["name"]: r for r in engine.call("gems_supports", skill="Weaver's Trap", stage=7, limit=300)["supports"]}
    assert "trap" not in wt_map["Rapid Attacks II"]

    engine.call("build_new", className="Warrior", level=65)
    root = ET.fromstring(engine.call("build_export")["xml"])
    ET.SubElement(root.find("Items"), "Item", id="1").text = "Rarity: NORMAL\nWooden Club\n"
    root.find("Items/ItemSet/Slot[@name='Weapon 1']").set("itemId", "1")
    ET.SubElement(root.find("Items"), "Item", id="2").text = "Rarity: RARE\nStat Band\nIron Ring\n--------\n+80 to Strength\n+80 to Dexterity\n+80 to Intelligence"
    root.find("Items/ItemSet/Slot[@name='Ring 1']").set("itemId", "2")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    warned = engine.call("gems_apply", skill="Earthquake", supports=["Armour Implosion"], stage=6)
    assert warned["groups"][0]["supports"] == ["Armour Implosion"]
    assert any("Armour Implosion" in w for w in warned["warnings"])


def test_charm_slot_overflow_invariant(engine):
    """Audit invariants flag charm count or slot index above belt CharmLimit and export POBMCP.auditInvariants."""
    charm_a = "Rarity: NORMAL\nThawing Charm\n"
    charm_b = "Rarity: NORMAL\nStaunching Charm\n"
    charm_c = "Rarity: NORMAL\nAmethyst Charm\n"
    belt_2 = "Rarity: NORMAL\nFine Belt\nCharm Slots: 2\nImplicits: 2\nHas 2 Charm Slot\nFlasks gain 0.28 charges per Second\n"
    belt_1 = "Rarity: NORMAL\nInvoking Belt\nCharm Slots: 1\nImplicits: 2\n10% increased Cast Speed\nHas 1 Charm Slot\n"

    _load_custom(
        engine, "Witch", None, groups=[(["SparkPlayer"], True)],
        items={"Belt": belt_2, "Charm 1": charm_a, "Charm 2": charm_b, "Charm 3": charm_c},
    )
    over_2 = _invariants(engine, "charm_slot_overflow")
    assert len(over_2) == 1 and over_2[0]["severity"] == "high" and over_2[0]["subject"] == "Charms"
    assert over_2[0]["detail"] == {
        "charmLimit": 2, "equippedCount": 3, "maxSlot": 3, "slots": ["Charm 1", "Charm 2", "Charm 3"],
    }
    direct = json.loads(lua_exec(
        engine,
        "return require('dkjson').encode(POBMCP.auditInvariants.inspect(POBMCP.util.build(), POBMCP.util.env()))",
    ))
    assert [r for r in direct if r["code"] == "charm_slot_overflow"] == over_2

    _load_custom(
        engine, "Witch", None, groups=[(["SparkPlayer"], True)],
        items={"Belt": belt_1, "Charm 1": charm_a, "Charm 2": charm_b},
    )
    over_1 = _invariants(engine, "charm_slot_overflow")
    assert len(over_1) == 1
    assert over_1[0]["detail"] == {"charmLimit": 1, "equippedCount": 2, "maxSlot": 2, "slots": ["Charm 1", "Charm 2"]}

    _load_custom(
        engine, "Witch", None, groups=[(["SparkPlayer"], True)],
        items={"Belt": belt_1, "Charm 3": charm_c},
    )
    over_gap = _invariants(engine, "charm_slot_overflow")
    assert len(over_gap) == 1
    assert over_gap[0]["detail"] == {"charmLimit": 1, "equippedCount": 1, "maxSlot": 3, "slots": ["Charm 3"]}

    _load_custom(engine, "Witch", None, groups=[(["SparkPlayer"], True)])
    assert _invariants(engine, "charm_slot_overflow") == []

    _load_custom(engine, "Witch", None, groups=[(["SparkPlayer"], True)], items={"Belt": belt_1, "Charm 1": charm_a})
    assert _invariants(engine, "charm_slot_overflow") == []

    engine.call("build_load_xml", xml=_VIPER_STRIKE_XML.read_text(encoding="utf-8"))
    engine.call("loadout_select", name="L90 Endgame")
    assert _invariants(engine, "charm_slot_overflow") == []
    direct_clean = json.loads(lua_exec(
        engine,
        "return require('dkjson').encode(POBMCP.auditInvariants.inspect(POBMCP.util.build(), POBMCP.util.env()))",
    ))
    assert [r for r in direct_clean if r["code"] == "charm_slot_overflow"] == []
