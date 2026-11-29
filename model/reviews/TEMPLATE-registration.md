# vX: <change> (draft, before any run)

<!-- Every section is required. Delete these comments. PROCESS.md §5–6. Slots marked → <field> map 1:1 onto the
standing scorer's Spec (`score.py`); the scorer `score_vX.py` is that spec, committed with the registration, before any
test-seed run. -->

## 0. Counted-test stub (committed alone, before any exploration)
- Commit: <hash>, containing only the stub (names, keys, sources, bands, pass rules, design-match judgements) and no
  exploration script or output. Example: `reviews/2026-11-01-v8e5-counted-tests-stub.md`.
- Exploration scripts named here, with the statistics they must not compute (FORBIDDEN list).

## Problem
- The gap, with the patterns it touches. For each: the base value on its seeds against its band.
- Diagnosticity of those patterns (`out/consolidate/DIAGNOSTICITY.md`; say which base the ablations ran on).

## Cause
- The mechanism's code path (file:line), and its fixed point or expectation.
- The predicted direction of every statistic involved, under the change.

## Sources
- Literature strand(s) and the exact rows used. Unverified numbers are marked.
- For each target: the source's design (task, condition, measure, population, age, statistic, estimator, latent or
  observed) and how the harness matches it.

## Change
- The switch name, default off. What it changes, and only that.
- New random draws on their own stream (seed offset given).

## Seeds and runs
| Slot | Value | → Spec |
|---|---|---|
| Seeds read (never judge harm or count) | e.g. 0–22 | — |
| Calibration pool | e.g. {0, 1, 2, 3, 4, 9} | — |
| Counted, carried and no-harm seeds | e.g. 23–27 (inventory: no output on them exists) | `seeds` |
| Re-test seeds (one pooled test only) | e.g. 28–31 | — |
| Harness switches for every run | e.g. HARNESS_1101 = HARNESS_1101B = 1 | — |
| Base re-run tag (old files kept as `*-prevX`) | `base` | `base` |
| Candidate tag | `vX` | `candidate` |
| Null for the counted tests, and its label | `base`, "base re-run" | `null`, `null_label` |
| Further nulls reported beside each counted test | e.g. "v8e4 null": `v8e4-null` | `extra_nulls` |
| Zero arms (near-null rule) | name: tag, one per natural-zero weight that may fit near 0 | `zero_arms` |
| Other arms (harm reported, never decide) | name: tag | `other_arms` |
| Self-concept rows' file tag, if any | `vX` | `sc_tag` |

## Null
- Every proposed test computed on the current model (seed and file given), or deferred to the base re-run under the
  null-first rule below.

## Calibration (fitted, not tested)
- Parameters, ranges and grid steps (an edge = within one step), procedure, seed pool, targets and tolerances.
- **Degrees of freedom:** f fitted (judgement weights, and structures chosen because a row fit, count too) against t
  targets; which statistics the fit implies, and why.
- **Failure rule:** a target unreached or a constant at an edge (near-null excepted) → NOT ADOPTABLE (calibration);
  whether the test seeds still run as information. → `calibration_held`, set from the calibration record before any
  test-seed run.
- **Bracketing:** evidence that the ranges contain the targets (exploration or algebra in the target's metric).
- **Replication rows**, pooled over the counted seeds; each must hold → `calibration` (`CalibRow`):

| Label | Source (`patterns` key, or `selfconcept` path) | Band | Printed? |
|---|---|---|---|

### Natural zeros and zero arms (PROCESS §10, near-null weights)
| Constant | Why its lower bound is a natural zero | Zero-arm tag (every counted seed) |
|---|---|---|
- Constants that are **not** natural zeros (the edge rule applies to them):
- The zero arm's verdict (no-harm, each counted test, each deciding falsifier) must equal the fitted arm's →
  `near_null_compare = "verdict"`.

### Sourced upper bounds
| Constant | Bound | Source and derivation (row, arithmetic, readout reliability) | Prompted by a failure? (correction rule) |
|---|---|---|---|
- A bound that only brackets the target is not a source. Example: w_B ≤ .75 from K37 (v8e5 stub).

## Counted tests (→ `counted`: `Counted(key, band, rule, k, direction)`)
| # | Key (as the source computes it) | Band and its derivation (the strand's rule) | Rule: `band` (pooled mean in band and ≥ k of n in band) or `sign` (sign on ≥ k of n) | Predicted direction vs null | Null value | Why the fit does not set it |
|---|---|---|---|---|---|---|

**Design match per counted test** (PROCESS 5.4; a mismatch in outcome, unit or population makes the test report-only):
| # | Setting | Age | Outcome and unit | Controls | Judgement: counted or report-only, and why |
|---|---|---|---|---|---|

**Null-first rule:** a test the null passes by its own rule counts only if the paired candidate − null shift is in the
predicted direction on ≥ k of n.

## Falsifiers (→ `falsifiers`)
| Name | Kind: `arm_mean` (arm, key, fires above) or `specificity` (keys, SD, exempted predicted-shift intervals) | Decides adoption? | Power |
|---|---|---|---|

## Adoption and no-harm
- **Carried list** (standard, `score.carried`): the base re-run passes ≥ 3 of 5 on the counted seeds under the deciding
  harnesses and current `targets.py`; patterns in doubt, settled as calibration or excluded are left out.
- **Harm** (standard, `score.harm_rule`, `harm_mode="section10"` from v8e5 on): an edge-sitting pattern is harmed only
  by a paired shift toward its edge > 2 base SDs; any other carried pattern by passing ≤ 2 of 5. List the edge-sitting
  statistics now (base mean, SD, edge). Failing patterns never veto. Moves > 5 base SDs are flagged for the reviewer
  (report only).
- No-harm error rates (false alarm, miss) at the seed count.
- Pre-review carried list, if a harness changed (reported only) → `pre_review`.
- The decision rule: calibration held and replicated, counted tests pass, no deciding falsifier fires, nothing carried
  harmed, every zero arm gives the same verdict.
- Labels → `label_adopted` (e.g. "ADOPTED (calibration, no-harm, X and Y; Z unsized)"), `label_not_adoptable`,
  `label_not_adopted`.
- Re-test: whether one is allowed, its condition, declared now.

## Reported, not counted (→ `report_keys`)
- Keys, and why each is report-only (design mismatch, spent, unsized).

## Known caveats and expected result
- What the author expects to happen, and why. A test whose outcome is known in advance does not count.

## Scorer
- `score_vX.py`: the spec above over `score.py`, committed with this registration; `python3 score.py --selftest` passes;
  dry run on fixture data only (no counted-seed file exists).
