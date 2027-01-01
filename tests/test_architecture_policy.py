"""Synthetic adjudication fixtures: policy behavior, not architecture detection."""
import unittest

from tools.evaluate import ROOT, evaluate, read_json

CATALOG = read_json(ROOT / "controls" / "catalog.json")
CONTROL_IDS = {"ARCH-004", "ARCH-005", "ARCH-006", "ARCH-007", "ARCH-008", "MAIN-004"}
TIME = "2026-12-31T00:00:00Z"


def make_bundle(profile, capabilities, outcomes):
    revision = "a" * 40
    return {
        "framework_version": CATALOG["version"],
        "subject": {"repository": "synthetic/" + profile, "revision": revision},
        "assessment_scope": "repository",
        "assessed_at": TIME,
        "profile_label": profile,
        "synthetic": True,
        "capabilities": {
            key: {"state": "present" if key in capabilities else "absent", "basis": "fictional test profile"}
            for key in CATALOG["capabilities"]
        },
        "evidence": [
            {
                "id": cid + "-example",
                "control_id": cid,
                "control_version": 1,
                "revision": revision,
                "scope": "repository",
                "kind": "source_review",
                "environment": "synthetic policy fixture",
                "locator": "fixture://simulated/" + cid,
                "assertion": "Pre-adjudicated fictional outcome; no real code or evidence.",
                "outcome": outcome,
                "limitations": ["Policy test only; no detector or real project."],
                "observed_at": TIME,
                "valid_until": TIME,
                "freshness_basis": "Synthetic design adjudication fixture, valid only at the assessment instant."
            }
            for cid, outcome in outcomes.items()
        ]
    }


class ArchitecturePolicyTests(unittest.TestCase):
    def test_same_design_controls_for_different_capability_profiles(self):
        good = {cid: "pass" for cid in sorted(CONTROL_IDS)}
        for label, caps in (
            ("static-site", set()),
            ("transactional-service", {"http_api", "authentication", "persistent_data", "payments", "runtime_service"}),
            ("distributed-worker", {"http_api", "persistent_data", "async_jobs", "runtime_service", "external_writes"}),
        ):
            with self.subTest(label=label):
                report = evaluate(CATALOG, make_bundle(label, caps, good))
                self.assertEqual(report["verdict"], "example_only")
                self.assertEqual(report["simulated_verdict"], "insufficient_evidence")
                self.assertEqual({row["control_id"]: row["state"] for row in report["controls"] if row["control_id"] in CONTROL_IDS},
                                 {cid: "verified" for cid in CONTROL_IDS})

    def test_confirmed_defect_and_inconclusive_signal_are_distinct(self):
        for label, caps in (
            ("static-site", set()),
            ("distributed-worker", {"http_api", "persistent_data", "async_jobs", "runtime_service"}),
        ):
            with self.subTest(label=label):
                report = evaluate(CATALOG, make_bundle(label, caps, {"ARCH-005": "fail", "ARCH-006": "inconclusive", "MAIN-004": "observed"}))
                states = {row["control_id"]: row["state"] for row in report["controls"]}
                self.assertEqual(states["ARCH-005"], "failed")
                self.assertEqual(states["ARCH-006"], "unverified")
                self.assertEqual(states["MAIN-004"], "observed")
                self.assertEqual(states["ARCH-004"], "unverified")
                self.assertNotIn("ARCH-005", report["failed_blockers"])

    def test_design_controls_do_not_replace_behavior_or_operational_evidence(self):
        good = {cid: "pass" for cid in sorted(CONTROL_IDS)}
        report = evaluate(CATALOG, make_bundle("runtime", {"persistent_data", "runtime_service"}, good))
        states = {row["control_id"]: row["state"] for row in report["controls"]}
        for cid in ("PERF-001", "DATA-003", "OBS-001"):
            self.assertEqual(states[cid], "unverified")
        self.assertEqual(report["simulated_verdict"], "insufficient_evidence")

    def test_stale_design_evidence_cannot_verify(self):
        bundle = make_bundle("static-site", set(), {"ARCH-004": "pass"})
        bundle["assessed_at"] = "2026-12-31T00:00:01Z"
        report = evaluate(CATALOG, bundle)
        row = next(r for r in report["controls"] if r["control_id"] == "ARCH-004")
        self.assertEqual(row["state"], "unverified")
        self.assertEqual(row["evidence_freshness"], {"ARCH-004-example": "stale"})
