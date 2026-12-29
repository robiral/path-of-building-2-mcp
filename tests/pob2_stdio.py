import sys
from functools import partial

from check_planner_wheel import call
from mcp import StdioServerParameters

from pob2_mcp import paths


def server_parameters(tmp_path):
    return StdioServerParameters(
        command=sys.executable, args=["-m", "pob2_mcp", "serve"], cwd=tmp_path,
        env=dict(PYTHONPATH=str(paths.PACKAGE_DIR.parent), POB_PATH=str(paths.find_pob_root()),
                 POB2_MCP_HOME=str(tmp_path / "home"), POB_BUILDS_DIR=str(tmp_path / "builds"),
                 APPDATA=str(tmp_path / "appdata")),
    )


def bind_call(session):
    return partial(call, session)
