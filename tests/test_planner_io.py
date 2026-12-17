import json
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import pytest

from pob2_mcp.planner_io import read_planner


def _zip(tmp_path, entries):
    path = tmp_path / "variants.zip"
    with ZipFile(path, "w", ZIP_DEFLATED) as archive:
        for name, data in entries:
            archive.writestr(name, data)
    return str(path)


def test_archive(tmp_path):
    names = ["early/set.build", "late/set.build"]
    first = '{"skills":[]}'
    second = '{"passives":[{"id":"example","weapon_set":2}]}'
    path = _zip(tmp_path, [(names[0], first), ("notes.txt", ""), (names[1], second)])
    assert read_planner(path) == {"variants": names}
    assert read_planner(path, names[1]) == {"variants": names, "build": json.loads(second)}
    assert read_planner(path, names[0])["build"] == json.loads(first)
    for unknown in ("set.build", "notes.txt", "early/SET.build", ""):
        with pytest.raises(ValueError, match="variant"):
            read_planner(path, unknown)
    assert [p.name for p in tmp_path.iterdir()] == ["variants.zip"]


def test_sources(tmp_path):
    build = {
        "skills": [{"id": "active", "support_skills": ["one", {"id": "two", "additional_text": "III"}]}],
        "inventory_slots": [{"inventory_id": "Ring", "level_interval": [1, 100]}],
        "extra": "retained",
    }
    raw = json.dumps(build)
    file = tmp_path / "one.build"
    file.write_bytes(raw.encode("utf-8-sig"))
    for source in (raw, str(file)):
        assert read_planner(source) == {"variants": [], "build": build}
        with pytest.raises(ValueError, match="variant"):
            read_planner(source, "one.build")
    path = _zip(tmp_path, [("one.build", raw)])
    assert read_planner(path) == {"variants": ["one.build"], "build": build}


@pytest.mark.parametrize("invalid", [
    {}, {"skills": {}}, {"skills": [None]}, {"skills": [{"id": " "}]},
    {"skills": [{"id": "a", "support_skills": [{}]}]},
    {"skills": [{"id": "a", "support_skills": [""]}]},
    {"skills": [{"id": "a", "support_skills": "x"}]},
    {"passives": [{"id": "x", "weapon_set": True}]},
    {"passives": [{"id": "x", "weapon_set": 3}]},
    {"inventory_slots": [{"inventory_id": "x", "additional_text": 1}]},
    {"inventory_slots": [{"inventory_id": "x", "level_interval": [9, 1]}]},
])
def test_invalid_nested(invalid):
    with pytest.raises(ValueError):
        read_planner(json.dumps(invalid))


def test_limits(tmp_path):
    raw = '{"skills":[]}'.ljust(1 << 20)
    assert read_planner(raw)["build"] == {"skills": []}
    oversized = raw + " "
    file = tmp_path / "big.build"
    file.write_bytes(oversized.encode())
    for source in (oversized, str(file), _zip(tmp_path, [("big.build", oversized)])):
        with pytest.raises(ValueError, match="1 MiB"):
            read_planner(source)
    entries = [("ok.build", raw)] + [(str(i), "") for i in range(99)]
    assert read_planner(_zip(tmp_path, entries))["variants"] == ["ok.build"]
    with pytest.raises(ValueError, match="100 entries"):
        read_planner(_zip(tmp_path, entries + [("extra", "")]))


def test_ambiguity(tmp_path):
    with pytest.raises(ValueError, match="Duplicate"):
        read_planner('{"skills": [], "skills": []}')
    with pytest.warns(UserWarning, match="Duplicate"):
        path = _zip(tmp_path, [("a.build", "{}")] * 2)
    with pytest.raises(ValueError, match="Duplicate"):
        read_planner(path, "a.build")
    backslash = ZipInfo()
    backslash.filename = r"a\b.build"
    for name in ("../a.build", "/a.build", "C:/a.build", "a//b.build", backslash):
        with pytest.raises(ValueError, match="path"):
            read_planner(_zip(tmp_path, [(name, "{}")]))
