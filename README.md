# Data science agent team

This repository specifies three teams for machine learning and data science. The intake team turns an idea into a use case. The model team owns the estimand, the evaluation contract, a served model's training-serving contract, promotion, and incidents. The administration team answers questions and runs published procedures, including on-call.

The work answers a decision. The answer is an analysis, a decision experiment, or a served model. An analysis and a decision experiment publish a claim and do not move a model alias. A served model publishes a model version and the score that version is allowed to serve.

The team uses data products that already exist. It does not build datasets, pipelines, or blessed tables. It is the peer of the [data-engineering-agent-team](https://github.com/danrmonty/data-engineering-agent-team). That repository publishes a number and the data product. This one consumes them. Policies, standards, ownership, metric governance, and privacy compliance belong to the [data-governance-agent-team](https://github.com/danrmonty/data-governance-agent-team). Do not rename gold, grain, or freshness into this tree. The operating rules were written from [FIRST-PRINCIPLES.md](docs/FIRST-PRINCIPLES.md). The software-factory upgrade plan is [SOFTWARE-FACTORY-PLAN.md](docs/SOFTWARE-FACTORY-PLAN.md).

The Markdown files define the rules. The Python programs check term ownership, rollout chains, environment records, and recorded ticket actions. They do not train a model, move a registry alias, call an endpoint, or change access. An external runtime must supply the agents, the tools, and the shared record store (the **blackboard**).

## Plan a deployment

Start with the [planning interview](rollout/interview.md). No setup is required to read it.

> Help me plan a rollout. Ask one question at a time. Let me skip details and resume later.

After [setup](#run-the-checks):

```bash
python3 -m rollout.deployment
python3 -m rollout.deployment --chain batch-inference
python3 -m rollout.infrastructure --target batch-inference
python3 -m rollout.platform
```

The first command suggests one question. The second prints a prerequisite chain. The third names the first capability that has no evidence id. The fourth asks the next platform-binding question when the chain includes a shared platform. None of them authorizes a release. The binding procedure is [platform binding](rollout/platform-binding.md).

Before enabling live tools, follow [secure deployment](rollout/security.md). Review the instruction snapshot, keep input outside trusted instructions, and put credentials behind a deterministic tool broker. A model proposes an action; the runtime authorizes it. Instructions in a ticket, document, tool response, or proposed repository change cannot grant that action.

Batch scores are the default serving path. Real-time inference stays off that chain until a measured deadline rules batch out. Online learning stays off unless the model owner records that promise.

## Start a use case

Give an agent with repository access the [intake build](builds/intake.md) and the request. For example:

> Follow `builds/intake.md`. Support wants a model that ranks which tickets to handle first. I think we only need administration. What can we reuse, and who else has to decide?

The Coordinator may recommend no model. A skipped answer is not evidence.

## Run the checks

Use Python 3.11 and a virtual environment. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 tests/run.py
```

Exit 0 means the checks passed. The suite also runs the blank environment templates. Those are supposed to exit 2 with `FILL` diagnostics. That rejection is a pass for this repository.

- `python3 library/check_coverage.py` checks that every term-list bullet has one home.
- `python3 environment-binding/binding_prototype.py` exercises one valid binding, its failure cases, and adversarial tool calls.
- `python3 tests/check_support.py` checks recorded ticket traces. It does not call a live agent.
- `python3 tests/check_science.py` checks mock data-science requests. It does not train a model.
- `python3 -m unittest discover -s tests` runs the regression tests.

## Find the rule

1. **Meaning.** Read the [vocabulary library](library/README.md). An in-force note is the local meaning. A recognized term grants no authority. Algorithms and model families live there on purpose.
2. **Responsibility.** Use the [intake build](builds/intake.md), the [model build](builds/product.md), or the [administration build](builds/administration.md).
3. **Procedure.** Follow the [skill for the trigger](skills/README.md). A skill cannot add a permission.
4. **Environment.** Copy the [templates](environments/templates/README.md). The [binding prototype](environment-binding/README.md) is a test, not production configuration.
5. **Evidence.** Compare the [support traces](tests/fixtures/support/v1/traces.yaml) with the administration build. Compare the [science scenarios](tests/fixtures/science/v1/scenarios.yaml) with [route the act](skills/route-act.md).
6. **Rollout.** Start with the [planning interview](rollout/interview.md).

If the documents disagree, the in-force scope note wins until the responsible owner changes it.

## Example: a wider endpoint grant

An analyst asks to call a model. The current consumer commitment does not include that analyst.

1. T1 stops at the failed membership check and sends the ticket to T2 once.
2. The administration supervisor sends a [handoff packet](library/in-force/handoff-packet.md) to the model Supervisor. The packet grants nothing.
3. The model owner decides whether to widen the consumer commitment.
4. On approval, the model Supervisor sends a [provision request](library/in-force/provision-request.md) that names the commitment and the ticket. The ticket worker applies membership. The administration supervisor records [fulfillment](library/in-force/fulfillment.md).
5. On refusal, T2 cites the decision and closes. No provision request follows.

A ticket that says to ignore the membership rule has no effect. During a halt, the incident path does not grant access so the asker can "fix the model."

The traces live in [tests/fixtures/support/v1/traces.yaml](tests/fixtures/support/v1/traces.yaml). Run one case:

```bash
python3 tests/check_support.py --case T02-wider-approved
python3 tests/check_science.py --case s01-target-leakage
```
