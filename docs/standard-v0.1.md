# OpenReady standard v0.1 (draft)

This is a proposed evidence protocol, not an approved public standard or a certification. The reference policy accepts already-adjudicated evidence; it does not assess a repository itself. Assessment is for a declared application, its capabilities, a specific revision and a bounded environment.

## Normative assets in this draft

- [Catalog](../controls/catalog.json): 56 candidate controls across ten weighted domains, with stable IDs, revision numbers, scope, requirement, expected evidence and applicability. Control mappings are **informative inspiration**, not clause-level conformance claims or endorsement.
- [Catalog JSON Schema](../schemas/control-catalog.schema.json) and [evidence bundle JSON Schema](../schemas/evidence-bundle.schema.json): machine-readable contracts.
- [Reference policy evaluator](../tools/evaluate.py): validates bundle structure, cross-references and scoring; no repository access, AI, scanning, execution or production integration.
- [Synthetic evidence example](../examples/repository-evidence.json): explicitly fictional source-only assessment. Use it to learn the report semantics, never as a real readiness claim.

## Informative companion guidance

The [Control Handbook](control-handbook/README.md) explains rationale, principles, implementation choices, anti-patterns and example verification scenarios for every control. Its [structured guidance](../controls/guidance.json) is bound to each catalog control version and definition; it does not alter the authoritative catalog, scoring, evidence requirements or release decisions. See the [architecture and infrastructure decision guide](architecture-and-infrastructure.md) for technology-neutral Build and Assess guidance, and the [founder review and development trace guide](control-handbook/founder-review.md) for reviewable AI-assisted development.

For practical use, follow the [Starter Toolkit](../QUICKSTART.md). The blank-bundle initializer creates unknown capabilities and no evidence; only the existing reference evaluator applies the policy.

## Capability selection

For each defined capability record present, absent or unknown, and the basis for that declaration. A repository-discovery adapter will eventually generate candidate declarations from active source; a reviewer must confirm them. All capabilities in `all_of` must be present; if an optional nonempty `any_of` list is specified, at least one listed alternative must be present. An absent required prerequisite, or all alternatives explicitly absent, makes the control non-applicable with the reasons retained. Otherwise an unknown required prerequisite or unknown alternative leaves scope unresolved, even when another alternative is present: verification must cover every material boundary. Empty `all_of` with no `any_of` is universal. Evidence conflicting with non-applicability is rejected rather than silently discarded. `user_scoped_data` means resources or access paths scoped to an individual owner or user, including single-tenant products. New assessments must declare it; a legacy draft bundle omitting it is treated as unknown with an explicit basis, not as absent. The original bundle is not rewritten.

The initial target is JavaScript/TypeScript web software. Broader applicability, profile-specific weighting and unsupported stacks need calibration; no automatic capability discovery or validated profile coverage is claimed.

For a worked comparison of different product types, see [Capability-based application](capability-based-application.md). A product label is descriptive only: applicability follows declared technical capabilities, not the label. Conditional scenarios inside a control must be assessed where present, or explicitly excluded with a reason; unknown material scope remains unverified. Revised control versions require fresh adjudication against their actual requirements; do not blindly relabel historical evidence.

## Evidence levels

| Scope | Suitable evidence | What it establishes |
|---|---|---|
| repository | source/configuration review, deterministic static scan | Source properties, not behavioral or live proof |
| verified | isolated behavioral test or rehearsal | Behavior under a defined test environment |
| operational | authorized observation of deployment/operations, including approved isolated restore of real backup material | Evidence for the actual release and operational environment |

All timestamps use a strict ISO 8601 subset with uppercase T and Z (or an explicit offset), full seconds and up to six fractional digits; leap seconds are not supported. Every evidence record identifies the exact revision, control ID/version, scope, method, environment, locator, assertion, outcome and limitations. Positive and observed evidence also needs `observed_at`, `valid_until`, and a nonblank `freshness_basis` explaining the risk-based validity window. These three fields must be supplied together. Legacy or unavailable freshness information may be recorded by omitting all three; it cannot earn verification or observed credit. The locator must be an inspectable, redacted source reference or artifact reference, not a sensitive payload. An evidence adjudicator must verify the artifact, assertion and relevance before recording pass or fail. The evaluator does not authenticate evidence or prove its semantic adequacy. A higher scope can support a lower-level requirement if it actually establishes the required property.

