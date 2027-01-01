# OpenReady

**Build with AI. Ship with evidence.**

OpenReady is an early-stage open-source production-readiness framework for modern software, especially applications built with AI assistance. It is an initiative of Marcoby. Its goal is to make rigorous engineering practices accessible to solo founders and small teams—not to claim that an automated scan certifies a product as secure.

> Status: public development draft (v0.1). The control catalog, evidence schemas and reference evaluator are experimental; the automated assessment CLI, integrations and verified runner are not implemented. No production-readiness certification or versioned release is implied.

## Why

AI makes it inexpensive to produce working code. It does not make it inexpensive to establish that software is secure, reliable, recoverable, maintainable and ready to serve real customers. OpenReady aims to bridge that gap using repeatable controls and verifiable evidence.

OpenReady grew out of our experience building internal software projects. We created it to turn the lessons we learned into a reusable framework, so other developers and teams can save time and effort, avoid repeating the same mistakes, and build production-ready software with greater confidence.

The framework draws on practical engineering concepts such as tenant authorization, payment idempotency, durable execution, negative testing, migration rehearsal, verified restoration, scheduled-job parity and truthful completion. Public examples use sanitized or synthetic fixtures, not customer data or private repository content.

## Get started

Use the [Starter Toolkit](QUICKSTART.md) to assess an existing project, plan a new project or govern AI-assisted changes. The [worked lifecycle exercise](examples/lifecycle-demo/README.md) demonstrates a real failing/passing synthetic test and an evidence-backed review. No automated target scanner or builder is included.

## Two modes

- **Assess:** point the framework at an existing repository and produce a scoped, evidence-backed readiness report and remediation plan.
- **Build:** take an idea through requirements, design, implementation, continuous assessment, hardening, release and operation using the same controls. Integrate with existing spec-driven development and agent tools rather than building another coding agent.

The first executable release focuses on assessing repositories. Build mode is a later extension.

## Core principles

1. Evidence before claims. Missing or skipped evidence is not a pass.
2. Deterministic controls and scoring; AI assists discovery, interpretation and test design.
3. Critical release blockers cannot be averaged away by a high score.
4. Risk-based, capability-aware assessment; do not apply SaaS requirements to static websites.
5. Separate source inspection, isolated behavioral verification and operational verification.
6. Bind results to a commit, framework version, environment and evidence scope.
7. Read-only by default. Treat repository content as untrusted. Never execute a repository or install its dependencies outside an explicitly authorized, isolated runner.
8. Let users run the standard and reference tools independently of any proprietary product or platform.

## Foundations and philosophy

OpenReady makes proven software engineering practices accessible, measurable and actionable in the age of AI-assisted development. Our approach rests on four pillars:

- **Established industry knowledge:** draw on NIST SSDF, OWASP ASVS and SAMM, OpenSSF Scorecard, SRE, DORA and AI risk and security guidance.
- **Engineering fundamentals:** least privilege, defense in depth, simplicity, separation of concerns, data integrity, idempotency and recoverability.
- **Evidence-driven engineering:** verify outcomes, test failure paths, record uncertainty and enforce mandatory release gates.
- **Responsible AI-assisted development:** use AI to accelerate discovery and implementation without replacing deterministic policy, independent verification or human accountability.

Read [Foundations and philosophy](docs/foundations.md) for the reasoning behind the framework, its current external influences, additional references under consideration and how inspiration becomes a measurable control. These references inform OpenReady's draft; they do not establish formal compliance or endorsement.

## Proposed experience

```sh
# Proposed interfaces — not implemented
openready assess github.com/example/app --profile saas --depth repository
openready verify ./app --profile saas --output json
openready init
openready plan
openready release-check
```

An assessment should show its scope, applicable controls, observed evidence, failed and unverified controls, blocking findings, maturity outcome and prioritized remediation tasks.

## Draft v0.1 standard

The experimental control catalog, JSON schemas, reference evidence evaluator, and synthetic example are defined in the [v0.1 standard](docs/standard-v0.1.md). This validates and aggregates **adjudicated evidence**, not repository code; the automated assessment CLI remains unimplemented. The [Control Handbook](docs/control-handbook/README.md) explains why each control matters and provides design, implementation and verification guidance for developers and AI agents.

## Building in public: the OpenReady case study

OpenReady is also a living case study in taking an AI-assisted software project from inception to evidenced release. We apply our own principles, document engineering decisions and verification, and disclose setbacks and limitations rather than equating feature count or test results with production readiness. Follow the [case study](docs/development-case-study.md), [public milestones](https://github.com/Marcoby-Dev-Ops/OpenReady/milestones) and [issues](https://github.com/Marcoby-Dev-Ops/OpenReady/issues).

## Project documents

- [Foundations and philosophy](docs/foundations.md)
- [Framework outline](docs/framework.md)
- [Architecture and infrastructure decision guide](docs/architecture-and-infrastructure.md)
- [Draft v0.1 standard](docs/standard-v0.1.md)
- [Development roadmap](docs/roadmap.md)
- [Engineering lessons](docs/engineering-lessons.md)
- [Agent and contributor guardrails](AGENTS.md)

## Open-source direction

OpenReady is being built in public. The standard, control library, scoring rules, reference evaluator and fixtures are developed as independently usable open-source artifacts; the CLI is planned. Issues, pull requests and roadmap discussion belong in this repository. Hosted and managed assessment, continuous monitoring and professional remediation may become optional commercial offerings. The project is licensed under the [Apache License 2.0](LICENSE). This development draft is not a certification, a formal release or a claim of trademark status.

## Join the community

OpenReady is intended to be improved with the people who use it. You can contribute practical examples, report confusing instructions, suggest and review controls, or challenge results with reproducible evidence — no code contribution or specific AI tool is required.

- [How to contribute](CONTRIBUTING.md) and [participation guidelines](CODE_OF_CONDUCT.md)
- [How community proposals and releases are reviewed](docs/community-governance.md)
- [Report security vulnerabilities privately](SECURITY.md)

Maintained by Marcoby.
