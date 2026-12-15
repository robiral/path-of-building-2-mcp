"""Exercise linked sets through PoB's native save, reload and undo paths."""

import asyncio
import json
from xml.etree import ElementTree as ET

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from pob2_mcp import app
from pob2_mcp.toolset_loadouts import create_loadout, list_loadouts, select_loadout

pytestmark = pytest.mark.engine


def _call(tool, **args):
    return json.loads(asyncio.run(tool(**args)))


def _reload(engine, root):
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))


def test_loadouts(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", className="Ranger", ascendancy="Deadeye", level=15)
    root = ET.fromstring(engine.call("build_export")["xml"])
    ring = ET.SubElement(root.find("Items"), "Item", id="1")
    ring.text = "Rarity: RARE\nStorm Band\nIron Ring\n--------\n+30 to maximum Life"
    root.find("Items/ItemSet/Slot[@name='Ring 1']").set("itemId", "1")
    group = ET.SubElement(root.find("Skills/SkillSet"), "Skill", enabled="true")
    ET.SubElement(group, "Gem", skillId="LightningArrowPlayer", level="2", quality="0", enabled="true")
    _reload(engine, root)
    original = engine.call("catalog_loadout")
    assert _call(list_loadouts)["active"] == "Default"
    assert _call(create_loadout, name="Act 1", resistance_penalty=0)["active"] == "Act 1"
    assert engine.call("catalog_loadout") == original
    assert _call(create_loadout, name="Act 2", resistance_penalty=-10)["active"] == "Act 2"
    assert engine.call("catalog_loadout") == original
    engine.call("build_set_character", ascendancy="Pathfinder", level=20)
    root = ET.fromstring(engine.call("build_export")["xml"])
    root.find("Items/ItemSet[@title='Act 2']/Slot[@name='Ring 1']").set("itemId", "0")
    root.find("Skills/SkillSet[@title='Act 2']/Skill/Gem").set("level", "4")
    _reload(engine, root)
    saved = engine.call("build_export")
    state = _call(list_loadouts)
    assert state["active"] == "Act 2" and state["sharedLevel"] == 20
    stages = {entry["name"]: entry for entry in state["loadouts"]}
    assert set(stages) == {"Default", "Act 1", "Act 2"}
    for key in ("specId", "itemSetId", "skillSetId", "configSetId"):
        assert len({stage[key] for stage in stages.values()}) == 3
    assert stages["Act 1"]["resistancePenalty"] == 0
    assert stages["Act 2"]["resistancePenalty"] == -10
    later = engine.call("catalog_loadout")
    assert later["items"] == [] and later["skills"][0]["gems"][0]["level"] == 4
    assert engine.call("build_info")["ascendancy"] == "Pathfinder"
    before = engine.call("build_info")
    for tool, name in ((create_loadout, "Act 1"), (create_loadout, " "), (select_loadout, "Missing")):
        with pytest.raises(ToolError):
            _call(tool, name=name)
    assert engine.call("build_export") == saved and engine.call("build_info") == before
    assert _call(select_loadout, name="Act 1")["active"] == "Act 1"
    assert engine.call("catalog_loadout") == original
    info = engine.call("build_info")
    assert (info["className"], info["ascendancy"], info["level"]) == ("Ranger", "Deadeye", 20)
    engine.call("build_undo")
    assert _call(list_loadouts)["active"] == "Act 2" and engine.call("catalog_loadout") == later
    _call(select_loadout, name="Default")
    assert engine.call("catalog_loadout") == original
    _call(create_loadout, name="Temporary")
    engine.call("build_undo")
    assert _call(list_loadouts)["active"] == "Default"
    assert len(_call(list_loadouts)["loadouts"]) == 3

    root.find("Items/ItemSet[@title='Act 2']").set("title", "Act 1")
    _reload(engine, root)
    saved = engine.call("build_export")
    for name in ("Act 1", "Act 2"):
        with pytest.raises(ToolError, match="ambiguous"):
            _call(select_loadout, name=name)
    assert engine.call("build_export") == saved
