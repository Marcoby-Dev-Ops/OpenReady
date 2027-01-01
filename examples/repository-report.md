# Illustrative repository-only report

**Synthetic example—not a real assessment.** The input is [repository-evidence.json](repository-evidence.json). The reference evaluator runs on that input, not on any target repository. No credential, actual scan or application is involved.

| Indicator | Result |
|---|---:|
| Assessment scope | Repository |
| Control catalog | 0.1.0-draft |
| Actual verdict | example_only |
| Simulated verdict | blocked |
| Verified evidence coverage | 2.0/100 |
| Verified controls | 1 |
| Failed controls | 1 |
| Observed controls | 1 |
| Unverified controls | 41 |
| Not applicable controls | 12 |

The fictional confirmed exposed credential is a blocking finding (SEC-001); the release procedure is the one positively established source requirement (DEP-002); tenant isolation is only observed (SEC-005). Even if the fictional repository had no failed control, repository inspection alone would not establish production readiness.

## Remediation roadmap (simulated)

1. Remove and revoke the fictional exposed secret; rerun the scanner and review its results. In a real project, handle revocation/rotation with the authorized credential owner and do not store secret values in assessment artifacts.
2. Compile a complete route authorization inventory and execute positive and negative two-tenant tests in a disposable environment.
3. Gather verified migration/recovery, critical journey and operational evidence against the exact candidate before considering release eligibility.

Run the reference evaluator to get complete per-control results, evidence IDs, denominator counts, policy and evidence hashes, failed and pending blockers, and limitations.
