# D0028 The contributor kit: how anyone contributes, and the checks that hold it

Recorded 25 Nov 2026. Decided by the maintainer (David): the repository opens to contributors with V1's release, and
the kit below is ready on that day.

**Decision.**

- **Anyone may take any issue or start any study, without prior approval.** The contributor pre-registers the study
  in `experiments/<study-id>/preregistration.md`, committed before any result, runs it, and submits the outputs. A
  contribution merges when the automatic checks pass and a maintainer approves the output (CODEOWNERS; two approvals
  for defaults, bands or the scorer once a second maintainer is named). Merges are ordinary merge commits, so a plan
  and its results stay in separate commits. A new switch merges off by default and joins the release base only by
  the monthly validation, which the maintainers run on sealed data; contributors never read held-out data or seeds,
  and an agent never merges.
- **Three new checks in CI** (`.github/workflows/ci.yml`, job `contributor-checks`):
  - `tools/check_prereg.py`: the commit that first added a study's pre-registration is a strict ancestor of the
    commit that first added each of its result files. Ancestry, not dates, because dates are set by the committer.
    Studies recorded before the kit (`model/diag/`) are not in `experiments/` and are not read.
  - `tools/check_band_review.py`: a pull request that changes `model/targets.py`, a target's band, band source, type,
    role or clauses, `checks/fast-targets.yaml`, `checks/fast-targets-sd.json`, `checks/plants.yaml` or
    `checks/reference/` carries the label `band-review`, which a maintainer adds once a band review is linked. Other
    target fields (an estimand filled, a source located) need no label. Outside a pull request it reports only.
  - `tools/check_wiki_refs.py`: **report-only.** The figures the parameter files cite are to be reflected in
    learning-wiki records, through a `wiki:` reference on each sourced entry. That field is not yet in the parameter
    files (its form is still to be decided, and the wiki records do not yet exist), so the check counts the sourced
    entries, resolves any reference against a learning-wiki checkout when given one, and never fails. Turning on
    `--strict` in CI is a later decision, recorded when the field lands.
- **Checks are named by role, not by model version.** E3's smoke check becomes the state estimator's smoke test,
  `checks/estimator_smoke.py`, which reads the estimator to check from one setting, `current` in
  `checks/state-estimator.yaml` (today `e3`). `checks/e3_smoke.py` stays as a shim that runs it unchanged, so the
  scripts that call it and parse its output keep working; the CI job is renamed `state-estimator-smoke`. Same
  commands, same reference, same output lines: no model output changed.
- **The kit's files**: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1), issue templates per kind
  and per rung C1-C6 and pull request templates (`.github/`), `.github/CODEOWNERS`, `.github/labels.json`, the issue
  list generated from the registries (`tools/issue_list.py`, written to `contributing/open-issues.md` and `.json`;
  no GitHub issue is created by it), the study template (`experiments/_template/`), the test-tier and compute guide
  and its runner (`contributing/TEST-TIERS.md`, `contributing/runner.py`), the steward kit (`steward/`: the data
  schema, `run.py` with validate, positivity, floor and score, a synthetic example and the aggregates format), and
  `VERSIONING.md` and `CHANGELOG.md`.
- **Versioning** (VERSIONING.md): V1 is 1.0.0; a patch leaves every published number within seed noise, a minor
  version is a recalibration, a base change, an adopted rival or new targets, a major version a structural change;
  first-weeks corrections are batched into one or two patches; a rung change needs no version. Tags are made by the
  maintainers.

**Why.** An open model is only as good as the order its evidence arrives in: a plan written after its result, or a
band moved to fit a model, would read exactly like a finding. The checks make those two failures visible on every
pull request without anyone approving plans in advance. An issue list generated from the registries cannot drift from
the model the way a hand-kept list does. A check named by its role survives the estimator's next version.

**What does not change.** No model behaviour, parameter, band, target, fast target, plant or reference. Branch
protection, the code-owner review requirement, the labels and the GitHub issues themselves are set up by the
repository admin.
