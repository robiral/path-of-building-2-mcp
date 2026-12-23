"""Unreserved Spirit is read once per weapon set, because PoB only reports the set of the main skill."""

import json
from xml.etree import ElementTree as ET

import pytest
from conftest import lua_exec
from test_build_readiness import _SPARK, _build, _snapshot

pytestmark = pytest.mark.engine

_ARCHMAGE, _GHOST_DANCE = "ArchmagePlayer", "GhostDancePlayer"
_READ = 'return require("dkjson").encode(POBMCP.readinessStructure.spirit())'
_FLAGS = """
local rows = {}
for index, group in ipairs(POBMCP.util.build().skillsTab.socketGroupList) do
    rows[index] = (group.set1 ~= false and "1" or "") .. (group.set2 ~= false and "2" or "")
end
return table.concat(rows, " ")
"""


def _groups(engine, sets, main):
    """Spark, Archmage and Ghost Dance in one group each, usable only in the weapon sets given for that group."""
    _build(engine, [[(_SPARK, 5)], [(_ARCHMAGE, 1)], [(_GHOST_DANCE, 1)]], main=main)
    root = ET.fromstring(engine.call("build_export")["xml"])
    for group, allowed in zip(root.findall("Skills/SkillSet/Skill"), sets, strict=True):
        for weapon_set in (1, 2, 3):
            group.set(f"set{weapon_set}", str(weapon_set in allowed).lower())
    engine.call("build_load_xml", xml=ET.tostring(root, encoding="unicode"))
    assert lua_exec(engine, _FLAGS).decode() == " ".join("".join(map(str, allowed)) for allowed in sets)


def _shown(engine):
    return engine.call("calc_stats", stats=["SpiritUnreserved"])["values"]["SpiritUnreserved"]


def _spirit(engine):
    before = _snapshot(engine)
    spirit = json.loads(lua_exec(engine, _READ))
    assert _snapshot(engine) == before
    return spirit


def test_overspent_set_hidden_behind_the_main_skill(engine):
    sets = [(2,), (1,), (1,)]
    _groups(engine, sets, main=2)
    overspent = _shown(engine)
    _groups(engine, sets, main=1)
    hidden = _shown(engine)
    assert overspent < 0 < hidden

    spirit = _spirit(engine)
    assert spirit == {"perSet": [{"set": 1, "group": 2, "unreserved": overspent},
                                 {"set": 2, "group": 1, "unreserved": hidden}], "minimum": overspent}
    assert _shown(engine) == hidden


def test_rows_follow_the_weapon_set_flags(engine):
    _groups(engine, [(1,), (1,), (2,)], main=3)
    spirit = _spirit(engine)
    assert [(row["set"], row["group"]) for row in spirit["perSet"]] == [(1, 1), (2, 3)]
    first, second = (row["unreserved"] for row in spirit["perSet"])
    assert first < second == _shown(engine) and spirit["minimum"] == first

    _groups(engine, [(2,), (2,), (2,)], main=1)
    spirit = _spirit(engine)
    assert spirit == {"perSet": [{"set": 2, "group": 1, "unreserved": _shown(engine)}], "minimum": _shown(engine)}

    engine.call("build_new", className="Witch", level=90)
    assert _spirit(engine) == {"perSet": []}
