# Assessment and remediation worksheet (copy and complete privately)

Use alongside the [catalog](../controls/catalog.json), [Control Handbook](../docs/control-handbook/README.md), [evidence schema](../schemas/evidence-bundle.schema.json) and [draft standard](../docs/standard-v0.1.md). This worksheet helps a reviewer adjudicate evidence; the JSON bundle is the reference evaluator input.

## Subject and scope

- Target alias / actual clean source revision:
- OpenReady checkout revision / framework and catalog version:
- Supported and excluded product capabilities (record present, absent or unknown with reasons in the JSON):
- Intended users, critical workflows and consequences of failure:
- Assessment scope (repository / verified / operational):
- Environment and authorized boundaries (read-only by default):
- Evidence collection and independent reviewer:
- Assessment timestamp / unresolved limitations:

## Per-control findings

| Control ID / version | Applicability and basis | Evidence locator / exact assertion | Observation / valid until / freshness basis | Outcome and limitation | Risk / remediation |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Distinguish source observations, suitable verified evidence, confirmed failure, missing or inconclusive evidence and reasoned non-applicability. Use actual inspectable artifacts; no model assertion or hypothetical scenario is a pass. Do not disclose raw credentials or private records.

## Architecture and infrastructure assessment

Use the [decision guide](../docs/architecture-and-infrastructure.md) (ARCH-004 through ARCH-008, MAIN-004). Record actual topology/technology and material decision locators, constraints, observed signals with measurement scope, corroborated deficiencies and simpler alternatives. Distinguish unknown requirements, unresolved architectural claims and verified design properties from actual operational results.

## Reviewable evidence

- Catalog digest / evidence bundle digest (from report):
- Authorized commands or check categories, real results, redacted locators:
- Artifact provenance, version match, observation time and justified freshness windows:
- Conflicting/stale evidence and disposition:
- Activity or error trace gaps:
- Reference evaluator result and pending/failed mandatory controls:

## Prioritized remediation

1. Address confirmed blocking risks; freeze unsafe release scope.
2. Gather missing mandatory evidence using authorized appropriate environments.
3. Fix underlying shared invariants rather than layering workarounds; track complexity and compatibility debt.
4. Address nonblocking improvements proportional to risk.

| Priority | Control / consequence | Root problem and minimal coherent fix | Verification required | Owner and status |
| --- | --- | --- | --- | --- |
| | | | | |

## Decision

- Release recommendation: approve only within proven scope / revise / hold:
- Evidence gaps, unresolved risks and excluded paths:
- Remediation sequence and accountable decision:
- Fresh revision and requalification required:

The evaluator's verdict is an eligibility recommendation, not a human decision or certificate.
