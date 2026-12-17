# Architecture and Sandbox

## In-Process LuaJIT Host

- `pob2-mcp` runs PoB2 Community's Lua source directly inside Python via LuaJIT (`lupa`) on a single dedicated worker thread (`PobEngine`) with a 64 MiB thread stack (`LUA_THREAD_STACK`).
- Python attribute access from inside Lua is blocked (`_deny_attributes`), and `zlib` inflation is bounded (`MAX_INFLATE = 256 MiB`) to prevent unbounded memory growth on malformed build codes.
- `luasyntax.downlevel` handles any Lua syntax differences needed for LuaJIT compatibility.

## Verified Desktop Snapshots

When driving a local desktop PoB2 install (`%APPDATA%\Path of Building Community (PoE2)` or `POB2_DESKTOP_PATH`):

1. `desktop.py` refuses symlinks, reparse points, UNC paths, and relative override paths.
2. It reads `manifest.xml`, validates version format (`X.Y.Z`) and unique safe relative `.lua` paths, and verifies every file's SHA-1 digest (allowing LF/CRLF line-ending normalization).
3. Verified `.lua` files are copied to an isolated temporary snapshot directory alongside a separate writable user directory under `POB2_MCP_HOME/user` so the desktop app and user builds stay untouched.

## Safe Mutation & Undo Model

- Read-only analysis tools (`damage_audit`, `combat_report`, `build_advice`, `what_if`, `optimize_item`, `craft_item`, `validate_item`) leave the active build and undo stack unchanged.
- `generate_build` runs inside a separate PoB instance so it never clobbers the active build.
- `assemble_build` applies approved scoped edits atomically; a failed batch preserves the previous build state and undo history, and `undo` reverts a completed batch in one step.

## Burst vs. Sustained DPS & Reservations

- `FullDPS` reflects groups flagged for Full DPS, while `CombinedDPS` represents main-skill average damage.
- Automatic `sustainedDPS` accounts for passive resource recovery and single-use skill costs; triggered skills (such as Cast on Critical), minion revival, and unknown uptime windows contribute zero unverified automatic sustained DPS and surface `sustainKnown=false` warnings.
- `reservationSearch` evaluates Spirit costs and native buff evidence after gear and support selection (`modeledUptime=1` assumes persistent uptime and flags exclusions such as Mana Tempest).
