#!/usr/bin/env python3
"""Branch-bound preflight and artifact acceptance for the 6 Dec timing-controls task."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "state/tasks/ACTIVE-TASK.json"
TASK = ROOT / "state/tasks/20261206-timing-controls.json"
STATE = ROOT / "state/CURRENT-STATE.md"
TASK_ID = "astro-research-timing-controls-20261206"
FORBIDDEN_PUBLIC_MARKERS = (
    "1985-01-29",
    "05:25",
    "2002-06-05",
    "2005-07-01",
    "2010-09-01",
    "2013-01-07",
    "2014-01-12",
    "2014-09-01",
    "2018-05-01",
    "2020-01-01",
    "2022-09-19",
    "parent_loss_1",
    "first_major_love",
    "ego_death",
    "nibbana",
    "child_birth",
    "relationship_onset_2",
    "parent_loss_2",
    "relationship_conflict",
    "other_violent_incident",
    "dangerous_incident",
    "/home/joel/",
    "private_person_corrected",
    "private_result_corrected",
    "corrected_event_source_ledger_private",
)

def fail(code: str, detail: str) -> None:
    print(f"{code}: {detail}", file=sys.stderr)
    raise SystemExit(2)

def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail("TASK_JSON_INVALID", f"{path.relative_to(ROOT)}: {exc}")

def preflight() -> tuple[dict, dict]:
    if not LOCK.is_file():
        fail("ACTIVE_TASK_LOCK_MISSING", str(LOCK))
    if not TASK.is_file():
        fail("TASK_RECORD_MISSING", str(TASK))
    lock, task = read_json(LOCK), read_json(TASK)
    if lock.get("schemaVersion") != 1 or lock.get("exclusive") is not True:
        fail("ACTIVE_TASK_LOCK_INVALID", "schemaVersion/exclusive")
    if lock.get("taskId") != TASK_ID or task.get("task_id") != TASK_ID:
        fail("ACTIVE_TASK_ID_MISMATCH", TASK_ID)
    branch = subprocess.check_output(
        ["git", "branch", "--show-current"], cwd=ROOT, text=True
    ).strip()
    if branch != lock.get("requiredBranch"):
        fail("ACTIVE_TASK_BRANCH_MISMATCH", f"expected {lock.get('requiredBranch')}, got {branch}")
    if not STATE.is_file():
        fail("CURRENT_STATE_MISSING", str(STATE))
    state = STATE.read_text(encoding="utf-8")
    for required in (TASK_ID, lock.get("completionCommand", "")):
        if not required or required not in state:
            fail("CURRENT_STATE_TASK_IDENTITY_MISMATCH", f"missing {required!r}")
    if not lock.get("suspendedTaskSources"):
        fail("COMPETING_TASK_SOURCES_NOT_SUSPENDED", "empty suspendedTaskSources")
    print(f"PREFLIGHT_OK {TASK_ID} branch={branch}")
    return lock, task

def acceptance() -> None:
    lock, task = preflight()
    if task.get("status") != "READY_FOR_PROTECTED_MERGE":
        fail("TASK_NOT_READY_FOR_PROTECTED_MERGE", str(task.get("status")))
    missing = [p for p in task.get("artifacts", []) if not (ROOT / p).is_file()]
    if missing:
        fail("TASK_ARTIFACTS_MISSING", ", ".join(missing))
    scan_paths = [
        ROOT / "tools/timing_tests/intervals.py",
        ROOT / "tools/timing_tests/range_decoys.py",
        ROOT / "tools/timing_tests/range_alerts.py",
        ROOT / "tests/test_timing_interval_controls.py",
        ROOT / "docs/timing-tests/coverage-audit-20261206.md",
        ROOT / "docs/timing-tests/range-controls.md",
        ROOT / "docs/timing-tests/README.md",
        ROOT / "docs/INDEX.md",
        ROOT / "README.md",
        ROOT / "state/CURRENT-STATE.md",
        ROOT / "state/tasks/20261206-timing-controls.json",
    ]
    for path in scan_paths:
        text = path.read_text(encoding="utf-8")
        for marker in FORBIDDEN_PUBLIC_MARKERS:
            if marker in text:
                fail("PRIVATE_DATA_MARKER_IN_PUBLIC_ARTIFACT", f"{path.relative_to(ROOT)} contains {marker!r}")
    repo_check = subprocess.run(
        [sys.executable, "scripts/verify_active_astrology_repository.py", "--root", "."],
        cwd=ROOT,
    )
    if repo_check.returncode:
        fail("ACTIVE_REPOSITORY_VERIFICATION_FAILED", f"exit {repo_check.returncode}")
    for source, target in (
        ("docs/timing-tests/README.md", "range-controls.md"),
        ("docs/timing-tests/README.md", "coverage-audit-20261206.md"),
        ("docs/INDEX.md", "timing-tests/range-controls.md"),
        ("docs/INDEX.md", "timing-tests/coverage-audit-20261206.md"),
    ):
        source_path = ROOT / source
        target_path = source_path.parent / target
        if not target_path.is_file() or target not in source_path.read_text(encoding="utf-8"):
            fail("DOCUMENT_LINK_CHECK_FAILED", f"{source} -> {target}")
    for args in (["diff", "--check"], ["diff", "--cached", "--check"]):
        result = subprocess.run(["git", *args], cwd=ROOT)
        if result.returncode:
            fail("GIT_DIFF_CHECK_FAILED", " ".join(args))
    cmd = [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]
    result = subprocess.run(cmd, cwd=ROOT)
    if result.returncode:
        fail("REPOSITORY_TESTS_FAILED", f"exit {result.returncode}")
    audit = subprocess.run(
        [sys.executable, "scripts/audit_codex_github.py", "--root", ".", "--fail-on", "error"],
        cwd=ROOT,
    )
    if audit.returncode:
        fail("GITHUB_REPOSITORY_AUDIT_FAILED", f"exit {audit.returncode}")
    print("TASK_ACCEPTANCE_OK: active repository, artifacts, privacy scan, links, diff checks, full tests and GitHub audit passed")
    print("NOTE: hosted PR checks and protected merge remain separate gates")

def main() -> None:
    ap = argparse.ArgumentParser()
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--preflight", action="store_true")
    group.add_argument("--acceptance", action="store_true")
    args = ap.parse_args()
    if args.preflight:
        preflight()
    else:
        acceptance()

if __name__ == "__main__":
    main()
