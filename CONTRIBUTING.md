# Contribute to OpenReady

You don't need to write code to improve OpenReady. We welcome beginners, founders, experienced engineers, security reviewers and people using any development tool. The most valuable contributions explain a problem clearly, demonstrate it reproducibly and make the framework easier to use.

## Start here

- **Learn or try the draft:** read the [README](README.md), [standard](docs/standard-v0.1.md) and [roadmap](docs/roadmap.md). Reproduce the fictional example with the [reference verification guide](docs/reference-verification.md). No AI account, hosted OpenReady service or target-project access is needed.
- **Improve an explanation:** point out a confusing term, broken command, missing example or misleading claim in a [public issue](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/new/choose). Documentation fixes are welcome.
- **Report a policy or tooling problem:** reproduce it using a tiny synthetic example; include the exact revision, environment, command, expected result, actual result and limitations.
- **Suggest a control or improvement:** describe the problem and product capabilities where it matters, then compare existing controls and relevant established standards. Use the control proposal template; an issue is enough to start.
- **Share experience:** offer a sanitized lesson, synthetic fixture or feedback on your first assessment. Never upload private product code, customer data or identifying incident records.

For potential security vulnerabilities, use [private reporting](SECURITY.md), not public issues or PRs. Please follow our [participation guidelines](CODE_OF_CONDUCT.md).

## Make a contribution

1. Search existing issues and pull requests; comment on a relevant issue rather than duplicating work. For substantial changes, agree on scope first. Check the current milestone and non-goals; ideas outside it are welcome as future proposals, not unreviewed scope additions.
2. Fork the repository, create a branch from the exact current base, and make the smallest coherent change. Read [AGENTS.md](AGENTS.md) even if you're not using an agent. AI assistance is welcome; you are responsible for checking the output and respecting authorization, privacy and licensing. Do not post private prompts, reasoning transcripts or credentials.
3. For a trusted checkout, follow the [reference verification guide](docs/reference-verification.md). Record the candidate commit, commands, environment, outcomes, failed/skipped checks and limitations. A failed, skipped or unavailable check is not a pass. Do not run untrusted target code or install its dependencies as part of repository-only assessment.
4. Open a PR with the linked issue, actual change, test evidence and known risks. Don't paste raw sensitive logs; link redacted or synthetic evidence. A docs-only contribution can explain why no behavioral test is applicable; the hosted reference check is still required.
5. Respond to review, rerun any affected checks after revisions, and wait for documented maintainer acceptance. CI is necessary, not sufficient. No change is entitled to merge; reasonable alternatives and dissent are welcome.

## Changing the standard

The catalog and deterministic evaluator are authoritative; the handbook and explanations are informative. For normative changes, follow [the review and decision process](docs/community-governance.md). Include stable control IDs and versions, applicable capabilities, minimum evidence scope, blocker/severity rationale, costs and failure examples. Explain what is newly covered and what is not. Demonstrate known-good and known-bad behavior where practical and don't weaken an expectation simply to make tests pass.

Contributions are accepted under the repository's [Apache License 2.0](LICENSE). Submit only material you are permitted to contribute; credit external influences and don't imply that a mapping proves compliance.

Questions and feedback are useful contributions. We prefer one clear, reproducible example to a long list of unsupported suggestions.
