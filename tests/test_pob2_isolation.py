import os
import runpy
from pathlib import Path

from pob2_mcp import paths


def test_session_ignores_inherited_output_directories(tmp_path, monkeypatch):
    source = tmp_path / "original" / "PathOfBuilding"
    (source / "src").mkdir(parents=True)
    (source / "src/Launch.lua").touch()
    (source / "runtime/lua").mkdir(parents=True)
    monkeypatch.setattr(paths, "PACKAGE_DIR", tmp_path / "wheel/pob2_mcp")
    monkeypatch.delenv("POB_PATH", raising=False)
    builds = tmp_path / "original-builds"
    builds.mkdir()
    monkeypatch.setenv("pob2_mcp_HOME", str(source.parent))
    monkeypatch.setenv("POB2_MCP_HOME", str(source.parent))
    monkeypatch.setenv("POB_BUILDS_DIR", str(builds))
    before = set(tmp_path.rglob("*"))
    with monkeypatch.context() as env:
        env.setattr(os, "environ", os.environ.copy())
        session = runpy.run_path(str(Path(__file__).with_name("conftest.py")))
        assert paths.home_dir() == session["_HOME"].resolve()
        assert paths.builds_dir() == paths.home_dir() / "builds"
        assert paths.find_pob_root() == source
        assert Path(os.environ["POB_PATH"]) == source
        (paths.user_dir() / "probe.txt").write_text("safe")
        (paths.builds_dir() / "probe.txt").write_text("safe")
        assert set(tmp_path.rglob("*")) == before
