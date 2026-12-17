"""Exercise BuildPlanner through the real MCP stdio entry point."""

import asyncio
import json
import sys
from zipfile import ZipFile

import pytest
from check_planner_wheel import call, check_reload
from conftest import requires_pob
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from pob2_mcp import paths

pytestmark = pytest.mark.engine


@requires_pob
def test_reload(tmp_path):
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "pob2_mcp", "serve"], cwd=tmp_path,
        env=dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
                 POB2_MCP_HOME=str(tmp_path / "home"), POB_BUILDS_DIR=str(tmp_path / "builds"),
                 APPDATA=str(tmp_path / "appdata")),
    )
    guide = {
        "ascendancy": "Duelist1",
        "passives": [{"id": "projectiles18", "weapon_set": 2}, {"id": "unknown"}],
        "skills": [{"id": "Metadata/Items/Gems/SkillGemPerforate",
                    "support_skills": ["Metadata/Items/Gems/SupportGemBrutality"]}],
        "inventory_slots": [{"inventory_id": "Weapon1", "additional_text": "Bastard Sword"}],
    }
    with ZipFile(tmp_path / "guides.zip", "w") as archive:
        archive.writestr("other.build", "{}")
        archive.writestr("stage.build", json.dumps(guide))
    asyncio.run(_reload(params, guide))


async def _reload(params, guide):
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        listing = await call(session, "import_planner", source="guides.zip")
        assert listing == {"variants": ["other.build", "stage.build"]}
        report = await check_reload(session, "guides.zip", "stage.build", guide, 55, 0, (2, 1, 1, 1))
        assert report["losses"]["passives"][0]["id"] == "unknown"
