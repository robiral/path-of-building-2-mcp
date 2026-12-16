"""Check sequential native equipment trials, linked exports and explicit purchases."""

from datetime import datetime, timezone

import pytest
from test_generate import generate

from pob2_mcp import codes
from pob2_mcp.engine import PobError
from pob2_mcp.toolset_generate import _schedule

pytestmark = pytest.mark.engine

CORE = {"Weapon 1", "Weapon 2", "Helmet", "Body Armour", "Boots", "Gloves", "Amulet", "Belt", "Ring 1", "Ring 2"}


def check_trials(stage, limit):
    rows = stage["optimizations"]
    assert len(rows) == len(CORE) and {row["slot"] for row in rows} == CORE
    assert any(row["accepted"] and not row["slot"].startswith("Ring") for row in rows)
    damage = stage["baselineDPS"]
    for row in rows:
        assert 0 < row["coverage"]["screened"] <= limit
        assert row["coverage"]["measured"] == 1
        assert row["baselineDPS"] == pytest.approx(damage)
        if row["accepted"]:
            assert row["affixes"]
            assert row["recheckedDPS"] > damage or row["defenceGain"] > 0
            damage = row["recheckedDPS"]
        else:
            assert row["reason"] and row["recheckedDPS"] == damage
    assert stage["combat"]["sustainedDPS"] >= damage
    assert stage["optimization"]["recheckedDPS"] == stage["combat"]["sustainedDPS"]


def test_linked_equipment(engine):
    history = {}
    for args in _schedule(None, None, None):
        limit = 24 if args["stage"] == 1 else 3
        stage = engine.call("generate_stage", **args, ascendancy="Deadeye", skill="Lightning Arrow",
                            trialLimit=limit, includeUtilities=True)
        assert not stage["failures"]
        check_trials(stage, limit)
        plan = stage["utilities"]["recommendations"]
        assert all(item["candidates"] > 0 and "raw" not in item for item in plan)
        items = engine.call("catalog_loadout")["items"]
        assert {item["slot"] for item in items} == CORE | {item["slot"] for item in plan}
        assert {"Flask 1", "Flask 2", "Charm 1"} <= {item["slot"] for item in plan}
        history[args["name"]] = items
        code = codes.encode(engine.call("build_export")["xml"])
        engine.call("build_load_xml", xml=codes.decode(code))
        restored = engine.call("generate_measure", **args)
        assert not restored["failures"] and restored["active"] == args["name"]
        assert restored["combat"]["sustainedDPS"] == pytest.approx(stage["combat"]["sustainedDPS"])
    assert len(history) == 7
    for name, items in history.items():
        assert engine.call("loadout_select", name=name)["active"] == name
        assert engine.call("catalog_loadout")["items"] == items


def test_first_level_offer(engine, monkeypatch):
    purchase = dict(name="First", league="Standard", currency="Exalted Orb", unit_price="1", quantity=1,
                    observed_at=datetime.now(timezone.utc).isoformat(), source="fixture")
    raw = "Rarity: RARE\nFirst\nIron Ring\n--------\nAdds 5 to 10 Physical Damage to Attacks"
    result = generate(engine, monkeypatch, ascendancy="Deadeye", skill="Lightning Arrow", target_level=1,
                      trial_limit=2, budget_mode="capped", league="Standard", cap="1", currency="Exalted Orb",
                      upgrades=[dict(stage=1, slot="Ring 1", raw=raw, purchase=purchase)])
    assert result["status"] == "complete", result["failures"]
    stage, = result["stages"]
    assert stage["level"] == 1 and stage["points"] == {"used": 0, "ascendancyUsed": 0}
    assert result["upgrades"][0]["reason"] == "accepted"
    ring = next(row for row in stage["optimizations"] if row["slot"] == "Ring 1")
    assert ring["replacedByOffer"] and not ring["accepted"] and ring["coverage"]["screened"]
    engine.call("build_load_xml", xml=codes.decode(stage["code"]))
    items = engine.call("catalog_loadout")["items"]
    assert len(items) == 10 and any("First" in item["name"] for item in items)


def test_failed_transition(engine):
    engine.call("build_new", className="Warrior", level=12)
    before = engine.call("build_export")
    depth = engine.call("build_info")["historyDepth"]
    with pytest.raises(PobError, match="Unknown equipment skill"):
        engine.call("generate_stage", stage=2, name="Act 2", level=25, penalty=-10, skill="Unknown")
    assert engine.call("build_export") == before
    assert engine.call("build_info")["historyDepth"] == depth
