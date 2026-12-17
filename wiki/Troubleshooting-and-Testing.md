# Troubleshooting and Testing

## Common Setup Issues

### Desktop Version Mismatch
Call `pob_versions()` before importing or comparing builds. If the desktop PoB2 application updated in the background, `restartRequired` will indicate that the server is still running the earlier snapshot. Restart `pob2-mcp` and reimport the build code.

### Manifest Verification Failure
If `pob2-mcp doctor` reports a manifest checksum or path error:
- Repair the desktop PoB2 installation and restart `pob2-mcp`, or
- Run `pob2-mcp setup` to use a clean tagged source checkout (`v0.26.0`), or
- Set `POB_PATH` to a trusted local checkout of `PathOfBuilding-PoE2`.

### League Resolution Offline vs. Online
`check_budget` works offline when supplied with an explicit league and dated local price observations. If an error reports `discover_league`, call `economy_leagues()` and pass its `current` ID explicitly.

## Running the Test Suite

```sh
# Fast unit tests (no PoB2 checkout or network needed)
python -m pytest -q -m "not engine and not network"

# Engine integration tests (requires PoB2 checkout or desktop install)
python -m pytest -q -m "not network"

# Opt-in live network tests (poe.ninja / poe2db.tw)
POB2_MCP_LIVE_TESTS=1 python -m pytest -q -m network
```

## Hygiene Checks

```sh
python tools/rehab/anti_slop_lint.py --repo . --baseline .rehab-baseline.json
python -IB tools/rehab/test_verify_changes.py
python -IB tools/rehab/verify_changes.py --base main
```
