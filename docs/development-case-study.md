# OpenReady: a living build-in-public case study

## Purpose

OpenReady is both an open-source production-readiness framework and a public experiment in applying its own principles. The aim is to make the path from idea to trustworthy software reproducible and understandable, including trade-offs, mistakes, negative results and the evidence that justifies decisions. This is not a claim that the project already meets its own production-readiness criteria.

Track the work in [milestones](https://github.com/Marcoby-Dev-Ops/OpenReady/milestones) and [issues](https://github.com/Marcoby-Dev-Ops/OpenReady/issues). The initial case-study work is tracked in [#1](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/1).

## How we will work

1. **State intent and scope.** Open an issue with the outcome, applicability, risks, exclusions and measurable acceptance criteria. Avoid expanding scope without recording a decision.
2. **Design before consequential changes.** Record architectural decisions and alternatives in the issue or a versioned decision record. For security boundaries, explicitly describe what must be denied or fail closed.
3. **Implement in a reviewable change.** Use a branch and PR; connect changes to the issue. Prefer established tools and deterministic rules, with AI assistance clearly constrained to its authorized role.
4. **Prove behavior.** Bind test and inspection evidence to the exact revision and environment. For defect fixes or critical gates, reproduce the defect or failing condition first where feasible, then show the fix and negative regression. Record skipped, failed, or inconclusive checks honestly.
5. **Review and accept.** Compare evidence to acceptance criteria, record risk and gaps, and obtain accountable approval at the appropriate boundary. Passing unit tests, closed issues and high coverage are not proof of operational readiness.
6. **Publish and learn.** Record the accepted milestone, changes, limitations, remaining unverified gates and follow-up issues. Keep public evidence sanitized and non-sensitive; no third-party confidential material belongs in this repository.

### Evidence record for consequential changes

Use this structure in an issue, PR, decision record or milestone acceptance document:

- **Intent:** linked issue; intended outcome and scope.
- **Decision:** alternatives, rationale, constraints and authorization.
- **Revision and environment:** exact tested commit, tool versions, environment and evidence scope.
- **Verification:** commands or inspectable artifacts, expected assertions, observed outcomes, failed/negative tests and limitations.
- **Decision/outcome:** accepted, blocked or insufficient evidence; accountable reviewer where required.
- **Follow-up:** unresolved issues, applicability decisions and stale evidence.

Not every minor text edit needs a formal decision record. Match the process to risk and implementation scope.

## Entry 001 — Establish the public baseline

**Date:** December 30, 2026 (Pacific time). **Baseline:** [`550c895ec73df2f2e76991b1f2c4969cb17ef9c7`](https://github.com/Marcoby-Dev-Ops/OpenReady/commit/550c895ec73df2f2e76991b1f2c4969cb17ef9c7).

**Decision:** Begin public development with a fresh, independently usable, Apache-2.0-licensed draft repository instead of inheriting development history. Use issues, PRs, milestone acceptance and public documentation for subsequent engineering work. This is an experimental reference policy, not a versioned or certified release.

### Actual baseline evidence

The public baseline contains the draft standard, 43 candidate controls, JSON schemas, Python evidence evaluator, synthetic evidence example and a test suite. The source revision was fetched file by file from GitHub; all tracked files matched the recorded blob identifiers. Independent local verification was run in a disposable directory using Linux x86_64, Python 3.12.16 and jsonschema 4.26.0:

```sh
python tools/evaluate.py --validate-catalog
python -m unittest discover -s tests -v
python tools/evaluate.py examples/repository-evidence.json
```

| Check | Observed result | What it establishes |
|---|---|---|
| Catalog validation | Exit 0; 43 controls; version `0.1.0-draft` | The catalog passes current reference validation, not that controls are calibrated. |
| Reference unit tests | Exit 0; 23/23 passed | Specified evaluator behaviors on test input, not scanner or operational accuracy. |
| Synthetic report | Exit 0; `example_only`, simulated verdict `blocked`, 2.5 verified-evidence coverage score | The fictional report distinguishes simulation from actual readiness and retains a seeded blocker. |
| Synthetic evidence counts | 1 verified, 1 failed, 1 observed, 30 unverified, 10 not applicable | The evaluator distinguishes evidence states; no actual target was scanned. |

For independent reproduction, the canonical JSON digests in the example report were:

- Catalog SHA-256: `5d43302f1cc7207361b28091690d03f4ab435866a9651f221927ef10306e386e`
- Evidence bundle SHA-256: `b2773bbbf5e6d53f5dc8ccf425f54ef878fdbdf1cec12e7d2fbed18d889ab9ad`

The example uses fictional evidence and an explicitly synthetic revision; the test run itself applies to the public baseline revision above. The score belongs to the example, **not OpenReady's own maturity or security posture**.

### Capability and evidence gaps

| Capability | Baseline position | Next action |
|---|---|---|
| Reference evaluator and schema validation | Local execution observed as above; scoped tests, no CI evidence | [#2](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/2), [#5](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/5) |
| Draft control library | 43 candidate controls structurally validated; applicability and external mappings are not calibrated | [#3](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/3), [#4](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/4) |
| Contribution/disclosure and release governance | Public project and license established; reproducible workflow and policy are not yet demonstrated | [#6](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/6) |
| Automated repository assessment | Not implemented | [v0.2](https://github.com/Marcoby-Dev-Ops/OpenReady/milestone/2) |
| AI-assisted review | Not implemented | [v0.3](https://github.com/Marcoby-Dev-Ops/OpenReady/milestone/3) |
| Isolated target execution and operational verification | Not implemented; no target runtime or live service assessment performed | [v0.4](https://github.com/Marcoby-Dev-Ops/OpenReady/milestone/4) |
| Distribution and adoption | No versioned release or reusable action | [v0.5](https://github.com/Marcoby-Dev-Ops/OpenReady/milestone/5) |

OpenReady's baseline is an offline reference evaluator, not a deployed SaaS application. Payment, multitenant and service-specific controls must not be assumed applicable without the capability they govern; formal self-assessment and applicability review remain open. No independent scanner accuracy, full self-assessment, CI result, production maturity level or certification is asserted.

**Acceptance status:** public development baseline established; v0.1 milestone not accepted. See [#7](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/7) for evidence-backed acceptance.

## Next entries

Update this record at material project decisions or milestone reviews. Record blocked and insufficient-evidence outcomes; do not silently rewrite history to erase a failed check.

## Entry 002 — Freeze scope and establish a reference verification gate

**Date:** December 31, 2026 (Pacific time). **Decision:** [v0.1 acceptance issue #7](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/7). Following review of the candidate controls, restrict v0.1 changes to security/correctness, evidence policy, reproducible verification, and documentation/usability necessary for acceptance. Establish the CI gate under [#2](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/2) before integrating the pending capability, handbook, starter and architecture PRs.

**Rationale:** A local test count is not independent, commit-bound CI evidence. Review also identified scope and policy defects: approvals must not be satisfied by an empty policy; ownership isolation must not depend solely on multitenancy; superseded and stale evidence require explicit treatment; restore-test boundaries must be stated. The final integrated repository-scope baseline must disclose operational gates as unverified, not imply production readiness.

**Verification design:** [Reference verification](reference-verification.md) reproduces the synthetic report twice, checks versioned expectations and hashes, validates the catalog, fails on failing or skipped tests, and preserves revision-bound artifacts. Hosted success, deliberate hosted failure and the enforced merge gate remain necessary acceptance evidence; this entry does not claim them in advance.

### Entry 002 verification update — gate demonstrated

**Observed December 31, 2026 (Pacific time).** [#30](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/30) merged as `04cea36a615accb454b7de7cc07a73d9cb67ec6b`, with all 21 tracked file identities matching the tested candidate. The [main run](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53040166901) validated 43 controls, passed 23 tests, and reproduced the synthetic report SHA-256 `d3c1fb74bb2a128ce42b27ce4b58a398063ed56529b43a3e20174050e31a0d81`.

The [active ruleset](https://github.com/Marcoby-Dev-Ops/OpenReady/rules/31000477) requires a pull request, current base and the GitHub Actions Reference policy check; force pushes and deletion are blocked, and there are no bypass actors. A deliberately invalid catalog first failed on [#31](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/31); the second [negative PR #32](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/32) was current, non-draft and conflict-free on protected main, but [its required check failed](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53040251669) and GitHub reported the merge blocked. Both negative PRs were closed unmerged. No actual merge attempt was made with deliberately invalid content.

[#2](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/2) is accepted as a reference verification gate, not milestone acceptance. The required PR review count is zero for solo maintenance; substantive independent review is still required by project policy. The gate is a pinned first-party test and report check, not a hermetic build, target scanner, independent evidence authenticator or operational verifier.

## Entry 003 — Integrate the foundation and test it against itself (proposed)

**Date:** January 1, 2027 (Pacific time). **Subject:** [`ff7ff587fc067a9613fb61c1ef59e6a7bc18bc85`](https://github.com/Marcoby-Dev-Ops/OpenReady/commit/ff7ff587fc067a9613fb61c1ef59e6a7bc18bc85). **Intent:** [#7](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/7), [#5](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/5), [#6](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/6) and [#26](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/26). Integrate the independently reviewed candidates without expanding normative scope, then show a dated self-assessment.

The maintainer authorized starting the integration plan. Prior independent reviewer dispositions were recorded on the original PR heads. For descendants of the stacked candidates, the integration preserved the reviewed code, catalog, schemas, tests and guidance exactly; the only inherited changes were the foundations documentation and the composition of existing README additions. The community candidate preserved its eight new governance files and appended its existing README section. New hosted checks tested each current merge candidate, with exact file identity checks and no bypass or force push. These were integration checks, not fresh independent semantic reviews of the final baseline.

| PR | Merged commit | Successful hosted candidate check |
| --- | --- | --- |
| [#23](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/23) foundations | `74db236270b76aa3a353ea6e102521ee2eca6374` | [53041311188](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53041311188) |
| [#24](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/24) capability refinement | `1449c882c89164ce2a986475e33dbbabb698f517` | [53176365902](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53176365902) |
| [#25](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/25) handbook | `aff2f065e1a0adf490d985c6f80a7375970f80b5` | [53176518246](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53176518246) |
| [#27](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/27) starter | `34773c23a92890e2282f03ab077059e1d46a45c0` | [53176712246](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53176712246) |
| [#29](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/29) proportional architecture | `a99efc6c0f9c7f39e8f25ed8b9324b7ac33450f9` | [53176846585](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53176846585) |
| [#33](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/33) community governance | `ff7ff587fc067a9613fb61c1ef59e6a7bc18bc85` | [53177016101](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53177016101) |

The integrated [main CI run](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53177082322) passed. In a disposable copy, all 64 tracked file identities matched the final subject. Pinned runtime/dependency versions were verified locally; 57/57 tests passed, no skips, 56 controls and 11 generated handbook pages validated, and the repeated synthetic report digest was `c305a8460cc9156b42403a3e19f8450924dba67a6e2250204af27143248413b9`. Five deliberately weakened copies of the policy all failed the intended targeted regression assertions; no weakened code entered the repository. The [proposed source-only self-assessment](assessments/2027-01-01/README.md) includes the actual historical evidence bundle and reproduction instructions. Its verdict is `insufficient_evidence`: 4 verified, 7 observed, 19 unverified and 26 reasoned not-applicable. This is not a claim that there are no defects or a production maturity score.

**Disposition:** integration complete, versioned foundation acceptance pending. The public governance files are present on the default branch; the interactive issue-template chooser was not exercised. In [#28](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/28), the proposed freeze preserves development-traceability work as an explicit calibration question rather than inventing automatic capture requirements. No new normative controls were added during integration. Benchmark expansion, external reference and dependency provenance review, comprehensive publication-surface review and independent baseline/maintainer acceptance remain open. Changes after the subject revision require fresh review.

## Entry 004 — Challenge fixture ground truth and review publication surfaces

**Date:** January 1, 2027 (Pacific time). **Subject:** [`81d88000aeaa58a4f56eb977d30cc338d8529c33`](https://github.com/Marcoby-Dev-Ops/OpenReady/commit/81d88000aeaa58a4f56eb977d30cc338d8529c33). [#34](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/34) merged the historical source-only baseline and mutation record after separate review, as `25d86216bf15a6298adcbde63ce8ca1cbf2e5312` with [passing candidate CI](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53177653658). The independently reproduced historical report remains `insufficient_evidence`; no operational approval.

The initial [#35](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/35) candidate provided first-party tenant/owner isolation, replay-safe external writes and release-artifact integrity pairs. An independently tasked reviewer reproduced two integrity deficiencies: modifying expected fixture values while retaining the same status could still be accepted, and the collector could adopt a revised control version without reconsidering the fixture. The same pattern was present in the lifecycle exercise. Rather than treating successful tests as sufficient, corrections pinned exact control versions and compared independently specified expectation records with canonical JSON equality, checked actual outcomes and rejected altered or inconsistent scenarios. Four new regression tests cover tampering, version drift and the analogous lifecycle path.

The reviewer directly reran the failures and corrections on exact candidate `6166195f87afc800720f1ee07d584b3c0e78fd51`: 71 matching blob identities, 66/66 tests, 56 controls, 11 handbook pages and the unchanged synthetic report digest. [Candidate CI](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53179177768) tested the matching merge tree, and [main CI](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53179576521) passed after merge. Fixture results remain synthetic; protection from inconsistent transcripts is not transcript authentication, representative third-party detection accuracy or live readiness.

For [#3](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/3) and [#7](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/7), the proposed [reference register](reference-register.md) inventories all 56 controls against selected informative reference editions and the [dated publication review](assessments/2027-01-01/publication-review.md) reports bounded history, discussion, artifact, job log and dependency checks. Neither review proves absence of every secret or vulnerability. No normative expansion or policy change is proposed. The freeze recommendation, complete current-candidate sanitization/provenance disposition and maintainer acceptance remain open. No release tag or certification.


## Entry 005 — Freeze the baseline and prepare bounded assurance

**Date:** January 1, 2027 (Pacific time). **Subject:** [`1d964ebc567258c0efa3640d3164337dfc57bc45`](https://github.com/Marcoby-Dev-Ops/OpenReady/commit/1d964ebc567258c0efa3640d3164337dfc57bc45). Following the independently reviewed [#36](https://github.com/Marcoby-Dev-Ops/OpenReady/pull/36) reference register and [successful main CI](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53180869772), the maintainer approved the 56-control foundation baseline and deferred further normative development traceability/change-economy extensions. [#3](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/3) closed as an individual catalog deliverable; [#28](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/28) remains open in v0.3 for later research. No release or assurance waiver was approved. #1 and #7 remain open.

The earlier publication review disclosed the missing dedicated secret scan, package advisory and file integrity checks. The [bounded assurance proposal](assessments/2027-01-01/release-assurance-plan.md) addresses those gaps for OpenReady itself, using a pinned existing scanner, official version-specific advisory data and downloaded wheel hash checks, with no target execution, credentials, new normative controls or public raw findings. A root manifest preserves the dated public history/CI snapshot. The adapter's offline tests address missing roots, skipped/partial scans, wrong scanner probe rule, duplicate or malformed/paginated advisory responses and mismatched file hashes. Actual hosted scanner/advisory outcomes, current-snapshot review and maintainer release disposition are still pending; passing adapter tests alone are not evidence of clean history or vulnerability clearance.
