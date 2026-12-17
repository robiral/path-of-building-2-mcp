# pob2-mcp Wiki

Welcome to the **pob2-mcp** wiki — documentation for running the [Path of Building Community for Path of Exile 2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) calculation engine headlessly over the Model Context Protocol (MCP).

`pob2-mcp` executes PoB2's actual Lua engine in-process via LuaJIT ([lupa](https://github.com/scoder/lupa)), sharing its host and dispatch architecture with [path-of-building-mcp](https://github.com/robiral/path-of-building-mcp) (PoE1).

## Pages

- **[Installation and Setup](Installation-and-Setup)** — Python install, desktop PoB2 manifest discovery vs. `pob2-mcp setup`, environment variables, `doctor`, `selftest`, and MCP client configuration.
- **[MCP Tools and Workflows](MCP-Tools-and-Workflows)** — Complete guide to build inspection, calculation auditing, staged `generate_build`, item crafting, `build_advice`, loadouts, and `poe.ninja` economy checks.
- **[Architecture and Sandbox](Architecture-and-Sandbox)** — How desktop snapshot verification, single-thread LuaJIT isolation, reversible `assemble_build` edits, and sustained vs. burst DPS modeling work.
- **[Troubleshooting and Testing](Troubleshooting-and-Testing)** — Version alignment (`pob_versions()`), manifest repair, offline vs. live league resolution, and `pytest` markers.

## Key Links

- [Repository README](https://github.com/robiral/path-of-building-2-mcp/blob/main/README.md)
- [Contributing Guide](https://github.com/robiral/path-of-building-2-mcp/blob/main/CONTRIBUTING.md)
- [Security Policy](https://github.com/robiral/path-of-building-2-mcp/blob/main/SECURITY.md)
- [MIT License](https://github.com/robiral/path-of-building-2-mcp/blob/main/LICENSE)
