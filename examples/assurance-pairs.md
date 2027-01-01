# Synthetic assurance pairs — ownership, replay, promotion

These small first-party Python fixtures exercise three actual engineering properties without a service, network, real identities, target dependencies or production data. They complement the [lifecycle exercise](lifecycle-demo/README.md) and follow the [benchmark fixture policy](../docs/benchmark-fixture-policy.md). They are **not** a complete implementation of the controls or a benchmark of scanner accuracy.

## Scenarios and ground truth

| Control | Good safeguard | Seeded defect | Same check set |
| --- | --- | --- | --- |
| SEC-005 v3 — tenant and owner isolation | Direct read and count filter both boundaries | Accept any matching ID; count all records | 5 cases; 3 seeded failures |
| REL-007 v1 — replay-safe external operations | Match prior operation and payload; return same simulated receipt | Send each repetition independently | 4 cases; 2 seeded failures |
| DEP-005 v1 — release artifact integrity | Match intended revision and SHA-256 of bytes before simulated promotion | Promote unverified candidate | 3 cases; 2 seeded failures |

The known-good implementation satisfies the exact checked scenario, not the entire normative control. For example, replay safety here is sequential and in-memory, not durable or concurrent; promotion is a double, not real CI/CD. SEC-005 uses a supplied synthetic principal, not an authentication system, and covers reads/counts only. These bounds are retained in the generated evidence.

## Reproduce

Use a trusted OpenReady source revision and the pinned reference tooling in [reference verification](../docs/reference-verification.md). The fixtures use Python's standard library plus OpenReady's existing evaluator dependency; no new package is needed.

```sh
python -m examples.assurance_pairs bad
# Expected exit 1: 5 passed, 7 failed across the same 12 scenarios.
python -m examples.assurance_pairs good
# Expected exit 0: all 12 pass.
python -m examples.assurance_pairs ambiguous
# Expected exit 0: no scenarios run; all capabilities unknown.
python -m unittest discover -s tests -p test_assurance_pairs.py -v
```

Inspect the JSON transcript. A different failure set or changed independently pinned expectation is rejected rather than labeled expected evidence. The fixture binds its three reviewed control versions; a changed catalog version requires explicit fixture re-adjudication, never silent relabeling. These checks are not transcript authentication. The ambiguous variant is an uninspected fictional scope, not a successful test.

To obtain evidence bundles (place scratch files outside real assessment storage):

```sh
python -m examples.assurance_pairs bad --evidence > bad-evidence.json
python -m examples.assurance_pairs good --evidence > good-evidence.json
python -m examples.assurance_pairs ambiguous --evidence > ambiguous-evidence.json
python tools/evaluate.py bad-evidence.json
python tools/evaluate.py good-evidence.json
python tools/evaluate.py ambiguous-evidence.json
```

The evidence command succeeds only for a valid fixture collection, not for a production-ready product. Every bundle is synthetic and bound to a canonical digest of variant and fixture source. The fixed timestamp is illustrative, not evidence about a real target.

| Result | Known-bad | Known-good | Ambiguous |
| --- | --- | --- | --- |
| Executed scenario results | 5 pass, 7 fail | 12 pass | No evidence |
| SEC-005, REL-007, DEP-005 | Failed | Observed (partial) | Unverified |
| Actual verdict | example_only | example_only | example_only |
| Simulated verdict | blocked | insufficient_evidence | insufficient_evidence |
| Verified-evidence score | 0 | 0 | 0 |

Other controls stay unverified or justified not applicable to the declared fictional scope. Tests check exact failure sets, rejection of inconsistent or incomplete transcripts, identical scenario expectations, deterministic synthetic bundle bytes, report states and CLI exit status. The explicit good-case limitation is intentional: fixing the demonstration defect is not sufficient proof of all security/reliability/deployment requirements.
