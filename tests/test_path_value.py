"""Native passive route valuation and trial isolation."""

import pytest
from conftest import lua_exec

from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def spark(engine):
    call = engine.call
    call("build_new", className="Sorceress", level=90)
    call("passives_apply", nodes=[57710])
    call("gems_apply", skill="Spark")
    return call


def test_route_cost(engine):
    call = engine.call
    call("build_new", className="Deadeye", level=38)
    target = call("passives_search", query="Attribute", ascendancy=False, limit=1)["nodes"][0]
    result = call("passives_compare", nodes=[target["id"], target["path"][0]])
    rows = {r["id"]: r for r in result["rows"]}
    row = rows[target["id"]]
    assert row["cost"] == len(row["path"]) == 2
    assert row["path"] == target["path"]
    assert row["perPoint"]["Dex"] == 2.5
    assert row["nodes"][-1]["attribute"] == "Dexterity"
    assert rows[target["path"][0]]["cost"] == 1
    call("passives_apply", nodes=[target["id"]])
    refund = call("passives_compare", nodes=target["path"][:1])["rows"][0]
    assert refund["allocated"] and refund["cost"] == 2
    assert sorted(refund["path"]) == sorted(target["path"])
    assert refund["effectiveDelta"] == -2 and refund["delta"]["Dex"] == -5


def test_restore(engine, spark):
    spark("equipment_apply", items=[dict(slot="Ring 1", raw="Rarity: NORMAL\nIron Ring")])
    lua_exec(engine, """
        local b = POBMCP.util.build()
        b.spec.attributeIndex = 3
        b.spec.allocMode = 1
    """)
    before = spark("build_export")
    check = """
        local b = POBMCP.util.build()
        return b.spec == b.treeTab.specList[b.treeTab.activeSpec], b.spec.attributeIndex,
            b.spec.allocMode, #POBMCP.util.history, POBMCP.util.output().Int
    """
    state = lua_exec(engine, check)
    assert spark("passives_compare", nodes=[15618])["rows"][0]["eligible"]
    assert lua_exec(engine, check) == state
    assert spark("build_export") == before
    lua_exec(engine, """
        local U, original = POBMCP.util, POBMCP.util.warnings
        U.warnings = function()
            if U.build().spec.allocNodes[15618] then
                U.warnings = original
                error("trial measurement failed")
            end
            return original()
        end
    """)
    with pytest.raises(PobError, match="trial measurement failed"):
        spark("passives_compare", nodes=[15618])
    assert lua_exec(engine, check) == state
    assert spark("build_export") == before


def test_low_crit(spark):
    result = spark("passives_compare", nodes=[15618, 53975], goal="boss")
    spell, bonus = result["rows"]
    assert spell["id"] == 53975 and spell["score"] > bonus["score"] > 0
    assert bonus["score"] == pytest.approx(bonus["delta"]["sustainedDPS"] / result["before"]["sustainedDPS"])
    ring = "Rarity: RARE\nTest Band\nIron Ring\n--------\n200% increased Critical Hit Chance"
    spark("equipment_apply", items=[dict(slot="Ring 1", raw=ring)])
    high = spark("passives_compare", nodes=[15618], goal="boss")
    assert high["before"]["CritChance"] > result["before"]["CritChance"]
    assert high["rows"][0]["score"] > bonus["score"]


def test_mixed(spark):
    spark("passives_apply", nodes=[33180])
    spark("gems_apply", skill="Ice Nova")
    ring = "Rarity: RARE\nTest Band\nIron Ring\n--------\n900% increased Spell Damage"
    spark("equipment_apply", items=[dict(slot="Ring 1", raw=ring)])
    nodes = [60269, 53975]
    mixed = spark("passives_compare", nodes=nodes)
    boss = spark("passives_compare", nodes=nodes, goal="boss")
    assert mixed["goal"] == "mixed" and mixed["enemy"] == boss["enemy"] == "boss"
    area, damage = mixed["rows"]
    assert area["id"] == 60269 and boss["rows"][0]["id"] == 53975
    assert area["delta"]["sustainedDPS"] < 0 < damage["delta"]["sustainedDPS"]
    assert area["after"] == boss["rows"][1]["after"]
    radius_gain = area["delta"]["AreaOfEffectRadius"] / mixed["before"]["AreaOfEffectRadius"]
    assert area["speedProxy"] == pytest.approx(radius_gain / 3)
    assert area["score"] > damage["score"] > 0


