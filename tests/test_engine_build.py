"""Build lifecycle against the real PoB-PoE2 engine."""

from __future__ import annotations

import pytest

from pob2_mcp import codes

pytestmark = pytest.mark.engine


def test_classes_are_poe2(engine):
    names = {c["name"] for c in engine.call("build_list_classes")["classes"]}
    assert {"Warrior", "Sorceress", "Monk"} <= names


def test_new_build_export_roundtrip(engine):
    info = engine.call("build_new", className="Sorceress", level=80)
    assert info["className"] == "Sorceress" and info["level"] == 80
    xml = engine.call("build_export")["xml"]
    loaded = engine.call("build_load_xml", xml=codes.decode(codes.encode(xml)))
    assert loaded["className"] == "Sorceress" and loaded["level"] == 80


def test_undo_reverts_level(engine):
    engine.call("build_new", className="Warrior", level=10)
    engine.call("build_set_character", level=50)
    assert engine.call("build_undo")["info"]["level"] == 10
