# OpenReady repository baseline — January 1, 2027 (proposed)

**Subject:** [OpenReady at `ff7ff587fc067a9613fb61c1ef59e6a7bc18bc85`](https://github.com/Marcoby-Dev-Ops/OpenReady/commit/ff7ff587fc067a9613fb61c1ef59e6a7bc18bc85). **Assessment:** 2027-01-01T18:02:07Z (10:02:07 AM Pacific). **Policy:** 0.1.0-draft, 56 controls.

**Decision recommendation: insufficient evidence for production readiness; hold versioned v0.1 acceptance pending the remaining milestone criteria.** This is a proposed, historical repository-scope baseline of OpenReady itself, not a fictional example, scan of a third party, operational assessment, maturity level, or certification. It does not establish the final release candidate's readiness. Human review of the declarations and evidence is pending.

## Scope and applicability

The supported product is an offline reference policy evaluator, an evidence initializer, a handbook generator, and first-party verification tooling. The synthetic exercise is a test fixture, not a deployed application. The development/release workflow is reviewed as release infrastructure. The proposed target-scanning CLI, automated AI reviewers, verification runner, live services and distribution packages are not implemented or claimed. No production data, target repository execution, credentials, or live service tests were involved.

The only positively declared application capability in the bundle is user input (JSON/CLI). Caller-managed files and first-party CI artifacts are not an application-managed datastore; the fixture's temporary records do not create a product persistence capability. The repository has no application HTTP API, account lifecycle, tenant/owner-scoped access paths, payments, async application jobs, external target mutations, agent execution, or runtime service in the inspected scope. The detailed reasons are in [evidence.json](evidence.json). These are reviewer declarations, not automatically discovered facts; the assessment is narrow and must be revisited if scope changes.

All 64 tracked Git blob identities at the subject revision were checked against retrieved source contents. The local reference check used Linux x86_64, Python 3.12.16, Node 24.24.0 and the six pinned dependency versions. Hosted [main CI](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53177082322) passed on the exact subject revision. Local reference-policy verification passed 57/57 tests, zero skips, validated 56 controls, checked 11 generated handbook pages and reproduced the synthetic report byte-for-byte (SHA-256 `c305a8460cc9156b42403a3e19f8450924dba67a6e2250204af27143248413b9`). These local/CI checks are separate first-party behavioral test observations; this source-only assessment does not credit them as verified behavioral or operational control evidence.

## Deterministic result

| State | Controls |
| --- | ---: |
| Verified (repository minimum scope) | 4 |
| Observed (partial source evidence only) | 7 |
| Unverified | 19 |
| Failed | 0 |
| Not applicable (declared, justified exclusions) | 26 |
| **Total** | **56** |

- Verdict: `insufficient_evidence`
- Verified-evidence coverage: **8.24/100**. Effective domain weight: 85/100. Data integrity is entirely excluded in the declared scope; the remaining weights are renormalized by the policy.
- Verified: TEST-001, DEP-002, ARCH-001, MAIN-002.
- Observed: SEC-006, REL-001, ARCH-003, ARCH-004, MAIN-001, MAIN-003, GOV-001.
- Failed blockers: none established by this bounded source review. This is **not** a finding of zero defects.
- Pending blockers: SEC-001, SEC-002, SEC-006, SEC-007, REL-001, TEST-002, TEST-004, DEP-001, DEP-003, DEP-004, DEP-005, ARCH-002, OBS-001, GOV-001, GOV-003.

Do not compare the score with a synthetic example, a different catalog digest, or a live product score. It is a measure of evidence coverage, not quality, safety probability, test coverage or a maturity grade. The current draft also leaves several universal operational gates pending even for an offline reference tool. Do not manually waive those controls to make the report eligible; review appropriate release scope/profiles during calibration.

## Reproduce the historical result

Use the trusted first-party source at the exact subject revision and pinned development dependencies as documented in [reference verification](../../reference-verification.md). The evidence file is separately published here; copy it outside the subject checkout before reproducing. It contains only public OpenReady source/configuration references and sanitized assertions. The historical validity window intentionally ends at the assessment instant; re-evaluation with the recorded instant is not evidence of current freshness.

```sh
python tools/evaluate.py /path/to/evidence.json > /private/path/openready-report.json
sha256sum /private/path/openready-report.json
python -m tools.verify_reference --output /private/path/reference
python tools/render_handbook.py --check
```

- Catalog canonical SHA-256: `5cfc454173deadc196f69a2f2581203502f0902a1b42dff167814995e1fb5135`
- Bundle canonical SHA-256: `cd213a2447ed7c34a012727dbe3485c9fb7103b2d9c56bea1fa726f95c5f90a3`
- Rendered JSON report SHA-256: `a8caba7206202b471558d7ae0f005d92a0f442d13be3af7397f6350d461ab05a` (two runs matched exactly).
- These hashes identify inputs and output, not signed attestations.

## Adversarial reference-policy verification

Five separate scratch copies were deliberately weakened one at a time, then the exact existing targeted test was executed. The trusted baseline test passed in every case; the mutated implementation exited 1 with its intended assertion failure, not a syntax/import error. No mutation was pushed or tested against a real target. [mutation-results.json](mutation-results.json) states the exact one-occurrence source replacement, test name and observed assertion. To reproduce, use an ephemeral copy of the subject's first-party source per record, run `PYTHONPATH=tests:. python -m unittest test_evaluator.EvaluatorTests.<test> -v`, apply the specified replacement only in the copy, rerun and restore/delete the copy. Confirm the original string occurs exactly once and the original exits 0.

| Defect introduced | Regression result |
| --- | --- |
| Ignore failed release blockers | Detected |
| Allow synthetic evidence to produce actual eligibility | Detected |
| Ignore expiry of positive evidence | Detected |
| Treat unresolved material capabilities as applicable | Detected |
| Ignore evidence revision mismatch | Detected |

These are evaluator-policy tests, not measurements of security scanner precision or recall, nor ground truth for every control.

## Remaining acceptance work

- [#3](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/3): review the actual control definitions, external reference versions, mapping and applicability.
- [#4](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/4): establish benchmark fixture policy and expand actual known-good/bad and ambiguous examples across ownership, reliability and deployment, beyond the lifecycle fixture and policy unit tests.
- [#5](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/5): independent review of policy/negative evidence and release language. Five targeted mutations now demonstrated; not comprehensive.
- [#6](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/6), [#26](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/26): integrated contributor paths, starter workflow and fresh-user checks; verify default-branch behavior, complete acceptance.
- [#28](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/28): disposition on proposed catalog freeze; complete provenance remains a distinct future control calibration question, not a v0.1 automated feature.
- [#7](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/7): independent review, historical/source-only baseline, publication-surface sanitization, dependency provenance and accountable acceptance. A complete history/secret/vulnerability scan and external references/edition verification were not performed here.

**Status:** proposed baseline; no versioned release, no claim of operational readiness, no acceptance by issue closure.
