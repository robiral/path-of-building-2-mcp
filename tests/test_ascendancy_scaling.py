"""Compare automatic ascendancy choices against legal paths in native PoB."""

import pytest

pytestmark = pytest.mark.engine


def test_paced_path(engine):
    call = engine.call
    call("build_new", className="Invoker", level=38)
    call("combat_apply", enemy="boss")
    call("gems_apply", skill="Spark", stage=3, supports=["Rapid Casting I", "Controlled Destruction"])
    initial = call("build_export")["xml"]
    budget = dict(points=0, ascendancyPoints=2, stage=3, skill="Spark")

    def measure(**options):
        call("build_load_xml", xml=initial)
        tree = call("passives_apply", **budget, **options)
        assert tree["used"] == 0 and tree["ascendancyUsed"] == 2
        report = call("combat_report", enemy="boss")
        assert report["sustainKnown"] and 0 < report["sustainedDPS"] < report["burstDPS"]
        return report["sustainedDPS"]

    defensive = measure(nodes=[8143])
    blizzard = measure(nodes=[23587])
    assert blizzard > defensive
    assert measure(auto=True) == pytest.approx(blizzard)
