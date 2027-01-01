# Roadmap (draft)

Track implementation in the [public GitHub milestones](https://github.com/Marcoby-Dev-Ops/OpenReady/milestones) and [issues](https://github.com/Marcoby-Dev-Ops/OpenReady/issues). Dates are intentionally unset: completion is evidence-backed acceptance, not a count of closed issues. The [living development case study](development-case-study.md) records each milestone's decisions, proof and limitations.

## [0.1 — Standard and baseline](https://github.com/Marcoby-Dev-Ops/OpenReady/milestone/1)

- Define scope, evidence schema, control schema, applicability rules, severity, mandatory gates and maturity model.
- Extract about 30–50 candidate controls from engineering lessons. Map to established public frameworks and define expected evidence.
- Provide an informative Control Handbook with version-bound engineering rationale, implementation guidance, anti-patterns and verification scenarios for every draft control. Include a founder-facing AI development and independent review workflow; validate completeness and generated documentation.
- Evaluate development provenance and change economy as candidate extensions or refinements; do not claim instrumentation or complexity scoring before validation.
- Deliver the [Starter Toolkit](../QUICKSTART.md) with practical manual and agent-assisted workflows, a blank evidence initializer, reusable templates, and a reproducible synthetic defect-and-fix exercise. Obtain independent fresh-user validation before milestone acceptance.
- Establish a sanitized benchmark fixture policy and publish named limitations.
- Calibrate the draft against sanitized or synthetic reproductions of historical engineering defects and known-good examples; keep private code and customer details private.
- Verify publication readiness and reference versions before versioned releases. Keep all public development surfaces, including Git history, branches, tags, issues, pull requests and release artifacts, free of private project data and references.

## [0.2 — Executable repository assessment](https://github.com/Marcoby-Dev-Ops/OpenReady/milestone/2)

- TypeScript CLI; read-only local directory or GitHub repository input pinned to a commit.
- Detect stack, active surfaces, dependencies, build/CI configuration and applicable control profiles.
- Integrate existing scanners (e.g. Gitleaks, Semgrep, Trivy and OpenSSF Scorecard) rather than recreate them.
- Normalize evidence, enforce blocker rules, distinguish partial/unverified states and emit JSON/Markdown.
- No code execution in repository-only mode. No required API key for deterministic checks.

## [0.3 — AI-assisted review](https://github.com/Marcoby-Dev-Ops/OpenReady/milestone/3)

- Model-agnostic optional reviewers for architecture, authorization, business logic, data integrity and reliability.
- Treat model proposals as hypotheses; demand source references and record confidence and limitations.
- Detect prompt injection, redact sensitive content and honor explicit provider authorization.

## [0.4 — Verified assessment](https://github.com/Marcoby-Dev-Ops/OpenReady/milestone/4)

- Disposable, hardened runner with resource, credential and network isolation.
- Build/test adapters; negative, concurrency and recovery test patterns.
- Evaluate detection rate, false positives, coverage and repeatability using sanitized fixtures.
- Separate verified behavior from source inspection; no production access without explicit authorization.

## [0.5 — Distribution](https://github.com/Marcoby-Dev-Ops/OpenReady/milestone/5)

- GitHub Action, CI gates and commit-bound result badges with scope, date and framework version.
- Public contribution/security disclosure process and versioned rule changes.
- Publish methodology and sanitized case studies through public documentation and educational resources.

## Later

- Build mode: idea intake, requirements/risk profile, architecture, scaffolding and continuous assurance; integrate with existing spec-driven workflows and coding agents.
- Optional hosted assessments, dashboards, orchestration integrations, and managed verification or remediation services. The open-source core remains independently executable.
- Operational verification and continuous readiness monitoring, subject to explicit scope and access.

## First milestone acceptance

A user can discover the starter toolkit, select an assessment or planning path, produce a scoped evidence-backed report and remediation/change plan, reproduce the synthetic defect and fix, and understand what remains unverified. Independent usability review, the public case-study baseline and the v0.1 acceptance evidence are required; a locally passing exercise alone is not milestone completion. Do not describe the project as production-ready, certified or released merely because a repository exists.
