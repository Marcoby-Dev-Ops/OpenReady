# Worked lifecycle exercise (synthetic)

This is a real, executable, first-party **fictional** fixture, not a scanned product. It illustrates one defect, one shared engineering control and one minimal correction. It does not certify even this fixture as a deployable application.

## Problem and scope

An application has a persisted record with four lifecycle states. An operator can activate or complete it; an owner can cancel it. Terminal records cannot reopen. Updates must match the current version.

| Current state | Authorized next states |
| --- | --- |
| pending | active (operator), cancelled (owner) |
| active | completed (operator), cancelled (owner) |
| completed | none |
| cancelled | none |

Unknown states, invalid transitions, mismatched roles and stale versions must leave the record unchanged. No upstream provider, API, background scheduler or live identity system is implemented. The test harness uses temporary synthetic JSON files (not a real database).

**Control:** [DATA-006 — Authoritative record lifecycle](../../docs/control-handbook/data-integrity.md#data-006), version 1. Read its rationale and expected evidence. The same safeguard could be used for a reservation or a work item without prescribing an implementation stack.

## Implementer: reproduce the defect before changing code

Use a trusted OpenReady checkout, the Python dependencies in the [Quickstart](../../QUICKSTART.md), and Node.js (tested with v24.24.0). No target dependencies, external provider or network calls are involved. These commands run only the authored fixture.

```sh
node examples/lifecycle-demo/check.mjs bad
# Expected exit 1; 9 of 18 scenario assertions fail.
```

The known-bad implementation checks the event role and version, but not the current state's allowed transitions. Even an otherwise permitted operator can reopen a terminal record. The identical 18-case suite includes valid paths, denied roles, stale versions, invalid states, terminal states and repeat requests. Inspect the actual structured output; an infrastructure or assertion error for a different reason is not evidence of this defect.

## Implementer: propose the smallest coherent fix

Compare [known-bad.mjs](known-bad.mjs) and [known-good.mjs](known-good.mjs). The correction adds one explicit transition table and one guard in the existing policy owner. It does not add a new dependency, service, queue, fallback or parallel production path. The two files exist solely as paired benchmark variants.

```sh
node examples/lifecycle-demo/check.mjs good
# Expected exit 0; all 18 scenario assertions pass.
```

The failing test suite becomes passing without altering the required behavior. This demonstrates regression sensitivity, not coverage of other controls, concurrent persistence or live deployment.

## Reviewer: capture actual evidence and rerun the policy

The fixture-only reproduction helper runs the fixed first-party test with bounded time, sanitized environment inputs and no shell. It verifies the exact scenario set, pinned expected records and failure set, exit status, transcript consistency, unchanged file digest and explicit DATA-006 v1 binding; mismatches prevent adjudication. It is not an output attestation or an isolation sandbox. Use it only in a trusted development environment.

```sh
python examples/lifecycle-demo/reproduce.py bad > bad-evidence.json
python examples/lifecycle-demo/reproduce.py good > good-evidence.json
python tools/evaluate.py bad-evidence.json > bad-report.json
python tools/evaluate.py good-evidence.json > good-report.json
```

Each evidence revision is a canonical SHA-256 digest of that variant's source, shared check and reproduction helper, not a Git commit. The assertion includes the exact failing case names and a transcript digest. The test stdout is inspectable by running the explicit Node command above; retain authorized redacted test output if needed. The timestamp defaults to collection time. An explicit fixed timestamp represents the illustrative assessment instant, not a real target observation time. The synthetic observation and validity deadline equal that instant for deterministic fixture reports, with an explicit freshness basis; using the same bundle at a later assessment time cannot verify current behavior.

| Outcome | Known-bad | Known-good |
| --- | --- | --- |
| Actual fixture assertions | 9 passed, 9 failed | 18 passed, 0 failed |
| DATA-006 | failed | verified for this bounded fictional exercise |
| Actual verdict | example_only | example_only |
| Simulated verdict | blocked | insufficient_evidence |

All other applicable controls remain unverified. Payment/agent controls and other absent capabilities are excluded only for this tiny declared fixture. Review both evidence bundles independently; a clean transition test does not approve a production release.

## Founder approval example

**Decision:** accept the scoped fixture correction for review, not deployment.

- **Problem:** a cancelled or completed record can be reopened when an otherwise-authorized update bypasses the lifecycle.
- **Change:** enforce a state-transition table in the existing policy. Preserve current role/version checks. No new dependencies or production effects.
- **Evidence:** the exact same 18 scenarios detect nine invalid transitions on the known-bad variant and pass on the corrected variant.
- **Risks remaining:** concurrency, integration behavior, genuine identity, recovery and operational evidence are not assessed. The illustrative eligibility verdict remains insufficient.
- **Recommendation:** approve this isolated correction within its narrow scope; hold production readiness. In real work, obtain independent review of the exact candidate and use the [change record](../../templates/change-record.md) to capture actual authority, actions, evidence and decision.

These are fixture-specific observations and a worked review example, not evidence that a real user's code or a deployed system passed a readiness gate.
