# Independent pre-registration review: flight 1 on KDD Cup Bridge to Algebra 2006-07 (ds4524)

Reviewer: claude/unspecified (independent subagent, no part in the work), 5 Nov 2026. I reviewed the registration in
`a separate study` ("The registration"), with its `flight1_bridge06.py` (counts only) and
`out/counts.json`, before any ds4524 outcome is read or any model is run.

**Verdict: APPROVED WITH CONDITIONS.** The run may go ahead once conditions 1-10 below are written into the README and
committed, before the harness job runs. Conditions 11-13 are corrections and wording. Three of the conditions change a
verdict rule: 1 and 3 (retention PASS) and 6 (the false-mastery gate). All three make a PASS harder to reach, and none
moves a band in the direction of an expected result.

## What I read, and what I did not

I read the registration README in full, `flight1_bridge06.py`, `out/counts.json` and `MEMORY.md`;
`a separate study` in full and the `WORLDS`, `stat_v3` and `summarise` parts of its
`retention_v2.py`; and `a separate study`. From
`the earlier decision log (not in this repository)` I read decisions and
and from `flight.yaml` I read the `next-answers` block. I did not open anything under the programme's private research folder, the ds4524
file, or any output that holds an outcome.

**Gervet et al. 2020, checked against the source.** I downloaded the paper from Zenodo (record 4143614, the published
JEDM PDF) and Gervet's released `prepare_data.py` (GitHub `theophilee/learner-performance-prediction`, master) into my
working copy.
- Table 4 (bridge06) is quoted correctly. Best-LR has AUC .803 ± .003 and RMSE .366; Best-FFW .802 and .367; DAS3H
  .791 and .373 (best previous .790); DKT .790 and .368; SAKT .784 and .371; IRT .749 ± .003 and .375 (best previous
  .747); PFA .741 and .392 (best previous .739).
- Table 2 (bridge06) is also quoted correctly: 1,817,476 interactions, 1,146 learners, 129,263 items, 493 KCs, 1.01
  KCs per item, median 4 learners per item, 162 days and 1,373 interactions per learner. Table 2 also prints median
  101 items per KC and 90 learners per KC. The counts do not compare against these two, and they could.
- `prepare_kddcup10` is as the README describes. The item is Problem:Step, the timestamp is First Transaction Time,
  the KC column is `KC(SubSkills)`, the skill_id is the unique Q-matrix row, the sort is `sort_values("timestamp")`
  (quicksort, not stable), and the learner groupby is concatenated afterwards. Two small corrections:
  - In the code the `correct in {0,1}` filter runs **before** the NaN-KC filter, not after it. If H3 finds that it
    drops nothing, the order does not matter.
  - `--remove_nan_skills` is a `store_true` flag that is off by default. Table 2's counts imply that Gervet passed it,
    and the paper's text says so. The README's account is right, but it should say that this was a flag.

## 1. Are the verdict strings and thresholds fully specified?

Mostly they are. Every comparison is signed, every verdict string is written out, and the next-answer, retention and
false-mastery strings combine into the flight's string with no gap. The following free choices are still open:

- **Retention, the order of evaluation.** The registration does not say in what order its rules apply: the floor,
  then the corpus clause, then E3's band. It also does not say which string wins when two apply, for example when the
  floor passes, Best-LR does not read MISSES, and E3's CI lies inside the band.
- **The disconfirming retention result is not the complement of the prediction.** The prediction is MISSES with T in
  [−.07, −.01] and E3 − Best-LR < +.015. The listed results that count against it are a CI that covers 0, a CI above 0,
  or a removal of at least .015. So a reading of MISSES with T = −.09, or T = −.008 with a CI below 0, is neither
  confirmed nor disconfirmed.
- **The floor's iteration.** It is unclear whether v3 counts as one of "at most five" versions. The registration does
  not say whether iteration stops at the first pass, and the seeds of the floor worlds are not named. The two "dry"
  worlds of `retention_v2.WORLDS` are tied to assist17's RNG stream and cannot be reproduced on ds4524. The README
  says "seven worlds", but `retention_v2` has six (three nulls and phi .15, .3 and .6). It also leaves open what
  happens to the ±.03 band and the [−.07, −.01] range if a version other than v3 is the one that passes.
- **An invalid E3 run.** In that case "the next-answer verdict reads FAIL on N1 and N2". The registration does not say
  whether N3 is still judged, what the exact string is, or whether E3's retention and false-mastery readings are read
  at all.
