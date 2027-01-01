import copy
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import unittest
from unittest.mock import patch

from jsonschema import ValidationError

from tools.evaluate import ROOT, evaluate, read_json
from tools.new_assessment import new_bundle

CATALOG = read_json(ROOT / "controls" / "catalog.json")
TIME = "2026-12-31T00:00:00Z"
ARGS = dict(
    repository="synthetic/unit-test", revision="a" * 40,
    profile_label="Fictional fixture", assessed_at=TIME,
)
FIXTURE = ROOT / "examples" / "lifecycle-demo" / "reproduce.py"
SPEC = importlib.util.spec_from_file_location("lifecycle_reproduce", FIXTURE)
DEMO = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DEMO)


class StarterToolkitTests(unittest.TestCase):
    def test_project_brief_lists_every_catalog_capability_once(self):
        brief = (ROOT / "templates" / "project-brief.md").read_text(encoding="utf-8")
        table_caps = re.findall(r"^\| ([a-z_]+) \| unknown \|", brief, flags=re.MULTILINE)
        self.assertCountEqual(table_caps, CATALOG["capabilities"])

    def test_blank_bundle_is_valid_unknown_and_never_verified(self):
        bundle = new_bundle(CATALOG, **ARGS)
        self.assertFalse(bundle["synthetic"])
        self.assertEqual(bundle["assessment_scope"], "repository")
        self.assertEqual(bundle["evidence"], [])
        self.assertEqual(set(bundle["capabilities"]), set(CATALOG["capabilities"]))
        self.assertTrue(all(c["state"] == "unknown" and c["basis"] for c in bundle["capabilities"].values()))
        report = evaluate(CATALOG, bundle)
        self.assertEqual(report["verdict"], "insufficient_evidence")
        self.assertEqual(report["state_counts"], {"unverified": len(CATALOG["controls"])})

    def test_declaring_operational_scope_does_not_confer_eligibility(self):
        bundle = new_bundle(CATALOG, **ARGS, scope="operational", synthetic=True)
        report = evaluate(CATALOG, bundle)
        self.assertEqual(report["verdict"], "example_only")
        self.assertEqual(report["simulated_verdict"], "insufficient_evidence")

    def test_invalid_bundle_metadata_rejected(self):
        for field, value in (
            ("revision", "not-a-revision"), ("repository", " "), ("profile_label", " "),
            ("assessed_at", "2026-12-31T00:00:00"), ("assessed_at", ""),
            ("scope", "not-a-scope"),
        ):
            params = {**ARGS, field: value}
            with self.subTest(field=field, value=value), self.assertRaises((ValidationError, ValueError)):
                new_bundle(CATALOG, **params)

    def test_cli_outputs_only_bundle_and_is_repeatable_with_fixed_timestamp(self):
        command = [
            sys.executable, str(ROOT / "tools" / "new_assessment.py"),
            "--repository", ARGS["repository"], "--revision", ARGS["revision"],
            "--profile", ARGS["profile_label"], "--assessed-at", TIME, "--synthetic",
        ]
        first = subprocess.run(command, check=True, capture_output=True, text=True)
        second = subprocess.run(command, check=True, capture_output=True, text=True)
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(json.loads(first.stdout), new_bundle(CATALOG, **ARGS, synthetic=True))
        command[command.index("--revision") + 1] = "bad"
        invalid = subprocess.run(command, check=False, capture_output=True, text=True)
        self.assertEqual(invalid.returncode, 2)
        self.assertFalse(invalid.stdout)

    @unittest.skipUnless(shutil.which("node"), "Node.js required for executable fixture; run the exercise explicitly")
    def test_fixture_same_checks_detect_defect_and_confirm_corrected_behavior(self):
        bad = DEMO.collect("bad", TIME)
        good = DEMO.collect("good", TIME)
        self.assertEqual(DEMO.collect("good", TIME), good)
        self.assertNotEqual(bad["subject"]["revision"], good["subject"]["revision"])
        for bundle, simulated, state in ((bad, "blocked", "failed"), (good, "insufficient_evidence", "verified")):
            report = evaluate(CATALOG, bundle)
            self.assertEqual(report["verdict"], "example_only")
            self.assertEqual(report["simulated_verdict"], simulated)
            result = next(r for r in report["controls"] if r["control_id"] == "DATA-006")
            self.assertEqual(result["state"], state)
            self.assertEqual(len(bundle["evidence"]), 1)
            self.assertEqual(bundle["assessment_scope"], "verified")
            self.assertTrue(bundle["synthetic"])
            self.assertEqual(result["evidence_freshness"], {bundle["evidence"][0]["id"]: "current"})
            self.assertEqual(bundle["evidence"][0]["observed_at"], TIME)
            self.assertEqual(bundle["evidence"][0]["valid_until"], TIME)

    @unittest.skipUnless(shutil.which("node"), "Node.js required for executable fixture")
    def test_fixture_rejects_shifted_expectation_with_same_result_status(self):
        bad = subprocess.run(["node", str(DEMO.HERE / "check.mjs"), "bad"], capture_output=True, text=True)
        transcript = json.loads(bad.stdout)
        row = next(row for row in transcript["results"] if not row["passed"])
        row["expected"] = {"state": "arbitrary-other-state", "version": 999}
        self.assertFalse(row["passed"])
        tampered = subprocess.CompletedProcess([], 1, stdout=json.dumps(transcript), stderr="")
        with patch.object(DEMO.subprocess, "run", return_value=tampered):
            with self.assertRaisesRegex(ValueError, "ground-truth expectation changed"):
                DEMO.collect("bad", TIME)

    @unittest.skipUnless(shutil.which("node"), "Node.js required for executable fixture")
    def test_fixture_rejects_changed_control_version(self):
        changed = copy.deepcopy(CATALOG)
        next(row for row in changed["controls"] if row["id"] == "DATA-006")["version"] += 1
        with patch.object(DEMO, "read_json", return_value=changed):
            with self.assertRaisesRegex(ValueError, "fixture control version changed"):
                DEMO.collect("good", TIME)
        self.assertEqual(DEMO.collect("good", TIME)["evidence"][0]["control_version"], 1)

    def test_fixture_rejects_unexpected_execution_instead_of_claiming_evidence(self):
        unexpected = subprocess.CompletedProcess([], 1, stdout='{"variant":"bad","results":[]}', stderr="")
        with patch.object(DEMO.subprocess, "run", return_value=unexpected):
            with self.assertRaises(ValueError):
                DEMO.collect("bad", TIME)


if __name__ == "__main__":
    unittest.main()
