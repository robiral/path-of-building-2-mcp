"""Non-main socket groups report unmapped skill stats and readiness surfaces them as unmodelled_mechanic."""

from pathlib import Path
from xml.etree import ElementTree as ET

import pytest
from test_build_readiness import _SPARK, _blockers, _build, _snapshot

pytestmark = pytest.mark.engine

_HERALD = "HeraldOfBloodPlayer"
_EXPECTED_STAT = "herald_of_blood_bleeding_effect_granted_+%"
_KNOWLEDGE = Path(__file__).resolve().parents[1] / "src" / "pob2_mcp" / "knowledge"
_RULE = (
    "A mechanic the build has and PoB does not calculate may be entered as its own titled custom modifier block "
    "with the value from game data and its source, the figure is then reported with and without that block, "
    "and a custom modifier still never stands in for a mechanic the build lacks."
)


def _herald_gaps(audit):
    return [
        gap for gap in audit["engineGaps"]
        if gap["code"] == "unmapped_skill_stat" and gap["detail"].get("skillId") == _HERALD
    ]


def test_herald_of_blood_reported_when_enabled_beside_other_main(engine):
    _build(engine, [[(_SPARK, 1)], [(_HERALD, 1)]], main=1)
    before = _snapshot(engine)
    audit = engine.call("damage_audit")
    assert _snapshot(engine) == before

    (gap,) = _herald_gaps(audit)
    assert _EXPECTED_STAT in gap["detail"]["stats"]

    root = ET.fromstring(engine.call("build_export")["xml"])
    groups = root.findall("Skills/SkillSet/Skill")
    groups[1].set("enabled", "false")
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    disabled_audit = engine.call("damage_audit")
    assert not _herald_gaps(disabled_audit)


def test_readiness_unmodelled_mechanic_and_guides(engine):
    _build(engine, [[(_SPARK, 1)], [(_HERALD, 1)]], main=1)
    before = _snapshot(engine)
    report = engine.call("build_readiness")
    assert _snapshot(engine) == before

    matches = [
        row for row in _blockers(report, "unmodelled_mechanic")
        if row["detail"].get("skillId") == _HERALD
    ]
    (blocker,) = matches
    blocker_id = report["blockerIds"][report["blockers"].index(blocker)]
    assert (blocker["severity"], blocker["nextTool"]) == ("medium", "damage_audit")
    assert blocker_id == f"unmodelled_mechanic:unmapped_skill_stat:{_HERALD}"
    assert _EXPECTED_STAT in blocker["detail"]["stats"]

    ack = engine.call("build_readiness", acknowledge={blocker_id: "Not calculated by PoB 0.26."})
    assert blocker_id not in ack["blockerIds"]
    assert any(row["id"] == blocker_id for row in ack["acknowledged"])

    for name in ("construction.md", "damage-comparison.md"):
        text = " ".join((_KNOWLEDGE / name).read_text(encoding="utf8").split())
        assert _RULE in text, name
    comparison = (_KNOWLEDGE / "damage-comparison.md").read_text(encoding="utf8")
    assert comparison.count("```json") == 2
