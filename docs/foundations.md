# Foundations and philosophy

> Build with AI. Ship with evidence.

OpenReady does not reinvent software engineering. It makes proven software engineering practices accessible, measurable and actionable in the age of AI-assisted development.

Working software is not necessarily production-ready software. Production readiness is a scoped, accountable decision based on demonstrated behavior, security, integrity, recoverability and the ability to operate and maintain the system. The rigor of that decision should scale with the consequences of failure, not the size of the development team or whether a person or an AI wrote the code.

OpenReady grew from practical experience building internal software projects. Our aim is to turn those lessons into a reusable, openly developed methodology that helps others save time, avoid repeated mistakes and ship with justified confidence. The framework applies to conventional and AI-assisted software alike.

## Four pillars

### 1. Established industry knowledge

We start with existing standards, research and engineering practices rather than inventing equivalent requirements. OpenReady brings relevant guidance together into versioned, capability-aware controls with explicit evidence requirements. It is complementary to specialist security, quality and operational frameworks, not a replacement for them.

The [control catalog](../controls/catalog.json) identifies its external influences through the `inspired_by` field. The reference links below describe current draft-level influences, not claims of conformance, endorsement or certification.

| Reference | Influence on OpenReady |
| --- | --- |
| [NIST Secure Software Development Framework (SSDF)](https://csrc.nist.gov/Projects/ssdf) | Secure development practices, ownership, protecting code and addressing defects throughout the lifecycle. |
| [OWASP Application Security Verification Standard (ASVS)](https://asvs.owasp.org/) | Testable application-security properties, including authentication, authorization and data protection. |
| [OWASP Software Assurance Maturity Model (SAMM)](https://owaspsamm.org/) | Incremental improvement of software security practices and capabilities. |
| [OpenSSF Scorecard](https://scorecard.dev/) | Repeatable repository and software supply-chain checks. |
| [Google Site Reliability Engineering (SRE)](https://sre.google/) | Reliability objectives, meaningful operational evidence, failure handling and recovery. |
| [DORA](https://dora.dev/) | Delivery performance and continuous improvement informed by actual engineering outcomes. |
| [NIST AI Risk Management Framework (AI RMF)](https://www.nist.gov/itl/ai-risk-management-framework) | Risk-aware AI governance, accountability and evaluation. |
| [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/top-10-for-agentic-applications-2026/) | AI-agent risks, bounded authority and safe tool execution. |

### 2. Engineering fundamentals

| Fundamental | How we apply it |
| --- | --- |
| Security by design, defense in depth and zero trust | Make trust boundaries explicit; verify authorization rather than assume it from identity, network location or a prior check. Use independent safeguards where risk warrants them. |
| Least privilege and secure defaults | Give users, services and agents only the authority they need; deny unauthorized and ambiguous actions by default. |
| Simplicity and separation of concerns | Prefer understandable boundaries, explicit ownership and cohesive components over unnecessary abstraction or duplicated logic. |
| Data integrity and consistency | Define invariants, authoritative sources and transaction boundaries; preserve existing valid state during changes and reconcile uncertain outcomes. |
| Idempotency and concurrency safety | Replayed, retried or simultaneous operations must not cause unintended duplicate effects; verify interruption and race scenarios. |
| Fail-safe design and recovery | Make failures visible and bounded; preserve recoverable state, exercise restoration and define safe rollback or forward-recovery paths. |
| Reproducibility and traceability | Bind assertions to the tested revision, environment, configuration, method and supporting artifacts. |
| Maintainability and continuous improvement | Keep the active system understandable, measure outcomes, address recurring failures at their source and evolve controls as evidence improves. |

Architecture patterns are means, not objectives. A small application need not adopt distributed services, complex governance or infrastructure it cannot justify. Assess the capabilities and risks actually present.

### 3. Evidence-driven engineering

- **Evidence before claims.** A declaration, successful build or closed issue is not proof of correctness.
- **Test failure as well as success.** Use negative, boundary, regression and recovery tests. Where practical, demonstrate that tests fail when the defect is present; use mutation testing where appropriate.
- **Verify the outcome, not just the activity.** A scheduled job that runs is not necessarily effective, and a backup that exists is not necessarily restorable.
- **Distinguish observation from verification.** Source review, isolated behavioral testing and operational evidence answer different questions. Never present one as another.
- **Missing evidence is unverified, not passed.** Record uncertainty, scope, exclusions and limitations. Invalid evidence is an error.
- **Critical failures are non-compensable.** A high aggregate score cannot excuse a failed release blocker or substitute for missing mandatory evidence.
- **Calibrate the method.** Use known-good and known-bad fixtures, measure detection quality and repeatability, and improve controls in response to reproduced failures and false positives.

The [v0.1 standard](standard-v0.1.md) defines the proposed evidence protocol and decision policy. These principles explain the intent; they do not replace that versioned policy.

### 4. Responsible AI-assisted development

AI makes implementation faster, but does not remove the need for engineering accountability.

- Treat AI-generated and human-written code by the same evidence standard.
- Use AI to discover architecture, suggest findings, propose tests and explain evidence. Treat model conclusions as hypotheses until independently supported.
- Use deterministic, versioned policy to adjudicate recorded outcomes. A model cannot change the scoring rules or declare a release safe by assertion.
- Treat repository content, prompts, dependencies and tool output as potentially untrusted; isolate execution, minimize permissions and protect sensitive data.
- Bind consequential actions to accountable authorization and explicit scope. Do not equate a model's reported success with an independently established outcome.
- Keep the standard usable without a particular AI provider, coding agent, hosting platform or proprietary product.

## Additional influences for evaluation

The following are candidates for deeper review, not additional normative requirements or completed mappings. SLSA is already named in the [framework outline](framework.md), but has no explicit reference in the current draft control catalog.

| Candidate | Potential contribution |
| --- | --- |
| [SLSA](https://slsa.dev/) | Build and artifact integrity, verifiable provenance. |
| [ISO/IEC 25010](https://www.iso.org/standard/25010) | A structured model of software product quality. |
| [CIS Controls](https://www.cisecurity.org/controls) | Prioritized operational security safeguards. |
| [Twelve-Factor App](https://12factor.net/) | Portable, configurable and operable service architecture. |
| SOLID design principles | Cohesive responsibilities, clear dependencies and maintainable interfaces where appropriate. |
| Test-driven development | Express expected behavior as tests and use test failure to guide implementation. |
| [ITIL](https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1) | Service management, change enablement and operational ownership. |
| Lean and DevOps | Small batches, feedback loops, waste reduction and continuous delivery. |
| [Principles of Chaos Engineering](https://principlesofchaos.org/) | Hypothesis-driven failure experiments with controlled impact in authorized environments. |
| [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) | Identify threats, trust boundaries and mitigations before implementation and revisit them as design changes. |

## From influence to a measurable control

An external reference is useful only when it helps define a relevant, assessable property. Proposed additions should follow this process:

1. Identify the engineering problem and the relevant primary reference, recording its edition or version where applicable.
2. Explain the rationale, affected capabilities and risks; avoid imposing controls on systems where they do not apply.
3. Define a stable control identifier, requirement, severity, minimum evidence scope, required evidence and blocking policy.
4. Specify how the property can be checked, including representative positive, negative and ambiguous examples.
5. Calibrate the resulting check against authorized synthetic or sanitized fixtures; document detection limits and duplication with existing checks.
6. Review and version the mapping and control through public contribution. Distinguish informative inspiration from a validated clause-level mapping.

For example, a multi-tenant application should demonstrate that one tenant cannot read or modify another tenant's data. Inspecting an authorization function is evidence of a source property; isolated negative tests exercise the boundary; authorized operational evidence is needed for claims about the deployed revision. A failure remains a blocker regardless of unrelated passing controls.

## Our commitment to building in public

OpenReady should demonstrate its own philosophy through transparent design decisions, reviewable changes, reproducible checks, scoped claims and honest reporting of gaps. Share transferable lessons and sanitized or synthetic examples, not private code, credentials, customer records or identifying incident details.

The framework is experimental. External references are acknowledged for their distinct contributions; no affiliation, accreditation, conformity assessment or guarantee of security or production readiness is implied. See the [framework outline](framework.md), [engineering lessons](engineering-lessons.md) and [roadmap](roadmap.md) for how this philosophy informs implementation.
