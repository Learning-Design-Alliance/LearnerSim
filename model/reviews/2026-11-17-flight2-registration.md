# Flight 2 (`retention-weeks`) on Algebra I 2006-07 half B: registration of record

**Status: REGISTERED.** This file is flight 2's registration of record (registration s8 G1, G11). It is written after
David lifted HOLD by the flight's sign-off (under) and after the S-H1 sign file
`out/flight2-sh1-model-sign.json` was committed, and before RUN-OPEN, before any flight-2 job ran on
half B and before any outcome field of half B was read by anyone.

## What is registered

The registered text is `reviews/2026-11-07-flight2-registration-DRAFT.md` with its Amendments 1-11, exactly as
committed at an earlier commit (sha256 08a058aaacdc36bee92aed020019195332b14823ba8d25baa6e75f156315a535), carried verbatim
below ("Registered text"); with Amendment 12 revision 2, [`reviews/2026-11-13-flight2-amendment-12-DRAFT.md`](2026-11-13-flight2-amendment-12-DRAFT.md) at
(sha256 bfc6e1f2e77c0bc586d341b9a7fee8c28a9828c92881fecd92cdf08cba552f45; adopted by David);
Amendment 13, `reviews/2026-11-16-flight2-amendment-13.md` at an earlier commit (sha256
c852cf7cb2c7c574868f26d42abe18817be7f2754db78cc7671b5a40731f4a88); and the order-W roster amendment,
[`reviews/2026-11-16-flight2-roster-amendment.md`](2026-11-16-flight2-roster-amendment.md), REGISTERED at an earlier commit (sha256
5514a07af8b997af75389b1b1222c4a1730585d90eb5e1b669329402672cd3c3). After RUN-OPEN, Amendment 14 (the read-open
amendment, below) amends s8 G2, G5 and G12 and A3.5's G5 and G6. Where an amendment differs from the text it
amends, the amendment governs. The word "DRAFT" in the carried file names and status lines refers to their state
before this registration.

## Reviews and code check

- Review of record (G1): `reviews/2026-11-07-flight2-registration-review.md`, `Verdict: APPROVED WITH
  CONDITIONS`, `Conditions: 5`. How each is met (the conditions line below):
  1. M1 (G10): David's scope decision, decided_by human:david; flight.yaml's computed block also
     reads flight 2 CAN FLY.
  2. M2 (the E3 bias-corrected suffix, s4.2, s6, `score_flight2.py` and its self-test): text in Amendment 1 A1.2
; code at the final pins, code-checked in the G2 check of record.
  3. M3 (the report-only long-gap planted line L and the PASS wording): text A1.3; code in
     `flight2_floor.py` at the final pins, code-checked at an earlier commit.
  4. M4 (the half-B next-answers rule, s4.7): Amendment 1 A1.4.
  5. M5 (the header's disclosure): Amendment 1 A1.5.
- Whole-registration cross-family review (Q5): [`reviews/2026-11-14-flight2-registration-xfam-review.md`](2026-11-14-flight2-registration-xfam-review.md)
, APPROVED WITH CONDITIONS (5). G1 does not parse these; where each is met:
  1. A12 applied and G2 CODE CHECKED at the final pins: (39 sha256 lines).
  2. G5, G6 v2 and E3 recovery at the final pins with fresh priors: G5 `FULL-PATH REHEARSAL: PASS` (     prior `out/ledger/prior-flight2-g5-fullpath-1116c.json`); G6 v2 half A and bridge06 PASS, assist17
     FAIL (slopes paired) accepted (record); recovery H4 and H5 PASS.
  3. David's decisions: (s30h1 + h1 + g2 adopted), (assist17's G6 v2 record accepted by commit, dated
     after it).
  4. Order W and: the roster amendment reviewed APPROVED, code-checked and REGISTERED
     alone in its own commit; G14 gates run_open on it.
  5. The S-H1 sign file committed strictly before this registration's first commit.
- Roster amendment review: `Verdict: APPROVED` with no conditions, so no `Roster review conditions met:` line
  is needed.
- G2: `reviews/2026-11-16-flight2-code-check.md`, `Verdict: CODE CHECKED`. PINS FROZEN from to
  RUN-OPEN (PROCESS 49).

## Accepted failures, disclosed beside any reading (A12.1; Q2)

`score_flight2.py` prints neither disclosure, and changing it would void G5 and G6, so they are stated here.

- **G7 assist17 (A12.1).** Best-LR's retention floor on spent assist17 read `Retention floor: FAIL at an earlier commit:
  N-centring, N-calibration, family` (record committed). The cause is a KC-combination mismatch between the
  planted worlds and Best-LR's per-KC encoding (diagnosis). The floor of record is G9 on half B's own structure
  (`Retention floor: PASS at an earlier commit`). Limit: the floor rule fails on a KC structure like assist17's (.467 of
  rows on multi-KC items; half B .057, half A .054), so a retention reading on half B says nothing about how Best-LR's
  T, or the E3 - Best-LR contrast, would read on such a corpus. The G7 accepted path does not pin (  minor); A12.1 names the 1108 prior where the gate uses 1107, both before the record.
- **G6 assist17 (Q2).** `out/flight2-e3null-rehearsal-v2-assist17.json`: `E3 NULL RULE V2:
  FAIL: slopes paired` (-.0033 [-.0062, -.0003]; every other clause passes; 0 invalid worlds). Accepted on the
  structure argument used (assist17's multi-KC share .467 against half B's .057); slopes paired is judged again
  on half B in flight; the miss is in the conservative direction.

## Roster

The order-W roster amendment rosters eleven secondaries: AKT, simpleKT, IEKT, DKT, LPKT, PFA, BKT, running-proportion, Elo-g and two unpublished comparators, left out. **HawkesKT is permanently off flight 2's roster**: it missed the F1-at-25% bar on half A
and bridge06 (flight2_secondaries.py; its harness gate also read HARNESS_FAIL), and half B is opened once (DESIGN section 11 item 5), so it can never be a flight-2 secondary. The five deep rivals' T separability is report-only by
rule.

## Residual risk

- **Read-open condition self-test (Amendment 13).** The read-open condition runs isolated when
  flight2.read_open asks it, but its own self-test, which G14 runs at every run_open, runs unisolated, as root, in
  G14's process, and the production-branch rule accepts an empty P and a root caller. The defence against a malicious
  or mistaken condition is the pin on `flight2_secondaries.py` (re-hashed at every run_open and read_open against the
  roster code check) plus that code check, not the kernel.
- **G2 limits recorded, not fixed (PROCESS 49 rule 4):** L1 renames and L2 history simplification; L3 a
  non-UTF-8 locale can move the registering-commit search later (unreachable here; ASCII fails closed); L4 an
  amendment ever committed as a symlink.
- **Checkpoint and resume.** The job runner treats a job as done when its outputs exist, without its integrity
  record; a restart mid-run with checkpointing can leave an output without its record. The scorer refuses such an
  output (fails closed); the run's checkpoint copies an output only after its record.
- **The sign-off.** The flight's sign-off line was written by the main session on David's explicit one-time
  instruction, recorded verbatim in, not by David's own hand.
- G14 does not hash the reviewed text (minor); DKT's 4-of-5 fold gap is missing from the roster amendment's
  table (minor).

## Registered text

text
# Flight 2 (`retention-weeks`) on Algebra I 2006-07 half B: registration DRAFT

**Status: DRAFT, NOT REGISTERED, NOT REVIEWED.** Written 7 Nov 2026 by a worker agent, before any flight-2 job exists
and before any outcome field of half B has been read by anyone. Nothing here licenses reading half B. This draft
goes to an independent reviewer (s10). It becomes a registration only as a new, non-DRAFT file
`reviews/<date>-flight2-registration.md` that carries this text, the reviewer's verdict, the conditions met, and the
line that opens half B. That line reads "Half B may be opened" followed by ": yes". It is not written in this draft,
on purpose.

Modelled on the re-flight's registration of record ([`reviews/2026-11-06-reflight-registration.md`](2026-11-06-reflight-registration.md), s1-s11 and
Amendments 1-2) and its review (`reviews/2026-11-06-reflight-registration-review.md`). Where this draft says
"as the re-flight", it means that file's rule, unchanged.

**Priors first.** The priors in s5.6 were committed before any prediction in this file was written:
`out/ledger/prior-flight2-registration-1107.json`, in an earlier commit. s5's predictions were written after it, and
nothing in that file was changed afterwards.

**What the author read.** The re-flight registration of record and its review; decisions -and
-in `the earlier decision log (not in this repository)`; `flight.yaml` (the `retention-weeks` flight, its computed block and the
flagged uncertainties); `out/audit/flight2-retention-prep-2026-11-07.md` and its JSON;
`out/reflight-halfb-structure-algebra0607.json`; `out/audit/retention-floor-v3-rehearsal-2026-11-07.md` and its
priors file; `out/audit/estimator-spread-registration-2026-11-07.md`; `out/audit/retention-blocker-2026-11-07.md`;
`BRIEF-TEMPLATE.md`; `traces/untested_spread/`; the `floor`, `harness` and `strings` blocks of
`out/reflight-RESULT.json` (half A, spent); and the code named in s9.

**What the author did not read.** No outcome field of half B. No untouched KDD file. Nothing of ASSISTments 2012
(reserved for flight 3). Nothing under the programme's private research folder. No file under `out/sealed/`.

**Disclosure: what the author knows of the same course.** Half A of the same course, year and schedule is spent
, and the author has read its development values. On the re-flight's 1-28 day pairing, the unread E3 T(U) was
-.0045 [-.0107, +.0015] and the unread E3 T on all rows was -.0109 [-.0169, -.0049]. The second CI is wholly below 0,
so under the rule this draft keeps (s4.2), half A would have failed on all rows. The priors (s5.6) are written with
this known. No threshold here was chosen with it in view: every threshold is flight 1's, the re-flight's, or 
floor rule as amended. Where a threshold is new, it is marked **NEW** and is report-only.

## 1. The corpus and the split

- **Registry:** `kddcup2010-algebra0607` (`data/data-sources.json`): `algebra_2006_2007_train.txt`, DataShop ds4524.
  The terms are DataShop's (research use, no redistribution). The file is 546,631,752 bytes, MD5
  0123660549c5cff5ebf351705d6c14e4. Both values were re-checked when half B was counted (prep audit §1). The header
  has 19 columns, and the KC model is `KC(Default)`, which splits on `~~` (re-flight A1.8).
- **Split:** `reflight_split.py` version 1, frozen. It is a learner-level hash with SALT
  `lda-wholemodel-reflight-kddcup2010-algebra_2006_2007-v1`.
- **The half that flies: half B.** It has 691 learners and 1,199,071 raw rows. Decision (David, 7 Nov) chose it.
- **Spent and not used here:**
  - half A, spent by the re-flight;
  - bridge06, spent by flight 1.

  Both are used only for rehearsals (s8). No row of half A or bridge06 enters flight 2's fits or reading.
- **Reserved:** ASSISTments 2012 stays untouched for flight 3.
- **What half B looks like before its outcome is opened.** The only read of half B so far is
  `out/reflight-halfb-structure-algebra0607.json`. It used six non-outcome fields, under guard. Its counts are
  taken before Gervet's `correct in {0,1}` filter, which needs the outcome.

  | | half B |
  |---|---|
  | raw rows / learners | 1,199,071 / 691 |
  | KC-null share | .202 |
  | rows / learners after the KC filter, de-duplication and the 10-row filter | 957,236 / 675 |
  | items / KCs / KC combinations | 325,642 / 474 / 1,258 |
  | median days per learner; longest gap | 175; 260 d (no gap of 365 d or more) |
  | returns (gap of 1 d or more on the KC combination) | 103,845 |
  | share of returns past 28 d / past 56 d | .147 / .072 |
  | statistic v2 positivity, kept gap rows by bin: 1-3 / 3-7 / 7-14 / 14-28 / 28-56 / 56+ | 15,450 / 40,182 / 18,718 / 11,646 / 7,746 / 7,390 (sum 101,132) |
  | learners kept by v2 on the registered 1-28 d pairing | 643 |

- **Positivity holds in every bin.** The smallest bin, 56+, keeps 414 learners and 7,390 gap rows. Retention is not
  "expected-unanswerable" (the re-flight's A1.2 bar of 200 learners and 10,000 gap rows is met by the judged statistic
  and by every bin but 28-56 and 56+, which are report-only).
- **Data hygiene.** Half B has no gap of 365 days or more. So no upper cap on the gap is registered. Half A's five
  rows with gaps beyond a year were a timestamp artefact.

## 2. The model that flies

**The bundle is exactly the one the re-flight flew** (re-flight s2; `flight.yaml` `next-answers.reflown.bundle`,
which lists):

| # | Part | Flag |
|---|---|---|
| 1 | Sparse-item empirical-Bayes pooling | `estimator.calibrate(..., item_pool=("eb", 1))` |
| 2 | Exact iAFM fit, simulator harness | `patterns.HARNESS_IAFM_EXACT=1` |
| 3 | No-carry effort day state, simulator | `STATE_HL_SHORT=0.001` |
| 4 | E3 gap term: session-start step plus monotone dose, fitted on all calibration rows | `estimator.calibrate(..., gap_term="step+dose@all")` |

These sit on flight 1's E3 configuration `accept-` and staged overlay 1b. The real-data E3 is
`preflight2.run_e3(df, y, te, "step+dose@all", ...)`, called on each fold, as in the re-flight.

**Changes since the re-flight: none to the model.** The decisions since were checked one by one:
- change the retention floor rule, which is an instrument. E3 is unchanged.
- concern the state-estimator flag. E3 is unchanged, and the spread is reported (s4.8).
- adopts the gap term's form and moves its read to this flight.
- chooses the corpus. chooses the judged statistic.
- is a simulator target band (B1_test). It does not touch E3's predictions on real rows.

The gap term's fitting rows, knots, prior and constraint are as flown:
- **Rows:** all calibration rows of each fold's training learners.
- **Knots:** the dose is piecewise linear in log(1 + gap), with knots at 1 h, 6 h, 1, 3, 7, 14, 28, 56, 365 and 3000
  days.
- **Constraint:** the increments are non-negative.
- **Prior:** N(0, 1) on the increments.
- The step and the dose are refitted on flight 2's own training folds.

**The re-flight's pinned code is unchanged.** On 7 Nov this worker re-hashed every file in `reflight.PINNED` (20
files) against the code check of record ([`reviews/2026-11-06-reflight-code-check.md`](2026-11-06-reflight-code-check.md)), and all 20 are equal. Flight 2
imports those files and edits none of them. The new files it needs are listed in s9, and they are pinned and
code-checked as a new set (`flight2.PINNED`).

## 3. Loader, rows and folds

- **Loader.** `reflight_loader.load` refuses any half but A for a held-out corpus (code check m2), and it is pinned.
  So flight 2 needs a new loader entry, `flight2_loader.py` (s9), with these properties:
  - It calls the re-flight loader's own functions (pass 1 on field 2, the half rule, the `awk`-before-`cut` pass 2,
    flight 1's `build_rows` with `KC(Default)`).
  - It keeps half B.
  - Its gate defers to `flight2.run_open` (re-flight A1.4).
  - It refuses half A of `algebra0607` except in `--rehearse` mode, which writes only to scratch.
  - Its poison test and negative control are re-run on half A (s8, G4), as M6 was.
- **Rows.** Gervet et al. (2020)'s order, as flight 1 and the re-flight:
  - `correct in {0,1}`; KC not null; duplicates on (learner, item, time) dropped;
  - learners with fewer than 10 rows dropped (variant `main`);
  - item = Problem Name + ":" + Step Name; the KC combination is the unit of state.
  - **U** is every row but a known hint-first step. **U-strict** also drops CFA 0 with any hint (`flight1_bridge06.sets`).
- **The structure-only cache** (new, s4.3). This is the same row build as above, from the six non-outcome fields
  only. It applies the KC filter, de-duplication and the 10-row filter, and omits the `correct in {0,1}` filter, which
  needs the outcome. Its columns are user, item, time, Q, combination, opportunity, gap and the v2 strata. It is built
  before RUN-OPEN, and only the Best-LR floor uses it.
- **Folds.** `kt_check.folds` on half B's learners: 5 folds, seed 0. E3 is calibrated on each fold's training
  learners. The baselines are flight 1's harness job, unchanged (C in {.1, 1, 10} chosen on 20% inner learners, seed
  100 + fold, `max_iter` 1000), run in process as in the re-flight (Amendment 2, M3).

## 4. Criteria

### 4.1 Harness (as the re-flight, thresholds unchanged)

- **H0:** flight 1's bridge06 harness is reproduced through the new loader's code path, with `--keep all` on spent
  bridge06:
  - the cache is byte-identical to flight 1's;
  - the predictions are bitwise equal;
  - the pooled AUCs are within 1e-9 of IRT .7432 and Best-LR .8033.

  It is recorded at the pinned harness-path code (`out/flight2-h0.json`).
- **H2:** Best-LR - IRT (pooled AUC, all rows, half B) **>= .027**. This is the re-flight's A1.1 bound: half the smaller
  of Gervet's printed KDD gaps.
- **H3:** the `correct in {0,1}` filter drops at most 1% of half B's raw rows (re-flight A1.3).
- **A failure of H0, H2 or H3** reads `FLIGHT 2 NOT READ: HARNESS`, and no E3 file is opened.
- **Validity (C7, as the re-flight):** any of the following on any of the five `cur` folds makes the run
  `FLIGHT 2: NOT A VALID E3 RUN`:
  - an error in calibration or the filter;
  - a fit that does not converge (including any gap-term pass with `converged` false);
  - more than 10% of a fold's test answers clipped;
  - a non-finite prediction.

  It is not retried. An E3 null fit that fails the same test leaves E3's null rule unmet (s4.3).

### 4.2 The judged retention statistic

**The statistic.** It is statistic version 2's arithmetic: `flight1_bridge06.stat(version=2, ...)`, v3's strata
crossed with the opportunity bins (re-flight A1.7 m4). It runs on the **all-returns** row selection, which is
`reflight_floor_v3_longbins.contexts(df)["all-returns"]`:
- **Gap rows:** every row whose gap on the KC combination is 1 day or more, with no upper cap.
- **Same rows:** the same-session rows (under 1 hour) on any (learner, KC combination) that has a return of 1 day or
  more. This is the registered pairing with the 28-day cap lifted.
- **The strata:** (first step of a problem view) x (first try on the item) x opportunity bins 0-2, 3-9, 10-29, 30+.

T is the within-learner contrast of residuals, gap rows minus same rows, for each model's out-of-fold predictions.
Its CI is a learner bootstrap (`flight1_bridge06.summarise`: 200 resamples, seed 3). T is printed to three decimals,
rounded once from the unrounded value.

**The rule: flight 1's retention rule, unchanged** (`flight1_bridge06.retention_steps`). It is judged on **U and on
all rows**, and both must pass. The first string that applies wins and names its set.
1. **The floor strings first** (s4.3). The Best-LR floor of record and E3's null rule must both pass, or retention is
   not read.
2. **Corpus clause:** Best-LR must read `MISSES SHORT-GAP FORGETTING` (its CI wholly below 0). Otherwise the result is
   `RETENTION UNINFORMATIVE: NO CONTRAST IN CORPUS (<set>)`.
3. **Separation clause:** if Best-LR's CI covers 0 and lies inside [-.03, +.03], the result is `RETENTION
   UNINFORMATIVE: BAND DOES NOT SEPARATE (<set>)`.
4. **Pass band:** E3's CI covers 0 and lies within **[-.03, +.03]**, **and** E3 - Best-LR's paired CI lies above 0.
   Otherwise the result is `FLIGHT 2 RETENTION: FAIL: <E3's reading>, T <v> [<CI>], E3 - Best-LR <v> [<CI>] (<set>)`.

The reading words (`MISSES SHORT-GAP FORGETTING`, `OVER-PREDICTS FORGETTING`, `NO SHORT-GAP CONTRAST DETECTED`) are
flight 1's, kept so that the scorer calls flight 1's functions unchanged. They describe a statistic that now reaches
260 days (open question Q7).

**Reported beside the judged T, and never judged:**
- **The bias-corrected T:** real T minus the pooled null mean of the same model's 20 null worlds, with the CI widened
  to sqrt(hw² + (1.96 x SE of the null mean)²). Best-LR uses its own nulls (s4.3a) and E3 its own (s4.3b).
- **U-strict.**
- **The planted-recovery factor.** On spent half A, the all-returns statistic reads planted phi .3 as -.102 against a
  true contrast of -.122, a factor of about 0.83. Per bin it is about 0.69 at 28-56 d (-.136 against -.198) and 0.82
  at 56+ (-.197 against -.241). A reader scales a true contrast by these. A T inside the band does not mean there is no
  forgetting of that size.
- **The weight of long gaps in the judged T.** About 15% of half B's kept gap rows are past 28 days (15,136 of
  101,132). A model that missed only past 28 days could still pass the pooled statistic. The per-bin report (s4.4) is
  where that would show.

### 4.3 The floor (floor rule v3 with two amendments)

#### (a) Best-LR's floor, run before RUN-OPEN on half B's own structure (**the floor of record**)

- **Worlds:** 20 nulls on half B's structure-only cache (s3), with planted outcomes only, plus the three phi worlds:
  - plain (10): `flight1_bridge06.planted_world` with phi 0, seeds 101-103 (null-a/b/c) and 1001-1007;
  - slopes (5): seeds 2001-2005, learning slope 0.3 x L_u x M_c, with log L_u and log M_c ~ N(0, .5);
  - itemfreq (5): seeds 3001-3005, delta_i = -0.5 z_i + sqrt(.75) e_i;
  - phi .15, .3, .6: flight 1's seeds.

  The constructions are `reflight_floor_v3_rehearsal.truth` and `flight1_bridge06.planted_world`, unchanged. The seeds
  are the rehearsal's. They were fixed before half B's structure was counted, and on half B's structure they are new
  worlds.
- **The fit:** each world is fitted as the real data will be: Best-LR (`kt_check` encode and folds, C 1, `max_iter`
  1000), out of fold.
- **The statistic:** the judged one (s4.2), on **all rows**. The floor cannot be computed on U before RUN-OPEN, because
  U needs the hint fields. U's floor is computed in flight on the run cache and reported only, as in the re-flight.
- **Clauses** (exact text from `out/ledger/prior-flight2-retention-prep-1107.json`, `definitions_fixed_now`):
  - **N-centring:** the pooled mean of the 20 null T, with its t-CI (mean ± 2.093 x SD/√20), lies inside **±.005**.
  - **N-calibration:** the across-world SD of T is in **[0.8, 1.25]** times the median within-world bootstrap SE, and
    **at most 3 of 20** null CIs exclude 0.
  - **Family clause (amendment 1):** each family's mean systematic part, T(p_true - pred), lies inside **±.0025**.
  - **S:** phi .3's CI lies below 0.
  - **K:** phi .15's and phi .6's CIs lie below 0, and T(phi .6) < T(phi .3) < T(phi .15).
- **String:** `Retention floor: PASS at <commit>` or `Retention floor: FAIL at <commit>: <clauses>`, committed in
  `out/flight2-floor.json` before RUN-OPEN.
- **A FAIL means flight 2 does not open half B.** The result is `FLIGHT 2 NOT RUN: FLOOR`, and half B stays untouched
  for a later amendment (open question Q2).
- **If H3 drops any row in flight,** the run cache is a strict subset of the structure-only cache. Then the same 23
  worlds are rebuilt on the run cache and refitted in flight, sealed, before READ-OPEN. That reading becomes the floor
  of record, and both readings are printed. If H3 drops no row, the run's non-outcome arrays must equal the
  structure-only cache's byte for byte (an integrity check), and the pre-RUN-OPEN floor stands.

#### (b) E3's null rule, in v3 form, run in flight before READ-OPEN

E3's fit reads the `help` column (`df.help`, built from Correct First Attempt, Incorrects and Hints), so E3 cannot be
fitted on planted worlds before RUN-OPEN. The re-flight's E3 null rule required three CIs each covering 0 and the mean
of the three inside ±.01. That is the form showed to fail a centred instrument 14-16% of the time. So this draft
registers E3's null rule in floor v3's form instead (open question Q3):
- **Worlds:** E3 (the bundle, `step+dose@all`) is fitted on all 20 null worlds of (a), on the run cache, 5 folds each,
  sealed.
- **E3 N-centring:** the pooled mean of E3's 20 null T, on the judged statistic, with its t-CI, lies inside ±.005, on
  all rows **and** on U.
- **E3 N-calibration:** at most 3 of 20 E3 null CIs exclude 0, on each set. The SD ratio is reported, not judged:
  E3's bootstrap SE on nulls has never been measured.
- **E3 family clause:** each family's mean systematic part of E3, T(p_true - E3), lies inside ±.0025, on all rows.
- **A failure, or any invalid E3 null fit (C7),** reads `FLIGHT 2: RETENTION NOT READ: FLOOR (E3)`.
- **This rule has not been rehearsed on any corpus.** Its rehearsal on spent half A and bridge06 is a RUN-OPEN
  condition (s8, G6), with its predictions written first. If the rehearsal fails, this section is amended before
  RUN-OPEN, and the amendment is reviewed.

### 4.4 Per-bin T, report only

The bins are [1, 3), [3, 7), [7, 14), [14, 28), [28, 56) and [56, inf) days, with one half-open definition for every
bin (open question Q9). Each bin uses the same arithmetic and its own row selection
(`reflight_floor_v3_longbins.contexts`): the short bins use the registered same-row pairing, and the long bins use the
uncapped pairing. For E3 and Best-LR, on U and on all rows, the report prints for each bin:
- T with its CI;
- half B's own in-flight null offset (the 20 Best-LR nulls' pooled mean and t-CI in that bin), and E3's;
- the bias-corrected T;
- **the rehearsed null offset on spent half A**, copied from `out/audit/flight2-retention-prep-2026-11-07.json`;
- the bin's floor clauses on half B's worlds, report only.

Rehearsed Best-LR null offsets on spent half A (all rows; pooled mean of 20 [t-CI]; the floor in that bin):

| bin | gap rows (half A) | null offset | floor on half A |
|---|---|---|---|
| 1-3 | 14,016 | -.0011 [-.0033, +.0012] | FAIL (SD/SE 0.75, conservative) |
| 3-7 | 35,904 | -.0014 [-.0034, +.0007] | PASS |
| 7-14 | 16,084 | +.0012 [-.0017, +.0042] | PASS |
| 14-28 | 10,101 | +.0045 [+.0011, +.0079] | FAIL |
| 28-56 | 6,468 | +.0076 [+.0031, +.0122] | FAIL (Best-LR misfit, systematic +.0071 / +.0104) |
| 56+ | 6,680 | -.0019 [-.0063, +.0025] | FAIL (width) |
| all returns (judged) | 89,259 | +.0007 [-.0006, +.0020] | **PASS** |

