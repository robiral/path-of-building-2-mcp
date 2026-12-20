"""Verify unresolved_gem_slot, block/shield split, and CP9a extra engine-gap caveats."""

from __future__ import annotations

from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec

pytestmark = pytest.mark.engine

_OBSESSIVE_RITUALS, _CEREMONIAL_ABLUTION, _ESSENCE_OF_VIRTUE = 38601, 6935, 11641
_FURIOUS_WELLSPRING, _WAKING_DREAM, _EMBRACE_THE_NIGHT, _SUSTAINABLE_PRACTICES = 35762, 50098, 14793, 40
_KNIGHT_OF_CHITUS, _SHIELD_ONLY_NODE, _BLOCK_ONLY_NODE = 24736, 6689, 56806


def _load(
    engine,
    class_name: str,
    groups: list[tuple[list[dict], bool]],
    *,
    ascendancy: str | None = None,
    items: dict[str, str] | None = None,
    nodes: list[int] | None = None,
    raw_nodes: list[int] | None = None,
    custom_mods: str | None = None,
    cfg_inputs: dict[str, object] | None = None,
    level: int = 90,
) -> None:
    params = {"className": class_name, "level": level}
    if ascendancy:
        params["ascendancy"] = ascendancy
    engine.call("build_new", **params)
    root = ET.fromstring(engine.call("build_export")["xml"])
    items_el, iset = root.find("Items"), root.find("Items/ItemSet")
    for idx, (slot, raw) in enumerate((items or {}).items(), start=1):
        ET.SubElement(items_el, "Item", id=str(idx)).text = raw
        slot_el = iset.find(f"Slot[@name='{slot}']")
        if slot_el is not None:
            slot_el.set("itemId", str(idx))
        else:
            ET.SubElement(iset, "Slot", name=slot, itemId=str(idx))
    sset = root.find("Skills/SkillSet")
    for gems, grp_enabled in groups:
        grp = ET.SubElement(sset, "Skill", enabled=str(grp_enabled).lower(), includeInFullDPS="true")
        for spec in gems:
            attrib = {"level": "10", "quality": "0", "enabled": str(spec.get("enabled", True)).lower()}
            for field in ("skillId", "nameSpec"):
                if field in spec:
                    attrib[field] = spec[field]
            ET.SubElement(grp, "Gem", **attrib)
    cset = root.find("Config/ConfigSet")
    if custom_mods:
        ET.SubElement(cset, "CustomModifierBlock", enabled="true", title="TestMods").text = custom_mods
    for key, val in (cfg_inputs or {}).items():
        attr = "boolean" if isinstance(val, bool) else ("number" if isinstance(val, (int, float)) else "string")
        ET.SubElement(cset, "Input", name=key, **{attr: str(val).lower() if isinstance(val, bool) else str(val)})
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    if nodes:
        engine.call("passives_apply", nodes=nodes, level=level, points=89, ascendancyPoints=8)
    if raw_nodes:
        ids = ",".join(str(nid) for nid in raw_nodes)
        lua_exec(
            engine,
            f"local b = POBMCP.util.build(); for _, id in ipairs({{{ids}}}) do local n = b.spec.nodes[id]; if n then n.alloc = true; b.spec.allocNodes[id] = n end end; POBMCP.util.recalc()",
        )


def _invariants(engine, code: str | None = None) -> list[dict]:
    return [row for row in engine.call("damage_audit")["auditInvariants"] if code is None or row["code"] == code]


def _gaps(engine, code: str | None = None) -> list[dict]:
    return [row for row in engine.call("damage_audit")["engineGaps"] if code is None or row["code"] == code]


