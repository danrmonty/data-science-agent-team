# Rollout

Start with the [planning interview](interview.md). The [capability catalog](buildouts.yaml) is a list of candidates. Nothing in it is installed.

```bash
python3 -m rollout.deployment
python3 -m rollout.deployment --chain batch-inference
python3 -m rollout.deployment --draft --target support-runbooks
python3 -m rollout.infrastructure --target batch-inference
python3 -m rollout.platform
```

`deployment` prints one next question from [deployment.yaml](deployment.yaml). `--draft` prints a blank plan and does not write it. `--chain` prints prerequisites for one outcome. `infrastructure` names the first capability in that chain with no evidence id. `platform` prints one binding question from [platform.yaml](platform.yaml). The procedure is [platform binding](platform-binding.md).

A skip, a blank, and `FILL` are not evidence. A finished interview is not a release.

Before enabling live tools, follow [secure deployment](security.md). It binds the reviewed instruction revision, task identities, tool allowlists, approvals, network egress, and audit records outside the model's context. The three team builds remain independently deployable; a selected team receives no unlisted capability from another team.

The [example checkpoint](deployment.example.yaml) is a partial batch-score plan. Its next question is the mandate question.

Batch inference is the default model path. `realtime-inference` is not on that chain. `online-learning` is not on that chain. `support-runbooks` does not include a training job. `decision-analysis` does not include a training job, a registry, or a serving path. A request to build a dataset is not a chain.