No bin is judged. A bin's T is never read as a verdict, including where its floor passes on half B.

### 4.5 The dose shape past 28 days (stated prediction, report only)

- **What is read:** each fold's fitted dose g at the 28, 56, 365 and 3000 day knots, from E3's sealed fit records. The
  derived quantity is Δ = g(3000 d) - g(28 d), the sum of the increments on the 56, 365 and 3000 day knots, on E3's
  offset scale.
- **Prediction: FLAT.** Δ < .05 on at least 4 of 5 folds, as on half A, where it was 0 on all five folds.
- **Disconfirming result: RISING.** Δ >= .05 on at least 3 of 5 folds, as on bridge06's 1,155 rows. Anything else is
  printed as MIXED.
- **NEW threshold:** .05 is new. It is about a sixth of half A's fitted step (.22-.31). It is report-only and decides
  nothing.

### 4.6 Relearning (item `flight2-relearning`): optional, report only

- **The residual:** the out-of-fold E3 residual, r = y - P, on U.
- **Positions:** for each return on a (learner, KC combination) with a gap of 7 days or more, and separately 28 days or
  more, the answers on that combination after the return are numbered 1, 2, 3 and 4-5, up to the next return.
- **The offset:** offset_j is the mean residual at position j minus the mean residual on answers 11 and later after
  any return (the within-sitting level). Its CI is a learner bootstrap, 200 resamples, seed 3.
- **Prediction:** offset_2 at 7 days or more has its CI wholly below 0, with a point in [-.03, -.005]. On spent half
  A, post hoc, it read about -.02.
- **Disconfirming result:** offset_2 lies inside ±.005, with its CI covering 0.
- **NEW thresholds,** report only. **No floor was rehearsed for it**: no planted world with a transient offset exists.
  So neither outcome is a finding about relearning. It describes E3's residual shape only. It enters no verdict string.

### 4.7 Next answers and false mastery: carried as secondary endpoints, thresholds unchanged

The jobs that flight 2 needs anyway (IRT and Best-LR for H2 and the corpus clause, and E3 `cur` for T) also yield the
next-answer endpoints. So they are carried, judged with the re-flight's thresholds, **unchanged and with no new
threshold**:
- **N1:** the lower 95% CI bound of E3 - Best-LR (AUC, U) is >= -.02.
- **N2:** the lower CI bound of E3 - IRT is > 0.
- **N3:** on all rows, ECE <= .02 and the recalibration slope is in [.9, 1.1].
- **The same disclosures:** the U-strict suffix (C8), the max_iter-5000 suffix (re-flight A1.6) and C12's wording.
- **False mastery:** F1 and F2 on `E3_mast`, as the re-flight.
- **Forgetting sensitivity:** `none` and `fast`, reported.
- **Strata:** `score_preflight2.strata_masks`' 20 strata, and s5.1's mechanism flag (E3 - Best-LR on the < 30
  training-row stratum at or below -.05), all report only.

**These do not decide flight 2's verdict, which is retention.** A next-answers or false-mastery failure is appended to
the flight string as a suffix (s6). It is a replication of flight 1 on a fresh half. A failure here does not change
flight 1's recorded status by itself. The main session records a decision (open question Q5).

### 4.8 The flags flown, and how each spread is reported

These are `flight.yaml` `retention-weeks.fly_flagged`: four, plus the estimator flag.

| flag | reason (`flight.yaml`) | spread reported |
|---|---|---|
| `untested-effort-state` | one-sided target only | its null run against flight 2's proxies |
| `untested-familiarity-recognition` | its null passes its target by guessing | same |
| `untested-coupling` | no firm target | same |
| `untested-cognitive-load` | form miss, F1 not yet in `world.py` | same |
| `state-estimator-overconfidence` | simulator intervals under-cover; | T at k = 1, 1.5, 2 on real half B (below) |

- **The four untested mechanisms (revision 4's rule: DEPENDS where |z| > 2).**
  - **What exists:** `traces/untested_spread/<mechanism>.json` covers **flight 1's** proxies only (LF_rt, LC_rho,
    P5_item_repeat, IL1_d1; seeds 0-1, n 1,500; 5 Nov). `untested-coupling` already reads DEPENDS on LF_rt ([sealed],
    z 3.3).
  - **What is owed:** flight 2's proxies are IL1_d1, P9_testing, LF_rt and KPg_gap. P9_testing and KPg_gap have no
    spread run, and the existing runs predate the bundle's simulator parts 2-3.
  - **A RUN-OPEN condition (s8, G8):** a spread run of each of the four nulls on all four flight-2 proxies, at the
    bundle's simulator setting, committed.
  - **Reporting:** the result prints a mechanism x proxy table (delta, z, DEPENDS), with each spread file's commit.
    These flags concern the simulator's proxies, not the real-data T, so they are a disclosure in the result's
    `flags_flown` block and in the .md. They add no suffix to the string (open question Q6).
- **`state-estimator-overconfidence` (rule, spread).**
  - **The computation:** in flight, on half B, the judged statistic is recomputed with E3's predictive P rescaled at
    posterior-variance scale k = 1, 1.5 and 2, as `estimator_spread.py` does: P_k = c + (d - c) sigmoid(a (m + beta x -
    h - b) / sqrt(1 + pi a² k v / 8)). Only the predictive is rescaled; the filter's updates are not re-run. k = 1 must
    reproduce E3's P to 1e-9, or the spread is reported as not computed.
  - **The result:** dT = T(k = 2) - T(k = 1) on U and on all rows. If |dT| > .0025 on either set, the flight string gets
    `(STATE-ESTIMATOR SPREAD: DEPENDS, dT <v> (<set>))`.
  - **half-A spread is printed beside:** T(U) -.0045 / -.0048 / -.0053 at k = 1 / 1.5 / 2, dT(k = 2) -.0008
    [-.0010, -.0005], on the 1-28 day pairing.
  - **The limit, stated:** coverage test could not see a posterior 1.40 times too narrow (`NOT READ: FLOOR`).
    So this flag is neither cleared nor confirmed. Its effect on T is what is reported.

**Not flown flagged, and why this draft cannot settle it.** `flight.yaml`'s computed block reads **flight 2: BLOCKED BY
4**. The four BLOCKING subsystems are memory, misconceptions, help and motivation, holding 13 blocking items. PLAYBOOK
§4 (rig 4) allows a flight only when it CAN FLY. This draft does not flag those mechanisms, and does not choose to fly
past them. That is a scope decision (open question Q1; s8, G10).

## 5. Prespecified predictions and priors

Written after the priors were committed and before half B is opened. **Constraint, as the re-flight's
A1.2:** half A's values are development readings of the same course. None is cited as out-of-sample evidence. They
are disclosed in the header, and the priors are written knowing them.

### 5.1 Primary endpoint: retention over weeks to a term (the judged T, s4.2)

- **Prediction:** `FLIGHT 2 RETENTION: PASS`. On U and on all rows:
  - E3's T has a CI covering 0, within [-.03, +.03];
  - E3 - Best-LR's paired CI lies above 0;
  - Best-LR reads `MISSES SHORT-GAP FORGETTING`, with T below -.03.
- **Disconfirming results (judged on U first, then all rows):**
  - **(b)** E3's CI is wholly below 0: E3 misses forgetting over weeks. If that CI is also wholly below -.03, the miss
    is a large one.
  - **(c)** E3's CI covers 0, but E3 - Best-LR's paired CI is not above 0.
  - **(d)** E3's CI is wholly above 0: E3 over-predicts forgetting.
  - **(e)** U passes, but all rows fail (or the reverse).
  - **Untested:** `FLIGHT 2 NOT RUN: FLOOR`, `RETENTION NOT READ: FLOOR (E3)`, `RETENTION UNINFORMATIVE: ...`, or an
    invalid run.
- **Best-LR:** T below -.03 on both sets. **Disconfirming result:** Best-LR's CI reaches above -.03.
- **Basis:**
  - The gap term is a two-parameter offset whose form, not bridge06's or half A's fitted values, transfers.
  - Half B shares half A's course, year and schedule (prep §1), so the same contrast is expected.
  - The risk named in the header: on half A, E3 on all rows sat at about -.011 with its CI below 0. A larger half B
    narrows the CI, so the all-rows clause is the likeliest point of failure.

### 5.2 The floor

- **Prediction:** `Retention floor: PASS` on half B's own worlds. Half A passed with room: +.0007 [-.0006, +.0020],
  SD/SE 1.03, 1 of 20 CIs excluding 0.
- **Disconfirming result:** any clause fails. The calibration ratio is the likeliest, since bridge06 sat at 0.80.
- **E3's null rule:** predicted to pass. E3's three registered nulls on half A read -.0006, -.0050 and -.0010. Its
  disconfirming result is any E3 clause failing.

### 5.3 Per-bin (report only)

- **Prediction:** E3's bias-corrected T lies inside [-.03, +.03] in every bin, and does not fall with the gap across
  the bins past 7 days.
- **Disconfirming result:** a bias-corrected CI wholly below -.03 in any bin, or T falling monotonically across
  7-14, 14-28, 28-56 and 56+.
- **Best-LR:** below -.03 in every bin from 3-7 days on.

### 5.4 Dose shape and relearning (report only)

- s4.5: FLAT.
- s4.6: offset_2 below 0, in [-.03, -.005].

### 5.5 Next answers and false mastery (secondary)

- **Prediction:** N1, N2 and N3 hold, and `FALSE MASTERY WITHIN TOLERANCE`.
- **Disconfirming results:** as the re-flight's s5.1 and s5.3.

### 5.6 Priors (from `out/ledger/prior-flight2-registration-1107.json`, committed)

| outcome | P |
|---|---:|
| Best-LR floor v3 (all returns, half B, before RUN-OPEN) passes | .80 |
| clauses: N-centring / N-calibration / family / S and K | .92 / .88 / .92 / .98 |
| E3's null rule (v3 form) passes, given the floor passes and the run is valid | .82 |
| harness holds (H0, H2, H3) | .94 |
| a valid E3 run (C7) | .95 |
| corpus clause (Best-LR misses, on both sets) / separation clause holds | .96 / .97 |
| E3 band on U / on all rows | .50 / .25 |
| E3 - Best-LR's paired CI above 0 on both sets | .96 |
| `FLIGHT 2 NOT RUN: FLOOR` | .20 |
| `FLIGHT 2 NOT READ: INTEGRITY \| HARNESS \| SCORER ERROR` | .06 |
| `FLIGHT 2: NOT A VALID E3 RUN` | .04 |
| `FLIGHT 2: RETENTION NOT READ: FLOOR (E3)` | .12 |
| `FLIGHT 2: RETENTION UNINFORMATIVE: ...` | .03 |
| `FLIGHT 2: RETENTION PASSED` | .13 |
| `FLIGHT 2: RETENTION FAILED` | .42 |
| given FAILED: on all rows only (U passes) / E3's reading MISSES | .60 / .85 |
| E3 T(U) point estimate in [-.015, +.005]; E3 T(all) in [-.020, -.003]; Best-LR T(U) in [-.09, -.05] | .70; .70; .75 |
| the state-estimator spread stays within .0025 at k = 2 | .90 |
| per bin: E3 bias-corrected inside ±.03 in every bin / falls with the gap past 7 d / Best-LR below -.03 from 3-7 d on | .60 / .15 / .80 |
| dose FLAT / RISING / MIXED | .65 / .20 / .15 |
| relearning: offset_2 below 0, in [-.03, -.005] / inside ±.005 | .50 / .30 |
| N1 / N2 / N3 / next answers PASS | .75 / .97 / .65 / .50 |
| false mastery within tolerance | .70 |
| at least one untested flag reads DEPENDS on a flight-2 proxy | .90 |

The flight strings sum to 1.00. **The reason for the low PASS:** flight 1's rule needs E3's CI to cover 0 on all
rows, and the same course read -.011 there with its CI below 0.

## 6. Verdict strings (pre-stated)

The scorer computes every string with flight 1's functions, in flight 1's wording, and renames `FLIGHT 1 ` to
`FLIGHT 2 ` (and `FLIGHT 1:` to `FLIGHT 2:`) at the end, as the re-flight did. The self-test on flight 1's stored
outputs (s8, G5) checks the same path.

- **Before RUN-OPEN:** `Retention floor: PASS at <commit>`, or `Retention floor: FAIL at <commit>: <clauses>`. On a
  FAIL the flight's string is `FLIGHT 2 NOT RUN: FLOOR`, and half B is not opened.
- **Reading strings:**
  - `FLIGHT 2 NOT READ: INTEGRITY: <failures>`
  - `FLIGHT 2 NOT READ: HARNESS`
  - `FLIGHT 2 NOT READ: SCORER ERROR`
- **Retention strings:**
  - `FLIGHT 2 RETENTION: PASS`
  - `FLIGHT 2 RETENTION: FAIL: <E3's reading>, T <v> [<lo>, <hi>], E3 - Best-LR <v> [<lo>, <hi>] (<U|ALL ROWS>)`
  - `RETENTION UNINFORMATIVE: NO CONTRAST IN CORPUS (<set>)`
  - `RETENTION UNINFORMATIVE: BAND DOES NOT SEPARATE (<set>)`
  - `RETENTION NOT READ: FLOOR`, which applies only if the floor re-run in flight after an H3 drop fails
  - `RETENTION NOT READ: FLOOR (E3)`
  - `RETENTION NOT JUDGED: NOT A VALID E3 RUN`
- **Region (s5.1):** `(a) confirmed: ...`, `(b)`-`(e) against: ...`, or `untested: ...`.
- **The flight:**
  - `FLIGHT 2: RETENTION PASSED`
  - `FLIGHT 2: RETENTION FAILED: <retention string without its prefix>`
  - `FLIGHT 2: RETENTION NOT READ: <FLOOR | FLOOR (E3)>`
  - `FLIGHT 2: RETENTION UNINFORMATIVE: <clause> (<set>)`
  - `FLIGHT 2: NOT A VALID E3 RUN`
- **Suffixes, in this order:**
  - ` (NEXT ANSWERS: <FAIL: clauses>)` when N1-N3 do not all hold;
  - ` (FALSE MASTERY OUT OF TOLERANCE OR TOO FEW)`;
  - ` (STATE-ESTIMATOR SPREAD: DEPENDS, dT <v> (<set>))`.

  The next-answers string carries its own U-STRICT and MAX_ITER 5000 suffixes, as in the re-flight.
- **Statuses.** `flight.yaml` reads `flown-passed` on `FLIGHT 2: RETENTION PASSED`, `flown-failed` on `RETENTION
  FAILED` or `NOT A VALID E3 RUN`, and `planned` otherwise. The main session writes them.
