"""Initialize an empty adjudicated-evidence bundle; never inspect a target."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone

from jsonschema import ValidationError

if __package__:
    from .evaluate import ROOT, SCOPES, evaluate, read_json
else:
    from evaluate import ROOT, SCOPES, evaluate, read_json


def new_bundle(catalog, *, repository, revision, profile_label, assessed_at,
               scope="repository", synthetic=False):
    bundle = {
        "framework_version": catalog["version"],
        "subject": {"repository": repository, "revision": revision},
        "assessment_scope": scope,
        "assessed_at": assessed_at,
        "synthetic": synthetic,
        "profile_label": profile_label,
        "capabilities": {
            key: {"state": "unknown", "basis": "Not yet reviewed; confirm against the declared scope."}
            for key in catalog["capabilities"]
        },
        "evidence": [],
    }
    evaluate(catalog, bundle)  # Reuse the authoritative validation; do not return a score.
    return bundle


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True, help="target identifier or redacted local alias, not credentials")
    parser.add_argument("--revision", required=True, help="exact lowercase 40/64-hex source revision")
    parser.add_argument("--profile", required=True, help="descriptive product/scope label; not an applicability rule")
    parser.add_argument("--scope", choices=SCOPES, default="repository")
    parser.add_argument("--assessed-at", help="ISO 8601 timestamp with explicit timezone; defaults to initialization time")
    parser.add_argument("--synthetic", action="store_true", help="mark fictional/fixture input; never claim actual readiness")
    args = parser.parse_args()
    try:
        bundle = new_bundle(
            read_json(ROOT / "controls" / "catalog.json"),
            repository=args.repository,
            revision=args.revision,
            profile_label=args.profile,
            assessed_at=args.assessed_at if args.assessed_at is not None else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            scope=args.scope,
            synthetic=args.synthetic,
        )
        print(json.dumps(bundle, indent=2, ensure_ascii=False))
        return 0
    except (ValueError, ValidationError, OSError, KeyError) as exc:
        # Validation errors may include raw user input. Keep diagnostics safe.
        if isinstance(exc, ValidationError):
            field = "/".join(str(part) for part in exc.absolute_path) or "/"
            print(f"Initialization error: invalid {field} ({exc.validator}).", file=sys.stderr)
        else:
            print("Initialization error: check revision, scope, timestamp and trusted catalog.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
