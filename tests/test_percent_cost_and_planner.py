"""Verify percent resource-cost sustain in combat.lua and multi-effect alignment in planner.lua."""

from __future__ import annotations

import json
from contextlib import contextmanager
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest

from conftest import lua_exec

pytestmark = pytest.mark.engine

_BLOOD_MAGE_XML = (
    Path(__file__).resolve().parents[1]
    / "docs/gauntlet/builds/witch/blood_mage/exsanguinate_blood_barbs_blood_mage.xml"
)
_DARK_EFFIGY_ID = "Metadata/Items/Gem/SkillGemDarkEffigy"
_CONTROLLED_DESTRUCTION_ID = "Metadata/Items/Gems/SupportGemControlledDestruction"


@contextmanager
def _patched_output(engine, lua_patch: str):
    lua_exec(engine, f"""
        local U = POBMCP.util
        U._orig_output_test = U.output
        U.output = function()
            local copy = {{}}
            for k, v in pairs(U._orig_output_test()) do copy[k] = v end
            {lua_patch}
            return copy
        end
    """)
    try:
        yield
    finally:
        lua_exec(engine, """
            local U = POBMCP.util
            if U._orig_output_test then U.output, U._orig_output_test = U._orig_output_test, nil end
        """)


def test_percent_cost_sustain(engine):
    """Percent costs deduct against basePool across pools and mark missing pools/stats unknown."""
    engine.call("build_new", className="Witch", level=20)
    root = ET.fromstring(engine.call("build_export")["xml"])
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true", includeInFullDPS="true")
    ET.SubElement(group, "Gem", skillId="ExsanguinatePlayer", level="1", quality="0", enabled="true")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))

    raw = json.loads(lua_exec(engine, """
        local o = POBMCP.util.output()
        return require("dkjson").encode({
            pctRate = o.LifePercentPerSecondCost, regen = o.LifeRegenRecovery, dps = o.TotalDPS,
        })
    """))
    assert raw["pctRate"] > 0 and raw["regen"] == 0 and raw["dps"] > 0

    low_regen = engine.call("combat_report")
    low_life = low_regen["states"][0]["sustain"]["resources"]["Life"]
    assert low_regen["burstDPS"] > 0 and low_regen["sustainKnown"] is True
    assert low_life["fraction"] == 0 and low_regen["sustainedDPS"] == 0
    assert low_life["perSecond"] > 0

    with _patched_output(engine, "copy.Life, copy.LifeUnreserved, copy.LifeCostPayablePool = nil, nil, nil"):
        missing_pool = engine.call("combat_report")
    assert missing_pool["sustainKnown"] is False and missing_pool["states"][0]["sustain"]["unknown"] is True
    assert any("Life cost or payable pool unknown." in w for w in missing_pool["states"][0]["warnings"])

    with _patched_output(
        engine,
        "copy.LifePercentHasCost, copy.LifePercentCost = true, nil\n"
        "copy.LifePercentPerSecondHasCost, copy.LifePercentPerSecondCost = true, nil",
    ):
        missing_raw = engine.call("combat_report")
    assert missing_raw["sustainKnown"] is False and missing_raw["states"][0]["sustain"]["unknown"] is True

    with _patched_output(
        engine,
        "copy.LifePercentCost, copy.LifePercentPerSecondCost = 0, 0\n"
        "copy.LifePercentHasCost, copy.LifePercentPerSecondHasCost = false, false\n"
        "copy.EnergyShield, copy.EnergyShieldRegenRecovery, copy.NetEnergyShieldRegen = 500, 25, 25\n"
        "copy.ESPercentCost, copy.ESPercentPerSecondCost = 5, 10\n"
        "copy.ESPercentHasCost, copy.ESPercentPerSecondHasCost = true, true",
    ):
        es_rep = engine.call("combat_report")
    es_res = es_rep["states"][0]["sustain"]["resources"]["EnergyShield"]
    assert es_res["cost"] == pytest.approx(25.0) and es_res["perSecond"] == pytest.approx(50.0)
    assert es_res["fraction"] == pytest.approx(0.5) and es_rep["sustainKnown"] is True

    engine.call("build_load_xml", xml=_BLOOD_MAGE_XML.read_text(encoding="utf-8"))
    engine.call("loadout_select", name="L90 Endgame")
    bm = engine.call("combat_report", enemy="pinnacle")
    bm_life = bm["states"][0]["sustain"]["resources"]["Life"]
    assert bm_life["perSecond"] == pytest.approx(480.05, rel=1e-3)
    assert bm_life["fraction"] == 1.0 and bm["sustainKnown"] is True
    assert bm["sustainedDPS"] == pytest.approx(96219.1, rel=1e-4)


def test_planner_secondary_effect_and_enable_global2(engine):
    """planner_import enables secondary effects (enableGlobal2=true) and supports them via gem_compat."""
    lua_exec(engine, """
        local saved = POBMCP.gemCompat
        POBMCP.gemCompat = nil
        local ok, mod = pcall(dofile, POBMCP_API_DIR .. "/planner.lua")
        POBMCP.gemCompat = saved
        assert(ok and type(mod.planner_import) == "function", tostring(mod))
    """)
    report = engine.call(
        "planner_import",
        build={
            "name": "Dark Effigy Planner",
            "ascendancy": "Witch1",
            "skills": [{"id": _DARK_EFFIGY_ID, "support_skills": [_CONTROLLED_DESTRUCTION_ID]}],
        },
        level=65,
    )
    assert report["counts"]["actives"] == 1 and report["counts"]["supports"] == 1
    assert report["counts"]["supportsMissing"] == 0
    assert report["losses"]["actives"] == [] and report["losses"]["supports"] == []

    exported = engine.call("build_export")
    assert 'enableGlobal2="true"' in exported["xml"]
    engine.call("build_load_xml", xml=exported["xml"])

    state = json.loads(lua_exec(engine, """
        local b = POBMCP.util.build()
        local g = b.skillsTab.socketGroupList[1]
        local effects = {}
        for _, sk in ipairs(POBMCP.util.env().player.activeSkillList) do
            if sk.socketGroup == g then
                local list = {}
                for _, eff in ipairs(sk.effectList) do table.insert(list, eff.grantedEffect.name) end
                effects[sk.activeEffect.grantedEffect.name] = list
            end
        end
        local o = POBMCP.util.output()
        return require("dkjson").encode({
            enableGlobal2 = g.gemList[1].enableGlobal2, effects = effects,
            fullDPS = o.FullDPS, skillDPS = o.SkillDPS,
        })
    """))
    assert state["enableGlobal2"] is True
    assert "Vile Effusion" in state["effects"]
    assert "Controlled Destruction" in state["effects"]["Vile Effusion"]
    assert state["fullDPS"] > 0
    assert any(row["name"] == "Vile Effusion" and row["dps"] > 0 for row in state["skillDPS"])
