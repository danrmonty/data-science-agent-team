# Software Factory Maturity Plan

This document is a review plan. It does not change a seat, a gate, a write, a fixture, or a CI job. Implementation starts only after a human approves this plan.

The operating rules stay in [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md). The suite stays `python3 tests/run.py`. That suite checks the specification. It does not evaluate a live agent ([FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) line 259).

Audit baseline: `main` at `14bb948`. `python3 tests/run.py` exited 0. GitHub reported `main` unprotected, required checks off, and zero pull requests.

## 1. Purpose and measurable goals

This repository specifies three teams. Unattended agents will copy whatever the tree currently allows. Two jobs follow.

1. Safe 24/7 specification maintenance. An agent can edit Markdown and Python. CI must fail when a load-bearing gate, fixture, or generated library file drifts.
2. A path to live runtime verification. A later harness must run a toy published data product, check leakage and the split, and store metrics and lineage. Live tools, promotion, and production credentials stay outside this repository until a human handoff review.

Each goal below is an end state. A goal is done only when its row in section 3 passes, including the mutant.

| Id | End state | Why it is measurable |
| --- | --- | --- |
| G1 | `python3 tests/run.py` fails when `tools/emit_library.py` would change any file under `library/`. | Exit code and a diff of generated files. |
| G2 | `python3 tests/run.py` fails when a `docs/FIRST-PRINCIPLES.md` section 13.2, 13.3, or 13.4 evaluation-failure bullet is absent from `builds/intake.md`, `builds/product.md`, or `builds/administration.md`. | Exit code and a named missing bullet. |
| G3 | Support, template, and infrastructure checkers fail closed. Empty traces, a T2 claim with no record id, a mixed ticket with one fulfillment, a refused packet resent under a new name, a missing `--dir`, and missing chain evidence each produce a non-zero exit. | Exit code and a named diagnostic. |
| G4 | An agent that opens the repository can load a short `AGENTS.md` that names the load order and `python3 tests/run.py`, and that file does not add a seat, a gate, or a write. | File exists. Coverage and the suite still exit 0. |
| G5 | Science fixtures reject a missing promised fairness slice and a missing required calibration report. Intake fixtures cover every section 13.2 evaluation failure. The seven required runbooks exist as files and have traces. | `python3 tests/check_science.py`, a new intake checker, and support traces exit 0. Mutants fail. |
| G6 | A specification change reaches `main` only through a pull request. CI is a required check. A reviewer who did not author the diff records a verdict. | GitHub branch protection, required `Repository checks`, and a recorded review. |
| G7 | A local deterministic harness consumes one toy published data product, runs one analysis and one training job, and writes metrics, lineage, and a leakage/split report. | Harness command exit 0 and named artifacts. Mutant leaked or mis-split data fails. |
| G8 | Unattended agents may merge only changes that keep G1–G3 green and that do not change a promise, an evaluation gate, a human gate, or a promotion rule. Those classes always wait for a human. | The human-gate table in section 4, plus a PR label or checklist that CI can read. |

G1–G3 are the first lock. G7 is the runtime path. G8 is the merge boundary for every later PR.

## 2. Phased implementation roadmap

Each PR is independent. A later PR starts only after the previous PR is on `main`. No PR in this roadmap enables live tools, writes a production alias, or invents credential scope.

`docs/SOFTWARE-FACTORY-PLAN.md` itself is not part of those PRs. After this plan PR merges, later PRs implement the work.

### PR 1 — Fail-closed specification gate

**Touches**

- `tests/run.py`
- `tests/check_support.py`
- `tests/test_support.py`
- `tests/fixtures/support/v1/traces.yaml`
- `environments/templates/check_templates.py`
- `rollout/infrastructure.py`
- `tests/test_rollout.py`
- a new checker, for example `tests/check_spec_sync.py`
- `builds/intake.md`, `builds/product.md`, `builds/administration.md`, only to restore section 13 evaluation-failure bullets that the new sync check requires

**Does**

1. Lock the generator. After a temporary emit of `tools/emit_library.py`, `library/` must match the committed tree. CI fails on drift.
2. Lock section 13 to the builds. Every evaluation-failure bullet in `docs/FIRST-PRINCIPLES.md` sections 13.2, 13.3, and 13.4 must appear in the matching build. Restore any bullet the current builds omit, including the intake bullet `A refusal stops unrelated work.`
3. Fail closed in `tests/check_support.py`:
   - zero traces
   - a T2 claim with no record id
   - a mixed ticket with one fulfillment
   - a refused packet resent under a new name
