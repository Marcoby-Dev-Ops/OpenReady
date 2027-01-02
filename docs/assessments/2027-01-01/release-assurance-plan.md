# Bounded first-party release assurance

**Purpose:** close specific evidence gaps in [v0.1 acceptance #7](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/7). This is a proposed check of OpenReady's own public repository, not an assessment feature, a security certification, or authorization to release.

On January 1, 2027 (Pacific), the maintainer approved the 56-control foundation baseline and deferred additional normative development traceability/change-economy controls ([#3](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/3), [#28](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/28)). No catalog, schemas, control versions, scoring or evaluator changes are proposed here. No live assessment or production-system access is in scope.

## Check and coverage

The [recorded root manifest](assurance-roots.json) lists 51 distinct commit roots from 27 public Git refs plus the heads of 33 retained workflow runs and revision IDs named in 33 reference artifacts at the snapshot of main `1d964ebc567258c0efa3640d3164337dfc57bc45`. Add the actual checked-out event revision. The adapter checks the exact event SHA, rejects shallow history, fetches missing public roots by exact commit, enumerates reachable commits, all their distinct full trees and unique blob/path pairs, verifies the blob object identity, and includes commit-message text. A missing root, non-UTF-8 or unsupported file/object, skipped or partial scan, inconsistent scanner result or empty corpus is insufficient, not clean. This is a bounded text-source corpus: binary assets, LFS objects, submodules, deleted/unavailable history, historical edits to GitHub discussions, external forks/caches, runner-image contents and artifacts outside this manifest are not established. Refresh the manifest and separate [publication review](publication-review.md) against the exact release subject, including discussion bodies, artifact contents and workflow logs.

The dedicated scanner is [Gitleaks v8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1), Linux x64 archive SHA-256 `551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb` as reported by the official release asset inventory. Verify the downloaded archive's digest and executable version before invoking it. Use its default rule set, explicitly ignore repository allow comments and do not use a repository-provided baseline or ignore file. Run known-bad and known-good scratch fixtures first. Check exact byte coverage, scanner diagnostic state and report/exit consistency. The default rule set remains heuristic; rule-level allowlists, patterns and encoding choices are not proof that all secret types can be detected. No real credential is provided or validated against a provider. Suspected findings are **not** automatically classified as genuine or false positives.

For the six exact Python requirements, query [OSV's version-specific batch API](https://google.github.io/osv.dev/post-v1-querybatch/) and [PyPI's version JSON API](https://docs.pypi.org/api/json/) for known advisories. PyPI and OSV share advisory data upstream; this is not independent threat-intelligence coverage. Refuse unexpected responses, pagination, omissions and failed queries; first check a known vulnerable historical package version using the public OSV quickstart example. Select wheels for the hosted Linux/Python runtime from the official PyPI index without installing them or resolving additional dependencies. Match exact filename, version, package and SHA-256 against version metadata; check that the selected file is not yanked. Record [PyPI integrity API](https://docs.pypi.org/api/integrity/) attestation-object availability only, **not cryptographic signature/identity verification**, build reproducibility, completeness of embedded native dependencies, action/runner vulnerabilities, or absence of unknown vulnerabilities. The wheels observed by this check are separate downloads, not proof that bytes previously installed in another CI run were identical.

Workflow permissions are contents-read-only, checkout credentials are not persisted, no secrets are supplied, no package code is executed by the new audit job, and no raw scanner outputs, token-shaped test strings, advisory payloads, candidate files or downloaded packages are uploaded. Only an aggregate sanitized JSON summary with counts, public package names/versions/wheel digests, status and generic error types is retained. Raw data lives in disposable scratch storage until runner cleanup. A finding, inaccessible input, API outage, unsupported object, malformed report or coverage mismatch must hold acceptance pending private adjudication. Do not paste details into public issues or logs; use [private reporting](../../../SECURITY.md) if needed.

## Reproduce and interpret

The [bounded release assurance workflow](../../../.github/workflows/release-assurance.yml) runs for same-repository proposed changes to the adapter/manifest or pinned dependencies (not fork PRs), or on manual dispatch after the workflow is on the default branch. It is deliberately separate from the existing required Reference policy job. It does not change the branch rules or make any new feature/automation claim.

In an authorized disposable checkout containing full public history, with Python 3.12.16 and verified Gitleaks v8.30.1, run the same command as the workflow:

```sh
python -m unittest discover -s tests -p test_release_assurance.py -v
python -m tools.release_assurance \
  --subject "$(git rev-parse HEAD)" \
  --manifest docs/assessments/2027-01-01/assurance-roots.json \
  --scanner /path/to/verified/gitleaks \
  --output /tmp/openready-assurance/summary.json
```

Offline adapter tests deliberately simulate malformed or missing input and do not claim the services were queried or the real scanner was run. Successful actual workflow output, independent review of the candidate, adjudication of any findings, refreshed final-snapshot publication review and maintainer acceptance remain required. Even no matches/no known advisories in this declared scope cannot establish the full publication surface or operational readiness.
