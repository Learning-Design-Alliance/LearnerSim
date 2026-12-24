# Versioning LearnerSim

The simulator is versioned as one thing: the model (its code, its release base, its registries) and the paper that
reports it. V1 is **1.0.0**. Each published version is a git tag (`v1.0.0`) and a research release of the paper with
the same version number; `main` may run ahead of the latest tag. (D0028)

## What a tag records

Each tag's entry in `CHANGELOG.md` records, so that a version can be rebuilt and checked:

- the simulator commit the tag points at;
- the release base's digest (`model/release_base.py`) and the fast tier's reference digest (`checks/reference/`);
- the hash of the target registry (`model/targets.yaml` and its parts);
- the paper's release version and DOI (each published version is a new release with its own DOI, superseding the
  last, plus the concept DOI that always points at the latest).

Pushing the tag also creates the version's GitHub release (`.github/workflows/release.yml`), with its text taken from
that changelog entry by `tools/release_notes.py`, so the entry must be on `main` before the tag is pushed.

## What kind of change moves which number

| version | what moves it | what else it needs |
|---|---|---|
| **patch** `1.0.z` | A correction that leaves every published number within seed noise: a bug fix with no output change, a documentation or check fix, a mechanism added behind a switch that is off by default | An errata line in the changelog; the paper's numbers are unchanged |
| **minor** `1.y.0` | Recalibration; a change to the release base's settings; an adopted rival; new targets; a mechanism switched on | A D-record and the new digests; the paper's tables rebuilt from their provenance with a changes section; if a headline number or verdict moves, the paper's audit and reproduction are run again |
| **major** `2.0.0` | A structural change: the state estimator replaced, a mechanism replaced by another form, the contributor data shape (`steward/schema.json`) changed incompatibly | As for minor, and a migration note |

**Batched patches.** Corrections found in the first weeks after a release are batched into one or two patch versions,
not one release per fix. Until then they sit in the changelog's "Unreleased" section.

**No version needed.** A rung change (a mechanism's evidence moving it from one rung to the next) and a read of
held-out data with no model change need no version: the board records them, dated against the version they were
judged on, and they join the paper at the next minor version.

## Daily versions

Between the numbered versions, a **daily version** may come out on a day when something changed. Its number is its date:
`2026.12.27`, tagged `v2026.12.27`; a second one that day is `2026.12.27.1`. It is published with that day's version of the
open learning model (`learning-model-living` in the learning-research-reports repository), which has its own DOI, not with
a paper. Its `CHANGELOG.md` entry says what changed since the last version of either kind. The table above still decides the
next numbered version, counting every change since the last numbered one.

## Issues and pull requests

A pull request that should ship in a particular version carries a `target-version:` label: `target-version:patch`,
`target-version:minor` or `target-version:major` (`.github/labels.json`). The label says what the change is under the
table above; the maintainers decide which release it goes in. A change that would move the release base is minor at
least, and waits for the monthly validation (CONTRIBUTING.md).

Tags are made by the maintainers, never by a contributor's pull request.