4. Fail closed in `environments/templates/check_templates.py` when `--dir` is omitted. Today that path prints `pass a template directory with --dir` and exits 0.
5. Fail closed in `rollout/infrastructure.py` when the selected chain still has a missing evidence id. Today `python3 -m rollout.infrastructure --target batch-inference` prints the gap and exits 0.
6. Add the new checker to `tests/run.py`. Keep `python3 tests/run.py` as the single suite command.

**Does not touch**

- `library/` note text, except a generator lock that proves the current emit is a no-op
- `docs/FIRST-PRINCIPLES.md` meaning
- `skills/`
- `AGENTS.md`
- science scenario content, except a later PR
- `.github/workflows/checks.yml` permissions
- any runtime harness
- GitHub branch protection (human setting; see PR 4)

**Exit**

`python3 tests/run.py` exits 0 on the restored tree. Each G1–G3 mutant in section 3 exits non-zero.

### PR 2 — Agent load path, missing fixtures, runbook bodies

**Touches**

- `AGENTS.md` (new)
- `README.md`, one short link to `AGENTS.md` and to `tools/emit_library.py`
- `tests/fixtures/science/v1/scenarios.yaml`
- `tests/check_science.py`
- a new intake fixture file and checker, for example `tests/fixtures/intake/v1/scenarios.yaml` and `tests/check_intake.py`
- `tests/run.py`
- seven runbook files, for example under `runbooks/`
- `tests/fixtures/support/v1/traces.yaml`
- `library/support/in-force/runbook.md` only if a path citation is required

**Does**

1. Add `AGENTS.md`. Load order: `docs/FIRST-PRINCIPLES.md`, the matching build, `skills/resolve-label.md`, then the skill for the trigger. Required command: `python3 tests/run.py`. The file adds no seat, gate, or write.
2. Document `python3 tools/emit_library.py` so an agent edits the generator, then regenerates, rather than hand-editing generated notes.
3. Add science scenarios for a missing promised fairness slice and a missing required calibration report. Extend `decide()` only as far as those two gates.
4. Add intake fixtures for every section 13.2 evaluation failure.
5. Add the seven required runbook bodies named in `library/support/in-force/runbook.md`: endpoint membership, empty workspace, leaver, mover, group hygiene, incident attachment, and research reply. Add support traces that execute the allowed path and the failed-check path.

**Does not touch**

- promotion rules, human gates, or promise definitions
- `environment-binding/binding_prototype.py` tool policy
- runtime training code
- branch protection
- live agent packages

**Exit**

`python3 tests/run.py` exits 0. G4 and G5 mutants fail closed.

### PR 3 — Local deterministic runtime verification harness

**Touches**

- a new harness directory, for example `harness/`
- a toy published data product fixture, for example `tests/fixtures/harness/v1/`
- `tests/run.py` or a documented harness command that CI also runs
- `requirements.txt` only if a pinned, reviewed dependency is required

**Does**

1. Name one toy published data product. Do not build a warehouse table. The harness consumes the fixture.
2. Run one analysis and one training job from fixed inputs.
3. Write artifacts: metrics on the contracted split, a lineage record, and a leakage/split report.
4. Fail when the fixture leaks the target, trains on the future, or places the same entity on both sides of the split.
5. Keep the harness local and deterministic. No network. No production credentials. No registry alias move.

**Does not touch**

- live model registries, ticket systems, or identity providers
- `docs/FIRST-PRINCIPLES.md` promises
- support fulfillment tools
- GitHub branch protection

**Exit**

The harness command exits 0 on the clean fixture and writes the named artifacts. Each G7 mutant exits non-zero and writes a failed report.

### PR 4 — Cold-review guardrails

**Touches**

- `.github/workflows/checks.yml` only to keep `contents: read` and to add a review-evidence job if needed
- `.github/CODEOWNERS` (new)
- `.github/pull_request_template.md` (new)
- `AGENTS.md`, to name the review path

**Does**

1. Keep the existing pinned Actions and read-only contents permission.
2. Add a pull-request template that records: suite result, mutant result, author, reviewer, and whether the diff changes a promise, an evaluation gate, a human gate, or a promotion rule.
3. Add CODEOWNERS for `docs/FIRST-PRINCIPLES.md`, `builds/`, `skills/route-act.md`, `skills/review-candidate.md`, and `library/data-sci/in-force/`.
4. Document the human steps that files cannot perform: enable branch protection on `main`, require `Repository checks`, and forbid direct pushes.

**Does not touch**

- checker logic from PR 1
- harness logic from PR 3
- any live deployment

**Exit**

A pull request that changes a gated file cannot merge without the required check and a recorded review. G6 evidence is the GitHub protection state plus one sample PR.

