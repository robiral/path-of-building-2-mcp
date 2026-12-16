"""Check native boss damage after replacing a greedy support."""

import pytest

from pob2_mcp.engine import PobError
from pob2_mcp.toolset_generate import _schedule


@pytest.mark.engine
def test_exchange(engine):
    args = _schedule(12, None, None)[0]
    result = engine.call("generate_stage", **args, ascendancy="Titan", skill="Earthquake", deferOptimization=True)
    assert not result["failures"]
    trials = result["trials"]
    assert trials[0]["supports"] == ["Fire Attunement", "Rapid Attacks I"]
    assert trials[-1]["supports"] == []
    supports = result["gems"]["groups"][0]["supports"]
    assert set(supports) - set(trials[0]["supports"]) == {"Concentrated Area"}
    search = result["supportSearch"]
    assert search["considered"] > 0 and 0 < search["tested"] <= 16
    assert search["baselineDPS"] == max(row["sustainedDPS"] for row in trials if row["feasible"])
    assert search["selectedDPS"] > search["baselineDPS"]
    assert search["selectedDPS"] == result["combat"]["sustainedDPS"]
    engine.call("build_load_xml", **engine.call("build_export"))
    restored = engine.call("generate_measure", **args)
    assert not restored["failures"]
    assert restored["combat"]["sustainedDPS"] == pytest.approx(search["selectedDPS"])
    for illegal in [["Concentrated Area"] * 2, ["Rapid Attacks II"], ["Rapid Casting I"]]:
        with pytest.raises(PobError, match="Incompatible, duplicate or gated"):
            engine.call("gems_apply", skill="Earthquake", supports=illegal, auto=True)
