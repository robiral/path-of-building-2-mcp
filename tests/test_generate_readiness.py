"""generate_build attaches readiness for the final scheduled stage matching build_readiness on reload."""

import asyncio
import json

import pytest

from pob2_mcp import codes, toolset_generate

pytestmark = pytest.mark.engine


def test_final_stage_carries_matching_readiness(engine):
    raw = asyncio.run(
        toolset_generate.generate_build(ascendancy="Stormweaver", skill="Spark", target_level=18)
    )
    result = json.loads(raw)
    stages = result["stages"]
    assert len(stages) == 2
    assert "readiness" not in stages[0]
    final = stages[-1]
    assert final["verified"] is True
    readiness = final["readiness"]
    assert isinstance(readiness["complete"], bool)

    engine.call("build_load_xml", xml=codes.decode(final["code"]))
    fresh = engine.call("build_readiness")
    assert readiness["complete"] is fresh["complete"]
    assert [row["id"] for row in readiness["blockers"]] == fresh["blockerIds"]
    assert [row["code"] for row in readiness["blockers"]] == [row["code"] for row in fresh["blockers"]]
    for row in readiness["blockers"]:
        assert set(row) == {"id", "code", "severity", "subject"}
