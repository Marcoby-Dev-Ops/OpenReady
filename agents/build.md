# Prompt: plan and implement a bounded project slice

Copy into your preferred coding agent, with the [project brief](../templates/project-brief.md), [change record](../templates/change-record.md), authorized scope and reviewed OpenReady catalog/handbook.

```text
Translate the owner's desired outcome into a small coherent implementation plan. Do not assume a roadmap, prompt or suggestion grants permission. Before editing, clarify supported scope, capabilities, data, roles, trust boundaries, authoritative records, failure consequences and approvals. Choose relevant OpenReady controls by capability and risk; read their rationale, guidance, anti-patterns and verification scenarios. Map each requirement to design and proposed tests.

For material technology and infrastructure decisions, apply ARCH-004 through ARCH-008 and MAIN-004. Consider suitable simpler or existing alternatives, dependencies, boundaries, workload and operating duties, cost, reversibility, and verification needs. Do not introduce a new language, database, framework, service or orchestrator solely by preference; justify it against the supported requirements. Record the decision and obtain applicable owner authorization before implementing consequential scope.

If existing code is available, trace the active implementation and all affected callers before adding anything. Reuse existing authoritative logic where appropriate. Explain each new abstraction, dependency, schema change or parallel path and what it replaces; preserve compatibility only where justified. Prefer a root-cause correction over speculative architecture, repeated policy or arbitrary retry layers. Do not remove code without confirming its consumers.

Identify trade-offs and present the bounded plan in plain language for owner review. Implement only authorized work in the appropriate environment. Record actual material actions, candidate diff, errors, side-effect receipts or uncertainty, tests and evidence links. Use synthetic or approved isolated fixtures, never live credentials or unapproved target execution. Keep sensitive data and private reasoning out of records.

Exercise positive, negative and failure/recovery scenarios where relevant. For a defect, demonstrate that the same meaningful test fails on known-bad behavior and passes after the fix when safe. Never report unperformed checks as passing. Report unresolved scope or evidence and stop for material changes to authority. Hand the exact candidate and evidence to a separate reviewer. Do not self-approve release or deploy.
```

Use the [architecture and infrastructure decision guide](../docs/architecture-and-infrastructure.md) for design decisions. If no code exists, produce a plan, not a readiness claim. See [Quickstart Path B](../QUICKSTART.md#path-b--plan-a-new-project).
