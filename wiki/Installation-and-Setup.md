# Installation and Setup

## 1. Install `pob2-mcp`

Requires Python `>= 3.10`, `lupa>=2.4`, and `mcp>=2.0,<3`:

```sh
pip install -e ".[dev]"
pob2-mcp doctor
pob2-mcp selftest
```

## 2. How PoB2 Engine Discovery Works

`pob2-mcp` selects a PoB2 engine directory in the following order:

1. **`POB_PATH` override**: If set, uses that trusted source checkout directly (skips desktop auto-discovery). Unset `POB_PATH` and restart the server to return to automatic selection.
2. **Desktop PoB2 install**: Looks in `%APPDATA%\Path of Building Community (PoE2)` on Windows, or in `POB2_DESKTOP_PATH` (must be an absolute local directory, not UNC/relative). `pob2-mcp` verifies `manifest.xml` SHA-1 checksums and copies verified `.lua` files into an isolated temporary snapshot so the desktop app, user settings, and saved builds are never modified.
3. **Repository `vendor/PathOfBuilding-PoE2`**: Checks a local checkout inside the repo tree.
4. **Data directory checkout (`~/.pob2-mcp/PathOfBuilding`)**: Controlled via `POB2_MCP_HOME` (default `~/.pob2-mcp`).

If neither a desktop installation nor a source checkout exists, clone the tested PoB2 tag (`v0.26.0`) automatically:

```sh
pob2-mcp setup
pob2-mcp doctor
pob2-mcp selftest
```

To install into a custom directory (for example, `vendor/PathOfBuilding-PoE2`):

```sh
pob2-mcp setup --dest vendor/PathOfBuilding-PoE2
```

## 3. Environment Variables

| Variable | Default | Purpose |
|---|---|---|
| `POB2_DESKTOP_PATH` | `%APPDATA%\Path of Building Community (PoE2)` | Absolute local directory of an installed desktop PoB2 copy. |
| `POB_PATH` | *(unset)* | Highest-priority override pointing to a trusted PoB2 source checkout. |
| `POB2_MCP_HOME` | `~/.pob2-mcp` | Separate MCP data directory (`user/`, `builds/`, downloaded PoB2 source). Keep separate from the desktop install directory. |
| `POB_BUILDS_DIR` | `~/Documents/Path of Building/Builds` (if present) else `$POB2_MCP_HOME/builds` | Saved build XML directory for `load_build` / `export_build`. |
| `POB2_MCP_LIVE_TESTS` | *(unset)* | Set to `1` to opt into live `@pytest.mark.network` tests. |

## 4. Connect an MCP Client

Add the stdio server entry to your MCP client configuration:

```json
{
  "mcpServers": {
    "path-of-building-2": {
      "command": "pob2-mcp",
      "args": ["serve"]
    }
  }
}
```
