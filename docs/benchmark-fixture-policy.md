# Benchmark fixture policy (draft)

OpenReady separates **policy verification**, **synthetic behavioral fixture verification**, **reviewer adjudication calibration**, and **scanner detection accuracy**. These are different measurements. The first two are implemented in bounded examples; no quantitative scanner accuracy or universal reviewer agreement has been established.

## Ownership and safety

- Prefer small, first-party synthetic cases. The creator records the intended guarantee, introduced defect, exact ground truth, relevant control version, applicable capabilities, scope, known limitations and expected positive, negative and inconclusive outcomes.
- Paired bad/good variants must run the same assertion set with the same expected behavior, with only the intended material safeguard changed. Verify baseline and mutant outcomes (including exact tested identity, relevant failures, exit code and evidence scope). A crash, skipped check or different failure is not ground-truth detection.
- Maintain ground truth independently from the behavior being evaluated; changes to fixtures, checks or expected outcomes need review. Record false positives, false negatives, ambiguous or unsupported results rather than quietly redefining the expectation.
- All example bundles are explicitly synthetic; passing a fictional scenario does not yield a real readiness verdict. Partial positive behavior earns at most an observed state; do not claim a full control is verified when significant expected scenarios remain untested.
- Record exact revision or canonical fixture manifest digest, commands, time and tool versions. Never treat a digest as a signature or proof of evidence authenticity.
- Keep examples free of credentials, identifying incident records, actual customer data, private product source, or unresolved exploit detail. Sanitized historical fixtures are a possible extension only with authorization, documented origin/licensing and independent redaction review. Raw findings stay private as required.
- First-party fixtures may run in a reviewed disposable environment; do not install or execute a target repository or give a test real provider, production or secret access. A simulated external effect is an in-memory or temporary-file double, not an external service.

## Initial corpus

| Case | Kind | What it measures |
| --- | --- | --- |
| [Lifecycle pair](../examples/lifecycle-demo/README.md) | Executed synthetic behavioral fixture | DATA-006 lifecycle transitions; same 18 assertions detect 9 seeded failures; scoped fixture evidence only |
| [Assurance pairs](../examples/assurance-pairs.md) | Executed bounded synthetic behavioral fixtures | SEC-005 ownership reads/counts, REL-007 sequential replay, DEP-005 artifact/revision mismatch; same 12 assertions, 7 expected seeded failures |
| [Capability-based examples](capability-based-application.md) | Fictional adjudicated input examples and proposed review calibration | Applicability across payment and agent capabilities, partial evidence and policy outcomes; not executed product behavior |
| [Reference verification](reference-verification.md) and evaluator tests | Policy verification | Schema rejection, conflicting/stale/missing evidence, blockers, scope and deterministic reporting; not scanner detection accuracy |

The ambiguous assurance-pair variant supplies no evidence and leaves capabilities unknown; it must not be treated as a known-good target. Unsupported stacks remain unverified until actual applicability and evidence are established. Negative examples remain available after a fix; do not discard failed historical evidence.

## What remains

Expand realistic fixtures, e.g. credential/session lifecycle, tenant writes and indirect paths, truly concurrent or interrupted operations, persistence, dependency/provenance and release/restore behavior. Evaluate reviewer agreement and false positives/negatives on diverse product types before calibrating domain weights or declaring detection accuracy. Record covered sub-properties, not just control counts. This initial policy and bounded corpus relate to [#4](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/4); independent review, complete coverage and subsequent calibration remain pending.
