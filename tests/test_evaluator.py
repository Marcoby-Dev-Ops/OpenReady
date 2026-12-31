import copy
import json
import tempfile
import unittest
from pathlib import Path

from jsonschema import ValidationError
from tools.evaluate import ROOT, evaluate, read_json, validate_catalog, SCOPES, KINDS

CATALOG = read_json(ROOT / "controls" / "catalog.json")
REVISION = "a" * 40


def bundle(scope="repository", synthetic=False, capability_state="present"):
    return {
        "framework_version": CATALOG["version"],
        "subject": {"repository": "synthetic/example", "revision": REVISION},
        "assessment_scope": scope,
        "assessed_at": "2026-12-30T20:00:00Z",
        "profile_label": "synthetic test",
        "synthetic": synthetic,
        "capabilities": {key: {"state": capability_state, "basis": "unit-test fixture"} for key in CATALOG["capabilities"]},
        "evidence": [],
    }


def evidence(control, scope=None, outcome="pass", suffix="1"):
    row = next(c for c in CATALOG["controls"] if c["id"] == control)
    scope = scope or row["minimum_scope"]
    return {
        "id": control + "-" + suffix,
        "control_id": control,
        "control_version": row["version"],
        "revision": REVISION,
        "scope": scope,
        "kind": sorted(KINDS[scope])[0],
        "environment": "synthetic fixture",
        "locator": "fixture://assertion",
        "assertion": "test fixture assertion, not actual production evidence",
        "outcome": outcome,
        "limitations": [],
    }


def fully_passed(scope="operational"):
    b = bundle(scope)
    b["evidence"] = [evidence(c["id"]) for c in CATALOG["controls"] if SCOPES[c["minimum_scope"]] <= SCOPES[scope]]
    return b


def state(report, control):
    return next(r["state"] for r in report["controls"] if r["control_id"] == control)


