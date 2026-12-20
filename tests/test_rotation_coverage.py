"""Rotation limits travel with combat estimates and their ranking projections."""

import asyncio
import json

import pytest
from test_engine_gaps import _state
from test_path_value import spark
from test_slot_search import stage

from pob2_mcp import app, toolset_assembly
from pob2_mcp.toolset_generate import _schedule


def _check(row):
    coverage = row["rotationCoverage"]
    assert coverage["complete"] is False
    assert coverage["nextTool"] == "rotation_report"
    assert coverage["reasons"]
    return coverage["reasons"]


def test_projection_boundary():
    rows = [{key: value} for key, value in zip(
        ("baselineDPS", "selectedDPS", "recheckedDPS", "sustainedDPS"), (1, 2, 0, -1), strict=True
    )]
    native = {"FullDPS": 1, "CombinedDPS": 2}
    result = json.loads(app.to_text({"stages": [{"optimizations": rows}], "native": native}))
    for original, row in zip(rows, result["stages"][0]["optimizations"], strict=True):
        _check(row)
        assert set(original) == set(row) - {"rotationCoverage"}
    assert result["native"] == native
    assert "rotation_report" in app.INSTRUCTIONS


@pytest.mark.engine
def test_audit_and_combat(engine, spark, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    before = _state(engine)
    audit = json.loads(asyncio.run(toolset_assembly.damage_audit()))
    combat = json.loads(asyncio.run(toolset_assembly.combat_report()))
    assert _state(engine) == before
    for row in (audit, audit["boss"], combat, *combat["comparison"].values()):
        assert any("overlap" in reason.lower() for reason in _check(row))
    assert combat["sustainedDPS"] == audit["boss"]["sustainedDPS"]


@pytest.mark.engine
def test_generation(engine):
    result = engine.call("generate_stage", **_schedule(12, None, None)[0], ascendancy="Titan",
                         skill="Earthquake", deferOptimization=True)
    stage_result = json.loads(app.to_text(result))
    assert stage_result["trials"]
    for row in (stage_result["combat"], stage_result["supportSearch"], *stage_result["trials"]):
        _check(row)


@pytest.mark.engine
def test_optimization(engine, stage):
    result = engine.call("optimize_item", generation=True, slot="Weapon 1", base=stage["Weapon 1"],
                         item_level=90, max_trials=12, finalists=2)
    search = json.loads(app.to_text(result))
    assert search["trials"]
    for row in (search["baseline"], search["measured"], search["deltas"], *search["trials"]):
        _check(row)


@pytest.mark.engine
def test_passive_ranking(spark):
    report = json.loads(app.to_text(spark("passives_compare", nodes=[15618], goal="boss")))
    row = report["rows"][0]
    for metrics in (report["before"], row["after"], row["delta"], row["perPoint"]):
        _check(metrics)