- **The false-mastery gate.** It does not say whether F1 and F2 are judged on the point estimate or on a CI bound.
  The "all claims" cell has no TOO FEW floor, only the slow and fast cells do. It does not say whether the
  learning-rate split's accuracies use all rows or U.
- **Smaller open choices.** The registration does not say on which row set the inner C selection is made (all rows,
  as Gervet does, I assume), or the bootstrap seeds. It does not say on which row set the forgetting-curve
  sensitivity's .005 AUC and .002 Brier are judged.
- **The flight.yaml proxies.** The `next-answers` block lists LF_rt, LC_rho, P5_item_repeat and IL1_d1, and says the
  untested mechanisms fly "with its null's spread on the proxies reported". The registration names the flagged
  mechanisms but never says how those proxies are computed, or that they are not computed. As written, that is a
  report whose content can be chosen afterwards.
- **The harness triage.** The phrase "Triaged at the harness level only ... run again, at most twice" does not bound
  what may be changed. Best-LR is the N1 comparator, so any harness change that moves Best-LR's AUC moves N1 directly.

## 2. The harness check (H1-H3)

**Adequate.** The ±.010 band is about three printed fold SDs. On assist17 it was met to within .002. The
preprocessing differences are now well characterised: the counts reproduce every Table 2 figure, and the learner and
row counts reproduce Table 2 before the 10-row filter, which accounts for the 16 learners. The tie-order difference
touches 4% of rows and only their count features. The 10-row filter's 83 rows cannot move a pooled AUC by .005. The
secondary variant without the filter is the right control for the one ambiguity.

Two limits should be stated rather than fixed:
- The check certifies the baselines' path. It does not certify E3's loader, and E3 reads the same rows through new
  code.
- A Best-LR that passes H1 near the bottom of its band, at say .795, lowers the bar for N1 by up to .008.

I recommend, but do not make it a condition, that Best-LR's distance from .803 be printed beside N1.

## 3. The hint-first filter and the scored set U

**Defensible, but "every model is scored on the same rows" is necessary and not sufficient.**
- The selection depends on the outcome, and it removes only CFA = 0 rows. AUC on U is therefore a well-defined
  estimand: ranking of answers not known to be help.
- It is not neutral between models. The ambiguous rows (CFA 0, Incorrects ≥ 1, Hints ≥ 1) stay in U as errors. Some
  of them began with a hint, so U keeps part of the help-prediction advantage. On assist17 that advantage was the whole
  of E3's lead over Best-LR: −.004 on no-help rows against +.009 overall. U's residual bias therefore favours E3 on N1,
  the clause where E3 is weakest.
- U-strict errs the other way. It also drops genuine errors that were followed by a hint, which selects on behaviour
  after the outcome.
- Neither set is clean. Making U primary is a reasonable pre-stated choice. What is missing is a rule that keeps a
  U-only pass from being narrated as a clean pass (condition 8).
- The same selection biases retention (condition 3). If forgetting shows partly as a hint request after a gap, U
  deletes that part of the signal from the gap rows and pushes T toward 0, which is toward E3 PASS.

## 4. The thresholds

- **N1 (lower CI of E3 − Best-LR ≥ −.02).** This is not decided in advance. On assist17 E3 trailed Best-LR by .004 on
  no-help rows, and this corpus's 129k sparse items and long histories are harder for a filter. It is, however,
  generous in meaning. On bridge06, .02 AUC is the whole spread of published models below Best-LR: SAKT .784 is −.019,
  and DKT and DAS3H are −.013 and −.012. A pass therefore means "within the range of published sequence models", not
  "as good as Best-LR". Condition 12 fixes the wording, not the margin.
- **N2.** A sanity clause. IRT sits .054 below Best-LR, and the prior of .90 is honest.
- **N3** has the dry run's bands (ECE .007 and slope .995 there). It is reasonable. It is judged on all rows, which
  is the training target, so it says nothing about calibration on the primary target U. That is disclosed.
