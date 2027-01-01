# Bounded change record (copy per task)

This is an informative handoff between implementer, independent reviewer and accountable owner. Keep it in an approved private task/PR system when it contains internal information.

## Plan and authorization

- Task/run ID; requested outcome; non-goals:
- Base revision, repository and intended environment:
- Allowed actions, permissions, budget and actions requiring fresh approval:
- Relevant control IDs/versions and rationale:
- Active owning logic/callers, trust and data boundaries:
- Proposed smallest coherent correction; alternatives and trade-offs:
- Existing code to reuse; new abstractions/dependencies justified; obsolete paths and compatibility plan:
- Critical tests and negative scenarios; recovery/rollback and irreversible consequences:
- Owner disposition and scope authorized:

## Observable activity record

Record material actions as they happen. Use safe identifiers, redacted evidence links and actual outcomes. Never collect private model reasoning, raw secrets or unnecessary payloads. Do not present a retrospective summary as a complete trace.

| Time / actor | Task or action ID | Tool/action category and target | Scope / approval ID | Actual outcome or uncertainty | Evidence / error correlation ID |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

- Unobserved activity / errors / material plan changes:
- Candidate revision, diff and files actually changed:
- Actual checks run / results / artifacts; unexecuted tests:
- Implementation or deployment environment; safe recovery record:
- New dependencies / layers / duplicated policy review and retired-path disposition:

## Independent review and founder decision

Use the [independent review prompt](../agents/review.md) and [founder approval packet](../docs/control-handbook/founder-review.md#5-founder-approval-packet). Review exact candidate and evidence independently, not the implementer's narrative alone.

- User-visible impact, what remains unchanged:
- Findings supported by evidence:
- Scope creep, architecture, reuse and complexity concerns:
- Failed/unverified controls, limitations and material risks:
- Recovery and irreversible consequences:
- Recommendation: approve within stated scope / revise / hold:
- Accountable owner's decision, exact candidate, conditions and timestamp:

A new material candidate requires refreshed review. This record is not an automated audit log and cannot establish behavior that was never observed.