- **After the reading,** work queue's held-out table records half B as **spent by flight 2**. After `FLIGHT 2 NOT RUN:
  FLOOR`, half B stays untouched.

## 7. Seal, compute and run-once (as the re-flight, s7 and A1.4, A1.7)

- **Runner:** `flight2.py`. **Scorer:** `score_flight2.py`. Both reuse the re-flight's and flight 1's functions, and
  copy only what cannot be called, marked "copied from".
- **Per-row data stay local** (DataShop terms):
  - In scratch, under `$FLIGHT2_SCRATCH/algebra0607-B/`: the raw file, both caches, the worlds, and every per-row
    prediction and filter quantity.
  - Committed: `out/flight2-floor.json` (aggregates), `out/flight2-integrity/`, `out/sealed/flight2/MANIFEST.json`,
    and the reading (`out/flight2-RESULT.json` and `.md`). `$FLIGHT2_SCRATCH` is registered under `not_data` in
    `data/data-sources.json` in the commit that first uses it.
- **Jobs in flight** (`flight2.job_list()`):
  - IRT and Best-LR x 5 folds;
  - E3 `cur`, `none` and `fast` x 5, sealed. `cur` also saves the per-row m, v, h and x and the item parameters for
    the spread;
  - E3 on the 20 nulls x 5, sealed;
  - Best-LR at `max_iter` 5000 x 5;
  - Best-LR on the 23 worlds of the run cache, only if H3 drops a row.
- **Compute,** scaled from measured times (about 5.5 core-minutes per E3 fold and about 6 per Best-LR world on half A's
  851k rows; half B has 957k):
  - before RUN-OPEN: the Best-LR floor, about 2.6 core-hours;
  - in flight: about 13-14 core-hours, of which E3 on the nulls is about 10 (about 3.5 h of wall time on 4 cores);
  - the scorer: about 30 minutes.
  - The rehearsals (s8) cost about 40 core-hours more, most of it E3 on null worlds. Q3 asks whether to cut that.
- **Order:**
  1. The Best-LR floor on the structure-only cache, committed.
  2. RUN-OPEN.
  3. The raw file's bytes and MD5 are checked.
  4. The loader runs.
  5. Every job runs, sealed where marked.
  6. The manifest is written once, for the complete set only.
  7. The records and the manifest are committed.
  8. READ-OPEN.
  9. **The scorer creates `out/flight2-RESULT.json` exclusively, empty.** The main session commits that empty
     placeholder with a commit note saying so, before the scorer opens any sealed file. This is the re-flight's
     pattern.
  10. One reading. Integrity first; then the harness alone (stop on a failure); then validity; then the floor strings,
      before any real T is judged; then everything else.
- **Run once:**
  - Every job refuses if its output exists, takes an exclusive lock, and logs each attempt.
  - An invalid fit (C7) is final.
  - A crash fix to a pinned file needs three steps (re-flight A1.4): a dated note, a new code check, and `--discard`
    of the attempt, unread.
  - After RUN-OPEN, no criterion, threshold, string, set or stratum changes. Any change is a deviation, reported with
    both readings, and the first rules.
- **No-read rule (re-flight A1.7 m1):** until READ-OPEN, nobody reads the cache's outcome arrays, `a working note not in this repository` or the logs.
  `lockdown` sets the run folders to mode 0700. The seal is a rule plus tamper evidence, not read-proof.

## 8. The gates

Each gate is checked by `flight2.run_open` or `flight2.read_open`, as the re-flight's were, unless marked.

- **G1. Independent registration review** (PROCESS 36). The reviewer has no part in this work and gets a blind brief:
  this file, the new code, the re-flight registration's s4 and A1, and the prep audit's §2. The brief carries no
  ledger, no decision ids and no traces. The review goes in `reviews/<date>-flight2-registration-review.md`, with one
  line `Verdict: APPROVED` or `Verdict: APPROVED WITH CONDITIONS`, and in the second case a line `Conditions: <N>`.
- **G2. Code check of every new file** (s9), by an agent with no part in the work:
  `reviews/<date>-flight2-code-check.md`, with one line `Verdict: CODE CHECKED` and a line `sha256 <path> <hash>` for
  every file in `flight2.PINNED`. That set is the re-flight's 20 files plus the new ones. Its pins must equal the files
  at RUN-OPEN.
- **G3. H0 at the new loader path** (`out/flight2-h0.json`, `H0: PASS`).
- **G4. The loader's own rehearsal (M6's pattern), run on spent half A of `algebra0607` in `--rehearse` mode:**
  - with `--keep A`, the cache equals the re-flight's half-A cache (md5 in its `load.json`);
  - the poison of half B leaves it byte-identical;
  - the negative control changes it.

  Also: `--keep B` is refused outside the real run, and half A is refused in the real run.
- **G5. The full-path rehearsal on spent data.** `flight2.py --rehearse` and `score_flight2.py --rehearse` run every
  job and the scorer on spent half A, through the loader's half-drop path. The record `out/flight2-fullpath-rehearsal.json`
  must read `FULL-PATH REHEARSAL: PASS`: the strings well formed, integrity clean, harness and E3 reached, a valid run,
  and no unpinned module. The reading itself stays in scratch, unread beyond form.

  Also: `score_flight2.py --selftest-flight1` reproduces flight 1's stored strings, and `--selftest-reflight`
  reproduces the re-flight's recorded `floor` and `retention` blocks on spent half A, on the registered 1-28 day
  context.
- **G6. Rehearsal of E3's null rule (s4.3b) on spent half A and bridge06,** on the 20 v3 worlds that already exist in
  scratch. The predictions go first in a committed prior file, and the rule must pass on both. This is a new
  measurement, and its result is a RUN-OPEN condition.
- **G7. The rehearsal bank (David, 7 Nov, QUEUE item 4: "any choice made on one spent corpus must hold on the
  others").** The judged all-returns statistic's Best-LR floor v3 is rehearsed on spent assist17, as on half A and
  bridge06, with predictions first. A FAIL there sends choice back for a decision before RUN-OPEN.
- **G8. The flag spreads on flight 2's proxies** (s4.8), committed.
- **G9. The Best-LR floor of record** (s4.3a) reads `Retention floor: PASS`, committed.
- **G10. Flight 2 CAN FLY** in `flight.yaml`'s computed block. Otherwise there must be a decision, by David or
  delegated by him, to fly with named subsystems BLOCKING, naming each one and how it is disclosed (Q1).
- **G11. RUN-OPEN.** Exactly one non-DRAFT registration and one review exist, both committed unchanged. The review's
  verdict is APPROVED, or WITH CONDITIONS with every condition met by a commit that descends from the review's commit.
  The registration ends with `Review conditions met: 1 <commit>; ...` and the open line. G2-G10 hold at the current
  pins.
- **G12. READ-OPEN.** RUN-OPEN holds. The manifest is committed, unchanged since it was first added, and complete.
  Every job record is committed, run at the pinned hashes at start and end, with no unpinned module loaded. The code
  check's pins equal the files now.
- **G13. Run once, and the empty-placeholder commit note** (s7, step 9).
- `flight2.py --gates` prints every gate with its reason. `--gate-selftest` mutates each text-level part (verdict
  lines, conditions, the open line, pins, the floor string) and checks that each one refuses.

## 9. Code needed (none written in this draft)

| new file | does | reuses (imports unchanged; nothing in `reflight.PINNED` is edited) |
|---|---|---|
| `flight2_loader.py` | half B into flight 1's row cache, behind flight 2's gate; `--rehearse` on spent half A; the structure-only cache (s3) | `reflight_loader` (pass 1, the half rule, the pass-2 `awk`/`cut` commands, `build_rows` via `flight1_bridge06`), `reflight_split`, `reflight_halfa_structure`'s guard |
| `flight2_floor.py` | the 23 Best-LR worlds on the structure-only cache; the v3 clauses on the judged statistic; `out/flight2-floor.json` | `reflight_floor_v3_rehearsal.truth`, `job`, `pooled`, `summ`; `reflight_floor_v3_longbins.contexts`, `judge`; `flight1_bridge06.planted_world`, `stat`, `summarise` |
| `flight2.py` | gates, jobs, seal, manifest, lockdown, discard, H0, rehearse, plan | `reflight.py`'s functions (`closure`, `code_hashes`, `_lock`, `pool`, `write_manifest`, `records_ok` pattern), with paths and the gate set parameterised by copying (marked) where they cannot be called |
| `score_flight2.py` | the reading of s4 and s6 | `flight1_bridge06.retention_on`, `retention_steps`, `stat`, `summarise`; `score_reflight` (`integrity` pattern, `harness_check`, `compose_flight` pattern, `rename`); `score_preflight2.strata_masks`; `reflight_floor_v3_longbins.contexts` |
| (in `score_flight2.py`) the state-estimator spread | P_k at k = 1, 1.5, 2 and dT | `estimator_spread.py`'s P_k formula and its k = 1 check; the per-row m, v, h, x that `job_e3 cur` must save (as `estimator_spread.py` saved them) |
| (in `score_flight2.py`) the relearning offsets | s4.6 | the logic of `working copy/retblock/check.py`, which is **not committed**. It must be committed and code-checked, not copied from scratch unseen |
| (in `score_flight2.py`) the dose read | s4.5 | the gap-term parameters in E3's fit records (`estimator.calibrate`'s output) |
| a spread runner on flight 2's proxies | s4.8 | the revision-4 untested-spread runner that wrote `traces/untested_spread/` |
| `out/ledger/prior-flight2-*-rehearsal-*.json` | G6, G7 predictions | |

## 10. Open questions for the reviewer (not resolved here)

1. **Flight 2 is BLOCKED BY 4** (memory, misconceptions, help and motivation: 13 blocking items). Among them,
   memory-forgetting and spacing still have their rig-1 isolation tests to rerun, and lesson-attachment and
   summer-break have none. PLAYBOOK §4 makes CAN FLY the entry condition for rig 4. resolved four flags only. Can
   a registration be approved while the flight's subsystem verdict is BLOCKING, with G10 as a RUN-OPEN condition? And
   is "fly with these named as flagged" a decision for David? Related ledger inconsistency: `flight2-relearning` is
   noted "report only, not a blocker", but the readiness rule counts it as blocking item 3 on flight 2's path,
   because it is a NOTICED item naming memory-forgetting.
2. **The floor before RUN-OPEN.** This draft runs Best-LR's floor on a structure-only cache before half B is opened, so
   a floor failure leaves half B unspent (`FLIGHT 2 NOT RUN: FLOOR`). The re-flight ran its floor in flight. Is the
   earlier floor sound (the rows equal the run cache when H3 drops nothing), and is the re-run rule after an H3 drop
   right?
3. **E3's null rule.** This draft replaces the re-flight's rule (three CIs covering 0, |mean| <= .01) with a v3-form
   rule on all 20 nulls (s4.3b). That rule has never been rehearsed, and it costs about 10 core-hours in flight and
   about 25 in rehearsal (G6). Alternatives: the 10 plain nulls only; or keep the re-flight's rule and accept its
   known false-fail rate. Should the E3 SD ratio be judged?
4. **"E3's CI covers 0" on all rows.** Flight 1's rule is kept unchanged. On half A, E3's all-rows CI sat wholly below 0
   (about -.011), and a larger corpus makes a small real offset fail more easily. Changing to a pure equivalence band
   now would be a choice made after seeing half A, so this draft does not make it. Should all rows stay judged, or
   become report-only, with U alone judged (all rows carry the help shift)? Whatever is chosen must be fixed before
   RUN-OPEN, and disclosed as chosen with half A's value known.
5. **Next answers on half B.** They are carried, judged with unchanged thresholds, outside the flight's verdict, as a
   suffix. If N1 fails here, what happens to flight 1's flown-passed status?
6. **The untested flags' spreads** (s4.8). Are simulator null spreads on flight 2's proxies the right disclosure for a
   real-data retention flight? KPg_gap's only clause is graded hazy and report-only; should it carry a DEPENDS mark?
   Should a DEPENDS add a suffix?
7. **The reading words.** Flight 1's "SHORT-GAP" words are kept so that flight 1's functions are called unchanged.
   Should they be renamed at the end (for example to `FORGETTING OVER WEEKS`), with the self-test covering the rename?
8. **The weight of long gaps.** About 15% of the judged statistic's gap rows lie past 28 days. Does the pooled T answer
   "weeks to a term" well enough (reason), given that the per-bin report is never judged?
9. **Bin edges.** The two blocks of the half-B structure file count the 14-28 bin as 11,849 and 11,844 rows: the short
   bins in the code use an upper edge of 28.0001, and the long bins start at 28. This draft fixes one half-open
   definition, [lo, hi). Confirm.
10. **Folds within half B only.** Spent half A could be added to the training learners without touching half B's
    outcomes. This draft keeps the re-flight's design: folds within the flying half. Confirm.
11. **The rehearsal bank (G7).** David's QUEUE item names bridge06, half A and assist17. Is the Best-LR floor on
    assist17 enough, or must G6 (E3's null rule) also run there?

## 11. Changes to this draft before review (dated; unreviewed, so edited in place)

- **7 Nov 2026 (~18:10 UTC):** priors committed, then this text written. No run. No half-B outcome field
  read.
- **7 Nov 2026, note on the time above (review m3; added with Amendment 1, the line above left as written):** the
  "~18:10 UTC" is wrong, and so is the priors file's `written_at_utc` of 18:10Z. The commit times are: priors
  **, 16:59:58 UTC**; this draft **, 17:04:51 UTC**. is an ancestor of an earlier commit, so the order
  stated in the header holds. The priors file is not rewritten.

## Amendment 1

Written 7 Nov 2026 (~17:25 UTC) after the independent review (`reviews/2026-11-07-flight2-registration-review.md`,
17:14:57 UTC: `Verdict: APPROVED WITH CONDITIONS`, `Conditions: 5`, no blocking finding; decision). It
was written before RUN-OPEN, before any flight-2 job ran and before any outcome field of half B was read by anyone. Its
author's prior on whether each condition can be met as stated was committed first
(`out/ledger/prior-flight2-amendment1-1107.json`, in an earlier commit, 17:17:43 UTC; that file's own `written_at_utc` of
20:00Z is wrong in the same way as m3's, and the commit time stands). The author read the review, the draft,
the re-flight draft's Amendment 1 (format), `BRIEF-TEMPLATE.md`, `flight.yaml`'s flight-2 headline, the priors
file's `known_before` list, and the function lists of the code named in A1.12 (with the bodies of
`planted_world`, `retention_on`, `retention_steps`, the v3 floor's `truth`, `job`, `summ`, `pooled` and `score`, the long
bins' `contexts` and `judge`, `reflight_loader.gate` and `load`'s opening, `score_reflight.compose_flight` and
`rename`, and `traces/untested_spread.py`'s header and `main`'s opening). The author did not read any outcome of half B, any untouched
KDD file, ASSISTments 2012, `out/sealed/` or anything under the programme's private research folder.

**The text above stays as reviewed.** Where this amendment differs from it, the amendment governs. Each place where a
threshold, prediction, prior or string above is changed is marked **CHANGED (review <id>)** below. Nothing else above
is changed. Every new number here is report-only unless it says otherwise.

The review's five conditions are its M1-M5. Condition 1 (M1) is not met by this amendment (A1.1). Conditions 2-5 are
met in text here; their code parts (the M2 suffix in `score_flight2.py` with its self-test, and the L line in
`flight2_floor.py`) are owed in A1.12 and are met only when that code is committed and code-checked (G2).

### A1.1 Condition 1 (M1, G10): awaits David's scope decision (a working note not in this repository FOR DAVID item 1)

**Not met. G10 awaits David's scope decision (a working note not in this repository FOR DAVID item 1).** Until that decision exists, RUN-OPEN
refuses. No agent writes it.

So that the decision can be checked against the condition when it comes, G10 is restated with the review's content.
This changes no threshold:
- G10 holds only when `flight.yaml`'s computed block reads flight 2 **CAN FLY**, or a decision record exists, by David
  or delegated by him in words that name flight 2, which covers all three of:
  1. the four BLOCKING subsystems (memory, misconceptions, help, motivation): flown with each named and disclosed in
     `flags_flown`, cut from flight 2's cone, or held;
  2. the rig-3b clause: the pre-flight result that covers flight 2's subsystems and proxies (P9_testing and KPg_gap
     included), or a statement that none does and that the flight goes without one;
  3. the item `flight1-retention-stat`, which can only clear through this flight's own endpoint.
- `flight2.run_open` reads the decision id from the registration's `Review conditions met:` line (condition 1) and
  checks that `the earlier decision log (not in this repository)` holds it with `decided_by` `human:david`, or a delegation in the log's form
  `agent (delegated by human:david, <date>)` whose delegation names flight 2. No agent
  writes that decision record.
- The count in s4.8 and Q1 is 12 blocking items, not 13 (m2, A1.10).

### A1.2 Condition 2 (M2): the E3 bias-corrected suffix, fixed now

The judged rule (s4.2) stays as flight 1's. This adds a disclosure only.

- **When it applies.** On each judged set (U, then all rows), whenever the retention rule is read: the floor strings
  passed, E3's null rule was computed on valid fits, and the run is valid (C7).
- **The bias-corrected reading.**
  - E3's bias-corrected T is E3's real T minus the pooled mean of **E3's own 20 null T** on that set (s4.3b).
  - Its CI is the judged CI's centre moved by the same amount, with half-width sqrt(hw² + (1.96 x SE of the null
    mean)²). This is s4.2's existing report, unchanged.
  - Its reading word comes from flight 1's rule applied to that CI: `MISSES SHORT-GAP FORGETTING` if the upper bound
    is below 0; `OVER-PREDICTS FORGETTING` if the lower bound is above 0; `NO SHORT-GAP CONTRAST DETECTED` otherwise.
- **The suffix.** Where that word differs from the judged CI's word on a judged set, the retention string and the
  flight string get
  ` (E3 BIAS-CORRECTED <U|ALL ROWS>: <reading>, T <v> [<lo>, <hi>])`.
  - Three decimals, rounded once from the unrounded values.
  - U first, then ALL ROWS, if both differ.
  - It comes straight after the retention part of the flight string, before every suffix of s6 (A1.11 gives the full
    order).
  - It applies on a PASS as well as on a FAIL. The reading words in it are renamed with A1.9's map.
  - It never changes the verdict. A FAIL with this suffix is still `FLIGHT 2: RETENTION FAILED`.
- **Added to s4.3 (the review's sentence):** the N-centring edge of ±.005 is about one judged half-width (about .005
  expected on half B's all rows). So a pass of the floor does not make a FAIL of size below about .005 attributable to
  E3. The suffix is how a reader sees a FAIL that the instrument's offset could have made.
- **Code:** `score_flight2.bias_corrected_suffix`, with a self-test (A1.12).
- **Prior, after review (a new, separate line; nothing in s5.6 is changed):**

  | outcome (after review, 7 Nov 2026, before any half-B outcome) | P |
  |---|---:|
  | the E3 BIAS-CORRECTED suffix appears on at least one set, given the retention rule is read | .15 |

  Basis: on half A's 1-28 day pairing, E3's three nulls averaged -.0022, and correcting by that leaves the all-rows
  reading at MISSES and U at NO CONTRAST. A different word needs an E3 offset near the size of a half-width.

### A1.3 Condition 3 (M3): a report-only planted line for gaps of 28 days or more, and the PASS wording

**(a) The L line, added to the pre-RUN-OPEN Best-LR floor (s4.3a, G9).**
- **Worlds:** three, `long-a`, `long-b` and `long-c`, with **seeds 5001, 5002 and 5003**, fixed now. No floor world
  uses these seeds (plain 101-103 and 1001-1007; slopes 2001-2005; itemfreq 3001-3005; phi 201, 301, 401).
- **The construction:** `flight1_bridge06.planted_world`'s body, with phi .3 applied only where the gap on the KC
  combination is 28 days or more:
  logit = alpha_u - delta_i + 0.3 log(1 + opp) - 0.3 log(1 + gap) x [gap >= 28 d].
  - The random draws are in planted_world's order: alpha, delta, then y.
  - With the threshold set to 0 days and seed 301, the construction must reproduce planted_world's `phi0.3` world bit
    for bit (a self-test, A1.12).
  - It returns y, p_true and p_noforget, as planted_world does.
- **The fit:** the floor's, unchanged: Best-LR (`kt_check` encode and folds, C 1, `max_iter` 1000), out of fold, on the
  structure-only cache.
- **What is printed** in `out/flight2-floor.json`, block `long_gap_line`, for each world and for the three together:
  - the pooled T on the judged statistic (all rows) and its CI;
  - the truth, T(p_true - p_noforget) on the same context, and the share recovered, T / truth;
  - the true contrast inside the long-gap rows alone, D28, and the pooled sensitivity s = T / D28: the share of a
    long-gap miss that reaches the pooled T.
    - D28 is T(p_true - p_noforget) on a context whose gap rows are those of 28 days or more and whose same rows are
      the all-returns same rows. This is `reflight_floor_v3_longbins.contexts`' construction for its long bins, with
      the two bins joined.
  - **the detectable long-gap miss**, m50 = 1.96 x SE / s, where SE is the median within-world bootstrap SE of the 20
    Best-LR nulls. It is the miss confined to gaps of 28 days or more that would fail a centred E3 under "covers 0"
    about half the time.
    - At the reading, m50 is printed again with SE = E3's own all-rows half-width / 1.96.
- **It is report-only.** It enters no clause of the floor and no string, so it cannot leave half B unspent. If any of
  the three fits fails (C7's tests), the line prints `L LINE: NOT COMPUTED` and the floor string is unchanged.
- **Cost:** about 20 core-minutes on top of s7's 2.6 core-hours.
- **Prior, after review (a new, separate line):**

  | outcome (after review, 7 Nov 2026) | P |
  |---|---:|
  | the L line's pooled CI lies wholly below 0 (all three worlds) | .90 |
  | m50 (pre-RUN-OPEN, Best-LR null SE) lies in [-.06, -.025] | .65 |

  Basis: the review's arithmetic (s about .147 times the recovery factor; m about -.035 at 50% power).

**(b) The PASS wording. CHANGED (review M3): the name of the endpoint.** s5.1's heading and s4.2 call the endpoint
"retention over weeks to a term". That name is withdrawn from every reported PASS.
- **Any PASS is worded:** "retention over returns of 1 day or more, pooled (about 85% of gap rows under 28 days)". On
  half B, 15,136 of the 101,132 kept gap rows are past 28 days, so 85.0% are under 28.
- **Beside it, always:** the L line's m50 at the reading, as "a miss confined to gaps of 28 days or more is detectable
  at about 50% only from m50 = <v>".
- "Retention to a term" is never written without the per-bin report (s4.4) next to it.
- This wording rides in the result (`out/flight2-RESULT.json`, field `pass_wording`), in the .md, and in the status
  note the main session writes in `flight.yaml` on `flown-passed`.
- The string `FLIGHT 2: RETENTION PASSED` itself is unchanged.

### A1.4 Condition 4 (M4): a half-B next-answers result, decided now

**CHANGED (review M4): s4.7's last paragraph and Q5.** "The main session records a decision" is withdrawn. The rule is:
- N1-N3 and F1/F2 on half B **never change flight 1's recorded status**. stands as registered.
- A **failure** is recorded in `flight.yaml`'s flight-1 block as `replication on half B: FAIL: <clauses>`, using the
  clause names of the next-answers and false-mastery strings (for example `N1`, `N3`, `F2`). It opens a triage item on
  the failing clause through `items.py` (kind `miss`), and that item's first step is a fresh-eyes audit (PROCESS 28).
- A **pass** is recorded as `replication on half B: PASS`.
- `score_flight2.py` writes the exact record string into the result, in a field `flight1_replication`. The main session
  copies it into `flight.yaml` verbatim. The flight-2 verdict and its suffixes (s6) are unchanged.
- No threshold changes. N1-N3, F1 and F2 keep the re-flight's thresholds.

### A1.5 Condition 5 (M5): the header's disclosure, completed

**CHANGED (review M5): the header's paragraph "Disclosure: what the author knows of the same course".** It is extended
as follows, and the extended text governs.

The author knew every half-A, bridge06 and half-B-structure value below when the draft was written. This is the
priors file's `known_before` list, item by item (`out/ledger/prior-flight2-registration-1107.json`). Items 2-6 and 8
were in the record (the retention-prep and retention-blocker audits) when chose the judged statistic. Item 7
 came after. Items 1 and 9 predate it; whether author weighed them is not recorded, so they are
listed as known:
1. re-flight on half A (spent): next answers PASS; E3 - Best-LR (AUC, U) -.0024 [-.0034, -.0014]; recalibration
   slope .935; false mastery within tolerance; H3 dropped 0 rows;
2. half A, registered 1-28 d pairing, unread (the floor failed): E3 T(U) -.0045 [-.0107, +.0015]; E3 T(all rows) -.0109
   [-.0169, -.0049], its CI wholly below 0; Best-LR T(U) -.068, T(all) -.0749 [-.0810, -.0689];
3. half A, E3 on the three registered nulls (1-28 d pairing, all rows): -.0006, -.0050, -.0010 (mean -.0022). E3's null
   T on the all-returns pairing and on the v3 null families has never been computed;
4. floor v3 amended, all-returns statistic (Best-LR nulls): half A +.0007 [-.0006, +.0020], SD/SE 1.03, 1 of 20 CIs
   exclude 0; bridge06 -.0013 [-.0023, -.0003], SD/SE 0.80 (at the 0.8 edge), 1 of 20; phi .3 reads -.102 against a
   planted -.122 on half A;
5. per bin on half A: 14-28 +.0045, 28-56 +.0076 (Best-LR misfit), 56+ fails on width;
6. half B structure: 675 learners, 957,236 rows after the non-outcome filters; returns of 1 d or more 103,845;
   v2-kept gap rows per bin 15,450 / 40,182 / 18,718 / 11,646 / 7,746 / 7,390;
7. T(U) at k = 1 / 1.5 / 2 on half A -.0045 / -.0048 / -.0053; dT(k = 2) -.0008;
8. half A's dose past 28 d flat on all five folds (increments 0); bridge06's rising to 90 d on 1,155 rows;
9. half A's post hoc relearning table: the 2nd answer after a 7-28 d return -.010 [-.015, -.005], against a level of
   +.010 (answers 11 and later).

And the review's sentence, adopted as written: **"chose the pooled statistic with E3's half-A residual by gap bin
(retention-blocker §2) known; E3's all-returns T on half A has never been computed (prep §5)."**

The header's line "No threshold here was chosen with it in view" stays true of thresholds. It is not a claim about the
choice of row selection. That choice was made with items 2-5 and 8 and the residual table in view. The
direction of any bias from it is not known: the residual table suggests E3 would pass the long bins as well.

### A1.6 Answers to the open questions (Q2-Q11), adopted where the review recommends

| Q | adopted | where |
|---|---|---|
| Q1 | approval is separable from scope; flying past BLOCKING is for David | A1.1 |
| Q2 | the floor before RUN-OPEN is kept, with its re-run rule after an H3 drop, reworded (m8) | A1.10 m8 |
| Q3 | E3's null rule stays in v3 form on all 20 nulls; the SD ratio stays report-only; m5's limit is added | A1.10 m5 |
| Q4 | **flight 1's rule is kept unchanged, with U and all rows both judged**; M2's suffix is added | A1.2 |
| Q5 | decided now | A1.4 |
| Q6 | the spreads are the right disclosure; KPg_gap's DEPENDS is printed with `(hazy clause, report only)`; no suffix for any DEPENDS; G8 stays a RUN-OPEN condition, and **a DEPENDS does not block it** | here |
| Q7 | the reading words are renamed at the end with a fixed map | A1.9 |
| Q8 | the pooled T is not enough by itself; the L line and the PASS wording are added | A1.3 |
| Q9 | [lo, hi) for flight 2's per-bin report; the re-flight's 28.0001 edge kept in `--selftest-reflight` | A1.10 m10 |
| Q10 | confirmed: folds within half B only | here |
| Q11 | G6 also runs on spent assist17 | A1.8 |

Q6 in full: G8 holds when the spread table is committed, whatever it reads. A DEPENDS on any mechanism and proxy is
printed in the table and in `flags_flown`, and it never blocks, never suffixes the flight string and never changes a
verdict. KPg_gap's row is printed with ` (hazy clause, report only)` beside any DEPENDS.

Q10 in full: no half-A learner enters flight 2's training folds. Adding them would change the training population
from the re-flight's design and from the floor worlds, which are built on half B alone, and would mix a spent corpus
into a held-out fit.

### A1.7 The separation clause (m1)

**Added to s4.2.** Step 3, the separation clause, is unreachable after step 2. Step 2 returns unless Best-LR's CI is
wholly below 0, and step 3 needs that CI to cover 0. Step 3 is kept only so that flight 1's `retention_steps` is called
unchanged. The code is not changed. Flight 1, the re-flight and this draft all carry the clause. Nothing is unguarded,
because the paired E3 - Best-LR CI above 0 is the working separation test.

**CHANGED (review m1): one prior.** s5.6's "separation clause holds .97" is replaced by **1, given the corpus clause**.
The original .97 is kept in the priors file. No other prior moves. The flight strings' probabilities are unchanged:
`FLIGHT 2: RETENTION UNINFORMATIVE: ...` keeps its .03, all of which now belongs to the corpus clause, because
`BAND DOES NOT SEPARATE` cannot be printed.

### A1.8 G6 on spent assist17 as well (Q11)

**CHANGED (review Q11): G6.** E3's null rule (s4.3b) is rehearsed on spent assist17 as well as on spent half A and
bridge06, on **the 10 plain nulls at least**, with its predictions committed first in
`out/ledger/prior-flight2-e3null-rehearsal-*.json`. On assist17 the rule is judged on the clauses the 10 plain nulls can
carry (N-centring and N-calibration, with the t-CI for k = 10, and the plain family's systematic part). If the slopes
and itemfreq worlds exist there, all 20 are used. If the cost cannot be scheduled, cutting the assist17 part is a cost
call for the main session, recorded in a decision line. It is not a scope call for David. G7 (Best-LR on assist17) is
required as written.

### A1.9 The reading words renamed at the end (Q7)

**CHANGED (review Q7): the words in the flight 2 strings of s6.** The scorer computes every string with flight 1's
functions and words. At the end it renames `FLIGHT 1 ` to `FLIGHT 2 ` and `FLIGHT 1:` to `FLIGHT 2:` (as s6 says), and
then applies this map, fixed now:

| flight 1's word | flight 2's word |
|---|---|
| `MISSES SHORT-GAP FORGETTING` | `MISSES FORGETTING OVER RETURNS` |
| `NO SHORT-GAP CONTRAST DETECTED` | `NO RETURN-GAP CONTRAST DETECTED` |
| `OVER-PREDICTS FORGETTING` | unchanged |

- The map is applied to the whole flight string, the retention string and M2's suffix. It is applied after every
  clause has been decided.
- s5.1's predictions keep flight 1's words, because they are written about the clauses, not the printed strings.
- `--selftest-flight1` checks the strings before the rename. A second self-test, `--selftest-rename`, checks the map on
  each string form.

### A1.10 Minors

- **m1.** A1.7.
- **m2. CHANGED (review m2): a count.** s4.8 and Q1 say 13 blocking items. `flight.yaml`'s computed block reads **12**
  ("Flight 2 (retention over weeks): BLOCKED BY 4. 0 ready, 5 cleared-flagged, 4 blocking; 12 blocking items"). 
  made `flight2-relearning` report-only with no mechanism link, so Q1's "ledger inconsistency" is already resolved.
- **m3.** The times: the dated note at the end of s11. The header's " in an earlier commit" is correct.
- **m4. CHANGED (review m4): G1's brief.** G1 described a blind brief with no ledger, no decision ids and no traces. The
  review was given, by design:
  - the draft; the re-flight review (format); decisions -; `flight.yaml` (`retention-weeks`, its
    computed block and its blocker list);
  - the five audits the draft cites; `out/reflight-halfb-structure-algebra0607.json`; the `harness` block of
    `out/reflight-RESULT.json`;
  - PLAYBOOK §4, §5d and §5e; `flight1_bridge06.py` (`planted_world`, `job_floor_world`, `job_floor_est`,
    `retention_on`, `retention_steps`, `floor`); flight 1's README C1; QUEUE's efficiency plan (item 4);
    `BRIEF-TEMPLATE.md`; `reviews/REVIEWER-BRIEF.md`; and the git order of an earlier commit and.
  - DO NOT READ: any half-B outcome field or file beyond the structure JSON; any untouched KDD file; ASSISTments 2012;
    `out/sealed/`; anything under the programme's private research folder.

  G1 now reads: an independent registration review by an agent with no part in the drafting, given the brief above.
  **G1 is met:** `reviews/2026-11-07-flight2-registration-review.md`, `Verdict: APPROVED WITH CONDITIONS`,
  `Conditions: 5`.
- **m5. Added to s4.3b.** E3's null worlds keep the real help column. `planted_world` and `truth` replace y only. E3
  reads `df.help`, which is built from the real Correct First Attempt, Incorrects and Hints. So in the null worlds, help
  is unrelated to the planted y, and **E3's null rule cannot see an offset that comes from how E3 uses help**. Q4
  suspects that such an offset is what moves all rows. This limit sits beside s4.3b's SD-ratio note. It changes no
  clause.
- **m6. Added to s4.3a.** The floor's Best-LR fits use C = 1, while the real Best-LR picks C from {.1, 1, 10} on inner
  learners. The result prints the C chosen on each of the five real folds. If any fold chose a value other than 1, the
  floor string in the result and the .md is followed by
  ` (REAL BEST-LR C != 1 ON FOLDS <list>; THE FLOOR USED C 1)`. This is report only, and it does not reopen the floor.
- **m7. Added to s4.3a and s6.** U is judged, but its floor is report-only (flight 1's C3, accepted). The in-flight U
  floor's N-centring result is printed beside the U reading. If any U floor clause fails, the retention string and the
  flight string get ` (U FLOOR: <clauses> FAIL, report only)`. It never changes the verdict.
- **m8. CHANGED (review m8): s4.3a's wording.** "the run cache is a strict subset of the structure-only cache" now
  reads **"the run cache differs from the structure-only cache"**. A row dropped at H3 can change the opportunity
  count and the gap of the rows that remain, so the arrays are not just a subset. The rule is unchanged: after any H3
  drop the 23 worlds (and the three L worlds, report-only) are rebuilt on the run cache and refitted in flight, sealed,
  before READ-OPEN. With no drop, the run's non-outcome arrays must equal the structure-only cache's byte for byte.
- **m9. Added to s3.** The pre-RUN-OPEN floor reads only the six guarded non-outcome fields (`Anon Student Id`,
  `Problem Name`, `Problem View`, `Step Name`, `First Transaction Time`, `KC(Default)`), under guard, which
  `flight2_floor.py` asserts. Fitting 26 Best-LR worlds (23, plus the three of the L line) on that structure reads no
  outcome. It is more than a count, so the decision line that records this amendment states it as within.
- **m10. Confirmed (Q9).** [lo, hi) for every bin of flight 2's per-bin report (s4.4). `--selftest-reflight` keeps the
  re-flight's 28.0001 upper edge on its short bins, so it still reproduces the re-flight's record. The judged statistic
  has no bin edge.
- **m11. CHANGED (review m11): a label.** s5.1's prediction `FLIGHT 2 RETENTION: PASS` is labelled **"what the bundle
  claims"**. The priors (s5.6, PASS .13) are the author's probabilities. Nothing in the prediction or the priors moves.

### A1.11 The strings, with this amendment's additions

The flight string is s6's, renamed with A1.9's map. Its suffixes come in this order:
1. ` (E3 BIAS-CORRECTED <U|ALL ROWS>: <reading>, T <v> [<lo>, <hi>])` (A1.2), U before ALL ROWS;
2. ` (U FLOOR: <clauses> FAIL, report only)` (m7);
3. ` (NEXT ANSWERS: <FAIL: clauses>)`, with its own U-STRICT and MAX_ITER 5000 suffixes;
4. ` (FALSE MASTERY OUT OF TOLERANCE OR TOO FEW)`;
5. ` (STATE-ESTIMATOR SPREAD: DEPENDS, dT <v> (<set>))`.

Suffixes 1 and 2 also go on the retention string. Beside the strings, never in them: the PASS wording and m50 (A1.3),
the floor string's C note (m6), and the field `flight1_replication` (A1.4). The prior on the floor string, the flight
strings and their sum are unchanged.

### A1.12 Code to write (none written in this amendment)

Every new file goes into `flight2.PINNED` with the re-flight's 20 files, and is code-checked (G2) at the final pins.
Nothing in `reflight.PINNED` is edited. Where a function cannot be called (it refuses half B, or hard-codes flight 1's
paths), its body is copied and marked "copied from <file>:<function>".

**Before any of this:** `working copy/retblock/check.py` (the relearning logic, s9) is committed as
`flight2_relearning.py`, unchanged except for its paths, and code-checked with the rest. It is never copied from
scratch unseen.

#### `flight2_loader.py`
- **Does:** half B of `algebra0607` into flight 1's row cache, behind flight 2's gate; `--rehearse` on spent half A,
  writing to scratch only; the structure-only cache (s3).
- **Reuses:**
  - `reflight_loader`: `half`, `CORPORA`, `COMMON`, `OUTCOME`, `MIN_ROWS`, `data_path`; `load`'s pass 1, half rule and
    `awk`-before-`cut` pass 2, **copied** (marked), because `load` and `gate` refuse half B and look for half A's open
    line;
  - `reflight_split` (version 1, its SALT);
  - `flight1_bridge06.build_rows` / `rows` and `sets` (U, U-strict), `KC(Default)` split on `~~`;
  - `reflight_halfa_structure.guard` and `flight1_bridge06.guard` (six fields) for the structure-only cache.
- **Its gate:** defers to `flight2.run_open`. It refuses half B unless run-open holds and the registration passed is
  the one run-open found, with the line "Half B may be opened" followed by ": yes". It refuses half A in the real run.
- **Self-tests:**
  - G4: `--rehearse --keep A` equals the re-flight's half-A cache (md5 in its `load.json`); a poison of half B leaves
    it byte-identical; the negative control changes it;
  - `--keep B` is refused outside the real run, and half A is refused in the real run;
  - the structure-only cache on half B reproduces `out/reflight-halfb-structure-algebra0607.json`'s counts (957,236
    rows, 675 learners; the [lo, hi) bin counts) and asserts the guard;
  - on spent half A, the structure-only cache's non-outcome arrays equal the re-flight run cache's byte for byte (H3
    dropped 0 there). This is Q2's integrity check, rehearsed;
  - a mutation that adds an outcome column to the structure read is refused by the guard.

#### `flight2_floor.py`
- **Does:** the 23 Best-LR worlds and the three L worlds on the structure-only cache; the v3 clauses on the judged
  statistic; the L line's report (A1.3); `out/flight2-floor.json` with the floor string.
- **Reuses:** `reflight_floor_v3_rehearsal.truth`, `job` (its fit, parameterised by copying where its paths are
  hard-coded), `summ`, `pooled`, `tcrit`, `EDGE`, `CAL`, `MAX_EXCL`; `reflight_floor_v3_longbins.contexts`, `judge`,
  `FAM_EDGE`; `flight1_bridge06.planted_world`, `FLOOR_WORLDS`, `stat`, `summarise`, `ctx_for`, `kt`.
- **New code:** `long_world(df, seed, threshold=28)` (the L construction) and `ctx_28plus(df)` (the joined long-bin
  context).
- **Self-tests:**
  - pointed at spent half A's cache and its stored worlds, it reproduces the rehearsal's all-returns floor record
    (+.0007 [-.0006, +.0020], SD/SE 1.03, 1 of 20) to 1e-12;
  - `long_world(df, 301, threshold=0)` equals planted_world's `phi0.3` y, p_true and p_noforget bit for bit;
  - `ctx_28plus` has as many gap rows as the 28-56 and 56+ contexts together;
  - the guard refuses an outcome column;
  - the floor string with and without the L worlds is the same (report-only);
  - each clause mutated to fail gives `Retention floor: FAIL at <commit>: <that clause>`.

#### `flight2.py`
- **Does:** gates (G1-G13), jobs, seal, manifest, lockdown, discard, H0, rehearse, plan; the E3 null jobs (20 x 5);
  the saved per-row m, v, h and x of E3 `cur` for the spread; the in-flight floor re-run after an H3 drop.
- **Reuses:** `reflight.py`'s `sha`, `code_hashes`, `closure`, `paths`, `job_list`, `outputs`, `expected`, `_git`,
  `committed`, `added_blob_equal`, `find_one`, `last_line`, `review_verdict`, `record_ok`, `pins`, `manifest_ok`,
  `records_ok`, `_lock`, `_unlock`, `_attempt`, `job_e3`, `job_lr_beside`, `job_flight1`, `pool`, `write_manifest`,
  `lockdown`, `discard`, `h0`; called where they take paths and the gate name as arguments, copied (marked) where they
  hard-code the re-flight's.
- **New in run-open:** G6 (three corpora), G7, G8, G9 (the floor string committed), G10 (A1.1), the conditions line
  with condition 1's decision id, and the open line for half B.
- **Self-tests:**
  - `--gate-selftest`: each text-level part mutated on temporary copies refuses (verdict line, conditions count, the
    open line, the pins, the floor string, a condition-1 id missing from the decision log, a condition-1 id with
    `decided_by` a bare `agent`, a `Review conditions met:` commit that does not descend from an earlier commit);
  - H0 at the new loader path (`out/flight2-h0.json`, `H0: PASS`);
  - `closure()` lists no unpinned module in a dry E3 job on spent half A (the re-flight's 18:35 lesson);
  - G5's full-path rehearsal on spent half A.

#### `score_flight2.py`
- **Does:** the reading of s4 and s6, with this amendment's suffixes, the rename map, the PASS wording, the replication
  record, the spread, the dose read and the relearning offsets.
- **Reuses:** `flight1_bridge06.retention_on`, `retention_steps`, `stat`, `summarise`, `ctx_for`, `sets`,
  `next_answer_verdict`; `score_reflight.integrity` (pattern), `harness_check`, `floor_reading` (pattern), `rename`,
  `GERVET_KDD`, `H2_MIN`, `H3_MAX_SHARE`, `GRAMMAR` (extended), `selftest_flight1`; `score_preflight2.strata_masks`;
  `reflight_floor_v3_longbins.contexts`; `reflight_floor_v3_rehearsal.pooled`; `estimator_spread`'s P_k formula,
  `K_GRID` and its k = 1 check; `flight2_relearning` (above).
- **New code:** `compose_flight2` (retention-led; `score_reflight.compose_flight` is next-answers-led, so it is not
  reused), `bias_corrected_suffix` (A1.2), `u_floor_suffix` (m7), `rename2` (A1.9), `replication_record` (A1.4),
  `pass_wording` (A1.3), `real_c_note` (m6).
- **Self-tests:**
  - `--selftest-flight1`: flight 1's stored strings, before the rename;
  - `--selftest-reflight`: the re-flight's recorded `floor` and `retention` blocks on spent half A, on the registered
    1-28 day context, with the 28.0001 edge;
  - `--selftest-rename`: the map on every string form;
  - the M2 suffix on constructed inputs: a corrected CI with a different word gives the suffix, with the same word
    none, both sets in order U then ALL ROWS, and on a PASS as well as a FAIL;
  - the m7 suffix on a failing and a passing U floor;
  - `replication_record` on a pass and on N1 and F2 failing;
  - the spread: k = 1 reproduces E3's P to 1e-9 on spent half A, and -.0045 / -.0048 / -.0053 on the 1-28 day
    pairing;
  - the relearning offsets reproduce the half-A table (2nd answer after a 7-28 d return -.010 [-.015, -.005]);
  - the dose read gives FLAT on half A's stored fits;
  - step 3 of `retention_steps` is never reached on 10,000 random CI pairs after step 2 (m1);
  - the GRAMMAR accepts every string of s6 and A1.11 and refuses a mutated one.

#### The proxy spread runner (`traces/untested_spread_flight2.py`)
- **Does:** the spread of each of the four untested mechanisms' nulls (effort-state, familiarity-recognition,
  coupling, cognitive-load) on flight 2's four proxies (IL1_d1, P9_testing, LF_rt, KPg_gap), at the bundle's simulator
  setting (`HARNESS_IAFM_EXACT=1`, `STATE_HL_SHORT=0.001`), spent seeds 0-1, N 1,500, with base runs of the same seeds
  at the same setting. It writes `traces/untested_spread/flight2/<mechanism>.json` and a table (G8).
- **Reuses:** `traces/untested_spread.py`'s `NULLS`, `SEEDS` and its DEPENDS rule (|mean paired delta| > 2 SE, SE from
  `targets.yaml`'s `mc_se`); its `main` reads the next-answers flight's proxies, so the proxy list is taken from
  `retention-weeks` instead, by copying (marked) or by an added argument with the default unchanged.
- **Self-tests:**
  - on the existing flight-1 null and base runs it reproduces `traces/untested_spread/<mechanism>.json` row for row
    (coupling's LF_rt [sealed], z [sealed]);
  - KPg_gap's row carries ` (hazy clause, report only)` beside a DEPENDS;
  - a missing or NaN value counts as DEPENDS, as in revision 4's rule.

**Rehearsal priors owed** (as s9): `out/ledger/prior-flight2-e3null-rehearsal-*.json` (G6, three corpora) and
`out/ledger/prior-flight2-blr-assist17-*.json` (G7), each committed before its run.

### A1.13 What this amendment leaves open

- Condition 1 (M1, G10): David's scope decision (a working note not in this repository FOR DAVID item 1).
- The code of A1.12, its code check (G2), H0 (G3), the loader rehearsal (G4), the full-path rehearsal (G5), the
  rehearsals G6 and G7, the spreads (G8) and the floor of record with the L line (G9). Each is a RUN-OPEN condition.
- If any condition changes a file in `flight2.PINNED`, G2 and G5 run again at the final pins (the review's closing
  rule).

## Amendment 2

Written 7 Nov 2026 (~19:30-20:30 UTC; the prior file's own `written_at_utc` of 20:05Z is wrong, as in m3, and its
commit time, at 19:30:14 UTC, stands) after David's scope decision (three tiers; misconceptions and motivation
out of scope; memory flown disclosed; `flight1-retention-stat` no longer blocks), the code decision, and the
answerability check on spent half A (`out/audit/flight2-answerability-2026-11-07.md`, priors before any
computation). It was written before RUN-OPEN, before any flight-2 job ran on half B, and before any outcome field of
half B was read by anyone. Its author's prior was committed first: `out/ledger/prior-flight2-amendment2-1107.json`,
 in an earlier commit, before this text and before any code change.

**What the author read.** This draft (s1-s11, Amendment 1); decisions; the answerability audit
and its JSON (all of it, including half A's S-H1 reading); `flight.yaml` `retention-weeks` (`held_fixed`,
`fly_flagged`, `proxies`, the computed headline); `out/flight2-code-selftests.json`; the code of `flight2.py`,
`flight2_loader.py`, `score_flight2.py`, `traces/untested_spread_flight2.py`, `traces/untested_spread.py` and
`flight2_answerability.py`; `world.py`'s forgetting, spacing and summer code (to name three nulls, A2.2); the item
`attention-slips` (`out/ledger/items.ndjson`); `BRIEF-TEMPLATE.md`. **What the author did not read:** any outcome
field of half B, any untouched KDD file, ASSISTments 2012, `out/sealed/`, anything under the programme's private research folder.

**The text above stays as written.** Where this amendment differs from it, the amendment governs. Each threshold,
prediction, prior or string above that this amendment changes is marked **CHANGED (<reason>)** below; nothing else
above is changed. Every new number is report-only unless it says otherwise. Half A is spent: every half-A value
printed here is a development reading of the same course, disclosed, never evidence for half B.

### A2.1 The three tiers

David, 7 Nov: "a main scope, a secondary scope that we hope the data answers if it can but doesn't stop us if
it doesn't pass and a tertiary scope of things we hope we can see but don't know if they will and are more exploratory
than confirmatory."

| tier | what it is | what is in it (flight 2) | what it can do to the verdict |
|---|---|---|---|
| **PRIMARY** | confirmatory; decides the verdict | retention: the judged pooled T over returns of 1 day or more (s4.2), read through memory, the state estimator and observation, with its floor strings (s4.3), harness (s4.1) and validity (C7), and the disclosures that ride on it (A1.2 bias-corrected, A1.3 L line and PASS wording, m6, m7) | it is the verdict (s6, A1.11) |
| **SECONDARY** | pre-registered predictions, pass or fail reported, never blocking | next answers N1-N3 and false mastery F1/F2 (s4.7, A1.4); **S-H1**, help after an engaged error by attainment half (A2.3); the state-estimator spread (s4.8) | none: a suffix and a result field only |
| **TERTIARY** | exploratory, labelled so, no binding prediction | per-bin T (s4.4); dose shape past 28 days (s4.5); relearning (s4.6); **T-S4, T-G, T-E, T-P, T-A** (A2.4) | none: one labelled suffix and a result block |

- **CHANGED: s4.8's state-estimator spread is named secondary.** Its computation, its .0025 tolerance and its
  DEPENDS suffix are unchanged.
- **CHANGED: s4.5's "Prediction: FLAT", s4.6's "Prediction" and s5.3's per-bin "Prediction" are no longer
  binding.** Tertiary carries no binding prediction. Their text stays as written and is read as the author's stated
  expectation; their disconfirming results are printed as before and decide nothing. Their priors in s5.6 (per bin
  .60 / .15 / .80; dose .65 / .20 / .15; relearning .50 / .30) stay in the priors file and are scored as the author's
  calibration, not as tests of the model. Nothing in s4.4-s4.6 was ever in a verdict string, so no string moves.
- **The gaming half of secondary scope is tertiary.** placed "help-seeking and gaming ... if a check on
  spent half A shows half B can answer them" in the secondary tier. found help-seeking answerable through one
  statistic (S-H1) and gaming not answerable as a secondary (a rule-coded construct with no reference coding on this
  tutor; 0.26% of rows flagged; it needs fields the run cache did not hold). Gaming is read as T-G (A2.4). Error-
  triggered help (S4) failed the null-centring test and is read as T-S4. Effort and persistence, tertiary candidates in
  are T-E and T-P.
- **Out of flight 2's scope, not flown as flagged gaps: misconceptions and motivation.** Half B records no
  answer content and carries no surveys, so no prediction of either can be read on it. Misconceptions keep refining on
  spent data with answer choices and wait for a flight dataset with answer content; motivation goes to the next flight
  (ASSISTments 2012 with survey-linked data) and meanwhile refines against published targets. A construct no
  available data can answer is called **unknown**, never dropped as unsupported. `flight.yaml`'s `held_fixed` records
  this: misconceptions, discussion-persuasion, parental-help and belonging-identity out of scope, and
  value-achievement and age-development held fixed within a term.
- **G10 (A1.1).** After, `flight.yaml`'s computed block reads "Flight 2 (retention over weeks): CAN FLY. 0
  ready, 6 cleared-flagged, 0 blocking; 0 blocking items". A1.1's three parts are answered by (decided_by
  `human:david`): (1) memory is flown with its four mechanisms named in `fly_flagged` (A2.2), help is flown through
  S-H1 and the tertiary reads, misconceptions and motivation are cut from the cone; (2) the rig-3b clause: flight 2's
  rehearsals on spent half A, bridge06 and assist17 serve as its pre-flight; (3) `flight1-retention-stat` no longer
  blocks. The registration's `Review conditions met:` line will name for condition 1. This amendment does not
  write that line.

### A2.2 The nine flags flown, and how each spread is reported

**CHANGED: s4.8's table.** widened `flight.yaml` `retention-weeks.fly_flagged` from five entries to
nine. Each is flown disclosed, with the spread below. A1.6 Q6's rules hold for every row: a DEPENDS (|z| > 2, or a
value missing or NaN) is printed in the table and in `flags_flown`, never blocks, never suffixes the flight string and
never changes a verdict; KPg_gap's row carries ` (hazy clause, report only)` beside a DEPENDS; P9_testing has no
`mc_se` and is reported DEPENDS with that reason.

| flag (`fly_flagged`) | reason (`flight.yaml`) | spread reported |
|---|---|---|
| `untested-effort-state` | one-sided target only | simulator null `no_state` (revision 4) on IL1_d1, P9_testing, LF_rt, KPg_gap |
| `untested-familiarity-recognition` | its null passes its target by guessing | null `no_familiarity` (revision 4), same proxies |
| `untested-coupling` | no firm target | null `no_coupling` (revision 4), same proxies |
| `untested-cognitive-load` | form miss, F1 not in `world.py` | null `GAMMA_L=0, GAMMA_R=0` (revision 4), same proxies |
| `state-estimator-overconfidence` | simulator intervals under-cover | real-data spread on half B: T at k = 1, 1.5, 2 and dT (s4.8, secondary); a row of the table pointing there |
| `untested-memory-forgetting` | flight 2 is its out-of-sample test | **the primary endpoint itself**; beside it, a simulator null **`FLOOR_FRAC=1.0` (NEW)**, same proxies |
| `untested-spacing` | flight 2's primary endpoint reads it | the primary endpoint; beside it, a simulator null **`SP_G2=0.0` (NEW)**, same proxies |
| `untested-lesson-attachment` | in memory's cone, no isolated test | simulator null `ENC_FLOOR=1` (revision 4's, partial), same proxies |
| `untested-summer-break` | in memory's cone; one school year, few summer returns | simulator null **`SUMMER_DAYS=0` (NEW)**, same proxies; disclosed: half B has no gap of 365 days or more (longest 260 d), so the real data barely reach this mechanism |

- **The three new nulls are this author's choices, not registered nulls** (`mechanisms.yaml` records none for these
  mechanisms). Each sets one module constant of `world.py`: `FLOOR_FRAC=1.0` puts the forgetting floor at the
  component's peak, so nothing decays below it (knowledge and familiarity); `SP_G2=0.0` makes a retrieval leave the
  half-life unchanged (v7h's success and encoded-failure multipliers both become 1); `SUMMER_DAYS=0` removes the
  calendar break between school years (the v8f 12-week state step at `SUMMER_AT` stays, being motivation's). The code
  check (G2) should judge whether each switches its mechanism off and nothing else.
- **CHANGED: G8.** G8 now needs `traces/untested_spread/flight2/<mechanism>.json` for **eight** simulator
  nulls (the four of and the four of memory's cone) and `SUMMARY.md`, whose table has nine rows (the ninth is the
  estimator's, pointing to s4.8), committed. The runs are 16 null runs and 2 base runs at the bundle's simulator
  setting, spent seeds 0-1, N 1,500 (was 8 and 2). As before, whatever they read, a DEPENDS does not block G8.
- **Priors.** No new prior is written for the memory nulls' spreads: they are disclosures. s5.6's ".90 at least one
  untested flag reads DEPENDS on a flight-2 proxy" concerned four and is unchanged.

### A2.3 Secondary endpoint S-H1: help after an engaged error, by attainment (text)

- **Statistic.** On half B's run cache (no new field):
  - An engaged error is a row with CFA 0 and Hints 0. It is paired with the next opportunity on the same KC combination
    within 24 h. The outcome is Hints ≥ 1 on that row.
  - Attainment is each learner's U accuracy over their first 25% of rows in time order. The learners are split at the
    median, with ties going to the bottom half. The shares are read on the remaining 75% of rows, for learners with at
    least one paired error.
  - D = mean share in the top half - mean share in the bottom half. Its 95% CI comes from a learner bootstrap (2,000
    draws, seed 0).
  - Code: `flight2_answerability.h1_parts` and `h1_stat`, copied unchanged (marked) into the pinned file
    `flight2_secondary.py` (`sh1`), before G2.
- **Prediction (the model).** D < [sealed] The base harness reads H1_bottom_1101b [sealed] above H1_top_1101b [sealed].
  - Before RUN-OPEN, H1_1101b is recomputed at the bundle's simulator setting and committed. If that recomputation's
    sign differs, the recomputed sign is the prediction.
  - **NEW (how the recomputation reaches the scorer):** it is committed as `out/flight2-sh1-model-sign.json` with a
    field `sign` of -1 or +1. The scorer reads that file only; if it is missing, not committed, or carries any other
    value, S-H1 reads `S-H1: NOT READ (prediction)`. A secondary never blocks the flight, and its prediction can never
    arrive after the data.
  - The levels are report-only, against the bands [.05, .20] and [.18, .40] (sign-only).
- **Disconfirming result.** The CI lies wholly above 0, which is the source's ordering (Wood & Wood 1999, top .27 above
  bottom .11).
- **Reading.**
  - `S-H1: PASS` if the CI lies wholly below 0.
  - `S-H1: FAIL` if it lies wholly above 0.
  - `S-H1: NOT SEPARATED` if it spans 0.
  - Each is followed by `, D <v> [<lo>, <hi>]` (three decimals, rounded once from the unrounded values). If the
    recorded sign is +1, PASS and FAIL swap sides.
- **Gates in flight.**
  - Positivity: at least 200 learners in each half and at least 10,000 paired errors in each half. Otherwise the result
    is `S-H1: NOT READ (positivity)`.
  - The deranged-attainment control (20 derangements across learners, seeds 1000-1019, as the audit) must have
    |mean| < .01. Otherwise it is `S-H1: NOT READ (control)`.
  - The floor of record is the audit's half-A floor: ±.04 found 20 of 20, null +.0007.
- **Tier.** Secondary. It is reported and never blocks the flight's verdict.
- **Disclosure.**
  - Spent half A reads D -.047 [-.060, -.034] (bottom .106, top .059), so half B is a replication. (With this
    amendment's 2,000 draws the half-A CI reads [-.061, -.034]; the audit's 1,000 gave [-.060, -.034].)
  - Attainment is a stand-in for a pre-test.
  - The model's harness age (9.5-10.5) is not the corpus's age (about 14-15).
- **No author prior** on S-H1's half-B reading was recorded before this text, so none is stated; it is a replication
  of a known half-A PASS.

### A2.4 Tertiary readouts (exploratory, no binding prediction, labelled so)

Every readout below is exploratory. Its reading words describe the interval; none is a test, none has a floor of
record on half B, and none enters a verdict. Each is computed after the retention clauses are decided. Code:
`flight2_secondary.py` (the audit's code, copied and marked, with the NEW parts named).

- **T-S4.** The matched OR of any hint after an engaged error against after a correct first attempt (next
  opportunity on the same combination within 24 h), Mantel-Haenszel over learner × decile of E3's P on the next row,
  with the Robins-Breslow-Greenland CI. Reading: `T-S4: SINK LINE CROSSED, OR <v> [<lo>, <hi>]` if the lower bound is
  above C1's sink line 1.2, else `T-S4: SINK LINE NOT CROSSED, ...`; `T-S4: NOT READ (E3)` without a valid E3. It is
  not a test of the form, whose null under any log-feasible match is 1.06-1.17 (the audit).
- **T-G.** The rule-proxy shares (fast bottom-out, rapid guess-and-check) and C1 S1's problem-level r with the
  within-learner derangement control (20, seeds 4100-4119). Descriptive, because the proxy has no reference coding on
  this tutor. Reading: `T-G: DESCRIPTIVE, flagged <share>, S1 r <v> (control <v>)`.
- **T-E.** The rapid-wrong share, the slow-tail share, and their within-learner correlation across
  learner-days of 20 rows or more. **NEW:** a learner-bootstrap CI for r (200 draws, seed 3). Reading:
  `T-E: RISE TOGETHER | TRADE OFF | NOT SEPARATED, r <v> [<lo>, <hi>]` by the CI's side of 0.
- **T-P.** The abandoned-view share, and its slope on wrong first attempts: the audit's logistic slope (steps
  held), and, **NEW**, the slope within problem (a linear-probability slope with problem and step count demeaned by
  problem), with a learner-bootstrap CI (200, seed 3). The reading word is the within-problem CI's:
  `T-P: RISES WITH ERRORS | FALLS WITH ERRORS | NOT SEPARATED, slope <v> [<lo>, <hi>]`.
- **T-A, attention slips (NEW; item `attention-slips`, David 7 Nov; asked that it be weighed here "if cheap").**
  It is cheap and answerable from what the loader already saves (cfa, incorrects, hints, combination, learner, time;
  no side-file field), so it is carried, not listed as a future question.
  - **Mastered:** a (learner, KC combination) on which the learner has made 3 consecutive correct first attempts with
    no hint; latched from the next row on.
  - **Exposure:** an error row on a mastered combination (CFA 0, not hint-first) followed by a hint on that row
    (Hints ≥ 1: **H**), against one with no hint (practice alone: **P**).
  - **Outcome:** a wrong first attempt on the next opportunity of the same combination (the next row not hint-first).
  - **Statistic:** the raw slip rates after H and after P, and the Mantel-Haenszel OR of a slip (H against P) over
    learner × decile of E3's P on the next row, with the Robins-Breslow-Greenland CI.
  - **Positivity (NEW, report only):** at least 200 learners and 10,000 rows in each arm, else
    `T-A: NOT READ (positivity)`; without a valid E3, `T-A: NOT READ (E3)`.
  - **Reading:** `T-A: FEWER SLIPS AFTER A HINT | MORE SLIPS AFTER A HINT | NOT SEPARATED, OR <v> [<lo>, <hi>]`,
    by the CI's side of [sealed] The attention-slips account expects fewer; the model's slip term (SL1_err, constant noise)
    makes no signed prediction, so **this is not a test of either**.
  - **The limit, stated:** a hint after an error on a mastered step is chosen by the learner, so H rows select for
    not knowing; matching on E3's P removes only what E3 sees. Neither direction is a finding about attention. The
    item's second signature (hints that name a feature against hints that give the answer) needs hint content, which
    half B does not record: it stays a future question.
- **What T-G, T-E and T-P need.** The side file `rows-extra.npz` (A2.6). If it is not built, they read
  `NOT READ (fields)`; T-S4 and T-A still run.
- **Spent half A, through this code (known now, disclosed; development readings only).** These were computed by the
  scorer's self-test (`--selftest-secondary`), with the re-flight's out-of-fold E3 P on half A:

  | readout | half A (spent) |
  |---|---|
  | S-H1 | `S-H1: PASS, D -0.047 [-0.061, -0.034]` |
  | T-S4 | `T-S4: SINK LINE NOT CROSSED, OR 0.901 [0.874, 0.930]` (the audit's stand-in predictor gave .942) |
  | T-G | `T-G: DESCRIPTIVE, flagged 0.0026, S1 r -0.295 (control -0.049)` |
  | T-E | `T-E: TRADE OFF, r -0.103 [-0.135, -0.078]` |
  | T-P | `T-P: RISES WITH ERRORS, slope +0.020 [+0.018, +0.022]` (logistic, steps held: +.52) |
  | T-A | `T-A: MORE SLIPS AFTER A HINT, OR 1.363 [1.314, 1.414]`; raw .455 after H (24,295 rows, 591 learners) against .279 after P (68,997 rows, 615 learners) |

  T-A's half-A direction is the opposite of the attention-slips account's, and the selection named above is enough to
  produce it.
- **Already tertiary, from above:** s4.4 (per-bin T), s4.5 (dose), s4.6 (relearning), as A2.1 says.

### A2.5 How the tiers are reported

- **The result** (`out/flight2-RESULT.json`) carries `secondary` (`S-H1` with its record and string, and the basis of
  its prediction) and `tertiary` (one record and string per readout, and the label `TERTIARY: exploratory, no binding
  prediction`). The .md prints every string. The next-answers, false-mastery and spread results stay where
  s4.7, A1.4 and s4.8 put them.
- **A secondary or tertiary result never changes a verdict**, never reopens a gate and never blocks the flight.
  CHANGED (Amendment 9, A9.1): a scorer failure inside the secondary or tertiary code reads `NOT READ (error: <type>)`
  where it sits, and the verdict stands; a failure in the primary path is still a scorer error (`FLIGHT 2 NOT READ:
  SCORER ERROR`). Their code is still pinned and code-checked with the rest. CHANGED (Amendment 10, A10.2, G2 m1):
  next answers and false mastery are SECONDARY (A2.1) but are computed with the harness in `core()`, before the
  retention string; a failure there stays a scorer error, as in every earlier flight. `region`, `replication_record`
  and `pass_wording` are guarded.

### A2.6 The loader's side file `rows-extra.npz`

- **What:** Step Duration, Error Step Duration, Corrects, the problem id and the problem view number, one value per
  row of `rows-main.npz`, in its order (`dur`, `edur`, `corrects`, `problem`, `view`).
- **When:** written by `flight2_loader.load` in the real run (after RUN-OPEN, behind the loader's gate) and in
  rehearse mode on spent half A; never in spent mode, so H0 on bridge06 is untouched.
- **How:** a separate pass after `rows-main.npz` and `rows-no10.npz` are saved. It re-reads the file through the same
  half rule (pass 1's `kept-ids.txt`; `awk` before `cut`; in a poison rehearsal the same poison upstream of the drop),
  rebuilds the rows with `build()`'s filters in `build()`'s order, and requires row-for-row alignment with
  `rows-main.npz` (row count, user_id, ts, item_id). The cache files are never rewritten, so `rows-main.npz` and
  `rows-no10.npz` stay byte-identical and G4's md5 equality with the re-flight's half-A cache still holds.
- **If it fails** (misalignment or any error), no side file is written, `load.json` records `extra.built: false` with
  the reason, the load itself does not fail, and T-G, T-E and T-P read `NOT READ (fields)`.
- **Sealing:** when `load.json` records it built, `flight2.expected()` lists `cache/rows-extra.npz`, so the manifest
  hashes it with the cache; the scorer opens it only after READ-OPEN.
- **G4, CHANGED: three checks added** to `out/flight2-g4-rehearsal.json`: the side file is built and aligned
  on spent half A; the poison of half B leaves it byte-identical; and it equals the answerability audit's independent
  read of the same fields on half A (`extra-A.npz`: dur, edur, corrects and view element for element, the problem ids
  a relabelling). The original three checks are unchanged.

### A2.7 The strings, with this amendment's suffixes

**CHANGED: s6 and A1.11's suffix list.** Two suffixes are added after A1.11's five, in this order:

6. ` (SECONDARY S-H1: <PASS|FAIL|NOT SEPARATED>, D <v> [<lo>, <hi>])` or
   ` (SECONDARY S-H1: NOT READ (<positivity|control|prediction>))`;
7. ` (TERTIARY, EXPLORATORY: T-S4 <READ|NOT READ>, T-G <READ|NOT READ>, T-E <READ|NOT READ>, T-P <READ|NOT READ>,
   T-A <READ|NOT READ>)`, always in that order. The values are in the result, never in this suffix.

- Both are present on every flight string that carries suffixes: `RETENTION PASSED`, `RETENTION FAILED: ...`,
  `RETENTION UNINFORMATIVE: ...` and `RETENTION NOT READ: FLOOR | FLOOR (E3)`. `FLIGHT 2: NOT A VALID E3 RUN` stays
  bare, as s6 has it, and the `NOT READ: INTEGRITY | HARNESS | SCORER ERROR` and `NOT RUN: FLOOR` strings stop before
  either is computed.
- They go on the flight string only, not on the retention string.
- **The grammar is tight, as fixed the inherited one:** each group is literal alternatives with fixed number
  formats, no `.+`; both groups are mandatory where they apply; the tertiary keys are fixed in order. The scorer's
  self-test refuses twelve mutations (a missing group, either; the two swapped; four decimals; PASS with no D; an
  unknown NOT READ reason; keys reordered; a value inside the tertiary suffix; trailing text; a missing key; the spread
  after the secondary; the suffixes on a bare NOT A VALID E3 RUN).
- The standalone strings, each with its own grammar in the result's `strings` block:
  `S-H1: ...`, `T-S4: ...`, `T-G: ...`, `T-E: ...`, `T-P: ...`, `T-A: ...` (A2.3, A2.4).
- The rename map (A1.9) touches none of them. The verdict strings' probabilities in s5.6 are unchanged.

### A2.8 Code changed, and the new pins

- **New:** `flight2_secondary.py` (S-H1 and the five tertiary readouts; copied code marked), added to
  `flight2.PINNED`, which now holds **30 files** (the re-flight's 20 and ten new).
- **Changed:** `flight2_loader.py` (the side file; G4's three checks); `score_flight2.py` (the reading of A2.3-A2.5,
  the two suffixes, the grammar, `--selftest-secondary`, the units' grammar mutations); `flight2.py` (the pinned set;
  `expected()` lists the side file; the load record carries it; G8 needs eight files);
  `traces/untested_spread_flight2.py` (nine fly_flagged rows, three new nulls, 16 null runs). Nothing in
  `reflight.PINNED` is edited.
- **Re-run at the new pins:** G4, H0 and every self-test that runs on spent data or fixtures, recorded in
  `out/flight2-code-selftests.json` with each file's sha256. Not run (separate gates, as): G5, the half-B
  structure cache, G6-G8's runs.
- **The pins (sha256), 7 Nov ~20:25 UTC.** The re-flight's 20 files are unchanged against the code check of record.
  The ten new files:

  | file | sha256 |
  |---|---|
  | `flight2.py` | 8d121ddb16fac4c2abfdcaa981d4a8662f777204656058487bf4f1db4d51ae0b |
  | `flight2_loader.py` | 3dcc75340c3b21c28bbcea1a80cd9e8d400c044502bd1c5bf92e4b3274f8d72c |
  | `flight2_floor.py` (unchanged) | 37430b624a3a3f956664a5573cbab47778c56c68d64d73b950128872ebe55d0f |
  | `score_flight2.py` | 15812e9e9d5d312b1ccda108a5117fb1e88bca065f8bfa98d5d2693ed7021cc3 |
  | `flight2_relearning.py` (unchanged) | cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc |
  | `traces/untested_spread_flight2.py` | 734f1d5cb4445b511b8f7997743ba9e45d187333dbc268f9a355920636bcc52f |
  | `flight2_secondary.py` (new) | 796462c5075d6177b7a00c56a8b1e725650530f3ec16322265bbad11c729decd |
  | `reflight_floor_v3_rehearsal.py` (unchanged) | f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f |
  | `reflight_floor_v3_longbins.py` (unchanged) | 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d |
  | `reflight_halfa_structure.py` (unchanged) | d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841 |

- **Results at these pins** (`out/flight2-code-selftests.json`: `EVERY SELF-TEST PASS AT THE NEW PINS`): G4
  `G4 REHEARSAL: PASS` (six checks, the three of A2.6 included); H0 `H0: PASS` (IRT .7432, Best-LR .8033, bitwise);
  the loader's refusals and the half-A structure check PASS; the floor and relearning self-tests PASS; the gate
  self-test PASS; the closure self-test PASS (no unpinned module); the scorer's self-tests PASS (flight 1, re-flight,
  rename, units, spent, secondary, dry); the spread runner's self-test PASS. One G4 attempt and one H0 attempt failed on a
  full disk at about 19:43 (G4 could not write its record; H0 found an empty IRT prediction file); both were removed
  and re-run from nothing. Neither failure was in the code.
- **G2 must run at these pins** (A1.13's closing rule): every file in `flight2.PINNED` changed by this amendment is
  re-checked, and G5 runs after it.

### A2.9 What this amendment leaves open

- `out/flight2-sh1-model-sign.json`: H1_1101b recomputed at the bundle's simulator setting and committed before
  RUN-OPEN (A2.3). Without it S-H1 reads NOT READ (prediction). It is not a gate in `flight2.run_open`, because a
  secondary never blocks.
- G2 at the final pins; then G5; G6, G7; G8's 16 null runs and 2 base runs; G9; the registration's conditions line.
- The attention-slips item's hint-content signature (needs a corpus that records what each hint says).

## Amendment 3

Written 7 Nov 2026 (~21:00-21:40 UTC) after the independent code check's first stage
([`reviews/2026-11-07-flight2-code-check-DRAFT.md`](2026-11-07-flight2-code-check-DRAFT.md), G2: NOT CHECKED) and decision, which asked for one revision
fixing B1, M1-M4 and the cheap minors. It was written before RUN-OPEN and before any flight-2 job ran on half B; no
outcome field of half B has been read by anyone. Its author's prior, `out/ledger/prior-flight2-g2fixes-1107.json`
, is **late, and says so**: the code edits were already in the working tree, and some had been swept into
auto-commits, when it was written. It was committed before any test ran at the revised pins and before this text.

**The text above stays as written.** Where this amendment differs, it governs. Each changed passage is marked
**CHANGED (G2 <finding>)**.

### A3.1 The spacing null, and the summer null's side effects (M3, m7)

- **CHANGED (G2 M3): A2.2's spacing row.** The null is **`SP_G2=0.0, SP_FAIL=1.0`**, not `SP_G2=0.0`.
  - `world.space` (v7h) multiplies the half-life by `1 + SP_G2 sat (1 - R)` after a success. After a failure it
    multiplies by `SP_FAIL` (.85), or, under `M1F`, by the encoded-failure multiplier. `M1F` is 0 at the bundle's
    setting.
  - With `SP_G2=0.0` alone, a failure still shortened the half-life: a half-life that could only fall. With both set,
    a retrieval leaves the half-life unchanged.
  - A2.2's sentence "v7h's success and encoded-failure multipliers both become 1" is replaced by: **"v7h's success
    multiplier and its failure multiplier (SP_FAIL; the encoded-failure branch is M1F's and off) both become 1."**
  - A disclosure: the update still applies `min(HALF_MAX, ...)`, so a half-life above HALF_MAX would be capped. No
    retrieval lengthens it under the null, so this matters only if a half-life starts above the cap.
- **NEW (G2 m7): `SUMMER_DAYS=0`'s side effects, disclosed.**
  - patterns.py's `SU3_monthly_sd_ratio` divides by `SUMMER_DAYS / 30.4` and becomes inf (`divide by zero` is
    printed). It is not a flight-2 proxy, and the run completes.
  - With `SUMMER_USE` on (it is off at this setting), the summer-use window would collapse to the weekend after
    `SUMMER_AT`.
  - `calendar()` shifts every year-2 day by 84. That would re-key OCC_SD's per-day draws, but OCC_SD is 0 at this
    setting.
- `FLOOR_FRAC=1.0` and `SUMMER_DAYS=0` stand as A2.2 has them. The code check found that each switches off its
  mechanism.

### A3.2 The G8 runner (B1)

- **CHANGED (G2 B1): how the 16 null runs and 2 base runs are launched** (`traces/untested_spread_flight2.py --run`).
  - Each run sets `TAG=f2utn-<mechanism>` (the base runs `f2utn-wtb`), as revision 4's launcher did. patterns.py then
    writes `out/patterns-<VERSION>-f2utn-<m>-seed<s>.json`, never a tracked file. That pattern is gitignored.
  - The one tagged output is moved into the runner's directory as `<m>-s<s>.json` (base `wtb-s<s>.patterns.json`),
    after checking it is patterns.py's stats JSON. The run fails when the glob does not match exactly one file.
    stdout and stderr go to `<target>.log`.
  - The runner refuses to start while any tracked `out/patterns-*` file differs from HEAD, or while a stale tagged
    output exists. After the runs it fails if any tracked `out/patterns-*` file changed.
  - The five reused arms are copied into the runner (the self-test checks them against revision 4's arms file), so it
    reads no untracked file.
- **NEW: `--launch-selftest <scratch>`.** It runs one null (spacing) and one base run at N 400 on spent seed 0
  (patterns.py fails below N 400) through `run()`. It checks the target names, OVERRIDE and TAG; that each target is
  the stats JSON; that no tagged output is left in out/ and no tracked file changed; that `score()` reads the pair;
  and that `run()` refuses while a tracked file is changed.
- **G8 (CHANGED, G2 M4).** Each `<mechanism>.json` now carries its `arm` and the `code_sha256` of the runner and of
  `traces/untested_spread.py`. `flight2.g8_ok` requires that the file's mechanism, null, arm, setting, proxies, seeds,
  N and code hashes equal the runner's now (`untested_spread_flight2.record_ok`). A DEPENDS still never blocks.

### A3.3 The truth E3's null rule is judged against (M1)

- **NEW (G2 M1).**
  - `out/flight2-floor.json` records `world_sha256`: the sha256 of each of the 26 pre-RUN-OPEN world files.
  - With no H3 drop, the scorer's `integrity()` requires, before anything sealed is opened:
    - (real run) the structure cache read at the run has the floor record's `structure_cache_md5`, and every world
      file has its recorded sha256;
    - (real run and rehearsal) every world's `y` and `p_true` equal `flight2_floor.planted(...)` on this run cache's
      frame, bit for bit.
  - After an H3 drop, the worlds are the sealed `floorrun` files, which the manifest covers. `reading()` checks them
    against `planted()` once read-open holds.
  - Any mismatch gives `FLIGHT 2 NOT READ: INTEGRITY: <failure>`.
- The draw is seeded, so this check costs one planting per world, with no refit.

### A3.4 The S-H1 prediction's timing (M2)

- **CHANGED (G2 M2): A2.3's "NEW (how the recomputation reaches the scorer)".** In the real reading, the sign file
  `out/flight2-sh1-model-sign.json` is read only if all of these hold:
  1. its first adding commit is a **strict ancestor** of the commit that first added `out/flight2-integrity/load.json`
     (the first record written after RUN-OPEN);
  2. it equals its first-added blob;
  3. it is committed unchanged;
  4. it records its `command` and `code_sha256`, because the code that recomputes H1_1101b is not among the pinned
     files.

  Otherwise S-H1 reads `S-H1: NOT READ (prediction)`. The check is the scorer's (`flight2.sh1_sign_timing`), not a
  run-open gate, as A2.9 has it. `prediction_basis` records the commits it was checked against.

### A3.5 What the G5-G8 records prove (M4)

- **CHANGED (G2 M4): G5.** The full-path rehearsal passes only if, in addition:
  - the state-estimator spread reads `computed` (so `job_e3spread` reproduced the sealed E3 on the rehearsal run);
  - T-G, T-E and T-P are READ (not `NOT READ (fields)`);
  - the rehearsal's own `load.json` records the side file as built.
- **CHANGED (G2 M4): G6.**
  - The record is written by pinned code: `flight2.py --g6 <corpus>` runs the 100 E3 null fits (`job_e3` unchanged,
    the 20 worlds planted on that corpus's frame), then `score_flight2.py --g6-score <corpus>` applies
    `e3_null_rule` and writes `out/flight2-e3null-rehearsal-<corpus>.json` once, with `code_sha256`.
  - `g6_ok` also requires the record to be at the current `G6_FILES` (`score_flight2.py`, `flight2_floor.py`,
    `flight2.py`, `preflight2.py`).
  - On assist17 all 20 worlds are used (A1.8 allows it).
- **CHANGED (G2 M4): G7.** The record is written by `flight2_floor.py --rehearse-bank` (the 26 worlds planted on
  assist17's frame and fitted, then `score_worlds` and `floor_string`), with `code_sha256` and `world_sha256`.
  `g7_ok` also requires it to be at the current `FLOOR_FILES`.
- **CHANGED (G2 m5): the rehearsal priors.**
  - G6's prior is per corpus: `out/ledger/prior-flight2-e3null-rehearsal-<corpus>-*.json`.
  - For G6 and G7, a prior counts only if its adding commit is a strict ancestor of the commit that last changed the
    record and, when the record had an earlier version, a strict descendant of that version's commit. So a re-run
    needs a fresh prior.
- **Owed, named: a flight-1-format cache of spent assist17.** G6's and G7's assist17 parts read one, at
  `$FLIGHT2_ASSIST17_CACHE` (default `$FLIGHT2_SCRATCH/assist17/cache`). No such cache exists, and building one needs a
  loader from assist17 into flight 1's row format, which is new code, not yet written or checked. Until it exists:
  G7 cannot run, and G6's assist17 part can only be cut by a logged decision (A1.8).

### A3.6 Smaller corrections (m1-m4, m6, m8-m11)

- **m1.** The result's `tertiary.side_file` carries the load record's `extra.built` and `why`. `integrity()` checks
  `rows-extra.npz`'s md5 against the load record when it was built.
- **m2 (CHANGED: s4.4).** Each bin of the per-bin report carries the bin's floor clauses on all rows, report only
  (`reflight_floor_v3_longbins.judge` on the bin's context, Best-LR's 20 worlds and the phi worlds).
- **m3 (A1.10 m6).** The result's `strings` block and the .md carry `floor_of_record`: the floor's basis (the floor
  string) followed by its C note. It is not judged.
- **m4 (CHANGED: A2.4 T-A's outcome).** The outcome is read on the next opportunity of the same combination **only
  when that row is not hint-first**. When the next row is hint-first, the pair is dropped. The code does not skip
  ahead to a later row. A2.4's half-A numbers were computed this way.
- **m6.** Every `awk` id file is asserted non-empty before its pipeline (an empty first file makes `NR==FNR` read the
  data file as the id list).
- **m8.** When run-open holds but the registration passed is not the one it found, the loader says so in those words.
- **m9.** `job_floorrun` binds flight 1 to the run's cache first (`_frame()`), as `job_e3` does.
- **m10.** `integrity()` checks each E3 null record's `n_test_rows` against its fold, as for the `cur` records.
- **m11 (s5.1, stated).** `region()` judges U first. When U fails (MISSES) and all rows pass, it prints (b) for U. It
  prints (e) only when U passes and all rows fail. "Or the reverse" in s5.1 is read this way.

### A3.7 Pins and results

- **The pins (sha256), 7 Nov ~21:55 UTC.** `flight2.PINNED` still holds 30 files; no file was added. The re-flight's
  20 are unchanged against the code check of record. The ten new files:

  | file | sha256 |
  |---|---|
  | `flight2.py` | 25b1be9367dd1412aa51415dfaf94f4c8fc4a459c4754e933d6b1d65281647d5 |
  | `flight2_loader.py` | f4396c97773420d8c4f92459cf5913b5b053cf299f97597dc5d2564638ac8256 |
  | `flight2_floor.py` | 78bbf383a031cf210afb845d1b05a9e714a572775f7b82d56e58422c98cfeb18 |
  | `score_flight2.py` | 12b8c0994993ad83d4c3e142a0da4a454c214fb410096e625e0c5ded0e02335c |
  | `flight2_relearning.py` (unchanged) | cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc |
  | `traces/untested_spread_flight2.py` | ecf54d79e0439ba48b4c767b8fa63bb96ba4aad1549beb49b1d22a913e11af9e |
  | `flight2_secondary.py` | eb85bfc8bc8c02933c71efc98343cb37975424600b2fbab78dde0b24a2ce9e25 |
  | `reflight_floor_v3_rehearsal.py` (unchanged) | f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f |
  | `reflight_floor_v3_longbins.py` (unchanged) | 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d |
  | `reflight_halfa_structure.py` (unchanged) | d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841 |

- **Results at these pins** (`out/flight2-code-selftests.json`: `EVERY SELF-TEST PASS AT THE NEW PINS`), each first
  time:
  - the runner's launch self-test PASS (one spacing null and one base run at N 400, no tracked file changed) and its
    scoring self-test PASS;
  - the floor self-test PASS, with half A's stored worlds equal to `planted()` bit for bit and a flipped outcome
    caught;
  - G4 `G4 REHEARSAL: PASS` (six checks); H0 `H0: PASS` (IRT .7432, Best-LR .8033, bitwise);
  - the loader's refusals and the half-A structure check PASS; the relearning self-test PASS;
  - the gate and closure self-tests PASS (no unpinned module);
  - the scorer's self-tests PASS (flight 1, re-flight, rename, units with the six sign-timing cases, spent, secondary,
    dry).
- **Not run, as separate gates:** G5; G6 and G7 (G7, and G6's assist17 part, also wait on the assist17 cache, A3.5);
  G8's 18 runs; G9; the S-H1 sign file.

### A3.8 The assist17 cache (A3.5's owed item)

Written ~22:00-22:06 UTC, after its prior `out/ledger/prior-flight2-assist17-cache-1107.json` (committed
first and alone, before any line of the loader or any build).

- **NEW: `flight2_assist17.py`**, pinned (`flight2.PINNED` now 31 files) and added to `FLOOR_FILES` and `G6_FILES`,
  because it defines the frame G7 and G6's assist17 part read.
- **The build is flight 1's `build_rows`, copied and marked, with assist17's columns mapped.** It reads eight named
  columns of spent assist17 (`$ASSIST_LONG`, MD5 checked against the registered one) and keeps flight 1's filter order,
  de-duplication on (learner, item, time), 10-row flag, sort, Q, combo, opp and gap_days.
  - The mapping: item = problemId; KC = skill; time = startTime minus its minimum; cfa = correct; hints = hintCount;
    view = the learner's visit number to the problem; first_step = original == 1 (the main/scaffold stratum the v3
    port reads on assist17).
  - `inc = max(attemptCount - 1, 0)` is **approximate**: it counts one too few on a problem never answered correctly.
    It reaches only flight 1's U set and help column, which G6's E3 fits read and G7's floor (planted outcomes) does
    not.
- **Refusals,** in flight2_loader.py's pattern: a wrong source MD5; an output outside `$FLIGHT2_SCRATCH` or in the
  repository; an existing output (built once).
- **Built once,** at `$FLIGHT2_SCRATCH/assist17/cache`.
  - main: 936,572 rows, 1,708 learners, 3,162 items, 102 KCs, 411 KC combinations. These are the dry run's counts
    (1,708 learners, 3,162 items, 102 skill tags).
  - md5 main 54bd4c5e811675cb90532b83a911498c, no10 663c589bc72ad6d4b5523fc28caf92a2.
- **Structure checks** (`out/flight2-assist17-cache.json`, aggregates only): `ASSIST17 CACHE: PASS`. They check
  flight 1's arrays and dtypes, the md5s, Q and combo, the row order, opp and gap_days, and the 10-row floor; that
  flight 1's `rows()` and `sets()` read the cache; that a floor world plants on it; and that the all-returns context
  has 49,147 gap rows.
- **Not run: G7 and G6's assist17 part.** Each needs its prior first, and each is its own gate.

## Amendment 4

Written 7 Nov 2026 (~22:05-22:10 UTC) after the code check's stage 2 ([`reviews/2026-11-07-flight2-code-check-DRAFT.md`](2026-11-07-flight2-code-check-DRAFT.md),
NOT CHECKED: N1), in the same revision as the assist17 loader (A3.8). No new prior: these are code fixes
the check named, and they were tested before any record was written. No outcome of half B has been read by anyone.

### A4.1 The G6 targets cannot reach half B (N1)

- **CHANGED (G2 N1): A3.5's G6 runner and G7 writer.**
  - A `g6-<corpus>` target runs `e3null:` jobs only (planted outcomes). `--target g6-* --job <any other kind>` is
    refused, and the target's `jobs` folder is under its own scratch root, never inside the cache.
  - `flight2.g6_cache` resolves each corpus's cache at call time and refuses it when:
    - it lies under `$FLIGHT2_SCRATCH/algebra0607-B`;
    - its `load.json` names algebra0607 with any half but A;
    - for assist17, its `load.json` does not name assist17 (flight2_assist17.py writes `assist17 (spent)`);
    - for half A, its `load.json` does not name algebra0607 half A.
  - `paths("g6-*")` and `flight2_floor.rehearse_bank` both go through it.
- `--gate-selftest` carries N1's refusals: half B's folder, a half-B `load.json`, a cache with no assist17
  `load.json`, an accepted assist17 cache, every non-e3null job kind on every g6 target, and jobs under the g6 root.

### A4.2 Smaller corrections (n1-n4)

- **n1 (CHANGED: A3.4's anchor).** The sign file's first adding commit must be a strict ancestor of the adding commit
  of **the registration of record** (the file carrying the open line), which is exactly "before RUN-OPEN". It is no
  longer dated against `out/flight2-integrity/load.json`. The other three conditions of A3.4 stand.
- **n2.** In the G8 runner, a tagged output that is not patterns.py's stats JSON becomes that run's status. The
  runner still waits on the other runs and still runs the post-run tracked-file check.
- **n3.** `score_flight2.py --g6-score` refuses to write the G6 record unless every e3null job record ran at the
  current code (`code_sha256_start` and `code_sha256` equal to it).
- **n4.** `--gate-selftest` also carries:
  - `prior_first` by version: prior then record; a re-written record with no fresh prior; another corpus's prior; a
    fresh prior then a new version;
  - `at_code` on G6 and G7;
  - G8's `record_ok`: a changed arm, N, seeds or setting, and another mechanism's file.

  These run on scratch repositories and temporary files.
- **n5** (no code change). `bank_job`'s frame comes from a cache holding outcome arrays, without `guard_cache`. It
  takes `STRUCT_ARRAYS` only, plants the outcomes, and is guarded by A4.1's corpus check.

### A4.3 Pins and results

- **The pins (sha256), 7 Nov ~22:40 UTC.** `flight2.PINNED` holds 31 files: the re-flight's 20 (unchanged) and these
  eleven.

  | file | sha256 |
  |---|---|
  | `flight2.py` | bcc475364f68cfcabb0f33cfe9f2c290eb04b4351e203ae11ccb72bcbed581ba |
  | `flight2_loader.py` (unchanged since A3.7) | f4396c97773420d8c4f92459cf5913b5b053cf299f97597dc5d2564638ac8256 |
  | `flight2_floor.py` | eec7420ac755638bcbc459f74d5c79898adc69118a973d9d4f9856c00fbedb77 |
  | `score_flight2.py` | 2b2b8306d7bedc20341276d41ba9ea8526a1191ebd22b144d259f526a77061f9 |
  | `flight2_relearning.py` (unchanged) | cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc |
  | `traces/untested_spread_flight2.py` | cb14a9192db7d10344c7be188f7352a4ce53c20bbf787e701ec55b5320428bca |
  | `flight2_secondary.py` (unchanged since A3.7) | eb85bfc8bc8c02933c71efc98343cb37975424600b2fbab78dde0b24a2ce9e25 |
  | `flight2_assist17.py` (new, A3.8) | f87b5da897e27c871c551d112ed361c25220713646052bd39d16936e01fbdbcf |
  | `reflight_floor_v3_rehearsal.py` (unchanged) | f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f |
  | `reflight_floor_v3_longbins.py` (unchanged) | 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d |
  | `reflight_halfa_structure.py` (unchanged) | d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841 |

- **Results at these pins** (`out/flight2-code-selftests.json`: `EVERY SELF-TEST PASS AT THE NEW PINS`):
  - the assist17 loader's self-test PASS (refusals and a hand-checked fixture);
  - the gate self-test PASS, 50 of 50 (36 before, and N1's and n4's 14 cases);
  - the closure self-test PASS;
  - the runner's scoring and launch self-tests PASS;
  - the floor self-test PASS;
  - the scorer's self-tests PASS (all seven parts).
- **Valid from A3.7, not re-run:** G4 and H0 (`H0_FILES` unchanged), and the relearning self-test (its file is
  unchanged).
- **`out/flight2-assist17-cache.json`** (A3.8) was written by `flight2_assist17.py` at this same hash. The other
  hashes it records are those of the files before A4.

## Amendment 5

Written 7-8 Nov 2026 (~23:50-01:30 UTC) under David's decision ("we need to test as many things as we can with
each flight") and the coordinator's structure decisions under it. It was written after the rival sweep
(`reviews/2026-11-07-flight2-rival-sweep.md`) and before RUN-OPEN. No outcome of half B has been read by
anyone.

**Prior.** `out/ledger/prior-flight2-amendment5-1107.json` was committed alone, before any edit, any floor
world or any readout.

**The text above stays as written.** Where this amendment differs, it governs. The gate runs of 7 Nov (G5 begun, at
the 31 old pins) are void (a working note not in this repository RECOVERY), and every gate runs again at the new pins, each with a fresh prior.

### A5.1 What the rival checks can and cannot do (the sweep's two cautions)

- **Neither model sees anything that changes at a return except time.** Best-LR has item and KC one-hots and
  attempt counts, and no time, recency or curriculum feature. E3 adds a gap term. So any drop that comes with a
  return, whatever causes it, shows as Best-LR missing it, and E3's gap term takes it up.
- **Half B has a median of 1 learner per item.** Folds split learners, so most test items get no item weight, and
  the residual does not absorb whatever makes the problems met at a return harder.
- **Therefore the rival checks cannot change the verdict string. They change what it means.**
  - Each rival readout is computed on **Best-LR's residual**: what Best-LR misses at a return is "the drop", and
    each rival is a rival account of it.
  - A PASS says that E3's gap term **accounts for the drop at a return**. It is read as forgetting only when every
    rival's discriminating readout fell on the forgetting side (A5.5).

### A5.2 The loader: two non-outcome fields (decision 5)

- **CHANGED: the structure-only cache** (s3, A1.10 m9) also reads `Problem Hierarchy` and `Step Start Time`. These
  are two of the file's 19 columns, and neither is an outcome.
  - It writes `section` (Problem Hierarchy, coded) and `sst` (Step Start Time, in seconds from the First Transaction
    Time minimum, NaN where blank).
  - `structure.json` records that minimum as `t0`, with the eight fields read in the file's column order.
  - `flight2_floor.guard_cache` accepts exactly these eight.
- **The run cache is unchanged.** `build()` carries the fields only with `carry=True`, which only the structure path
  passes, so G4's and H0's md5 equalities cannot move.
- **The proof that no outcome byte passes.** The half-A structure rehearsal also builds the cache with **every outcome
  field of every row overwritten with POISON upstream of the cut**, in the shell pipeline, and requires it to come out
  byte-identical to the clean build. On spent half A it does (md5 …; 149 sections; t0 1993-08-27 14:19:06).
  The rehearsal also checks:
  - Step Start Time is never after First Transaction Time;
  - at least 99% of rows carry one.
- **In flight,** the scorer takes `section`, `sst` and `t0` from the structure cache when H3 dropped no row; its
  other arrays equal the run cache's, as integrity requires. After an H3 drop, R1, R4 and R7 read
  `NOT READ (fields)`, as do R2 (i)'s tertiary count and R4's holiday count.
- The KDD dates are shifted (t0 is in 1993), so R7's clock-time sentinel (A5.3) decides whether weekday and hour
  can be read at all.

### A5.3 The nine discriminating readouts (SECONDARY; decision 1)

**What each readout is.** Each rival has ONE discriminating readout, computed on Best-LR's residual (y - P), with two
sides:
- **F** is the statistic that is below 0 when the drop is forgetting (decay over the gap);
- **R** is the statistic that is below 0 when the drop is the rival's.

**How it is computed.**
- **Contrasts** use the judged statistic's own construction: stat_v3 with v2's strata (row kind x first try x
  opportunity bin), within learner, gap minus same, weighted by gap rows. It is copied as
  `flight2_rivals.cell_stat`, and its self-test equals `flight1_bridge06.stat(2, ...)` to 1e-12. A rival restricts the
  gap and same rows, or adds a key.
- **A dose readout's "contrast"** for a gap row is its residual minus the mean of the same rows in its cell. Slopes
  are within-group OLS (fixed effects by demeaning).
- **The CI** is a learner bootstrap (2,000 draws, seed 0, 95% percentile).

**Reading:**
- `FORGETTING SIDE` when F's CI lies wholly below 0;
- `RIVAL SIDE` when F's CI covers 0 and R's CI lies wholly below 0;
- `NOT SEPARATED` otherwise.

String: `<id>: <word>, F <v> [<lo>, <hi>], R <v> [<lo>, <hi>]` or `<id>: NOT READ (positivity|fields|floor)`. Three
decimals, rounded once.

**Prediction (the model's expectation, registered here).** `FORGETTING SIDE` for all nine. The model (world.py)
accounts for a drop at a return by time-based forgetting: decay to a floor, and spacing. It has no curriculum
sections, no stopping rule, no mastery scheduler, no day or weekday effect, no session-start cost and no interference
term. A `RIVAL SIDE` reading disconfirms that account for that rival. `NOT SEPARATED` and `NOT READ` decide nothing.

| id | rival | F (forgetting side) | R (rival side) |
|---|---|---|---|
| SETTLING IN | warm-up, session-start disengagement or rapid guessing | session-start gap rows against session-start rows on pairs last practised 1 h to 1 d ago | those under-1-d start rows against same-session rows (< 1 h) later in a session |
| R1 | curriculum position (new section, or a sub-skill under a coarse KC label) | T on same-section returns (the pair's previous answer in the same Problem Hierarchy section) | T on new-section returns |
| R2 | stopping selection | gap and same rows whose pair's previous answer was correct | gap and same rows whose previous answer was wrong |
| R3 | tutor scheduling (crossed with R1 in the tertiary 2 x 2) | rows on pairs mastered before the row (T-A's latch) | rows on unmastered pairs |
| R4 | day effects | day-matched T (the learner's calendar day added to the key) | T as judged |
| R5 | same-row inflation | D(1+ d) - D(6-24 h), per learner, both against all same-session rows | D(6-24 h) |
| R6 | KC mix within a stratum | pair-matched T (the KC combination added to the key) | T as judged |
| R7 | weekday, time of day, term | the dose (slope on log(1 + gap days)) within learner x weekday of the return | the dose within learner |
| R8 | interference during the gap (a rival to E3's time-based form) | the time slope, holding log(1 + intervening rows) | the intervening-rows slope, holding time |

- **A session** breaks at a gap of 1 h or more. **A session-start row** is among a session's first **15** rows. K was
  set from half A's STRUCTURE counts, before any outcome was read: K = 5 gave 5,799 rows on the R side, below
  positivity; 10 gave 9,106; 15 gives 11,145.
- **Mastery** is T-A's latch (`flight2_secondary.mastered`): 3 consecutive correct first attempts with no hint, on
  that pair, earlier.
- **Intervening rows** are the learner's rows on any combination between the pair's previous answer and this one.
- **Positivity** (decision 4; T-A's rule): each side needs at least 200 learners and 10,000 gap rows. A regression
  needs 10,000 rows and 200 learners. Otherwise the readout is `NOT READ (positivity)`.
  - Before RUN-OPEN, the structure-countable ones (SETTLING IN, R1, R4-R8) are counted on half B's structure cache by
    `flight2_rivals.py --positivity B`. That cache is built after G2, as before.
  - R2 and R3 need outcomes and are counted in flight under the same rule.
- **R7's clock-time sentinel** was registered before it was computed. Timestamps are read as local clock time only
  if at least 85% of rows fall Monday to Friday and at least 60% between 07:00 and 16:00; otherwise R7 reads
  `NOT READ (fields)`. On spent half A it passes: .995 and .843.

### A5.4 The floor of every discriminating readout (decision 3)

- **The worlds.** On spent half A only (`flight2_rivals.py --floors`, 3 cores, nice 19).
  - Each **rival world plants no forgetting**: flight 1's plain truth (alpha - delta + 0.3 log(1 + opp)) plus the
    rival's effect, fitted out of fold by Best-LR (`flight2_floor.fit_world`).
  - The effect is sized (up to three fits, scaled linearly, +10%) so that Best-LR's plain T (the judged statistic,
    all rows) reaches **half A's own real Best-LR T**.
- **The effects:**
  - SETTLING IN: -a on session-start rows;
  - R1: -a on a pair's first 3 rows in a new section;
  - R2: -a on gap rows after a wrong answer on the pair;
  - R3: -a on gap rows of unmastered pairs;
  - R4: -a on every row of a learner-day holding a gap row, plus learner-day noise SD .3;
  - R5: -a on every row with a gap of 1 h or more (a step, no dose);
  - R6: -a z(c), with z the standardised share of the combination's rows that are gap rows;
  - R7: -a on Mondays;
  - R8: -a log(1 + intervening rows) on every row with a previous answer on its pair.
- **The pass rule.** A readout passes its floor when all three hold:
  - in its rival world it reads `RIVAL SIDE`;
  - in phi .3 (flight 1's planted forgetting world on half A) it reads `FORGETTING SIDE`;
  - on the 20 Best-LR null worlds, the pooled means of F and of R (t-CI) both lie inside ±.005.
- **The record.** It is written to `out/flight2-rival-floors.json` with the code's sha256 and committed before
  RUN-OPEN. In flight, a readout whose floor failed, was not run, or whose record is missing, uncommitted or not at
  `flight2_rivals.py`'s current hash reads **`NOT READ (floor)`, never a finding**.

### A5.5 The suffix and the PASS wording (decision 2)

- **CHANGED (A1.11, A2.7): a retention PASS carries one mandatory suffix group, right after `RETENTION PASSED`.**
  - It reads ` (RIVALS NOT EXCLUDED: <ids>)`, listing in A5.3's order every rival whose discriminating readout did
    not read `FORGETTING SIDE`, including any `NOT READ`. It reads ` (RIVALS NOT EXCLUDED: none)` when there is none.
  - It sits on the retention string too: `FLIGHT 2 RETENTION: PASS (RIVALS NOT EXCLUDED: ...)`.
  - It is absent on every other reading. The grammar refuses it there, refuses a PASS without it, and refuses an
    unknown id, an empty list, and the suffix in any other place.
- **CHANGED (A1.3 (b)): the PASS wording.**
  - It reads `E3's gap term accounts for the drop at a return (rivals not excluded: <ids>); retention over returns of
    1 day or more, pooled (about 85% of gap rows under 28 days)`.
  - Only when no rival is left does it read `E3's gap term accounts for the drop at a return, read as forgetting:
    every rival's discriminating readout fell on the forgetting side; ...`. The word "forgetting" appears nowhere
    else in the PASS wording.
