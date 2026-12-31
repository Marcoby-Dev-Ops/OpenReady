"""Run the first-party reference-policy checks; never execute a target repository."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def check_reference(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    cli = [sys.executable, str(ROOT / "tools" / "evaluate.py")]
    subprocess.run([*cli, "--validate-catalog"], cwd=ROOT, check=True)
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"), top_level_dir=str(ROOT / "tests"))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful() or not result.testsRun or result.skipped:
        raise RuntimeError("reference tests failed, ran zero tests, or skipped checks")

    fixture = ROOT / "examples" / "repository-evidence.json"
    first = subprocess.check_output([*cli, str(fixture)], cwd=ROOT)
    second = subprocess.check_output([*cli, str(fixture)], cwd=ROOT)
    (output / "repository-report.json").write_bytes(first)
    if first != second:
        raise RuntimeError("repeated report bytes are not identical")
    actual = json.loads(first)
    expected = json.loads((ROOT / "examples" / "repository-report.expected.json").read_text(encoding="utf-8"))
    required = {
        "framework_version", "assessment_scope", "synthetic", "verdict",
        "simulated_verdict", "verified_evidence_score", "state_counts",
        "failed_blockers", "catalog_sha256", "evidence_bundle_sha256",
    }
    if set(expected) != required:
        raise RuntimeError("expected report fields are incomplete or unexpected")
    for key, value in expected.items():
        if key not in actual or actual[key] != value:
            raise RuntimeError(f"fixture report mismatch for {key}: expected {value!r}; got {actual.get(key)!r}")
    if actual["synthetic"] is not True or actual["verdict"] != "example_only":
        raise RuntimeError("synthetic evidence must never produce an actual readiness verdict")
    if sum(actual["state_counts"].values()) != len(actual["controls"]):
        raise RuntimeError("fixture control counts do not reconcile")
    report_sha256 = hashlib.sha256(first).hexdigest()
    (output / "report.sha256").write_text(f"{report_sha256}  repository-report.json\n", encoding="utf-8")
    print(f"Repeatable synthetic report: SHA-256 {report_sha256}", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="directory for reference verification artifacts")
    args = parser.parse_args()
    try:
        check_reference(args.output)
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f"Reference check failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
