# What still blocks flight 2 on short-gap forgetting (item flight1-retention), 7 Nov 2026

A fresh-eyes reading of the item, with one small recompute on spent data. Priors were committed before the gap-term
README or any result file was read: `out/ledger/prior-retention-blocker-1107.json`. An addendum with the
recompute's predictions was written before the recompute. A parallel session's commit (14:48 UTC) swept it in
and pushed it before the recompute ran. Inputs read: the item moves in `out/ledger/items.ndjson`; decisions,
-; `a separate study`; the `retention`, `floor` and
`forgetting_sensitivity` blocks of `out/reflight-RESULT.json`; both floor audits of 7 Nov; `flight.yaml`
(retention-weeks); the maintainer's dataset index; and `data/data-sources.json`. The data were Algebra I 2006-07 half A only, which is
spent, read from the re-flight's row cache and sealed E3 predictions in the working copy. Half B, every untouched
KDD file and a private research file of the programme were not opened.

## Verdict

**FORM BUILT, ONLY THE READ IS MISSING.**

The form fix exists, it is in the bundle, and it flew. The item's title no longer describes the model, and the
item cannot reach a terminal state without a retention read. Flight 2's retention test is the only thing that can
provide that read. As the ledger stands, flight 2 is therefore blocked by its own endpoint: `flight1-retention` is
first on its path and holds back two subsystems (memory and estimation).

The read itself still needs three things before registration. All three are harness or data steps, not form steps:

1. Floor rule v3 has to be registered with family-clause amendment.
2. The bins beyond 28 days have to be rehearsed on flight 2's own schedule.
3. A flight-2 corpus has to be chosen.

## 1. The form fix: does it exist, is it in the bundle, and what is the evidence?

**It exists and it is in the bundle.** `estimator.calibrate(gap_term="step+dose@all")` adds an offset to E3's
predictive state. The offset is a session-start step plus a monotone dose that is piecewise linear in log(1 + gap) on
knots at 1 h, 6 h, 1, 3, 7, 14, 28, 56, 365 and 3000 days. Its increments are constrained to be non-negative and carry
an N(0, 1) prior. It is fitted on all calibration rows of the training learners, with the flag off by default.

- staged it.
- admitted it to the bundle after the floor at the observed size passed on both spent corpora.
- re-flight bundle carried it ("item_pool eb 1 + exact iAFM + STATE_HL_SHORT 0.001 + gap term step+dose@all").
  Next answers passed with it.

**The evidence, sorted by the status of the data:**

| evidence | data | status |
|---|---|---|
| T(U) -.058 to -.010 (registered fit) and -.001 (all-rows fit); AUC +.0011; dose beats the shuffled-gap control on clause (a), +.00151 [+.00108, +.00189] | Bridge 2006-07 (spent) | development; registered dose verdict `GAP DOSE ON bridge06 ONLY` |
| step only, no dose; T(U) -.046 to -.020 | assist17 (spent) | development, exploratory fit |
| floor F1-F4 at the observed sizes, all five folds | semi-synthetic worlds on both corpora | passes (smoke-level: the same author wrote and scored it) |
| **E3 T(U) -.0045 [-.0107, +.0015]**, against Best-LR -.068, IRT -.083 and E2 -.077; E3 with no evidence decay -.0055, fast decay -.0040 | **Algebra I 2006-07 half A, untouched when flown** (spent since) | **the only held-out reading, and it is unread.** The registered floor failed, so it is not a verdict. Floor v3 passes on half A in the rehearsal, but v3 was chosen after the fact on the same data, so it cannot turn the number into a verdict |

Half of the item's title is still true. **E3's evidence decay removes nothing**: E3 with no decay reads the same T as
the current E3. The gap term does all the work. The other half, "every model misses", is false for the bundled E3 on
the one held-out corpus. It is true for Best-LR, IRT and E2.

## 2. What flight 2 needs beyond flight 1's short gaps

Flight 2 predicts retention and relearning over gaps of weeks to a term (`flight.yaml` retention-weeks).

**Does the dose reach weeks to a term? The form does. The tested range does not.**

The knots run to 3000 days, so the form covers a term. The gap-term floor was dominated by short returns, and floor v3
was rehearsed only on bins up to 28 days (proposal 3). The dose's shape past 28 days has not been tested on any
corpus.

Where the dose has been fitted past 28 days, the fits come out differently:

- **Bridge 2006-07.** The fitted g is .51 at 14 days, .51 at 28 days and .80 at 90 days. It rests on **1,155 return
  rows beyond 28 days**, 3% of the 38,538 returns between 1 and 28 days (`out/reflight-halfa-structure-bridge06.json`).
