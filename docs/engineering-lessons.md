# Engineering lessons

OpenReady distills practical experience from building internal software into generally applicable engineering controls. These lessons inform the draft standard; they are not claims of verified capability or current production status.

| Engineering lesson | Application to OpenReady |
|---|---|
| Map requirements to evidence | Connect established public standards to concrete, versioned controls, evidence requirements and gaps. |
| Make release gates mandatory | Establish non-compensable gates for authorization, tenant isolation, durable execution, recovery and equivalent guarantees for interactive and scheduled work. |
| Assess the active system | Identify reachable, supported surfaces rather than archived or speculative functionality. |
| Bind evidence to what was tested | Record the exact source revision, environment, scenario assertions, verification results and limitations. |
| Measure meaningful outcomes | Evaluate operational results rather than counting activity alone. |
| Repeat quality checks | Define repeatable pre-merge and release checks with explicit conditions and recorded exclusions. |
| Assess maturity by capability | Distinguish capability maturity from the overall release decision; missing mandatory evidence blocks higher maturity. |
| Enumerate authorization boundaries | Inventory reachable routes and fail checks when an applicable authorization policy is absent. |
| Verify changes before release | Check builds, schema and migration consistency, database behavior and user journeys in authorized isolated environments. |
| Enforce execution safety | Validate that test workflows target authorized non-production environments before any execution. |

Additional cross-product lessons: distinguish authoritative record lifecycle from the transport that delivers updates; resolve objects by stable identity; apply visibility policy to derived data; treat uncertain external effects as a reconciliation problem; bind authority to specific credential generations and actions; and require risk-appropriate operational acceptance evidence. These are expressed as shared guarantees rather than product-specific implementation mandates. See [capability-based application](capability-based-application.md) for worked synthetic examples.

Use established public references and synthetic or deliberately sanitized fixtures to translate these lessons into portable controls. Never include private source code, repository locations, customer records, credentials, identifying incident details or unresolved vulnerability specifics. Validate each control independently; experience informs the design but does not replace evidence.
