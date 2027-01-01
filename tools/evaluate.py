"""Draft reference evaluator. Validates and aggregates adjudicated evidence only."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT = Path(__file__).resolve().parents[1]
SCOPES = {"repository": 0, "verified": 1, "operational": 2}
TIMESTAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?(?:Z|[+-]\d{2}:\d{2})$")
KINDS = {
    "repository": {"source_review", "static_scan"},
    "verified": {"behavioral_test"},
    "operational": {"operational_observation"},
}


def read_json(path):
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result

    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def validate_schema(value, name):
    schema = read_json(ROOT / "schemas" / name)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(value)


def validate_catalog(catalog):
    validate_schema(catalog, "control-catalog.schema.json")
    if sum(catalog["domains"].values()) != 100:
        raise ValueError("domain weights must total 100")
    for name, url in catalog["references"].items():
        parsed = urlsplit(url)
        if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
            raise ValueError(f"{name}: reference must be an HTTPS URL without credentials")
    controls = catalog["controls"]
    if len({c["id"] for c in controls}) != len(controls):
        raise ValueError("duplicate control ID")
    if {c["domain"] for c in controls} != set(catalog["domains"]):
        raise ValueError("every weighted domain must contain controls")
    for c in controls:
        if c["severity"] == "critical" and not c["blocking"]:
            raise ValueError(f"{c['id']}: critical control must be blocking")
    return {c["id"]: c for c in controls}


def applicability(control, capabilities):
    rule = control["applies_when"]
    needed = rule["all_of"]
    alternatives = rule.get("any_of", [])
    absent = [key for key in needed if capabilities[key]["state"] == "absent"]
    unknown = [key for key in needed if capabilities[key]["state"] == "unknown"]
    alternative_states = [capabilities[key]["state"] for key in alternatives]
    if absent:
        return "not_applicable", absent
    if alternatives and all(state == "absent" for state in alternative_states):
        return "not_applicable", alternatives
    if "unknown" in alternative_states:
        # Even if another alternative is present, a material ownership surface
        # remains unresolved. Do not award verification for only known paths.
        unknown.extend(alternatives)
    if unknown:
        return "unresolved", list(dict.fromkeys(unknown))
    return "applicable", []


def digest(value):
    canonical = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def parse_timestamp(timestamp, label):
    if not TIMESTAMP.fullmatch(timestamp):
        raise ValueError(f"{label} must be an ISO 8601 timestamp with explicit timezone")
    try:
        parsed = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        if timestamp[-1] != "Z" and (int(timestamp[-2:]) > 59 or int(timestamp[-5:-3]) > 23):
            raise ValueError("invalid offset")
        return parsed
    except ValueError as error:
        raise ValueError(f"{label} has an invalid date, time or timezone") from error


def evidence_freshness(evidence, assessed_at):
    if "observed_at" not in evidence:
        return "missing"
    observed_at = parse_timestamp(evidence["observed_at"], f"{evidence['id']}: observed_at")
    valid_until = parse_timestamp(evidence["valid_until"], f"{evidence['id']}: valid_until")
    if observed_at > assessed_at:
        raise ValueError(f"{evidence['id']}: observation is after assessment")
    if valid_until < observed_at:
        raise ValueError(f"{evidence['id']}: validity ends before observation")
    return "stale" if assessed_at > valid_until else "current"


def evaluate(catalog, bundle):
    by_id = validate_catalog(catalog)
    validate_schema(bundle, "evidence-bundle.schema.json")
    assessed_at = parse_timestamp(bundle["assessed_at"], "assessed_at")
    if bundle["framework_version"] != catalog["version"]:
        raise ValueError("framework version mismatch")
    capabilities = dict(bundle["capabilities"])
    # Older draft bundles did not declare the new user ownership capability.
    # Preserve the input digest and treat the missing declaration as unknown.
    capabilities.setdefault("user_scoped_data", {
        "state": "unknown",
        "basis": "Missing from legacy draft bundle; explicit discovery required.",
    })
    evidence_by_control = defaultdict(list)
    freshness = {}
    seen = set()
    for e in bundle["evidence"]:
        if e["id"] in seen:
            raise ValueError(f"duplicate evidence ID: {e['id']}")
        seen.add(e["id"])
        control = by_id.get(e["control_id"])
        if not control:
            raise ValueError(f"{e['id']}: unknown control {e['control_id']}")
        if e["control_version"] < control["version"]:
            raise ValueError(f"{e['id']}: superseded control version {e['control_version']} for {control['id']}; current version {control['version']} requires re-adjudication")
        if e["control_version"] > control["version"]:
            raise ValueError(f"{e['id']}: unsupported newer control version {e['control_version']} for {control['id']}; current version {control['version']}")
        if e["revision"] != bundle["subject"]["revision"]:
            raise ValueError(f"{e['id']}: evidence revision mismatch")
        if SCOPES[e["scope"]] > SCOPES[bundle["assessment_scope"]]:
            raise ValueError(f"{e['id']}: evidence exceeds assessment scope")
        if e["kind"] not in KINDS[e["scope"]]:
            raise ValueError(f"{e['id']}: evidence method does not match scope")
        if applicability(control, capabilities)[0] == "not_applicable":
            raise ValueError(f"{e['id']}: evidence conflicts with declared non-applicability")
        freshness[e["id"]] = evidence_freshness(e, assessed_at)
        evidence_by_control[control["id"]].append(e)

    results = []
    for c in catalog["controls"]:
        applicable, reasons = applicability(c, capabilities)
        evidence = evidence_by_control[c["id"]]
        current_evidence = [e for e in evidence if freshness[e["id"]] == "current"]
        if applicable == "not_applicable":
            state = "not_applicable"
        elif any(e["outcome"] == "fail" for e in evidence):
            # A confirmed deficiency is not erased by a passing observation.
            state = "failed"
        elif applicable == "unresolved":
            state = "unverified"
        elif any(e["outcome"] == "pass" and SCOPES[e["scope"]] >= SCOPES[c["minimum_scope"]] for e in current_evidence):
            state = "verified"
        elif any(e["outcome"] in ("pass", "observed") for e in current_evidence):
            state = "observed"
        else:
            state = "unverified"
        results.append({
            "control_id": c["id"],
            "control_version": c["version"],
            "domain": c["domain"],
            "title": c["title"],
            "severity": c["severity"],
            "blocking": c["blocking"],
            "minimum_scope": c["minimum_scope"],
            "applicability": applicable,
            "applicability_basis": {key: capabilities[key] for key in reasons},
            "state": state,
            "evidence_ids": [e["id"] for e in evidence],
            "evidence_freshness": {e["id"]: freshness[e["id"]] for e in evidence},
            "expected_evidence": c["expected_evidence"],
        })

    domains = {}
    earned = Fraction(0)
    effective_weight = 0
    for domain, weight in catalog["domains"].items():
        rows = [r for r in results if r["domain"] == domain]
        eligible = [r for r in rows if r["state"] != "not_applicable"]
        verified = sum(r["state"] == "verified" for r in eligible)
        if eligible:
            earned += Fraction(weight * verified, len(eligible))
            effective_weight += weight
        domains[domain] = {
            "weight": weight,
            "in_denominator": len(eligible),
            "verified": verified,
            "verified_percent": round(100 * verified / len(eligible), 2) if eligible else None,
        }
    failed = [r["control_id"] for r in results if r["blocking"] and r["state"] == "failed"]
    pending = [r["control_id"] for r in results if r["blocking"] and r["state"] not in ("verified", "failed", "not_applicable")]
    if failed:
        verdict = "blocked"
    elif pending or bundle["assessment_scope"] != "operational":
        verdict = "insufficient_evidence"
    else:
        verdict = "eligible_for_level_3_review"
    return {
        "framework_version": catalog["version"],
        "catalog_sha256": digest(catalog),
        "evidence_bundle_sha256": digest(bundle),
        "subject": bundle["subject"],
        "assessment_scope": bundle["assessment_scope"],
        "assessed_at": bundle["assessed_at"],
        "synthetic": bundle["synthetic"],
        "profile_label": bundle["profile_label"],
        "capabilities": capabilities,
        "verdict": "example_only" if bundle["synthetic"] else verdict,
        "simulated_verdict": verdict if bundle["synthetic"] else None,
        "verified_evidence_score": round(float(100 * earned / effective_weight), 2) if effective_weight else None,
        "effective_domain_weight": effective_weight,
        "state_counts": dict(sorted(Counter(r["state"] for r in results).items())),
        "failed_blockers": failed,
        "pending_blockers": pending,
        "domains": domains,
        "controls": results,
        "evidence": bundle["evidence"],
        "limitations": [
            "This reference evaluator aggregates declared, adjudicated evidence; it does not scan repositories, detect capabilities, inspect artifacts, or authenticate evidence.",
            "A score is verified evidence coverage, not a security grade or certification. Operational eligibility still requires human review and calibrated criteria.",
            "Freshness is evaluated against the declared assessment time, not the current wall clock. Independent review must validate observed dates, risk-based validity windows, scope and adequacy; historical failures must not be silently discarded.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", nargs="?", help="adjudicated evidence JSON")
    parser.add_argument("--validate-catalog", action="store_true")
    args = parser.parse_args()
    if bool(args.bundle) == args.validate_catalog:
        parser.error("supply either a bundle or --validate-catalog")
    try:
        catalog = read_json(ROOT / "controls" / "catalog.json")
        if args.validate_catalog:
            controls = validate_catalog(catalog)
            print(f"Valid catalog: {catalog['version']}, {len(controls)} controls")
        else:
            report = evaluate(catalog, read_json(args.bundle))
            print(json.dumps(report, indent=2, sort_keys=True))
    except ValidationError as error:
        path = "/".join(str(part) for part in error.absolute_path) or "/"
        print(f"Evaluation error: schema violation at {path} ({error.validator})", file=sys.stderr)
        return 2
    except Exception as error:
        # A validation error is not an assessment verdict; do not emit an all-clear.
        print(f"Evaluation error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