- **Half A (recomputed here from the sealed fits, five folds).** The step is .22-.31, and g is .33-.45 at 28 days. The
  increments beyond 28 days are **0 on every fold**, so g is flat from 28 to 3000 days. This rests on 13,339 rows beyond
  28 days.

**Recompute on spent half A, flight 1's U.** The quantity is the mean residual (observed minus E3, out of fold), split
by return gap and by the answer's position after the return. The CI is a learner bootstrap with 200 draws.
`working copy/retblock/check.py` holds the code and `out-U.txt` the output.

| return gap | 1st answer | 2nd | 3rd | 4th-5th | 6th-10th |
|---|---|---|---|---|---|
| 1 h - 1 d | +.014 [+.008, +.020] | +.005 | +.014 | +.018 | +.019 |
| 1 - 7 d | +.010 [+.006, +.014] | -.002 | +.006 | +.011 | +.012 |
| 7 - 28 d | +.014 [+.008, +.020] | -.010 [-.015, -.005] | +.006 | +.008 | +.014 |
| 28 - 56 d | +.012 [+.000, +.023] | -.010 [-.021, +.001] | +.009 | +.010 | +.012 |
| 56 d + | +.006 [-.006, +.016] | -.001 | +.007 | +.012 | +.014 |

Two baselines for reading the table: answer 11+ after a return reads +.010 [+.008, +.013], and rows before any return
read +.030.

How to read it:

- E3 under-predicts U by about .01 everywhere.
- Against that level, the first answer after a return shows **no miss that grows with the gap**, out to 56 days and
  beyond.
- The second answer after a return of a week or more sits about .02 below the level. This is the transient form's
  assumption showing: the offset vanishes after one answer, so recovery is instant. The miss is small, but it is the
  shape a relearning endpoint would see.

This is development on spent data, post hoc, by one author. It shows that the form is not obviously wrong out to a
term on a corpus with long gaps. It is not a read.

**Whether a different form is needed is for flight 2 to say.** A persistent knowledge loss, where the state itself
drops after a break, was explicitly not built (README, "Transient, not a state change"). If flight 2 registers a
relearning endpoint (answers 2-5 after a long return), the transient form makes a falsifiable prediction there. That
prediction is part of the read, and it is not a missing form.

**Corpora our model was never fitted to, with gaps of weeks or more** (from the maintainer's dataset index and `data-sources.json`;
no data opened):

| corpus | gaps (as stated) | standing |
|---|---|---|
| Algebra I 2006-07 **half B** (691 learners) | not read; half A, the same course, year and learner split, has a median of 156 days per learner and 13,339 of about 92,000 returns beyond 28 days (inferred to be similar) | untouched, reserved "for a later flight"; on disk |
| `assist2012` (G6-8, 29,018 learners) | same-skill lags to 363 days within one school year; no summer | registered, Drive open; used by retention-floor for other estimands (check whether any E3 retention outcome was read) |
| `edmcup2023` (G6-8, full year) | UNIX timestamps; same-skill returns of 7 days or more for 14,845 learners; day-lag positivity never counted | on disk; spent only for the coupling estimand |
| KDD Algebra I 2005-06, 2008-09; Bridge to Algebra 2008-09 | full school year, timestamps per step; gaps not counted | never fitted, but blocked since 5 Nov: the Drive files ask for a sign-in |
| ASSISTments ARRS study | scheduled reassessment at 7/14/30/60 days after mastery; 97 G8 students | blocked: TLS failure or sign-in; small |
| DataShop ASSISTments 2004-07 (ds92/120/339) | full school years | same learners and years as assist17, so not independent |
| `xes3g5m` | repeated KC attempts over time, ms clock; gap range not stated | registered; licence unstated |
| `junyi2020`, `duolingo-hlr`, MaiMemo | day grain / about 2 weeks of lags, adults / full gap history, ages unreported | weak fits for flight 2's ages and range |

`assist-longitudinal` (assist17) is a fitting corpus, so it is spent for this purpose, even though it has 16,774
returns beyond 56 days.

## 3. Proposed item moves and the shortest path to a registrable flight-2 retention test

**Proposed moves (not written):**

1. **`flight1-retention` -> ADOPTED** (level form; decisions). Note text: "form adopted: gap_term
   step+dose@all is in the bundle and flew in the re-flight (next answers passed); E3's own decay still
   removes none; the held-out retention read was NOT done (floor failed). The read is flight 2's registered retention
   endpoint, not this item; title superseded: on half A E3 T(U) -.0045 [-.011, +.002] unread, Best-LR -.068". Evidence:
   this audit.

   Why ADOPTED: the item is a form-level miss whose fix was adopted. Every other state leaves flight 2 blocked by its
   own endpoint, because PARKED and every other non-terminal state block in `flight_readiness`. ADOPTED does not claim
   the miss is confirmed fixed on held-out data, and the note says so. If the main session reads ADOPTED as claiming
   more, the alternative is REGISTERED now, with the readiness rule changed so that an item whose only clearance is the
   flight's own endpoint does not block that flight. That is a rule change for David.