class EvaluatorTests(unittest.TestCase):
    def test_catalog_shape_and_count(self):
        self.assertEqual(len(validate_catalog(CATALOG)), 56)
        self.assertEqual(sum(CATALOG["domains"].values()), 100)

    def test_duplicate_control_rejected(self):
        c = copy.deepcopy(CATALOG)
        c["controls"].append(c["controls"][0])
        with self.assertRaises(ValueError):
            validate_catalog(c)

    def test_critical_cannot_be_nonblocking(self):
        c = copy.deepcopy(CATALOG)
        c["controls"][0]["blocking"] = False
        with self.assertRaises(ValueError):
            validate_catalog(c)

    def test_bad_weights_rejected(self):
        c = copy.deepcopy(CATALOG)
        c["domains"]["security"] += 1
        with self.assertRaises(ValueError):
            validate_catalog(c)

    def test_absent_evidence_never_passes(self):
        r = evaluate(CATALOG, bundle())
        self.assertEqual(r["verified_evidence_score"], 0)
        self.assertEqual(r["verdict"], "insufficient_evidence")
        self.assertEqual(r["state_counts"], {"unverified": 56})

    def test_repository_cannot_establish_runtime_gate(self):
        b = fully_passed("repository")
        self.assertEqual(evaluate(CATALOG, b)["verdict"], "insufficient_evidence")

    def test_operational_scope_all_required_verified_is_eligible_only(self):
        r = evaluate(CATALOG, fully_passed())
        self.assertEqual(r["verified_evidence_score"], 100)
        self.assertEqual(r["verdict"], "eligible_for_level_3_review")

    def test_high_score_does_not_override_blocker(self):
        b = fully_passed()
        b["evidence"].append(evidence("SEC-001", outcome="fail", suffix="2"))
        r = evaluate(CATALOG, b)
        self.assertGreater(r["verified_evidence_score"], 90)
        self.assertEqual(r["verdict"], "blocked")
        self.assertIn("SEC-001", r["failed_blockers"])

    def test_observed_is_not_verified(self):
        b = bundle()
        b["evidence"] = [evidence("SEC-005", scope="repository")]
        r = evaluate(CATALOG, b)
        self.assertEqual(state(r, "SEC-005"), "observed")
        self.assertIn("SEC-005", r["pending_blockers"])

    def test_unresolved_capability_cannot_pass(self):
        b = bundle("verified", capability_state="unknown")
        b["evidence"] = [evidence("SEC-005")]
        r = evaluate(CATALOG, b)
        self.assertEqual(state(r, "SEC-005"), "unverified")
        self.assertIn("SEC-005", r["pending_blockers"])

    def test_declared_absence_is_reasoned_not_applicable(self):
        b = bundle(capability_state="absent")
        r = evaluate(CATALOG, b)
        row = next(x for x in r["controls"] if x["control_id"] == "SEC-005")
        self.assertEqual(row["state"], "not_applicable")
        self.assertEqual(row["applicability_basis"]["multi_tenant"]["basis"], "unit-test fixture")
        self.assertLess(r["domains"]["security"]["in_denominator"], 9)

    def test_absent_capability_with_evidence_conflict_rejected(self):
        b = bundle("verified", capability_state="absent")
        b["evidence"] = [evidence("SEC-005")]
        with self.assertRaises(ValueError):
            evaluate(CATALOG, b)

    def test_missing_capability_rejected(self):
        b = bundle()
        del b["capabilities"]["multi_tenant"]
        with self.assertRaises(ValidationError):
            evaluate(CATALOG, b)

    def test_revision_mismatch_rejected(self):
        b = bundle()
        b["evidence"] = [evidence("SEC-001")]
        b["evidence"][0]["revision"] = "b" * 40
        with self.assertRaises(ValueError):
            evaluate(CATALOG, b)

    def test_scope_mismatch_rejected(self):
        b = bundle()
        b["evidence"] = [evidence("SEC-005")]
        with self.assertRaises(ValueError):
            evaluate(CATALOG, b)

    def test_method_mismatch_rejected(self):
        b = bundle()
        b["evidence"] = [evidence("SEC-001")]
        b["evidence"][0]["kind"] = "operational_observation"
        with self.assertRaises(ValueError):
            evaluate(CATALOG, b)

    def test_unknown_control_version_rejected(self):
        b = bundle()
        b["evidence"] = [evidence("SEC-001")]
        b["evidence"][0]["control_version"] = 999
        with self.assertRaises(ValueError):
            evaluate(CATALOG, b)

    def test_duplicate_evidence_rejected(self):
        b = bundle()
        b["evidence"] = [evidence("SEC-001"), evidence("SEC-001")]
        with self.assertRaises(ValueError):
            evaluate(CATALOG, b)

    def test_synthetic_never_earns_actual_eligibility(self):
        b = fully_passed()
        b["synthetic"] = True
        r = evaluate(CATALOG, b)
        self.assertEqual(r["verdict"], "example_only")
        self.assertEqual(r["simulated_verdict"], "eligible_for_level_3_review")

    def test_duplicate_json_key_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "duplicate.json"
            path.write_text('{"key": 1, "key": 2}')
            with self.assertRaises(ValueError):
                read_json(path)

    def test_invalid_timestamp_rejected_without_optional_format_checker(self):
        for timestamp in ["not-a-time", "2026-02-30T20:00:00Z", "2026-12-30T20:00:00", "2026-12-30T20:00:00+01:99"]:
            b = bundle()
            b["assessed_at"] = timestamp
            with self.subTest(timestamp=timestamp), self.assertRaises((ValueError, ValidationError)):
                evaluate(CATALOG, b)

    def test_invalid_reference_url_rejected(self):
        c = copy.deepcopy(CATALOG)
        c["references"]["SSDF"] = "file:///etc/passwd"
        with self.assertRaises((ValueError, ValidationError)):
            validate_catalog(c)

    def test_cross_product_profiles(self):
        for slug, absent, applicable in [
            ("commerce-service", "SEC-009", "DATA-005"),
            ("workflow-service", "DATA-005", "SEC-009"),
        ]:
            with self.subTest(profile=slug):
                b = read_json(ROOT / "examples" / f"{slug}-evidence.json")
                r = evaluate(CATALOG, b)
                self.assertEqual(r["verdict"], "example_only")
                self.assertEqual(r["simulated_verdict"], "blocked")
                self.assertEqual(state(r, "DATA-006"), "failed")
                self.assertEqual(state(r, "REL-007"), "verified")
                self.assertEqual(state(r, absent), "not_applicable")
                self.assertNotEqual(state(r, applicable), "not_applicable")
                self.assertIn("DATA-006", r["failed_blockers"])
                self.assertIn("GOV-005", r["pending_blockers"])
                self.assertNotEqual(state(r, "GOV-002"), "not_applicable")

    def test_revised_control_rejects_old_evidence(self):
        b = bundle("verified")
        b["evidence"] = [evidence("SEC-005")]
        b["evidence"][0]["control_version"] = 1
        with self.assertRaisesRegex(ValueError, "unknown control or version"):
            evaluate(CATALOG, b)

    def test_unknown_external_write_capability_remains_unverified(self):
        b = bundle("verified")
        b["capabilities"]["external_writes"]["state"] = "unknown"
        r = evaluate(CATALOG, b)
        for control in ("REL-007", "REL-008", "GOV-002"):
            self.assertEqual(state(r, control), "unverified")
            self.assertIn(control, r["pending_blockers"])

    def test_small_non_agent_non_payment_scope_excludes_specific_controls(self):
        b = bundle(capability_state="absent")
        r = evaluate(CATALOG, b)
        for control in ("SEC-010", "DATA-006", "DATA-007", "REL-007", "REL-008", "GOV-005", "GOV-002", "DATA-005", "SEC-009"):
            self.assertEqual(state(r, control), "not_applicable")
        self.assertIn("DEP-005", r["pending_blockers"])

    def test_repeatable_report(self):
        b = fully_passed()
        self.assertEqual(evaluate(CATALOG, b), evaluate(CATALOG, copy.deepcopy(b)))


if __name__ == "__main__":
    unittest.main()