- **On a FAIL, UNINFORMATIVE or NOT READ reading,** the words stay A1.9's. The rival readouts are reported in the
  result on every reading, but they never touch the string.
- The verdict itself is unchanged by any rival readout, as A5.1 says.

### A5.6 Tertiary readouts (exploratory, no prediction)

- E3's residual through the same nine readouts.
- SETTLING IN: the gap dose (slope on log(1 + gap), within learner), and the rapid-answer exclusion (T without wrong
  first attempts under 5 s, from the side file; dT).
- R1: the section change with no gap (same rows in a new section against same rows in the same section).
- R2 (i): the count and share of gap rows whose Step Start Time is 1 h or more before them (the open step), and T
  without them.
- R3 x R1: T in the 2 x 2 of mastered x same-section.
- R4: the weekdays with no row from any learner (holidays, from structure).
- R5: the readout for returns of 1-6 h.
- R7: the clock-time sentinel's shares.
- SETTLING IN's relearning comparison stays as s4.6's relearning readout (tertiary). No new code.

### A5.7 Disclosed: not answerable, and already handled

- **Not answerable on half B's fields (disclosed, never "unsupported"):**
  - R9, teacher or class assignment: no class, teacher or school field. A class inferred from shared calendars would
    have no reference sample.
  - R10, out-of-tutor instruction during the gap: not logged.
  - R11, the tutor's own skill state: not logged, and the residue of R3.
