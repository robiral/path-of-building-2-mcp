"""Check the installed wheel against the private nine-stage BUILDZIP archive."""

import asyncio
import json
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

STAGES = (
    ("Act 1", 15, 0, (24, 7, 12, 14)),
    ("Act 2", 30, 1, (45, 9, 14, 9)),
    ("Act 3", 45, 1, (69, 9, 16, 9)),
    ("Act 4", 55, 2, (91, 9, 20, 10)),
    ("Act 56", 65, 2, (109, 10, 21, 10)),
    ("Lvl 75", 75, 0, (160, 13, 28, 15)),
    ("Lvl 80", 80, 0, (163, 13, 28, 15)),
    ("85 Update", 85, 0, (176, 11, 24, 14)),
    ("90 Update", 90, 0, (213, 12, 29, 14)),
)


async def call(session, tool, **options):
    """Read the JSON text returned over MCP."""
    result = await session.call_tool(tool, options)
    assert not result.is_error, result.content
    return json.loads(result.content[0].text)


def _account(report, guide, totals, estimates):
    assert guide["ascendancy"] == "Duelist1"
    expected = {
        "passives": set(range(1, len(guide["passives"]) + 1)),
        "actives": set(range(1, len(guide["skills"]) + 1)),
        "supports": {f"{i}.{j}" for i, skill in enumerate(guide["skills"], 1)
                     for j, _ in enumerate(skill.get("support_skills", []), 1)},
        "items": set(range(1, len(guide["inventory_slots"]) + 1)),
    }
    counts = report["counts"]
    assert counts["itemsEstimated"] == estimates
    assert sum(" estimate: replaced " in line for line in report["warnings"]) == estimates
    for key, total in zip(expected, totals, strict=True):
        mapped, lost = report["mappings"][key], report["losses"][key]
        assert counts[key] == len(mapped) > 0
        assert counts[key + "Missing"] == len(lost)
        assert len(mapped) + len(lost) == len(expected[key]) == total
        assert {row["index"] for row in mapped + lost} == expected[key]
        assert all(row["id"] and row["reason"] for row in lost)


async def _inspect(session, report, level):
    info = await call(session, "build_info")
    assert info["level"] == level and info["mainSkill"] == "Perforate"
    assert info["className"] == "Duelist" and info["ascendancy"] == "Master at Arms"
    assert not any("Main skill disabled" in warning for warning in info["warnings"])
    stats = await call(session, "get_stats", stats=["TotalDPS"])
    assert stats["values"]["TotalDPS"] > 0
    loadout = await call(session, "inspect_loadout")
    counts = report["counts"]
    assert len(loadout["items"]) == counts["items"] + counts["itemsEstimated"]
    nodes = {node["id"] for node in loadout["passives"]}
    assert {row["native"]["id"] for row in report["mappings"]["passives"]} <= nodes
    groups = [group for group in loadout["skills"] if not group.get("source")]
    assert len(groups) == counts["actives"]
    assert sum(len(group["gems"]) - 1 for group in groups) == counts["supports"]
    main, = [group for group in groups if group["main"]]
    assert main["enabled"] and main["gems"][0]["enabled"] and main["gems"][0]["name"] == "Perforate"
    return loadout


async def check_reload(session, source, variant, guide, level, estimates, totals):
    """Verify source coverage and the live engine on both sides of a code reload."""
    report = await call(session, "import_planner", source=source, variant=variant,
                        level=level, main_skill="Perforate")
    assert report["variant"] == variant
    _account(report, guide, totals, estimates)
    before = await _inspect(session, report, level)
    await call(session, "new_build", class_name="Warrior")
    loaded = await call(session, "load_build", source=report["code"])
    assert loaded["passivePoints"] == report["info"]["passivePoints"]
    after = await _inspect(session, report, level)
    reloaded_count = len(after["passives"])
    assert reloaded_count == len(before["passives"])
    assert after == before
    return report


async def _check(params, source):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        variants = (await call(session, "import_planner", source=source))["variants"]
        assert len(variants) == len(STAGES)
        with ZipFile(source) as archive:
            for prefix, level, estimates, totals in STAGES:
                variant, = [name for name in variants if Path(name).name.startswith(prefix)]
                guide = json.loads(archive.read(variant))
                report = await check_reload(session, source, variant, guide, level, estimates, totals)
                print(prefix, report["counts"], report["losses"], flush=True)


if __name__ == "__main__":
    import pob2_mcp

    assert Path(pob2_mcp.__file__).resolve().is_relative_to(Path(os.environ["PYTHONPATH"]).resolve())
    with TemporaryDirectory() as work:
        params = StdioServerParameters(command=sys.executable, args=["-m", "pob2_mcp", "serve"],
                                       cwd=work, env=dict(os.environ))
        asyncio.run(_check(params, os.environ["BUILDZIP"]))
