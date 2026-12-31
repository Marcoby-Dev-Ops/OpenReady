# Capability-based application

OpenReady assesses technical guarantees, not product categories. A commerce application and a workflow automation application have different business purposes but can share ownership boundaries, persistence, lifecycle transitions, externally visible effects, failure handling and operational duties. Use the same control IDs and evidence policy and adapt the scenario to the product's actual capabilities. Do not prescribe a particular database, queue, identity provider, payment processor or AI model.

## Fictional profiles

These examples are entirely synthetic, not descriptions or assessments of specific products. The declared capabilities are illustrative and must be discovered and confirmed in real assessments.

| Capability | Subscription commerce service | Governed workflow automation service |
| --- | --- | --- |
| HTTP API, authentication, multiple tenants, persistent data | Present | Present |
| User input, runtime service, background jobs, external writes | Present | Present |
| Direct payment processing | Present | Absent |
| Agentic AI | Absent | Present |

| Result | Commerce | Workflow automation |
| --- | ---: | ---: |
| Applicable controls | 53 | 54 |
| Shared applicable controls | 51 | 51 |
| Not applicable | 3 | 2 |

The three agent-specific controls (SEC-009, REL-006, GOV-004) apply only to the workflow profile. The two payment-specific controls (DATA-004, DATA-005) apply only to the commerce profile. GOV-002 applies to both because each performs consequential external actions; routine actions can use bounded standing authorization rather than per-action human approval. Unknown capabilities remain unresolved; they are not treated as absent.

## Same guarantee, different scenario

| Control | Commerce scenario | Workflow automation scenario |
| --- | --- | --- |
| SEC-005 Tenant and owner isolation | A customer cannot access another company's orders, including derived counts. | A workspace cannot retrieve another workspace's run history through API, search or a background job. |
| SEC-008 Session and account lifecycle | A revoked linked identity cannot access a customer account. | A replaced delegated connection cannot be revived by a stale refresh or grant. |
| SEC-010 Visibility and disclosure boundaries | A private customer note cannot be exported by an unauthorized member. | A private draft cannot become shared merely because software suggests it. |
| DATA-006 Authoritative record lifecycle | A delayed update cannot reactivate an ended subscription outside authorized policy. | A delayed update cannot reopen a cancelled run outside authorized policy. |
| DATA-007 Record and artifact identity | Two catalog items with the same label remain distinct; missing receipts are explicitly unavailable. | Two generated documents with the same label remain distinct; a missing reference never resolves to another document. |
| REL-001 Visible outcomes | A failed order persistence step is not shown as completed. | An operation that completed externally but failed to save its result is not blindly repeated. |
| REL-004 Scheduled authorization parity | A scheduled customer-specific action cannot use revoked authority. | A scheduled workflow cannot outlive its authorized access or bypass interactive protections. |
| REL-007 Replay-safe external operations | Repeated checkout requests cause one authorized fulfillment. | Overlapping dispatches cause one authorized external document operation. |
| REL-008 External outcome reconciliation | Lost fulfillment response is reconciled before any retry. | Lost external action response is reconciled before any retry. |
| GOV-002 Informed approval | A routine authorized fulfillment cannot exceed the approved account or amount. | A consequential publishing action cannot use approval for a changed destination or content. |
| DEP-005 Release artifact integrity | The deployed checkout artifact is the one reviewed and verified for promotion. | The deployed worker artifact is the one reviewed and verified for promotion. |
| GOV-005 Risk-based operational acceptance | Observe representative checkout, fulfillment and failure outcomes. | Observe representative interactive and scheduled operations, including recovery. |

Evidence requirements remain the same property and minimum scope; the concrete assertion and locator differ. Record supported entry points and rationale for excluded scenarios. A source review can identify a safeguard, but cannot prove a behavioral or operational guarantee merely by locating code.

## Run the reference examples

From the project root with the development dependencies installed:

```sh
python tools/evaluate.py examples/commerce-service-evidence.json
python tools/evaluate.py examples/workflow-service-evidence.json
```

Both input bundles explicitly simulate the same failed lifecycle control (DATA-006), a passing replay-safety control (REL-007) and one product-specific source observation. The policy reports `example_only` and simulated `blocked` for both, while payment and AI controls are selected differently. These are not completed product assessments, executed behavioral tests or scanner benchmarks. No live operational evidence is supplied.

## Revisions and limitations

The capability-based refinement expanded the earlier draft to 50 controls. Seven new controls (SEC-010, DATA-006, DATA-007, REL-007, REL-008, DEP-005, GOV-005) and seven strengthened controls (SEC-005, SEC-008, DATA-003, REL-001, REL-004, ARCH-003, GOV-002) address portable engineering guarantees. Revised controls increment their individual version; old evidence must be re-adjudicated, not automatically accepted. The draft framework version, domain weights, schemas and evaluator logic are unchanged. Historical coverage scores are not directly comparable after the catalog changes.

The architecture and dependency refinement subsequently adds six universal controls (ARCH-004 through ARCH-008 and MAIN-004), bringing the draft to 56. All six apply to both synthetic profiles; architectural choices and complexity are assessed relative to product capabilities, not stack preferences. See [architecture and infrastructure decision guide](architecture-and-infrastructure.md).

Capability declarations are manual for now. The existing conjunctive capability model is intentionally simple; complex applicability, finer-grained profiles, severity calibration, automated discovery and real detection benchmarks remain future work. Product-specific acceptance criteria can strengthen the baseline without being imposed on unrelated products.