- **Already handled:**
  - R12, gaming, abandonment and disengagement after breaks: U, SETTLING IN's rapid-answer exclusion, R4 and R2.
  - R13, strata and residual artefacts: floor v3's 20 nulls in three families, the bias-corrected T, the
    within-learner D_u.
  - R14, learner composition across gap lengths: T is within learner. The dose readouts above are within learner.

### A5.8 The code check's residual minors (decision 6)

- **r1.** `flight2.g6_cache("assist17")` also requires the cache's `rows-main.npz` md5 to equal the committed build's
  (`out/flight2-assist17-cache.json`,…).
- **r2.** The G6 assist17 record's rule text says that `inc` is approximate there, and how it reaches E3.

### A5.9 Pins, results and positivity

- **The pins (sha256), 8 Nov ~01:15 UTC.** `flight2.PINNED` holds 32 files: the re-flight's 20 (unchanged) and
  these twelve.

  | file | sha256 |
  |---|---|
  | `flight2.py` | 351a3aef01d067074e0ae5ef970c1417af75975496adfa7c96d07fed417a9004 |
  | `flight2_loader.py` | 146492759180a0c8ff22bebf03f6526f5cf5f2602b6d4b7204612d9384e67ce7 |
  | `flight2_floor.py` | e860cfa20f092be74b622c0fe857e9f643ba6c626c8da5778e5dee7c8746c9bf |
  | `score_flight2.py` | d69aa2ba34e2655d08f37572839f3927886ad18e94b078444e63627c9fb1b98e |
  | `flight2_rivals.py` (new) | 098017acec75320a252e773b290bfef1999a87d0a244d43d4f77889526e5e284 |
  | `flight2_relearning.py` (unchanged) | cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc |
  | `traces/untested_spread_flight2.py` (unchanged) | cb14a9192db7d10344c7be188f7352a4ce53c20bbf787e701ec55b5320428bca |
  | `flight2_secondary.py` (unchanged) | eb85bfc8bc8c02933c71efc98343cb37975424600b2fbab78dde0b24a2ce9e25 |
  | `flight2_assist17.py` (unchanged) | f87b5da897e27c871c551d112ed361c25220713646052bd39d16936e01fbdbcf |
  | `reflight_floor_v3_rehearsal.py` (unchanged) | f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f |
  | `reflight_floor_v3_longbins.py` (unchanged) | 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d |
  | `reflight_halfa_structure.py` (unchanged) | d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841 |

