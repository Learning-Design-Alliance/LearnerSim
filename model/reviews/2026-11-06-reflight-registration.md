# The re-flight of `next-answers` on Algebra I 2006-07 half A: REGISTRATION (reviewed; Amendments 1-2 and A1.8)

**This is the registration of record** (written 6 Nov 2026, ~23:25 UTC, before RUN-OPEN and before any half-A job ran).
- **Its text:** that of `reviews/2026-11-06-reflight-registration-DRAFT.md` as committed at an earlier commit, copied below
  unchanged except for this title and this paragraph. That includes s1-s11, Amendment 1 with A1.8 filled, and
  Amendment 2.
- **Where the draft and this file differ:** the draft's status lines ("DRAFT, NOT REGISTERED, NOT REVIEWED") describe the
  draft as it was. This paragraph and the final section govern.
- **Reviews:** the independent review is `reviews/2026-11-06-reflight-registration-review.md`. The
  independent code check is `reviews/2026-11-06-reflight-code-check.md` (CODE CHECKED at an earlier commit, 20 pins).

Skeleton written 6 Nov 2026 by a worker agent of the main session (in an earlier commit); completed 6 Nov 2026 (~17:30 UTC)
by a second worker, before the bundle pre-flight's result was read by anyone writing here. **Status: DRAFT, NOT
REGISTERED, NOT REVIEWED.** It is not a registration: nothing here licenses reading any outcome of KDD Cup Algebra I
2006-07. Every slot is filled, the pre-flight verdict line included (GO). It goes to an independent reviewer (PROCESS 36;
s9) only after the bundle pre-flight reads GO (or, after a NO-GO, after the amendment of s10), and becomes a
registration only as a new, non-DRAFT file `reviews/<date>-reflight-registration.md` that carries this text, the
reviewer's verdict and, after it, the line that `reflight_loader.py` and `reflight.py` require before half A is read
(s9: the line reads "Half A may be opened" followed by ": yes"; it is not written in this draft on purpose).

Bundle pre-flight verdict: BUNDLE PRE-FLIGHT: GO; the re-flight on Algebra I 2006-07 half A may be registered, and may not open half A before its own loader-and-harness rehearsal on spent bridge06 passes (Amendment 1, M6(b))

(Filled 6 Nov 2026 from the `verdict` field of `out/preflight2-RESULT.json` as committed at an earlier commit (decision),
verbatim; the completing worker read that field only, after s5's priors were committed and pushed; no
prediction or prior was changed after it. The M6 (b) condition the verdict names is met: `out/reflight-m6-rehearsal.json`
reads `M6 REHEARSAL: PASS`. Rule as written before the result: only a verdict beginning
`BUNDLE PRE-FLIGHT: GO` lets this draft go to review; a NO-GO or NOT READ sends the failed clause down the miss ladder on
spent data and this draft waits for the amendment of s10. A GO does not license the re-flight on its own: M6 (b) and H0
(s3) must also hold, and RUN-OPEN checks both, s9.)

