"""Rotation handoff for contact estimates and ready planning responses."""

import json

import pytest
from test_advice import _call, active_build
from test_rotation_coverage import _check

from pob2_mcp import app


def test_bleed_contact_projection():
    estimate = {"sustainedBleedDPS": 0}
    result = json.loads(app.to_text({"contacts": [estimate], "untrustedConfig": estimate}))
    _check(result["contacts"][0])
    assert result["contacts"][0]["sustainedBleedDPS"] == 0
    assert result["untrustedConfig"] == {"sustainedBleedDPS": 0}


@pytest.mark.engine
@pytest.mark.parametrize("request_args", [
    {"intent": "create", "ascendancy": "Titan", "archetype": "Earthquake"},
    {"intent": "improve", "goal": "boss damage", "scope": "gear"},
])
def test_ready_rotation_handoff(active_build, request_args):
    result = _call("build_advice", **request_args)
    assert result["status"] == "ready"
    reasons = " ".join(_check(result)).lower()
    for term in ("duration", "active group", "timing", "resource", "joint uptime"):
        assert term in reasons
    assert all(call["tool"] != "rotation_report" for call in result["next_calls"])
    assert "pob://guides/damage-comparison" in result["guides"]["combat"]