- **Retention PASS (E3's CI covers 0 and lies within [−.03, +.03]).** This is too loose to mean what it says. The
  corpus clause asks only that Best-LR's CI lie below 0. On this corpus Best-LR could read −.012 [−.022, −.002]: the
  corpus clause would hold, and Best-LR, a model with no time feature, would itself almost satisfy E3's PASS rule. E3
  could then PASS while removing nothing, for example at −.008 [−.018, +.002].
  - On assist17 the whole contrast was −.043 for Best-LR. The −.03 edge is about 70% of it.
  - A PASS has to be a statement that E3 carries forgetting that a model with no time feature does not carry
    (condition 1).
- **The false-mastery gate (point excess ≤ +.05).** This is too loose to discriminate. On assist17, BKT was the model
  that over-claimed mastery, and its excess was +.044 (CI to +.052). By its point estimate BKT reads WITHIN TOLERANCE
  under this rule, in both halves. A gate the known over-claimer passes does not test over-claiming. Judging F1 and F2
  on the CI upper bound fixes this without moving the .05: BKT's +.052 fails and E3's −.013 passes (condition 6).

## 5. The retention floor

**Acceptable as a smoke check, provided its rules are frozen before it runs.** The registration labels it a smoke
check, as CLAUDE.md requires. It uses planted outcomes only, so iterating on it reads no real outcome. Stopping at a
pass limits the forking. Three things must be fixed in advance:

- **The pass rule and the versions** (condition 4).
- **The reference model.** The floor validates T with Best-LR's residuals, but the verdict is about E3. E3's
  prediction after a gap reverts toward its first-encounter prior, and the dry run's E0 shows that prior is too high
  (.416 against .373). In a world with no forgetting, E3's gap rows can therefore be over-predicted, giving T < 0, by
  the estimator's own construction. A Best-LR floor cannot see this. At least the null worlds must be scored with E3
  (condition 2). Its cost is about one E3 calibration per fold per world, which is the dry run's cost at roughly twice
  the rows.
- **Resolution on U.** The registration says that U is "not tested". The larger problem is not resolution, since U is
  a large subset of rows. It is the outcome-dependent selection described in §3, which no planted world without a
  help process can reproduce. After the harness the U membership exists, so the floor can be re-scored with U as a row
  filter on planted outcomes, without reading any real-outcome statistic. That checks resolution. The selection bias
  is handled by requiring the PASS on all rows as well (condition 3).

## 6. The priors

**Written, coherent and plausible.**
- They are written before the run.
- They add up: .25 + .02 + .10 + .63 = 1.00. P(NEXT ANSWERS PASS) of .25 is close to .35 × .90 × .70 = .22.
  P(PASSED) of .02 and P(PASSED ON NEXT ANSWERS ONLY) of .10 follow from .75 × .25 × {.1, .9} × .6.
- The retention .70 FAIL follows from assist17's −.038.
- One rationale is weak. N1's low prior cites "no lead after 16 opportunities", but on assist17 that was a tie (.702
  against .701), which would pass N1. The −.004 on no-help rows and the item sparsity are the better reasons. Nothing
  needs to change.
- It would help to say whether N1 to N3 are conditional on the harness passing.

## 7. Other ways a result could be narrated as a success

- **`FLIGHT 1: PASSED ON NEXT ANSWERS ONLY`.** The registration's own retention prediction is that E3 FAILS. So the
  most favourable expected outcome produces a string that opens "FLIGHT 1: PASSED", while the flight, which is named
  "next answers and short-gap retention", has failed half of what it predicts. The registration also does not say
  what each flight string licenses in `flight.yaml` or the PLAYBOOK gates (condition 9).
- **Run code written after the review.** `flight1_bridge06.py` holds counts only, and the run code (the loader, the
  `stat_v3` port, the item component, the slices and the split) is still to be written. The dry run fixed two bugs
  "before any job finished". A rule is needed for what may be fixed once an output exists (condition 5).
- **The U-strict disclosure.** It is a disclosure beside the verdict, not part of the string (condition 8).
- **Transcription errors in the README.**
  - The README gives 3,679,198 raw rows, but `out/counts.json` says 3,679,199.
  - The four gap bins add up to 85,801, against 85,799 gap rows. This is the 28.0001-day edge the dry run also noted,
    and it should be footnoted.
  - The README says "seven worlds", but there are six.
  - Each is small. Under the "artefact that parses" rule they should be corrected, not left in place.

## Conditions (each checkable in the committed README before the harness runs)

1. **Retention PASS has to separate E3 from a model with no time feature.**
   - `FLIGHT 1 RETENTION: PASS` additionally requires the paired learner-bootstrap CI of E3 − Best-LR on T to lie
     wholly above 0.
   - If Best-LR's own T satisfies E3's PASS band (its CI covers 0 within [−.03, +.03]) on the judged set, the string
     is `RETENTION UNINFORMATIVE: BAND DOES NOT SEPARATE`.
   - State the order of evaluation: floor (including condition 2), then the corpus clause, then this clause, then
     E3's band. The first string that applies wins.
2. **E3 in the floor's null worlds.** Score every phi = 0 world, or at least one named world, with E3 (`accept-`
   calibrated on the planted outcomes, the same folds) as well as Best-LR. If E3's null T has a CI that does not cover
   0, or |T| > .01 (or the mean over nulls if more than one is run), E3's reading is `RETENTION NOT READ: FLOOR (E3)`.
   The flight string treats this as retention not read. Best-LR's, IRT's and E2's readings are still reported.
