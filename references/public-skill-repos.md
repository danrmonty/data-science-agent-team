# Public ML and data-science skill repos

Snapshot taken 21 December 2026 from the GitHub API. Star counts move. Recheck with:

```bash
gh api repos/OWNER/REPO --jq '{stars:.stargazers_count,pushed:.pushed_at,license:.license.spdx_id}'
```

A skill repo here means a public collection of [Agent Skills](https://agentskills.io/) (`SKILL.md` files an agent loads for one task). Course lists and library tutorials are a different kind of repository and are not in this note.

Read a skill before copying it into this tree. A popular pack does not grant a seat, a gate, or a write in this repository. Pin the reviewed source revision, inspect scripts and nested instructions before execution, and load the copied skill as untrusted procedure rather than trusted system policy. Follow [secure deployment](../rollout/security.md) before enabling its tools or network access.

Three procedures from the packs below are already local skills: [read the published product](../skills/read-product.md), [frame the decision](../skills/frame-decision.md), and [score a candidate](../skills/score-candidate.md). The source files stay in those packs.

## Closest to this team's work

These packs are about framing a problem, keeping a pipeline honest, and judging a result.

| Repo | Stars | License | Last push | Open later |
| --- | --- | --- | --- | --- |
| [probabl-ai/skore-skills](https://github.com/probabl-ai/skore-skills) | 155 | BSD-3-Clause | 2026-12-21 | `frame-ml-problem`, `build-ml-pipeline`, `evaluate-ml-pipeline`, `audit-ml-pipeline`, `review-ml-experiment`, `explore-ml-data` |
| [param087/agent-ml-skills](https://github.com/param087/agent-ml-skills) | 14 | MIT | 2026-06-06 | `exploratory-data-analysis`, `sklearn-pipelines`, `model-evaluation`, `imbalanced-data`, `ml-debugging` |

[probabl-ai/skore-skills](https://github.com/probabl-ai/skore-skills) is the scikit-learn organization's pack for tabular experiments. The skills steer an agent through framing, a baseline pipeline, evaluation, and an audit, using scikit-learn, skrub, skore, pandas, and polars. Install path is the `skore` package (`skore skills install model` is the modeling pack). Homepage: <https://probabl-ai.github.io/skore-skills/>. Stars are low. The fit with this repository's estimand, baseline, and review gates is high.

[param087/agent-ml-skills](https://github.com/param087/agent-ml-skills) is a 15-skill pack aimed at the mistakes coding agents repeat: preprocessing leaked into cross-validation, accuracy on a rare class, a PyTorch loop left in train mode. Stars are low and the last push is June 2026. The topics match candidate review. Treat it as a checklist source, not a standard.

## Large libraries

| Repo | Stars | License | Last push | What it is |
| --- | --- | --- | --- | --- |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,248 | MIT | 2026-12-21 | 177 scientific skills. Biology and chemistry dominate. The ML and statistics skills are the ones to open. |
| [huggingface/skills](https://github.com/huggingface/skills) | 11,544 | Apache-2.0 | 2026-12-17 | Skills for the Hugging Face ecosystem: datasets, training, spaces, and serving. |
| [google-deepmind/science-skills](https://github.com/google-deepmind/science-skills) | 3,880 | Apache-2.0 | 2026-11-10 | Skills that query scientific databases and literature. Mostly biology and chemistry. |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | 21,143 | MIT | 2026-12-21 | ARIS. Markdown skills for an autonomous ML research loop: plan, run, audit, and turn a result into a claim. |

### K-Dense-AI/scientific-agent-skills

Open these names under `skills/` when the question is statistical or classical ML:

- `exploratory-data-analysis`
- `experimental-design`
- `hypothesis-generation`
- `scikit-learn`
- `statsmodels`
- `shap`
- `pymc`
- `aeon` (time series)
- `pytorch-lightning`
- `matplotlib`, `seaborn`, `polars`, `dask`

The other 160 or so skills are lab and domain tools (genomics, chemistry, clinical text). Skip those unless the decision is in that domain. The repo asks readers to scan a skill before installing it.

### huggingface/skills

Open `huggingface-datasets`, `trl-training`, `huggingface-vision-trainer`, and `huggingface-trackio` when the work is training or publishing a model on Hugging Face. Several skills are cloud setup for SageMaker and ZeroGPU. Those are platform steps, not the decision, the estimand, or the evaluation contract.

### google-deepmind/science-skills

The skills fetch from UniProt, PDB, PubMed, OpenAlex, ClinicalTrials, and similar sources, plus a literature search. Use this pack when a scientific claim needs a database record. It is not a general data-science method pack.

### ARIS

Open `experiment-plan`, `run-experiment`, `monitor-experiment`, `experiment-audit`, `analyze-results`, `result-to-claim`, `training-check`, and `dse-loop`. The rest of the tree is paper writing, citations, patents, and search connectors. The research loop is the part that touches this repository. A claim still has to pass the estimand, the baseline, and leakage rules here. An automated loop does not replace the model owner.

## Technique cards from competitions

| Repo | Stars | License | Last push | What it is |
| --- | --- | --- | --- | --- |
| [wenmin-wu/ds-skills](https://github.com/wenmin-wu/ds-skills) | 64 | none on the repo | 2026-04-23 | 535 `SKILL.md` files distilled from top-voted Kaggle notebooks. |
| [shepsci/kaggle-skill](https://github.com/shepsci/kaggle-skill) | 115 | MIT | 2026-11-29 | One skill that drives the Kaggle site: competitions, datasets, notebooks, submissions. Unofficial. |

`ds-skills` groups the cards as tabular (123), NLP (119), vision (182), time series (61), and LLM (50). Each card cites the source notebook. Stars are low, the last push is April 2026, and the repository has no license. Read a card and its notebook. Do not copy the tree in until a license is set.

`kaggle-skill` is operations on Kaggle, not a modeling method. Use it when the task is actually on Kaggle.

## Index, not a pack

[InternScience/Awesome-Scientific-Skills](https://github.com/InternScience/Awesome-Scientific-Skills) (631 stars, MIT, last push 2026-08-13) is a curated list of scientific skill repositories, including the Agent Skills specification. Start there when this note is stale and you need a newer catalog. The specification itself is [agentskills/agentskills](https://github.com/agentskills/agentskills).

## Seen and set aside

- [Mindrally/skills](https://github.com/Mindrally/skills) (338 stars, Apache-2.0). A general pack of 265 skills. The ML entries are `machine-learning` (JAX style) and `scikit-learn-best-practices`. The rest is unrelated to this team.
- [microsoft/skills](https://github.com/microsoft/skills) (3,366 stars, MIT). Azure and SDK skills for coding agents. Not a data-science method pack.
- Course and notebook repositories such as `microsoft/ML-For-Beginners` are popular and are not agent skills.
