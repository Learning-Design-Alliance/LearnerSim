# Fresh-eyes audit, levels 1-4: flight 1's three misses (N1, N3, retention)

Written 5 Nov 2026 by an agent with no part in building flight 1 (PROCESS 28). Flight 1 is spent: its
verdict stands whatever this audit finds. Nothing here re-scores it; any re-run is a diagnostic.

## What I had already seen before writing the rules and priors

Only the brief: the three misses and their numbers (N1 E3 .779 vs Best-LR .799 on unassisted answers from the second
opportunity on, assist17 +.009 overall and -.004 unassisted; N3 slope .863 vs assist17 .995; retention T -.058 for every
model, hint-first and ambiguous steps about twice as common on gap rows), and the leading suspicion: E3 claims mastery
on 52% of rows here against 0.2% on assist17, with the KC combination as component (550 combinations, median 4
learners per item, 50.6% of raw rows without a KC dropped, as Gervet does), a clip rate of 5.3-5.7%. I had read
PLAYBOOK §1 and PROCESS 28, and the head of one earlier audit for format. I had not opened the flight's README, its
script, its outputs, the dry run, or the data.

## Rules (written first) and priors

**Level 1, target.** The band and the comparator must be the estimand flight 1 computed: the same rows (unassisted,
from the second opportunity, the same folds), the same baseline (Best-LR as Gervet define it, on the same component),
and a band set before the run from a stated source. A band carried over from assist17 must be justified for a
dataset where steps, not problems, are the unit and KC combinations are the component. Prior that N1 stops here: .15;
N3: .10; retention: .20 (the T band may assume one-attempt rows; Bridge has hint-first rows).

**Level 2, harness.** The flight's data path must feed E3 and the baselines the same rows with the same history: the
same component, the same first-encounter handling, the same treatment of multi-KC steps and of hint/ambiguous rows,
calibration fitted on training folds only, the test set never seen in fitting. A mastery claim rate 250 times the dry
run's is a signal that E3's state or prior is defined differently here than registered. Planted test: a learner with
known state through E3's update gives the registered posterior. Prior that N1 stops here: .40; N3: .40; retention: .25
(gap rows may differ in composition, e.g. help requests, so T may measure a different mix).

**Level 3, arithmetic.** AUC, the recalibration slope (logistic regression of y on logit p, unit-weighted, on the
registered rows), the clip, and T must be recomputed from the per-row outputs or a re-implementation, and agree to the
printed precision. Prior N1: .05; N3: .10 (clipping at the extremes can depress a slope); retention: .10.

**Level 4, code.** The port must do what the dry-run code did except where the registration says it differs, line by
line on E3's update, prior, mastery rule and decay. Prior N1: .15; N3: .15; retention: .10.

Prior that a miss is clean at 1-4 (goes to parameter/form): N1 .25; N3 .25; retention .35.

## What was read

Flight 1's README (registration, Amendment 1, results), `flight1_bridge06.py` (all of it), `dry_flight.py` (load,
item_meta, job_est, calib, auc, false_mastery), `retention_v2.py` (Ctx, stat_v3, summarise), `estimator.py`
(calibrate, Att, rank_in_pair), `gstate.static_items` and `fit_items_filter`, `calibrate.fit_ab_once` (MIN_AB). Data:
flight 1's own row cache (md5..., the harness's) and its saved per-row predictions, in the working copy.
Nothing under the programme's private research folder and nothing in `a separate study` was opened. Script:
`traces/audit_flight1_misses.py` (output `traces/audit_flight1_misses.json`), plus two short scratch checks quoted
below. One core, about 15 minutes. **These are diagnostics. Flight 1's result is the README's, unchanged.**

## Level 3 (arithmetic): clean for all three

- AUC by sklearn and the recalibration slope by an independent IRLS, from the saved predictions, equal the printed
  values to 1e-12 (all rows: E3 .78378, slope .86299; Best-LR .80333, .97675; U: E3 .77858, .84476; Best-LR .79882).
  The scorer is unweighted logistic of y on logit p on all rows, as registered.
- T (version 2) re-implemented independently in pandas (gap and same-session rows, strata, weighting from scratch):
  Best-LR on U −.057409, 1,092 learners, 81,947 gap rows, the same to 1e-15.

## Level 4 (code): clean; one record correction

- E3's output rows line up with the frame: in every fold `Att` keeps df order on items and outcomes, including the
  13.5-15.5 thousand tied-time rows per fold that the flight's own assertion (times and learners only) could not see.
- The port's E3 call is `dry_flight.job_est`'s body line for line (same calibrate flags, filter, mastery cut, arms).
  Help code is passed and unused, hint-first and ambiguous rows enter the history as errors, as in the dry run and as
  registered, for E3 and the baselines alike. The clip rate (5.4-5.6%) is close to assist17's (4.2%) and under the 10%
  rule. The 4096 key in `rank_in_pair` is safe (K = 550).
- **Record correction (README, registration "Rows, filters, order"):** the code does not take an item's *modal*
  combination. `combo` is the item's Q-matrix row, the union of its KCs over all its rows (Gervet's `skill_id`); for
  the 648 items whose KC set varies across rows the two differ. E3 and the baselines share it, so it biases no
  comparison. `item_meta`'s modal step is then a no-op.

## Level 1 (target) and level 2 (harness)

- N1 and N3 targets: the band, comparator and rows are the registered ones; Best-LR is Gervet's to +.0003. Clean.
- **The leading suspicion is not a defect.** E3 claims mastery on 52.4% of rows, and those rows are calibrated: slope
  .980, mean prediction .927 against .925 observed (false-mastery excess +.002). Bridge's observed rate is .83, so many
  claims are what a calibrated state should make. The over-confidence is on the other rows.