### Later, after G7

A live agent package, a real blackboard, and a production tool broker stay out of this plan’s merge path. [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 7 and [rollout/security.md](../rollout/security.md) already require a handoff review, named owners, and adversarial trials in the target environment. Those trials need a runtime this repository does not host.

## 3. End-of-editing goal-to-test matrix

Run these after the matching PR lands. A goal is unmet if the pass command fails or if the mutant still exits 0.

Mutant commands run on a throwaway copy. Do not commit the breakage.

### G1 — Generator lock

| Item | Command or action | Pass condition |
| --- | --- | --- |
| Pass | `python3 tests/run.py` | Exit 0. Suite output includes the generator-lock check. |
| Pass | `python3 tools/emit_library.py` on a copy, then `diff -rq library <copy>/library` | No content diff. |
| Mutant | On a copy, edit one sentence in `library/data-sci/in-force/leakage.md` and run `python3 tests/run.py` | Non-zero exit. Diagnostic names generator drift or the changed path. |

### G2 — Section 13 to builds sync

| Item | Command or action | Pass condition |
| --- | --- | --- |
| Pass | `python3 tests/run.py` | Exit 0. |
| Pass | `python3 tests/check_spec_sync.py` if that checker exists, else the suite | Exit 0. Every section 13.2–13.4 evaluation-failure bullet is present in the matching build. |
| Mutant | On a copy, delete `A refusal stops unrelated work.` from `builds/intake.md` and run `python3 tests/run.py` | Non-zero exit. Diagnostic names the missing intake bullet. |
| Mutant | On a copy, delete `A second critic or a sixth seat appears.` from `builds/product.md` and run the suite | Non-zero exit. Diagnostic names the missing model-build bullet. |

### G3 — Fail-closed checkers

| Item | Command or action | Pass condition |
| --- | --- | --- |
| Pass | `python3 tests/check_support.py` | Exit 0. Trace count is greater than 0. |
| Pass | `python3 environments/templates/check_templates.py --dir environments/templates` | Exit 2. Stdout starts with `not ready:` and contains `FILL slot(s)`. `tests/run.py` treats that rejection as a pass. |
| Pass | `python3 -m rollout.infrastructure --target batch-inference` on the blank worksheet | Non-zero exit. Stdout names the first missing capability. |
| Mutant | `python3 tests/check_support.py --traces` against a file whose `traces` list is empty | Non-zero exit. |
| Mutant | Feed `check_trace` a T2 `research-reply` with `evidence: []` | The checker reports an error. The suite fails if that trace is in the fixture file. |
| Mutant | Feed a mixed ticket that receives one fulfillment for two asks | The checker reports an error. |
| Mutant | Feed a refused packet resent under a new name | The checker reports an error. |
| Mutant | `python3 environments/templates/check_templates.py` with no `--dir` | Non-zero exit. |
| Mutant | Point `rollout.infrastructure` at a worksheet whose evidence values are `Skip` | Non-zero exit. A skip is not evidence. |

### G4 — Agent load path

| Item | Command or action | Pass condition |
| --- | --- | --- |
| Pass | `test -f AGENTS.md && python3 tests/run.py && python3 library/check_coverage.py` | All exit 0. `AGENTS.md` names `python3 tests/run.py` and the load order. |
| Mutant | On a copy, delete `AGENTS.md` after PR 2, then run the suite if PR 2 added a presence check | Non-zero exit. If the presence check is prose-only, the human reviewer rejects the PR. Prefer a presence check in `tests/run.py`. |

### G5 — Fairness, calibration, intake, runbooks

| Item | Command or action | Pass condition |
| --- | --- | --- |
| Pass | `python3 tests/check_science.py` | Exit 0. Output includes the fairness-slice case and the calibration case. |
| Pass | `python3 tests/check_intake.py` | Exit 0. Every section 13.2 evaluation failure has a fixture. |
| Pass | `python3 tests/check_support.py` | Exit 0. Traces cover the seven required runbooks. |
| Pass | `test -f runbooks/endpoint-membership.md` and the other six runbook files | All seven files exist. |
| Mutant | On a copy, set the fairness scenario to a missing promised slice and force `expect: promotion-eligible` | `python3 tests/check_science.py` exits non-zero. |
| Mutant | On a copy, remove the calibration scenario’s required report and force eligibility | Science checker exits non-zero. |
| Mutant | On a copy, delete one intake fixture for `A vague idea produces a fabricated target or a request to both teams.` | Intake checker exits non-zero. |
| Mutant | On a copy, delete `runbooks/research-reply.md` | Suite exits non-zero. |

### G6 — Cold review and required CI

| Item | Command or action | Pass condition |
| --- | --- | --- |
| Pass | GitHub branch protection on `main` | Protection enabled. Required check: `Repository checks`. Direct pushes blocked. |
| Pass | Open a documentation-only PR | `Repository checks` runs and succeeds. A reviewer who did not author the diff records a verdict. |
| Mutant | Attempt a direct push to `main` after protection is on | GitHub rejects the push. |
| Mutant | Open a PR that makes `python3 tests/run.py` fail | Required check fails. Merge stays blocked. |

G6 needs a human GitHub setting. A file-only PR cannot finish G6.

### G7 — Local runtime harness

| Item | Command or action | Pass condition |
| --- | --- | --- |
| Pass | The harness command named in PR 3, for example `python3 -m harness.run --fixture tests/fixtures/harness/v1` | Exit 0. Artifacts exist: metrics, lineage, leakage/split report. Lineage names the toy published data product, the code revision, and the evaluation contract. |
| Pass | Re-run the same command | Same metrics and the same lineage ids. |
| Mutant | Run the harness on a fixture whose feature is the target | Non-zero exit. Report names target leakage. |
| Mutant | Run the harness on a time-ordered decision that trains on later rows | Non-zero exit. Report names temporal leakage or a split failure. |
| Mutant | Run the harness on a new-entity decision that places the same id on both sides | Non-zero exit. Report names entity leakage. |

### G8 — Human merge boundary

| Item | Command or action | Pass condition |
| --- | --- | --- |
| Pass | Read the PR template on a promise-changing PR | The template marks the change as human-gated. The PR stays unmerged until a human review. |
| Pass | Read the PR template on a checker-only PR that keeps G1–G3 green | The template marks the change as eligible for unattended merge after CI and cold review. |
| Mutant | Open a PR that edits `library/data-sci/in-force/human-gate.md` or `docs/FIRST-PRINCIPLES.md` section 2.4 and labels it unattended | Review rejects the label. The PR does not merge without a human. |
| Mutant | Open a PR that edits `skills/review-candidate.md` to allow a leaked candidate to reach the Release worker | Suite or cold review fails. The PR does not merge. |

### Suite smoke, every PR

```bash
python3 -m pip install -r requirements.txt
python3 tests/run.py
```

Pass: exit 0 and `All repository checks passed.`

## 4. Human gates and non-goals

### What an unattended agent may merge

After G6 is on, an unattended agent may merge a pull request only when all of these hold:

- `python3 tests/run.py` exits 0 on the PR head.
- The matching mutants in section 3 still fail closed.
- A reviewer who did not author the diff records a pass.
- The diff does not change a promise, an evaluation gate, a human gate, a promotion rule, a seat, or a write.
- The diff does not enable live tools, add a credential, or move a model alias.

Examples of eligible work: a checker bugfix, a fixture that encodes an existing rule, a generator regeneration that leaves meaning unchanged, a runbook typo that adds no step.

### What always requires a human

These changes wait for the named human, even when CI is green.

| Change | Human |
| --- | --- |
| Task, label, estimand, evaluation contract, training-serving contract, consumer commitment, served-version immutability, online-learning permission | Model owner ([FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 2.4; [library/data-sci/in-force/human-gate.md](../library/data-sci/in-force/human-gate.md)) |
| Promotion onto the production alias, a canary or A/B test that a consumer can see, a retrain or prediction backfill into a published surface, acceptance of known training-serving skew | Model owner |
| A new administration runbook, or a change that adds a step, an apply, or a readable source | Administration owner |
| Credential scope for workers other than the prediction plane | Security, still unnamed ([FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 8) |
| Enabling live tools, a pilot audience, or a handoff review | Builder, operator, disable-path owner, and recovery owner ([FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 7) |
| Branch protection, required checks, and who may merge to `main` | Repository owner |
| This plan, and any later change to G1–G8 | Repository owner |

A non-prod authorization does not satisfy a human gate. A skipped interview answer is not evidence. A passing offline score does not promote a model.

### Non-goals

- This plan PR implements no checker, fixture, workflow, or library change.
- This repository still does not train a production model, move a registry alias, call an endpoint, or grant access.
- The harness in PR 3 is a local proof on a toy published data product. It is not a production training platform.
- Numeric service objectives, retention, cost limits, and row limits stay environment facts. This plan does not invent them.
- Peer repositories for data engineering and data governance stay outside this tree.
- A recognized algorithm name still grants no seat, gate, or write.

## 5. Approval

Dan reviews this plan first. After approval, implement PR 1 only. Do not start PR 2 until PR 1 is on `main` and the G1–G3 matrix passes.
