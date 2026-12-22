# Platform binding

This step attaches one existing platform to the model star. The star is the five standing seats and the workers they spawn. It does not create the platform, call it, or add a seat. A third star for MLOps is not allowed.

Run it after the chain is selected and before the handoff review, only when the chain includes `shared-platform`.

```bash
python3 -m rollout.platform
```

The helper prints one question from [platform.yaml](platform.yaml). It writes nothing. A skip is not a handle. Copy the answers into the [environment templates](../environments/templates/README.md). Agents read that record. They do not read this note as configuration.

`support-runbooks` and `decision-analysis` answer no to the first question. Write `platform_supplier: none` and `scoring_path: none` on that environment record.

One supplier per environment. Bind the next product as its own pass, with its own record.

## What the deck reads

The platform engineer writes the supplier and the handles. Every other seat reads the same supplier. A seat does not pick a second platform.

| Handle | Who writes | Who reads |
| --- | --- | --- |
| Supplier | Platform engineer | Every seat on a chain that includes shared-platform |
| Non-production artifact store | Platform engineer | Training worker, for lineage bytes |
| Experiment tracker | Platform engineer | Training worker appends runs. A logged metric is not the contracted score |
| Model registry | Platform engineer | Release worker, and only after the owner approves promotion |
| Production artifact store | Platform engineer | Serving worker, for a version the Release worker has already aliased |
| Evaluation store | Platform engineer records the handle. Evaluation steward keeps the definitions | Evaluation steward |
| Scoring path | Platform engineer | Serving worker and the prediction plane. The plane stays read-only |
| Prediction plane | The value stays `read-only` | The plane states a score. It does not decide |
| Promotion tool | `[release-worker]` | Release worker, after approval, and not during a halt |

Credential scope for the training worker, the serving worker, and the platform engineer stays unnamed until security decides it. A handle is not that scope. A vendor approval state, a deployment badge, or an active-version switch is not the promotion decision. The decision stays on the blackboard. The Release worker moves the alias. Follow [secure deployment](security.md): worker identities are distinct and task-scoped, approval binds the exact environment and release, and the tool broker checks these outside model context.

`shared-platform` evidence is still required: isolation, a cost limit, and restoration of a disposable artifact. `python3 -m rollout.infrastructure --target <id>` names the first capability with no evidence id. Live tools stay off until the handoff review names the builder, the operator, the disable path, and the recovery owner.

Cost limits and row limits stay `FILL` until the model owner and the platform provider set them.

## Amazon SageMaker

Read this section alone when SageMaker is the supplier. The worked record is [scenarios/sagemaker.yaml](scenarios/sagemaker.yaml).

The supplier name is `Amazon SageMaker`.

| Record | What the handle names |
| --- | --- |
| Artifact stores | Two different byte stores. Batch transform reads and writes Amazon S3, so the two handles name two S3 locations. |
| Experiment tracker | The run log. SageMaker Experiments Classic tracks runs. Current SageMaker guidance for new experiments is MLflow. Either handle is a log. A logged metric is not the contracted score. |
| Model registry | One Model Package Group in SageMaker Model Registry. The group's approval status is a vendor staging construct. The promotion decision stays on the blackboard. |
| Scoring path | On the batch path, the batch transform path. A real-time endpoint waits until `realtime-inference` is on the chain. |
| Prediction plane | Stays `read-only`. |
| Promotion tool | `[release-worker]`. A SageMaker execution role is not the holder. |

This repository does not create a domain, a training job, a model group, or a transform job.

## DataRobot

Read this section alone when DataRobot is the supplier. The worked record is [scenarios/datarobot.yaml](scenarios/datarobot.yaml).

The supplier name is `DataRobot`.

| Record | What the handle names |
| --- | --- |
| Artifact stores | Two handles. Production and non-production stay different stores. |
| Experiment tracker | The Workbench experiment whose Leaderboard lists the trained models. A Leaderboard score is not the contracted score. A model marked Prepared for Deployment was selected on a partial sample and then trained again, and that preparation unlocks holdout. The evaluation worker still scores the contracted split. The badge does not move the alias. |
| Model registry | A registered model and its versions in the DataRobot Registry. Registering a version does not promote it. |
| Scoring path | The deployment in a prediction environment. Batch scoring is the path while the chain is `batch-inference`. The deployment approval status is not the promotion decision. |
| Prediction plane | Stays `read-only`. |
| Promotion tool | `[release-worker]`. |

DataRobot's monitoring agent is not a seat.

This repository does not create an experiment, register a model, or start a deployment.

## Dataiku

Read this section alone when Dataiku is the supplier. The worked record is [scenarios/dataiku.yaml](scenarios/dataiku.yaml).

The supplier name is `Dataiku`.

| Record | What the handle names |
| --- | --- |
| Artifact stores | Two handles. Production and non-production do not share one writable store. |
| Experiment tracker | Dataiku Experiment Tracking. Code-based tracking uses the MLflow Tracking API. A logged metric is not the contracted score. |
| Model registry | The Dataiku Model Registry. A version state of in production, or waiting for approval, is not the promotion decision. |
| Scoring path | While the chain is `batch-inference`, the handle names the batch score path the platform engineer assigns. It does not name an API Node deployment. When `realtime-inference` is selected, point it at an API Node deployment. The API Deployer can change the active version of a service, and it can run more than one version at once. A change that affects a consumer is a promotion and waits for the owner. A canary waits for `promotion-control`. |
| Prediction plane | Stays `read-only`. |
| Promotion tool | `[release-worker]`. |

API infrastructures have lifecycle stages, including development and production. Use that split for the prod and nonprod handles. The API Deployer is not a seat.

This repository does not create a project, a model, or a deployment.

## After the handles

Return to the chain. A finished binding is not a release.
