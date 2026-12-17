"""Exercise BuildPlanner imports through registered tools and a real engine."""

import asyncio
import json
from zipfile import ZipFile

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp import app
from pob2_mcp.server import server

pytestmark = pytest.mark.engine

GUIDE = json.dumps({
    "name": "Lvl 75",
    "ascendancy": "Duelist1",
    "skills": [{"id": "Metadata/Items/Gems/SkillGemSpark"}, {"id": "Metadata/Items/Gems/SkillGemPerforate"}],
    "passives": [{"id": "projectiles18"}, {"id": "missing"}],
})


@pytest.fixture
def call(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)

    def invoke(tool, **options):
        result = asyncio.run(server.call_tool(tool, options))
        assert not result.is_error, result.content
        return json.loads(result.content[0].text)

    return invoke


def test_import(engine, call, tmp_path):
    archive = tmp_path / "guides.zip"
    with ZipFile(archive, "w") as bundle:
        bundle.writestr("other.build", "{}")
        bundle.writestr("target.build", GUIDE)
    before = engine.call("build_export")
    assert call("import_planner", source=str(archive)) == {"variants": ["other.build", "target.build"]}
    assert engine.call("build_export") == before
    result = call("import_planner", source=str(archive), variant="target.build", level=60, main_skill="Perforate")
    assert result["variant"] == "target.build"
    assert result["counts"]["actives"] == 2
    assert result["losses"]["passives"][0]["id"] == "missing"
    assert result["mappings"]["passives"] and result["warnings"]
    info = result["info"]
    assert info["mainSkill"] == "Perforate" and info["level"] == 60
    assert info == call("build_info")
    for code in (result["code"], call("export_build")["code"]):
        loaded = call("load_build", source=code)
        assert loaded["mainSkill"] == "Perforate" and loaded["passivePoints"] == info["passivePoints"]


def test_load_planner(call, tmp_path):
    path = tmp_path / "guide.build"
    path.write_text(GUIDE, encoding="utf-8")
    for source in (str(path), GUIDE):
        result = call("load_build", source=source, name="Imported")
        assert result["info"]["name"] == "Imported"
        assert result["info"]["level"] == 75
        assert "inferred" in result["assumptions"][-1]


def test_failure_preservation(engine, call):
    call("new_build", class_name="Warrior", level=24, name="Keep")
    before = engine.call("build_export")
    info = call("build_info")
    for options, reason in [
        ({"main_skill": "Absent"}, "No enabled planner skill"),
        ({"level": 101}, "between 1 and 100"),
    ]:
        with pytest.raises(ToolError, match=reason):
            asyncio.run(server.call_tool("import_planner", {"source": GUIDE, **options}))
        assert engine.call("build_export") == before
        assert call("build_info") == info
