# Contributing to pob2-mcp

Thanks for helping improve `pob2-mcp`. This server runs the real [Path of Building Community (PoE2)](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) Lua calculation engine in-process via LuaJIT (`lupa`), so correctness and sandbox isolation matter on every change.

## Development Setup

```sh
python -m pip install -e ".[dev]"
pob2-mcp doctor
```

If a local PoB2 desktop installation is not present, install the tested PoB2 source checkout (`v0.26.0`) into `vendor/PathOfBuilding-PoE2` or `~/.pob2-mcp/PathOfBuilding`:

```sh
pob2-mcp setup --dest vendor/PathOfBuilding-PoE2
pob2-mcp doctor
pob2-mcp selftest
```

## Running Tests & Hygiene Gates

Run the fast unit test suite (does not require a PoB2 engine checkout or network access):

```sh
python -m pytest -q -m "not engine and not network"
```

Run full engine integration tests (requires PoB2 source or desktop install):

```sh
python -m pytest -q -m "not network"
```

Run repository hygiene and change-verification checks before opening a PR:

```sh
python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json
python -IB tools/rehab/test_verify_changes.py
python -IB tools/rehab/verify_changes.py --base main
```

Optional live network tests against `poe.ninja` / `poe2db.tw` are opt-in:

```sh
POB2_MCP_LIVE_TESTS=1 python -m pytest -q -m network
```

## Pull Request Guidelines

- Keep tests deterministic and offline by default; mock external HTTP calls unless marked `@pytest.mark.network`.
- Preserve read-only vs. reversible-mutation boundaries (`undo` / `snapshot` / `compare_snapshot`) for any new MCP tool.
- Update `README.md` or `wiki/` when adding or changing tools, resources, or environment variables.
- Keep `tools/rehab/anti_slop_lint.py` clean and avoid trailing whitespace (`git diff --check`).
