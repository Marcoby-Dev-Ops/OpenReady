# Get started with OpenReady

OpenReady v0.1 is a manual or agent-assisted engineering workflow, a draft control standard and a reference evidence evaluator. It is not an automated repository scanner, a coding agent, a verified runner or a production certificate. Use it with your preferred development tools.

## Choose your starting point

| I want to... | Start here | First useful output |
| --- | --- | --- |
| Check an existing application | [Assessment prompt](agents/assess.md) and [assessment worksheet](templates/assessment.md) | Scoped findings, missing evidence and prioritized fixes |
| Turn an idea into software | [Planning/implementation prompt](agents/build.md) and [project brief](templates/project-brief.md) | Approved scope, risks, design and acceptance tests |
| Control what my coding agent changes | [Change record](templates/change-record.md) and [independent review prompt](agents/review.md) | Exact change, evidence, reuse/complexity review and owner decision |

You can use the markdown templates and [Control Handbook](docs/control-handbook/README.md) without installing anything. For a scored evidence report, use the reference evaluator below. For an example of code, testing and a remediation decision, run the [synthetic lifecycle exercise](examples/lifecycle-demo/README.md).

## First five minutes: experience the policy

Use a trusted, reviewed checkout of this OpenReady repository. Record its revision with `git rev-parse HEAD`; do not run untrusted target software or install its dependencies to perform this exercise. A clean checkout should include the files linked here.

The reference tooling is tested with Python 3.12.16; the optional local lifecycle exercise uses Node.js 24.24.0. Create a virtual environment and install only OpenReady's declared development dependencies:

```sh
python -m venv .venv
# Activate the virtual environment for your shell (for example, source .venv/bin/activate).
python -m pip install -r requirements-dev.txt
python tools/evaluate.py --validate-catalog
python tools/render_handbook.py --check
```

Create an empty fictional assessment. The all-zero identifier below is for practice only, not a real source revision.

```sh
python tools/new_assessment.py --repository synthetic/practice --revision 0000000000000000000000000000000000000000 --profile "Practice only" --synthetic > practice-evidence.json
python tools/evaluate.py practice-evidence.json > practice-report.json
```

Open the report. Every control starts **unverified** (all capabilities unknown and no evidence); the actual verdict is `example_only`, and the simulated verdict is `insufficient_evidence`. A zero exit status means the evaluator ran, not that a release is safe. Try the existing fictional repository example to see a blocking finding:

```sh
python tools/evaluate.py examples/repository-evidence.json > practice-blocked.json
```

Missing evidence never counts as a pass. A high score cannot compensate for a failed or unverified mandatory control. The score measures verified evidence coverage, not quality, safety or maturity.

## Path A — Assess an existing project

1. Choose an access-restricted directory outside all Git checkouts, public/shared folders and unapproved cloud sync. Save your private copy of the [assessment worksheet](templates/assessment.md), evidence bundle, reports and agent outputs there. The practice files above are fictional; real assessment artifacts can contain sensitive findings and must not be committed or uploaded without explicit authorization and sanitization. Record the target's exact clean revision, supported capabilities, environment, scope and authorized boundaries. Use a redacted project alias instead of credentials or private information.
2. Ask your reviewing agent to follow the [assessment prompt](agents/assess.md), or inspect the project yourself. Start read-only with the catalog and handbook. Do not execute target code, install target dependencies, send private source to an unapproved provider or access live customer records.
3. Generate a blank evidence bundle using your **actual** target revision (40 or 64 lowercase hexadecimal characters) and a descriptive profile. Omit `--synthetic` for a real assessment; use it for simulations. The initializer creates no findings. From the trusted OpenReady checkout, the following example for a POSIX shell creates a fresh private directory under your home directory. Confirm that this location is outside any Git checkout and is not shared or synced; choose another approved private location if needed. On other shells, create an equivalent access-restricted directory and use its absolute path for both files.

   ```sh
   umask 077
   assessment_dir=$(mktemp -d "$HOME/openready-assessment.XXXXXXXX")
   python tools/new_assessment.py --repository my-project --revision YOUR_ACTUAL_COMMIT_HASH --profile "Declared product scope" > "$assessment_dir/assessment-evidence.json"
   ```

   Replace `YOUR_ACTUAL_COMMIT_HASH` before running. For a local Git target, read its revision and status using `git -C /path/to/target rev-parse HEAD` and `git -C /path/to/target status --short`; assessment must correspond to inspected content, not a dirty working tree mislabeled as its HEAD.

