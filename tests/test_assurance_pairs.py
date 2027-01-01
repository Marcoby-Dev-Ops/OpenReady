import copy
import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from examples import assurance_pairs
from examples.assurance_pairs import EXPECTED_FAILURES, make_evidence, run_checks
from tools.evaluate import ROOT, evaluate, read_json

CATALOG = read_json(ROOT / "controls" / "catalog.json")
INSTANT = "2027-01-01T18:00:00Z"
EXPECTED_BAD = {
    "SEC-005": {"foreign-owner-read", "foreign-tenant-read", "derived-count"},
    "REL-007": {"repeated-operation", "changed-payload"},
    "DEP-005": {"swapped-artifact", "wrong-revision"},
}


class AssurancePairsTests(unittest.TestCase):
    def test_same_cases_detect_seeded_defects_and_good_variant(self):
        bad, good = run_checks("bad"), run_checks("good")
        self.assertEqual([(r["control"], r["scenario"], r["expected"]) for r in bad],
                         [(r["control"], r["scenario"], r["expected"]) for r in good])
        self.assertEqual(len(bad), 12)
        self.assertEqual(EXPECTED_FAILURES, EXPECTED_BAD)
        self.assertEqual({(r["control"], r["scenario"]) for r in bad if not r["passed"]},
                         {(cid, scenario) for cid, names in EXPECTED_BAD.items() for scenario in names})
        self.assertEqual(sum(not r["passed"] for r in bad), 7)
        self.assertTrue(all(r["passed"] for r in good))

    def test_partial_good_observations_never_verify_and_bad_blocks_simulation(self):
        for variant, simulated, expected_state in (
            ("bad", "blocked", "failed"), ("good", "insufficient_evidence", "observed"),
        ):
            with self.subTest(variant=variant):
                bundle = make_evidence(variant, INSTANT)
                report = evaluate(CATALOG, bundle)
                self.assertEqual(report["verdict"], "example_only")
                self.assertEqual(report["simulated_verdict"], simulated)
                self.assertEqual(report["verified_evidence_score"], 0)
                states = {row["control_id"]: row["state"] for row in report["controls"]}
                self.assertEqual({states[cid] for cid in EXPECTED_BAD}, {expected_state})
                self.assertEqual(set(report["failed_blockers"]), set(EXPECTED_BAD) if variant == "bad" else set())

    def test_uninspected_profile_stays_unknown(self):
        bundle = make_evidence("ambiguous", INSTANT)
        report = evaluate(CATALOG, bundle)
        self.assertTrue(all(row["state"] == "unknown" for row in bundle["capabilities"].values()))
        self.assertEqual(bundle["evidence"], [])
        self.assertEqual(report["verdict"], "example_only")
        self.assertEqual(report["simulated_verdict"], "insufficient_evidence")
        self.assertEqual(report["state_counts"], {"unverified": len(CATALOG["controls"])})

    def test_invalid_transcript_is_not_adjudicated(self):
        rows = run_checks("bad")
        for broken in (rows[:-1], rows + rows[:1]):
            with self.assertRaises(ValueError):
                make_evidence("bad", INSTANT, broken)
        wrong = copy.deepcopy(rows)
        wrong[0]["passed"] = not wrong[0]["passed"]
        with self.assertRaises(ValueError):
            make_evidence("bad", INSTANT, wrong)
        wrong = copy.deepcopy(rows)
        wrong[0]["actual"] = "unexpected-value"
        wrong[0]["passed"] = False
        with self.assertRaises(ValueError):
            make_evidence("bad", INSTANT, wrong)

    def test_ground_truth_changes_with_same_failure_set_are_rejected(self):
        bad = run_checks("bad")
        bad[1]["expected"] = "arbitrary-other-owner"
        self.assertFalse(bad[1]["passed"])
        with self.assertRaisesRegex(ValueError, "ground-truth expectation changed"):
            make_evidence("bad", INSTANT, bad)
        good = run_checks("good")
        good[0]["actual"] = good[0]["expected"] = "bogus-read"
        self.assertTrue(good[0]["passed"])
        with self.assertRaisesRegex(ValueError, "ground-truth expectation changed"):
            make_evidence("good", INSTANT, good)
        # Python considers True == 1, but different JSON ground truth is not equal.
        good = run_checks("good")
        good[4]["actual"] = good[4]["expected"] = True
        with self.assertRaisesRegex(ValueError, "ground-truth expectation changed"):
            make_evidence("good", INSTANT, good)

    def test_changed_catalog_version_requires_fresh_fixture_adjudication(self):
        for control in ("SEC-005", "REL-007", "DEP-005"):
            changed = copy.deepcopy(CATALOG)
            next(row for row in changed["controls"] if row["id"] == control)["version"] += 1
            with self.subTest(control=control), patch.object(assurance_pairs, "read_json", return_value=changed):
                with self.assertRaisesRegex(ValueError, "fixture control version changed"):
                    make_evidence("good", INSTANT)
        known = {e["control_id"]: e["control_version"] for e in make_evidence("good", INSTANT)["evidence"]}
        self.assertEqual(known, {"SEC-005": 3, "REL-007": 1, "DEP-005": 1})

    def test_cli_exit_codes_and_deterministic_evidence(self):
        cli = [sys.executable, "-m", "examples.assurance_pairs"]
        for variant, expected_exit in (("bad", 1), ("good", 0), ("ambiguous", 0)):
            with self.subTest(variant=variant):
                transcript = subprocess.run([*cli, variant], cwd=ROOT, capture_output=True, text=True, check=False)
                self.assertEqual(transcript.returncode, expected_exit, transcript.stderr)
                self.assertEqual(json.loads(transcript.stdout)["verdict"], "example_only")
                first = subprocess.check_output([*cli, variant, "--evidence"], cwd=ROOT)
                second = subprocess.check_output([*cli, variant, "--evidence"], cwd=ROOT)
                self.assertEqual(first, second)
                self.assertTrue(json.loads(first)["synthetic"])


if __name__ == "__main__":
    unittest.main()
