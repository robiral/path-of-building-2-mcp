"""Check the published timing note against the pinned engine and its caller-visible warning."""

import re
from pathlib import Path

import pytest
from conftest import lua_exec

GAUNTLET = Path(__file__).resolve().parents[1] / "docs/gauntlet"
FIRE = GAUNTLET / "builds/shadow/infiltrator/fire_trap_detonator_ward.xml"
WARNING = "Ignite DPS uses the detonation hit rate"


def test_scoreboard_links_to_errata_sources():
    assert "[Gauntlet errata](ERRATA.md)" in (GAUNTLET / "SCOREBOARD.md").read_text(encoding="utf-8")
    text = (GAUNTLET / "ERRATA.md").read_text(encoding="utf-8")
    links = re.findall(r"\[[^]]+\]\(([^)]+)\)", text)
    assert {"ledger.json", "SCOREBOARD.md", FIRE.relative_to(GAUNTLET).as_posix()} <= set(links)
    for link in links:
        target = (GAUNTLET / link.split("#", 1)[0]).resolve()
        assert target.is_relative_to(GAUNTLET) and target.is_file(), link


@pytest.mark.engine
def test_fire_trap_timing_and_warnings(engine):
    engine.call("build_load_xml", xml=FIRE.read_text(encoding="utf-8"))
    errata = (GAUNTLET / "ERRATA.md").read_text(encoding="utf-8")
    timed = []
    for loadout in engine.call("loadout_list")["loadouts"]:
        level = engine.call("loadout_select", name=loadout["name"], weaponSet=1)["sharedLevel"]
        if level < 25:
            continue
        duration = lua_exec(engine, "return POBMCP.util.output().IgniteDuration")
        enemy = "mapping" if level < 75 else "boss" if level < 90 else "pinnacle"
        report = engine.call("combat_report", enemy=enemy)
        state = report["states"][0]
        cooldown = state["cooldown"]
        assert f"| {level} | {duration:.3f} | {cooldown:.3f} |" in errata
        assert sum(WARNING in w for w in state["warnings"]) == 1
        native = state["native"]
        assert report["sustainedDPS"] == pytest.approx(native["AverageDamage"] / cooldown + native["IgniteDPS"])
        timed.append(level)
    assert timed == [25, 45, 65, 75, 80, 90]
    states = [dict(name=name, reason="Equal windows", weight=0.5, config={}) for name in ("First", "Second")]
    report = engine.call("combat_report", enemy="pinnacle", states=states)
    assert all(sum(WARNING in w for w in row["warnings"]) == 1 for row in report["states"])
    assert sum(WARNING in w for w in report["warnings"]) == 1


@pytest.mark.engine
def test_paired_ignite_rate_controls(engine):
    engine.call("build_load_xml", xml=FIRE.read_text(encoding="utf-8"))
    engine.call("loadout_select", name="L90 Endgame", weaponSet=1)
    lua_exec(engine, """
        local U = POBMCP.util
        local skills = dofile(POBMCP_API_DIR .. "/combat_skills.lua")
        local function estimate(out)
            return skills.pairedTrapEstimate(U.build(), U.env(), out, {})
        end
        local rate = 1 / estimate(U.output()).cooldown
        local function warn(hitSpeed, speed, ignite, ownCD, dot)
            local output = {HitSpeed=hitSpeed, Speed=speed, IgniteDPS=ignite, Cooldown=ownCD, TotalDotDPS=dot}
            return estimate(output).warning
        end
        assert(warn(nil, 2 * rate, 1))
        assert(warn(2 * rate, rate, 1))
        assert(not warn(rate, 2 * rate, 1))
        assert(not warn(nil, rate * (1 + 1e-10), 1))
        assert(not warn(nil, nil, 1))
        assert(not warn(nil, 0, 1))
        assert(not warn(nil, 2 * rate, 0))
        assert(not warn(nil, 2 * rate, nil))
        assert(not warn(nil, 2 * rate, nil, nil, 10))
        assert(not warn(nil, 2 * rate, 1, nil, 0))
        assert(not warn(nil, 2 * rate, 1, 1 / rate))
    """)
