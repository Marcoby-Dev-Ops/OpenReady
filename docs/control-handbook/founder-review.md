# Founder review and development trace

A founder can set direction and authorize business decisions without writing the code. AI-assisted implementation is useful, but a second model's agreement is not independent proof of correctness. Use this workflow to make changes inspectable, limit unnecessary complexity and give the accountable owner a meaningful choice. This is informative starter guidance, not automated enforcement or a new catalog control.

## 1. Assign separate roles

| Role | Responsibility |
| --- | --- |
| Accountable owner | Defines goals, constraints, supported scope, risk tolerance and decisions requiring explicit approval. |
| Implementer (human or AI) | Inspects the existing implementation, identifies applicable controls and their rationale, proposes the smallest coherent change, implements authorized work and records actual results. |
| Independent reviewer (human or separately tasked AI) | Uses the exact candidate diff and supporting evidence, not just the implementer's summary. Checks correctness, authorization, architecture, tests, scope and recovery; reports limitations and recommends a decision. |

Keep implementation and review authority separate where risk warrants it. A second AI may share biases or make mistakes; do not substitute its approval for actual evidence or the owner's approval. Use an appropriately qualified reviewer for decisions beyond the competence of the available reviewers, and hold a release when mandatory evidence is missing.

## 2. Before implementation: bounded task

Record a short task brief:

- **Desired outcome / non-goals:** what should change and what must remain unchanged?
- **Authority:** repository and branch, permitted files or general scope, tools, environments, external effects and explicit approval boundaries.
- **Relevant controls and versions:** read their handbook rationale and the normative requirement; record applicability and unresolved questions.
- **Existing implementation:** where the active policy and data ownership live; what can be reused; competing paths or obsolete code.
- **Design options:** minimum viable correction, alternatives and trade-offs; why any new dependency, abstraction or persistence model is necessary.
- **Verification / recovery:** expected outcomes, negative scenarios, candidate evidence scope and safe recovery.

An approved task is not blanket authority for production writes, new dependencies, unrelated refactors or scope expansion. Material changes to the plan require review according to the applicable authority policy.

## 3. While implementing: observable activity, not private reasoning

Keep a structured, scoped development record in an approved task/PR system or controlled audit store. Record observable actions and decision summaries, not private model reasoning or verbatim sensitive conversations. Where tools provide activity logs, retain relevant redacted references and make gaps explicit. A narrative written after the fact is not proof that every action was captured.

| What to record | Why |
| --- | --- |
| Task/run ID, actor or role, time, tool/action category | Connect actions to an authorized task and identify who or what performed them. |
| Target repository/revision, environment, material scope and changed files | Reconstruct the exact candidate and distinguish local, isolated and production actions. |
| Material decisions, alternatives and approval IDs/dispositions | Show why the selected design was used and what authority was granted. |
| Command/check category, relevant redacted artifact locator, result and error status | Determine what was actually attempted and whether it executed successfully. |
| Side-effect receipt or explicit uncertainty, where applicable | Avoid claiming success or repeating consequential effects when outcomes are unknown. |
| Error and request/job/action correlation IDs, runtime revision where relevant | Tie a reported error to the deployed implementation and related diagnostic evidence. |

Prefer append-oriented or otherwise tamper-evident records with authorized access, retention and redaction appropriate to risk. Do not record raw credentials, authorization headers, private payloads, unrelated conversation content or private model reasoning. If a material activity is not observable, label it unobserved; do not claim a complete audit. For actions that require durable authorized intent or a receipt, follow REL-002 and GOV-002; refuse dispatch or report uncertainty as the applicable policy requires.

**Development provenance is not the same as runtime observability.** A PR and test record explain what changed and what was reviewed. Application diagnostics explain a running system's behavior. Correlation across a release/artifact identity, operation/task ID and safe runtime error trace helps connect the two without collecting unnecessary sensitive data.

The current draft has related controls (DEP-002, DEP-005, GOV-003, OBS-001, OBS-002, OBS-003, REL-001, REL-002 and REL-006), but it does not yet require complete capture of AI development activity for every project. A distinct development-provenance/traceability control and benchmarks for missing, altered or unobservable records are candidates for further evaluation; the handbook does not change the catalog or claim that such instrumentation exists.

