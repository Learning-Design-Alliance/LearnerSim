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

**Note, 15 Dec 2026: the `wiki:` reference form is adopted.** A sourced entry points at the learning-wiki record holding
its figure with `wiki: {observation: <study-key>/<observation-id>, claim: <claim-slug>}`, optionally naming the
record's `field` (estimate, ci_lower, ci_upper, standard_error, estimate_range.lower / .upper), a `derivation` from the
checker's list (se_from_ci, half_width, ci95, range, widen(w), sign(+/-), share(a, b), ratio(a, b)) and the entry's own
number by `entry`; an entry with several figures takes a list of references. This is the form `tools/check_wiki_refs.py`
already reads, and it agrees with learning-wiki's ratchets (a claim slug resolves through `wiki-index.json`) and its
observations schema (a record names its study DOI and its observation ids). The entry keeps its own DOI or citation
beside the reference, and the DOI must be the record's study DOI. A pending entry may carry `note:` saying what the
record lacks for its figure or where they disagree; those notes are the list of learning-wiki work. Adopted by the
coordinating session under the programme's rule that a testable format choice is adopted without the maintainer: the
checker, the wiki's ratchets and its observations schema already agree on it. The first 42 entries took references
(46 figures, each matching its record); no figure in the parameter files changed. `--strict` stays off in CI: turning it
on remains a later decision, recorded when it is made.

**Note, 15 Dec 2026: derivations and two reference kinds for the pending entries.** Of the 79 entries left
`{pending: ingest}` with a note, many hold a figure that is traceable to a learning-wiki record but not by the six
derivations above. The checker now reads a `derivation` as one step or a YAML list of steps: a first step that reads
the record (the earlier six, plus `difference(a, b)`, and `d_from_means_sd(a, b)`, `d_from_means_se(a, b, n)` and
`d_from_means_mse(a, b, c)`, which compute d exactly as `model/ontology/check.py` does: the mean difference over the
root mean square of the two SDs, of SE times root n, or of the root of the MSE printed in observation c's statistic),
then transforms: `negate` (the reference must state its sign convention in `sign:`, read from the record's arms, never
from an absolute value), `scale(k)` (percent to proportion, hours to minutes) and `lower_bound` / `upper_bound` (a
one-sided band: its edge is compared with the figure). `share`, `ratio` and `difference` read the reference's `field`
from both observations; an integer in the entry is compared at no decimals; `entry` may index a list (`band.0`,
`size.per_experiment.2`). Two reference kinds: `derived_in: <path>[#<text>]` names the committed derivation that turns
the record into the entry's figure (the path must exist and contain the text, as for `simulator_doc`), and is compared
only when it also names a `derivation`; and a list of references marked `pooled: true`, one per source the entry's own
note names, for a pooled or judgement band: each must resolve and carry a DOI the entry cites, may name a whole record
(`<study-key>`), is never compared with the entry's single figure, and may not carry a derivation; a source with no
record stays in the list as `{pending: ingest, note: ...}`. Each form has a case in `checks/test_check_wiki_refs.py`
(68 cases). Adopted by the coordinating session under the same rule as the note above. References added: signed d 3,
percent and unit scale 3, one-sided band 2, effect sizes from record means or ratios 12 entries, derived in a committed
note 6, pooled and judgement bands 21, mechanisms 5. The checker went from 46 matching figures and 137 pending
references to 81 matching figures, 20 derived-in and 63 pooled references and 96 pending, with no mismatch and no
broken reference. No figure in the parameter files changed: where a record disagrees with an entry (V8E_PHI_U reads
.976 from its record against .975; P9_testing's band excludes its record's d) the entry stays pending with a note
saying so. AE_AUT_W and the Sweller and Cooper (1985) claim stay pending. `--strict` stays off in CI.
