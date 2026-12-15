"""Offline acceptance checks for PoE2DB enrichment."""

import asyncio
import io
import json
import urllib.error
from datetime import datetime, timedelta

import pytest

from pob2_mcp import net, poe2db


@pytest.fixture(autouse=True)
def isolated(monkeypatch):
    monkeypatch.setattr(poe2db, "_cache", {})
    monkeypatch.setattr(poe2db, "_retry_at", 0.0)


def _pool(**changes):
    mod = dict(id="Strength1", kind="suffix", group="Strength", level=1, affix="of the Brute",
               lines=["+(5-8) to Strength"], weight=1)
    return dict(dict(baseType="Ring", baseTags=["ring", "default"], baseId="iron", itemLevel=60, mods=[mod]),
                **changes)


def _row(**changes):
    row = dict(Name="of the Brute", Level="1", ModGenerationTypeID="2", ModFamilyList=["Strength"],
               DropChance="1000", str="+(5<span>\u2014</span>8) to Strength", spawn_no=["ring", "default"])
    return dict(row, **changes)


def _page(*rows, href="Rings", tag=None):
    data = dict(baseitem=dict(href=href), opt=dict(tags=tag), normal=rows)
    return ("<script>new ModsView(" + json.dumps(data) + ");</script>").encode()


def _run(pool):
    return asyncio.run(poe2db.enrich(pool))


def test_cache(monkeypatch):
    calls = []

    def download(url, hosts, *, timeout, max_bytes):
        assert url == "https://poe2db.tw/us/Rings"
        assert hosts == {"poe2db.tw"} and 0 < timeout <= 10 and 0 < max_bytes <= 4194304
        calls.append(url)
        return _page(_row())

    monkeypatch.setattr(poe2db, "fetch", download)
    pool = _pool()
    result = _run(pool)
    assert result == _run(pool)
    assert len(calls) == 1
    assert result["mods"][0] == dict(pool["mods"][0], poe2dbWeight=1000)
    assert "poe2dbWeight" not in pool["mods"][0]
    coverage = result["coverage"]
    assert coverage["source"] == calls[0] and coverage["complete"]
    assert coverage["matched"] == coverage["total"] == 1
    assert datetime.fromisoformat(coverage["observedAt"]).utcoffset() == timedelta(0)


def test_ambiguous(monkeypatch):
    monkeypatch.setattr(poe2db, "fetch", lambda *a, **kw: _page(_row(), _row(DropChance="300")))
    result = _run(_pool())
    assert "poe2dbWeight" not in result["mods"][0]
    assert result["coverage"]["conflicts"] == 1
    assert result["coverage"]["unknownReasons"] == {"ambiguous modifier": 1}


def test_compatibility(monkeypatch):
    for row in [
        _row(DropChance=1), _row(ModFamilyList=["Other"]), _row(Level="2"), _row(Name="other"),
        _row(ModGenerationTypeID="1"), _row(str="+(5-9) to Strength"), _row(spawn_no=["default"]),
    ]:
        poe2db._cache.clear()
        monkeypatch.setattr(poe2db, "fetch", lambda *a, **kw: _page(row))
        result = _run(_pool())
        assert "poe2dbWeight" not in result["mods"][0], row
        assert result["mods"][0]["poe2dbReason"] and not result["coverage"]["complete"]


def test_malformed(monkeypatch):
    for body in (b"new ModsView(window.data)", b"new ModsView({", _page({}), _page(_row(), href="Belts")):
        monkeypatch.setattr(poe2db, "fetch", lambda *a, **kw: body)
        result = _run(_pool())
        assert result["coverage"]["matched"] == 0
        assert result["mods"][0]["poe2dbReason"]
        assert not poe2db._cache


def test_defence(monkeypatch):
    def download(url, *args, **kwargs):
        assert url == "https://poe2db.tw/us/Gloves_str_dex"
        return _page(_row(spawn_no=["str_dex_armour"]), href="Gloves", tag="str_dex_armour")

    monkeypatch.setattr(poe2db, "fetch", download)
    assert _run(_pool(baseType="Gloves", baseTags=["str_dex_armour"]))["coverage"]["complete"]
    for kind in ("https://poedb.tw/us/Rings", "Helmet"):
        assert _run(_pool(baseType=kind))["coverage"]["source"] is None


def test_backoff(monkeypatch):
    calls = []

    def refused(request, timeout):
        calls.append(request.full_url)
        raise urllib.error.HTTPError(request.full_url, 429, "slow down", {"Retry-After": "120"}, io.BytesIO())

    class Opener:
        open = staticmethod(refused)

    monkeypatch.setattr(net.urllib.request, "build_opener", lambda handler: Opener())
    before = poe2db.time.monotonic()
    assert "429" in _run(_pool())["mods"][0]["poe2dbReason"]
    assert poe2db._retry_at >= before + 120
    assert "backoff" in _run(_pool(baseType="Belt"))["mods"][0]["poe2dbReason"]
    assert len(calls) == 1


def test_ring_family(monkeypatch):
    row = _row(Name="Agile", ModFamilyList=["IncreasedEvasionRating"], ModGenerationTypeID="1",
               str="+(8-17) to Evasion Rating", DropChance="500")
    monkeypatch.setattr(poe2db, "fetch", lambda *a, **kw: _page(row))
    mod = dict(id="IncreasedEvasionRating1", group="EvasionRating", kind="prefix", affix="Agile",
               lines=["+(8-17) to Evasion Rating"], level=1)
    assert _run(_pool(mods=[mod]))["mods"][0]["poe2dbWeight"] == 500
    assert not _run(_pool(mods=[dict(mod, id="Other1")]))["coverage"]["complete"]
    assert not _run(_pool(mods=[mod], source="essence"))["coverage"]["complete"]
