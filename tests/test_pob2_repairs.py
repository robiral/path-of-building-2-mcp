import asyncio
import base64
import json
import zlib
from datetime import datetime, timezone
from unittest.mock import AsyncMock

import pytest

from pob2_mcp import codes, toolset_generate as generate
from pob2_mcp.engine import PobError
from pob2_mcp.synergy.build_package import apply_synergy_package, build_synergy_plan
from pob2_mcp.synergy.consistency import diff_mechanic_consistency
from test_luasyntax import run


def test_incomplete_build_stream():
    xml = "<PathOfBuilding2><Build level='90'/></PathOfBuilding2>"
    compressed = zlib.compress(xml.encode())
    assert codes.decode(base64.b64encode(compressed).decode().rstrip("=")) == xml
    for cut in (1, 4, 12):
        with pytest.raises(codes.CodeError, match="incomplete"):
            codes.decode(base64.urlsafe_b64encode(compressed[:-cut]).decode())


def test_safe_access_belongs_to_whole_expression():
    assert run(b"local a=1; local t=nil; a += (t?.v or 2); return a") == 3
    assert run(b"local a=1; local t=nil; a += t?.v or 2; return a") == 3
    assert run(b"local a=3; local t={v=4}; a *= t?['v'] + 1; return a") == 15
    assert run(b"local f=|t| -> t?.:len() or 2; return f('abc'), f(nil)") == (3, 2)


def test_continue_in_value_position():
    assert run(b"for i=1,2 do if i==1 then continue end return i end") == 2
    assert run(b"local a=0; for i=1,2 do if i==1 then continue end a=i; break end return a") == 2
    assert run(b"local continue=3; for i=1,1 do return continue end") == 3
    assert run(b"local continue=3; for i=1,1 do local a=continue; return a + continue end") == 6
    assert run(b"local continue=3; for i=1,1 do local t={continue;}; return t[1] end") == 3
    assert run(b"local continue=3; for i=1,1 do local t={2;continue;}; return t[2] end") == 3
    assert run(b"local t={function() local n=0 for i=1,2 do if i==1 then continue end n=i end return n end}; return t[1]()") == 2


def test_refresh_keeps_order_quantity(monkeypatch):
    quote = dict(name="Item", quantity=1, source="fixture", league="Test", currency="Orb",
                 unit_price="6", observed_at=datetime.now(timezone.utc).isoformat())
    monkeypatch.setattr(generate, "lookup_price", AsyncMock(return_value=json.dumps({"quotes": [{"purchase": quote}]})))
    upgrade = AsyncMock(return_value="accepted")
    monkeypatch.setattr(generate, "_try_item", upgrade)
    offer = generate.Upgrade(stage=1, slot="Ring 1", raw="test", category="Ring", purchase=dict(name="Item", quantity=2))
    basket = generate.Basket("capped", "Test", "Orb", 10, [])
    asyncio.run(basket.consider(None, {}, {}, offer))
    assert basket.decisions[0]["reason"] == "over_budget"
    assert basket.decisions[0]["budget"]["known_subtotal"] == "12"
    upgrade.assert_not_awaited()
    basket = generate.Basket("capped", "Test", "Orb", 12, [])
    assert asyncio.run(basket.consider(None, {}, {}, offer)) == offer.slot
    assert basket.purchases[0].quantity == 2
    assert asyncio.run(basket.check())["known_subtotal"] == "12"


def test_count_repeated_orphans():
    def raw(*indices):
        return {"groups": [{"index": i, "enabled": True, "socketedActives": [{"name": "Berserk"}],
                            "unappliedSupports": ["Split"]} for i in indices]}

    assert not diff_mechanic_consistency(raw(1), raw(2))["hasRegressions"]
    assert not diff_mechanic_consistency(raw(1, 2), raw(2, 1))["hasRegressions"]
    added = diff_mechanic_consistency(raw(1), raw(1, 2))
    assert added["hasRegressions"]
    for kind in ("Supports", "Consumers"):
        assert [r["groupIndex"] for r in added["newlyOrphaned" + kind]] == [2]
    resolved = diff_mechanic_consistency(raw(2, 1), raw(1))["resolvedOrphans"]
    assert [(r["category"], r["groupIndex"]) for r in resolved] == [("support", 2), ("consumer", 2)]


