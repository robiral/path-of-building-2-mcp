"""Verify Ritualist Unfurled Finger Ring 3 auto-equipment, upgradeBases, utilitySlots preservation, and Mystic Attunement."""

from __future__ import annotations

import json

import pytest

from conftest import lua_exec
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine

_HYPOTHETICAL_WARNING = "Hypothetical rare affixes on local bases. Drops, prices and acquisition are unverified."


def _lua_json(engine, code: str):
    return json.loads(lua_exec(engine, code))


def _ring3_delta(engine) -> dict:
    return _lua_json(engine, """
        local json = require("dkjson")
        local U = POBMCP.util
        local tab = U.build().itemsTab
        local s = tab.slots["Ring 3"]
        local id = s.selItemId
        local withR = { Life = U.output().Life, Dex = U.output().Dex, Light = U.output().LightningResist + U.output().LightningResistOverCap }
        s:SetSelItemId(0); tab:PopulateSlots(); U.recalc()
        local noR = { Life = U.output().Life, Dex = U.output().Dex, Light = U.output().LightningResist + U.output().LightningResistOverCap }
        s:SetSelItemId(id); tab:PopulateSlots(); U.recalc()
        return json.encode({
            Life = withR.Life - noR.Life,
            Dex = withR.Dex - noR.Dex,
            Light = withR.Light - noR.Light,
            eff = U.env().player.modDB:Sum("INC", nil, "EffectOfBonusesFromRing 3"),
        })
    """)


def test_ritualist_ring3_auto_equip_upgrade_and_attunement(engine):
    """Verify Ritualist Unfurled Finger Ring 3 auto-equip, stale scrub/rollback, upgradeBases, utilitySlots skip, and Mystic Attunement."""
    engine.call("build_new", className="Huntress", ascendancy="Ritualist", level=75)
    engine.call("passives_apply", nodes=[17058, 34785], stage=7)
    stale_raw = "Rarity: RARE\nStale Relic\nIron Ring\n--------\n+10 to maximum Life"
    engine.call("equipment_apply", items=[dict(slot="Ring 3", raw=stale_raw)])

    lua_exec(engine, 'POBMCP.util.build().itemsTab.slots["Helmet"].inactive = true')
    try:
        with pytest.raises(PobError, match="Unknown or inactive equipment slot 'Helmet'"):
            engine.call("equipment_apply", auto=True, skill="Lightning Spear", level=75, stage=7)
    finally:
        lua_exec(engine, 'POBMCP.util.build().itemsTab.slots["Helmet"].inactive = false')
    rolled = _lua_json(engine, """
        local json = require("dkjson")
        local tab = POBMCP.util.build().itemsTab
        local it = tab.items[tab.slots["Ring 3"].selItemId]
        return json.encode({ name = it and it.name or nil })
    """)
    assert rolled["name"] and "Stale Relic" in rolled["name"]

    eq = engine.call("equipment_apply", auto=True, skill="Lightning Spear", level=75, stage=7)
    items = {row["slot"]: row for row in eq["items"]}
    assert eq["warnings"] == [_HYPOTHETICAL_WARNING] and engine.call("build_info")["warnings"] == []
    assert len(items) == 11 and "Ring 3" in items
    assert (items["Ring 1"]["base"], items["Ring 2"]["base"], items["Ring 3"]["base"]) == (
        "Ruby Ring", "Sapphire Ring", "Topaz Ring",
    )
    assert items["Ring 3"]["type"] == "Ring" and items["Ring 3"]["affixes"]
    assert "Stale Relic" not in items["Ring 3"]["name"]

    check = _lua_json(engine, """
        local json = require("dkjson")
        local tab = POBMCP.util.build().itemsTab
        local s = tab.slots["Ring 3"]
        local idBefore, rawBefore = s.selItemId, tab.items[s.selItemId].raw
        local up = POBMCP.upgradeBases({ level = 75, stage = 7, skill = "Lightning Spear" }, { items = {}, warnings = {} })
        local upMap = {}
        for _, row in ipairs(up.items) do upMap[row.slot] = row.base end
        local util = POBMCP.utilitySlots({ level = 75, stage = 7, includeUtilities = true })
        local idAfter, rawAfter = s.selItemId, tab.items[s.selItemId].raw
        local utilSlots, skipReason = {}, nil
        for _, row in ipairs(util.items) do table.insert(utilSlots, row.slot) end
        for _, sk in ipairs(util.skips) do
            if sk.slot == "Ring 3" then skipReason = sk.reason end
        end
        return json.encode({
            idBefore = idBefore, idAfter = idAfter, sameRaw = rawBefore == rawAfter,
            upCount = #up.items, upRing3 = upMap["Ring 3"],
            utilSlots = utilSlots, skipReason = skipReason,
        })
    """)
    assert check["upCount"] == 11 and check["upRing3"] == "Topaz Ring"
    assert check["idBefore"] > 0 and check["idAfter"] == check["idBefore"] and check["sameRaw"] is True
    assert "Ring 3" not in check["utilSlots"]
    assert check["skipReason"] == "Retained explicit equipment or active effect"

    engine.call("passives_apply", nodes=[17058, 34785, 3223], stage=7)
    before = _ring3_delta(engine)
    engine.call("passives_apply", nodes=[17058, 34785, 3223, 7068], stage=7)
    after = _ring3_delta(engine)
    assert before["eff"] == 0 and after["eff"] == 25
    assert after["Light"] == int(before["Light"] * 1.25) > before["Light"]
    assert after["Life"] > before["Life"] and after["Dex"] > before["Dex"]

    engine.call("passives_apply", refund=[7068, 3223, 34785], stage=7)
    respec_eq = engine.call("equipment_apply", auto=True, skill="Lightning Spear", level=75, stage=7)
    respec_slots = {row["slot"] for row in respec_eq["items"]}
    assert len(respec_slots) == 10 and "Ring 3" not in respec_slots
    assert lua_exec(engine, 'return POBMCP.util.build().itemsTab.slots["Ring 3"].selItemId') == 0


def test_non_ritualist_excludes_ring3(engine):
    """Verify non-Ritualist builds never equip or emit Ring 3 on auto equipment or upgradeBases."""
    engine.call("build_new", className="Huntress", ascendancy="Amazon", level=75)
    eq = engine.call("equipment_apply", auto=True, skill="Lightning Spear", level=75, stage=7)
    items = {row["slot"]: row for row in eq["items"]}
    assert len(items) == 10 and "Ring 3" not in items
    state = _lua_json(engine, """
        local json = require("dkjson")
        local tab = POBMCP.util.build().itemsTab
        local up = POBMCP.upgradeBases({ level = 75, stage = 7, skill = "Lightning Spear" }, { items = {}, warnings = {} })
        local upSlots = {}
        for _, row in ipairs(up.items) do table.insert(upSlots, row.slot) end
        return json.encode({ ring3Id = tab.slots["Ring 3"].selItemId, upSlots = upSlots })
    """)
    assert state["ring3Id"] == 0
    assert len(state["upSlots"]) == 10 and "Ring 3" not in state["upSlots"]
