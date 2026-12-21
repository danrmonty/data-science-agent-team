# Vocabulary library

The [model registry index](registry.md) lists [model](data-sci/) terms and [shared](in-force/) terms. The [support registry](support/registry.md) lists [support](support/) terms. Resolve a label before a plan, a record, a prompt, or a tool call.

## Two statuses

**In force.** A term a build uses as a duty, a gate, a write, or a banned synonym. Model files are `library/data-sci/in-force/<id>.md`. Support files are `library/support/in-force/<id>.md`. Shared notes use `library/in-force/<id>.md`. The scope note is the local meaning.

**Recognized.** A term from a term list that an agent may need to read. A recognized term does not create a seat, a gate, or a write. Model entries live in `library/data-sci/recognized/`. Support entries live in `library/support/recognized/`.

## Precedence

1. The in-force scope note is the local meaning. The industry sentence applies only where that note is silent.
2. The [intake build](../builds/intake.md), [model build](../builds/product.md), and [administration build](../builds/administration.md) assign duties. A recognized term does not assign a seat. A skill does not assign a seat.
3. If a build or a skill conflicts with a scope note, stop the affected action. Delivery teams record the conflict on the blackboard. Intake flags it for the responsible owner.
4. Retired labels are in [retired-labels.md](retired-labels.md). Resolved support names are in [support/conflicts.md](support/conflicts.md).

## What this library does not do

The library does not install a feature store, a registry product, or a serving stack. It does not add a seat because a word appears on a source list.

## Validate

From the repository root, after [setup](../README.md#run-the-checks):

```bash
python3 library/check_coverage.py
```

Exit 0 means every source bullet has one owner, every id is unique, and every registry row opens the right file.
