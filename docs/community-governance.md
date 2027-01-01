# Community governance and release review

OpenReady is an open-source framework initiated and currently maintained by Marcoby. Community members can use the published artifacts independently, question assumptions, propose changes, review candidates, contribute fixtures and suggest priorities. Maintainers remain accountable for accepting changes and releases. This is an initial, maintainer-led model, not a claim of an elected governing body or a certification authority.

## How decisions are made

Use public issues and pull requests for ordinary decisions. Prefer evidence and technical consensus over popularity, and explain acceptance, deferral or rejection in the relevant issue/PR. A contributor may ask for reconsideration with new evidence, including an alternative approach or a demonstrated false positive or false negative. Security-sensitive matters use the [private reporting process](../SECURITY.md); only sanitized outcomes belong in public records. The [roadmap](roadmap.md) defines current scope; it is not a promise of release dates.

| Change | Required review |
| --- | --- |
| Editorial fix or clearer example | Verify meaning, links, commands and confidentiality; run reference CI. |
| New or revised control, schema, evaluator, scoring or normative policy | Public problem statement and reviewable proposal; independent semantic review, version/compatibility review, positive and negative policy tests and documented owner decision. |
| Dependencies or workflows | Review provenance, pinned versions, least privileges, isolation, generated artifacts and failure behavior; never add secret access or a privileged untrusted-code workflow. |
| Release or claimed maturity | Review integrated exact revision, scope, freshness, evidence and limitations; named accountable acceptance. Passing CI alone is not acceptance. |

## Propose a control change

1. Describe the real risk and consequence, using a public reference and synthetic example where possible. Identify existing controls that already address it; prefer a clear refinement over duplicates.
2. State a proposed requirement, applicability (including absent and unknown cases), control ID/version, severity, blocker rationale, minimum evidence scope, expected positive and negative evidence, and known exclusions. Consider small projects and avoid prescribing needless infrastructure.
3. Link reference sources and versions, explain the mapping and distinguish informative inspiration from actual conformance. Evaluate trade-offs and compatibility. Preserve stable IDs; increment the control version for a changed normative requirement or adjudication semantics, and explain re-adjudication and report denominator effects. Never silently change an accepted interpretation.
4. Show known-good, known-bad and inconclusive scenarios or explain what remains untestable. Validate catalog/schema consistency, coverage of relevant policy edges, generated guidance if present, and reproducibility. Record limitations and unresolved dissent.
5. Maintain a public decision trail: linked issue, PR, exact tested candidate, check/artifact links, independent reviewer disposition and named maintainer decision. Re-review material changes. A missing independent reviewer is a pending requirement for consequential changes, not an implicit approval.

## Merge and release practices

The protected default branch requires a PR, current base and successful GitHub Actions **Reference policy** check, with no bypass actors and force pushes/deletion blocked. As a solo-maintainer-compatible configuration, GitHub itself requires no formal reviewer approval count; independent review for consequential changes is procedural and must be recorded separately. The reviewer is distinct from the implementer (a separately tasked reviewer can be used); a self-review or generated claim is not independent evidence. Refer to [reference verification](reference-verification.md) and [the CI enforcement record](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/2).

Before a release candidate is accepted:
- Bind the catalog, schemas, evaluator, guidance, fixtures and report to the exact integrated revision.
- Verify expected outcomes, non-compensable blockers, failure tests, dependency provenance and evidence freshness. Retain sanitized logs, artifact digests, revision, date and environment; GitHub artifacts may expire, so preserve the public decision and reproducibility instructions in the issue/case study. Do not represent a digest as an attestation.
- Review publication surfaces and licensing. Keep unknown, skipped, failed and stale checks visible, with corrective or deferred issues. Follow [AGENTS.md](../AGENTS.md).
- Publish a scoped baseline and documented limitations. No source-only assessment, synthetic example, merge or coverage score proves live readiness. A release of the reference standard does not certify any software.
- Record the actual release decision, approving maintainer and exact candidate in the milestone; if evidence is insufficient, hold or narrow the claim. The [living case study](development-case-study.md) tracks learnings.

We expect governance to grow with maintainership. New maintainers' review responsibilities and authority should be explicitly agreed, documented and granted using least privilege. A larger steering group, community voting and formal standardization can be considered when participation makes them useful; they do not exist today.
