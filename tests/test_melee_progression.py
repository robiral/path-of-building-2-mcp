"""Verify sustained melee damage through campaign and early maps in native PoB."""

import pytest

from pob2_mcp.toolset_generate import _schedule


@pytest.mark.engine
def test_melee_progression(engine):
    for args in _schedule(70, None, None):
        stage = engine.call("generate_stage", **args, ascendancy="Titan", skill="Rolling Slam",
                            budgetMode="league_start")
        assert not stage["failures"]
        assert stage["skill"] == "Rolling Slam"
        engine.call("build_load_xml", **engine.call("build_export"))
        restored = engine.call("generate_measure", **args)
        assert not restored["failures"]
        assert restored["combat"]["sustainedDPS"] == pytest.approx(stage["combat"]["sustainedDPS"], abs=0.01)
    assert restored["combat"]["sustainedDPS"] > 1524.51