2. **`flight1-retention-stat`**: no state move now; it stays STAGED. One note move, so that the record says what it is
   for: "now flight 2's retention instrument: statistic v2 arithmetic + floor rule v3 with family clause on
   the systematic part; owed before REGISTERED: a 28-56 (and 56+) day bin rehearsal on flight 2's schedule". It
   becomes REGISTERED when flight 2's registration includes it, and APPLIED when that floor passes in flight.
3. **New item `flight2-relearning`** (kind target, level target, state NOTICED, mechanism memory-forgetting): the
   transient offset predicts full recovery after one answer. On spent half A, the second answer after a return of a
   week or more sits about .02 below the U level. The task is to decide whether flight 2 registers a relearning
   endpoint (answers 2-5 after a long return) and its prediction. Report only; it is not a blocker.

**Shortest steps to a registrable flight-2 retention test:**

1. Choose the corpus. Half B is the cheapest because it is on disk with the same pipeline. Take it if David agrees to
   spend it on flight 2; `assist2012` or `edmcup2023` is the alternative, at the cost of a new loader. Count
   positivity by gap bin (1-3, 3-7, 7-14, 14-28, 28-56, 56+ days) on structure only.
2. Rehearse floor v3 with the 28-56 and 56+ bins on that schedule, using spent data (half A has 13,339 rows beyond 28
   days) or non-outcome worlds, with family clause (systematic part within ±.0025).
3. Write the registration:
   - the gap term's fitting rows, knots and prior, refitted on the flight's training folds;
   - T per gap bin on U and U-strict, with a prespecified prediction and disconfirming result for E3 and for Best-LR
     (the ±.03 band);
   - a stated prediction for the dose's shape past 28 days, and whether there is a relearning endpoint;
   - the stat item (move 2).
4. Make move 1, so that `flight1-retention` stops blocking.

The four other blocking items on flight 2's path (belonging-identity-rig1, discussion-persuasion-rig1,
state-estimator and memory-discriminators) are unaffected by any of this.

**Proposed decision line (not written):** `flight1-retention: the short-gap form (gap_term step+dose@all) is adopted
(in the bundle since, flown in); only its held-out read is missing, and that read is flight 2's retention
endpoint, so the item moves to ADOPTED with its read owed to flight 2 and stops blocking flight 2's path. Before
registration: floor v3 with family clause, rehearsed on flight 2's schedule including 28-56 and 56+ day bins;
corpus choice (half B cheapest). On spent half A, E3's U residual shows no miss growing with the gap out to 56+ d, and
the fitted dose is flat past 28 d on all five folds; on Bridge 2006-07 it rose to 90 d on 1,155 rows. Development only.
Evidence out/audit/retention-blocker-2026-11-07.md.`

## Priors against outcomes

| prior | P | outcome |
|---|---|---|
| FORM STILL MISSING | .30 | no |
| FORM BUILT, ONLY THE READ IS MISSING | .22 | **yes** |
| TEST PROBLEM | .28 | no: the test problem was diagnosed and rehearsed (-); what remains is registration work |
| UNDECIDED | .20 | no |
| gap term in bundle | .85 | yes |
| gap-term evidence spent data only | .75 | partly: one held-out reading exists (half A, unread) |
| dose fitted beyond days | .25 | fitted to 90 d on bridge06 (thin), flat past 28 d on half A; floor-tested to 28 d only |
| a corpus with weeks-to-term gaps listed | .70 | yes (half B, assist2012, edmcup2023; KDD 2005-06/2008-09 blocked) |
| item title stale | .90 | yes |
| P1 half A dose rises past 28 d on 4+ folds | .60 | no: flat on all five folds |
| P2 first answer after 7+ d return within ±.02 | .70 | yes (+.014) |
| P3 second answer below -.02 | .35 | no (-.010; about -.02 against the +.01 level) |
| P4 28 d+ first answer within ±.03 | .55 | yes (+.012, +.006) |

The first run of the recompute used U-strict by mistake (hint rows dropped from the wrong answers). It read every
residual about .03-.05 higher. It was caught by reading `flight1_bridge06.sets`, and only the U run above is reported.
Cost: about 10 core-minutes on spent data.
