"""Bounded, conditional requests to the public PoE2 economy endpoints."""

import json
import re
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from http.client import HTTPException
from urllib.parse import urlencode

from .net import DEFAULT_MAX_BYTES, NetError

ROOT = "https://poe.ninja/poe2/api/economy/"
AGENT = "pob2-mcp/0.1 (+https://github.com/robiral/path-of-building-2-mcp)"
STASH = frozenset("""
UniqueWeapons UniqueArmours UniqueAccessories UniqueFlasks UniqueCharms UniqueJewels
UniqueSanctumRelics UniqueTablets PrecursorTablets
""".split())
EXCHANGE = frozenset("""
Currency Fragments Abyss UncutGems LineageSupportGems Essences SoulCores Idols Runes
Ritual Expedition Delirium Breach Verisium Forgemarks
""".split())


@dataclass
class Snapshot:
    """A decoded response and its UTC observation time."""

    data: list | dict
    source: str
    observed_at: str
    expires: float
    etag: str | None


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_opener = urllib.request.build_opener(_NoRedirect())
_cache: dict[str, Snapshot] = {}
_lock = threading.Lock()
_retry_at = 0.0


def _download(url, previous):
    headers = {"User-Agent": AGENT, "Accept": "application/json"}
    if previous and previous.etag:
        headers["If-None-Match"] = previous.etag
    request = urllib.request.Request(url, headers=headers)
    try:
        with _opener.open(request, timeout=10) as response:
            body = response.read(DEFAULT_MAX_BYTES + 1)
            if len(body) > DEFAULT_MAX_BYTES:
                raise NetError("Economy response exceeds size limit")
            return json.loads(body), response.headers
    except urllib.error.HTTPError as error:
        error.close()
        if error.code == 304 and previous:
            return previous.data, error.headers
        raise


def _seconds(value, default):
    return int(value) if value and value.isdecimal() and len(value) <= 9 else default


def _fetch(url: str) -> Snapshot:
    global _retry_at
    with _lock:
        previous = _cache.get(url)
        if previous and previous.expires > time.monotonic():
            return previous
        if time.monotonic() < _retry_at:
            raise NetError("Economy service in backoff. Try again later.")
        try:
            data, headers = _download(url, previous)
        except urllib.error.HTTPError as error:
            if error.code == 429 or error.code >= 500:
                _retry_at = time.monotonic() + max(60, _seconds(error.headers.get("Retry-After"), 60))
            raise NetError(f"Economy service HTTP {error.code}") from error
        except (OSError, HTTPException, ValueError, RecursionError) as error:
            _retry_at = time.monotonic() + 60
            raise NetError("Economy service unavailable or invalid JSON") from error
        policy = headers.get("Cache-Control", "")
        age = re.search(r"\bmax-age=(\d+)", policy, re.I)
        ttl = _seconds(age[1] if age else None, 300) - _seconds(headers.get("Age"), 0)
        etag = headers.get("ETag")
        if previous and data is previous.data:
            etag = etag or previous.etag
        result = Snapshot(data, url, datetime.now(timezone.utc).isoformat(), time.monotonic() + ttl, etag)
        if "no-store" in policy.lower():
            _cache.pop(url, None)
        else:
            if "no-cache" in policy.lower():
                result.expires = 0
            if url not in _cache and len(_cache) >= 32:
                _cache.pop(next(iter(_cache)))
            _cache[url] = result
        return result


def leagues() -> dict:
    """Return the first active league ID and all available economy leagues."""
    snapshot = _fetch(ROOT + "leagues")
    rows = snapshot.data
    if not isinstance(rows, list) or not rows or not all(
        isinstance(row, dict) and isinstance(row.get("id"), str) and row["id"].strip() for row in rows
    ):
        raise NetError("No valid PoE2 league data")
    return dict(current=rows[0]["id"], leagues=rows, source=snapshot.source, observed_at=snapshot.observed_at)


def overview(league: str, category: str) -> Snapshot:
    """Fetch an item or currency overview for a supported category."""
    if category in STASH:
        path = "stash/current/item/overview"
    elif category in EXCHANGE:
        path = "exchange/current/overview"
    else:
        raise ValueError("Unsupported PoE2 category")
    return _fetch(ROOT + path + "?" + urlencode({"league": league, "type": category}))
