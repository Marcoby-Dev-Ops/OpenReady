# Security reporting

OpenReady is a public development draft, not a production service, automated security scanner or certification. Its policy and tooling can still contain vulnerabilities or misleading assurance behavior.

## Report privately

Use GitHub's [private vulnerability reporting](https://github.com/Marcoby-Dev-Ops/OpenReady/security/advisories) (Security and quality → Advisories → Report a vulnerability). Private reporting is enabled. Do not disclose sensitive vulnerabilities in public issues, pull requests, discussions, comments or CI logs.

Include, where safe:
- Affected OpenReady revision/version and component.
- The security or assurance impact, expected and actual behavior, and prerequisites.
- A minimal **synthetic, non-sensitive** reproduction, preferably using a disposable environment.
- Any suggested mitigation and disclosure constraints.

Never send credentials, private keys, customer records, live exploit payloads, raw production logs or third-party private source. If the reporting interface is unavailable, do not publish the finding: use a non-sensitive public request for maintainers to establish a private contact method, with no vulnerability details. Do not use OpenReady's repository to report another organization's vulnerabilities; contact its authorized disclosure channel.

## Scope and coordination

Report issues such as unauthorized access, unsafe execution, unintended sensitive data handling or policy defects that could incorrectly turn insufficient evidence into a readiness claim. Routine non-sensitive bugs, documentation suggestions and general control proposals belong in public issues.

Only test systems you own or are expressly authorized to test. Do not access live data, disrupt services, attempt to obtain other users' records, or perform unauthorized tests. Maintainers will triage reports, seek reproduction, assess impact, coordinate fixes and agree on appropriate disclosure with reporters where feasible. Public summaries should be sanitized and avoid unresolved exploit details. There is no promised response or remediation SLA, bug bounty, or ongoing support commitment for this development draft.
