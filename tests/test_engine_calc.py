"""Calculation tools against the real PoB-PoE2 engine."""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.engine


@pytest.fixture
def warrior(engine):
    engine.call("build_new", className="Warrior", level=60)
    return engine


def test_stats_values_and_query(warrior):
    result = warrior.call("calc_stats", stats=["Life", "Spirit", "NoSuchStat"])
    assert result["values"]["Life"] > 0
    assert "Spirit" in result["values"]
    assert result["missing"] == ["NoSuchStat"]
    found = warrior.call("calc_stats", query="resist")
    assert any(s["stat"] == "FireResist" for s in found["stats"])


def test_breakdown_life(warrior):
    result = warrior.call("calc_breakdown", stat="Life")
    assert result["sections"]
    assert result["check"]["matches"] is True


def test_sections_list_and_cell(warrior):
    ids = {s["id"] for s in warrior.call("calc_sections")["sections"]}
    assert {"Life", "Spirit", "EnergyShield"} <= ids
    cell = warrior.call("calc_sections", row="Total", section="Life", breakdown=True)
    assert cell["sections"] and cell["check"]["matches"] is True


def test_mod_sources_life(warrior):
    result = warrior.call("calc_mod_sources", modName=["Life"], modType="BASE")
    assert result["sections"] and result["totals"]


def test_parse_mod(warrior):
    result = warrior.call("calc_parse_mod", text="+30 to maximum Spirit\nThis line is not a modifier")
    supported, bogus = result["results"]
    assert supported["supported"] and supported["mods"][0]["name"] == "Spirit"
    assert not bogus["supported"]


def test_what_if_reverts(warrior):
    result = warrior.call("calc_what_if", operations=[{"method": "build_set_character", "args": {"level": 90}}])
    assert result["kept"] is False and result["statChanges"]
    assert warrior.call("build_info")["level"] == 60