## 4. Independent review: protect against excess code and unintended complexity

A reviewer should inspect the actual diff and critical callers, and trace the owning invariant rather than accept a model's description.

- **Scope:** is this change necessary for the authorized outcome? Are unrelated edits or new features included?
- **Reuse:** did the implementer identify and use existing authoritative logic where appropriate?
- **Architecture:** is each new class, service, dependency, data model or layer justified? Are responsibilities and trust boundaries clear?
- **Duplication:** could a common invariant diverge across endpoints, background workers or administrative paths?
- **Replacement:** if an implementation is superseded, are remaining callers accounted for? Remove safely verified dead code or track intentional compatibility debt.
- **Verification:** does the test exercise the intended behavior and relevant failures? Would it have caught the original defect where applicable?
- **Change size:** inspect added/deleted files and meaningful code changes in context. Large diffs, repeated policy code, growing dependency counts and high complexity are review signals, not universal numerical failure thresholds. Generated files or stronger tests can legitimately increase line count; small diffs can still break invariants.

Use ARCH-001, ARCH-002, ARCH-003, MAIN-003, TEST-002 and TEST-003 as relevant. If the reviewer cannot establish a complete path or detect dead callers, mark that uncertainty. Prefer the smallest coherent fix, not the fewest characters, and avoid speculative abstractions or broad unrelated rewrites. The current controls address architecture and ownership but do not define a validated universal complexity score. More specific change-economy metrics may be evaluated separately.

## 5. Founder approval packet

An approval request should be understandable without reading code, while pointing a reviewer to the exact evidence. Copy this template into a task or PR:

```text
Decision requested: [approve bounded implementation / merge / release / other]
Desired outcome:
Exact repository, candidate revision and scope:
What changes for users and systems:
What remains unchanged:
Material risks (security, data, financial, reliability, operations):
Alternatives and why the proposed approach is preferred:
Existing code reused; new logic/dependencies justified; retired paths accounted for:
Applicable controls and versions:
Checks performed, actual results and evidence links:
Reviewer's independent findings and unresolved limitations:
Recovery/rollback plan and irreversible consequences:
Approval boundaries; actions not authorized by this decision:
Recommendation: approve within stated scope / revise / hold
Decision owner and recorded disposition:
```

A missing source, unexecuted test, changed candidate or unverified mandatory control is not a pass. The reviewer should distinguish fact from inference, avoid claiming more evidence than was collected and use the standard's blocking rules. The approval packet is not a readiness certificate; use authorized operational verification and an accountable release decision where required.

## Reusable prompts

**Implementing agent**

> Work on the authorized task and scope only. Read the OpenReady catalog and the relevant handbook entries. Trace the existing owning implementation and callers, identify risks and non-goals, and explain new abstractions or dependencies before introducing them. Prefer a coherent scoped fix over parallel implementations. Record actual changed files, material actions, check outcomes, evidence locations and uncertain results. Stop for scope or authority changes that require a decision. Do not claim unperformed tests or release approval.

**Independent reviewing agent**

> Read the authorized task, approved scope, exact candidate revision, diff, applicable OpenReady controls and actual evidence. Verify the implementer's claims independently using read-only inspection and authorized isolated checks. Evaluate architectural fit, reuse, duplicated policy, unnecessary complexity, obsolete paths, negative tests, data integrity, recovery and release gates. Separate facts from inference and list material risks and missing evidence. Return the founder approval packet in plain language with approve within scope, revise or hold; do not merge, deploy or authorize on the owner's behalf.

## Example (fictional)

A founder requests automatic delivery of a generated document. The implementer finds an existing delivery path, proposes a guarded retry mechanism and adds a regression test rather than building a second delivery service. The reviewer inspects the exact revision, verifies the recorded test artifact against an isolated provider double and checks both repeat submissions and ambiguous outcomes against REL-007 and REL-008.

The approval request explains whether users may experience delayed delivery, how duplicate actions are prevented, what recovery will do and what remains unverified. The founder can approve the scoped change without interpreting code. A different candidate, live external effects or a release still needs applicable authorization and evidence.

[Return to the handbook](README.md).