What the authors read to write it. The skeleton's author: the bundle pre-flight registration (its s1, s4, s5, s7, s11
and Amendments 1-3), flight 1's registration (a separate study, criteria and Amendment 1),
PROCESS 39-40, work queue's held-out table, `reflight_split.py`, and the structure-only count of s1. The completing
worker: this draft, `reflight_loader.py`, `reflight_split.py`, `reflight_rehearsal.py`, `out/reflight-split-structure.json`,
`out/reflight-m6-rehearsal.json`, `out/reflight-n1-width.json`; the bundle pre-flight registration in full (Amendments
1-5), its review and both code checks (for the gate, seal, pin and code-check pattern); `preflight2.py` and
`score_preflight2.py`; flight 1's README in full, `flight1_bridge06.py` and flight 1's recorded outputs
(`out/flight1.json`, `out/floor.json`, `out/harness.json`; spent); `score_flight1.py`; PROCESS 36-43; PLAYBOOK
§5e. **No sealed pre-flight file, no pre-flight result (`out/preflight2-RESULT.*`), no file under `out/sealed/` and no
outcome of Algebra I 2006-07 was read.** Disclosure: the pre-flight registration's text quotes development values of the
bundle's parts on spent bridge06 (A1.2 and s6 there: pooling N1 lower CI -.0020, slope .943, ECE .013;
gap-term T(U) -.058 to -.010 and U AUC +.0011); the completing worker read them there. s5's priors do not use them as
evidence (A1.2's rule), but their author is not blind to them.

## 1. The corpus: half A of KDD Cup Algebra I 2006-07 train

- **Registry:** `kddcup2010-algebra0607` (data/data-sources.json): `algebra_2006_2007_train.txt`, DataShop ds4524,
  DataShop terms (research use, no redistribution), David's Drive copy, 546,631,752 bytes, MD5
  0123660549c5cff5ebf351705d6c14e4 (computed in the stream, 6 Nov; the file was never stored). At the run it is fetched
  to the working copy (`python3 data/data_sources.py --fetch kddcup2010-algebra0607`, $KDD_ALGEBRA0607), and `reflight.py`
  checks its byte count and MD5 against these values before the loader opens it (bytes only; nothing parsed).
- **Header** (read 6 Nov, names only): 19 tab-separated columns, `Row, Anon Student Id, Problem Hierarchy, Problem
  Name, Problem View, Step Name, Step Start Time, First Transaction Time, Correct Transaction Time, Step End Time, Step
  Duration (sec), Correct Step Duration (sec), Error Step Duration (sec), Correct First Attempt, Incorrects, Hints,
  Corrects, KC(Default), Opportunity(Default)`. One KC model, named **Default** (bridge06's was SubSkills); no
  KTracedSkills pair. The 23-column layout recorded in ATLAS is Algebra 2008-09's, not this file's.
- **Split:** `reflight_split.py` version 1 (frozen; learner-level hash, SALT
  `lda-wholemodel-reflight-kddcup2010-algebra_2006_2007-v1`). Structure-only count (6 Nov; header line and field 2 only,
  `out/reflight-split-structure.json`), raw rows before any filter:

  | half | learners | raw rows | rows per learner: median [p25, p75] | learners with >= 10 raw rows | use |
  |---|---|---|---|---|---|
  | A | 647 | 1,071,313 | 1,387 [531, 2,433] | 638 | **this re-flight** |
  | B | 691 | 1,199,071 | 1,348 [634, 2,488] | 678 | untouched; a later flight |
  | all | 1,338 | 2,270,384 | | | |

  Half A is about 59% of bridge06's main-variant rows (1,817,393) and 57% of its learners (1,130), before Gervet's
  filters (KC-null rows, duplicates, the 10-row filter), which need columns not yet read.
- **Half B is never opened by this flight.** The loader drops it before any outcome is parsed (s3).

## 2. The model that flies: the bundle (pre-flight registration s1, Amendment 2)

| # | Part | Flag |
|---|---|---|
| 1 | Sparse-item empirical-Bayes pooling | `estimator.calibrate(..., item_pool=("eb", 1))` |
| 2 | Exact iAFM fit (simulator harness) | `patterns.HARNESS_IAFM_EXACT=1` |
| 3 | No-carry effort day state (simulator) | `STATE_HL_SHORT=0.001` |
| 4 | E3 gap term: session-start step + monotone dose, fitted on all calibration rows | `estimator.calibrate(..., gap_term="step+dose@all")` |

On top of flight 1's E3 configuration `accept-` (engine "own", evidence decay read, first-encounter prior on 3
answers, CR-only reference, no MC term) and staged overlay 1b. Parts 2-3 change the simulator, not E3's predictions on
real rows; they fly because the model that flies is the whole model, and the simulator clause of the pre-flight (S)
certified them. **The real-data E3 that flies is `preflight2.run_e3(df, y, te, "step+dose@all", ...)`**, the pre-flight's
own function (its `CAL_KW` and `ITEM_POOL`), called by `reflight.py` (`GAP_FORM = "step+dose@all"`) on each fold, so the
E3 that flew in the pre-flight's bundle arm is the E3 that flies here, line for line.

**The code that flies** is every file in `reflight.PINNED` (20 files: `reflight.py`, `score_reflight.py`,
`reflight_loader.py`, `reflight_split.py`, `preflight2.py`, `score_preflight2.py`, `estimator.py`, `gstate.py`,
`fstep.py`, `engine.py`, `tstate.py`, `flight1_bridge06.py`, `dry_flight.py`, `retention_v2.py`, `kt_check.py`,
`reflight_rehearsal.py`, `shared/paths.py`, and three modules `estimator.calibrate` loads at run time: `shared/stats.py`,
`guessing-gaming/irt_guess.py`) at the sha256 the independent code check records (s9). The runner and
scorer were first committed with this completed draft; the commit is named in s11. Every job records the sha256 of every
pinned file it ran with and the repo modules it loaded outside PINNED (must be none); READ-OPEN refuses a reading if any
job ran other code than the checked code. `preflight2.py` and `score_preflight2.py` are imported, never edited (they are
the pre-flight's pinned files).

## 3. Loader, rows and folds

- **Loader:** `reflight_loader.py --corpus algebra0607 --keep A --registration <this registration>`, started only by
  `reflight.py --run` after RUN-OPEN: pass 1 reads field 2 only and applies the split; pass 2 keeps half A's rows with
  `awk` before `cut` and pandas, so no half-B byte is parsed; then flight 1's `build_rows` line for line, with
  `KC(Default)` in place of `KC(SubSkills)`. It asserts that the parsed rows are exactly half A's rows and learners. The
  scorer re-checks, before reading anything: the cache's MD5 against the load record, every learner of the cache in half
  A by the split rule, and the E3 folds' test rows covering the cache once (s7 integrity).
- **Rows:** Gervet et al. (2020)'s prepare_kddcup10 order, as flight 1: `correct in {0,1}`; KC not null; drop duplicate
  (learner, item, time); learners with fewer than 10 rows dropped (variant main; no10 cached, not scored); item =
  Problem Name + ":" + Step Name; the KC combination is the unit of state. U = every row but a known hint-first step;
  U-strict also drops CFA 0 with any hint (flight 1's `sets`).
- **Folds:** `kt_check.folds` on half A's learners (5 folds, seed 0), E3 calibrated on each fold's training learners.
  Baselines: flight 1's harness job unchanged (`flight1_bridge06.py --job harness:main:<model>:<fold>`; C in {.1, 1, 10}
  on 20% inner learners, seed 100 + fold, max_iter 1000).
- **M6 (b), the loader-and-harness rehearsal on spent bridge06** (pre-flight Amendment 1 A1.6 (b): a condition of this
  registration): `reflight_rehearsal.py`, record `out/reflight-m6-rehearsal.json`, run 6 Nov 2026 on spent bridge06 only.
  **Result: `M6 REHEARSAL: PASS`.** With the bridge06-only salt the rehearsal's half A is 534 learners and 1,652,575 raw
  rows; half B is 612 learners and 2,026,624 raw rows.
  1. `--keep all`: `rows-main.npz` and `rows-no10.npz` are byte-identical to flight 1's (md5......).
  2. `--keep A`: the parser received exactly 1,652,575 rows and 534 learners, which are half A's. The cache equals
     flight 1's cache restricted to half A on every field that does not depend on Q. **One expected difference, found
     on the first run:** that run's comparison had assumed full equality and read `FAIL`. Flight 1's Q gives an item
     the union of the KC labels on all learners' rows, so one KC label and 208 of half A's 96,129 items take a label
     only from half-B rows. The half's Q is a strict subset there, on 469 of 816,209 rows. `combo`, `opp` and
     `gap_days` agree on every (learner, combination) group with no row of those items; 5,690 rows sit in touched
     groups. This is the behaviour the re-flight needs, because half A's state units must not depend on half B. The
     comparison was corrected to check it (docstring step 2), not to waive it.
  3. Poison: every outcome field of every half-B row was overwritten with `POISON` upstream of the drop. The cache stayed
     byte-identical to step 2's, so no half-B outcome byte is parsed.
  4. Control: one kept learner's outcomes were poisoned. The cache differs: 3,558 rows fell to the `correct in {0,1}`
     filter. So step 3 could have seen a leak.
  5. Harness: flight 1's unchanged harness job on step 1's cache reproduces flight 1's predictions bitwise (10 of 10
     fits) and its pooled AUCs within 1e-9 (IRT .743181, Best-LR .803326). On the rehearsal's half A, through the new
     path: IRT .7300, Best-LR .7964, Best-LR - IRT +.0665 (H2 holds); the filter drops no row (H3 holds). These are
     spent-data numbers and predict nothing about Algebra I.
- **H0 record (open question 4, answered in s8):** `reflight.py --h0` re-runs M6's steps 1 and 5 (the loader with
  `--keep all` on spent bridge06, then flight 1's harness job on that cache) and writes `out/reflight-h0.json` with the
  sha256 of the harness-path files (`reflight.H0_FILES`: the loader, the split, `flight1_bridge06.py`, `kt_check.py`,
  `shared/paths.py`). RUN-OPEN requires it committed, reading `H0: PASS`, with those hashes equal to the files now.
- **Full-path rehearsal (s7):** `reflight.py --corpus bridge06 --run` then `score_reflight.py --rehearse`: every job and
  the scorer of this registration, on spent bridge06 half A through the loader's half-drop path. Its reading stays in
  scratch, unread; `out/reflight-fullpath-rehearsal.json` records only form, gates, integrity and time.

## 4. Criteria (flight 1's, with the pre-flight's amendments; thresholds unchanged)

- **Harness (replaces flight 1's H1, M6 (a)).** H1's bands are Gervet's bridge06 values and no published reference for
  Algebra I 2006-07 is named, so H1 is not a criterion here.
  - **H0 (reproduction, before half A is opened):** the harness code path that flies (flight 1's
    `flight1_bridge06.py --job harness:main:<model>:<fold>`, unchanged) reproduces flight 1's bridge06 harness on the
    `--keep all` cache of `reflight_loader.py`: the cache byte-identical to flight 1's, predictions bitwise equal and
    pooled AUCs within 1e-9 of `a separate study` (IRT .7432, Best-LR .8033).
    Checked by the M6 rehearsal and recorded at the pinned harness-path code by `out/reflight-h0.json` (s3).
  - **H2:** Best-LR - IRT > 0 (pooled AUC, all rows, half A).
  - **H3:** the `correct in {0,1}` filter drops no row (or the counts are recomputed and the drop reported).
  - If H0, H2 or H3 fails: `REFLIGHT NOT READ: HARNESS`, and no other number is read: the scorer computes the harness
    before it opens any E3 file and stops there.
  - **Which Best-LR N1 is judged against (A1.5):** flight 1's harness fit (C in {.1, 1, 10} chosen on 20% inner
    learners, `max_iter` 1000), as flown; the same fit at `max_iter` 5000 (at the C the harness chose for the fold) is
    printed beside with its own CI and convergence, not judged.
- **N1:** the lower 95% CI bound of E3 - Best-LR (AUC, U) is >= -.02 (signed).
- **N2:** the lower CI bound of E3 - IRT (AUC, U) is > 0.
- **N3:** E3's ECE (10 equal-width bins) <= .02 and recalibration slope in [.9, 1.1], on all rows (C1); U and U-strict
  reported beside, not judged.
- CIs: learner bootstrap, 200 resamples, seed 3 (`dry_flight.learner_boot`), as flight 1's C10.
- **Validity (C7 with A1.4):** an error in calibration or the filter, a convergence report of not converged (including
  any gap-term pass with `converged` false), more than 10% of a fold's test answers clipped, or a non-finite prediction,
  on any of the five `cur` folds, makes the run `NOT A VALID E3 RUN`: N1-N3 not judged; retention and false mastery
  reported only. Not retried. A null-floor fit that fails the same test leaves E3's null rule unmet (`RETENTION NOT READ:
  FLOOR (E3)`).
- **Retention (secondary), statistic version 2, A1.3's rule:** the floor strings first (Best-LR's floor version 2 and
  E3's null floor, `E3_null_pass` for the bundle's E3, on worlds built on **half A's own schedule**: flight 1's six
  worlds, `flight1_bridge06.planted_world` with flight 1's seeds, on half A's learners, items, times and combinations),
  then steps 2-4 on U, then on all rows; the first string that applies wins and names its set. `RETENTION: PASS` when
  E3's CI covers 0, lies within [-.03, +.03] and E3 - Best-LR's paired CI lies above 0, on both sets; the corpus clause
  (Best-LR must read `MISSES SHORT-GAP FORGETTING`, else `RETENTION UNINFORMATIVE: NO CONTRAST IN CORPUS`); the
  separation clause (Best-LR's own T inside E3's band reads `RETENTION UNINFORMATIVE: BAND DOES NOT SEPARATE`). **The
  floor's version is fixed at 2**: flight 1's C4 iteration (at most five versions) was spent on bridge06; there is no
  iteration on half A, so a floor failure here reads `RETENTION NOT READ: FLOOR` (marked for the reviewer, s8 Q1).
- **False mastery (F1, F2):** on the knowledge state `E3_mast` (C3), all rows; excess CI upper bound <= +.05 over all
  claims and in slow and fast learners (none under 30 claims). `E3_mast_h` reported beside.
- **Forgetting-curve sensitivity** (`none`, `fast`): reported; flight 1's reading rule (spread .005 AUC, .002 Brier, U).
- **Strata (PROCESS 40):** every comparison reported (E3, Best-LR and IRT: AUC, recalibration slope, ECE, mean
  prediction and observation; E3 - Best-LR with its learner-bootstrap CI) in `score_preflight2.strata_masks`' 20 strata:
  by item support (items with and without their own parameters, the < 30 training-row split and six support bins),
  first encounters, cold-start learners (a learner's first 10 rows), multi-KC steps, returns after >= 1 h and rows
  within a sitting, first steps of a view, all U and U-strict; flight 1's slices beside (opportunity bins, first step of
  a problem view, Problem View 1 or later); help rows by flight 1's hint-first and ambiguous counts.
- **KC model report (s8 Q3):** KCs, KC combinations, items, mean KCs per item, the share of rows on multi-KC items, raw
  rows and rows after the filters, printed with the verdict.

### 4.1 N1's CI half-width at half A's size (M7; report only)

The pre-flight's M7 reports the flying E3's half-width at the H world's 396 learners (sealed until read-open). At half
A's size, with **flight 1's spent E3** in place of the flying one (`reflight_rehearsal.py --n1-width`,
`out/reflight-n1-width.json`; five bridge06 learner subsets, bootstrap 200, seed 3, on U): mean half-width **.0019 at
396 learners** and **.0015 at 638 learners**. 638 is half A's learner count with at least 10 raw rows, an upper bound on
the count after the 10-row filter. On all 1,130 bridge06 learners it is .0010. Flight 1's N1 failed by .0011 (lower
bound -.0211 against -.02), so at half A's size a margin of about .0015 separates a pass from a fail. These widths are
flight 1's E3 on bridge06, an analogue only. **Answer to open question 2 (s8):** no M7 rerun. N1 is judged on its own CI
at half A's post-filter learner count, which the reading prints; the margin above is stated as the analogue it is. When
the pre-flight is read, the main session may copy its M7 half-width at 396 learners beside the verdict line (report
only; it changes no threshold and no prior).

## 5. Prespecified predictions and priors

Written 6 Nov 2026 (~17:30 UTC), before half A is opened, before review and before the pre-flight's result is read by
this author. Ledger copy: `out/ledger/prior-reflight.json`, committed with this text. **Constraint (pre-flight A1.2):**
R1-R4 on bridge06 are development readings (in-sample for pooling, partly known for the gap term), so neither the
predictions nor the priors cite them as out-of-sample evidence. They rest on flight 1's held-out reading (bridge06, spent,
), the structure of half A (s1), the analogue widths of s4.1 and what each bundle part is built to change. **The
priors are conditional on the pre-flight reading GO** (otherwise this draft is amended first, s10), and a GO by
construction means the bundle passed R1-R4 on spent bridge06 in-sample; the priors discount that for transfer to a
held-out corpus of a different curriculum and KC model.

### 5.1 Primary endpoint: next answers on U (N1-N3)

- **Prediction:** `REFLIGHT NEXT ANSWERS: PASS`: E3 is non-inferior to Best-LR within .02 on U (N1), better than IRT
  (N2), and calibrated on all rows (N3).
  - **N1 prediction:** the lower 95% CI bound of E3 - Best-LR (AUC, U) is >= -.02. **Disconfirming result:** that bound
    below -.02 (signed: E3 more than .02 worse than Best-LR at the CI's edge).
  - **N2 prediction:** the lower CI bound of E3 - IRT (AUC, U) is > 0. **Disconfirming result:** that bound <= 0.
  - **N3 prediction:** on all rows, ECE <= .02 and recalibration slope in [.9, 1.1]. **Disconfirming result:** ECE above
    .02, or a slope outside [.9, 1.1] (below .9 is over-confidence, flight 1's .863).
- **Basis:** flight 1's E3 trailed Best-LR by .0202 on U, and the shortfall sat on items with fewer than 30 training rows
  (PROCESS 40: E3 trailed by about .06 there), the branch the EB pooling replaces. Half A is smaller than bridge06 (about
  640 learners against 1,130), so more test rows fall on sparse items, which gives the pooling more leverage, and the CI
  is wider (s4.1, about .0015 at 638 learners), which needs the point estimate near -.018 or above. N3's slope failure
  in flight 1 is the state estimator's over-confidence flag; pooling shrinks item parameters toward their
  component and should pull the slope toward 1, but no bundle part targets the state estimator itself.
- **A result against the bundle's mechanism even if N1 passes** (reported, never a verdict): E3 - Best-LR on the < 30
  training-row stratum not better than flight 1's -.06 analogue, i.e. at or below -.05 on U, would mean the pass did not
  come through the pooled branch.

### 5.2 Secondary endpoint: short-gap retention (statistic version 2)

- **Prediction:** `REFLIGHT RETENTION: PASS`, region **(a)** (`score_reflight.reflight_retention_region`): on U and on
  all rows, E3's T has a CI that covers 0 and lies within [-.03, +.03], and E3 - Best-LR's paired CI lies above 0, with
  the floor passing on half A's schedule and Best-LR reading `MISSES SHORT-GAP FORGETTING`.
- **Disconfirming results (regions, judged on U):** (b) E3 still `MISSES SHORT-GAP FORGETTING` (CI wholly below 0: the
  gap term does not carry over to this corpus); (c) E3's CI covers 0 but does not separate from Best-LR (paired CI not
  above 0); (d) E3 `OVER-PREDICTS FORGETTING` (CI wholly above 0: the term over-corrects); (e) the rule fails on its band
  or on all rows although U separates. Untested: `RETENTION NOT READ: FLOOR`, `RETENTION NOT READ: FLOOR (E3)`,
  `RETENTION UNINFORMATIVE: ...`, or an invalid run. Flight 1's own regions (a)-(f) are printed beside.
- **Basis:** flight 1 found every model over-predicting by about .06 after 1-28-day gaps on bridge06 (E3 T -.058 on U,
  E3 - Best-LR -.001), with returns clustered at 3-7 days, a weekly class schedule; Algebra I 2006-07 is the same tutor
  family and school year, so a contrast of the same sign is expected. The gap term is a two-parameter offset (a step at
  the session start and a monotone dose in log gap) fitted on each fold's training learners, so the form, not bridge06's
  fitted values, is what transfers. Risks: half A has about 60% of bridge06's learners, so the floor's power and the
  null rule are less certain on its schedule, and the pass needs both U and all rows.

### 5.3 Secondary endpoint: false mastery

- **Prediction:** `FALSE MASTERY WITHIN TOLERANCE` (F1, F2 on `E3_mast`, CI upper bounds <= +.05, no cell under 30
  claims). **Disconfirming result:** `FALSE MASTERY OUT OF TOLERANCE OR TOO FEW`.
- **Basis:** flight 1 was within tolerance on bridge06 with the same claim rule; the claim reads the knowledge state
  before the gap offset, which the gap term does not move, and pooling changes item parameters, not the state's variance
  directly. Risk: E3's over-confidence (N3) inflates claims.

### 5.4 Priors (P; recorded before the run)

| outcome | P |
| --- | ---: |
| H0 holds at the pinned code | .97 |
| H2 (Best-LR - IRT > 0) | .97 |
| H3 (the filter drops no row) | .95 |
| harness holds (H0, H2, H3) | .92 |
| a valid E3 run (C7) | .95 |
| N1 | .55 |
| N2 | .95 |
| N3 | .45 |
| `REFLIGHT NEXT ANSWERS: PASS`, given the harness holds | .30 |
| retention: `RETENTION NOT READ: FLOOR` or `FLOOR (E3)` / `UNINFORMATIVE` / `REFLIGHT RETENTION: PASS` / `FAIL` | .38 / .09 / .21 / .32 |
| retention region (a), given retention is read and informative | .40 |
| `FALSE MASTERY WITHIN TOLERANCE` | .55 |
| `REFLIGHT NOT READ: INTEGRITY` | .03 |
| `REFLIGHT NOT READ: HARNESS` | .08 |
| `REFLIGHT: PASSED` | .06 |
| `REFLIGHT: NEXT ANSWERS PASSED; RETENTION <FAIL\|NOT READ\|UNINFORMATIVE>` | .14 |
| `REFLIGHT: FAILED: <clauses>` | .69 |

Reasons for the low ones: N1 must clear a bound that flight 1's E3 missed by .0011 with a CI half as wide as half A's;
N3 needs the slope to move from .863 into [.9, 1.1] with no part aimed at the state estimator; retention is read only if
a floor at about 60% of bridge06's learners passes, and passes only on both sets.

## 6. Verdict strings (pre-stated; the exact strings `score_reflight.py` writes)

The scorer computes every string in flight 1's wording with flight 1's functions and renames `FLIGHT 1 ` to `REFLIGHT `
(and `FLIGHT 1:` to `REFLIGHT:`) at the end, so the self-test on flight 1 (s7) checks the same code path.

- `REFLIGHT NOT READ: INTEGRITY: <failures>` when the integrity checks of s7 fail (no sealed file is opened).
- `REFLIGHT NOT READ: HARNESS` when H0, H2 or H3 fails (no E3 file is opened).
- `REFLIGHT NEXT ANSWERS: PASS` when N1, N2 and N3 hold; else `REFLIGHT NEXT ANSWERS: FAIL: <clauses>`;
  `REFLIGHT NEXT ANSWERS: FAIL: NOT A VALID E3 RUN` under C7. A different U-strict string is appended (C8), as
  ` (U-STRICT: <its clauses>)`.
- `REFLIGHT RETENTION: PASS`, or `REFLIGHT RETENTION: FAIL: <E3's reading>, T <value> [<CI>], E3 - Best-LR <value>
  [<CI>] (<set>)` with `<set>` `U` or `ALL ROWS` at the end (flight 1's printed form; the skeleton's "FAIL (<set>):"
  order was not the code's), or `RETENTION UNINFORMATIVE: NO CONTRAST IN CORPUS (<set>)`, `RETENTION UNINFORMATIVE:
  BAND DOES NOT SEPARATE (<set>)`, `RETENTION NOT READ: FLOOR`, `RETENTION NOT READ: FLOOR (E3)`, or `RETENTION NOT
  JUDGED: NOT A VALID E3 RUN`.
- `FALSE MASTERY WITHIN TOLERANCE`, `FALSE MASTERY OUT OF TOLERANCE OR TOO FEW`, or `FALSE MASTERY NOT JUDGED: NOT A
  VALID E3 RUN`.
- The re-flight's retention region (s5.2): `(a) confirmed: ...`, `(b)`-`(e) against: ...`, or `untested: ...`.
- The flight (flight 1's C9 strings): `REFLIGHT: PASSED`; `REFLIGHT: NEXT ANSWERS PASSED; RETENTION <FAIL|NOT
  READ|UNINFORMATIVE>`; `REFLIGHT: FAILED: <clauses>` (including `REFLIGHT: FAILED: NOT A VALID E3 RUN`), any C8 suffix
  carried. flight.yaml statuses as flight 1's C9; the main session writes them.
- After the reading, work queue's held-out table records half A as **spent by the re-flight**; half B stays untouched.

## 7. Seal, compute and run-once

- **Runner and gates:** `reflight.py`. **Scorer:** `score_reflight.py`. Both reuse flight 1's and the pre-flight's code
  (s2, s6) and copy only what cannot be called (marked "copied from"; flight 1's `floor` and `analyse` write flight 1's
  committed files).
- **Per-row data stay local** (DataShop terms; pre-flight Amendment 3): the raw file, the row cache, the baselines'
  and E3's per-row predictions and the planted worlds live under `$REFLIGHT_SCRATCH/algebra0607-A/` on this machine,
  and never go through git or to a rented machine. Committed: `out/reflight-integrity/` (per-job records: counts, time,
  clipping, convergence, errors, the code hashes; no outcome statistic, except the H3 count, a harness criterion, in the
  load record), `out/sealed/reflight/MANIFEST.json` (sha256 of every file the reading depends on), and the reading
  (`out/reflight-RESULT.json` and `.md`, aggregates only).
- **Jobs** (51, after the load; `reflight.job_list()`): the baselines (IRT, Best-LR x 5 folds), E3 `cur`, `none`, `fast`
  x 5 folds (sealed), the bundle's E3 on the three null floor worlds x 5 folds (sealed), Best-LR at max_iter 5000 x 5
  folds, the six floor worlds (Best-LR at C 1 on planted outcomes). They are independent once the cache exists (the
  max_iter-5000 fit waits for its fold's harness C), so `reflight.py --run --workers N` runs them N at a time, one core
  each.
- **Order:** RUN-OPEN -> raw file bytes and MD5 checked -> loader (pass 1, pass 2) -> every job, sealed where marked ->
  MANIFEST.json written once (complete set only) -> commit of the records and the manifest -> the code check (if not
  already done) -> READ-OPEN -> one reading. In the reading: integrity, then the harness alone (H0, H2, H3; stop on a
  failure), then E3, the floor strings before any real T is judged, then everything else.
- **Integrity (first, from the cache and readable records only; any failure is `REFLIGHT NOT READ: INTEGRITY`):** the
  load record is a clean half-A load of this corpus (pass 2 parsed exactly pass 1's kept rows and learners); the cache's
  MD5 equals its load record and rows.json; every learner in the cache is in half A by the split rule and salt; the E3
  folds' test rows cover the cache's rows once; every E3 record carries its C7 fields; every baseline file exists.
- **Compute (local cores; plan by `reflight.py --corpus algebra0607 --plan`):** about 2.6-3.8 core-hours for 0.6-0.9M
  rows after the filters (scaled from the pre-flight's bundle fits, 460-640 s at 1.82M rows, and flight 1's harness
  fits), so about 0.6-1.0 h of wall time on 4 free cores (1.3-1.9 h on 2), plus about 5 minutes for the fetch and the
  load and 30-60 minutes for the scorer on one core. The rehearsal's measured times are recorded in s11.
- **Run once:** every job refuses when its output or its record exists and takes an exclusive lock while it runs; every
  attempt is logged in `out/reflight-integrity/attempts.ndjson`. A crash with no output may be fixed and re-run (flight
  1's C5); an invalid fit (C7) is recorded and final. The manifest is created exclusively and refuses an incomplete set;
  READ-OPEN requires it to equal its blob at the commit that first added it. The scorer refuses unless READ-OPEN holds,
  refuses if its result exists, and creates `out/reflight-RESULT.json` exclusively before it opens anything.
- **Self-test and rehearsal before review (s11):** `score_reflight.py --selftest-flight1` (the scorer's path on flight
  1's stored bridge06 outputs must reproduce flight 1's recorded strings and floor version 2 exactly), and the full-path
  rehearsal of s3. Neither touches Algebra I.

## 8. Open questions: answers, and what is marked for the reviewer

1. **The retention floor on half A's schedule.** *Answered:* the floor runs after RUN-OPEN on the run's own row cache
   (half A's learners, items, times and KC combinations), with planted outcomes only (`flight1_bridge06.planted_world`,
   flight 1's six worlds and seeds), as flight 1 ran its floor from its cache after the harness. No pre-outcome pass of
   the loader is needed. The floor's strings (Best-LR's N, S, K and the bundle E3's null rule) are evaluated by the
   scorer before any real T is judged, and decide whether T is read. *For the reviewer:* the floor's version is fixed at
   2 with no iteration on half A (s4). Allow up to the remaining flight-1 iterations on half A's floor worlds (planted
   outcomes only, each version committed with its reason before it runs), or keep it fixed?
2. **N1's width at half A.** *Answered in s4.1:* no M7 rerun; N1 is judged on its own CI at half A's size, and the
   analogue margin is stated as such. *For the reviewer:* is the analogue enough for the N1 prior (s5.4), or should the
   pre-flight's M7 at 396 learners be required beside the verdict line before review?
3. **KC model.** *Answered:* a disclosure plus a report (s4, KC model report), no prediction. Nothing in the programme
   predicts N1 or retention from KC granularity, and the state unit (KC combination) and E3's configuration are
   unchanged. *For the reviewer:* whether a stated prediction about the KC counts, or a stratum by KC-combination size,
   should be required.
4. **H0 timing.** *Answered:* yes. H0 is recorded at the pinned harness-path code (`out/reflight-h0.json`, s3), and
   RUN-OPEN refuses if any of those files has changed since; a change needs a new H0 record (and a new code check).
   Every job also records the hashes of all pinned files it ran with, and READ-OPEN refuses a reading if any differs
   from the code check's pins.

## 9. The gates, the review and the code check

- **The review** (PROCESS 36: a blind brief carrying this file, `reflight.py`, `score_reflight.py`, `reflight_loader.py`,
  `reflight_split.py`, flight 1's registration section and the pre-flight registration's s4-s5 and A1.6, and no ledger,
  decision id or trace) goes in `reviews/<date>-reflight-registration-review.md`. Its verdict is a single line `Verdict:
  APPROVED` or `Verdict: APPROVED WITH CONDITIONS`, and in the second case a line `Conditions: <N>`.
- **The registration** is then a new file `reviews/<date>-reflight-registration.md` (no DRAFT in the name): this text
  with the pre-flight verdict line filled, the conditions met, and, in the second case, a line beginning `Review
  conditions met:` listing `1 <commit>; 2 <commit>; ...` for conditions 1 to N, and the line that opens half A.
- **RUN-OPEN** (`reflight.run_open`): exactly one such registration and one such review, both committed unchanged; the
  registration carries the opening line; the review's verdict is APPROVED (or WITH CONDITIONS, with every condition met
  by a commit that is an ancestor of HEAD); the registration's last pre-flight verdict line equals verbatim the
  `verdict` field of the committed pre-flight result file (`out/preflight2-RESULT.json`, or the file a later amendment
  names on its last line beginning `Bundle pre-flight result file:`), and that verdict begins `BUNDLE PRE-FLIGHT: GO`;
  `out/reflight-m6-rehearsal.json` committed and reading `M6 REHEARSAL: PASS`; `out/reflight-h0.json` committed,
  reading `H0: PASS`, at the current harness-path code; `out/reflight-fullpath-rehearsal.json` committed, reading
  `FULL-PATH REHEARSAL: PASS` (every string well formed, integrity clean, harness and E3 reached, a valid E3 run, the
  cache and baselines equal to M6's half A, no unpinned module), at the sha256 of every PINNED file now.
- **The code check** is `reviews/<date>-reflight-code-check.md`, by an agent with no part in this work, with exactly one
  line `Verdict: CODE CHECKED` and a line `sha256 <path> <hash>` for every file in `reflight.PINNED`.
- **READ-OPEN** (`reflight.read_open`): RUN-OPEN, the manifest committed and unchanged since it was first added, listing
  exactly the expected files, each re-hashing equal; every job's record present, committed, run at the pinned hashes and
  with no unpinned repo module loaded; the code check's pins equal to the files now.
- `python3 reflight.py --corpus algebra0607 --gates` prints both gates with their reasons; `--gate-selftest` mutates the
  text-level gate parts (verdict lines, conditions, the pre-flight line, pins) and checks each refuses.

## 10. If the bundle pre-flight reads NO-GO (or NOT READ)

- The failed clauses go down the miss ladder (PLAYBOOK §1) on spent data; Algebra I 2006-07 stays untouched and this
  draft is not sent to review.
- **Before any half-A run, this registration is amended with the fixed bundle:** s2's table and flags; the code that
  runs it (`reflight.GAP_FORM`, or the pre-flight's `CAL_KW` and `ITEM_POOL` through a new pinned function), which
  needs a new code check; the fixed bundle's own pre-flight on spent data with its own registration, review and result
  file; and that result named on a new last line beginning `Bundle pre-flight result file:`, with its verdict copied
  verbatim on a new last line beginning `Bundle pre-flight verdict:`. The NO-GO line stays above it as the record.
  RUN-OPEN reads only the last of each line, so the gate stays shut until a GO is recorded this way.
- s5's predictions and priors are re-stated in the amendment for the fixed bundle, before review; the ones above stay as
  the record of what was predicted for this bundle.
- If the fix removes the gap term, retention is predicted as flight 1 predicted it (a FAIL, region (b)), and that
  prediction is written before half A is opened.

## 11. Changes to this draft before review (dated; the draft is unreviewed, so edited in place)

- **6 Nov ~17:30 UTC (completing worker):** every PENDING but the pre-flight verdict line filled: s2's code (the pinned
  set and the runner); s3's run-time MD5 check, the H0 record and the full-path rehearsal; s4's harness ordering, the
  fixed floor version, the strata list and the KC report; s4.1's answer; s5 written; s6 corrected to the strings the code
  writes (the FAIL string's set comes last, as flight 1 printed it) with `NOT READ: INTEGRITY`, the region strings and
  the C7 variants added; s7 filled; s8 answered or marked; s9 and s10 added. Code: `reflight.py`, `score_reflight.py`.
- **Code commits:** `reflight.py` and `score_reflight.py` reached the branch in the auto-commits before an earlier commit (which
  carries this completed text and `out/ledger/prior-reflight.json`, pushed before the pre-flight result was read).
- **6 Nov ~18:00 UTC, checks (no Algebra I read):**
  - `score_reflight.py --selftest-flight1`: **PASS**, no mismatch (`out/reflight-selftest-flight1.json`). On flight 1's
    stored bridge06 outputs the scorer reproduces exactly: the flight string `FLIGHT 1: FAILED: NEXT ANSWERS: FAIL: N1,
    N3; RETENTION: FAIL: MISSES SHORT-GAP FORGETTING, T -0.058 [-0.064, -0.052], E3 - Best-LR -0.001 [-0.002, +0.000]
    (U)`, the next-answer, retention, false-mastery, region and sensitivity strings, E3 - Best-LR on U and its CI (to
    1e-12), and, from its own floor computation, flight 1's floor version 2 (pass, E3's null rule, every world's T and
    every null E3 T, on all rows and on U).
  - `reflight.py --h0`: **`H0: PASS`** (`out/reflight-h0.json`): the `--keep all` cache byte-identical to flight
    1's, the ten harness predictions bitwise, pooled AUCs within 1e-9, harness-path code unchanged during the run.
  - `reflight.py --gate-selftest`: PASS (16 mutations of the text-level gate parts each refuse or open as they should).
- **6 Nov, pre-flight verdict line filled** from the committed result, verbatim, as the line above.
  Nothing in s1-s10 was changed after it was read.
- **6 Nov ~18:35 UTC, the first full-path rehearsal found a gap and was stopped:** `reflight.closure()` recorded, in
  every E3 job, three repo modules that `estimator.calibrate` loads at run time and PINNED did not list
  (`shared/stats.py`, a separate study,
  the guessing-gaming study). READ-OPEN would have refused those runs. All three are pinned
  now, and the full-path rehearsal is a RUN-OPEN condition (s9). The rehearsal was restarted from nothing at this
  code. Its first 24 jobs had all been valid (clipped share .050-.052, every gap-term pass converged, no error). Its
  partial outputs were kept in scratch as a record and none was read. `--selftest-flight1` was re-run at this code.
- The restarted rehearsal writes `out/reflight-fullpath-rehearsal.json` when it ends (form, gates, integrity, time; its
  reading stays unread in scratch). It is committed as the RUN-OPEN record.

## Amendment 1

Written 6 Nov 2026 (~19:10 UTC) after the independent review (`reviews/2026-11-06-reflight-registration-review.md`,
APPROVED WITH CONDITIONS, 6 conditions, no blocking finding). This amendment was written before RUN-OPEN and
before any half-A job ran. The text above stays as reviewed. Where this amendment differs from it, the amendment
governs. No prediction, prior or threshold in s5 is changed.

### A1.1 Condition 1 (M1): a half-A harness clause that can fail

- **H2 is replaced.** It now reads: Best-LR - IRT (pooled AUC, all rows, half A) **>= .027**.
  - .027 is half the smaller of the gaps printed for Gervet et al. (2020)'s two KDD Cup corpora: Table 3, algebra05,
    Best-LR .831 and IRT .768 (gap .063); Table 4, bridge06, Best-LR .803 and IRT .749 (gap .054).
  - These are the paper's "Our AUC" values, read from the PDF (JEDM 12(3), 31-54). No output of ours was used.
  - Code: `score_reflight.GERVET_KDD`, `H2_MIN`.
- **A failure of H2 reads `REFLIGHT NOT READ: HARNESS`**, as the other harness clauses do.
- This catches the transport risk the review names. A KC column that does not split on `~~`, or one that is mostly null,
  weakens Best-LR's KC features and moves N1 toward a pass. A Best-LR lead below half the smallest published KDD lead
  now stops the reading. The "harness unanchored" disclosure is not needed.

### A1.2 Condition 2 (M2): the guarded structure and positivity count on half A

- **Script:** `reflight_halfa_structure.py`.
  - Non-outcome fields only: learner, Problem Name, Problem View, Step Name, First Transaction Time and the KC column.
  - flight 1's `cut` and `guard()` pattern, with half B dropped by `awk` before `cut`.
  - It counts: the KC-null share; the rows whose KC string holds `~~` or another candidate separator; KCs,
    combinations, multi-KC rows and items; rows and learners after the KC filter, de-duplication and the 10-row filter;
    the 1-3, 3-7, 7-14, 14-28 and 1-28 day gap bins with rows and learners; same-session rows; and the positivity of
    statistic version 2.
  - It runs before Gervet's `correct in {0,1}` filter, which needs the outcome.
- **Validated on spent bridge06 half A** (`out/reflight-halfa-structure-bridge06.json`): 816,209 rows, 526 learners,
  96,129 items, 419 KCs and 458 combinations. These equal M6's half-A cache. 38,538 gap rows; statistic version 2 keeps
  509 learners and 37,457 gap rows.
- **On Algebra I half A: NOT YET RUN.**
  - On 6 Nov ~19:05 UTC the session's permission system refused the run on Algebra I. The refusal was not worked
    around.
  - The file was fetched to the working copy with its MD5 checked; nothing of it was parsed.
  - The count must be run by a session with permission: `python3 reflight_halfa_structure.py --corpus algebra0607`.
    It writes `out/reflight-halfa-structure-algebra0607.json`.
  - That file is then committed, and quoted here in a dated addendum (A1.8) before RUN-OPEN.
- **Rules for the count, written before it is run:**
  - If statistic version 2 keeps fewer than 200 learners or fewer than 10,000 gap rows on half A, retention is stated
    "expected-unanswerable" in that addendum before the run. The registered rule still runs unchanged.
  - If the KC column does not split on `~~`, but carries a separator of its own, the addendum states it. The run then
    flies as registered, and A1.1's H2 bound is the check on it.
  - Thresholds, predictions and priors stay as written in s5. A revised prior may only be added as a separate dated
    line marked "after the structure count and after the pre-flight GO was known", with the original kept.

### A1.3 Condition 3 (M3): H3's text and code agree

- **H3 now reads:** the `correct in {0,1}` filter drops at most 1% of half A's raw rows. The drop is reported, and the
  cache is built after it. This is flight 1's rule with a stated limit.
- **A drop above 1%** reads `REFLIGHT NOT READ: HARNESS`.
- Code: `score_reflight.H3_MAX_SHARE`. On flight 1's bridge06 rows the drop was 0, so the self-test is unchanged.

### A1.4 Condition 4 (M4): the code check before RUN-OPEN, and what is allowed after it

- **The code check is a RUN-OPEN condition** (`reflight.run_open`, item 7). Its pins must equal the files when the run
  starts. So no defect found by the check can force a fix after outcomes are on disk.
- **The loader defers to the gate.** `reflight_loader.gate` calls `reflight.run_open` and refuses `algebra0607` unless
  it holds, and unless the registration passed is the one `run_open` found.
  - Tested: a non-DRAFT temporary file carrying the open line is refused, with run-open's reason, before the corpus
    file is opened.
  - The loader is a harness-path file, so H0 was re-run at this code (A1.9).
- **After RUN-OPEN (s7 is amended):**
  - No criterion, threshold, string, scored set or stratum changes. Any change is a deviation, reported with both
    readings, and the first reading rules (flight 1's C5).
  - **A crash fix to a pinned file** needs three steps:
    1. A dated note with the crash log and the diff.
    2. A new code check.
    3. `reflight.py --corpus algebra0607 --discard "<reason>"`, which moves the first attempt's scratch root,
       integrity records and manifest, unread, to `*.discarded-<utc>` and logs the move in
       `out/reflight-discards.ndjson` (PROCESS 38). Every job is then re-run from nothing at the new code.
  - A crash with no output and no change to a pinned file may be re-run in place (run once, as before).

### A1.5 Condition 5: the priors predate the pre-flight result (the commits, for the code checker)

- s5 and `out/ledger/prior-reflight.json` were first committed in **** (17:29:37 UTC).
- The pre-flight result `out/preflight2-RESULT.json` first had content in **** (18:25:10 UTC, 45,330 bytes).
  is an ancestor of an earlier commit.
- Earlier commits touched the path, with 0 bytes and no content:
  - (17:01) added an empty file;
  - (17:09) removed it, recording that scorer run 1 was killed before writing anything;
  - (17:19) added an empty file again.
  
  This worker determined those sizes with `git cat-file -s` only.
- The verdict line was filled after an earlier commit. The commit that carries it is.

### A1.6 Condition 6 (M5): Best-LR at max_iter 5000, and C12's wording

- **The suffix.** If N1 computed against the 5000-iteration Best-LR fit (same folds, the C the harness chose)
  differs from the judged N1, the next-answers string gets ` (BEST-LR MAX_ITER 5000: N1 <PASS|FAIL>)`.
  - It comes after any U-STRICT suffix, and is carried into the flight string the way C8's suffix is
    (`score_reflight.compose_flight`).
  - The judged N1 stays against the 1000-iteration fit, as flown.
- **C12's wording rides with every N1 pass,** in the result and the .md: "a pass on N1 means E3 is within .02 AUC of
  Best-LR, the range of the published sequence models on bridge06 (SAKT -.019, DKT -.013); it is never reported as
  matching Best-LR or the state of the art".

### A1.7 Minors

- **m1.** s7's no-read rule is extended. Until READ-OPEN, nobody reads the cache's outcome arrays, `a working note not in this repository` (whose
  harness JSONs carry inner-validation AUCs) or the job logs.
  - Exempt: the programmatic C lookup of the 5000-iteration job.
  - After the run, `reflight.lockdown` sets the run root and its `cache/`, `a working note not in this repository`, `sealed/` and `logs/` folders to mode
    0700.
  - The seal is a rule plus tamper evidence (the manifest), not read-proof.
- **m2.** s11's statement "Nothing in s1-s10 was changed after it was read" is wrong. At ~18:35 UTC, after the verdict
  line, two changes were made:
  - s2 added three modules to PINNED;
  - s9 made the full-path rehearsal a RUN-OPEN condition.
  
  Neither touches a prediction, prior, threshold, string or scored set. What stayed unchanged after the verdict was read
  is s4's thresholds, s5 and s6.
- **m3.** s5.1's report-only mechanism check uses one number: E3 - Best-LR on the < 30 training-row stratum at or
  below **-.05** on U.
- **m4.** "Statistic version 2" means flight 1's floor iteration version 2 of `retention_v2.stat_v3`: v3's strata
  crossed with the opportunity bins. It is called as `flight1_bridge06.stat(version=2, ...)`. It is the same statistic
  family as flight 1's "v3", not a different statistic.
- **m5.** A copy of the pre-flight's M7 half-width may only go in a dated addendum marked "read after GO". It changes
  nothing.

### A1.8 Addendum slot for condition 2 (to be filled when the count is run)

**Filled 6 Nov 2026 (~23:20 UTC). Read after the structure count and after the pre-flight GO was known.**
- **Who ran it:** the main session, at David's request, at 2026-11-06T23:09:12Z.
- **What it read:** `reflight_halfa_structure.py --corpus algebra0607`, six non-outcome fields only (`Anon Student
  Id`, `Problem Name`, `Problem View`, `Step Name`, `First Transaction Time`, `KC(Default)`). No outcome field was read.
- **Record:** `out/reflight-halfa-structure-algebra0607.json`. The numbers below are copied from it. They are counts
  before Gervet's `correct in {0,1}` filter, which needs the outcome.

| | half A of Algebra I 2006-07 | (validation: spent bridge06 half A) |
|---|---:|---:|
| raw rows / learners | 1,071,313 / 647 | 1,652,575 / 534 |
| KC-null rows (share) | 220,035 (.205) | 836,326 (.506) |
| KC strings containing `~~` / `,` / `;` / `\|` | 19,325 / 291,396 / 185,903 / 0 rows | 2,797 / 15,237 / 19,243 / 0 rows |
| rows with a single `~` but no `~~` | 0 | 0 |
| distinct KC strings | 1,304 | 462 |
| after the KC filter / de-duplication | 851,278 / 851,278 | 816,249 / 816,249 |
| learners dropped by the 10-row filter | 11 | 8 |
| **rows / learners after the filters** | **851,236 / 635** | 816,209 / 526 |
| items / KCs / KC combinations | 287,211 / 477 / 1,238 | 96,129 / 419 / 458 |
| mean KCs per item; share of rows on multi-KC items | 1.069; .054 | 1.010; .006 |
| median rows per learner; median learners per item; median days per learner | 1,169; 1; 156.2 | 1,367; 3; 162.0 |
| gap rows 1-28 days (learners) | 78,609 (596) | 38,538 (512) |
| bins 1-3 / 3-7 / 7-14 / 14-28 days: rows (learners) | 14,490 (469) / 37,240 (588) / 16,567 (576) / 10,313 (549) | 6,573 / 22,178 / 6,409 / 3,378 |
| same-session rows (< 1 h) | 686,150 | 723,303 |
| statistic version 2 keeps: learners / gap rows / same-session rows | **592 / 76,105** / 554,943 | 509 / 37,457 / 553,508 |

**A1.2's rules, applied as written:**
- **Retention is answerable.** Statistic version 2 keeps 592 learners and 76,105 gap rows on half A. Both are above
  A1.2's bars (200 learners, 10,000 gap rows), so retention is not stated "expected-unanswerable". The registered rule
  runs unchanged.
- **The KC separator.** `KC(Default)` splits on `~~`:
  - 19,325 rows carry it;
  - no row carries a single `~` without `~~`;
  - after the split, half A has 477 KCs, a mean of 1.069 KCs per item, and 5.4% of rows on multi-KC items.

  Commas and semicolons also occur inside KC strings, as they do in spent bridge06's `KC(SubSkills)` (15,237 and 19,243
  rows of its half A). There, the `~~` split reproduces Gervet et al.'s Table 2 counts (493 KCs, 1.01 KCs per item;
  flight 1's README). So commas and semicolons are taken as part of KC names, not separators. The column carries no
  separator of its own, and the run flies as registered. A1.1's H2 bound remains the check on Best-LR's KC features.
- **Nothing changes.** No threshold, prediction or prior changes. No revised prior is added.

**Report only:**
- Half A has about three times bridge06 half A's items for about the same rows: a median of 1 learner per item,
  against 3.
- So far more test rows fall on items with no training rows of their own than on bridge06. That is the stratum the EB
  pooling serves, and the one that s5.1's report-only mechanism flag reads.
- Half A also has about twice bridge06's gap rows.
- These are structure counts only. They are not used to change any criterion.

### A1.9 Code, H0 and rehearsal at the amended code

- **Files changed:**
  - `reflight.py`: run-open item 7, `discard`, `lockdown`;
  - `score_reflight.py`: H2_MIN, H3_MAX_SHARE, the MAX_ITER suffix, C12;
  - `reflight_loader.py`: the gate defers to run_open.
  
  New, and not pinned (a pre-run count, not run code): `reflight_halfa_structure.py`.
- **H0.** The loader is on the harness path, so H0 was re-run at this code. The first record is kept as
  `out/reflight-h0-superseded-1.json`.
- **Self-test.** `--selftest-flight1` was re-run at this code.
- **Full-path rehearsal.** Restarted from nothing at this code.
- The results and the final pins are added below when they finish.

## Amendment 2

Written 6 Nov 2026 (~19:40 UTC), before RUN-OPEN and before any half-A job ran. It folds in the findings of the first
stage of the independent code check (`reviews/2026-11-06-reflight-code-check-DRAFT.md`,: one blocking finding,
three major, fourteen minor). Like Amendment 1, it changes no prediction, prior or threshold.

- **B1 (blocking): fixed.** This is the same change as condition 4 (A1.4). `reflight_loader.gate` calls
  `reflight.run_open` and requires its registration to resolve to the file passed.
- **M1: fixed.** READ-OPEN (`records_ok`) checks `out/reflight-integrity/load.json` like every job:
  - it is present and committed;
  - its `code_sha256` at the start and at the end equals the pins;
  - no module outside PINNED was loaded, in the loader process or in the orchestrator;
  - `file.checked` is true;
  - its MD5 equals `rows.json`.
- **M2: fixed.**
  - Any exception after the scorer's exclusive create writes `{"flight": "REFLIGHT NOT READ: SCORER ERROR", "error":
    ..., "opened_sealed": ...}`, with no values, and the .md, and then re-raises.
  - **s6 gains the string `REFLIGHT NOT READ: SCORER ERROR`.**
  - `load()` skips only when the cache's and the integrity record's `load.json` both exist, and it takes a lock (m9).
- **M3: fixed.**
  - The harness and floor-world jobs now run in process: `flight1_bridge06.job_harness` and `job_floor_world`,
    unchanged, plus the done-json that its `main()` writes. So `closure()` measures the process that ran them. s3's
    "`flight1_bridge06.py --job harness:...`, unchanged" now means these same functions, called in process. H0 still
    runs them through the command line, and the rehearsal compares their outputs bitwise with M6's.
  - The loader records its own closure in its `load.json`.
  - Every job and the load hash the pinned code at the start as well as at the end. READ-OPEN requires both hashes to
    equal the pins.
- **Minors fixed:**
  - **m1.** For the held-out corpus, `reflight.load` and `reflight_loader.load` refuse unless `$KDD_ALGEBRA0607` is
    set, so `shared/fetch.py`'s auto-fetch is never reached. The run's environment must set it to the fetched file,
    which the run then checks by MD5.
  - **m2.** `reflight_loader.load` itself refuses any half but A for a held-out corpus.
  - **m3.** The header is read with `head -n 1`, so no block of data rows is buffered into Python. This found that the
    files end their lines in CRLF, which text-mode `readline` had translated; the header is stripped of `\r\n`, which is
    exactly what it was before.
  - **m4.** Integrity now also checks:
    - each `cur` fold's test rows against `kt_check.folds` on the cache's learners, fold by fold;
    - the C7 fields of the 15 null-floor records;
    - `kept-ids.txt`: every id in half A, and the count equal to pass 1's.
  - **m6.** The committed job records keep only job, via, fold, converged, time, hashes and closure. `C` and `n_iter`
    stay in scratch `a working note not in this repository`.
  - **m8 (in part).** Each condition commit must descend from the commit that added the review.
  - **m9.** Fixed with M2's lock on the load (above).
  - **m10.** H0 refuses if its scratch root exists, so leftover outputs are never reused.
  - **m11.** `--rehearse` returns 1 on FAIL.
  - **m12.** The result lists the strata it does not report (fewer than 50 U rows, or one class) with their counts, and
    prints s5.1's mechanism flag (A1.7 m3) as `mechanism_flag_s5_1`.
  - **m14.** Integrity checks that the loader's half rule equals `reflight_split.half` on the golden ids. The pool
    closes its log handles.
- **Minors answered, not changed:**
  - **m5.** The rehearsal is the closure check for the reading. It fails on any unpinned module. The real reading
    records `unpinned_modules` beside its verdict.
  - **m7.** As in flight 1, the baselines and the row cache are unsealed scratch by design. A1.7 m1's no-read rule
    covers them, and `lockdown` sets the run folders to mode 0700 after the run.
  - **m8, rest.** The review cannot name the final registration's filename, because that file does not exist when the
    review is written. s9's "the opening line after the verdict" is a layout rule for the final file, and the code
    checker can check it by reading the file.
  - **m13.** This is flight 1's registered rule, used unchanged (as the pre-flight's check m14 also found).
  - **m14, the last point.** `n_iter < 5000` is sklearn's own sign that a fit stopped at its limit. That fit is
    reported, never judged.
- **Restarts.** The full-path rehearsal (twice), H0 and the self-test were restarted at the final pins, from nothing.
  The stopped attempts' scratch folders were moved aside unread, as `*.stale-*`, `*.failed-*`, `*.try1-unpinned` and
  `*.try2-stale-pins`.

### A2.1 Results at the final pins (6 Nov 2026, ~21:20 UTC; no Algebra I read)

- **`reflight.py --h0`: `H0: PASS`** at the final harness-path code (`out/reflight-h0.json`).
- **`score_reflight.py --selftest-flight1`: PASS**, no mismatches (`out/reflight-selftest-flight1.json`).
- **The full-path rehearsal: `FULL-PATH REHEARSAL: PASS`** (`out/reflight-fullpath-rehearsal.json`) on spent bridge06
  half A, through the loader's half-drop path, run once from nothing at the final pins:
  - 51 jobs and the load took 5,029 s of wall time on 2 workers (9,787 core-seconds), on a machine shared with other
    sessions; the manifest lists 94 files; the scorer took 905 s.
  - Integrity was clean, the harness and E3 were reached, and the E3 run was valid.
  - Every string matches s6's grammar.
  - The cache is byte-identical to M6's half A, and the baselines equal M6's bitwise.
  - No module outside PINNED was loaded.
  - Its reading stays unread in scratch.
- **Expected time for the real run on half A:** about 1.5 hours of wall time on 2 free cores, or about 45 minutes on 4.
  Add about 5 minutes for the MD5 check and the load, and about 15-25 minutes for the scorer.
- **Still open before RUN-OPEN:**
  - condition 2's count on Algebra I half A (A1.2, A1.8), which this worker's permission system refused;
  - the final code check with its pins;
  - the non-DRAFT registration with its conditions line and the open line.

## Registration: the review's verdict, the conditions met, and the opening of half A

The independent review (`reviews/2026-11-06-reflight-registration-review.md`) reads, verbatim: "Verdict:
APPROVED WITH CONDITIONS" with "Conditions: 6", and no blocking finding.

Each condition was met by a commit that descends from an earlier commit:
1. **M1, H2's bound from Gervet's printed KDD values:** (A1.1; `score_reflight.H2_MIN`).
2. **M2, the guarded half-A structure count:** (A1.2, A1.8; `out/reflight-halfa-structure-algebra0607.json`).
3. **M3, H3's text and code agree:** (A1.3; `score_reflight.H3_MAX_SHARE`).
4. **M4, the code check before RUN-OPEN, the post-RUN-OPEN and crash-fix rules, the loader's gate defers to
   run_open:** (A1.4 and Amendment 2; the code check of record is).
5. **The priors predate the pre-flight result, with the commits named:** (A1.5). The code check verified the
   order.
6. **M5, the MAX_ITER-5000 suffix and C12's wording:** (A1.6).

Before this file was committed: the M6 rehearsal reads `M6 REHEARSAL: PASS`; H0 reads `H0: PASS` at the current
harness-path code; the full-path rehearsal reads `FULL-PATH REHEARSAL: PASS` at the current pins;
and every pinned file equals the code check's pin.

Review conditions met: 1; 2; 3; 4; 5; 6 

Half A may be opened: yes
