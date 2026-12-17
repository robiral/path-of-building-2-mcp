# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| `0.1.x` | Yes |

## Reporting a Vulnerability

Please report security issues privately through GitHub Security Advisories rather than opening a public issue:

- **Advisory URL:** https://github.com/robiral/path-of-building-2-mcp/security/advisories/new

Include reproduction steps, affected tool or CLI subcommand, and impact (such as sandbox escape, path traversal, manifest verification bypass, or unintended network/file access).

## Security Model & Boundaries

- **Local stdio server:** `pob2-mcp serve` communicates over MCP `stdio` with the local client and does not bind a network listening socket.
- **Desktop isolation:** Desktop installations discovered via `%APPDATA%\Path of Building Community (PoE2)` or `POB2_DESKTOP_PATH` are verified against `manifest.xml` SHA-1 digests and copied into an isolated snapshot before Lua execution, leaving user settings and saved builds untouched. Symlinks, reparse points, UNC/relative `POB2_DESKTOP_PATH`, and ambiguous manifest paths are rejected.
- **LuaJIT sandbox:** Python attribute access from Lua is denied (`lupa` attribute filter), and Lua code runs on a single dedicated worker thread with bounded `zlib` decompression.
- **External lookups:** Market pricing (`economy_leagues`, `lookup_price`) and modifier weight scraping (`poe2db.tw`) are strictly opt-in network calls over HTTPS to pinned hosts (`poe.ninja`, `poe2db.tw`).
