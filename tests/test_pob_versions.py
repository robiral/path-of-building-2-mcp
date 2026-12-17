"""Local PoB manifest comparisons through the registered MCP tool."""

import asyncio
import json

import pytest

from pob2_mcp import paths
from pob2_mcp.server import server


def _manifest(directory, number):
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "manifest.xml").write_text(f'<PoBVersion><Version number="{number}"/></PoBVersion>', encoding="utf-8")


@pytest.mark.parametrize(
    "engine, client, status",
    [
        ("0.27.0", "0.27.0", "match"),
        ("0.26.0", "0.25.0", "mismatch"),
        ("0.27.0", None, "unknown"),
        (None, "0.25.0", "unknown"),
        (None, None, "unknown"),
    ],
)
def test_pob_versions(tmp_path, monkeypatch, engine, client, status):
    source = tmp_path / "checkout"
    monkeypatch.setattr(paths, "find_pob_root", lambda: source if engine else None)
    monkeypatch.setenv("APPDATA", str(tmp_path))
    if engine:
        _manifest(source if status == "mismatch" else source / "src", engine)
    if client:
        _manifest(tmp_path / "Path of Building Community (PoE2)", client)
    result = asyncio.run(server.call_tool("pob_versions", {}))
    data = json.loads(result.content[0].text)
    assert data["status"] == status
    assert data["engineVersion"] == engine and data["clientVersion"] == client
    assert data["testedPobRef"] == paths.POB_TESTED_REF
    assert data["guidance"] and tmp_path.name not in str(data)
    if status == "mismatch":
        assert "same PoB2 version" in data["guidance"]


def test_invalid_manifests(tmp_path, monkeypatch):
    monkeypatch.setattr(paths, "find_pob_root", lambda: tmp_path)
    monkeypatch.setenv("APPDATA", str(tmp_path))
    (tmp_path / "manifest.xml").write_text("<PoBVersion>", encoding="utf-8")
    _manifest(tmp_path / "Path of Building Community (PoE2)", tmp_path.name)
    result = asyncio.run(server.call_tool("pob_versions", {}))
    data = json.loads(result.content[0].text)
    assert data["status"] == "unknown"
    assert data["engineVersion"] is None and data["clientVersion"] is None
    assert tmp_path.name not in str(data)