def test_unresolved_gem_slot_and_block_shield_split(engine):
    """Audit invariants catch enabled unresolved gem slots and distinguish block from shield producers."""
    sword = {"Weapon 1": "Rarity: NORMAL\nShortsword\n"}
    _load(
        engine, "Duelist",
        [([{"skillId": "PerforatePlayer"}, {"nameSpec": ""}, {"nameSpec": "NoSuchSkillXYZ"}], True),
         ([{"nameSpec": "", "enabled": False}], True), ([{"nameSpec": ""}], False)],
        ascendancy="Knight", items=sword,
    )
    unresolved = _invariants(engine, "unresolved_gem_slot")
    assert len(unresolved) == 2 and all(row["severity"] == "high" for row in unresolved)
    assert [(row["detail"]["slotIndex"], row["detail"]["nameSpec"]) for row in unresolved] == [(2, ""), (3, "NoSuchSkillXYZ")]

    nodes = [_KNIGHT_OF_CHITUS, _SHIELD_ONLY_NODE, _BLOCK_ONLY_NODE]
    _load(engine, "Duelist", [([{"skillId": "PerforatePlayer"}], True)], ascendancy="Knight", items=sword, raw_nodes=nodes)
    assert _invariants(engine, "unresolved_gem_slot") == []
    orphans_none = {(r["detail"].get("nodeId"), r["detail"].get("mechanic")) for r in _invariants(engine, "orphaned_mechanic")}
    assert {(_KNIGHT_OF_CHITUS, "shield_or_parry"), (_SHIELD_ONLY_NODE, "shield"), (_BLOCK_ONLY_NODE, "block")}.issubset(orphans_none)

    _load(engine, "Duelist", [([{"skillId": "PerforatePlayer"}], True)], ascendancy="Knight", items=sword, raw_nodes=nodes, custom_mods="+15% Block chance")
    orphans_block = {(r["detail"].get("nodeId"), r["detail"].get("mechanic")) for r in _invariants(engine, "orphaned_mechanic")}
    assert (_SHIELD_ONLY_NODE, "shield") in orphans_block
    assert all(nid not in {_BLOCK_ONLY_NODE, _KNIGHT_OF_CHITUS} for nid, _ in orphans_block)

    _load(engine, "Duelist", [([{"skillId": "PerforatePlayer"}], True)], ascendancy="Knight", items={**sword, "Weapon 2": "Rarity: NORMAL\nSplintered Tower Shield\n"}, raw_nodes=nodes)
    orphans_shield = {r["detail"].get("nodeId") for r in _invariants(engine, "orphaned_mechanic")}
    assert set(nodes).isdisjoint(orphans_shield)


def test_extra_engine_gap_caveats(engine):
    """Extra gap detectors report Sorcery Ward, Crossbow Ammo, Virtuous Barrier, Rage, Flames, Nightguard, and Evasion."""
    xbow = {"Weapon 1": "Rarity: NORMAL\nMakeshift Crossbow\n"}
    _load(engine, "Mercenary", [([{"skillId": "GalvanicRoundsAmmoPlayer"}], True)], ascendancy="Witchhunter", items=xbow, nodes=[_OBSESSIVE_RITUALS], custom_mods="+40000 to Armour")
    sw_ele = _gaps(engine, "sorcery_ward_uncapped")
    assert len(sw_ele) == 1 and sw_ele[0]["severity"] == "high" and sw_ele[0]["detail"]["sharedElementalAegis"] > 5000
    ammo = _gaps(engine, "crossbow_ammo_zero_mana_and_phantom_dps")
    assert len(ammo) == 1 and any(s["id"] == "GalvanicRoundsAmmoPlayer" for s in ammo[0]["detail"]["skills"]) and ammo[0]["detail"]["phantomDpsEntries"]

    _load(engine, "Mercenary", [([{"skillId": "ExplosiveGrenadePlayer"}], True)], ascendancy="Witchhunter", items=xbow, nodes=[_OBSESSIVE_RITUALS, _CEREMONIAL_ABLUTION], custom_mods="+40000 to Armour")
    sw_all = _gaps(engine, "sorcery_ward_uncapped")
    assert len(sw_all) == 1 and sw_all[0]["detail"]["sharedAegis"] > 5000
    assert _gaps(engine, "crossbow_ammo_zero_mana_and_phantom_dps") == []

    _load(engine, "Mercenary", [([{"skillId": "ExplosiveGrenadePlayer"}], True)], ascendancy="Witchhunter", items=xbow, nodes=[_OBSESSIVE_RITUALS], custom_mods="+2000 to Armour")
    assert _gaps(engine, "sorcery_ward_uncapped") == []

    _load(engine, "Mercenary", [([{"skillId": "ExplosiveGrenadePlayer"}], True)], ascendancy="Gemling Legionnaire", items={**xbow, "Body Armour": "Rarity: NORMAL\nTattered Robe\n"}, nodes=[_ESSENCE_OF_VIRTUE])
    vb = _gaps(engine, "virtuous_barrier_es_bug")
    assert len(vb) == 1 and vb[0]["detail"]["energyShield"] > 0 and vb[0]["detail"]["phantomEnergyShieldInc"] >= 15

    _load(engine, "Mercenary", [([{"skillId": "ExplosiveGrenadePlayer"}], True)], ascendancy="Gemling Legionnaire", items=xbow, nodes=[_ESSENCE_OF_VIRTUE])
    assert _gaps(engine, "virtuous_barrier_es_bug") == []

    club = {"Weapon 1": "Rarity: NORMAL\nWooden Club\n"}
    _load(engine, "Druid", [([{"skillId": "EarthquakePlayer"}], True)], ascendancy="Shaman", items=club, nodes=[_FURIOUS_WELLSPRING])
    fw = _gaps(engine, "furious_wellspring_rage_regen_bug")
    assert len(fw) == 1 and fw[0]["detail"]["rageRegenPercent"] == 6 and fw[0]["detail"]["rageRegenRecovery"] == 0

    _load(engine, "Druid", [([{"skillId": "EarthquakePlayer"}], True)], ascendancy="Shaman", items=club, nodes=[_FURIOUS_WELLSPRING], cfg_inputs={"multiplierRage": 50})
    assert _gaps(engine, "furious_wellspring_rage_regen_bug") == []

    qstaff = {"Weapon 1": "Rarity: NORMAL\nWrapped Quarterstaff\n"}
    _load(engine, "Monk", [([{"skillId": "TempestFlurryPlayer"}], True)], ascendancy="Acolyte of Chayula", items=qstaff, nodes=[_WAKING_DREAM])
    pf = _gaps(engine, "purple_flame_default_inflation")
    assert len(pf) == 1 and pf[0]["detail"]["stacks"] == 10 and pf[0]["detail"]["extraChaosPercent"] >= 100

    _load(engine, "Monk", [([{"skillId": "TempestFlurryPlayer"}], True)], ascendancy="Acolyte of Chayula", items=qstaff, nodes=[_WAKING_DREAM], cfg_inputs={"purpleFlameStacks": 0})
    assert _gaps(engine, "purple_flame_default_inflation") == []

    _load(engine, "Monk", [([{"skillId": "TempestFlurryPlayer"}], True)], ascendancy="Acolyte of Chayula", items=qstaff, nodes=[_EMBRACE_THE_NIGHT])
    ng = _gaps(engine, "nightguard_excluded_from_maxhit")
    assert len(ng) == 1 and ng[0]["detail"]["nightguard"] > 0 and ng[0]["detail"]["unreservedNightguard"] > 0

    _load(engine, "Ranger", [([{"skillId": "LightningArrowPlayer"}], True)], ascendancy="Pathfinder", items={"Weapon 1": "Rarity: NORMAL\nCrude Bow\n"}, nodes=[_SUSTAINABLE_PRACTICES], custom_mods="+5000 to Evasion Rating")
    ev = _gaps(engine, "evasion_to_elemental")
    assert len(ev) == 1 and set(ev[0]["detail"]["elements"]) == {"Fire", "Cold", "Lightning"}


