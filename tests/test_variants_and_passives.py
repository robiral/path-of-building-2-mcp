"""Engine tests for variant passives, Entwined Realities, Batch 8 keywords, Talisman crafts, and assembly schemas."""

from __future__ import annotations

import asyncio
import json

import pytest
from conftest import lua_exec
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import ValidationError

from pob2_mcp import app, toolset_assembly, toolset_catalog
from pob2_mcp.engine import PobError
from pob2_mcp.server import server

pytestmark = pytest.mark.engine


def _call_mcp(tool: str, **args):
    result = asyncio.run(server.call_tool(tool, args))
    assert not result.is_error, result.content
    return json.loads(result.content[0].text)


def test_variant_passives_metadata_apply_and_rollback(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    engine.call("build_new", className="Mercenary", ascendancy="Gemling Legionnaire", level=70)

    cat_nodes = {n["id"]: n for n in json.loads(asyncio.run(toolset_catalog.ascendancy_nodes(ascendancy="Gemling Legionnaire")))["nodes"]}
    cat_ig = cat_nodes[60287]
    assert cat_ig["isMultipleChoiceVariant"] is True
    assert {(o["effectId"], o["name"]) for o in cat_ig["options"]} == {
        (32952, "Bolstering Implants"),
        (63259, "Motoric Implants"),
        (37397, "Neurological Implants"),
    }
    assert all(o["stats"] for o in cat_ig["options"])

    search_ig = {n["id"]: n for n in engine.call("passives_search", query="Implanted Gems", ascendancy=True)["nodes"]}[60287]
    assert search_ig["isMultipleChoiceVariant"] is True
    assert len(search_ig["options"]) == 3

    before = engine.call("build_export")
    for bad in (
        dict(variants={"60287": 63259}, stage=6),
        dict(nodes=[60287], variants={"60287": "Bogus Implants"}, stage=6),
        dict(nodes=[60287], variants={"60287": 999999}, stage=6),
        dict(nodes=[60287], variants={"abc": 63259}, stage=6),
        dict(nodes=[60287], variants={"60287.5": 63259}, stage=6),
    ):
        with pytest.raises(PobError):
            engine.call("passives_apply", **bad)
        assert engine.call("build_export") == before

    applied = engine.call("passives_apply", nodes=[60287], variants={"60287": 63259}, stage=6)
    node_map = {n["id"]: n for n in applied["nodes"]}
    assert node_map[60287]["name"] == "Motoric Implants"
    assert node_map[60287]["variantEffectId"] == 63259
    assert node_map[60287]["isMultipleChoiceVariant"] is True
    assert any("Dexterity requirement" in s for s in node_map[60287]["stats"])

    exported = engine.call("build_export")
    assert 'VariantOverride effectId="63259" nodeId="60287"' in exported["xml"]
    engine.call("build_load_xml", xml=exported["xml"])
    loadout_nodes = {n["id"]: n for n in json.loads(asyncio.run(toolset_catalog.inspect_loadout()))["passives"]}
    assert loadout_nodes[60287]["name"] == "Motoric Implants"
    assert loadout_nodes[60287]["variantEffectId"] == 63259

    switched = engine.call("passives_apply", variants={"60287": "neurological implants"}, stage=6)
    n60287 = {n["id"]: n for n in switched["nodes"]}[60287]
    assert n60287["name"] == "Neurological Implants" and n60287["variantEffectId"] == 37397
    assert any("Intelligence requirement" in s for s in n60287["stats"])
    bolst = {n["id"]: n for n in engine.call("passives_apply", variants={"60287": "BOLSTERING IMPLANTS"}, stage=6)["nodes"]}[60287]
    assert bolst["name"] == "Bolstering Implants" and bolst["variantEffectId"] == 32952

    snap = engine.call("build_export")
    with pytest.raises(PobError):
        engine.call("passives_apply", variants={"60287": "motoric implants", "11641": 32952}, stage=6)
    assert engine.call("build_export") == snap


def test_toolset_assembly_strict_str_config_and_variants(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    assert toolset_assembly.Combat(config={"conditionUnravelling": "Cold"}).config["conditionUnravelling"] == "Cold"
    with pytest.raises(ValidationError):
        toolset_assembly.Combat(config={"conditionUnravelling": ["Cold"]})
    with pytest.raises(ValidationError):
        toolset_assembly.Passives(variants={"not_an_int": 63259})

    _call_mcp("new_build", class_name="Mercenary", ascendancy="Gemling Legionnaire", level=70, name="VariantWrap")
    res = _call_mcp(
        "assemble_build",
        equipment={"items": [{"slot": "Weapon 1", "raw": "Rarity: NORMAL\nCrude Bow"}]},
        gems={"skill": "Lightning Arrow", "supports": []},
        passives={"nodes": [60287], "variants": {60287: "motoric implants"}, "stage": 6},
        combat={"enemy": "boss", "config": {"conditionUnravelling": "Cold"}},
    )
    nodes = {n["id"]: n for n in res["passives"]["nodes"]}
    assert nodes[60287]["name"] == "Motoric Implants" and nodes[60287]["variantEffectId"] == 63259
    assert res["combat"]["config"]["conditionUnravelling"] == "Cold"
    with pytest.raises(ToolError):
        _call_mcp("assemble_build", combat={"enemy": "boss", "config": {"conditionUnravelling": "Chaos"}})


def test_oracle_entwined_realities_routing_and_auto(engine):
    engine.call("build_new", className="Druid", ascendancy="Oracle", level=70)
    base = engine.call("passives_apply", nodes=[32905, 46742], stage=6, level=70)
    used_before = base["used"]
    path_dist = int(lua_exec(engine, "return POBMCP.util.build().spec.nodes[19644].pathDist"))
    assert path_dist > 8
    found = {n["id"]: n for n in engine.call("passives_search", query="Left Hand of Darkness", allocated=False)["nodes"]}
    assert 19644 in found and found[19644]["cost"] == 1 and found[19644]["path"] == [19644]
    assert engine.call("passives_search", query="Replenishing Horde", allocated=False)["nodes"] == []

    engine.call("equipment_apply", auto=True, skill="Skeletal Sniper", stage=6, level=70)
    engine.call("gems_apply", skill="Skeletal Sniper", supports=[])
    before_ids = {n["id"] for n in base["nodes"]}
    auto_res = engine.call("passives_apply", auto=True, skill="Skeletal Sniper", points=used_before + 1, ascendancyPoints=4, stage=6, level=70)
    assert auto_res["used"] == used_before + 1
    assert {n["id"] for n in auto_res["nodes"]} - before_ids == {19644}


def test_batch8_passive_relevance_keywords(engine):
    engine.call("build_new", className="Druid", level=70)
    scores = json.loads(lua_exec(engine, """
        local json = require("dkjson")
        local build, pr = POBMCP.util.build(), POBMCP.passiveRelevance
        local function score(skill, line)
            return pr.score({ type = "Normal", dn = "Test", sd = { line } }, pr.profile(build, { skill = skill }), nil)
        end
        return json.encode({
            bow = score("Lightning Arrow", "15% increased Bow Damage"),
            bows = score("Lightning Arrow", "15% increased Damage with Bows"),
            quiver = score("Lightning Arrow", "20% increased Bonuses gained from Equipped Quiver"),
            talisman = score("Furious Slam", "15% increased Talisman Damage"),
            talismans = score("Furious Slam", "15% increased Damage with Talismans"),
            shapeshift = score("Furious Slam", "15% increased Damage while Shapeshifted"),
            bear = score("Furious Slam", "15% increased Bear Form Damage"),
            wolf = score("Lunar Assault", "15% increased Wolf Form Damage"),
            wyvern = score("Rolling Magma", "15% increased Wyvern Form Damage"),
            plant = score("Entangle", "15% increased Plant Damage"),
            mark = score("Bloodhound's Mark", "15% increased Mark Effect"),
            flask = score("Fulminating Concoction", "15% increased Flask Charges gained"),
            hazard = score("Spearfield", "15% increased Hazard Damage"),
            xbow_not_bow = score("High Velocity Rounds", "15% increased Damage with Bows"),
            bow_not_xbow = score("Lightning Arrow", "15% increased Crossbow Damage"),
            non_talisman = score("Forge of the Molten One", "15% increased Talisman Damage"),
        })
    """))
    for key in ("bow", "bows", "quiver", "talisman", "talismans", "shapeshift", "bear", "wolf", "wyvern", "plant", "mark", "flask", "hazard"):
        assert scores[key] > 0, (key, scores[key])
    assert scores["xbow_not_bow"] == 0 and scores["bow_not_xbow"] == 0 and scores["non_talisman"] == 0


def test_talisman_basic_skill_implicit_crafting(engine):
    engine.call("build_new", className="Druid", level=80)
    tali = engine.call(
        "craft_item", base="Changeling Talisman", item_level=80, rarity="rare",
        affixes=[{"id": "LocalIncreasedPhysicalDamagePercent3", "roll": 0.5}],
    )
    for line in ("Grants Skill: Level 20 Maul", "Grants Skill: Level 10 Shred", "Grants Skill: Level 1 Rend"):
        raw = tali["raw"].replace("Implicits: 0", f"Implicits: 1\n{line}", 1)
        res = engine.call("validate_item", raw=raw)
        assert res["status"] == "valid" and res["valid"] is True and line in res["implicits"], (line, res)

    cinder = engine.call(
        "craft_item", base="Cinderbark Talisman", item_level=80, rarity="rare",
        affixes=[{"id": "LocalIncreasedPhysicalDamagePercent3", "roll": 0.5}],
    )
    cinder_ok = cinder["raw"].replace("Implicits: 1\n", "Implicits: 2\nGrants Skill: Level 20 Maul\n", 1)
    assert engine.call("validate_item", raw=cinder_ok)["status"] == "valid"
    cinder_aug = cinder_ok.replace("Quality: 0\n", "Quality: 20\nSockets: S S\nRune: Greater Iron Rune\nRune: Greater Iron Rune\n", 1)
    assert engine.call("validate_item", raw=cinder_aug)["status"] == "valid"

    ring = engine.call("craft_item", base="Iron Ring", item_level=80, rarity="rare", affixes=[{"id": "IncreasedLife8", "roll": 0.5}])
    sword = engine.call("craft_item", base="Bastard Sword", item_level=80, rarity="rare", affixes=[{"id": "LocalIncreasedPhysicalDamagePercent3", "roll": 0.5}])
    for bad in (
        tali["raw"].replace("Implicits: 0", "Implicits: 1\nGrants Skill: Level 0 Maul", 1),
        tali["raw"].replace("Implicits: 0", "Implicits: 1\nGrants Skill: Level 21 Maul", 1),
        tali["raw"].replace("Implicits: 0", "Implicits: 1\nGrants Skill: Level 01 Maul", 1),
        tali["raw"].replace("Implicits: 0", "Implicits: 1\nGrants Skill: Level 20 Spark", 1),
        tali["raw"].replace("Implicits: 0", "Implicits: 2\nGrants Skill: Level 20 Maul\nGrants Skill: Level 20 Shred", 1),
        tali["raw"].replace("Implicits: 0", "Implicits: 2\nGrants Skill: Level 20 Maul\nGrants Skill: Level 20 Maul", 1),
        tali["raw"].replace("Implicits: 0", "Implicits: 1\nGrants Skill: Level 20 Maul and bananas", 1),
        tali["raw"] + "\nGrants Skill: Level 20 Maul",
        cinder["raw"].replace("65% increased Flammability Magnitude", "Grants Skill: Level 20 Maul", 1),
        ring["raw"].replace("Implicits: 1\n", "Implicits: 2\nGrants Skill: Level 20 Maul\n", 1),
        sword["raw"].replace("Quality: 0\n", "Quality: 20\n", 1).replace("Implicits: 0", "Implicits: 1\nGrants Skill: Level 20 Maul", 1),
    ):
        res = engine.call("validate_item", raw=bad)
        assert res["status"] == "invalid" and res["valid"] is False, (bad, res)
