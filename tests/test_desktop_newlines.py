"""Desktop updater newline compatibility and strict snapshot integrity."""

import hashlib
from xml.etree import ElementTree as ET

import pytest
from test_desktop_engine import client as client

from pob2_mcp import desktop


def test_snapshot_uses_only_manifest_matching_bytes(client):
    lf = b"return 1\n"
    crlf = b"return 1\r\n"
    manifest = client / "manifest.xml"
    tree = ET.parse(manifest)
    for name, expected in (("Launch.lua", crlf), ("LaunchServer.lua", lf)):
        (client / name).write_bytes(lf)
        tree.find(f"File[@name='{name}']").set("sha1", hashlib.sha1(expected).hexdigest())
    tree.write(manifest)

    selected = desktop.select()
    cached = selected.root / "src/Launch.lua"
    assert cached.read_bytes() == crlf
    assert (selected.root / "src/LaunchServer.lua").read_bytes() == lf
    source = client / "Launch.lua"
    assert source.read_bytes() == lf
    source.write_bytes(crlf)
    assert desktop.select() == selected
    source.write_bytes(b"return 2\n")
    with pytest.raises(desktop.DesktopError, match="checksum"):
        desktop.select()
    source.write_bytes(lf)
    server = client / "LaunchServer.lua"
    server.write_bytes(crlf)
    with pytest.raises(desktop.DesktopError, match="checksum"):
        desktop.select()
    server.write_bytes(lf)
    cached.write_bytes(lf)
    with pytest.raises(desktop.DesktopError, match="Modified"):
        desktop.select()