def test_missing_base_flag_area_melee_and_controls(engine):
    """missing_base_flag catches real Area/Melee non-empty baseFlags bugs with zero false positives."""
    _load(engine, "Mercenary", [([{"skillId": "SiegeBallistaPlayer"}], True)], items={"Weapon 1": "Rarity: NORMAL\nMakeshift Crossbow\n"})
    sb = _gaps(engine, "missing_base_flag")
    assert len(sb) == 1 and sb[0]["detail"]["skillId"] == "SiegeBallistaProjectilePlayer" and sb[0]["detail"]["missingFlags"] == ["Area"]

    qstaff = {"Weapon 1": "Rarity: NORMAL\nWrapped Quarterstaff\n"}
    _load(engine, "Monk", [([{"skillId": "FallingThunderPlayer"}], True)], items=qstaff)
    ft = _gaps(engine, "missing_base_flag")
    assert len(ft) == 1 and ft[0]["detail"]["skillId"] == "FallingThunderPlayer" and ft[0]["detail"]["missingFlags"] == ["Area"]

    for melee_sid in ("GlacialCascadePlayer", "FrozenLocusPlayer"):
        _load(engine, "Monk", [([{"skillId": melee_sid}], True)], items=qstaff)
        mg = _gaps(engine, "missing_base_flag")
        assert len(mg) == 1 and mg[0]["detail"]["skillId"] == melee_sid and mg[0]["detail"]["missingFlags"] == ["Melee"]

    for cls, sid, wpn in (
        ("Warrior", "EarthquakePlayer", "Rarity: NORMAL\nWooden Club\n"),
        ("Warrior", "ShockwaveTotemPlayer", "Rarity: NORMAL\nWooden Club\n"),
        ("Huntress", "HeraldOfIcePlayer", "Rarity: NORMAL\nHardwood Spear\n"),
        ("Duelist", "PerforatePlayer", "Rarity: NORMAL\nShortsword\n"),
    ):
        _load(engine, cls, [([{"skillId": sid}], True)], items={"Weapon 1": wpn})
        assert _gaps(engine, "missing_base_flag") == [], f"False missing_base_flag on {sid}"