- **The floors (`out/flight2-rival-floors.json`): `RIVAL FLOORS: 2 OF 9 PASS`.**
  - The size: half A's real Best-LR T is -.075 [-.081, -.069] (597 learners, 89,259 gap rows).
  - Passed: **SETTLING IN** and **R5**. In flight, the other seven read `NOT READ (floor)` (A5.4), and so stand in
    the PASS suffix as not excluded.

  | id | a | rival-world T | rival world reads | phi .3 reads | nulls centred | floor | why it failed |
  |---|---:|---:|---|---|---|---|---|
  | SETTLING IN | 1.06 | -.085 | RIVAL SIDE | FORGETTING SIDE | yes | **PASS** | |
  | R1 | 3.00 (cap) | -.073 | FORGETTING SIDE (F -.013 [-.021, -.006]) | FORGETTING SIDE | yes | fail | not sized; a pair's 2nd and 3rd rows in a new section are same-section returns by the readout's definition, so part of the planted effect lands on F |
  | R2 | 1.46 | -.083 | NOT SEPARATED (F +.012 [+.003, +.020]) | FORGETTING SIDE | no (F up to +.0053, R down to -.0062) | fail | stratifying both sides by the previous outcome biases Best-LR's residual in the nulls |
  | R3 | 1.14 | -.076 | RIVAL SIDE | FORGETTING SIDE | no (R down to -.0068) | fail | the same: mastery is read off outcomes |
  | R4 | 3.00 (cap) | -.073 | FORGETTING SIDE (F -.018) | FORGETTING SIDE | yes | fail | not sized; a return-day effect hardly moves plain T (most same rows share the day), and day-matching leaves part of it |
  | R5 | 0.59 | -.085 | RIVAL SIDE | FORGETTING SIDE | yes | **PASS** | |
  | R6 | 3.00 (cap) | -.006 | RIVAL SIDE | FORGETTING SIDE | yes | fail | not sized: a combination effect cannot produce the deficit, because Best-LR's KC terms absorb it |
  | R7 | 3.00 (cap) | -.003 | NOT SEPARATED | FORGETTING SIDE | yes | fail | not sized: a weekday effect cannot produce a plain-T deficit (same rows share the weekday). The sweep says R7 bites on the dose readouts, which this size rule does not measure |
  | R8 | 0.44 | -.080 | FORGETTING SIDE (F -.008 [-.012, -.004]) | FORGETTING SIDE | yes | fail | the time slope stays below 0 when interference is planted: time and intervening rows are too collinear for the readout |

  These are floor results on spent data, registered as they came out. No readout was changed after its floor. A
  version 2 for any failed readout would be a new decision, with its reason, a fresh prior and a new floor (in the
  pattern of floor rule v3).
- **Positivity on spent half A's structure (`out/flight2-rival-positivity-A.json`; K = 15).** Learners and gap rows
  per side, F then R:
  - SETTLING IN 440 / 36,376 and 444 / 11,145;
  - R1 597 / 51,763 and 559 / 37,496;
  - R4 595 / 77,107 and 597 / 89,259;
  - R5 438 / 13,820 and 442 / 13,852;
  - R6 597 / 77,660 and 597 / 89,259;
  - R7 and R8 597 / 89,259 on both sides.

  All pass. R2 and R3 are counted in flight. Half B's counts come from its structure cache, which is built after G2
  at these pins (`--positivity B`).
- **Self-tests at these pins** (`out/flight2-code-selftests.json`), each PASS:
  - the rivals self-test (`cell_stat` equal to flight 1's `stat(2)` to 1e-12, the reading words, the grammar, the
    suffix, every plant);
  - the loader's refusals, and the structure rehearsal with the poison proof;
  - G4 `G4 REHEARSAL: PASS` (six checks) and H0 `H0: PASS` (bitwise; the run cache is unchanged by `carry`);
  - the floor and relearning self-tests;
  - the assist17 loader's self-test;
  - the closure self-test (no unpinned module) and the gate self-test (51 checks, the r1 case included);
  - the runner's scoring and launch self-tests;
  - the scorer's self-tests (all seven parts, with A5.5's suffix and wording mutations).
- **Open before RUN-OPEN:** G2's focused check of these pins; half B's structure cache and `--positivity B`; then
  G5-G9 at the new pins, each with a fresh prior (the gate pipeline under RECOVERY is void); and the S-H1 sign file.

## Amendment 6: the rival readouts, version 2

Written 8 Nov 2026 (~02:00-03:00 UTC) under decision. It is a floor-rule-v3-style revision on spent data
only, made before any outcome of half B exists.

**Prior.** `out/ledger/prior-flight2-rivals-v2-1107.json` was committed alone, before any v2 edit or floor.

**The text above stays as written.** Where this amendment differs from Amendment 5, it governs.

### A6.1 The record before v2 existed: v1's floors failed, and why

Version 1's floors (A5.4, `out/flight2-rival-floors-v1.json`, committed in an earlier commit) read
`RIVAL FLOORS: 2 OF 9 PASS`. SETTLING IN and R5 passed. The other seven failed, for these reasons (A5.9's table):
- **R1:** at a = 3 the rival world reached plain T -.0731, short of -.075. It also read FORGETTING SIDE, because the
  readout classified by the previous answer's section, so a pair's 2nd and 3rd rows in a new section counted as
  same-section returns.
- **R2 and R3:** stratifying both sides by an outcome (the previous answer, or mastery read off answers) biased
  Best-LR's residual on the 20 null worlds outside ±.005.
- **R4, R6 and R7:** the rival world could not bring plain T to the deficit even at a = 3. Cap T was -.0729 for R4,
  -.0061 for R6 and -.0032 for R7.
- **R8:** time and intervening rows were too collinear. In the interference world the time slope stayed below 0.

### A6.2 Version 2

- **R1 v2 (CHANGED from A5.3).** A gap row is a **new-section return** when it falls within the pair's first 3 rows
  in a section that the pair reached from another section. That is the same set the rival world penalises. F is T on
  the other gap rows; R is T on those. A new floor under A5.4's rule.
- **The sizing search (disclosed, set in the prior before any v2 run).** For the contrast rivals (SETTLING IN, R1,
  R5), the search for the rival world's size may go up to **a = 6 logits**, in up to 4 fits. v1's cap of 3 was a
  computing limit, not part of the rule.
  - The searches start at v1's last sizes: SETTLING IN 1.06, R1 3.0, R5 0.59. This is calibration only; the rule is
    reaching the deficit.
  - v1's seeds are kept.
- **EXCLUDED BY SIZE (NEW; R4, R6, R7).** A rival is EXCLUDED BY SIZE when, at the cap (a = **3** logits, the size
  route's registered cap), its world brings Best-LR's plain T to **no more than 1/3 of the reference deficit in
  magnitude**: |T| <= .025.
  - The reference is half A's real Best-LR T, -.075, fixed now, since half B's deficit is unknown.
  - It must hold twice: on spent half A (`--floors`), and on half B's STRUCTURE-ONLY cache with planted outcomes, no
    real outcome (`flight2_rivals.py --size B`, after G2, before RUN-OPEN, written once to
    `out/flight2-rival-size-B.json`).
  - Otherwise the readout reads `NOT READ (size)`. String:
    `R6: EXCLUDED BY SIZE, cap T half A <v>, half B <v>`, or `R6: NOT READ (size|fields)`.
  - The registered prediction for these three is EXCLUDED BY SIZE.
  - R4 and R7 need the structure's fields (day, and the clock sentinel); without them they read `NOT READ (fields)`.
- **Moved to TERTIARY:** R4's day-matched contrast, and R7's dose within weekday.
- **Moved to TERTIARY with their reasons, and disclosed as rivals this flight cannot test (beside R9-R11):**
  - R2 and R3: outcome-based strata bias the nulls;
  - R8: time and intervening rows are collinear.

  Their readouts on Best-LR's residual stay in the result, labelled exploratory.
- **The suffix (CHANGED from A5.5).** ` (RIVALS NOT EXCLUDED: <ids>|none; UNTESTED: R2, R3, R8, R9, R10, R11)`.
  - The first list holds, in this order, every one of SETTLING IN, R1, R4, R5, R6, R7 that is not excluded, NOT READ
    ones included. A contrast rival is excluded by FORGETTING SIDE, a size rival by EXCLUDED BY SIZE.
  - The UNTESTED part is fixed text, always present.
  - The grammar refuses a tertiary rival in the first list, a suffix without the UNTESTED part, and every A5.5
    mutation.
- **The PASS wording (CHANGED from A5.5).** "Forgetting" is allowed only if SETTLING IN, R5 and R1 v2 all read
  FORGETTING SIDE **and** R4, R6 and R7 are EXCLUDED BY SIZE on both halves. The wording then reads:
  `E3's gap term accounts for the drop at a return, read as forgetting: SETTLING IN, R1 and R5 fell on the forgetting
  side and R4, R6 and R7 were excluded by size; untested by this flight: R2, R3, R8, R9, R10, R11; ...`. Otherwise it
  names the rivals not excluded. Either way it names the untested ones.

### A6.3 Pins, floors and results

- **The pins (sha256), 8 Nov ~02:40 UTC.** `flight2.PINNED` still holds 32 files. Two files changed against A5.9:

  | file | sha256 |
  |---|---|
  | `flight2_rivals.py` | de4f118c061b0556a5a8727aa873c2bd7cb7c8e37040d3cdde4a0b36a0577876 |
  | `score_flight2.py` | d6f8ee7ea80f40c489f905949ac744d92fb65e6b82ecf6a51129cadc154b2004 |

  The other thirty are A5.9's.
- **The v2 floors (`out/flight2-rival-floors.json`): `RIVAL FLOORS V2: 2 OF 3 CONTRAST FLOORS PASS; 2 OF 3 SIZE
  RIVALS WITHIN THE LIMIT ON HALF A`.**

  | id | route | a | rival-world plain T | rival world reads | phi .3 reads | nulls (F; R) | result on half A |
  |---|---|---:|---:|---|---|---|---|
  | SETTLING IN | contrast | 1.06 | -.085 | RIVAL SIDE (F +.001 [-.016, +.019], R -.171 [-.186, -.157]) | FORGETTING SIDE (F -.085 [-.102, -.068]) | [-.004, +.004]; [-.004, +.002] | **floor PASS** |
  | R1 v2 | contrast | 3.39 | -.0755 (sized) | NOT SEPARATED (F +.054 [+.045, +.062], R -.192 [-.202, -.183]) | FORGETTING SIDE (F -.101) | [-.002, +.002]; [-.001, +.002] | floor **fail** |
  | R5 | contrast | 0.59 | -.085 | RIVAL SIDE (F -.002 [-.018, +.014], R -.082 [-.097, -.066]) | FORGETTING SIDE (F -.077) | [-.004, +.002]; [-.001, +.004] | **floor PASS** |
  | R4 | size | 3 | -.0729 | | | | not within .025: **NOT READ (size)** whatever half B gives |
  | R6 | size | 3 | -.0061 | | | | within .025; half B owed |
  | R7 | size | 3 | -.0032 | | | | within .025; half B owed |

- **Why R1 v2 failed, recorded now, before any change.** In the R1 world the penalised new-section rows are also
  among the same rows (rows under 1 h on those pairs). So the same-row mean falls, F (other gap rows minus same rows)
  rises above 0, and the readout cannot read RIVAL SIDE. The obvious v3 would drop new-section rows from the same rows
  on both sides. That is not made here: defined v2.
- **Disclosed.** At a = 3 the three size worlds' Best-LR fits did not converge within 1,000 iterations on every fold
  (`converged: false`). The size route has no convergence clause.
- **What this means in flight.**
  - SETTLING IN and R5 can be read.
  - R1 v2 reads `NOT READ (floor)`, and R4 reads `NOT READ (size)`.
  - R6 and R7 can be excluded by size if half B's structure gives the same.
  - So the PASS suffix will name at least R1 and R4, and **a PASS cannot be worded as forgetting in this flight**.
- **Positivity, half A's structure (v2; `out/flight2-rival-positivity-A.json`), learners / gap rows, F then R:**
  - SETTLING IN 440 / 36,376 and 444 / 11,145;
  - R1 v2 595 / 41,285 and 565 / 47,974. More than half of the returns are new-section returns.
  - R5 438 / 13,820 and 442 / 13,852.

  All pass.
- **Self-tests at these pins** (`out/flight2-code-selftests.json`: `EVERY SELF-TEST PASS AT THE NEW PINS`):
  - the rivals self-test (v2 checks included), the closure self-test and the gate self-test (51) were run at these
    pins and PASS;
  - the scorer's self-tests (all seven parts, with suffix and wording mutations) PASS;
  - the files that did not change (loader, floor, relearning, assist17, runner; G4 and H0) carry their Amendment 5
    results.
- **Open before RUN-OPEN:**
  - G2's focused check;
  - half B's structure cache, then `--positivity B` and `--size B` (R6, R7; R4 too, for the record);
  - G5-G9 at these pins, each with a fresh prior;
  - the S-H1 sign file.

### A6.4 R1 v3, the size route's convergence clause, and what R4 means

Written 8 Nov 2026 (~03:00 UTC) under decision. Its prior, `out/ledger/prior-flight2-rivals-v3-1107.json`
, was committed alone before any edit or fit.

- **R4 reads NOT READ (size), and so a flight-2 PASS cannot say "forgetting".** R4's world at the cap brings
  Best-LR's plain T to -.0729 on half A, far beyond the .025 limit, so R4 can never be EXCLUDED BY SIZE. A6.2's
  forgetting rule needs R4, R6 and R7 excluded. A flight-2 PASS will therefore always list R4 as not excluded and be
  worded "E3's gap term accounts for the drop at a return". This holds whatever R1 v3, R6, R7 or half B give.
- **R1 v3 (CHANGED from A6.2; once only).** The new-section rows are dropped from the same rows on both sides:
  - F is T on the other gap rows against same rows that are not new-section rows;
  - R is T on the new-section gap rows against the same same rows.

  This answers v2's failure (A6.3). If v3 fails its floor, R1 stays `NOT READ (floor)`. There is no v4.
- **The size route's convergence clause (NEW).**
  - The size worlds' Best-LR fits run with max_iter 5,000 (`flight2_rivals.fit_world_iter`, a copy of
    `flight2_floor.fit_world` with the limit as an argument) and must converge on every fold, on half A and on half B.
  - Otherwise the readout reads **`NOT READ (convergence)`**, never EXCLUDED BY SIZE. Convergence is judged before
    the size.
  - The record carries each fold's iterations.
- **Records.** The half-A floor and size results are recorded again in `out/flight2-rival-floors.json`. v2's record
  is kept as `out/flight2-rival-floors-v2.json`, v1's as `-v1.json`.

**Results.** `out/flight2-rival-floors.json`: `RIVAL FLOORS V3: 2 OF 3 CONTRAST FLOORS PASS; 2 OF 3 SIZE
RIVALS WITHIN THE LIMIT AND CONVERGED ON HALF A`.

| id | route | a | plain T | rival world reads | phi .3 reads | nulls (F; R) | result |
|---|---|---:|---:|---|---|---|---|
| SETTLING IN | contrast | 1.06 | -.085 | RIVAL SIDE | FORGETTING SIDE | centred | **floor PASS** (as v2) |
| R1 v3 | contrast | 3.39 | -.0755 (sized) | FORGETTING SIDE (F -.0135 [-.0216, -.0055], R -.274 [-.286, -.262]) | FORGETTING SIDE (F -.099) | [-.002, +.002]; [-.001, +.002] | floor **fail** |
| R5 | contrast | 0.59 | -.085 | RIVAL SIDE | FORGETTING SIDE | centred | **floor PASS** (as v2) |
| R4 | size | 3 | -.0725 | | | converged (iterations per fold 2,212 / 1,991 / 1,780 / 1,977 / 1,979) | not within .025: **NOT READ (size)** |
| R6 | size | 3 | -.0061 | | | converged (2,056-2,192) | within .025 and converged; half B owed |
| R7 | size | 3 | -.0033 | | | converged (2,183-2,571) | within .025 and converged; half B owed |

- **R1 is `NOT READ (floor)` in flight, and there is no v4**. Dropping the new-section rows from the same rows
  took F from +.054 (v2) to -.0135 (v3). So the readout now puts part of a curriculum-position drop on the forgetting
  side, and it cannot tell curriculum position from forgetting on this corpus.
- **With max_iter 5,000 every size fit converged.** At max_iter 1,000 they had not. R4's T barely moved (-.0729 to
  -.0725), and R6's and R7's stayed inside the limit.