4. Adjudicate the capability states and reasons. Add only actual inspectable evidence using the [evidence schema](schemas/evidence-bundle.schema.json) and [standard](docs/standard-v0.1.md). The timestamp initialized by the tool is draft creation time; set it to the actual assessment time when finalizing. Record accurate environment, locator, assertion, control version, outcome and limitations. Include the actual evidence observation time, justified validity deadline and freshness basis together; do not credit expired or undated positive evidence. A historical assessment date does not prove current readiness. Review every ownership boundary, including individual user-scoped data in single-tenant products. Positive source observations don't satisfy behavioral or operational minimum scope.
5. In the same shell, run `python tools/evaluate.py "$assessment_dir/assessment-evidence.json" > "$assessment_dir/assessment-report.json"`. If resuming later, set `assessment_dir` to the actual private directory first. Read `verdict`, `failed_blockers`, `pending_blockers`, each control state, scope and limitations. Review findings and prioritize remediation by consequences, not by maximizing the score.
6. Plan authorized changes using Path C, then create a fresh assessment for the new revision. Re-adjudicate evidence; do not relabel old tests or remove historical failures to claim success.

## Path B — Plan a new project

1. Copy the [project brief](templates/project-brief.md) into the private assessment/work directory described above and fill it out: the problem, intended users, workflows, material data, scope, non-goals and failure consequences. Mark uncertain capabilities unknown.
2. Use the [planning/implementation prompt](agents/build.md) with the catalog, handbook and brief. Ask the agent to turn applicable controls into design requirements and verification scenarios, explaining the simplest appropriate architecture and trade-offs.
3. Review the proposal before any implementation. Select one bounded feature or milestone as a change record (Path C).
4. As code becomes available, use Path A to collect actual evidence. A design plan or generated test cannot prove that a control has passed. No automated project scaffolding is provided in this draft.

## Path C — Govern AI-assisted changes

1. One implementing agent or developer copies the [change record](templates/change-record.md) to access-restricted storage outside public checkouts and completes it: scope, current code, proposed reuse, alternatives, data and authority risks, verification and recovery.
2. Approve the scoped work or ask for revision. The implementer records real actions, failures, actual diff, tests and evidence links as work progresses. Preserve activity gaps rather than inventing records.
3. Give a separately tasked reviewer the same approved brief, exact candidate revision and diff, and original evidence. Use the [review prompt](agents/review.md). The reviewer inspects the implementation independently, examines duplicated logic and needless layers, and tests only with explicit authorization in an appropriate isolated environment.
4. Receive a plain-language approval packet and choose approve within scope, revise or hold. Approval of implementation is not approval to release or mutate production.
5. Retain the reviewed record, exact revision and limitations; if the candidate materially changes, rerun relevant verification and obtain new review.

The [founder review guide](docs/control-handbook/founder-review.md) explains activity traceability, error correlation, complexity review, privacy and accountability. Automated agent activity capture and universal code-complexity thresholds are not implemented.

## What is still missing?

Real automatic repository discovery, scanner integration, remote assessment, controlled verification runners, validated detection accuracy, release gates in your own CI, and hands-on independent usability validation are future work. The existing evaluator aggregates human-adjudicated inputs; it does not independently authenticate those inputs. Optional AI assistance must not grant itself authority or replace evidence.
