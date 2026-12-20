"""Engine-backed legality checks for Charm crafting, Artificer socket caps, runes, and anoints."""

from __future__ import annotations

import pytest

from conftest import lua_exec
from pob2_mcp import app
from pob2_mcp.engine import PobError

pytestmark = pytest.mark.engine


@pytest.fixture
def crafting_env(engine, monkeypatch):
    monkeypatch.setattr(app.engines, "get", lambda: engine)
    lua_exec(engine, """
        for _, name in ipairs({"pools", "crafting"}) do
            if not POBMCP[name] then
                for method, handler in pairs(dofile(POBMCP_API_DIR .. "/" .. name .. ".lua")) do
                    POBMCP.handlers[method] = handler
                end
            end
        end
    """)
    engine.call("build_new", className="Duelist", ascendancy="Knight", level=90)
    before = engine.call("build_export")
    history = engine.call("build_info")["historyDepth"]
    yield engine.call
    assert engine.call("build_export") == before
    assert engine.call("build_info")["historyDepth"] == history


def test_charm_craft_and_socket_cap_validation(crafting_env):
    """Charm implicit exemption, Artificer socket caps, quality, affix parity, runes, and anoints."""
    charm_spec = dict(
        base="Thawing Charm", item_level=80, rarity="magic",
        affixes=[{"id": "CharmGuardWhileActive6", "roll": 0.5}],
    )
    charm = crafting_env("craft_item", **charm_spec)
    assert charm["status"] == "valid" and charm["valid"] is True
    assert charm["implicits"] == ["Used when you become Frozen"]
    assert crafting_env("validate_item", **charm_spec) == charm
    assert crafting_env("validate_item", raw=charm["raw"]) == charm

    bad_charm_qual = crafting_env("validate_item", raw=charm["raw"].replace("Quality: 0", "Quality: 10"))
    assert bad_charm_qual["status"] == "invalid" and bad_charm_qual["valid"] is False

    forged_implicit = crafting_env(
        "validate_item",
        raw=charm["raw"].replace("Used when you become Frozen", "Used when you become Invincible"),
    )
    assert forged_implicit["status"] == "invalid" and forged_implicit["valid"] is False

    forged_explicit = crafting_env("validate_item", raw=charm["raw"] + "\nGain 999 Banana Power on Kill")
    assert forged_explicit["status"] == "invalid" and forged_explicit["valid"] is False

    unparsed_charm_spec = dict(
        base="Thawing Charm", item_level=80, rarity="magic",
        affixes=[{"id": "CharmGainLifeOnUse8", "roll": 0.5}],
    )
    assert crafting_env("validate_item", **unparsed_charm_spec)["status"] == "invalid"
    with pytest.raises(PobError):
        crafting_env("craft_item", **unparsed_charm_spec)

    charm_socketed = crafting_env("validate_item", raw=charm["raw"].replace("Quality: 0\n", "Quality: 0\nSockets: S\n", 1))
    assert charm_socketed["status"] == "invalid"

    dagger = crafting_env(
        "craft_item", base="Glass Shank", item_level=80, rarity="rare",
        affixes=[{"id": "LocalIncreasedPhysicalDamagePercent3", "roll": 0.5}],
    )
    dagger_1s = dagger["raw"].replace("Quality: 0\n", "Quality: 20\nSockets: S\nRune: Greater Iron Rune\n", 1)
    dagger_1s_res = crafting_env("validate_item", raw=dagger_1s)
    assert dagger_1s_res["status"] == "valid" and dagger_1s_res["valid"] is True

    dagger_2s = dagger["raw"].replace(
        "Quality: 0\n", "Quality: 20\nSockets: S S\nRune: Greater Iron Rune\nRune: Greater Iron Rune\n", 1
    )
    dagger_2s_res = crafting_env("validate_item", raw=dagger_2s)
    assert dagger_2s_res["status"] == "invalid" and dagger_2s_res["valid"] is False

    for bad_q in ("Quality: 25", "Quality: -1", "Quality: 10.5"):
        res = crafting_env("validate_item", raw=dagger["raw"].replace("Quality: 0", bad_q, 1))
        assert res["status"] == "invalid", bad_q

    for bad_rune in (
        dagger["raw"].replace("Quality: 0\n", "Quality: 20\nSockets: S\nRune: Bogus Rune\n", 1),
        dagger["raw"].replace("Quality: 0\n", "Quality: 20\nSockets: S\nRune: Amanamu's Gaze\n", 1),
        dagger["raw"].replace("Quality: 0\n", "Quality: 20\nSockets: S\nRune: Greater Iron Rune\nRune: Greater Iron Rune\n", 1),
        dagger["raw"].replace("Quality: 0\n", "Quality: 20\nRune: Greater Iron Rune\n", 1),
        dagger_1s.replace("75% increased Physical Damage", "95% increased Physical Damage"),
    ):
        assert crafting_env("validate_item", raw=bad_rune)["status"] == "invalid", bad_rune

    body = crafting_env(
        "craft_item", base="Iron Cuirass", item_level=80, rarity="rare",
        affixes=[{"id": "IncreasedLife8", "roll": 0.5}],
    )
    body_2s = body["raw"].replace("Quality: 0\n", "Quality: 20\nSockets: S S\nRune: Greater Iron Rune\nRune: Greater Iron Rune\n", 1)
    assert crafting_env("validate_item", raw=body_2s)["status"] == "valid"
    body_3s = body["raw"].replace("Quality: 0\n", "Quality: 20\nSockets: S S S\n", 1)
    assert crafting_env("validate_item", raw=body_3s)["status"] == "invalid"

    sword_2h = crafting_env(
        "craft_item", base="Bastard Sword", item_level=80, rarity="rare",
        affixes=[{"id": "LocalIncreasedPhysicalDamagePercent3", "roll": 0.5}],
    )
    sword_2h_2s = sword_2h["raw"].replace("Quality: 0\n", "Quality: 20\nSockets: S S\nRune: Greater Iron Rune\nRune: Greater Iron Rune\n", 1)
    assert crafting_env("validate_item", raw=sword_2h_2s)["status"] == "valid"

    ring = crafting_env(
        "craft_item", base="Iron Ring", item_level=80, rarity="rare",
        affixes=[
            {"id": "IncreasedLife8", "roll": 0.5},
            {"id": "IncreasedMana10", "roll": 0.5},
            {"id": "AddedFireDamage8", "roll": 0.5},
            {"id": "FireResist6", "roll": 0.5},
            {"id": "ColdResist6", "roll": 0.5},
            {"id": "LightningResist6", "roll": 0.5},
        ],
    )
    assert crafting_env("validate_item", raw=ring["raw"].replace("Quality: 0\n", "Quality: 0\nSockets: S\n", 1))["status"] == "invalid"
    overflow_prefix = ring["raw"].replace("Suffix: ", "Prefix: {range:0.5}AddedColdDamage8\nSuffix: ", 1)
    assert crafting_env("validate_item", raw=overflow_prefix)["status"] == "invalid"

    amulet = crafting_env(
        "craft_item", base="Solar Amulet", item_level=80, rarity="rare",
        affixes=[{"id": "IncreasedLife8", "roll": 0.5}, {"id": "FireResist6", "roll": 0.5}],
    )
    assert crafting_env("validate_item", raw=amulet["raw"].replace("Quality: 0\n", "Quality: 0\nSockets: S\n", 1))["status"] == "invalid"
    anoint_ok = amulet["raw"].replace("Implicits: 1\n", "Implicits: 2\n{enchant}Allocates Coming Calamity\n", 1)
    assert crafting_env("validate_item", raw=anoint_ok)["status"] == "valid"
    anoint_bogus = amulet["raw"].replace("Implicits: 1\n", "Implicits: 2\n{enchant}Allocates Nonexistent Notable\n", 1)
    assert crafting_env("validate_item", raw=anoint_bogus)["status"] == "invalid"
    anoint_ks = amulet["raw"].replace("Implicits: 1\n", "Implicits: 2\n{enchant}Allocates Chaos Inoculation\n", 1)
    assert crafting_env("validate_item", raw=anoint_ks)["status"] == "invalid"
    ring_anoint = ring["raw"].replace("Implicits: 1\n", "Implicits: 2\n{enchant}Allocates Coming Calamity\n", 1)
    assert crafting_env("validate_item", raw=ring_anoint)["status"] == "invalid"

    for unknown_raw in (
        dagger_2s + "\nCorrupted",
        dagger["raw"] + "\nMirrored",
        dagger["raw"] + "\n{custom}+3 to maximum Mana",
        "Rarity: RARE\nPasted Ring\nIron Ring\n+50 to maximum Life",
    ):
        res = crafting_env("validate_item", raw=unknown_raw)
        assert res["status"] == "unknown" and res["valid"] is None, unknown_raw
