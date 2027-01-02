"""Bounded release-assurance check for OpenReady itself, not a target scanner.

Run only in a disposable, authorized checkout. Raw scanner/API output and
downloaded files stay in temporary storage; only known fields and counts leave it.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path, PurePosixPath

SHA = re.compile(r"[0-9a-f]{40}")
SHA256 = re.compile(r"[0-9a-f]{64}")
PIN = re.compile(r"([A-Za-z0-9][A-Za-z0-9._-]*)==([A-Za-z0-9][A-Za-z0-9._+-]*)")
EXPECTED_PINS = 6
OSV = "https://api.osv.dev/v1/querybatch"
PUBLIC_REPOSITORY = "https://github.com/Marcoby-Dev-Ops/OpenReady.git"


class AssuranceError(ValueError):
    """A fixed, first-party safe diagnostic; never contain untrusted content."""


def require(condition, message):
    if not condition:
        raise AssuranceError(message)


def run(*args, cwd=None, check=True):
    result = subprocess.run(args, cwd=cwd, capture_output=True, check=False, timeout=180,
                            env={**os.environ, "GIT_NO_REPLACE_OBJECTS": "1"})
    if check:
        require(result.returncode == 0, "subprocess failed")
    return result


def git(*args):
    return run("git", *args).stdout


def is_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def request_json(url, payload=None):
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={"Accept": "application/json", "Content-Type": "application/json",
                 "User-Agent": "OpenReady-release-assurance/0.1"},
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        require(response.status == 200, "API status not successful")
        body = response.read(16 * 1024 * 1024 + 1)
        require(len(body) <= 16 * 1024 * 1024, "API response too large")
        return json.loads(body, object_pairs_hook=unique_object)


def parse_pins(text):
    pins = {}
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        match = PIN.fullmatch(line)
        require(match is not None, "requirements not exact version pins")
        name = re.sub(r"[-_.]+", "-", match[1]).lower()
        require(name not in pins, "duplicate package")
        pins[name] = match[2]
    require(len(pins) == EXPECTED_PINS, "unexpected dependency count; re-review scope")
    return pins


def scan_corpus(scanner, work, directory, label, config, ignore, expected_rule=None):
    expected_bytes = sum(file.stat().st_size for file in directory.rglob("*") if file.is_file())
    require(expected_bytes > 0, "empty scanner input")
    report = work / (label + ".json")
    proc = run(str(scanner), "dir", str(directory), "--config", str(config),
               "--gitleaks-ignore-path", str(ignore), "--ignore-gitleaks-allow",
               "--redact=100", "--no-banner", "--no-color", "--log-level=debug", "--exit-code=23", "--report-format=json",
               "--report-path", str(report), "--max-target-megabytes=0",
               "--max-decode-depth=5", "--max-archive-depth=0", "--timeout=120",
               cwd=work, check=False)
    require(proc.returncode in (0, 23) and report.is_file(), "scanner failed or no report")
    # The pinned scanner may log fragment errors without failing the entire
    # directory scan. Require a positive byte-count summary and reject partial
    # scans or error/warning messages other than its findings count.
    logs = (proc.stdout + proc.stderr).decode("utf-8", errors="replace")
    summaries = re.findall(r"scanned ~([0-9]+) bytes", logs)
    require(len(summaries) == 1 and int(summaries[0]) == expected_bytes,
            "scanner byte coverage mismatch")
    # Exclude fragment-level errors that Gitleaks may log and continue
    # past. Permit only its exact standard findings-count warning.
    finding_warnings = []
    for line in logs.splitlines():
        if re.search(r"skipping (?:(?:file|directory): global allowlist|binary file|archive)|partial scan", line, re.I):
            raise AssuranceError("scanner reported skipped input")
        if re.match(r"^(?:\d{1,2}:\d{2}(?::\d{2})?(?:AM|PM)?\s+)?(?:ERR|FTL|WRN|ERROR|FATAL|WARN)\b", line):
            warning = re.fullmatch(r"(?:\d{1,2}:\d{2}(?::\d{2})?(?:AM|PM)?\s+)?WRN leaks found: ([0-9]+)", line)
            require(warning is not None, "scanner reported a diagnostic error or warning")
            finding_warnings.append(int(warning[1]))
    matches = json.loads(report.read_text())
    require(isinstance(matches, list) and all(isinstance(m, dict) and
            isinstance(m.get("RuleID"), str) and m["RuleID"] and
            isinstance(m.get("File"), str) and m["File"] and
            type(m.get("StartLine")) is int and m["StartLine"] >= 1
            for m in matches), "invalid scanner report")
    if expected_rule:
        require(any(m["RuleID"] == expected_rule and Path(m["File"]).name == "fixture.txt"
                    and m["StartLine"] == 1 for m in matches), "expected synthetic rule not detected")
    require((proc.returncode == 23) == bool(matches), "scanner exit/report mismatch")
    require(finding_warnings == ([len(matches)] if matches else []), "scanner warning/report mismatch")
    return len(matches), int(summaries[0])


def git_history(manifest, subject, work, scanner, result):
    roots = manifest["roots"]
    require(isinstance(roots, list) and len(roots) >= 1 and
            all(is_sha(s) for s in roots) and len(set(roots)) == len(roots) and
            manifest["subject"] in roots, "invalid root manifest")
    require(is_sha(subject), "invalid tested revision")
    require(git("rev-parse", "HEAD").decode().strip() == subject, "candidate revision mismatch")
    require(git("rev-parse", "--is-shallow-repository").decode().strip() == "false",
            "incomplete shallow repository")
    # Include the actual candidate and previously enumerated GitHub-visible roots.
    # Ref identity comes from the manifest and the actual GitHub event revision;
    # an absent historical commit is an explicit incomplete scope, not a pass.
    roots = sorted(set(roots + [subject]))
    available = []
    for revision in roots:
        if run("git", "cat-file", "-e", revision + "^{commit}", check=False).returncode:
            run("git", "fetch", "--no-tags", PUBLIC_REPOSITORY, revision, check=False)
        if not run("git", "cat-file", "-e", revision + "^{commit}", check=False).returncode:
            available.append(revision)
    result.update(root_count=len(roots), roots_available=len(available),
                  roots_missing=len(roots) - len(available))
    require(subject in available and available, "tested revision unavailable")
    # Enumerate full trees, not only diff patches. Materialize each unique blob/path
    # pair as regular bytes, even if its Git entry is a symlink. No archive extraction
    # from the repository, no checkout of old code, no target execution.
    commits = git("rev-list", *available).decode().splitlines()
    require(commits and all(is_sha(s) for s in commits), "empty or invalid history")
    trees = set()
    corpus = work / "history"
    corpus.mkdir()
    messages = corpus / "commit-messages"
    messages.mkdir()
    message_bytes = 0
    for commit in commits:
        raw = git("cat-file", "commit", commit)
        header, sep, body = raw.partition(b"\n\n")
        require(bool(sep), "invalid commit object")
        first = header.splitlines()[0]
        require(first.startswith(b"tree "), "invalid commit tree")
        tree = first[5:].decode()
        require(is_sha(tree), "invalid tree")
        trees.add(tree)
        body.decode("utf-8", errors="strict")
        require(b"\0" not in body, "binary commit message unsupported")
        (messages / (commit + ".txt")).write_bytes(body)
        message_bytes += len(body)
    paths = set()
    blobs = set()
    total_bytes = 0
    for tree in sorted(trees):
        for entry in git("ls-tree", "-r", "-z", tree).split(b"\0"):
            if not entry:
                continue
            meta, name = entry.split(b"\t", 1)
            mode, kind, blob = meta.decode().split()
            require(kind == "blob" and mode in ("100644", "100755", "120000"),
                    "unsupported tree entry (submodule or special object)")
            require(is_sha(blob), "invalid blob identity")
            path = PurePosixPath(name.decode("utf-8", errors="strict"))
            require(not path.is_absolute() and all(p not in ("", ".", "..", ".git")
                    for p in name.decode().split("/")), "unsafe tree path")
            pair = (blob, str(path))
            if pair in paths:
                continue
            paths.add(pair)
            blobs.add(blob)
            data = git("cat-file", "blob", blob)
            data.decode("utf-8", errors="strict")
            require(b"\0" not in data, "binary historical blob unsupported")
            expected = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
            require(expected == blob, "blob identity mismatch")
            target = corpus / "blobs" / blob / str(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            total_bytes += len(data)
    require(paths and blobs and total_bytes, "empty secret-scan corpus")
    result.update(commits=len(commits), trees=len(trees), unique_blobs=len(blobs),
                  blob_paths=len(paths), blob_bytes=total_bytes, commit_message_bytes=message_bytes)
    config = work / "gitleaks.toml"
    config.write_text("[extend]\nuseDefault = true\n", encoding="utf-8")
    ignore = work / "empty.ignore"
    ignore.touch()
    # Generate non-real known-bad and known-good files in separate scratch dirs.
    # Keep the fixture out of Git history. Never disclose the generated token.
    bad = work / "bad"
    good = work / "good"
    bad.mkdir()
    good.mkdir()
    token = "gh" + "p_" + "1aB2cD3eF4gH5iJ6kL7mN8oP9qR0sT1uV2wX"
    (bad / "fixture.txt").write_text("synthetic_token=" + token + "\n")
    (good / "fixture.txt").write_text("synthetic note without credentials\n")

    require(run(str(scanner), "version").stdout.decode().strip() == "8.30.1",
            "unexpected scanner version")
    bad_count, _ = scan_corpus(scanner, work, bad, "known-bad", config, ignore, expected_rule="github-pat")
    good_count, _ = scan_corpus(scanner, work, good, "known-good", config, ignore)
    result.update(known_bad_findings=bad_count, known_good_findings=good_count)
    require(bad_count > 0 and good_count == 0, "scanner fixture validation failed")
    count, scanned_bytes = scan_corpus(scanner, work, corpus, "history", config, ignore)
    result.update(findings=count, scanner_reported_bytes=scanned_bytes)
    result["status"] = "findings" if count else "incomplete" if result["roots_missing"] else "no_matches"
    return result["status"] == "no_matches"


def osv_counts(pins):
    items = list(pins.items())
    queries = [{"package": {"ecosystem": "PyPI", "name": name}, "version": version}
               for name, version in items]
    answer = request_json(OSV, {"queries": queries})
    require(isinstance(answer, dict) and set(answer) == {"results"} and isinstance(answer.get("results"), list) and
            len(answer["results"]) == len(items), "invalid OSV result cardinality")
    counts = {}
    for (name, version), res in zip(items, answer["results"]):
        require(isinstance(res, dict) and set(res) <= {"vulns", "next_page_token"} and
                ("next_page_token" not in res or res["next_page_token"] == ""),
                "invalid, incomplete or paginated OSV result")
        vulns = res.get("vulns", [])
        require(isinstance(vulns, list) and all(isinstance(v, dict) and
                isinstance(v.get("id"), str) and v["id"] and set(v) <= {"id", "modified"}
                for v in vulns), "invalid OSV items")
        counts[name] = len({v["id"] for v in vulns})
    return counts


def dependency_audit(requirements, work, result):
    pins = parse_pins(requirements.read_text())
    # The OSV official quickstart uses this known vulnerable historical version.
    probe = osv_counts({"jinja2": "2.4.1"})
    require(probe["jinja2"] > 0, "OSV known-vulnerable probe did not return findings")
    osv = osv_counts(pins)
    result["osv_known_vulnerable_probe"] = True
    result["osv_counts"] = osv
    wheels = work / "wheels"
    wheels.mkdir()
    # Download wheels only. Do not install/execute package content or resolve new
    # dependencies. Exact direct+transitive pins are the entire declared scope.
    run(sys.executable, "-m", "pip", "--isolated", "download", "--disable-pip-version-check",
        "--index-url", "https://pypi.org/simple", "--no-cache-dir", "--no-deps", "--only-binary=:all:",
        "--dest", str(wheels), *(f"{name}=={version}" for name, version in sorted(pins.items())))
    found = {p.name: p for p in wheels.iterdir() if p.is_file()}
    require(len(found) == len(pins) and all(name.endswith(".whl") for name in found),
            "wheel count mismatch")
    rows = []
    for name, version in sorted(pins.items()):
        data = request_json(f"https://pypi.org/pypi/{name}/{version}/json")
        info = data.get("info", {})
        normalize = lambda n: re.sub(r"[-_.]+", "-", n).lower()
        require(isinstance(info.get("name"), str) and normalize(info["name"]) == name and
                info.get("version") == version, "PyPI release identity mismatch")
        vulnerabilities = data.get("vulnerabilities")
        require(isinstance(vulnerabilities, list) and
                all(isinstance(v, dict) and isinstance(v.get("id"), str) and v["id"]
                    for v in vulnerabilities), "invalid PyPI advisory response")
        files = data.get("urls")
        require(isinstance(files, list), "invalid release file inventory")
        matches = [item for item in files if item.get("filename") in found]
        require(len(matches) == 1, "selected wheel not uniquely listed by index")
        item = matches[0]
        filename = item["filename"]
        require(re.fullmatch(r"[A-Za-z0-9_.+-]+\.whl", filename) is not None, "unexpected wheel filename")
        expected = item.get("digests", {}).get("sha256")
        require(isinstance(expected, str) and SHA256.fullmatch(expected) and
                item.get("packagetype") == "bdist_wheel" and item.get("yanked") is False,
                "invalid hash, package type or yanked wheel")
        actual = digest(found.pop(filename).read_bytes())
        require(actual == expected, "downloaded wheel digest mismatch")
        # Attestation presence is not cryptographic verification. No raw response
        # or publisher identity is written to public output.
        provenance = "unavailable"
        try:
            attestation = request_json(f"https://pypi.org/integrity/{name}/{version}/{filename}/provenance")
            bundles = attestation.get("attestation_bundles")
            require(isinstance(bundles, list) and bundles and all(
                isinstance(b, dict) and isinstance(b.get("attestations"), list) and
                b["attestations"] and all(isinstance(a, dict) and
                    isinstance(a.get("envelope"), dict) and
                    isinstance(a["envelope"].get("signature"), str) and a["envelope"]["signature"] and
                    isinstance(a["envelope"].get("statement"), str) and a["envelope"]["statement"]
                    for a in b["attestations"]) for b in bundles), "invalid provenance object")
            provenance = "present_not_verified"
        except urllib.error.HTTPError as e:
            if e.code == 404:
                provenance = "not_present"
            else:
                raise
        rows.append({"package": name, "version": version, "wheel": filename, "sha256": actual,
                     "pypi_advisories": len({v["id"] for v in vulnerabilities}),
                     "osv_advisories": osv[name], "provenance": provenance})
    require(not found and len(rows) == len(pins), "incomplete package coverage")
    result["packages"] = rows
    result["status"] = "findings" if any(r["pypi_advisories"] or r["osv_advisories"] for r in rows) else "no_known_advisories"
    return result["status"] == "no_known_advisories"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--subject", required=True)
    parser.add_argument("--scanner", required=True, type=Path)
    parser.add_argument("--requirements", default=Path("requirements-dev.txt"), type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    summary = {"subject": args.subject, "scanner": "Gitleaks 8.30.1",
               "history": {"status": "incomplete"}, "dependencies": {"status": "incomplete"}}
    with tempfile.TemporaryDirectory(prefix="openready-assurance-") as temp:
        work = Path(temp)
        for key, call in (
            ("history", lambda: git_history(json.loads(args.manifest.read_text()), args.subject,
                                            work, args.scanner.resolve(), summary["history"])),
            ("dependencies", lambda: dependency_audit(args.requirements.resolve(), work, summary["dependencies"])),
        ):
            try:
                call()
            except Exception as e:
                # Deliberately do not serialize exception text, raw report, network
                # body, path or subprocess output into public logs or artifacts.
                summary[key]["status"] = "incomplete"
                summary[key]["error_type"] = type(e).__name__
                if isinstance(e, AssuranceError):
                    summary[key]["error"] = str(e)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0 if (summary["history"]["status"] == "no_matches" and
                 summary["dependencies"]["status"] == "no_known_advisories") else 1


if __name__ == "__main__":
    sys.exit(main())