3. **Retention on U and on all rows.**
   - `FLIGHT 1 RETENTION: PASS` requires the condition-1 rule to hold on U **and** on all rows. All rows is the set the
     floor validates, and the set from which U's outcome-dependent selection cannot remove a forgetting signal.
   - FAIL readings are reported on both.
   - Also report the hint-first and ambiguous row shares on gap rows and same-session rows in each stratum.
   - After the harness, re-score the floor's worlds with U membership as a row filter (planted outcomes) and report the
     result; it does not gate.
4. **The floor's iteration is frozen.**
   - Name the six worlds and their seeds, and correct "seven".
   - Restate N, S and K with the world names on ds4524. The old-slope harness check is dropped because it does not
     apply.
   - v3 is version 1 of at most five.
   - Iteration stops at the first pass.
   - Each version, with its reason, is committed before it runs, and the iteration log is committed before any real T
     is computed.
   - The bands (±.03, [−.07, −.01], +.015) stand unchanged whichever version passes, and the verdict names the
     version.
5. **Changes to the harness and the run code.**
   - Harness triage may change only what brings the pipeline into line with Gervet's released
     `prepare_data.py`/`encode.py` or §4.2 of the paper. Each change is written down, with its code or text reference,
     before the re-run. No change is chosen among alternatives by the AUC it gives.
   - E3 reads exactly the rows, order and folds the harness certified.
   - The run code is committed before the harness job.
   - A crash with no output may be fixed. Any change after a real output has been read is a deviation, reported with
     both outputs, and the verdict comes from the first.
6. **The false-mastery gate on its CI.** F1 and F2 are judged on the learner-bootstrap CI **upper bound** of the
   excess (≤ +.05), not on the point estimate. The "all claims" cell reads TOO FEW below 30 claims, like the slow and
   fast cells. The learning-rate split's accuracies are computed on all rows (CFA), as stated or as amended.
7. **An invalid E3 run.** Give the exact string, for example `FLIGHT 1 NEXT ANSWERS: FAIL: NOT A VALID E3 RUN`, and
   say that E3's retention and false-mastery readings are not judged then, and that the flight reads
   `FLIGHT 1: FAILED: NOT A VALID E3 RUN`.
8. **A disagreement between U and U-strict goes into the string.** If U-strict gives a different next-answer string
   from U, append it to the verdict string, for example `FLIGHT 1 NEXT ANSWERS: PASS (U-STRICT: FAIL: N1)`, and carry
   it into the flight string. Report the ambiguous share of CFA-0 rows beside it.
9. **The flight's strings cannot read as a pass when retention fails.** Replace `FLIGHT 1: PASSED ON NEXT ANSWERS
   ONLY` with a string that carries the retention state, for example
   `FLIGHT 1: NEXT ANSWERS PASSED; RETENTION <FAIL|NOT READ|UNINFORMATIVE>`. State what each flight string licenses in
   `flight.yaml` (the status of `next-answers`, and whether flight 2 may start).
10. **Close the remaining open choices.**
    - The disconfirming retention result is the complement of the prediction: any reading other than MISSES with T in
      [−.07, −.01] and E3 − Best-LR < +.015 counts against it, with each region named.
    - The inner C selection is on all rows.
    - The bootstrap seeds are fixed.
    - The forgetting-curve sensitivity is judged on U and on all rows, or on a named one of them.
    - State whether the flight.yaml proxies (LF_rt, LC_rho, P5_item_repeat, IL1_d1) are computed for the flagged
      mechanisms, and if they are, how.
11. **Corrections.**
    - The raw row count is 3,679,199 (counts.json).
    - Add a footnote on the 85,801 against 85,799 gap-bin edge.
    - The worlds are six, not seven.
    - The `correct` filter comes first in Gervet's code.
    - `--remove_nan_skills` is a flag.
12. **Wording of N1.** Pre-state that a pass on N1 means "E3 is within .02 AUC of Best-LR, the range of the published
    sequence models on bridge06 (SAKT −.019, DKT −.013)". It is never reported as matching Best-LR or the state of the
    art.
13. **State the remaining limit.** The harness certifies the baselines' path, not E3's loader. Best-LR's distance from
    its printed .803 is printed beside N1.

Not required: a tighter harness band, a different primary set than U, an independent author for the floor (the
readiness gate's reproduction covers that later), or a change to N2 or N3.