Pass requires suitable positive evidence at or above the control's minimum scope. Observations or lower-scope positive evidence remain observed, never verified. Missing, inconclusive or unresolved evidence remains unverified. A confirmed failure takes precedence over a conflicting pass; a failure at a lower scope can establish a real deficiency if it actually proves one. Resolve conflicting evidence explicitly in a fresh reviewed assessment; do not delete failed historical evidence. The evaluator marks the evidence as current, stale or missing relative to the bundle's `assessed_at`: the validity window is inclusive, and a future observation or reversed window is invalid. Stale or undated positive/observed evidence contributes no score or observed state; a confirmed failure remains a failure until explicitly reconciled, even if stale or undated. Report the freshness state with the evidence IDs. Reviewers establish and validate observation times and risk-based validity windows; the draft sets no universal age threshold or automatic artifact authentication. Re-evaluating a historical bundle reproduces that historical assessment, not freshness today: a new decision must update the assessment time and refresh or re-adjudicate evidence. Reviewers must reject partial or inconclusive assertions.

## Deterministic policy

- The catalog weights sum to 100. Domain coverage equals verified applicable controls divided by all applicable or unresolved controls in that domain. Justified non-applicable controls alone are excluded.
- The overall verified-evidence score is the weighted mean of domain coverage, renormalized only if an entire domain is not applicable. Report denominator counts and effective total weight. This score is an evidence coverage measure, not a probability, code quality grade, or security guarantee.
- A failed blocking control yields `blocked` regardless of score. Every critical control must be blocking; some high controls are also blocking.
- A missing, observed or unresolved mandatory control yields `insufficient_evidence`; repository/verified scope alone cannot authorize live release.
- Only operational scope with every applicable mandatory control verified and no failed blockers is `eligible_for_level_3_review`. This is an eligibility recommendation, not release approval or a certificate. Human acceptance must consider declared capabilities, nonblocking debt, coverage, risks and freshness.
- Synthetic bundles always yield `example_only`, with a separately labeled simulated verdict.
- Invalid evidence, mismatched revision/version, duplicate identities and contradictory non-applicability are errors, never a pass. Unknown control IDs, superseded versions (requiring re-adjudication) and unsupported newer versions are distinguished. Do not silently relabel old evidence. Canonical JSON SHA-256 values bind the report to its catalog and evidence bundle; they are not signatures or attestations.

## Proposed maturity ladder

| Level | Required evidence |
|---|---|
| 0 — Experimental | Intent or incomplete implementation; no sufficient working-product evidence |
| 1 — Prototype | Defined demonstration runs under stated limitations |
| 2 — Functional | Critical intended workflows demonstrated under representative conditions |
| 3 — Production-ready | Mandatory gate evidence, exact deployment, operational readiness and accountable approval within declared scope |
| 4 — Resilient | Level 3 plus demonstrated failure/recovery objectives, sustained measurements and defined resilience criteria |
| 5 — Optimized | Level 4 plus measurable, continuous improvement and calibrated engineering outcomes |

This draft evaluates **eligibility for Level 3 review only**, not the other levels. Do not infer a maturity level from a coverage score. Thresholds and higher-level criteria need qualification and independent validation.

## Reference tooling

In the OpenReady repository, using a trusted development environment:

```sh
python -m venv .venv
# Activate the virtual environment for your shell.
python -m pip install -r requirements-dev.txt
python tools/evaluate.py --validate-catalog
python tools/render_handbook.py --check
python -m unittest discover -s tests -v
python tools/evaluate.py examples/repository-evidence.json
```

The Python reference implementation is deliberately small and does not constrain the proposed future TypeScript CLI. It only reads JSON; it does not access the target, install target dependencies or run untrusted code. Its zero exit status means evaluation completed, not readiness; consumers must inspect the verdict. Exit 2 means invalid input/evaluation error.

## Benchmark policy and next work

See the draft [benchmark fixture policy](benchmark-fixture-policy.md) and its bounded first-party corpus. They distinguish policy verification, actual synthetic behavior, reviewer calibration and unmeasured scanner accuracy.

Use synthetic known-good and seeded known-bad fixtures, then sanitized historical examples only with authorization. Include missing/ambiguous evidence, unsupported stacks and false-positive cases. Measure detection precision, recall, coverage and repeatability by control, and record adjudication limitations. The policy unit tests validate aggregation behavior, not scanner detection accuracy. A real benchmark suite and calibration remain future work.

The proposed [reference and catalog register](reference-register.md) records the selected source editions, mapping rationale, predicates and freeze recommendation. The [dated publication review](assessments/2027-01-01/publication-review.md) records the bounded history, metadata, CI artifact/log and provenance checks and remaining gaps. Before a versioned release, review reference versions, licensing and the full publication surface for private source references. No customer data or private implementation should be emitted. No claims of external accreditation or legal compliance.
