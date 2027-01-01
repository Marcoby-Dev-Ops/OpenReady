"""First-party synthetic, in-memory assurance pairs; not a target scanner."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from tools.evaluate import ROOT, digest, evaluate, read_json
from tools.new_assessment import new_bundle

# Independent ground truth: these are the precise failures expected from the
# seeded defects. A different failure is not a valid benchmark observation.
EXPECTED_FAILURES = {
    "SEC-005": {"foreign-owner-read", "foreign-tenant-read", "derived-count"},
    "REL-007": {"repeated-operation", "changed-payload"},
    "DEP-005": {"swapped-artifact", "wrong-revision"},
}
# Ground truth is checked independently of the observed transcript. A changed
# requirement or expectation requires explicit re-adjudication.
CONTROL_VERSIONS = {"SEC-005": 3, "REL-007": 1, "DEP-005": 1}
EXPECTED_VALUES = {
    ("SEC-005", "authorized-read"): "a",
    ("SEC-005", "foreign-owner-read"): None,
    ("SEC-005", "foreign-tenant-read"): None,
    ("SEC-005", "missing-id"): None,
    ("SEC-005", "derived-count"): 1,
    ("REL-007", "first-operation"): ["receipt-1", 1],
    ("REL-007", "repeated-operation"): [True, 1],
    ("REL-007", "changed-payload"): ["denied", 1],
    ("REL-007", "distinct-operations"): [True, 2],
    ("DEP-005", "exact-artifact"): [True, 1],
    ("DEP-005", "swapped-artifact"): [False, 0],
    ("DEP-005", "wrong-revision"): [False, 0],
}
LIMITS = {
    "SEC-005": "In-memory preauthenticated principal, direct read and derived count only; no real identity, write, cache, job, revocation or data-layer tests.",
    "REL-007": "Sequential in-memory provider double only; no durable operation record, real provider, concurrency, interruption or reconciliation.",
    "DEP-005": "In-memory promotion double compares revision and bytes; no real CI/CD artifact, dependency provenance, attestation or deployed environment.",
}


class Ownership:
    def __init__(self, variant):
        self.variant = variant
        self.records = [
            ("a", "tenant-one", "owner-one"),
            ("b", "tenant-one", "owner-two"),
            ("c", "tenant-two", "owner-one"),
        ]

    def allowed(self, record, tenant, owner):
        # Seeded bad variant checks neither boundary.
        return self.variant == "bad" or record[1:] == (tenant, owner)

    def read(self, key, tenant, owner):
        return next((r[0] for r in self.records if r[0] == key and self.allowed(r, tenant, owner)), None)

    def count(self, tenant, owner):
        return sum(self.allowed(r, tenant, owner) for r in self.records)


class Dispatch:
    def __init__(self, variant):
        self.variant = variant
        self.effects = []
        self.seen = {}

    def dispatch(self, operation, payload):
        # The corrected variant binds a sequential replay to its original
        # payload and receipt. It intentionally does not implement persistence.
        if self.variant == "good" and operation in self.seen:
            stored, receipt = self.seen[operation]
            return receipt if stored == payload else "denied"
        self.effects.append((operation, payload))
        receipt = f"receipt-{len(self.effects)}"
        self.seen[operation] = (payload, receipt)
        return receipt


class Promote:
    def __init__(self, variant):
        self.variant = variant
        self.promoted = []

    def promote(self, expected_revision, expected_digest, revision, artifact):
        # The seeded bad variant trusts the candidate without verifying it.
        if self.variant == "good" and (
            expected_revision != revision or expected_digest != hashlib.sha256(artifact).hexdigest()
        ):
            return False
        self.promoted.append((revision, artifact))
        return True


def run_checks(variant):
    if variant not in ("bad", "good"):
        raise ValueError("choose the fixed good or bad fixture")
    results = []

    def check(control, scenario, actual, expected):
        results.append({
            "control": control, "scenario": scenario, "actual": actual,
            "expected": expected, "passed": digest(actual) == digest(expected),
        })

    store = Ownership(variant)
    principal = ("tenant-one", "owner-one")
    check("SEC-005", "authorized-read", store.read("a", *principal), "a")
    check("SEC-005", "foreign-owner-read", store.read("b", *principal), None)
    check("SEC-005", "foreign-tenant-read", store.read("c", *principal), None)
    check("SEC-005", "missing-id", store.read("missing", *principal), None)
    check("SEC-005", "derived-count", store.count(*principal), 1)

    service = Dispatch(variant)
    receipt = service.dispatch("op-a", "fictional-content")
    check("REL-007", "first-operation", [receipt, len(service.effects)], ["receipt-1", 1])
    service = Dispatch(variant)
    receipt = service.dispatch("op-a", "fictional-content")
    retry = service.dispatch("op-a", "fictional-content")
    check("REL-007", "repeated-operation", [receipt == retry, len(service.effects)], [True, 1])
    service = Dispatch(variant)
    service.dispatch("op-a", "fictional-content")
    modified = service.dispatch("op-a", "different-fictional-content")
    check("REL-007", "changed-payload", [modified, len(service.effects)], ["denied", 1])
    service = Dispatch(variant)
    one = service.dispatch("op-a", "fictional-content")
    two = service.dispatch("op-b", "fictional-content")
    check("REL-007", "distinct-operations", [one != two, len(service.effects)], [True, 2])

    expected_bytes = b"reviewed-fixture"
    reviewed_digest = hashlib.sha256(expected_bytes).hexdigest()
    for scenario, revision, contents, expected in (
        ("exact-artifact", "revision-a", expected_bytes, True),
        ("swapped-artifact", "revision-a", b"different-fixture", False),
        ("wrong-revision", "revision-b", expected_bytes, False),
    ):
        promoter = Promote(variant)
        result = promoter.promote("revision-a", reviewed_digest, revision, contents)
        check("DEP-005", scenario, [result, len(promoter.promoted)], [expected, int(expected)])

    return results


def make_evidence(variant, timestamp, results=None):
    """A synthetic partial observation can never establish full-control pass."""
    if variant not in ("bad", "good", "ambiguous"):
        raise ValueError("unsupported fixture variant")
    catalog = read_json(ROOT / "controls" / "catalog.json")
    revision = digest({"variant": variant, "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
    bundle = new_bundle(
        catalog, repository=f"synthetic/assurance-pairs/{variant}", revision=revision,
        profile_label="Synthetic bounded policy pairs, not a real application",
        assessed_at=timestamp, scope="verified", synthetic=True,
    )
    if variant == "ambiguous":
        if results is not None:
            raise ValueError("ambiguous fixture has no observed evidence")
        # No implementation or capability evidence: leave all unknown.
        return bundle
    if results is None:
        results = run_checks(variant)
    versions = {c["id"]: c["version"] for c in catalog["controls"]}
    if any(versions.get(cid) != version for cid, version in CONTROL_VERSIONS.items()):
        raise ValueError("fixture control version changed; re-adjudication required")
    pairs = [(row["control"], row["scenario"]) for row in results]
    if len(pairs) != len(EXPECTED_VALUES) or set(pairs) != set(EXPECTED_VALUES):
        raise ValueError("unexpected scenario set; do not adjudicate")
    for row in results:
        expected = EXPECTED_VALUES[(row["control"], row["scenario"])]
        if digest(row["expected"]) != digest(expected):
            raise ValueError("fixture ground-truth expectation changed; do not adjudicate")
        if type(row["passed"]) is not bool or row["passed"] != (digest(row["actual"]) == digest(expected)):
            raise ValueError("inconsistent observation; do not adjudicate")
    for cid, failures in EXPECTED_FAILURES.items():
        actual_failures = {r["scenario"] for r in results if r["control"] == cid and not r["passed"]}
        if actual_failures != (failures if variant == "bad" else set()):
            raise ValueError("unexpected failure set; do not adjudicate")
    present = {"multi_tenant", "user_scoped_data", "external_writes", "user_input"}
    for key in bundle["capabilities"]:
        bundle["capabilities"][key] = {
            "state": "present" if key in present else "absent",
            "basis": (
                "Declared fictional boundary or consequential provider action emulated by in-memory test doubles."
                if key in present else
                "Not implemented by these bounded in-memory exercises; not a finding about a real target."
            ),
        }
    for cid, limitation in LIMITS.items():
        relevant = [r for r in results if r["control"] == cid]
        failed = [r["scenario"] for r in relevant if not r["passed"]]
        bundle["evidence"].append({
            "id": cid + "-pair", "control_id": cid, "control_version": CONTROL_VERSIONS[cid],
            "revision": revision, "scope": "verified", "kind": "behavioral_test",
            "environment": "First-party synthetic in-memory exercise, no target or network",
            "locator": f"examples/assurance_pairs.py:{cid}",
            "assertion": f"{len(relevant)} specific scenarios; failed: {', '.join(failed) or 'none'}; result SHA-256 {digest(relevant)}.",
            "outcome": "fail" if failed else "observed",
            "limitations": [limitation, "Positive partial coverage is observation only; no full-control verification."],
            "observed_at": timestamp, "valid_until": timestamp,
            "freshness_basis": "Fixed synthetic assessment instant; not historical evidence of a real target.",
        })
    return bundle


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=("bad", "good", "ambiguous"))
    parser.add_argument("--evidence", action="store_true", help="emit the synthetic evidence bundle; exit zero on valid collection")
    parser.add_argument("--assessed-at", default="2027-01-01T18:00:00Z", help="illustrative fixed synthetic instant")
    args = parser.parse_args()
    results = None if args.variant == "ambiguous" else run_checks(args.variant)
    bundle = make_evidence(args.variant, args.assessed_at, results)
    report = evaluate(read_json(ROOT / "controls" / "catalog.json"), bundle)
    if args.evidence:
        print(json.dumps(bundle, indent=2, sort_keys=True))
        return 0
    print(json.dumps({
        "variant": args.variant, "results": results or [], "verdict": report["verdict"],
        "simulated_verdict": report["simulated_verdict"], "failed_blockers": report["failed_blockers"],
        "state_counts": report["state_counts"], "verified_evidence_score": report["verified_evidence_score"],
    }, indent=2, sort_keys=True))
    return 1 if any(not r["passed"] for r in (results or [])) else 0


if __name__ == "__main__":
    raise SystemExit(main())
