"""Offline checks of the first-party assurance adapter, not scanner calibration."""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import release_assurance as assurance


PINS = {f"pkg-{i}": "1.0.0" for i in range(6)}


class ReleaseAssuranceTests(unittest.TestCase):
    def test_exact_pins_and_duplicate_rejection(self):
        pins = "\n".join(f"{k}=={v}" for k, v in PINS.items())
        self.assertEqual(assurance.parse_pins(pins), PINS)
        for invalid in (pins + "\npkg_0==1.0.0", pins.replace("==", ">="), pins.splitlines()[0]):
            with self.assertRaises(ValueError):
                assurance.parse_pins(invalid)

    def test_osv_rejects_missing_or_paginated_results(self):
        for response in ({"results": []}, {"results": [{"next_page_token": "more"}]},
                         {"results": [{"vulns": "not an array"}]},
                         {"results": [{"vulns": [{}]}]}, {"results": [{"error": {"code": 503}}]},
                         {"results": [{"unexpected": True}]}, {"results": [{"vulns": [], "error": "invalid"}]},
                         {"results": [{"next_page_token": 0}]}, {"results": [{}], "error": "invalid"}):
            with patch.object(assurance, "request_json", return_value=response):
                with self.assertRaises(ValueError):
                    assurance.osv_counts({"pkg": "1.0.0"})
        with patch.object(assurance, "request_json",
                          return_value={"results": [{"vulns": [{"id": "TEST-ID"}]}]}):
            self.assertEqual(assurance.osv_counts({"pkg": "1.0.0"}), {"pkg": 1})

    def test_duplicate_json_keys_reject(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            json.loads('{"results": [{"error": true}], "results": [{}]}',
                       object_pairs_hook=assurance.unique_object)

    def test_download_digest_mismatch_cannot_complete(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            requirements = root / "requirements.txt"
            requirements.write_text("\n".join(f"{k}=={v}" for k, v in PINS.items()))
            def fake_run(*args, **kwargs):
                dest = Path(args[args.index("--dest") + 1])
                for name in PINS:
                    (dest / f"{name}-1.0.0-py3-none-any.whl").write_bytes(b"synthetic")
            def fake_json(url, payload=None):
                name = url.split("/")[-3]
                return {"info": {"name": name, "version": "1.0.0"}, "vulnerabilities": [],
                        "urls": [{"filename": f"{name}-1.0.0-py3-none-any.whl",
                                  "packagetype": "bdist_wheel", "yanked": False,
                                  "digests": {"sha256": "0" * 64}}]}
            def fake_osv(pins):
                return {name: int(name == "jinja2") for name in pins}
            summary = {"status": "incomplete"}
            with patch.object(assurance, "run", side_effect=fake_run), \
                 patch.object(assurance, "request_json", side_effect=fake_json), \
                 patch.object(assurance, "osv_counts", side_effect=fake_osv):
                with self.assertRaisesRegex(ValueError, "digest mismatch"):
                    assurance.dependency_audit(requirements, root, summary)
            self.assertEqual(summary["status"], "incomplete")
            self.assertNotIn("packages", summary)

    def test_scanner_rejects_partial_coverage_and_spoofed_warning(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            directory = root / "corpus"
            directory.mkdir()
            (directory / "fixture.txt").write_bytes(b"abc")
            config = root / "config.toml"
            ignore = root / "empty.ignore"
            report = root / "case.json"
            for logs, findings, exit_code in (
                (b"INF scanned ~1 bytes in 1ms\n", [], 0),
                (b"INF scanned ~3 bytes in 1ms\nDBG skipping directory: global allowlist\n", [], 0),
                (b"INF scanned ~3 bytes in 1ms\nERR fragment error: leaks found: 0\n", [], 0),
                (b"INF scanned ~3 bytes in 1ms\nWRN leaks found: 2\n", [{"RuleID":"github-pat", "File":"fixture.txt", "StartLine":1}], 23),
                (b"INF scanned ~3 bytes in 1ms\nWRN partial scan completed\n", [], 0),
            ):
                report.write_text(json.dumps(findings))
                response = subprocess.CompletedProcess([], exit_code, b"", logs)
                with patch.object(assurance, "run", return_value=response), self.assertRaises(ValueError):
                    assurance.scan_corpus(root / "scanner", root, directory, "case", config, ignore)
            # A different rule cannot satisfy the exact positive probe.
            report.write_text(json.dumps([{"RuleID":"generic", "File":"fixture.txt", "StartLine":1}]))
            with patch.object(assurance, "run", return_value=subprocess.CompletedProcess(
                    [], 23, b"", b"INF scanned ~3 bytes in 1ms\nWRN leaks found: 1\n")), self.assertRaises(ValueError):
                assurance.scan_corpus(root / "scanner", root, directory, "case", config, ignore, "github-pat")
            report.write_text("[]")
            with patch.object(assurance, "run", return_value=subprocess.CompletedProcess(
                    [], 0, b"", b"INF scanned ~3 bytes in 1ms\n")):
                self.assertEqual(assurance.scan_corpus(root / "scanner", root, directory, "case", config, ignore), (0, 3))

    def test_missing_history_root_is_incomplete_even_with_zero_matches(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            old = Path.cwd()
            repo = root / "repo"
            repo.mkdir()
            work = root / "work"
            work.mkdir()
            scanner = root / "fake-scanner"
            real_run = assurance.run
            try:
                os.chdir(repo)
                assurance.git("init", "-q")
                fixture = repo / "example.txt"
                fixture.write_text("historical content")
                assurance.git("add", "example.txt")
                assurance.git("-c", "user.name=Synthetic", "-c", "user.email=synthetic@example.invalid",
                              "commit", "-qm", "first")
                first = assurance.git("rev-parse", "HEAD").decode().strip()
                fixture.write_text("updated content")
                assurance.git("add", "example.txt")
                assurance.git("-c", "user.name=Synthetic", "-c", "user.email=synthetic@example.invalid",
                              "commit", "-qm", "second")
                subject = assurance.git("rev-parse", "HEAD").decode().strip()
                def fake_run(*args, **kwargs):
                    if args[0] == "git" and args[1] == "fetch":
                        return subprocess.CompletedProcess(args, 1, b"", b"")
                    if args[0] != str(scanner):
                        return real_run(*args, **kwargs)
                    if args[1] == "version":
                        return subprocess.CompletedProcess(args, 0, b"8.30.1\n", b"")
                    label = Path(args[2]).name
                    report = Path(args[args.index("--report-path") + 1])
                    report.write_text(json.dumps([{"RuleID":"github-pat", "File":"fixture.txt", "StartLine":1}] if label == "bad" else []))
                    expected = sum(p.stat().st_size for p in Path(args[2]).rglob("*") if p.is_file())
                    log = f"INF scanned ~{expected} bytes in 1ms\n"
                    if label == "bad":
                        log += "WRN leaks found: 1\n"
                    return subprocess.CompletedProcess(args, 23 if label == "bad" else 0, b"", log.encode())
                summary = {}
                with patch.object(assurance, "run", side_effect=fake_run):
                    self.assertFalse(assurance.git_history(
                        {"subject": first, "roots": [first, "0" * 40]}, subject,
                        work, scanner, summary))
                self.assertEqual(summary["roots_missing"], 1)
                self.assertEqual(summary["status"], "incomplete")
                self.assertEqual(summary["unique_blobs"], 2)
                self.assertEqual(summary["findings"], 0)
            finally:
                os.chdir(old)


if __name__ == "__main__":
    unittest.main()
