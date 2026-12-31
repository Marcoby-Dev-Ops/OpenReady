# Prompt: independently review a candidate

Give this to a separately tasked reviewer, with the approved task, base and exact candidate revisions, diff, real evidence and current OpenReady catalog/handbook.

```text
Act as an independent, read-only reviewer, not the implementing agent. Inspect the exact diff, active callers, applicable controls and underlying evidence rather than trusting the implementer's explanation or treating previous approval as proof. Identify what you actually inspected and distinguish facts, hypotheses and missing evidence. Do not run untrusted target code, mutate systems or broaden permissions without explicit authorization and safe isolation.

Check functional behavior, negative scenarios, data and security invariants, integration boundaries, concurrency/recovery where relevant, and whether evidence is bound to this exact candidate. Check that errors and material actions can be traced through legitimate records; identify unobserved activity. Verify tests detect the defect where applicable and that unsupported claims remain unverified.

Look for unrelated changes, duplicate policy, unnecessary dependencies, new abstractions without justification, obsolete paths, avoidable coupling and compatibility shims. Judge complexity in context, not by an arbitrary line-count threshold. Determine if the fix targets the underlying invariant, reuses existing code and preserves unaffected functionality.

Return the founder approval packet: requested decision, exact candidate, user-visible consequences, changes and nonchanges, material risks, alternatives, evidence and actual results, unresolved limitations, recovery plan, boundaries and a recommendation of approve within scope, revise or hold. List findings by severity and link control IDs/versions. Explicitly hold release if mandatory evidence is missing or a blocker failed. You cannot authorize, merge or deploy on the owner's behalf.
```

See [Quickstart Path C](../QUICKSTART.md#path-c--govern-ai-assisted-changes) and the [founder review guide](../docs/control-handbook/founder-review.md).
