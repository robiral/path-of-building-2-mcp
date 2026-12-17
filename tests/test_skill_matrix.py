"""Exercise the loaded catalog against native optimizer entry points."""

import json
from collections import Counter

import pytest
from conftest import lua_exec

pytestmark = pytest.mark.engine


def test_catalog(engine):
    engine.call("build_new", className="Sorceress", level=90)
    classes = engine.call("build_list_classes")["classes"]
    expected = {name for hero in classes for name in hero["ascendancies"]}
    total = engine.call("catalog_skills", limit=1)["total"]
    data = json.loads(lua_exec(engine, """
        local H, build = POBMCP.handlers, POBMCP.util.build()
        local rows, ascendancies = {}, {}
        for _, entry in pairs(build.spec.tree.ascendNameMap) do
            if entry.ascendClassId ~= 0 then
                local tree = H.catalog_nodes({ ascendancy = entry.ascendClass.name })
                table.insert(ascendancies, tree.ascendancy)
            end
        end
        for _, gem in pairs(build.data.gems) do
            if not gem.grantedEffect.support then
                local row = { name = gem.name, id = gem.id,
                    available = (gem.Tier or 0) > 0 and not gem.grantedEffect.hideFromSideBar }
                table.insert(rows, row)
                local ok, options = pcall(H.gems_supports, { skill = gem.id, stage = 7 })
                if ok then
                    local selection = { skill = gem.id, supports = {} }
                    local choices = POBMCP.supportCandidates(selection, options.limits)
                    row.compatible, row.candidates = options.total, #choices
                    local applied, result = pcall(H.gems_apply, selection)
                    if not applied then
                        if not result.pobmcp then error(result) end
                        row.reason = result.message
                        row.status = "gated"
                    else
                        local report = H.combat_report({ enemy = "boss" })
                        if not report.sustainKnown then
                            row.status, row.reason = "unverified", "Resource sustain unknown"
                        elseif report.sustainedDPS <= 0 then
                            row.status, row.reason = "utility or zero damage", "No sustained DPS"
                        else
                            row.status = "measured"
                        end
                    end
                else
                    if not options.pobmcp then error(options) end
                    row.status = "untiered or hidden"
                    row.reason = options.message
                end
            end
        end
        return require("dkjson").encode({ rows = rows, ascendancies = ascendancies })
    """))
    rows, ascendancies = data["rows"], data["ascendancies"]
    assert len(rows) == total
    assert len(ascendancies) == len(expected)
    assert set(ascendancies) == expected
    assert len({row["id"] for row in rows}) == total
    for row in rows:
        assert row["name"]
        if row["status"] != "measured":
            assert row["reason"], row
        if row["status"] != "untiered or hidden":
            assert 0 <= row["candidates"] <= row["compatible"], row
        assert row["available"] == ("candidates" in row), row
    assert any(row["name"] == "Spark" and row.get("candidates", 0) > 0 for row in rows)
    print(len(ascendancies), total, Counter(row["status"] for row in rows))
    print("With exchange candidates", sum(row.get("candidates", 0) > 0 for row in rows))