- **In flight, therefore:**
  - SETTLING IN and R5 can be read;
  - R1 reads `NOT READ (floor)`;
  - R4 reads `NOT READ (size)`;
  - R6 and R7 can be EXCLUDED BY SIZE if half B's structure gives the same.
  - A PASS names at least R1 and R4 as not excluded, and is never worded as forgetting.
- **Pins after (32 files).** `flight2_rivals.py` is
  03477f099003b5ee311dd50d3b2e4ad03a1c362f74ac2effded9d017f9114a64. `score_flight2.py` is unchanged from A6.3
  (…). Run at these pins and PASS (`out/flight2-code-selftests.json`): the rivals, closure, gate (51) and
  scorer self-tests.

## Amendment 7: the decomposition readout

Written 8 Nov 2026 (~03:20-04:00 UTC) under decision, which David approved. It was written before RUN-OPEN and
before any outcome of half B exists.

**Prior.** `out/ledger/prior-flight2-decomposition-1107.json` was committed alone before any code or
world. It fixes the design, the prediction and the floor rule as stated below. The code is the new pinned file
`flight2_decomp.py`, and `flight2.PINNED` now holds 33 files.

### A7.1 What it is

- **SECONDARY and report-only.** It never enters the verdict, the retention string, the rival suffix or any other
  suffix. It has its own standalone string, below.
- **One joint model of Best-LR's residual.**
  - The rows: rows with a previous answer on their pair, except returns of 1-6 h. R5's construction keeps 6-24 h as
    the reference.
  - The fixed effects: the judged statistic's cells (learner x row kind x first try x opportunity bin).
  - Three indicators:
    - **START**: one of a session's first 15 rows after a break of 1 h or more, whatever the gap (settling in);
    - **BOOST**: the pair last practised under 1 h ago (the short-term boost, R5's construction);
    - **RETURN**: the pair last practised 1 day or more ago (gap time).
- **The contributions** to the drop T (return rows minus same rows):
  - c_START = b_START x (START share among return rows - START share among same rows);
  - c_BOOST = -b_BOOST;
  - c_RETURN = b_RETURN.

  Each share is c_k / (c_START + c_BOOST + c_RETURN), with a learner bootstrap CI (2,000 draws, seed 0).
- **No curriculum-position term.** R1 v3 failed its floor (A6.4), so curriculum position is folded into the leftover
  and named there. Time is not separated from intervening practice (R8: collinear).
- **The leftover's label.** The gap-time share is labelled **"upper bound on forgetting; includes R1 (curriculum
  position, its floor failed), R2-R4 and R8-R11"**.
- **String:** `DECOMPOSITION: settling in <v> [<lo>, <hi>], boost <v> [<lo>, <hi>], gap time (upper bound on
  forgetting) <v> [<lo>, <hi>]`, or `DECOMPOSITION: NOT READ (floor|positivity|fields)`. Shares are fractions, three
  decimals, rounded once.

### A7.2 Prediction, positivity and the floor

- **Prediction (the model's expectation, registered before RUN-OPEN).** world.py has no session-start cost and no
  short-term boost. So the settling-in and boost shares' CIs should cover 0, and the gap-time share's CI should
  cover 1.
- **Positivity, from structure.** Two cells: session-start rows that are not returns, and returns that are not
  session starts. Each needs at least 200 learners and 10,000 rows, on half A and on half B before RUN-OPEN
  (`flight2_decomp.py --positivity B`, after G2). Otherwise `NOT READ (positivity)`.
  - On spent half A: session starts that are not returns, 635 learners and 118,599 rows; returns that are not session
    starts, 572 learners and 30,958 rows. Both pass.
- **The floor** (spent half A only; the rule as the prior fixed it).
  - Three mixtures of planted shares (settling / boost / forgetting): 40/20/40, 0/0/100 and 50/50/0.
  - The components, added to flight 1's plain truth:
    - settling: -a_S on START rows;
    - boost: +a_B on BOOST rows;
    - forgetting: the phi worlds' dose, -phi log(1 + gap days), on every row with a previous answer. It is a dose,
      not a step, so the model's binary gap term is tested against realistic forgetting.
  - A component's planted share is its contribution to the judged contrast of the truth, T(p_all - p_without_k),
    over the sum.
  - Amplitudes are set from the truth to the mixture, then scaled together so plain Best-LR T on the sizing world
    (seed 9001) reaches -.075.
  - 20 worlds per mixture (seeds 9001-9020), fitted by Best-LR out of fold.
  - **PASS** when, in at least 18 of 20 worlds per mixture, every planted share lies inside its CI, **and** on the 20
    Best-LR null worlds each contribution c_k has a pooled t-CI inside ±.005. A share is undefined without a drop,
    so the nulls are judged on contributions.
  - Otherwise the readout reads `NOT READ (floor)`.
  - The record, `out/flight2-decomposition-floor.json`, is committed before RUN-OPEN. In flight it must be committed
    and at the current hashes of `flight2_decomp.py` and `flight2_rivals.py`.

### A7.3 Results, pins and self-tests

- **The floor (`out/flight2-decomposition-floor.json`): `DECOMPOSITION FLOOR: FAIL`.** In flight the readout
  therefore reads **`DECOMPOSITION: NOT READ (floor)`**. Its numbers stay in the result, labelled, and are never a
  finding. Each mixture was sized in two fits, all reaching -.075.

  | mixture (settling / boost / forgetting) | sizing plain T | planted shares (mean) | estimated (mean; SD) | mean CI half-width | worlds with every share inside (of 20) |
  |---|---:|---|---|---|---:|
  | 40/20/40 | -.087 | .404 / .197 / .400 | .437 / .345 / .218 (.010 / .053 / .049) | .023 / .084 / .085 | 0 |
  | 0/0/100 | -.089 | 0 / 0 / 1 | -.005 / .243 / .762 (.010 / .033 / .031) | .017 / .086 / .083 | 0 |
  | 50/50/0 | -.084 | .507 / .493 / 0 | .536 / .558 / -.094 (.011 / .054 / .050) | .026 / .091 / .094 | 3 |

  - Null contributions, pooled over the 20 Best-LR null worlds (t-CI): settling [-.0002, +.0004], boost
    [-.0006, +.0023], gap time [-.0019, +.0005]. All centred.
  - **Why it failed, recorded before any change.** Planted dose forgetting leaks into the boost term. Under a dose,
    the 6-24 h reference rows have already lost some memory, so the model reads the under-1-h rows as boosted. In the
    pure-forgetting world, a quarter of the drop (.243) is credited to the boost, and the gap-time share reads .76
    against a planted 1.
  - The settling-in share is close (bias +.03) but its CI is too narrow to cover the planted share.
  - So, with no step term in the truth, the boost and gap-time terms cannot be told apart on this corpus by this
    model. allows no iteration.
- **Disclosed.**
  - The first floor run was stopped during sizing, before any world was evaluated. A sign error in `amplitudes()`
    planted every component reversed, and the sizing scale went 1, then 3.3, then 10.9 with T >= 0.
  - It was fixed by using the components' magnitudes. The self-test now asserts that the amplitudes are >= 0 and
    that every planted component is a drop.
  - The floor was then run from nothing.
  - The floor worlds' Best-LR fits ran at max_iter 1,000, as every contrast floor's do, and did not converge on every
    fold.
- **Positivity on half A (`out/flight2-decomposition-positivity-A.json`):** session starts that are not returns, 635
  learners and 118,599 rows; returns that are not session starts, 572 learners and 30,958 rows. Both pass. Half B's
  count runs after G2.
- **Pins (33 files).** Three changed against A6.4:

  | file | sha256 |
  |---|---|
  | `flight2.py` | 72217748587eec558df6e6a2b1fafe5f198e29b04fc1da0bd21f097979596d3f |
  | `score_flight2.py` | 7423347d0aa3b06c149e88b70162f33b6bf48f06487641a8e03ab622a5c560d2 |
  | `flight2_decomp.py` (new) | fe98990ed2be1918b02001471b1786bb4daf93e8ce989af8b1c986e472606e1d |

  `flight2_rivals.py` is unchanged from A6.4 (…).
- **Self-tests at these pins** (`out/flight2-code-selftests.json`: `EVERY SELF-TEST PASS AT THE NEW PINS`), each
  PASS:
  - the decomposition self-test: OLS within cells recovers planted coefficients, the shares sum to 1, the amplitudes
    reach each mixture on the truth with every component a drop, the grammar, and NOT READ (floor);
  - the closure self-test (no unpinned module) and the gate self-test (51);
  - the scorer's self-tests (all seven parts; the dry reading's `DECOMPOSITION` string is well formed).

  The rivals self-test is A6.4's, at an unchanged file.
- **Open before RUN-OPEN:**
  - G2's focused check of Amendments 5-7;
  - half B's structure cache, then `flight2_rivals.py --positivity B` and `--size B`, and
    `flight2_decomp.py --positivity B`;
  - G5-G9 at these pins, each with a fresh prior;
  - the S-H1 sign file.

### A7.4 The code check's stage-4 minors

Written 8 Nov 2026 under decision, after G2's stage 4 ([`reviews/2026-11-07-flight2-code-check-DRAFT.md`](2026-11-07-flight2-code-check-DRAFT.md),
CHECKED WITH MINORS m1-m6). Its prior, `out/ledger/prior-g2-minors.json`, was committed alone
before any edit. The decomposition's design is not touched: whether it gets a v2 before flight 2 is David's open
question.

- **m2, fixed (the one that matters).** Flight 2 scores half B once.
  - An exception inside the rival readouts or the decomposition now reads `NOT READ (error: <exception type>)` where
    it sits. The primary reading is left untouched, and the reading never ends as `FLIGHT 2 NOT READ: SCORER ERROR`
    for a secondary or report-only part.
  - `score_flight2.rival_block_safe` wraps the whole rival block. On an exception, every rival and the decomposition
    read `NOT READ (error: ...)`, and the PASS suffix lists every rival as not excluded.
  - Inside it, the tertiary extras and the decomposition are guarded on their own, and `flight2_decomp.read` guards
    its own estimate (the unguarded `np.linalg.solve`).
  - Both rival grammars and the decomposition grammar accept `NOT READ (error: <type>)`.
  - **A new scorer self-test part, `--selftest-errors`.** On the spent half-A fixture it runs `core()` once, then
    injects an exception into `FR.inputs`, `FR.rivals_block`, `FR.tertiary_extra`, `FD.read` and `FD.decompose` in
    turn. It asserts that each reads `NOT READ (error: RuntimeError)` where it sits, that the strings stay in the
    grammar, that the retention string decided before is unchanged, that a PASS with the rival suffix composes and
    parses, and that `reading()` calls the safe wrapper.
- **m1, fixed.** `SFX_RIV` accepts only A5.3's order, with no repeats: an alternation of the 63 ordered non-empty
  subsets of SETTLING IN, R1, R4, R5, R6, R7. The self-test refuses a repeat (`R1, R1`) and a reversed pair
  (`R4, R1`), and accepts all 63.
- **m5, fixed.** `flight2_rivals.py --positivity A|B` and `flight2_decomp.py --positivity A|B` refuse to overwrite a
  record that is tracked in git (written once).
- **m6, fixed.** The DECOMPOSITION grammar no longer allows `NOT READ (fields)`, which `read()` never emitted.
- **m3, disclosed (no change to any reading).**
  - The reference deficit (-.075) is half A's real Best-LR T at max_iter 1,000. The size worlds it is compared with
    are fitted at max_iter 5,000 (A6.4).
  - The difference is small where it was measured: R4's cap world read -.0729 at 1,000 and -.0725 at 5,000.
  - The two passing contrast floors (SETTLING IN, R5) were fitted at 1,000 and have no 5,000-iteration sensitivity
    line. Next answers has its MAX_ITER 5000 disclosure; these do not.
- **m4, a known limit (recorded, not changed).**
  - The rival and decomposition floor records are checked at the hashes of `flight2_rivals.py` (and
    `flight2_decomp.py`) only.
  - Their worlds also depend on `flight2_floor.fit_world`, `flight2_secondary.mastered` and flight 1's truth
    (`reflight_floor_v3_rehearsal.truth`, `flight1_bridge06`). A change there would not void them by the records' own
    check.
  - Every one of those files is pinned, so such a change voids G2's code check of record, and RUN-OPEN with it.
- **The floors are re-run at the new pins.** m1, m2 and m5 change `flight2_rivals.py` and `flight2_decomp.py`, whose
  hashes the two floor records are checked against. With fixed seeds and unchanged planting and readout code they
  should reproduce their numbers. The comparison is below.

**Results.**
- **Both floors reproduce exactly at the new pins.** Each record equals its previous version in every field except
  the code hashes, the run time and scratch file paths:
  - `out/flight2-rival-floors.json`: `RIVAL FLOORS V3: 2 OF 3 CONTRAST FLOORS PASS; 2 OF 3 SIZE RIVALS WITHIN THE
    LIMIT AND CONVERGED ON HALF A`;
  - `out/flight2-decomposition-floor.json`: `DECOMPOSITION FLOOR: FAIL`, with 0 / 0 / 3 of 20 worlds and the nulls
    centred.

  No reading changes.
- **Pins (33 files).** Three changed against A7.3:

  | file | sha256 |
  |---|---|
  | `flight2_rivals.py` | 215f905ea770f6efb1cd360e0b02365b881e974cf1d46a01452dfff007b5ff91 |
  | `flight2_decomp.py` | 3a02d557d5e4cf0150cacfd19e0ece04e137b98a45eb69f8f700941958094c52 |
  | `score_flight2.py` | 81f8bdb939134298d1c239484ffe7453357442c17e2e328f25a9cf50e2323a11 |

  `flight2.py` is unchanged (72217748…).
- **Self-tests at these pins** (`out/flight2-code-selftests.json`: `EVERY SELF-TEST PASS AT THE NEW PINS`), each
  PASS:
  - the rivals and decomposition self-tests, with the m1, m2, m5 and m6 checks;
  - the scorer's self-tests, eight parts now with `errors`;
  - the closure self-test (no unpinned module) and the gate self-test (51).

  The files that did not change carry their earlier results (the loader, floor, relearning, assist17 and runner
  self-tests; G4; H0).

## Amendment 8: the decomposition, version 2

Written 8 Nov 2026 under decision (David: "Redesign it"). It is one bounded try, made on spent data before any
outcome of half B exists. If its floor fails, the decomposition reads `NOT READ (floor)` in flight, and there is no
v3.

**Prior.** `out/ledger/prior-flight2-decomp-v2.json` was committed alone before any v2 code or world. It
holds the design choice, its reasons, the probability that each mixture passes, and the overall verdict.

**Gate runs voided.** The G5 run at the A7.4 pins was stopped (38 of 135 jobs) and discarded unread. Every
gate runs again at the new pins, each with a fresh prior.

### A8.1 What changes (only the model; everything else as A7)

- **The leak v1 had (A7.3).** v1's reference rows, last practised 6-24 h ago, carry dose forgetting. So in a
  pure-forgetting world a quarter of the drop (.243) was credited to the boost term.
- **v2's model.** OLS of Best-LR's residual, within the judged cells, on **every row with a previous answer on its
  pair**. The 1-6 h rows are no longer dropped: they are what separates a step at 1 h from a curve. The terms:
  - **START**, as v1;
  - **BOOST**, the pair last practised under 1 h ago, as v1;
  - **GAP = log(1 + gap days), continuous**, with no reference group.
- **Contributions to the drop.**
  - c_START and c_BOOST as v1;
  - **c_GAP = b_GAP x (mean log(1 + gap) on return rows - mean on same rows)**.
