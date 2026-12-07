# Band review: three fitting rows from KDD Cup Bridge to Algebra 2008-09, one learner half (D0072)

Written 7 Dec 2026 for the pull request that records D0072, before any simulated value of the three keys was read in
this repository (one disclosed exception below). Three new rows, each a **tuned** row by the maintainer's decision
(`target_registry.CALIBRATION_BY_DECISION`): a calibration target the next fit may use, never a held-out test.

| key | estimate [95%] | band | centre | band_from |
|---|---|---|---|---|
| MF_longgap_drop | -0.1089 [-0.1166, -0.1007] | [-0.17, -0.072] | -0.109 | targets.current (CORRECTED) |
| MF_longgap_vs_short | -0.0736 [-0.0817, -0.0652] | [-0.12, -0.049] | -0.074 | targets.current (CORRECTED) |
| ES_day_carry_r | +0.2605 [+0.2439, +0.2768] | [0.17, 0.40] | +0.260 | targets.current (CORRECTED) |

| file | change | band effect |
|---|---|---|
| `model/targets.py` | three bands added to `CORRECTED` | the three keys enter `current()` and `bands()` |
| `model/target_registry.py` | the three keys in `CALIBRATION_BY_DECISION` | role tuned with no `fitted_by` until a fit names a constant |
| `model/targets-3.yaml` | three entries | new rows; role tuned; band as above |
| `model/target-ages.json` | three age records | age status OFF (transfer argued below) |
| `model/mechanisms.yaml` | memory-forgetting reads the MF rows, effort-state reads ES_day_carry_r | none |
| `checks/reference/` | the fast tier's reference gains the new keys | no existing statistic moves |

## Source

KDD Cup 2010 Educational Data Mining Challenge, Bridge to Algebra 2008-2009 (Stamper, J., Niculescu-Mizil, A.,
Ritter, S., Gordon, G. J., & Koedinger, K. R., 2010, PSLC DataShop; challenge data set). Licence: DataShop terms,
research use, no redistribution: only these aggregates are published. The estimates come from one learner half of the
training file (learners split by a hash of their id, half A), read once by a separate study after its registration,
detection floors and positivity checks had been committed. **That half had already been read by another analysis**,
so these are development estimates from a spent half: never independent or confirmatory evidence, and no test of the
model. The other half and the challenge's other corpus (Algebra 2008-09) were not read.

Frame (the source side): first transaction before 1 September 2009; a knowledge component present; item = problem and
step; one row per learner, item and time; learners with at least 10 rows; time order. Component = the KC combination
of a step. y = Correct First Attempt. Date = the calendar day of the first transaction. 6,236,789 rows, 2,834 learners.
Intervals: learner bootstrap (2,000 draws for the MF rows, 1,000 for ES with the permutation baseline held fixed).

- **MF_longgap_drop**: successive attempts by one learner on one KC combination at least 60 calendar days apart, mean
  of y after minus y before, pooled over 22,787 events (978 learners).
- **MF_longgap_vs_short**: that mean minus the same mean over 299,469 events 1 to 6 days apart (2,259 learners). The
  curve beside it: same day +.023, 1-6 days -.035, 7-29 -.075, 30-59 -.115, 60 or more -.109.
- **ES_day_carry_r**: c = y minus the item's mean y over the other learner half (the KC combination's where the item
  has none); a practice day's mean c (days with 5 rows or more), centred within the learner; the pooled correlation
  over pairs of successive practice days at most 7 days apart (49,041 pairs, 2,436 learners), observed .225, minus the
  mean of 100 within-learner permutations of the day order, -.035.

## The band rule

The registry's rule for a target the programme computes from one dataset's aggregates is the one applied to PS2_quit
and PS2_share (D0045, `2026-12-04-band-review-further-rows.md`): the union of the 95% interval and the point / 1.5 to
the point x 1.5 (a transfer margin for the population and the context), rounded once and outward to two significant
figures, from the unrounded estimates. The study proposed narrower bands (the estimate +/- 2 x the interval's
half-width: [-0.125, -0.092], [-0.090, -0.057], [0.227, 0.294]); the registry's rule widens all three and is used. The
transfer margin carries what the interval does not: one corpus, one tutor, the tutor's own selection of what comes
next, an older population than the simulated cohort, KC combinations against the simulator's components, and reuse
of a spent half. PLAYBOOK §12.5 asks for a band widened for unreplicated, development-only and spent-data work; this
is that widening.

Each band excludes the no-effect value (0) and keeps the estimate's sign, so the sign is part of the row.

## Mismatches carried as declared (each in the row's `harness.mismatches`)

- **Selection.** The tutor chooses what comes next by mastery, so a long-gap return is a selected event; the
  simulator's curriculum also chooses (review), so both sides read selected returns, by different rules.
- **Component.** The KC combination of a tutor step against the simulator's component (one taught unit).
- **Feedback.** The tutor gives hints and feedback inside a step; y is the first attempt, before any of it. The
  simulator's attempt has no within-step help.
- **Subject and population (age OFF).** One pre-algebra tutor in US middle and high schools, ages not recorded: older
  than the standard run's two-grade year (about ages 9 to 10). The simulator's side is read on its maths attempts only
  (the domain the tutor teaches). The transfer argument for a fitting row: the sign of both memory rows (accuracy
  falls with the gap) and of the day carry is not known to reverse with age; their sizes may differ, which is what the
  x 1.5 margin carries. The rows fit; they test nothing.
- **ES_day_carry_r reads more than effort.** Any shift in a learner's level from one practice day to the next (a day
  state, learning and forgetting trends, the curriculum's order) moves it. It is a statistic to fit, not a measure of
  effort or of the effort-state mechanism alone.

## Exposure

The author of this review had read, before writing it, three single-seed values of MF_longgap_drop in its earlier
all-subject form from a separate screen of rival pairs (the base arm, seeds 0-2). No band was set or moved by judgement:
each band is the registry rule applied to the source's printed estimate and interval. No value of MF_longgap_vs_short
or ES_day_carry_r, and no held-out statistic's value or band, was read. The simulated values on spent seeds are
reported in D0072, read after this review was written.
