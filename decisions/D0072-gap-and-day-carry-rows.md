# D0072 Three fitting rows from KDD Cup Bridge to Algebra: accuracy after a long gap, and day-to-day carry

Recorded 7 Dec 2026, on the maintainer's decision of 7 Dec 2026 to add three development targets from one learner half
of KDD Cup 2010 Bridge to Algebra 2008-09 as fitting rows. Made and merged by an agent, under the programme's rule for
an agent's own pull request. Band review: `model/reviews/2026-12-07-band-review-gap-carry-rows.md`.

**The question.** The simulator's forgetting and its day-to-day state had no row from a real tutor's log. A separate
study read one learner half of the Bridge to Algebra training file (Stamper, Niculescu-Mizil, Ritter, Gordon &
Koedinger, 2010; PSLC DataShop) for three statistics a simulator can compute the same way. That half had already been
read by another analysis, so the three estimates are development targets: rows the next fit may use, never held out,
never confirmatory, and no test of the model.

| key | source estimate [95%] | band (registry rule) | mechanism read |
|---|---|---|---|
| MF_longgap_drop | -0.1089 [-0.1166, -0.1007] | [-0.17, -0.072] | memory-forgetting |
| MF_longgap_vs_short | -0.0736 [-0.0817, -0.0652] | [-0.12, -0.049] | memory-forgetting |
| ES_day_carry_r | +0.2605 [+0.2439, +0.2768] | [0.17, 0.40] | effort-state (with every cross-day shift in level) |

**What changes.**
- `model/gap_carry.py` (new): the three statistics, read from the main world's log by the source study's definitions,
  with positivity counts and the pieces (MF_n_long, MF_n_short, MF_short_drop, ES_observed_r, ES_perm_baseline,
  ES_n_pairs, ES_n_learners). Nothing is drawn from the world's streams; the permutation baseline uses its own fixed
  stream (seed 7001), as the source's does.
- `model/patterns.py`: `main` reports them (`gap_carry.gap_carry_stats`), after the memory statistics.
- `model/targets.py`: the three bands in `CORRECTED`, so they enter `current()` and `bands()`.
- `model/target_registry.py`: the three keys in `CALIBRATION_BY_DECISION` (role tuned, no `fitted_by` until a fit names
  a constant).
- `model/targets-3.yaml`: three entries (role tuned, not provisional, ungraded), each with its source, the spent-half
  disclosure, the estimand, the harness statistic and its declared mismatches. `model/target-ages.json`: three age
  records, match OFF. `model/mechanisms.yaml`: memory-forgetting reads the two MF rows, effort-state reads
  ES_day_carry_r.
- `checks/test_gap_carry.py` (new, in CI): the statistics against constructed logs (hand-counted gap events and means,
  an independent recomputation of the day-carry r, a null world near zero, a planted day state positive, no draw from
  numpy's global stream).
- `checks/reference/release-base-n500-seed0.json`: the fast tier's reference gains the three keys and their seven companions (10 keys) and changes none.

**The definitions, and the one alignment.** The two MF rows were already computed in a separate screen of rival pairs,
pooled over all four taught subjects. The source is one algebra tutor, so the statistic here reads the simulator's
**maths attempts only** (school days, short items, log order; calendar days with weekends and the summer break), and
is otherwise the source's line for line: successive attempts by one learner on one component (the source's KC
combination) at least 60 calendar days apart, mean(y after minus y before); the vs-short row subtracts the same mean
over gaps of 1 to 6 days. ES_day_carry_r is new code, ported from the source study: y centred on the item's mean over
the other learner half (the source's split rule; the component's mean where the item has none), day means over days
with at least 5 attempts, centred within the learner, the pooled correlation of successive practice days at most 7
calendar days apart, minus the mean of 100 within-learner permutations of the day order. It is a statistic, not a
measure of effort: any shift in a learner's level from one practice day to the next moves it.

Maths-only positivity holds on every seed (below): about 8,200 long-gap events and 3,700 to 4,900 day pairs from 570
to 650 learners of 1,500 (the source: 22,787 events; 49,041 pairs from 2,436 learners). Reading all four subjects
instead pools days on which a learner meets several subjects, which the tutor's days never do, and changes ES_day_carry_r
from a carry of one subject's level to one of the learner's mixed day; it is reported below for comparison only. The
all-subject MF_longgap_drop on seeds 0-2 equals the earlier screen's values (-0.056, -0.037, -0.036), which checks the
port against the code that first computed it.

**Simulated values on spent seeds** (release base, 1,500 learners, seeds 0-3, all spent; read after the band review was
written; not held out). Mean (seed SD) and per seed:

| key | maths (registered) | per seed | band | all four subjects (comparison) |
|---|---|---|---|---|
| MF_longgap_drop | -0.051 (0.016) | -0.066, -0.035, -0.064, -0.040 | [-0.17, -0.072]: **outside on every seed** | -0.046 (0.011) |
| MF_longgap_vs_short | -0.056 (0.016) | -0.071, -0.040, -0.068, -0.045 | [-0.12, -0.049]: inside on 2 of 4 | -0.050 (0.011) |
| ES_day_carry_r | +0.190 (0.028) | +0.168, +0.200, +0.168, +0.226 | [0.17, 0.40]: inside on 2 of 4, mean inside | +0.264 (0.002) |

The simulator forgets less over a long gap than the tutor's learners do (about half the drop), with nearly no change
over a short gap (MF_short_drop +0.004, against -0.035 in the source). That is a misfit for the next fit to work on,
and the reason the rows were added; no band was moved to meet it.

**Not changed.** No other band, role or statistic. The fast tier's IDENTITY holds on every existing key; the reference
only gains keys. The three rows are not fast targets (the fast world's 500 learners give too few maths day pairs).

**Checks.** `checks/test_gap_carry.py` 10 of 10; `checks/fast_tier.py` PASSED after `--update-reference` (before it, IDENTITY differed only in the 10 new keys); `checks/estimator_smoke.py` PASSED; `target_registry --check` and
`mechanisms_registry --check` report the same problems as main and none for the new rows; `tools/namecheck.py`,
`tools/check_targets_reads.py`, `tools/check_sealed_values.py`, `tools/seal_bands.py --check` pass.
