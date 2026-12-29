import os
import runpy
import tempfile
from pathlib import Path

from pob2_mcp import paths


def test_session_paths_share_a_canonical_root(tmp_path, monkeypatch):
    home = tmp_path / "session"
    home.mkdir()
    alias = home / ".." / home.name
    monkeypatch.setattr(os, "environ", os.environ.copy())
    monkeypatch.setattr(tempfile, "mkdtemp", lambda *, prefix: str(alias))
    runpy.run_path(str(Path(__file__).with_name("conftest.py")))
    assert paths.home_dir() == home.resolve()
    assert paths.builds_dir() == paths.home_dir() / "builds"