- **Where both N1 and N3 live: items with fewer than 30 training rows.** `estimator.calibrate` (via
  `gstate.fit_items_filter` and `calibrate.fit_ab_once`, `MIN_AB = 30`) gives every such item its component's centre
  a and b, exactly, not a shrunk estimate. On assist17 98.6-99.1% of test rows were on items with their own a, b
  (median 90 learners per item). On bridge06 it is 54-58% (median 4).

  | test rows (all rows) | share | E3 AUC | Best-LR AUC | E3 − Best-LR | E3 slope | Best-LR slope |
  |---|---:|---:|---:|---:|---:|---:|
  | item ≥ 30 training rows | .562 | .816 | .811 | **+.005** | **.968** | .952 |
  | item < 30 training rows | .438 | .739 | .793 | **−.054** | **.734** | 1.012 |

  By training rows (fold 0): 0 rows −.018, 1-4 −.046, 5-14 −.056, 15-29 −.054, **30-99 +.005, 100+ +.003**. The step
  sits at the threshold. On U the split is the same (≥30: E3 .812 vs .807; <30: .732 vs .787). Components with no
  item at 30 rows (centre a = 1, b = 0 by default) hold only 3.3% of rows and trail by .017: not the cause.
- So E3 on items it has calibrated leads Best-LR and is calibrated, as on assist17; on pooled items it is a component
  model that treats every step of a combination as one item at the centre's a, with no allowance for the spread of
  item difficulty it did not estimate. Ignoring that spread over-disperses predictions, which is the over-confidence.
  A per-component out-of-fold logit offset brings E3's all-rows slope to .931 and AUC to .790 (diagnostic only); a
  heavily shrunk per-item offset adds .002.
- This is the registered estimator doing what its spec says on a corpus where the spec's pooling rule binds for 44% of
  rows. The registration foresaw it in milder words ("most item parameters are close to their component prior"); the
  fact is "set exactly to it, on 44% of test rows". No harness defect: E3 and the baselines read the same rows, folds
  and labels. **Record correction** for that sentence.

## Retention

- Level 1-2: the target and port are as registered, and the v2 floor passed; T reproduces independently (above).
- **The help shift is on the same gap rows, and it carries part of T.** Gap rows against same-session rows: CFA .729
  vs .844; hint-first 1.9% vs 0.8%; ambiguous 8.0% vs 2.7%; error with no hint 17.2% vs 12.1%. U removes hint-first
  rows only and scores ambiguous rows as errors. T by set (Best-LR; E3 within .001 throughout): all rows −.061, U
  −.057, **U-strict −.038 [−.043, −.034]**. Recoding every help-coded CFA-0 row as correct (an upper bound on what help
  can carry) leaves −.023 [−.027, −.019]. So between about a third and three fifths of T on all rows rides on rows
  where a hint was taken; U-strict's drop is outcome-conditioned (it removes errors, more often on gap rows), so it
  bounds T from the zero side.
- **The rest looks like forgetting, not a session-start effect:** Best-LR's T on U rises with the gap: 1-3 days −.041,
  3-7 −.051, 7-14 −.083, 14-28 −.084.
- The miss itself survives every reading (U-strict is wholly below 0 and below −.03), and E3 removes none of it (the
  registered form reason: decay reverts toward the prior). **Record correction:** "every model over-predicts by about
  .06" should say .04-.06 on unassisted answers depending on how ambiguous steps are coded, with up to about .035 of the
  all-rows contrast carried by help requests.

## Verdict per miss (where each stops)

| miss | stops at | evidence | prior (clean at 1-4) |
|---|---|---|---|
| N1 | **levels 1-4 clean: triage may go to parameter/form.** Located: E3's item pooling (`MIN_AB = 30`, hard centre), not learner-state estimation | E3 +.005 on items ≥30 rows, −.054 below; step at 30 | .25 |
| N3 | **levels 1-4 clean: parameter/form.** Located: the same pooled items (slope .734), not a narrow posterior (≥30 rows .968; claimed-mastery rows .980) | table above | .25 |
| retention | **levels 1-4 clean: form** (as pre-registered); record corrected on size: help requests carry up to about .035 of T | U-strict −.038; help-recoded −.023; gap dose-response | .35 |

The flight README's "what each failure points to" reads N1 and N3 as state estimation and posterior flag. The
evidence here points both at item calibration on sparse items instead. Whether that is parameter (`MIN_AB`) or form
(a hard threshold, and a pooled-item predictive that does not marginalise the item spread) is the next triage's
question, on spent data with its rule written first; a re-run with a lower threshold or partial pooling is a
diagnostic, never flight 1's result.

## Proposed decisions (for the main session; not written to the decision log)

1. N1 and N3 go to parameter/form triage at **E3's item calibration for sparse items**, not at learner-state
   estimation; over-confidence flag is not confirmed by flight 1 as a posterior-width problem (slope .968 where
   items are calibrated).
2. Flight 2 or any re-registration on a sparse-item corpus reports the share of test rows on items with own parameters
   beside every E3 result, and states the item-pooling rule in the registration.
3. Retention stays at form (encoding and forgetting), with the help shift recorded: a future retention target on
   KDD-style step data reports T on U and U-strict side by side and judges on a pre-stated one.
4. Record corrections to flight 1's README, as notes beside the result (no verdict changes): "modal combination" is the
   union Q-row; "close to their component prior" is "exactly at it for 44% of test rows"; retention size .04-.06.

Bears on: flight1-N1, flight1-N3, flight1-retention,
