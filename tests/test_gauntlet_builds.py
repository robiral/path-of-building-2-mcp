"""Engine-backed validation suite for the PoE2 1.0 full-ascendancy build gauntlet."""

from __future__ import annotations

import json

import pytest

from tests.gauntlet_checks import (
    ALWAYS_FAIL_INVARIANTS,
    ATTR_CHECKS,
    BUILDS_DIR,
    EXPECTED_GRADE_AXES,
    EXPECTED_LEVEL_TABLE,
    FORBIDDEN_REDIRECT_HOST,
    GAUNTLET_DIR,
    LEDGER_PATH,
    LEVEL_PREFIX_RE,
    REPO_ROOT,
    RESIST_STATS,
    STRICT_AUDIT_INVARIANTS,
    TRAILING_WS_RE,
    _build_synthetic_xml,
    validate_gauntlet_xml,
    validate_ledger_build_entry,
    validate_report_text,
)

pytestmark = pytest.mark.engine

__all__ = [
    "ALWAYS_FAIL_INVARIANTS",
    "ATTR_CHECKS",
    "BUILDS_DIR",
    "EXPECTED_GRADE_AXES",
    "EXPECTED_LEVEL_TABLE",
    "FORBIDDEN_REDIRECT_HOST",
    "GAUNTLET_DIR",
    "LEDGER_PATH",
    "LEVEL_PREFIX_RE",
    "REPO_ROOT",
    "RESIST_STATS",
    "STRICT_AUDIT_INVARIANTS",
    "TRAILING_WS_RE",
    "_build_synthetic_xml",
    "validate_gauntlet_xml",
    "validate_ledger_build_entry",
    "validate_report_text",
]


def test_ledger_schema_and_roster(engine):
    assert LEDGER_PATH.is_file(), "docs/gauntlet/ledger.json must exist"
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    assert ledger["schemaVersion"] == "1.0" and ledger["pobVersion"] == "v0.26.0" and ledger["gradeAxes"] == EXPECTED_GRADE_AXES
    assert [(r["loadout"], r["passivePoints"], r["targetLevel"]) for r in ledger["loadoutLevelTable"]] == EXPECTED_LEVEL_TABLE

    batches, ascendancies = ledger["batches"], ledger["ascendancies"]
    assert [b["batch"] for b in batches] == list(range(1, 9))
    assert len(ascendancies) == 27 and len({e["id"] for e in ascendancies}) == 27
    batch_by_num = {b["batch"]: b for b in batches}
    engine_roster = {(c["name"], a) for c in engine.call("build_list_classes")["classes"] for a in c["ascendancies"]}
    assert {(e["className"], e["ascendancy"]) for e in ascendancies} == engine_roster

    for entry in ascendancies:
        batch = batch_by_num[entry["batch"]]
        assert entry["className"] in batch["classes"] and entry["ascendancy"] in batch["ascendancies"] and isinstance(entry["builds"], list)
        for build in entry["builds"]:
            errs = validate_ledger_build_entry(build, EXPECTED_GRADE_AXES, REPO_ROOT)
            assert errs == [], "\n".join(errs)


def test_validator_rejects_warnings_and_low_resists(engine):
    assert validate_gauntlet_xml(engine, _build_synthetic_xml(engine), "synthetic-clean") == []

    swap_errors = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, bad_swap=True), "synthetic-bad-swap")
    assert not any("weapon set 1" in e.lower() for e in swap_errors), swap_errors
    assert any("warning" in e.lower() and "weapon set 2" in e.lower() for e in swap_errors), swap_errors

    assert any("resist" in e.lower() for e in validate_gauntlet_xml(engine, _build_synthetic_xml(engine, cap_resists=False), "synthetic-low-resist"))
    assert any("characterLevelAutoMode" in e for e in validate_gauntlet_xml(engine, _build_synthetic_xml(engine, auto_mode=False), "synthetic-manual-level"))
    init_errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, stale_skills=True), "synthetic-stale-skills")
    assert any("[initial load]" in e and "warning" in e.lower() for e in init_errs), init_errs


