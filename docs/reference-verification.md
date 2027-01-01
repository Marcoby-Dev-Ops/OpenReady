# Reproduce reference-policy verification

This first-party check validates the catalog and exercises the reference evaluator on synthetic input. It never scans, installs from or runs a target project. It is not the future reusable assessment action (#19), a scanner accuracy benchmark or a production-readiness verdict.

## Clean local environment

Use Python 3.12.16 and Node.js 24.24.0 (for the authored synthetic lifecycle exercise). From the root of a clean revision:

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pip check
python -m tools.verify_reference --output /tmp/openready-reference
```

Direct and transitive evaluator dependencies are version-pinned. The runner image, installer and platform wheels are not a hermetic build; their observed versions are recorded in CI. The command fails on catalog validation errors, any failing or skipped unit test, zero discovered tests, missing or divergent expected fixture results, or nondeterministic repeated report bytes. The synthetic assertions live in [repository-report.expected.json](../examples/repository-report.expected.json), separate from the evaluator. Review any change to these expectations against the catalog, fixture and [human-readable example](../examples/repository-report.md), rather than updating them just to make a check pass.

## Pull request verification

The **Reference policy** job in [Reference verification](../.github/workflows/reference.yml) runs on pull requests (including stacked branches) and main pushes, with read-only contents permission, pinned first-party GitHub Actions and no supplied secrets. It checks the exact checked-out GitHub event revision (the proposed merge commit on a pull request, not necessarily the head commit), records environment and revision, and uploads the install/check logs, full synthetic report and report hash when produced. On failure, the job remains failed; an artifact or a successful upload is not a pass.

For a merge gate, require the successful **Reference policy** check on the current candidate and ensure the branch is up to date. Do not merge a candidate whose tests were skipped, whose expected fixture change has not been reviewed, or whose check is missing. The gate must be independently demonstrated with a failing candidate before issue [#2](https://github.com/Marcoby-Dev-Ops/OpenReady/issues/2) is accepted. Node.js is explicitly pinned and set up for the first-party lifecycle exercise; a skipped fixture is a failed CI verification. Additional runtimes or fixture tools must be pinned and explicitly set up when introduced.

This check does not authenticate evidence, prove detection accuracy, assess the selected repository's live environment, or authorize release. The fixture is fictional and the actual verdict must remain `example_only`.
