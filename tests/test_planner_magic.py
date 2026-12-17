"""Round-trip native magic equipment hints through a BuildPlanner share code."""

import asyncio
import json

import pytest

from pob2_mcp import app, toolset_build


@pytest.mark.engine
def test_magic_equipment(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)

    def hint(x, name, mod="Gains 0.25 Charges per Second"):
        text = f"<rgb(136, 136, 255)>{{<b>{{{name}}}}}\n\n<rgb(136, 136, 255)>{{{mod}}}"
        return {"inventory_id": "Flask1", "slot_x": x, "additional_text": text}

    source = json.dumps({
        "name": "Level 90",
        "ascendancy": "Duelist1",
        "skills": [{"id": "Metadata/Items/Gems/SkillGemPerforate"}],
        "inventory_slots": [
            hint(0, "Fictional Ultimate Life Flask of the Sylvan"),
            hint(2, "Experimenter's Thawing Charm of Nothing"),
            hint(3, "Saturated Ultimate Life Flask of the Sylvan"),
            hint(1, "Uncatalogued Flask"),
            hint(0, "Saturated Ultimate Life Flask of the Sylvan", "78% increased Amount Recovered"),
            hint(1, "Compact Greater Mana Flask of the Foliage", "Gains 0.15 Charges per Second"),
            hint(2, "Experimenter's Thawing Charm", "38% increased Duration"),
            hint(3, "Staunching Charm of the Sylvan"),
        ],
    })
    report = json.loads(asyncio.run(toolset_build.import_planner(source, main_skill="Perforate")))
    asyncio.run(toolset_build.load_build(report["code"]))
    items = {item["slot"]: item for item in engine.call("catalog_loadout")["items"]}
    assert set(items) == {"Flask 1", "Flask 2", "Charm 1", "Charm 2"}
    assert report["counts"]["items"] == 4
    assert [loss["index"] for loss in report["losses"]["items"]] == [1, 2, 3, 4]
    assert items["Flask 1"]["name"] == "Saturated Ultimate Life Flask of the Sylvan"
    assert "78% increased Amount Recovered" in items["Flask 1"]["mods"]
    assert "Gains 0.15 Charges per Second" in items["Flask 2"]["mods"]
    assert "38% increased Duration" in items["Charm 1"]["mods"]
    assert "Gains 0.25 Charges per Second" in items["Charm 2"]["mods"]