- **Unchanged:** the shares, the learner bootstrap (2,000), the labels (gap time: "upper bound on forgetting;
  includes R1, R2-R4 and R8-R11"; R8 not separated), the prediction, the string and its grammar. The readout is
  report-only, never in the verdict or a suffix.
- **Why this design, and its limit.**
  - A boost is by definition a contrast between very recent and less recent practice, and any less-recent reference
    carries some forgetting. So the two can only be told apart by their form: forgetting is smooth in
    log(1 + gap days), and a boost is a step at the 1 h boundary.
  - A reference of same-session rows was rejected: those rows are the boost rows, so the boost could not be
    estimated.
  - Gap bins were rejected: they need a forgetting-free reference bin, which is the same problem.
  - **The floor plants forgetting in exactly this log-dose form.** So it tests identifiability under the assumed
    form, not robustness to a forgetting of another shape. A sharp loss within the first hour would read as boost.
- **Positivity adds a third cell:** rows last practised 1 h to 1 day ago, at least 200 learners and 10,000 rows.
  v2's records are new files, `out/flight2-decomposition-v2-positivity-<half>.json`, because v1's are written once.
- **The floor rule is v1's (A7.2)**: the same three mixtures, sizing and pass rule. v1's record is kept as
  `out/flight2-decomposition-floor-v1.json`.

### A8.2 Results

**Verdict: `DECOMPOSITION V2 FLOOR FAIL`.** In flight the decomposition reads `NOT READ (floor)`, and there is no
v3. The record is `out/flight2-decomposition-floor.json` (v1's: `-v1.json`).

| mixture (settling / boost / forgetting) | sizing plain T | planted (mean) | estimated (mean; SD) | mean CI half-width | worlds with every share inside (of 20) | v1 |
|---|---:|---|---|---|---:|---:|
| 40/20/40 | -.087 | .404 / .197 / .400 | .444 / .299 / .257 (.011 / .037 / .038) | .022 / .069 / .066 | 0 | 0 |
| 0/0/100 | -.089 | 0 / 0 / 1 | .011 / -.037 / 1.026 (.010 / .032 / .030) | .017 / .072 / .069 | 14 | 0 |
| 50/50/0 | -.084 | .507 / .493 / 0 | .536 / .649 / -.185 (.012 / .040 / .041) | .025 / .071 / .070 | 0 | 3 |

- **Nulls.** The contributions, pooled over the 20 Best-LR null worlds (t-CI), are centred: settling
  [-.0002, +.0004], boost [-.0013, +.0018], gap time [-.0018, +.0017].
- **What v2 fixed, and what it broke.**
  - The continuous gap term removes v1's leak in a pure-forgetting world. The boost reads -.037 against 0, and gap
    time 1.026 against 1. That mixture passes in 14 of 20 worlds, short of 18.
  - Wherever a boost is planted, the boost is over-credited and the gap-time share falls below its planted value:
    in 50/50/0 the boost reads .649 against .493 and gap time -.185 against 0.
  - So a step at 1 h and a smooth log-dose curve are not separated by Best-LR's residual on this corpus.
  - Settling in stays biased about +.03, with CIs about .02 wide, as in v1.
- **Positivity on v2's three cells passes on both halves' structure** (`out/flight2-decomposition-v2-positivity-
  <half>.json`; learners / rows):

  | cell | half A | half B |
  |---|---|---|
  | session starts that are not returns | 635 / 118,599 | 675 / 126,922 |
  | returns that are not session starts | 572 / 30,958 | 614 / 35,914 |
  | rows last practised 1 h to 1 day ago | 455 / 16,137 | 463 / 16,646 |

- **Priors against outcomes**:

  | prediction | prior | outcome |
  |---|---:|---|
  | 0/0/100 passes | .60 | no (14 of 20) |
  | 50/50/0 passes | .50 | no (0) |
  | 40/20/40 passes | .45 | no (0) |
  | nulls centred | .80 | yes |
  | positivity on half A | .90 | yes |
  | positivity on half B | .90 | yes |
  | FLOOR FAIL | .70 | yes |

- **Pins and self-tests** follow with Amendment 9, which folds the review's conditions into the same pinned change
. The M5 corrections to v2's labels and prediction, and its two report-only forgetting-shape worlds,
  are in A9. They re-run this floor at the final code; its three mixtures are deterministic and will be compared
  with the table above.

## Amendment 9: the amendments review's conditions and Best-LR+

Written 8 Nov 2026. It folds the conditions of the review of Amendments 3-8 (`reviews/2026-11-08-flight2-amendments-
review.md`,: APPROVED WITH CONDITIONS, no blocking finding) and David's Best-LR+ comparator into one
pinned change. It was made on spent data before any outcome of half B exists, and it changes no primary rule, no
threshold and no verdict string of the primary.

**For the reviewer under PROCESS 46.** Amendments 8 and 9 are to be reviewed in full, as one change. Everything
Amendment 9 changes is listed in A9.1-A9.7 with the file and the self-test that covers it; nothing else changed. What is
still to come after it: the focused G2 re-check of the code at the pins below, the reviewer's read of A8, and then
G5-G9 run again at these pins, each with a fresh prior.

**Priors.** `out/ledger/prior-flight2-amendment9-1108.json` and
`out/ledger/prior-flight2-blrplus-floor-1108.json` were each committed alone before any Amendment 9 edit.

### A9.1 M1: every secondary and tertiary part is guarded (A2.5 CHANGED)

- **What.** In `score_flight2.reading`, every secondary and tertiary call runs through one guard (`guarded`): the
  state-estimator spread; the next-opportunity pairing; S-H1's prediction, value and suffix; the tertiary readouts and
  their suffix; per-bin; dose; relearning; strata; and the two new comparators (A9.5, A9.6). An exception reads
  `NOT READ (error: <type>)` where the part sits. The rival block and the decomposition were already guarded (A7.4).
- **The retention string is decided before any of them**, so none of them can change it.
- **A2.5 CHANGED.** Its last bullet said a scorer failure inside the secondary or tertiary code is a scorer error
  (`FLIGHT 2 NOT READ: SCORER ERROR`). It now reads: a failure there reads `NOT READ (error: <type>)` where it sits,
  and the verdict stands. A failure in the primary path is still a scorer error.
- **Not guarded, CHANGED (Amendment 10, G2 m1):** next answers and false mastery, which are computed with the harness
  in `core()` before the retention string, stay scorer errors, as in every earlier flight. `region`,
  `replication_record` and `pass_wording` are guarded from Amendment 10.
- **Grammar.** S-H1, T-S4, T-G, T-E, T-P, T-A and the S-H1 suffix accept `NOT READ (error: <type>)`, with `<type>` an
  identifier (`flight2_secondary.py`).
- **Self-test.** `--selftest-errors` keeps five injections and adds two whole `reading` runs on the spent
  half-A fixture. Run 1 raises in the spread, S-H1, the tertiary readouts, per-bin, dose, relearning, strata and both
  comparators at once. Run 2 raises in the pairing and both suffixes. Each part must read `NOT READ (error:
  RuntimeError)` where it sits, every string must stay in the grammar, and the retention string must equal the one
  `core()` decided. (The prior said "the dry reading's"; it is the same string, decided by the same `core()` before any
  report-only part runs, and comparing with it saves a third reading.)

### A9.2 M2: R6 untested; R4 and R7 as design determinations

- **R6 moves to UNTESTED.** Its planted world is a constant per KC combination, which Best-LR's one-hots absorb at
  any size, so its size route could never fail. It is still read as tertiary and exploratory. The secondary rivals are
  now SETTLING IN, R1, R4, R5 and R7. The untested list is R2, R3, R6, R8, R9, R10 and R11.
- **R7's string names its planted form**: `R7: EXCLUDED BY SIZE (Monday main effect), cap T half A ..., half B ...`.
  A size exclusion excludes only that form; a Monday effect of another form is not excluded.
- **R4 and R7 are design determinations settled before RUN-OPEN.** Their size route reads planted worlds and half B's
  structure only, never an outcome. Each record carries `design_determination: true`. The half-B numbers, from
  `out/flight2-rival-size-B.json` (all fits converged), are disclosed here as they stand:

  | rival | planted form | cap T on half B's structure | reading |
  |---|---|---|---|
  | R4 | learner-day effect on return days | -.0651 [-.0719, -.0581] | beyond .025: never EXCLUDED BY SIZE (A6.4) |
  | R6 | per-combination constant | -.0084 [-.0140, -.0034] | now untested; disclosed only |
  | R7 | Monday main effect | -.0098 [-.0157, -.0043] | inside .025: EXCLUDED BY SIZE |

### A9.3 M3: "excluded" means excluded as the whole drop

- **The suffix head** is `RIVALS NOT EXCLUDED AS THE WHOLE DROP` (was `RIVALS NOT EXCLUDED`). The grammar and the
  self-tests follow (`flight2_rivals.SFX_RIV`, `rival_suffix`).
- **The PASS wording says the same**: "a rival on the forgetting side is excluded as the whole drop, not as a share of
  it".
- **The mixing bounds are disclosed beside a PASS** (`pass_wording()["mixing_bounds"]`): SETTLING IN could make up to
  about .70 of the drop, and R5 up to about .74, by linear mixing of the pure floor worlds on half A (approximate; no
  mixture was planted), and still read FORGETTING SIDE. (CHANGED, Amendment 10, the A8-A9 review's m1: a share
  somewhat above them can still read FORGETTING SIDE by chance, and half B's widths will differ slightly.)

### A9.4 M4: the PASS wording no longer names an agent (proposed)

- **Proposed wording** (the lead of `pass_wording`; the rest of the A1.3 wording follows it unchanged):

  > E3, with its gap term fitted on half B's training learners, leaves no detected residual drop at a return out of
  > fold (U: T <E3's T(U)> [<CI>]; Best-LR <Best-LR's T(U)> [<CI>]; ALL ROWS: T <E3's T(all)> [<CI>]; Best-LR
  > <Best-LR's T(all)> [<CI>]); a rival on the forgetting side is excluded as the
  > whole drop, not as a share of it (rivals not excluded as the whole drop: <list>); untested by this flight: R2, R3,
  > R6, R8, R9, R10, R11; <A1.3's wording>

- "Read as forgetting" is still added only when no rival is left (A6.2), which in flight 2 cannot happen (R1, R4).
- The two comparators' strings are printed beside it either way (`pass_wording()["beside"]`).

### A9.5 M4: E3 without its gap term (SECONDARY, report only)

- **What.** E3 refitted with `gap_term=None` (`preflight2.run_e3`) on the same five folds and the same training
  learners as the primary E3. New sealed job `e3nogap:<fold>` (`flight2.py`), stored as `e3nogap-f<fold>.npz` beside
  E3's own fits, with its integrity record.
- **What it reports.** Its retention T on U and on all rows, computed exactly as the primary T (`retention_on` on the
  judged context): `E3 WITHOUT GAP TERM: T U ... [...], ALL ROWS ... [...]`.
- It never enters the verdict or any suffix. A missing fold reads `NOT READ (missing)`; an error reads `NOT READ
  (error: <type>)` (A9.1).
- **It has no null offset of its own** (Amendment 10, the A8-A9 review's m4). Its T is reported raw; only E3 and
  Best-LR have measured null offsets (A1.10, A3). A reading near 0, or near -.005, is not to be read as a difference
  from E3.

### A9.6: Best-LR with per-KC time windows (SECONDARY, report only; "Best-LR+" until Amendment 10)

- **Name, CHANGED (Amendment 10, the A8-A9 review's m3).** It is reported as "Best-LR with per-KC time windows"
  (`BEST-LR WITH PER-KC TIME WINDOWS: ...`), not as Gervet's Best-LR+: the per-KC-only window set was not checked
  against their `-tw` encoder. The file `flight2_blrplus.py`, its job `blrplus` and its floor record keep their names
  and are unchanged, so the record's verdict string still reads `BEST-LR+ FLOOR: FAIL`.

- **What.** Gervet et al. (2020)'s Best-LR, exactly as the flight's baseline, plus DAS3H-style time-window counts
  (Choffin et al. 2019): for each KC of the row, log(1 + prior attempts on the KC) and log(1 + prior correct answers on
  the KC) within each of 1 h, 1 d, 7 d and 30 d. The windows are Gervet's (`WINDOW_LENGTHS = [3600*24*30, 3600*24*7,
  3600*24, 3600]`, `NUM_WINDOWS = 5` in their `encode.py`); the fifth, all-time count is Best-LR's own.
- **The windows are (t - w, t]** (Amendment 10, G2 m4): a row of the same learner and KC with the same timestamp that
  comes earlier in file order is counted, as in Best-LR's own counts. It is not a leak of the row's own outcome or a
  later one.
- **Deviation from the prior's plan, disclosed.** The plan named windowed counts per KC, per item and in total. The
  code windows the per-KC counts only, as asked ("time-window counts of prior attempts and prior correct answers
  per KC"). The item and total counts stay all-time, as in Best-LR.
- **Fitted** as Best-LR (`flight1_bridge06.job_harness` with this encoder): the same five learner folds, C from
  flight 1's grid by AUC on 20% inner learners (seed 100 + fold), refitted on all training learners. New job
  `blrplus:<fold>` (`flight2.py`; new pinned file `flight2_blrplus.py`).
- **What it reports.** Its retention T on U and on all rows, computed as the primary T, beside Best-LR's and E3's:
  `BEST-LR WITH PER-KC TIME WINDOWS: T U ... [...], ALL ROWS ... [...]`. It never enters the verdict or a suffix. It reads `NOT READ (floor)`
  unless its floor (A9.8) passed at the pinned code, and `NOT READ (missing)` or `NOT READ (error: <type>)` otherwise.

### A9.7 M5: decomposition v2, labels and prediction

- **The labels are corrected** (`flight2_decomp.py`):
  - the gap term is "the log-dose part of the drop (not a bound on forgetting)". It was "upper bound on forgetting",
    which it is not: a forgetting of another shape splits between the terms.
  - the boost is, CHANGED (Amendment 10, the A8-A9 review's condition 1): "step at 1 h (a short-term boost, or the
    early part of any forgetting curve steeper than the log dose, multi-day exponential and power forgetting included:
    not separable; with no boost planted, exponential forgetting with a 1-day half-life read .644 here and power
    forgetting .385)". Amendment 9 had "or forgetting complete within a day", which the shape worlds (A9.8)
    contradict: the exponential is half done at 1 day, and the power curve has lost 29% at 1 day and 82% at 30 days.
- **The prediction is WITHDRAWN.** `world.py` forgets by hyperbolic decay to a floor, and how that splits under this
  model was never derived. No prediction is made.
- **Two report-only forgetting-shape worlds** are added to the floor record: an exponential with a 1-day half-life,
  1 - 2^(-g), and a power curve, 1 - (1 + g)^(-1/2) (g in days). Ten worlds each (seeds 9101-9110 and 9201-9210),
  sized as the mixtures. They are reported and do not decide the floor.
- **The contribution sum is printed beside the readout's own plain T**, so a reader can see how much of the drop the
  three terms account for.
- The decomposition still reads `NOT READ (floor)` in flight (A8.2). These changes are to its record and its labels.

### A9.8 Floors at the Amendment 9 code (spent half A)

All three were re-run detached at 3 workers, nice 19, on spent data only.

**Best-LR+ floor: `BEST-LR+ FLOOR: FAIL`** (`out/flight2-blrplus-floor.json`). In flight, Best-LR+ reads
`NOT READ (floor)`. It is not redesigned here; asked for one floor, and a second try is the coordinator's
decision.

| check | rule | result | pass |
|---|---|---|---|
| sizing | Best-LR's plain T reaches -.075 in up to 3 fits | a = .443, Best-LR plain T -.0828 (2 fits) | yes |
| planted world | Best-LR+'s plain T: CI covers 0 and lies inside +-.03 | -.0104 [-.0158, -.0051], 597 learners, 89,259 rows | **no**: the CI excludes 0 |
| nulls | plain T pooled over the 20 Best-LR null worlds (t-CI) inside +-.005 | mean +.0033 [+.0022, +.0044] | yes, by the rule |

- **What it shows.** On a world where returns are planted as a time-window effect, Best-LR+ takes the drop from
  -.083 to -.010: it absorbs about 87% of it, but not all of it, so its T would not read "no detected drop" when the
  drop is entirely of the kind it models.
- **Two things a reader should know.**
  - Best-LR+ did not converge on the planted world at max_iter 1,000 (`best_lr_plus_converged_on_world: false`).
    The residual -.010 may be partly the fit's, not the features'. It was not re-run at a higher max_iter, because
    the rule was fixed in the prior (and: no second try).
  - **The world and the model are not matched** (Amendment 10, the A8-A9 review's m3). The floor world plants on
    attempts on the row's **KC combination** in the last day; the model's windows are **per component KC**, one
    weight per KC and window, shrunk by C = 1. With the non-convergence, this is a plausible second cause of the
    residual -.010.
  - Its nulls pass the ±.005 rule but are **not centred at zero**: all 20 but one are positive, and the CI excludes 0.
    Best-LR+ reads a small positive T, about +.003, where there is no drop.

**Decomposition v2 floor: `DECOMPOSITION FLOOR: FAIL`, as A8.2** (`out/flight2-decomposition-floor.json`). The three
mixtures reproduce A8.2 exactly, world by world (sizing, scale, every estimate; 14 of 20, 0, 0 worlds with every share
inside). The nulls are identical. Each world now also carries the contribution sum and the readout's own plain T.

The two report-only shape worlds (10 each, sized as the mixtures; they do not decide the floor):

| planted forgetting | plain T after sizing | mean estimated shares (settling / step at 1 h / log-dose part) | contribution sum (mean) | own plain T (mean) |
|---|---:|---|---:|---:|
| exponential, 1-day half-life | -.085 | .017 / .644 / .339 | -.079 | -.086 |
| power, exponent 1/2 | -.086 | .012 / .385 / .603 | -.080 | -.083 |

- **What it shows.** With no boost planted at all, an exponential forgetting reads mostly as the step at 1 h, and a
  power forgetting about two-fifths. This is why M5's labels say the step at 1 h cannot be separated from a forgetting
  complete within a day, and why the gap term is not a bound on forgetting.

**Rival floors: reproduced** (`out/flight2-rival-floors.json`). The verdict now reads `RIVAL FLOORS V3: 2 OF 3
CONTRAST FLOORS PASS; 1 OF 2 SIZE RIVALS WITHIN THE LIMIT AND CONVERGED ON HALF A`. Every contrast floor (SETTLING IN,
R1, R5) and both size rivals (R4 -.0725, beyond the limit; R7 -.0033, inside it) are identical to the committed V3
record. The only change is that R6 is no longer a size rival (A9.2); it was 1 of the former "2 of 3".

**Priors against outcomes.**

| prediction | prior | outcome |
|---|---:|---|
| Best-LR+: the world can be sized | .80 | yes |
| Best-LR+ covers 0 on the planted world | .60 | no |
| Best-LR+ nulls centred (inside ±.005) | .80 | yes |
| Best-LR+ floor PASS | .50 | no |
| decomposition mixtures reproduce A8.2 exactly | .90 | yes |
| rival floors reproduce, R6 now untested | .90 | yes |
| M1 guards and injection test pass | .75 | yes |
| M2 passes its self-tests | .90 | yes |
| M3 grammar and wording tests pass | .90 | yes |
| M4 e3nogap readout runs on the fixture path | .75 | yes |
| M5 labels, shapes and contribution sum recorded | .85 | yes |
| an existing self-test breaks before fixes | .50 | not observed: the A5.5 wording test was rewritten with the wording, before any run |

### A9.9 Pins, self-tests and the conditions met

- **Pins (34 files; was 33).** One new file and five changed against A7.4:

  | file | sha256 |
  |---|---|
  | `flight2_blrplus.py` (new) | 5ce9a24ec122148921406693f078d731989cbe26f022d1cae9c7deab2f8d7094 |
  | `flight2.py` | 8f0ec302f18fcfd8654c171b806ef22d9259a7acb26d8da818cc5c42ae923e8e |
  | `flight2_rivals.py` | 3c08a2102888b7a8c947d88fe22efc0eff4d1ac49b3f3f417f38725048c6f058 |
  | `flight2_decomp.py` | fe42b5cf04ce79eff37b4078d11006196d99208d2755ee0019d36b8f84e87176 |
  | `flight2_secondary.py` | 4c4f08a5d1c48675cd8a76c7913e6e6ebc2c53580eba03013c400560c0aa3fc7 |
  | `score_flight2.py` | 58083de641860fb0ec0d5caf9a5edceae314df2bf25f92750cd05aa3d1e6f466 |

  `flight2.py` changed for the two new jobs (`e3nogap`, `blrplus`), their outputs and their plan, and pins the new file.
  The H0 files are unchanged, so H0 stands.
- **Self-tests at these pins** (`out/flight2-code-selftests.json`: `EVERY SELF-TEST PASS AT THE NEW PINS`), each PASS:
  - the rivals, decomposition and Best-LR+ self-tests;
  - the scorer's self-tests, all eight parts (rename, units, spent, secondary, reflight, dry, errors, flight 1's),
    `out/flight2-score-selftest.json`, at hashes equal to the pins;
  - the closure self-test (no unpinned module) and the gate self-test (51).

  The files that did not change carry their results (the loader, floor, relearning, assist17 and runner
  self-tests; G4; H0).
- **The three floor records are at these pins** (A9.8), each checked at its own file's hash.
- **Conditions met.** Each review condition and is met in an earlier commit, the commit that adds this amendment:

  | condition | met by | where |
  |---|---|---|
  | M1: guards, `--selftest-errors` extended, A2.5 amended | | A9.1 |
  | M2: R6 untested, R7's form named, R4/R6/R7 determinations and half-B numbers | | A9.2 |
  | M3: suffix head, PASS wording, mixing bounds | | A9.3 |
  | M4: agent-neutral wording; E3 without its gap term, report only, guarded | | A9.4, A9.5 |
  | M5: labels, prediction withdrawn, two shape worlds | | A9.7, A9.8 |
  |: Best-LR+, report only, guarded, floored | (floor FAIL: reads NOT READ (floor)) | A9.6, A9.8 |

- **Still to come, in order:** the PROCESS 46 review of Amendments 8 and 9 in full; the focused G2 re-check at these
  pins; then G5-G9 again, each with a fresh prior. The S-H1 sign file, the registration of record and RUN-OPEN wait for
  all of them.

## Amendment 10: the A8-A9 review's condition and minors, and the code check's stage-6 minors

Written 9 Nov 2026 under (the PROCESS 46 review of Amendments 8 and 9, `reviews/2026-11-08-flight2-a8a9-review.md`,
APPROVED WITH CONDITIONS 1) and (G2 stage 6, [`reviews/2026-11-07-flight2-code-check-DRAFT.md`](2026-11-07-flight2-code-check-DRAFT.md): CODE
CHECKED WITH MINOR FIXES m1-m4). It is one pinned change, made on spent data and fixtures before any outcome of half B
exists. It changes no primary rule, threshold or verdict string. The prior, `out/ledger/prior-flight2-a10.json`
, was committed alone before any edit. Best-LR with per-KC time windows is not re-run.

### A10.1 The review's condition and minors

- **Condition 1: the step label** (`flight2_decomp.BOOST_LABEL`; A9.7 amended in place). It now reads: "step at 1 h (a
  short-term boost, or the early part of any forgetting curve steeper than the log dose, multi-day exponential and
  power forgetting included: not separable; with no boost planted, exponential forgetting with a 1-day half-life read
  .644 here and power forgetting .385)". The decomposition's string keeps its short term name `step at 1 h`, so its
  grammar is unchanged; the self-test asserts the new label's content and that "within a day" is gone. Text only.
- **m1: the mixing bounds are approximate.** `pass_wording()["mixing_bounds"]` and A9.3 read "about .70 and .74, by
  linear mixing of the pure floor worlds on half A (approximate; no mixture was planted)".
- **m2: the PASS lead prints both sets.** It reads "... out of fold (U: T ... [...]; Best-LR ... [...]; ALL ROWS: T ...
  [...]; Best-LR ... [...]) ..." (A9.4 amended).
- **m3: the name and the world.** The comparator is reported as `BEST-LR WITH PER-KC TIME WINDOWS` (A9.6 amended): its
  per-KC-only window set was not checked against Gervet's `-tw` encoder. `flight2_blrplus.py` is unchanged, so its
  floor record stays at its hash and keeps its own verdict string, `BEST-LR+ FLOOR: FAIL`. A9.8 now names both
  plausible causes of the residual -.010 beside each other: the fit did not converge at 1,000 iterations, and the world
  plants per KC combination while the windows are per component KC with C = 1.
- **m4: E3 without its gap term has no null offset of its own** (A9.5 amended).
- **m5: R7 against half B's own deficit.** At the reading, `secondary.r7_share_of_best_lr_T` prints R7's cap T on half
  B's structure (-.0098) as a share of half B's own Best-LR T(U). Report only: it is not in R7's string, the suffix or
  the verdict, and the size limit stays as A6.4 set it. Guarded; it reads `not_read` when R7 has no half-B cap.

### A10.2 The code check's stage-6 minors

- **G2 m1 (both routes).** A2.5 and A9.1 now say that next answers and false mastery, which are computed with the
  harness in `core()` before the retention string, stay scorer errors, as in every earlier flight. `region`,
  `replication_record` and `pass_wording` are now guarded; their fallbacks are `untested: NOT READ (error: <type>)`,
  `replication on half B: NOT READ (error: <type>)` (grammar extended) and a pass wording `NOT READ (error: <type>)`.
- **G2 m2.** `--selftest-errors` has a third whole-reading run that raises only in `FS.sh1_suffix` and
  `FS.tertiary_suffix`. S-H1 and the tertiary readouts are read (no error), their genuine suffixes differ from the
  fallbacks, and the suffixes that compose are the fallbacks, so each guard is seen to fire. The reading records the two
  suffixes it composed (`res["suffixes"]`) for this check.
- **G2 m3.** The pairing guard keeps its `why` and `repr(e)`. When the pairing fails, S-H1 and every tertiary readout
  read `NOT READ (<the pairing's error type>)` and carry its message and `failed_in: next-opportunity pairing`. Run 2
  asserts the injected message arrives.
- **G2 m4.** A9.6 says the windows are (t - w, t]: same-second rows earlier in file order are counted, as in Best-LR's
  own counts.

### A10.3 Floors, pins, self-tests and the items met

- **Decomposition floor at the new hash: reproduces A8.2 and A9.8 exactly** (`out/flight2-decomposition-floor.json`,
  `DECOMPOSITION FLOOR: FAIL`). Every field except the code hashes and the run time equals the A9 record, world by
  world: 0, 14 and 0 of 20 worlds with every share inside; the nulls; and the two shape worlds (.644 and .385 as the
  step). It still reads `NOT READ (floor)` in flight.
- **The other two floor records are unchanged and sit at their files' hashes**: `flight2_rivals.py` and
  `flight2_blrplus.py` did not change, so `out/flight2-rival-floors.json` and `out/flight2-blrplus-floor.json` stand.
- **Pins (34 files).** Two changed against A9.9:

  | file | sha256 |
  |---|---|
  | `flight2_decomp.py` | 0de8b0dfb6fc7b0ceae38077fa8cd4f3c00084743fbcd54b8bdc33818cf3aa92 |
  | `score_flight2.py` | 4c55ad64e9a2f853eaf9bea75d3a10dfdd3cfc4ee6202ae4101cb19028299eea |

  The other 32, `flight2.py` (…) and `flight2_blrplus.py` (…) among them, are as A9.9.
- **Self-tests at these pins** (`out/flight2-code-selftests.json`: `EVERY SELF-TEST PASS AT THE NEW PINS`), each PASS:
  the decomposition (with the new label check), rivals and Best-LR-with-time-windows self-tests; the scorer's eight
  parts (units with the A10 wording, R7-share, fallback-grammar and name checks; errors with the third run and the
  pairing carry-through), at hashes equal to the pins; the closure self-test (no unpinned module) and the gate
  self-test (51). Files unchanged since carry their results.
- **Priors against outcomes**:

  | prediction | prior | outcome |
  |---|---:|---|
  | decomposition floor reproduces A8.2 world by world at the new hash | .92 | yes |
  | rival floor record still at its file's hash | .85 | yes |
  | Best-LR+ floor record still at its file's hash after the rename | .60 | yes (the file was not changed) |
  | every self-test passes at the new pins | .75 | yes |
  | an existing self-test breaks before fixes | .50 | not observed: the A9 wording test was updated with the wording, before any run |
  | AMENDMENT 10 PINNED, ALL SELF-TESTS PASS | .75 | yes |

- **Items met.** Every item is met in an earlier commit, the commit that adds this section (it descends from an earlier commit).

  | item | met by | where |
  |---|---|---|
  | review condition 1: step label, A9.7, strings; floor at the new hash | | A9.7, A10.1, A10.3 |
  | review m1: bounds approximate | | A9.3, A10.1 |
  | review m2: PASS lead on U and all rows | | A9.4, A10.1 |
  | review m3: name; world against model beside the non-convergence; no re-run | | A9.6, A9.8, A10.1 |
  | review m4: no null offset for E3 without its gap term | | A9.5, A10.1 |
  | review m5: R7's share of half B's Best-LR T at the reading | | A10.1 |
  | G2 m1: A2.5/A9.1 text; three guards | | A2.5, A9.1, A10.2 |
  | G2 m2: third errors run | | A10.2 |
  | G2 m3: pairing carries why and repr(e) | | A10.2 |
  | G2 m4: (t - w, t] disclosed | | A9.6, A10.2 |

- **Still to come:** the focused G2 re-check of `flight2_decomp.py` and `score_flight2.py` at these pins (condition 1
  and), then G5-G9 with fresh priors. Nothing is launched by this amendment.

## Amendment 11: the pass_wording fallback and RESULT.md (n1)

Written 9 Nov 2026 under (G2 stage 7, [`reviews/2026-11-07-flight2-code-check-DRAFT.md`](2026-11-07-flight2-code-check-DRAFT.md): CODE CHECKED WITH MINOR
FIXES, n1). It changes `score_flight2.py` only, and nothing else in the reading. The prior,
`out/ledger/prior-flight2-a11.json`, was committed alone before any edit. No floor was re-run: their files
did not change, so their records stay at their hashes.

### A11.1 What changes

- **The defect (n1).** The `pass_wording` guard's fallback (A10.2) was `{wording, error}`, but `write_md` read
  `pass_wording["m50_line"]` unconditionally. On a PASS whose wording raised, `score()` would write
  `out/flight2-RESULT.json` and then raise `KeyError` in `write_md`, after the one-time reading and before RESULT.md.
- **The fallback now has pass_wording's shape** (`pass_wording_fallback`): `wording` reads `NOT READ (error: <type>)`,
  with `error`, `beside` (the comparators' strings, each already guarded), `m50_line` (from the same `m50_line()`
  helper `pass_wording` uses), `share_of_gap_rows_under_28d` and `per_bin_report_beside`.
- **`write_md` reads `pass_wording` with `.get`**, so no shape of it can stop the .md. Its output for a normal PASS
  is unchanged.
- **`--selftest-errors` has a fourth run.** On the spent half-A fixture, the retention rule is forced to PASS (the only
  way a fixture reaches the PASS branch) and `pass_wording` raises. The fallback must read `NOT READ (error:
  RuntimeError)` with `m50_line` and `beside`; every string must stay in the grammar; `write_md` must write the .md to
  scratch with the fallback wording; and `write_md` must also survive a `pass_wording` carrying neither field.

### A11.2 Pin, self-tests and priors

- **Pin (34 files).** One changed against A10.3: `score_flight2.py`
  43e42c375980ed4fa7f1ec2e36e9bbf883160edf8418d9137c3164f919da85ab. The other 33 are as in A10.3.
- **The floor records were not re-run** and each sits at its own file's hash (`flight2_decomp.py` …,
  `flight2_rivals.py`, `flight2_blrplus.py`).
- **Self-tests at this pin** (`out/flight2-code-selftests.json`: `EVERY SELF-TEST PASS AT THE NEW PINS`), each PASS:
  the scorer's eight parts at hashes equal to the pins, with `--selftest-errors` now four runs (34 checks, all true); the
  closure self-test (no unpinned module) and the gate self-test (51). The rivals, decomposition and
  Best-LR-with-time-windows self-tests carry their A10 results, their files being unchanged.
- **Priors against outcomes**:

  | prediction | prior | outcome |
  |---|---:|---|
  | the fix needs only `score_flight2.py` | .90 | yes |
  | run 4 passes | .80 | yes |
  | every `score_flight2` self-test passes at the new pin | .80 | yes |
  | an existing self-test breaks before fixes | .25 | no |
  | AMENDMENT 11 PINNED, ALL SELF-TESTS PASS | .80 | yes |

- **Met** in an earlier commit, the commit that adds this amendment.


## Amendment 14: the read-open amendment (-), entered after RUN-OPEN

Entered 17 Nov 2026 under the independent review's condition 1 ([`reviews/2026-11-17-flight2-readopen-amendment-review.md`](2026-11-17-flight2-readopen-amendment-review.md),
AMENDMENT REVIEW: APPROVED WITH CONDITIONS). This commit descends from that review. The amendment is
`reviews/2026-11-17-flight2-readopen-amendment.md` at an earlier commit (sha256
079fb1bec8dca750897810bafb76756044b6b3fa43cfdfbad37a67e5ba90f5cc). It was decided under (amend, keep the half-B
run), (the G5 re-run is rented, from a half-A-only extract) and (G6 read with flight2.py at its run-time
pin), all three by human:david. is the review's decision line: the review proposed it, and the main session
writes it. Its code is flight2.py at an earlier commit... (code check of record `reviews/2026-11-17-flight2-code-check.md`,
). The amendment's R1-R8 govern. The registered clauses below are amended as written.

- **s8 G12 (READ-OPEN).** For half B, every job's integrity record and the load's are at the run-time pins: the code
  check committed at an earlier commit^, fixed by R1. They have no unpinned module except
  model/traces/untested_spread.py at its 6 Nov file (R3). Every PINNED file except flight2.py
  is still at its run-time pin (R2).
- **s8 G2.** The code check in force at the read is the new one, which pins flight2.py as amended. The run-time code
  check is fixed by R1. It is the one in force at RUN-OPEN and is what half B's records are read against.
- **s8 G5 and A3.5's G5.** The half-drop runs once, here, when the extract is built (R6). The rented run reads the
  cache and load record built then, and the side-file condition is met by that load record. The 17 Nov G5 at the
  run-time pins stays the full-path rehearsal of the code half B's jobs ran; the new G5 rehearses the read-time code.
  Each rehearsal job walks half B's gate path and is read against the committed probe (R5). R7 says which run counts.
- **A3.5's G6.** A G6 record may carry flight2.py at its run-time pin, as readopen_runtime derives it (R8). Every other
  G6_FILES entry is at the code now.

This entry changes none of the lines of record below. It adds no line that any gate parses, and the registration's
first-added commit, against which the S-H1 sign file is dated, is unchanged.


## Lines of record

G7 assist17 accepted: 
G6 assist17 accepted: 
Roster amendment (order W): [reviews/2026-11-16-flight2-roster-amendment.md](2026-11-16-flight2-roster-amendment.md)
Review conditions met: 1; 2; 3; 4; 5 
Half B may be opened: yes