def test_mapping(engine):
    call = engine.call
    call("build_new", className="Deadeye", level=38)
    row = call("passives_compare", nodes=[61106], goal="mapping")["rows"][0]
    assert row["speedProxy"] > 0
    damage = row["delta"]["sustainedDPS"] / (row["after"]["sustainedDPS"] - row["delta"]["sustainedDPS"])
    expected = 0.5 * damage + 0.25 * row["defenceGain"] + 0.25 * row["speedProxy"]
    assert row["score"] == pytest.approx(expected / row["cost"])


def test_conditions(spark):
    spark("passives_apply", nodes=[15618])
    spark("combat_apply", config={"conditionCritRecently": True})
    row = spark("passives_compare", nodes=[32404])["rows"][0]
    assert any("conditional" in warning and "Recently" in warning for warning in row["warnings"])
    assert row["delta"]["sustainedDPS"] == 0


def test_metrics(spark):
    report = spark("combat_report")
    result = spark("passives_compare", nodes=[15618])
    before, row = result["before"], result["rows"][0]
    assert before["CritChance"] == 9
    assert before["ProjectileCount"] > 0 and before["ChainMax"] == 0
    assert before["sustainedDPS"] == pytest.approx(report["sustainedDPS"])
    assert row["delta"]["critBonusPercent"] == pytest.approx(15)
    for key in ("MovementSpeedMod", "MovementSpeedWhileUsingSkill", "Speed", "ManaRegenRecovery",
                "ManaPerSecondCost", "ChaosMaximumHitTaken", "PhysicalMaximumHitTaken", "FireResist"):
        assert before[key] == report["states"][0]["native"][key]
        assert key in row["perPoint"]


def test_modes(engine):
    call = engine.call
    call("build_new", className="Sorceress", level=38)
    lua_exec(engine, """
        local s = POBMCP.util.build().spec
        s.allocMode = 2
        s:AllocNode(s.nodes[18845])
        s.allocMode = 1
        s:AllocNode(s.nodes[44871])
        POBMCP.util.recalc()
    """)
    result = call("passives_compare", nodes=[56216, 4739])
    assert result["counts"] == dict(modes=[1, 2, 0], effective=2, shared=0, total=3, ascendancy=0)
    assert result["mode"] == result["weaponSet"] == 1
    added, inactive = result["rows"]
    assert added["effectiveDelta"] == 0 and added["cost"] == 1
    assert added["counts"]["modes"] == [2, 2, 0]
    assert not inactive["eligible"] and "Inactive" in inactive["reason"]
    assert call("passives_apply", points=2)["used"] == 2


def test_greatsword(engine):
    call = engine.call
    call("build_new", className="Warrior", level=90)
    call("passives_apply", nodes=[58815])
    assert not call("passives_search", query="Greatsword")["nodes"]
    row = call("passives_compare", nodes=[10048])["rows"][0]
    assert not row["eligible"] and "58815-37084" in row["reason"]
    with pytest.raises(PobError, match="Greatsword shortcut"):
        call("passives_apply", nodes=[10048])
    lua_exec(engine, """
        local s = POBMCP.util.build().spec
        s:AllocNode(s.nodes[37084])
        POBMCP.util.recalc()
    """)
    before = call("build_export")
    invalid = call("passives_compare", nodes=[10048])["rows"][0]
    assert "missing 29997, 30636, 57292" in invalid["reason"]
    assert call("build_export") == before
    call("build_new", className="Warrior", level=90)
    call("passives_apply", nodes=[58815, 29997, 30636, 57292])
    assert call("passives_compare", nodes=[29997])["rows"][0]["allocated"]


def test_errors(spark):
    for args in [dict(nodes=[]), dict(nodes=[1] * 13), dict(nodes=[1, 1]), dict(nodes=[1.1]),
                 dict(nodes=[-1]), dict(nodes=[1], goal="fast"), dict(nodes=[1], floors={"Life": "x"})]:
        with pytest.raises(PobError):
            spark("passives_compare", **args)
    failed = spark("passives_compare", nodes=[15618], floors={"unknown": 0})["rows"][0]
    assert "Unsupported floor" in failed["reason"] and "score" not in failed
    rows = spark("passives_compare", nodes=[56216, 999999])["rows"]
    assert all(not row["eligible"] and "score" not in row for row in rows)
    assert "Lost requirement" in rows[0]["reason"]


def test_unknown(spark):
    spark("gems_apply", skill="Spark", groups=[dict(skill="Flame Wall", includeInFullDPS=True)])
    assert not spark("combat_report")["sustainKnown"]
    result = spark("passives_compare", nodes=[15618])
    assert "sustainedDPS" not in result["before"]
    row = result["rows"][0]
    assert "score" not in row and "Inconclusive" in row["reason"]
