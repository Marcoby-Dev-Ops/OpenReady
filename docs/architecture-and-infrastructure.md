# Architecture and infrastructure decision guide

OpenReady's architecture ideology is **fitness for purpose, proportional complexity and accountable evolution**. The aim is to deliver the intended outcomes with the least sufficient complexity while preserving required security, reliability, recoverability and maintainability. Neither a minimal architecture nor a sophisticated one is an end in itself.

This guide applies to both Assess and Build. It is informative: the [catalog](../controls/catalog.json), [architecture controls](control-handbook/architecture.md) and [maintainability controls](control-handbook/maintainability.md) define the requirements and version-bound rationale. This guide does not mandate a technology stack, supplement the scoring policy, or establish evidence that an application works.

## Ideology and controls

| Principle | Control | Why it matters |
| --- | --- | --- |
| Technology is a means, not an outcome | ARCH-004 | Choose supported technologies for their fit to observed or intended requirements, not fashion or agent preference. |
| Complexity must earn its place | ARCH-005 | Distribution and additional infrastructure create costs as well as capabilities. |
| Boundaries should contain change | ARCH-006 | Recognizable responsibilities and explicit contracts help people and agents make localized, reviewable changes. |
| Decisions must outlive the conversation | ARCH-007 | Preserve why a consequential decision was made and compare it with what actually runs. |
| Design for realistic growth and operation | ARCH-008 | Capacity, recovery, costs and operator responsibilities matter as much as feature delivery. |
| Every dependency and implementation path has a carrying cost | MAIN-004 | Reuse existing capability and safely retire unnecessary code rather than continuing to layer new solutions. |

The [founder review guide](control-handbook/founder-review.md) applies when an architecture change needs authorization. Do not treat approval of a design idea as permission to deploy or modify production.

## Build: make decisions before implementation

Start with the supported product workflows, failure consequences, skill/maintenance constraints, expected demand, operating budget, existing investments and trust/data boundaries. Ask what must be true now, what is merely anticipated, and what evidence would change the decision.

| Decision | Starting question | Reasons to choose a more specialized approach |
| --- | --- | --- |
| Language and framework | Can a supported, familiar existing ecosystem meet the requirements? | Specialized workloads, compatibility, security, ecosystem or deployment constraints. |
| Data storage | What data shape, access patterns, ownership, consistency and recovery are required? | Demonstrated access or durability characteristics not adequately served by the existing store. |
| Application structure | Can a cohesive single deployable application or modular monolith meet the requirements? | A necessary independently deployable, scalable or isolated responsibility with clear ownership. |
| Asynchronous work | Can the work safely finish in the request or existing process? | Long-running, bursty, retryable or separately constrained workloads that need a worker or durable queue. |
| Packaging and hosting | What is the simplest reproducible, supportable deployment? | Isolation, portability, compatibility, operating constraints or verified deployment needs. Containers are one option, not an architectural obligation. |
| Infrastructure orchestration | Can a managed host, single host or existing orchestration provide sufficient operation and recovery? | An evidenced scheduling, scaling, isolation, availability or automation requirement. |
| Managed versus self-operated components | Who can operate, patch, monitor and recover the component within the budget? | Required control, compliance, availability, cost or portability constraints. |

A service is not a microservice just because it has its own container. A modular monolith can be containerized and scaled; independently deployed services can still be inseparable if they share incompatible change, data or release boundaries. Evaluate actual contracts and coordination requirements instead of deployment labels.

A concise design record for a significant choice should answer:

- What problem is this solving? Which capability and constraint require it?
- What is the current design and simplest sufficient alternative?
- Why is the chosen option preferable? What new cost, operational duty, failure mode or dependency does it introduce?
- What scope, ownership, security and data boundaries change?
- What assumptions or measurements support the decision? What would trigger reevaluation?
- Who accepts the choice, how will it be verified, and how reversible is it?

The record can be a short entry in the [project brief](../templates/project-brief.md) or a durable decision record linked to the code. Material changes warrant review; trivial edits need not create separate ADRs.

## Assess: measure, investigate, then adjudicate

