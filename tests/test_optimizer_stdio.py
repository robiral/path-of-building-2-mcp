"""Verify generated skill groups through the public MCP transport."""

import asyncio
import json
import sys

import pytest
from conftest import requires_pob
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from test_progression_options import Simulation

from pob2_mcp import paths, toolset_generate


def test_secondary_reload():
    class ChangedGroup(Simulation):
        async def acall(self, method, **args):
            result = await super().acall(method, **args)
            if method == "catalog_loadout":
                gem = dict(name="Arctic Armour", enabled=True, level=2 if self.reloaded else 1)
                result["skills"].append(dict(main=False, enabled=True, gems=[gem]))
            return result

    args = dict(toolset_generate._schedule(12, None, None)[0], ascendancy="Stormweaver", skill="Spark")
    engine = ChangedGroup()
    stage = asyncio.run(engine.acall("generate_stage", **args))
    asyncio.run(toolset_generate._verify(engine, args, stage))
    assert stage["failures"] == ["Skill group changed on reload"]
    assert not stage["verified"] and "code" not in stage


@pytest.mark.engine
@requires_pob
def test_reload(tmp_path):
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "pob2_mcp", "serve"], cwd=tmp_path,
        env=dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
                 POB2_MCP_HOME=str(tmp_path / "home"), POB_BUILDS_DIR=str(tmp_path / "builds"),
                 APPDATA=str(tmp_path / "appdata")),
    )
    asyncio.run(_reload(params))


async def _reload(params):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()

        async def call(tool, **options):
            result = await session.call_tool(tool, options)
            assert not result.is_error, result.content
            return json.loads(result.content[0].text)

        for ascendancy, skill, level in (("Titan", "Earthquake", 12), ("Lich", "Contagion", 12),
                                         ("Stormweaver", "Spark", 70)):
            result = await call("generate_build", ascendancy=ascendancy, skill=skill, target_level=level, trial_limit=1)
            assert result["status"] == "complete", result["failures"]
            assert result["stages"][-1]["level"] == level
            for stage in result["stages"]:
                assert stage["verified"] and stage["skillStatus"] == "requested"
                search = stage["reservationSearch"]
                assert 0 <= stage["supportSearch"]["tested"] <= 16
                assert stage["supportSearch"]["selectedDPS"] == pytest.approx(search["baselineDPS"])
                assert search["selectedDPS"] >= search["baselineDPS"]
                excluded = {row["name"]: row["reason"] for row in search["excluded"]}
                assert excluded["Mana Tempest"] == "Unproven uptime"
                await call("load_build", source=stage["code"])
                groups = (await call("inspect_loadout"))["skills"]
                actual = [[gem["name"] for gem in g["gems"] if gem["enabled"]]
                          for g in groups if g["enabled"] and not g.get("source")]
                assert actual == [[skill, *stage["gems"]["groups"][0]["supports"]],
                                  *[[b["name"], *b["supports"]] for b in search["selected"]]]
                report = await call("combat_report", enemy="boss")
                assert report["sustainedDPS"] == pytest.approx(search["selectedDPS"], abs=0.01)
                assert report["sustainedDPS"] > 0 and report["sustainKnown"]
                for buff in search["selected"]:
                    assert buff["modeledUptime"] == 1
                    assert buff["spiritCost"] <= search["availableSpirit"]
                    assert report["states"][0]["sustain"]["spiritReserved"] == buff["spiritCost"]
        minion = await call("generate_build", ascendancy="Infernalist", skill="Skeletal Sniper",
                            target_level=12, trial_limit=1)
        assert minion["status"] == "blocked" and "Resource sustain unknown" in minion["failures"]
        assert "code" not in minion["stages"][0]
        conditional = await call("generate_build", ascendancy="Stormweaver", skill="Mana Tempest",
                                 target_level=12, trial_limit=1)
        assert conditional["status"] == "partial"
        starter = conditional["stages"][0]
        assert starter["skillStatus"] == "gated" and starter["skill"] == "Spark"
        assert starter["switchCondition"] and "Requested skill unavailable at target level" in conditional["failures"]
