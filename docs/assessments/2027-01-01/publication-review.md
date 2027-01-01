# Public release review — January 1, 2027 (bounded snapshot)

**Subject:** [`81d88000aeaa58a4f56eb977d30cc338d8529c33`](https://github.com/Marcoby-Dev-Ops/OpenReady/commit/81d88000aeaa58a4f56eb977d30cc338d8529c33), tree `69bc059f0387331a1284e4d61df72455d665d3d9`. **Status: partial verification, not authorization to tag or publish.** Review undertaken on January 1, 2027 (Pacific) for [#7](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/7). This is a dated audit snapshot, not ongoing monitoring or evidence for later changes. No private source, systems, records, search patterns or raw sensitive evidence are reproduced.

## Publication surface snapshot

Enumerated repository refs and retained Actions run/artifact inventories via GitHub, starting from branch and PR refs, run heads and revision IDs embedded in verification artifact names. Recursively followed commit parents, enumerated distinct trees and fetched the unique text blobs; reviewed titles, bodies, commit messages and comments. After #34 and #35 merged, refreshed the ref inventory and newly reachable commits, trees, files and metadata. Directly downloaded every retained artifact ZIP at the snapshot, checked its archive integrity, decoded and searched every member; retrieved job logs for all listed attempts. These are targeted pattern checks, not a comprehensive general-purpose secret scanner. The target patterns cover known private project/customer/supplier markers, service hostnames, credential-like prefixes, private-key headers, token-shaped values, embedded passwords, credential assignments and email/IP-like strings. No raw patterns or matching payloads are public.

| Surface | Actual snapshot coverage | Result |
| --- | --- | --- |
| Ref inventory | 13 branch refs, 12 PR head refs; two open PR merge refs at the initial snapshot; none after merging. 48 distinct root revisions in the refreshed inventory of refs and retained CI revisions. | Enumerated; no tags or releases returned. |
| Reachable history and trees | 55 initial + 4 subsequent distinct commits; 163 initial + 6 additional unique text file contents retrieved and scanned; no unavailable file contents in the reviewed set. | No targeted matches. Commit message text also checked. |
| Discussion text | 35 issues/PR records, bodies of 12 PRs, 29 conversation comments at refreshed snapshot; initial review/inline-comment inventory empty. | No targeted matches. |
| Retained Actions artifacts | 31 ZIP archives downloaded (none expired); 151 UTF-8 member files, 1,313,282 uncompressed bytes (environment, check/install logs, report JSON and report digest). | All archives passed ZIP integrity check; no targeted matches in actual member contents. |
| Retained Actions job logs | 31 listed jobs/attempts, 937,762 decoded characters. | All retrieved; no targeted matches. |
| Release assets | No release or tag returned by enumerated endpoints. | No published tagged release asset to inspect at snapshot. |
| Examples | Included in reachable blob review. | First-party synthetic material and bounded historical self-assessment; no private target code included in inspected content. |

Limitations: GitHub-visible reachable objects and retained artifacts/logs only. Deleted or inaccessible history, hidden/unreachable objects, expired artifacts, external caches/forks, revisions of edited discussion records, account/author metadata, other unenumerated surfaces and novel secrets are not proven clean. No scanning service or dedicated secret scanner was available in this review. A pattern hit requires adjudication; absence of a hit is not proof of absence. A final current-snapshot release check and complete sanitization disposition remain required; any private finding must be reported via the [private vulnerability procedure](../../../SECURITY.md), not quoted in a public issue. No deployment or external operation was performed.

## Dependency, license and provenance inventory

The repository contains the Apache-2.0 license. The reference implementation uses the six exact Python dependency versions in [requirements-dev.txt](../../../requirements-dev.txt); the first-party Node fixture has no package manifest or third-party npm package dependency. Checked installed distribution metadata, included license file names, and project ownership/source links on the package index. Local pinned Python 3.12.16 and Node 24.24.0 matched the reference environment; `python -m pip check` exited zero. The official index release pages are linked below; license identifiers are from installed distribution metadata, not a legal opinion or proof of provenance signatures.

| Distribution | Exact version and source | Declared license | Included license file observed |
| --- | --- | --- | --- |
| attrs | [26.1.0](https://pypi.org/project/attrs/26.1.0/) | MIT | LICENSE |
| jsonschema | [4.26.0](https://pypi.org/project/jsonschema/4.26.0/) | MIT | COPYING |
| jsonschema-specifications | [2025.9.1](https://pypi.org/project/jsonschema-specifications/2025.9.1/) | MIT | COPYING |
| referencing | [0.37.0](https://pypi.org/project/referencing/0.37.0/) | MIT | COPYING |
| rpds-py | [2026.6.3](https://pypi.org/project/rpds-py/2026.6.3/) | MIT | LICENSE |
| typing-extensions | [4.16.0](https://pypi.org/project/typing-extensions/4.16.0/) | PSF-2.0 | LICENSE |

The [reference workflow](../../../.github/workflows/reference.yml) declares contents read-only, disables checkout credential persistence and runs only first-party verification. Confirmed all four pinned full action commit IDs match their respective upstream GitHub release tag refs on the review date; fetched each LICENSE at the exact pinned revision (MIT). These are GitHub-maintained upstream actions, not vendored source.

| Action | Verified upstream tag | Exact pinned revision |
| --- | --- | --- |
| actions/checkout | [v4.2.2](https://github.com/actions/checkout/tree/v4.2.2) | `11bd71901bbe5b1630ceea73d27597364c9af683` |
| actions/setup-python | [v5.6.0](https://github.com/actions/setup-python/tree/v5.6.0) | `a26af69be951a213d495a4c3e4e4022e16d87065` |
| actions/setup-node | [v4.4.0](https://github.com/actions/setup-node/tree/v4.4.0) | `49933ea5288caeca8642d1e84afbd3f7d6820020` |
| actions/upload-artifact | [v4.6.2](https://github.com/actions/upload-artifact/tree/v4.6.2) | `ea165f8d65b6e75b540449e92b4886f43607fa02` |

Limits: installed license declarations and upstream tag identity are not the same as verifying package attestations, package archive hashes, all transitive embedded/native code notices, runner-image identity or vulnerabilities. Version pins alone do not provide a hermetic build. A complete current dependency/advisory assessment is not performed (`pip check` only verifies dependency compatibility); no zero-vulnerability claim. Third-party reference sources are linked and described in the [reference register](../../reference-register.md); no external standards or checklists are bundled or reproduced. Before a distribution package is published, verify actual redistribution contents and applicable notices. Do not offer legal-compliance claims based on this inventory.

## Candidate disposition

The [main CI run](https://github.com/Marcoby-Dev-Ops/OpenReady/actions/runs/53179576521) passed after merging the independently reviewed fixture corrections. The exact historical reference report in [the baseline](README.md) remains at its original revision and date, rather than being relabeled as current.

Before versioning: refresh the publication review against the exact candidate, resolve dedicated secret/dependency advisory review and provenance limitations with appropriate evidence or a documented maintainer decision to hold; review the candidate catalog and scope freeze; record the final independent review and actual accountable milestone decision. The historical source-only readiness verdict remains insufficient evidence. This document cannot authorize the formal release, operational readiness, or certification.