def test_meta_payloads_survive_application():
    payloads = {"Cast on Critical": ["Comet"], "Blasphemy": ["Temporal Chains"]}
    plan = asyncio.run(build_synergy_plan("Blood Mage", "Spark"))
    combat = {"states": [{"sustain": {}}], "sustainedDPS": 100}
    stage = {"gems": {"groups": [{"skill": "Spark", "supports": []}]}, "combat": combat}
    audit = {"groups": [], "spirit": {"unreserved": 200}}
    sent = []

    async def call(method, **args):
        if method == "skill_inspect":
            name = args["skill"]
            if name in payloads:
                return dict(name=name, tier=1, skillTypes=["Meta"], levelCurve=[{"level": 10}])
            if name in ("Comet", "Temporal Chains"):
                return dict(name=name, tier=1, support=False)
            raise KeyError(name)
        if method == "gems_apply":
            spec, = args["addGroups"]
            sent.append(spec)
            gems = [dict(name=spec["skill"], level=10, quality=spec["quality"], enabled=True)]
            gems.extend(dict(name=s, enabled=True, support=False) for s in spec.get("socketedSkills", []))
            audit["groups"].append(dict(label=spec["label"], enabled=True, gems=gems))
            return {"groups": [spec]}
        if method == "generate_measure":
            return dict(combat=combat, failures=[], stats={}, points=0, active="A", level=90,
                        skill="Spark", ascendancy="Blood Mage")
        return {"audit_spirit_slots": audit, "gems_supports": {}, "build_export": {}}[method]

    engine = AsyncMock(acall=call)
    for _ in range(2):
        package = asyncio.run(apply_synergy_package(engine, {}, stage, "Blood Mage", "Spark", 90, plan))
        assert {s["skill"]: s.get("socketedSkills") for s in sent} == payloads
        assert {s["skill"]: s["socketedSkills"] for s in package["applied"]} == payloads
        assert all(s["supports"] == [] for s in package["applied"])
    assert len(sent) == 2
    main = dict(main=True, gems=[dict(name="Spark", enabled=True)])
    secondary = [dict(main=False, **g) for g in audit["groups"]]
    assert generate._groups_match([main, *secondary], stage)
    secondary[0]["gems"].pop()
    assert not generate._groups_match([main, *secondary], stage)


@pytest.mark.engine
def test_anonymous_snapshot_preserves_explicit_baseline(engine):
    engine.call("build_new", className="Witch", level=30)
    names = engine.call("build_snapshot", name="baseline")["snapshots"]
    reserved = f"snapshot {len(names) + 2}"
    assert reserved not in names
    engine.call("build_snapshot", name=reserved)
    engine.call("build_set_character", level=50)
    before = engine.call("build_compare", name=reserved)["changes"]
    assert before
    saved = engine.call("build_snapshot")
    assert saved["saved"] != reserved
    assert engine.call("build_compare", name=reserved)["changes"] == before
    engine.call("build_snapshot", name=reserved)
    assert not engine.call("build_compare", name=reserved)["changes"]


@pytest.mark.engine
def test_tierless_skill_curve(engine):
    engine.call("build_new", className="Witch", level=90)
    inspect = dict(skill="MeleeUnarmedPlayer", gemLevel=17)
    assert not engine.call("skill_inspect", **inspect, includeLevelCurve=False)["levelCurve"]
    result = engine.call("skill_inspect", **inspect)
    assert result["tier"] == 0
    assert [row["level"] for row in result["levelCurve"]] == [1, 10, 12, 17, 18, 20]


@pytest.mark.engine
def test_calcs_actor_validation(engine):
    engine.call("build_new", className="Witch", level=90)
    assert engine.call("calc_sections") == engine.call("calc_sections", actor="player")
    with pytest.raises(PobError, match="no minion"):
        engine.call("calc_sections", actor="minion")
    for actor in ("Minion", "bogus", ""):
        with pytest.raises(PobError, match="actor must be"):
            engine.call("calc_sections", actor=actor)
