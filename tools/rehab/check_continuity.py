"""Verify project capabilities and compare anonymized matched agent trials offline."""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

LOCK = ".rehab/continuity.json"
TOOLS = "tools/rehab"
METRICS = ("completed", "errors", "context_tokens", "tokens", "retries", "interventions", "elapsed_ms")


def require(condition, issue):
    if not condition:
        raise ValueError(issue)


def read(root, name):
    require(isinstance(name, str) and not Path(name).anchor and "\\" not in name and ":" not in name
            and all(part not in ("", ".", "..", ".git") for part in name.split("/")), "Unsafe reference")
    p = root / name
    for item in (p, *p.parents):
        if item == root:
            break
        require(not item.is_symlink() and not os.path.isjunction(item), "Linked reference")
    require(p.is_file() and p.stat().st_size <= 8_388_608, f"Missing or oversized {name}")
    return p.read_bytes().replace(b"\r\n", b"\n")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def compare(rows):
    require(isinstance(rows, list) and rows, "Missing paired trials")
    sessions, pairs, conditions = set(), {}, {}
    for row in rows:
        require(isinstance(row, dict), "Invalid trial")
        for key in ("task", "session", "model", "tools", "budget", "rubric", "snapshot"):
            require(isinstance(row.get(key), str) and row[key].strip(), f"Missing {key}")
        task = row["task"]
        setup = tuple(row[k] for k in ("model", "tools", "budget", "rubric", "snapshot"))
        require(conditions.setdefault(task, setup) == setup, "Unmatched trial conditions")
        require(row["session"] not in sessions, "Reused session")
        sessions.add(row["session"])
        require(type(row.get("repeat")) is int and row["repeat"] > 0, "Invalid repeat")
        pair = pairs.setdefault((task, row["repeat"]), {})
        arm = row.get("variant")
        require(arm in ("base", "candidate") and arm not in pair, "Missing or duplicate trial arm")
        for key in METRICS:
            require(type(row.get(key)) is int and 0 <= row[key] < 2**53, f"Invalid {key}")
        require(0 < row["context_tokens"] <= row["tokens"] and row["elapsed_ms"], "Missing usage")
        require(row.get("capabilities_passed") is True, "Capability failure")
        pair[arm] = row
    require(min(Counter(t for t, _ in pairs).values()) >= 2, "Need two repeats per task")
    for pair in pairs.values():
        require(len(pair) == 2, "Unpaired trial")
        a, b = pair["base"], pair["candidate"]
        require(b["completed"] and b["completed"] >= a["completed"], "Lost completed work")
        require(all(b[m] <= a[m] for m in ("errors", "interventions", "retries")), "Quality regression")
    totals = {arm: {m: sum(p[arm][m] for p in pairs.values()) for m in METRICS} for arm in ("base", "candidate")}
    a, b = totals["base"], totals["candidate"]
    require(all(b[m] <= a[m] for m in ("tokens", "context_tokens")), "Usage regression")
    improved = [m for m in METRICS if (b[m] > a[m] if m == "completed" else b[m] < a[m])]
    return {"pairs": len(pairs), "totals": totals, "improved": improved,
            "objective_met": set(("completed", "errors", "context_tokens", "tokens", "interventions")) <= set(improved)}


def validate(root, base=None, approved=""):
    lock = json.loads(read(root, LOCK))
    require(lock["schema"] == 1 and lock["canonical"] in ("GEMINI.md", "AGENTS.md"), "Unknown continuity schema")
    canonical = lock["canonical"]
    for name in ("AGENTS.md", "GEMINI.md", "CLAUDE.md"):
        text = read(root, name).decode("utf8")
        if name == canonical:
            require(len(text.splitlines()) <= 120 and all(s in text for s in
                    ("pstack", "planner", "gc-sweeper", "DEFECTS.md", "--fix", "check_continuity.py")),
                    "Missing routing or oversized map")
        else:
            require(canonical in text, f"Broken {name} route")
    files = lock["files"]
    required = {"pstack/SKILL.md", "pstack/LICENSE", "check_continuity.py", "verify_changes.py",
                "defect_rules.py", "defect_guard.py", "DEFECTS.md", "anti_slop_lint.py"}
    require(isinstance(files, dict) and required <= set(files), "Missing protected capability")
    for name, expected in files.items():
        require(sha(read(root, f"{TOOLS}/{name}")) == expected, f"Changed {name}. Review and sync with rehab-kit.")
    index = read(root, f"{TOOLS}/pstack/SKILL.md").decode("utf8")
    routes = set(re.findall(r"\]\((references/[\w-]+\.md)\)", index))
    require(len(routes) >= 22 and all(f"pstack/{r}" in files for r in routes), "Incomplete pstack")
    skills = set(lock["skills"])
    require({"planner", "gc-sweeper"} <= skills, "Missing project skills")
    for skill in skills:
        require(read(root, f".agents/skills/{skill}/SKILL.md").strip(), f"Empty skill {skill}")
    if base and base != "0" * 40:
        require(re.fullmatch("[a-f0-9]{40,64}", base), "Use a full base SHA")
        def git(*args):
            return subprocess.check_output(["git", "--no-optional-locks", *args], cwd=root,
                                           env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL=""))
        if git("ls-tree", base, "--", LOCK):
            previous = json.loads(git("show", f"{base}:{LOCK}"))
            require(set(previous["skills"]) <= skills, "Existing skill removed")
            require(set(previous["files"]) <= set(files), "Existing control removed")
            if previous["files"] != files:
                fingerprint = sha(json.dumps(files, sort_keys=True, separators=(",", ":")).encode())
                require(approved == fingerprint, f"Control change requires independent approval of {fingerprint}")
        for raw in git("ls-tree", "-r", "-z", "--name-only", base, "--", ".agents/skills").split(b"\0"):
            if raw.endswith(b"/SKILL.md"):
                read(root, raw.decode())
    return {"skills": len(skills), "routes": len(routes), "controls": len(files), "version": lock["version"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base")
    parser.add_argument("--trials", type=Path)
    parser.add_argument("--approved", default="")
    args = parser.parse_args()
    try:
        report = validate(Path.cwd(), args.base, args.approved)
        if args.trials:
            report["comparison"] = compare(json.loads(args.trials.read_bytes()))
        print(json.dumps(report, sort_keys=True))
        return 0
    except (ValueError, TypeError, KeyError, OSError, subprocess.SubprocessError) as exc:
        print(f"Continuity check failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
