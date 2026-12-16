"""Engine selection, snapshot integrity and reporting across desktop updates."""

import asyncio
import hashlib
import json
from xml.etree import ElementTree as ET

import pytest

from pob2_mcp import desktop, paths
from pob2_mcp.app import engines
from pob2_mcp.engine import PobEngine
from pob2_mcp.server import server


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.delenv("POB_PATH", raising=False)
    monkeypatch.delenv("POB2_DESKTOP_PATH", raising=False)
    monkeypatch.setenv("POB2_MCP_HOME", str(tmp_path / "home"))
    monkeypatch.setenv("APPDATA", str(tmp_path))
    directory = tmp_path / "Path of Building Community (PoE2)"
    root = ET.fromstring('<PoBVersion><Version number="0.25.0" branch="master" platform="win32"/></PoBVersion>')
    for part, names in {
        "program": ["Launch.lua", "LaunchServer.lua", "GameVersions.lua", "Modules/Main.lua", "Modules/Calcs.lua",
                    "Classes/ConfigTab.lua", "Data/Gems.lua", "UpdateCheck.lua"],
        "tree": ["TreeData/0_5/tree.lua"],
        "runtime": ["lua/xml.lua", "lua/dkjson.lua", "lua/sha1/init.lua", "client.exe"],
    }.items():
        for name in names:
            file = directory / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(name.encode())
            ET.SubElement(root, "File", part=part, name=name, sha1=hashlib.sha1(file.read_bytes()).hexdigest())
    ET.ElementTree(root).write(directory / "manifest.xml")
    (directory / "installed.cfg").touch()
    (directory / "Data/extra.lua").touch()
    return directory


def test_auto_snapshot_and_override(client, tmp_path, monkeypatch):
    checkout = paths.home_dir() / "PathOfBuilding"
    (checkout / "src").mkdir(parents=True)
    (checkout / "src/Launch.lua").touch()
    (checkout / "runtime/lua").mkdir(parents=True)
    (checkout / "manifest.xml").write_text('<PoBVersion><Version number="0.26.0"/></PoBVersion>')
    monkeypatch.setattr(paths, "PACKAGE_DIR", tmp_path / "wheel/pob2_mcp")
    selected = desktop.select()
    assert selected.source == "desktop" and selected.version == "0.25.0"
    assert not selected.root.is_relative_to(paths.home_dir())
    assert not selected.root.is_relative_to(client)
    assert (selected.root / "runtime/lua/sha1/init.lua").read_bytes() == b"lua/sha1/init.lua"
    assert (selected.root / "src/_SimpleGraphic.def.lua").read_bytes() == (paths.LUA_DIR / "simple_graphic.lua").read_bytes()
    assert ET.parse(selected.root / "manifest.xml").find("Version").attrib == {"number": "0.25.0"}
    assert not {"extra.lua", "installed.cfg", "client.exe", "UpdateCheck.lua"} & {p.name for p in selected.root.rglob("*")}
    monkeypatch.setenv("POB2_DESKTOP_PATH", str(client))
    monkeypatch.delenv("APPDATA")
    assert desktop.select() == selected
    with pytest.raises(desktop.DesktopError):
        desktop.select(client)
    monkeypatch.setenv("POB_PATH", str(checkout))
    assert desktop.select().report()["status"] == "mismatch"
    assert desktop.select().version == "0.26.0"
    monkeypatch.delenv("POB_PATH")
    monkeypatch.delenv("POB2_DESKTOP_PATH")
    fallback = desktop.select()
    assert fallback.root == checkout and fallback.source == "fallback"
    assert "absent" in fallback.report()["guidance"]


def test_reject_corruption_and_escape(client):
    file = client / "Data/Gems.lua"
    original = file.read_bytes()
    file.write_bytes(b"changed")
    with pytest.raises(desktop.DesktopError, match="checksum"):
        desktop.select()
    file.write_bytes(original)
    selected = desktop.select()
    injected = selected.root / "src/extra.lua"
    injected.touch()
    with pytest.raises(desktop.DesktopError, match="Modified"):
        desktop.select()
    injected.unlink()
    (selected.root / "src/Launch.lua").write_bytes(b"changed")
    with pytest.raises(desktop.DesktopError, match="Modified"):
        desktop.select()
    manifest = client / "manifest.xml"
    manifest.write_text(manifest.read_text().replace("Data/Gems.lua", "Data/../Gems.lua"))
    with pytest.raises(desktop.DesktopError, match="Unsafe"):
        desktop.select()
    file.unlink()
    manifest.write_text(manifest.read_text().replace("Data/../Gems.lua", "Data/Gems.lua"))
    with pytest.raises(desktop.DesktopError, match="Cannot verify"):
        desktop.select()


def test_running_version_survives_update(client, monkeypatch):
    monkeypatch.setattr(PobEngine, "_boot", lambda self: None)
    engine = PobEngine()
    monkeypatch.setattr(engines, "_engine", engine)
    try:
        manifest = client / "manifest.xml"
        manifest.write_text(manifest.read_text().replace("0.25.0", "0.26.0"))
        monkeypatch.chdir(engine.pob_root / "src")
        result = asyncio.run(server.call_tool("pob_versions", {}))
        report = json.loads(result.content[0].text)
        assert report["engineVersion"] == "0.25.0" and report["clientVersion"] == "0.26.0"
        assert report["status"] == "mismatch" and report["restartRequired"]
        assert "Restart" in report["guidance"] and str(client.parent) not in str(report)
        updated = desktop.select()
        assert updated.root != engine.pob_root and updated.report()["status"] == "match"
    finally:
        engine.shutdown()