def test_validator_rejects_illegal_rares_and_redirects(engine):
    for mode in ("7affix_crafted", "7affix_uncrafted", "oor_mana"):
        errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, bad_affix=mode), f"synthetic-{mode}")
        assert errs and any("item #" in e for e in errs), errs
    sock_errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, bad_affix="2socket_1h_dagger"), "synthetic-2socket-1h")
    assert any("item #" in e and "socket" in e.lower() for e in sock_errs), sock_errs
    boss_errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, endgame_boss="Boss"), "synthetic-boss-config")
    assert any("enemyIsBoss" in e and "Pinnacle" in e for e in boss_errs), boss_errs

    sample_entry = {
        "slug": "x", "name": "X", "status": "pending", "xmlPath": "", "reportPath": "",
        "primarySkill": "S", "weaponSetup": "W", "engineGaps": [], "warningsCount": 0,
        "researchLinks": ["https://poe2db.tw/us/Knight", "https://vertexaisearch.cloud.google.com/grounding-api-redirect/ABC"],
        "versions": {v: {"grades": {a: 5.0 for a in (*EXPECTED_GRADE_AXES, "overall")}, "sustainedDps": 1, "burstDps": 1, "life": 1, "es": 0, "maxHits": {}, "resists": {}, "budget": "1d"} for v in ("v1", "v2", "v3")},
    }
    ledger_errs = validate_ledger_build_entry(sample_entry, EXPECTED_GRADE_AXES, REPO_ROOT)
    assert any(FORBIDDEN_REDIRECT_HOST in e for e in ledger_errs), ledger_errs
    assert validate_report_text("# Clean Report\nhttps://poe2db.tw/us/Knight\n", "clean.md") == []
    report_errs = validate_report_text("See https://VERTEXAISEARCH.CLOUD.GOOGLE.COM/grounding-api-redirect/XYZ", "bad.md")
    assert any(FORBIDDEN_REDIRECT_HOST in e for e in report_errs), report_errs


def test_validator_rejects_trailing_whitespace_and_audit_invariants(engine):
    """Gauntlet validator rejects trailing XML whitespace and all six auditInvariant codes."""
    clean_xml = _build_synthetic_xml(engine)
    ws_xml = clean_xml.replace("<Build ", "<Build ", 1) + "   \n"
    ws_errs = validate_gauntlet_xml(engine, ws_xml, "synthetic-trailing-ws")
    assert any("trailing whitespace" in e.lower() for e in ws_errs), ws_errs

    uc_errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, audit_defect="unlock_constraint"), "synthetic-uc")
    assert any("unlock_constraint_violation" in e for e in uc_errs), uc_errs

    meta_errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, audit_defect="meta_limit"), "synthetic-meta")
    assert any("meta_socket_limit_exceeded" in e for e in meta_errs), meta_errs

    orphan_xml = _build_synthetic_xml(engine, audit_defect="orphaned")
    assert not any("orphaned_mechanic" in e for e in validate_gauntlet_xml(engine, orphan_xml, "synthetic-orphan-optout", strict_audit=False))
    orphan_strict = validate_gauntlet_xml(engine, orphan_xml, "synthetic-orphan-strict")
    assert any("orphaned_mechanic" in e for e in orphan_strict), orphan_strict

    default_strict = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, support_default=False), "synthetic-default-strict")
    assert any("unsupported_default_attack" in e for e in default_strict), default_strict

    charm_errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, audit_defect="charm_overflow"), "synthetic-charm")
    assert any("charm_slot_overflow" in e for e in charm_errs), charm_errs

    camp_errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, audit_defect="charm_overflow_campaign"), "synthetic-charm-camp")
    assert any("charm_slot_overflow" in e and "L1 Act 1" in e for e in camp_errs), camp_errs

    blank_errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, audit_defect="blank_gem"), "synthetic-blank-gem")
    assert any("unresolved_gem_slot" in e for e in blank_errs), blank_errs
    blank_camp_errs = validate_gauntlet_xml(engine, _build_synthetic_xml(engine, audit_defect="blank_gem_campaign"), "synthetic-blank-gem-camp")
    assert any("unresolved_gem_slot" in e and "L1 Act 1" in e for e in blank_camp_errs), blank_camp_errs
    assert validate_gauntlet_xml(engine, clean_xml, "synthetic-strict-clean") == []


def test_all_disk_gauntlet_builds_valid(engine):
    xml_files = sorted(BUILDS_DIR.rglob("*.xml")) if BUILDS_DIR.is_dir() else []
    for xml_path in xml_files:
        rel_path = xml_path.relative_to(REPO_ROOT).as_posix()
        report_path = xml_path.with_name(f"{xml_path.stem}_report.md")
        assert report_path.is_file() and report_path.stat().st_size > 0, f"Missing non-empty sibling report for {rel_path}"
        report_errors = validate_report_text(report_path.read_text(encoding="utf-8"), report_path.relative_to(REPO_ROOT).as_posix())
        errors = validate_gauntlet_xml(engine, xml_path.read_text(encoding="utf-8"), rel_path) + report_errors
        assert errors == [], "\n".join(errors)
