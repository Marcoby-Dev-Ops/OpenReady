"""Run only OpenReady's own trusted synthetic lifecycle fixture and emit evidence."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from tools.evaluate import evaluate, read_json, validate_catalog  # noqa: E402
from tools.new_assessment import new_bundle  # noqa: E402

EXPECTED_CASES = (
    "activate", "complete", "cancel-pending", "cancel-active", "denied-activation", "denied-completion", "denied-role",
    "stale-version", "unknown-target", "invalid-transition", "cancelled-terminal",
    "completed-terminal", "cancelled-complete", "completed-cancel", "unknown-state",
    "repeat-active", "repeat-completed", "repeat-cancelled",
)
CONTROL_VERSION = 1
# Independent expected records, in the same declared order as EXPECTED_CASES.
EXPECTED_RECORDS = dict(zip(EXPECTED_CASES, (
    ("active", 2), ("completed", 3), ("cancelled", 2), ("cancelled", 3),
    ("pending", 1), ("active", 2), ("active", 2), ("active", 2),
    ("active", 2), ("pending", 1), ("cancelled", 3), ("completed", 3),
    ("cancelled", 3), ("completed", 3), ("unknown", 3), ("active", 2),
    ("completed", 3), ("cancelled", 3),
), strict=True))
KNOWN_FAILURES = {
    "invalid-transition", "cancelled-terminal", "completed-terminal",
    "cancelled-complete", "completed-cancel", "unknown-state",
    "repeat-active", "repeat-completed", "repeat-cancelled",
}


def fixture_revision(variant):
    """SHA-256 of a canonical fixture manifest, not a Git commit SHA."""
    paths = (HERE / f"known-{variant}.mjs", HERE / "check.mjs", Path(__file__).resolve())
    manifest = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    return hashlib.sha256(json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def collect(variant, assessed_at):
    if variant not in ("bad", "good"):
        raise ValueError("invalid fixture variant")
    # Fixed first-party files only; no shell, target repository, network or provider calls.
    revision = fixture_revision(variant)
    result = subprocess.run(
        ["node", str(HERE / "check.mjs"), variant], cwd=HERE,
        capture_output=True, text=True, timeout=30, check=False,
        env={key: os.environ[key] for key in ("PATH", "TMPDIR", "TMP", "TEMP", "SystemRoot", "SYSTEMROOT") if key in os.environ},
    )
    if fixture_revision(variant) != revision:
        raise ValueError("fixture changed during execution")
    try:
        transcript = json.loads(result.stdout)
        if transcript["variant"] != variant:
            raise ValueError("variant mismatch")
        rows = transcript["results"]
        if tuple(row["id"] for row in rows) != EXPECTED_CASES or not all(type(row["passed"]) is bool for row in rows):
            raise ValueError("unexpected scenario set")
        def canonical(value):
            return json.dumps(value, sort_keys=True, separators=(",", ":"))
        for row in rows:
            state, version = EXPECTED_RECORDS[row["id"]]
            expected_record = {"state": state, "version": version}
            if canonical(row["expected"]) != canonical(expected_record):
                raise ValueError("fixture ground-truth expectation changed; do not adjudicate")
            if row["passed"] != (canonical(row["actual"]) == canonical(expected_record)):
                raise ValueError("inconsistent fixture transcript")
        if not isinstance(transcript["node_version"], str) or not transcript["node_version"].startswith("v"):
            raise ValueError("missing Node version")
        failed = {row["id"] for row in rows if not row["passed"]}
        expected = KNOWN_FAILURES if variant == "bad" else set()
        if failed != expected or result.returncode != (1 if expected else 0):
            raise ValueError("unexpected fixture result; do not adjudicate")
    except (KeyError, TypeError, json.JSONDecodeError) as exc:
        raise ValueError("invalid fixture transcript; do not adjudicate") from exc

    catalog = read_json(ROOT / "controls" / "catalog.json")
    control = validate_catalog(catalog).get("DATA-006")
    if control is None or control["version"] != CONTROL_VERSION:
        raise ValueError("fixture control version changed; re-adjudication required")
    bundle = new_bundle(
        catalog,
        repository=f"synthetic/lifecycle-demo/{variant}",
        revision=revision,
        profile_label="Fictional local lifecycle record; not a real service",
        assessed_at=assessed_at,
        scope="verified",
        synthetic=True,
    )
    for key in bundle["capabilities"]:
        bundle["capabilities"][key] = {
            "state": "present" if key == "persistent_data" else "absent",
            "basis": (
                "Fixture reads and writes a disposable JSON record."
                if key == "persistent_data"
                else "Not implemented in the bounded synthetic fixture; no API, live identity, provider, scheduler or runtime service."
            ),
        }
    bundle["evidence"].append({
        "id": f"fixture-{variant}-lifecycle",
        "control_id": control["id"],
        "control_version": CONTROL_VERSION,
        "revision": revision,
        "scope": "verified",
        "kind": "behavioral_test",
        "environment": f"Local Node.js {transcript['node_version']} trusted fixture; disposable synthetic JSON files",
        "locator": f"fixture://lifecycle-demo/{revision}/check.mjs",
        "assertion": (
            f"Replayed {len(rows)} state/authority/version scenarios; "
            f"{len(rows) - len(failed)} passed, {len(failed)} failed: "
            + (", ".join(sorted(failed)) if failed else "none")
            + "; transcript SHA-256 " + hashlib.sha256(json.dumps(transcript, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        ),
        # Good is a passing result only for this defined fixture, which
        # exercises its complete small transition table and authority model.
        "outcome": "fail" if failed else "pass",
        "observed_at": assessed_at,
        "valid_until": assessed_at,
        "freshness_basis": "Fictional fixture timestamp; valid only at the illustrative assessment instant, not a real target observation time.",
        "limitations": [
            "Synthetic fixture only; no actual product, deployment or external provider assessed.",
            "The 64-hex source revision is the digest of the exact fixture manifest, not a Git commit.",
            "No concurrency, production identity or operational verification; only DATA-006 is adjudicated.",
        ],
    })
    report = evaluate(catalog, bundle)
    if report["verdict"] != "example_only":
        raise ValueError("synthetic fixture unexpectedly received a real verdict")
    return bundle


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=("bad", "good"))
    parser.add_argument("--assessed-at", help="explicit ISO 8601 timestamp for reproducible examples")
    args = parser.parse_args()
    try:
        assessed_at = args.assessed_at if args.assessed_at is not None else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        print(json.dumps(collect(args.variant, assessed_at), indent=2))
        return 0
    except (OSError, ValueError, subprocess.SubprocessError):
        print("Fixture could not be adjudicated; inspect the trusted test output and environment.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
