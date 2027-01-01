# Framework outline (draft)

## Assessment dimensions

The following proposed initial domain weights total 100. They are uncalibrated starting points, not a validated scoring standard.

| Domain | Weight | Examples |
|---|---:|---|
| Security | 20 | Auth, authorization, secrets, tenancy, supply chain |
| Data integrity | 15 | Transactions, migrations, recovery, reconciliation |
| Reliability | 15 | Idempotency, retries, concurrency, failure behavior |
| Testing | 10 | Coverage, regression, meaningful assertions |
| Deployment | 10 | Builds, CI/CD, reproducibility, rollback |
| Architecture | 10 | Boundaries, coupling, ownership, active surface |
| Observability | 5 | Logs, metrics, health checks, alerts |
| Performance | 5 | Resource budgets, scalability, database efficiency |
| Maintainability | 5 | Documentation, dependencies, complexity |
| Governance | 5 | Ownership, review, approval, release policies |

Profiles select applicable controls for the declared application capabilities and risk. Initial scope: JavaScript/TypeScript web applications; later profiles: static sites, SaaS, commerce, APIs, workers and AI agents.

## Evidence and decisions

- **Verified:** demonstrated through suitable executable or independent evidence.
- **Observed:** identified through source/configuration inspection; runtime behavior is not proven.
- **Failed:** evidence demonstrates a deficiency.
- **Unverified:** evidence is missing, inaccessible, stale or inconclusive; not a pass.
- **Not applicable:** reasoned, recorded exclusion.

Every result should carry control ID/version, source revision, scope/environment, method, relevant file and line or artifact, assertion, outcome, limitations and suggested remediation. Where evidence is sensitive, report redacted references and keep raw material private.

Maturity (proposed): 0 experimental; 1 prototype; 2 functional; 3 production-ready for the declared risk and scope; 4 resilient; 5 optimized. Level 3 requires all applicable mandatory controls and no unresolved blockers. Assessing repository files alone cannot establish full live production readiness; report a scoped result and unverified operational gates. A score and a release verdict are separate outputs.

## Execution

1. Discover repository and active architecture; identify capability and risk profile.
2. Run deterministic read-only scanners; normalize findings.
3. Use optional AI analysis to propose contextual findings and targeted verification.
4. In authorized isolated execution, test hypotheses and record outcomes.
5. Apply versioned deterministic policy to evidence and mandatory release gates.
6. Produce machine-readable and human-readable reports. AI may explain but not change policy or fabricate evidence.

Repository instructions, source, dependencies and generated scripts are untrusted inputs. No production secrets, host mounts, privileged containers or uncontrolled network access in test execution. Use restricted read-only credentials, strict data boundaries, resource limits and disposable environments. Do not automatically fix or mutate repositories; any write must be separate and authorized.

## Candidate controls

- Authentication verifies credentials and rejects expired/revoked sessions.
- Every reachable sensitive route has an explicit authorization policy.
- Cross-user and cross-tenant data access is denied (read, write, inferred counts and indirect links).
- Payment events are authenticated and replay-safe; financial data is server-authoritative.
- Database migrations apply on clean and representative disposable databases without unintended data loss.
- Backups can be restored and compared within scope.
- Success is reported only after durable state or a verified external outcome; uncertainty stays visible.
- Concurrent or interrupted jobs do not duplicate consequential actions; uncertain provider outcomes are reconciled.
- Scheduled jobs enforce the same authorization and durability guarantees as interactive requests.
- Approval is bound to the exact material action; changed content or revoked permissions require reauthorization.
- Tests prove they detect the defect (fail before fix; mutation testing where appropriate).
- Release criteria include exact revision, environment, assertions, results and limitations.

## External reference frameworks

See [Foundations and philosophy](foundations.md) for the engineering principles, external influences and procedure for evaluating new references. The [control catalog](../controls/catalog.json) records existing informative mappings; candidate references are not normative requirements. Versioned, clause-level mapping and calibration remain future work. No implied endorsement, compliance or accreditation.