1. Establish the exact candidate, authorized scope, product requirements and supported capabilities. Inventory actual reachable entry points and topology (ARCH-001 and ARCH-002); do not infer active functionality from filenames.
2. Locate material choices, boundaries, ownership and their rationale. Trace representative critical workflows and dependency directions, and compare accepted and actual architecture.
3. Measure when useful, recording the method, revision, file types, size units, exclusions (generated, vendored, archived, build output, test-only as appropriate), and limits of discovery. Metrics such as file size, direct dependency count, cycles, service count or shared storage are investigation signals, never universal pass/fail thresholds.
4. Corroborate each finding with the actual requirement, code/configuration evidence, consequence and proportionate alternatives. Distinguish necessary complexity (product requirements), accidental complexity (avoidable responsibilities or costs), and historical complexity (live compatibility obligations or obsolete paths). A justified complex design is not a deficiency, and a simple design can still be unsafe.
5. Record the control ID/revision, scope, assertions, locators, limitations and disposition. A repository-scope design result cannot establish actual scalability, availability, recovery, cost or behavioral correctness.
6. Report blockers first, then material architecture risks, evidence gaps and debt, with an independently reviewable remediation order. Do not automatically refactor, replace stacks or delete suspected unused code during assessment.

### Consistent adjudication

Use the existing [evidence policy](standard-v0.1.md), not subjective one-to-five grades. An independently reviewed, suitable positive assertion at the minimum repository scope can establish the specific design requirement. Material uncertain claims, incomplete tracing or missing evidence remain unverified; a documented confirmed deficiency is a failure. Raw observations without adequate corroboration are observations only. These six candidate controls are universal and nonblocking at revision 1; the existing security, integrity, reliability, deployment and other mandatory controls still govern release. Evidence of a critical defect must be recorded against the applicable blocker, not downgraded into architectural debt.

| Control | Suitable positive evidence | Confirmed deficiency example | Unresolved example |
| --- | --- | --- | --- |
| ARCH-004 | Source-backed technology inventory and documented fit/alternatives | A redundant material technology imposes avoidable obligations despite meeting no additional constraint | Technology lifecycle or claimed capability not established |
| ARCH-005 | Actual topology with justified responsibilities and distribution costs | Claimed independent service release is contradicted by required coordinated releases and lacks another justification | Isolation or scale rationale not established |
| ARCH-006 | Traced representative responsibilities and dependency contracts | Demonstrated circular coupling causes unrelated changes to break a critical path | Size outlier or possible cycle without a source trace |
| ARCH-007 | Material decisions correspond to the active implementation or justified exceptions | Implemented material boundary contradicts an accepted active decision without an owned exception | Current decision owner/status or active path cannot be determined |
| ARCH-008 | Proportionate workload, ownership, budget, recovery and reassessment plan | Documented design conflicts with an established operating constraint without a mitigation | Capacity forecast untested; actual throughput remains unknown |
| MAIN-004 | Material dependencies justified and consumer scope traced | Demonstrated redundant active dependency with no useful distinction and material avoidable cost | Library has no static imports but dynamic loading is possible |

These examples are illustrative adjudication aids, not a complete benchmark and not sufficient by themselves for a pass. Verify the complete applicable requirement.

## Cross-product fairness

- A static documentation site can use hosted static files and negligible operational infrastructure. It need not add a backend, database, container or queue to satisfy architecture requirements.
- A small command-line tool can use its language's standard library, local storage and a reproducible distribution artifact; a minimal design note and traced dependencies may be sufficient.
- A transactional application might use a single database, modular API and a dedicated background worker where necessary for bounded asynchronous work.
- A high-volume distributed processing service may justifiably separate data ownership, failures and deployment cycles and need more extensive operational evidence.

Each may satisfy the same six design controls by demonstrating fit to its own requirements; neither monoliths nor microservices receive a bonus. Conversely, any may fail if its design demonstrably conflicts with supported requirements. Performance, security and recovery claims follow their own minimum evidence scopes and applicability.

This remains draft guidance. Calibrate real reviewer agreement and false positives with synthetic known-good, known-bad, ambiguous cases and varied stacks before introducing finer-grained quality ratings. Counts or coverage scores under different catalog digests are not directly comparable. Do not interpret a high coverage score as a code-quality grade or readiness certification.
