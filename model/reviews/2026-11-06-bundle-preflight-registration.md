# The next flight's bundle pre-flight (rig 3b on spent data): registration DRAFT (before any run)

Written 6 Nov 2026 (~09:00 UTC) by a worker agent of the main session, before any job of this registration ran (no
`pf2*` simulator output, no `out/preflight2-integrity/` record and no `$PF2_SCRATCH` file existed when this file was
committed). **Status: DRAFT, NOT REVIEWED.** The gap term's form is `step+dose@all`, included only if its own floor
passes (s1.4; the slot was PENDING at first commit); an independent review
(PROCESS 36, s9) is a separate step and has not happened. Decisions it rests on: (and for the calibration-set question in s10). Runner, seal and scorer:
`preflight2.py`. Re-flight split rule: `reflight_split.py`. Prior: `out/ledger/prior-preflight2.json`, committed with
this file, before any run.

**What this pre-flight is for.** PROCESS 39 (5): the full registered pipeline runs end to end on spent data before an
untouched corpus is opened, so a harness bug never costs a held-out corpus; (3): one re-flight for the whole bundle, not
one per fix. The re-flight is flight 1's `next-answers` hop again (flight.yaml), on **half A of KDD Cup Algebra I
2006-07 train** (s7), with the bundle below in place of flight 1's model.

## 1. The bundle (flags)

| # | Part | Flag | Where | Basis |
|---|---|---|---|---|
| 1 | Sparse-item empirical-Bayes pooling | `estimator.calibrate(..., item_pool=("eb", 1))` | E3 (real-data estimator) | (staged, flag off byte-identical); item_unc retired in all three forms: **not** in the bundle |
| 2 | Exact iAFM fit | `patterns.HARNESS_IAFM_EXACT=1` | simulator harness | (floor met), (old fit's SDs not to be quoted); APPLIED with overlay 1b |
| 3 | No-carry effort day state | `STATE_HL_SHORT=0.001` | simulator (world.py) |: joins graded **soft**, GO-advisory disclosed (V8E4_PF2_value_direct at the margin is the base's own property) |
| 4 | E3 gap term (session-start step + monotone dose) | `estimator.calibrate(..., gap_term="step+dose@all")` | E3 |: staged flag-off until its floor at the observed dose size passes on both spent corpora; included only then (s1.4) |

Carried unchanged from the model as it stands after: staged overlay 1b (estimand-audit, value-harness) is part of
the model; flight 1's E3 configuration `accept-` (engine "own", evidence decay read, first-encounter prior on 3
answers, CR-only reference, no MC term) and every harness flag of overlay 1b's arms.

### 1.4 The gap term's form: `step+dose@all`, conditional on its floor

Gap term (proposed): `gap_term="step+dose@all"`: the session-start step plus the monotone dose, piecewise linear in
log(1 + gap days), fitted on all calibration rows in both stage-3 refit passes (the help == 0 fit is retired;
README at a separate study, which this worker does not edit). Filled 6 Nov ~10:00 UTC on the main session's
instruction, before any bundle arm ran and before the review (this file was first committed with the slot PENDING, in
07750295).

**Precondition: the gap term's own floor at the observed dose size.** stages the term flag-off until a floor at
the observed dose size passes on all five folds of both spent corpora (assist17 and bridge06); the gap-term study is
registering and running that floor now. So:
- if that floor's registered verdict is a pass ("FIX" in the main session's words): the bundle is parts 1-4 with
  `step+dose@all`;
- if it fails, is not read, or has not reported when the seal would otherwise open: **the pre-flight flies the bundle
  without it** (parts 1-3): the `ref` arm below IS the bundle, clauses R3 and W2 are recorded `NOT APPLICABLE (gap term
  not included)`, and the re-flight's registration says the retention miss is carried as in flight 1.

The seal opens only after an `## Amendment N` records the floor's outcome on a line `Gap floor: PASS` or `Gap floor:
FAIL` (with the commit of its result) and the form actually flown on a line `Gap term form: step+dose@all` (PASS) or
`Gap term form: none` (FAIL); `preflight2.py` refuses any other pairing. The false-mastery claim reads the knowledge
state (`E3_mast`), with the offset-predictive version (`E3_mast_h`) reported beside it (s4; change C3, s11). The term
cannot change the simulator (parts 2-3) or the worlds' outcomes, so no sealed run is discarded by this choice; every
number about the bundle with the term (arm `bundle`) is computed only after the amendment. Only the `ref` arm (parts
1-3) was computed before it.

**assist17 rows.** Half of assist17's unassisted (U) rows are re-attempts after help. This pre-flight reads no
assist17 rows; any assist17 reading that rides with it (the gap floor's, or a later rehearsal) reports first attempts
separately from re-attempts, and a U reading on assist17 is never quoted without its first-attempt split.

## 2. Data

### 2.1 Spent Bridge to Algebra 2006-07 (bridge06), end to end

`kddcup2010-bridge06` (DataShop ds4524; research use, no redistribution), SPENT by flight 1, read only through
flight 1's row cache (`$FLIGHT1_SCRATCH/rows-main.npz`, MD5 checked by that study) and its stored harness predictions
(`harness-main-{IRT,Best-LR}-f*.npy`). Gervet's rows (1,817,393 rows, 1,130 learners), flight 1's 5 learner folds
(seed 0), its sets (all rows, **U** = not a known hint-first step, U-strict), its Best-LR and IRT exactly as flown.
**Split per PROCESS 40 by every stratum the estimator handles by a separate branch:** items with >= 30 / < 30 training
rows in the fold (with the finer bins 0, 1-4, 5-14, 15-29, 30-99, 100+); first encounter on the KC combination
(opportunity 0) or not; the learner's first 10 answers (cold start) or not; multi-KC steps (combination with 2+ KCs) or
single; return rows (gap >= 1 h on the combination) or within a sitting; first step of a problem view or later; all
rows vs U vs U-strict. Per, every result states the share of test rows on items with their own parameters (here:
items with >= 30 training rows) and the item-pooling rule (s1 part 1).

### 2.2 Semi-synthetic worlds (shared/semisynth.py; SYNTHETIC: screen and rehearse only)

Four worlds, drawn once by `preflight2.py --gen-worlds` (seeds 21-24), outcomes kept in the working copy only:

| world | template | item b SD | planted gap offset (logit, on component returns after >= 1 h) |
|---|---|---|---|
| B1-null | bridge06's learners, items, times, KC combinations | 1.0 | none |
| B1-gap | same | 1.0 | step .2 + dose .1 (log(1 + gap days) - log(1 + 1/24)) (the e3-gap-term floor's W2) |
| H1-null | one third of bridge06's learners (seeded hash, `H_SALT`), all their rows | 1.0 | none |
| H1-gap | same | 1.0 | as B1-gap |

Generator: `gen_irt` 2PL, theta N(0, 1), component b N(0, 1), item log a SD .3, learning .3 log(1 + opportunity), base
rate set to bridge06's observed mean (spent). Item b SD 1.0 is flight 1's floor-world spread, at which the floor
already showed the real sparse-item gap; spread .62 worlds are the e3-gap-term floor's and sparse-item-pooling's
rehearsal and are cited, not re-drawn. Folds 0 and 1 (learner folds over each template's own learners). Arms per world:
E3 `ref` (parts 1-3), IRT and Best-LR (flight 1's encodings, C = 1, no inner C search), and the oracle (true p); after
the amendment, E3 `bundle`.

**The H worlds are the re-flight target's shape as far as registry metadata describe it, and no further.** Algebra I
2006-07 train is 546,631,752 bytes against bridge06's 819,909,067 (data/ATLAS.md; ratio .667); nothing else about it has
been read (no row count, learner count, item support or schema check; PROCESS 39, semisynth refuses its structure by
name). If its rows carry bridge06's bytes per row, it has about 1.21M rows and one half about .61M, a third of
bridge06's rows (INFERRED, not counted). A half has fewer learners per item than the full file, so its sparse-item
share is likely higher than bridge06's 44% of test rows: the H worlds put that regime (one third of bridge06's
learners, so fewer training rows per item) in front of the pooling and the gap term before the half is opened. Their
item-support shares are stated with their results; they bracket, they do not estimate, the target's.

### 2.3 The simulator (rig 3b proper)

Candidate `pf2` = overlay 1b's candidate arm (f1occ switches) + `STATE_HL_SHORT=0.001`, every overlay 1b harness flag
including `patterns.HARNESS_IAFM_EXACT=1` (job list `out/consolidate/preflight2-go-jobs.txt`). Reference arm: overlay
1b's stored `ov1b` runs of seeds 0-4 (exact fit, rented, `out/patterns-v7k-ee-ov1b-seed*.json`). Spent seeds 0-4 for
the GO pass; **counted seeds 77-81** (next free for a counted test, a working note not in this repository seeds line), run only after a clean GO
pass and the review (PROCESS 38: a failed GO burns counted seeds, so they are not computed before it). Scored by
`score.py --go` with overlay 1b's overlay applied, the gated harm rule (k 1.5), no-veto set and the
margin.

## 3. What may be read now, and what is sealed (PROCESS 38; written before any job ran)

### 3.1 Readable now (integrity; reads no outcome)

`out/preflight2-integrity/`: per real fold, finiteness, clipping share, validity (flight 1's rule: finite and clipped
share <= .10), and **whether the `ref` arm's E3 predictions equal sparse-item-pooling's stored `eb1.0` predictions bit
for bit** (the same estimator call, so the pre-flight runner reproduces the development study); per world, its size,
learner count and seed, and the same finiteness; for the simulator, `--sim-identity`: per seed, the COUNT of non-IAFM
statistics on which `pf2` differs from the stored `f1occ-nocarry` run of the same seed (I5's check; says the exact
flag changes no learner, so the count should be 0). Counts only; no statistic's value is printed.

### 3.2 Sealed

Every per-row prediction and fitted value (`$PF2_SCRATCH/sealed/`), and every simulator output
(`out/sealed/preflight2/sim/`). `out/sealed/preflight2/MANIFEST.json` lists each sealed file with its sha256, size and
time. `preflight2.py --score` refuses (exit 3) unless `reviews/2026-11-06-bundle-preflight-registration-review.md` has a
line exactly `Verdict: APPROVED` or beginning `Verdict: APPROVED WITH CONDITIONS` (and no `Verdict: NOT APPROVED`), and
this file has a heading `## Amendment N` followed by a `Gap floor: PASS|FAIL` line, a matching `Gap term form:`
line (`step+dose@all` with PASS, `none` with FAIL) and a `Review conditions met:` line. Before scoring, the manifest is re-hashed: a sealed file whose hash changed is a broken seal (NOT READ:
INTEGRITY). The bridge06 outcomes are spent and its development results were read before this rule; the seal
keeps the **bundle's** pre-flight reading from being looked at before its rule is reviewed. These are **development
runs on spent data**; nothing here is a flight result.

### 3.3 Baseline convergence (change C6, s11)

Integrity field `baseline_convergence_warnings` (per world fold; counted from the job log's sklearn
ConvergenceWarning lines, which name no value): all 8 world folds of the first pass carry 1 warning (IRT and Best-LR
are fitted in the same job at max_iter 1000, C = 1, so the log does not say which). **Remedy, pre-specified before any
scoring:** both baselines are re-fitted on every world fold that warned with max_iter 5000 (same encoding, C, rows and
folds; `preflight2.py --refit-lr <world> --fold <f>`), the iteration count of each fit is recorded as an integrity field
(`n_iter`, `converged` = n_iter < 5000), and the scorer reads the max_iter-5000 fits; the max_iter-1000 fits are
reported beside, disclosed. A fit that still hits 5000 is recorded as not converged and scored as it is, disclosed;
nothing is ever re-fitted after any sealed value is read. The real bridge06 baselines are flight 1's stored harness
fits (Gervet's max_iter 1000; flight 1 disclosed that its Best-LR fits at C >= 1 did not converge), kept unchanged so
H1-H3 reproduce flight 1's harness record exactly.

*Remedy run (6 Nov 10:05-10:13 UTC, before any sealed value was read; integrity only):* on all 8 world folds the
max_iter-5000 re-fits converged: IRT in 50-71 iterations, Best-LR in 1,467-2,184. So Best-LR was the fit that warned
at max_iter 1000. Sealed as `world-<w>-f<f>-lr5000.npz`; the scorer reads these.

## 4. Criteria (re-stated from flight 1's registration with Amendment 1, a separate study, thresholds unchanged)

The re-flight registers exactly these endpoints, unchanged, on half A; the pre-flight computes them on spent bridge06
for the bundle with flight 1's own functions (`next_answer_verdict`, `retention_on`, `retention_steps`,
`prediction_region`, `dry_flight.false_mastery`, `calib`, `learner_boot` with 200 learner resamples, seed 3).

- **Harness (H1-H3):** IRT pooled AUC (all rows) in [.739, .759], Best-LR in [.793, .813], Best-LR - IRT > 0, the
  `correct in {0,1}` filter drops no row. In the pre-flight these are the stored flight-1 harness predictions, so H1-H3
  must reproduce flight 1's harness record (Best-LR .8033, IRT .7432) exactly.
- **N1:** the lower 95% CI bound of E3 - Best-LR (AUC, U) is >= -.02 (signed).
- **N2:** the lower CI bound of E3 - IRT (AUC, U) is > 0.
- **N3:** E3's ECE (10 equal-width bins) <= .02 **and** recalibration slope in [.9, 1.1], on **all rows**, exactly as
  flight 1 registered; E3 is calibrated on all rows, as in flight 1. The same ECE and slope on U (and U-strict) are
  reported beside, not judged. Moving N3 or the calibration set to U after flight 1 failed N3 would be target-shifting
  (change C1, s11).
- Strings: `NEXT ANSWERS: PASS` / `NEXT ANSWERS: FAIL: <clauses>` (U-strict disclosed if it differs).
- **Validity:** a calibration that fails, or clips > .10 of a fold's test answers, makes the run `NOT A VALID E3 RUN`.
- **Retention (secondary), statistic version 2** (flight 1's floor version 2: v3's strata crossed with the opportunity
  bins 0-2, 3-9, 10-29, 30+): gap rows 1-28 days after the learner's previous row on the combination, same-session rows
  under 1 hour; T = learner-weighted mean of D_u on U, learner-bootstrap CI. Floor first (flight 1's six worlds, and
  `E3_null_pass`: every null CI covers 0 and |mean| <= .01 **for the bundle's E3**, rerun on the null floor worlds after
  the amendment). Readings `MISSES SHORT-GAP FORGETTING` / `OVER-PREDICTS FORGETTING` / `NO SHORT-GAP CONTRAST
  DETECTED`; corpus clause (Best-LR must miss, else `RETENTION UNINFORMATIVE`); `RETENTION: PASS` when E3's CI covers 0,
  lies within [-.03, +.03] and E3 - Best-LR's paired CI lies above 0; else `RETENTION: FAIL: <reading, T, CI>`.
- **False mastery (F1, F2):** claim when P(s^ > logit .80) >= .95; excess = false-mastery rate minus mean (1 - P) on
  the claimed rows; the excess's CI upper bound <= +.05 over all claims and in slow and fast learners (neither cell
  under 30 claims), on all rows. `FALSE MASTERY WITHIN TOLERANCE` or `FALSE MASTERY OUT OF TOLERANCE OR TOO FEW`.
  The claim reads the **knowledge state** (`E3_mast`: P(s^ > logit .80) from the filter's state before the gap offset),
  because the claim is about mastery; with the gap term included, the same F1/F2 on the gap-offset predictive
  (`E3_mast_h`) are reported beside, not judged (change C3, s11).
- **Watch rows (simulator):** V8E4_PF2_value_direct (band [[sealed], [sealed]]) and P7_level_ratio (band [[sealed], [sealed]],
  report-only, hazy): each printed per seed with its mean, between-seed SD and distance from the edge in SDs, for `pf2`
  beside `ov1b`.

## 5. Pre-flight verdict rule (what counts as GO for the re-flight; written before any run)

The pre-flight is **GO** only when every clause holds:

- **I (integrity, readable):** every real fold valid; every baseline fit the scorer reads converged or was re-fitted
  under the remedy below (s3.3); the `ref` arm equals sparse-item-pooling's `eb1.0` bit for bit
  on all 5 folds (a difference stops the pre-flight at the harness level: NOT READ: INTEGRITY); every world fold finite;
  sim identity 0 differing non-IAFM statistics on every seed; the manifest's hashes unchanged at scoring.
- **S (simulator):** the spent-seed GO pass reads GO under, **or** GO-advisory whose only margin shortfall is
  V8E4_PF2_value_direct with `pf2`'s seed-0-4 mean within ±.010 of `ov1b`'s (accepted disclosure: the margin
  shortfall is the base's own); no vetoing harm; I1 (every job line carries the exact flag). Then counted seeds 77-81
  (after the review): the counted rows keeps pass as `score.py`'s counted rule states, no vetoing harm.
- **R1 (bundle on spent bridge06, development reading):** `NEXT ANSWERS: PASS` (N1, N2, N3).
- **R2:** `FALSE MASTERY WITHIN TOLERANCE`.
- **R3 (the gap term does no harm, PROCESS 40; NOT APPLICABLE when the term is not included):** in every stratum of s2.1 with at least 2,000 U test rows, the
  bundle's U AUC is at least the `ref` arm's minus .002, and its recalibration slope moves away from 1 by no more than
  .05.
- **R4 (retention; two cases, change C2, s11):** in both cases the retention floor's `E3_null_pass` holds for the
  E3 that flies (s4).
  - **Gap term included** (`Gap floor: PASS`): retention **gates**. The bundle on spent bridge06 must read
    `RETENTION: PASS` (s4: E3's CI on U covers 0 and lies within [-.03, +.03], and E3 - Best-LR's paired CI lies above
    0; the corpus clause must hold, so `RETENTION UNINFORMATIVE` is not a pass). Retention is the term's purpose and
    flight 1 missed it.
  - **Bundle flies without the term** (`Gap floor: FAIL`): the retention reading is **reported, not a GO condition**;
    the re-flight pre-states its retention prediction from it (as flight 1 pre-stated a FAIL), written into the
    re-flight's registration before half A is opened.
- **W1 (worlds, pooling):** on all four worlds, the `ref` (and the bundle) E3 - Best-LR AUC on test rows of items with
  < 30 training rows is >= -.02 (point; the oracle - Best-LR gap printed beside), and the share of each world's own
  E3-off gap the pooling closes is printed (no E3-off arm is run here; the stored spread-.62 rehearsal is cited).
- **W2 (worlds, gap term; NOT APPLICABLE when the term is not included):** on B1-null and H1-null the gap term's dose rule (its v2 clause (a)) does not fire and |T
  bundle - T ref| <= .005; on B1-gap and H1-gap the bundle removes the contrast relative to the oracle (|T_bundle -
  T_oracle| <= .5 |T_ref - T_oracle|, T_oracle from residuals y - p_true; the e3-gap-term floor's reference).

**Verdict strings (pre-stated):**
- `BUNDLE PRE-FLIGHT: NOT READ: INTEGRITY` when clause I fails;
- `BUNDLE PRE-FLIGHT: GO` when I, S, R1-R4, W1 and W2 all hold: the re-flight on Algebra I 2006-07 half A may be
  registered (its registration and review are their own steps; nothing of half A is opened by this verdict);
- `BUNDLE PRE-FLIGHT: NO-GO: <failed clauses>` otherwise. A NO-GO sends the failed clause down the miss ladder
  (PLAYBOOK §1) on spent data; Algebra I 2006-07 stays untouched.

Beside the verdict, reported and not judged: everything in s2.1's strata for `ref` and the bundle and Best-LR (AUC,
recalibration slope, ECE, mean prediction and observation, E3 - Best-LR with the learner bootstrap); E0/E1/E2;
U-strict and all-rows readings; the forgetting-curve sensitivity (`none`, `fast`) of the bundle, if computed (rented);
the gap term's fitted step and dose per fold.

## 6. Priors (recorded before any run, `out/ledger/prior-preflight2.json`)

Integrity (readable): `ref` equals `eb1.0` on all folds .85; every fold valid .97; sim identity 0 on all seeds .85.
Sealed components: S clean GO .25, GO-advisory on V8E4_PF2 only within .010 of base .55, NO-GO .20; R1 N1 .85, N2 .97,
N3 .70; R2 .80; R3 .75; W1 .70; W2 .55; floor E3_null_pass with the bundle .70. Verdict: GO .30, NO-GO .62, NOT READ:
INTEGRITY .08. Disclosure: pooling alone (`ref` minus nothing) was read on spent bridge06 by (N1 lower CI -.0020,
slope .943, ECE .013, development) and (sparse slope .872); `f1occ-nocarry` seeds 0-4 were read by
the gap-term study's assist17 results and exploratory bridge06 all-rows fits exist (not read by this
worker). **Added with the s1.4 fill (~10:00 UTC):** to fill the slot this worker read decision, which quotes
the gap-term study's bridge06 development results with pooling (T(U) -.058 to -.010, U AUC +.0011, no stratum
harmed, a post-hoc floor at the observed size detecting the dose) and (assist17 re-attempts). The priors above
were recorded before that read and are not changed. No value of any run named here has been read.

## 7. The re-flight corpus split (Algebra I 2006-07 into halves A and B; PROCESS 39 (4))

`reflight_split.py`, version 1, frozen with this file: `half(id) = A` if the first byte of sha256(SALT + NUL + id) is
even, else B, on the `Anon Student Id` string exactly as stored, SALT `lda-wholemodel-reflight-kddcup2010-
algebra_2006_2007-v1`. Learner-level (all a learner's rows go with the learner), so the halves are independent samples of
learners. **Half A: the re-flight. Half B: untouched, a later flight.** Written from metadata only: the module opens no
file. Procedure at the re-flight, after its own registration is reviewed: fetch, byte count and MD5, register in
data/data-sources.json; header check; stream only field 2 (`cut -f2`), so no outcome byte reaches Python; `--assign`
prints learners and rows per half (structure, committed); the re-flight's loader drops half B's rows before any outcome
column is parsed. Self-test: deterministic, balanced on 20,000 synthetic ids (9,920 A), golden values printed.

## 8. Compute (written before any run)

Here, at most 3 cores (the e3-gap-term study holds one): `--gen-worlds` (one process), then `--real 0..4 --arm ref` (5
calibrations) and `--world <w> --fold 0,1` (8 calibrations + 16 logistic fits), two at a time, beside the simulator's
five full-size `pf2` runs one at a time. After the amendment (rented, PROCESS 35 if it is 40+ runs): the bundle arm on
5 real folds and 8 world folds, its forgetting-curve sensitivity (10), and the bundle's E3 on flight 1's three null
floor worlds (15); counted simulator seeds 77-81 (5).

## 9. Review before the seal opens

An independent reviewer (PROCESS 36: a blind brief carrying this file, `preflight2.py`, `reflight_split.py`, flight 1's
registration section and the gap-term README's rule, and no ledger, decision id or trace) checks: that the criteria
in s4 equal flight 1's registered thresholds; the verdict rule's clauses and their thresholds; the seal (s3); the
world design (s2.2) and the H worlds' metadata-only basis; the split rule (s7). Its verdict goes in
`reviews/2026-11-06-bundle-preflight-registration-review.md`. This draft is not marked reviewed.

## 10. Open questions for the main session and the reviewer (answered 6 Nov ~10:30 UTC by the main session; see s11)

1. **Calibration set.** Flight 1 judges N3 on all rows, the set E3 is trained on (hint-first rows wrong). 
   says flight models should be calibrated on unassisted answers or the calibration gate fails for a scoring reason, and
   the gap-term study's Addendum 2 found that a term fitted on U rows learns E3's all-rows calibration difference. Keep
   N3 on all rows (as registered here, unchanged from flight 1), or move the bundle's calibration and N3 to U? Moving it
   changes the model and the gate, so it must be decided before the amendment.
2. **Retention as a GO condition.** Drafted as reported, not gating (R4 gates only the floor), because the re-flight can
   fly with a pre-stated retention FAIL. If the gap term is meant to fix flight 1's retention miss, should the pre-flight
   require `RETENTION: PASS` on spent bridge06?
3. **The mastery claim under the gap term:** knowledge state (`E3_mast`) or offset predictive (`E3_mast_h`)? Both are
   computed; the amendment chooses.
4. **H-world shape.** One third of bridge06's learners is an inference from bytes alone. Is a structure-only count of
   half A (learners, rows, items per learner; no outcome) acceptable as a pre-flight input before its outcomes are
   opened, or does PROCESS 39 count a structure read as a read of the file (semisynth's default)?
5. **Counted seeds 77-81** are proposed, not yet reserved in a working note not in this repository (reserve them with the review). *Answered: C5.*
[sealed] **Watch rows:** P7_level_ratio is report-only and already out of band (z [sealed]): reported only, never gating.

## 11. Changes to this draft before review (dated; the draft is unreviewed, so edited in place)

- **6 Nov ~10:00 UTC (C0):** s1.4's PENDING slot filled with `step+dose@all`, conditional on the gap term's own floor
; seal requires `Gap floor: PASS|FAIL` with the matching form; assist17 first attempts reported separately
. (Committed with the sealed runs.)
- **6 Nov ~10:30 UTC, the main session's answers to s10 (C1-C6).** None of these changes a sealed run (they change
  reading rules only, PROCESS 38: the sealed runs stand); no sealed value had been read when they were written.
  - **C1 (Q1):** N3 and E3's calibration stay on **all rows**, exactly as flight 1 registered; U-row ECE and slope are
    reported beside, not gating (s4). Changing a criterion after it failed is target-shifting.
  - **C2 (Q2):** retention **gates** the pre-flight when the gap term is included (`RETENTION: PASS` on spent bridge06
    required); when the bundle flies without the term it stays reported only (s5 R4, both cases). No uncontaminated
    prior can be recorded for the new gating clause: this worker read bridge06 development T before this change
    (s6). The verdict prior of s6 (GO .30) was recorded when retention did not gate and is left unchanged, disclosed.
  - **C3 (Q3):** false mastery reads the knowledge state (`E3_mast`); the gap-offset predictive (`E3_mast_h`) is
    reported beside, not gating (s1.4, s4).
  - **C4 (Q4):** a structure-only count of half A (learner ids and row counts through `cut` on the learner column, no
    outcome byte) is allowed as a pre-flight input under PROCESS 39, with what was read recorded. **What was read so
    far: nothing.** A HEAD request for the file's Drive id (1sxg7igRIy5jbw2cRDlni_hbrpGkwKBK1) on 6 Nov ~10:30 UTC was
    redirected to a Google sign-in page (no content transferred), the state data/ATLAS.md records for the KDD files
    since 5 Nov evening; David has to re-open link sharing. When it is open: fetch to the working copy, check bytes
    (546,631,752) and MD5, register `kddcup2010-algebra0607` in data/data-sources.json in that commit, check the header
    names field 2 `Anon Student Id`, then `cut -f2 | reflight_split.py --assign`; the record committed is learners and
    rows per half (and, if the H worlds are re-shaped from it, rows per learner within half A), nothing else. Until then
    the H worlds stay the byte-ratio bracket of s2.2.
  - **C5 (Q5):** counted seeds 77-81 reserved in a working note not in this repository for this pre-flight, unread.
  - **C6 (Q6):** the Best-LR/IRT convergence warning is an integrity field, and its remedy (re-fit at max_iter 5000
    before scoring, disclosed; never after reading) is pre-specified in s3.3.


## Amendment 1

Written 6 Nov 2026 (~11:00 UTC) after the independent review (`reviews/2026-11-06-bundle-preflight-registration-review.md`,
APPROVED WITH CONDITIONS, no blocking findings), before any sealed value was read. It amends s1.4, s3, s4 and s5; the
text above is left as reviewed, and where they differ this amendment governs. Code: `preflight2.py` (runner, gates,
seal) and the new `score_preflight2.py` (the full scorer), in an earlier commit (the state of both files at that commit; earlier parts reached the branch in auto-commits). No sealed run is discarded: every change
is a reading rule, a disclosure, a gate or code written before reading (PROCESS 38).

### A1.1 The gap-term branch is found, not chosen (M1; condition 1)

- s1.4's "fails, is not read, or has not reported when the seal would otherwise open" is **deleted**. There is no
  default branch. Until the gap floor's registered verdict exists, run-open and read-open are shut, and nothing about the
  bundle runs or is read. The no-term branch opens only on a recorded floor FAIL.
- **The floor's verdict is read from its file, at a commit.** The authoritative line has the form `Gap floor: PASS at
  <commit> ...` or `Gap floor: FAIL at <commit> ...`, followed in the same amendment by `Gap term form: step+dose@all`
  (PASS) or `Gap term form: none` (FAIL). `preflight2.floor_verdict_at(<commit>)` reads
  `a separate study` **as committed at <commit>** (`git show`), requires `<commit>` to
  descend from the floor's registration in an earlier commit (Addendum 4), and computes the outcome from the file's per-corpus
  strings: PASS when both `assist17` and `bridge06` read exactly `FLOOR PASSES` (all five folds of both spent
  corpora); FAIL when both are present and either begins `FLOOR FAILS`; anything else (missing file, missing corpus, an
  unrecognised string) refuses. The amendment's word must equal the computed one. The amendment quotes the two strings
  verbatim beside the line.
- **One authoritative line.** Exactly one `Gap floor:` line may appear across all amendments; two refuse (a correction
  is made by a new registration amendment only after the first is withdrawn by a recorded decision, which this gate
  does not automate). The `Review conditions met:` line read is the **last** one, and it must list every condition 1-9
  of the review exactly once, each with a commit that exists (`preflight2.conditions_ok`).
- Mutation checks, run on temporary copies before this commit (printed in this session): no amendment; conditions with
  9 missing; a non-existent commit; a floor line at a commit without the floor file; a floor line at a commit not
  descending from an earlier commit; PASS line against a FAIL file and the reverse; form `none` with PASS; two floor lines; a
  floor line without a commit; a NOT APPROVED review: each refuses with its reason; a consistent PASS opens.

### A1.2 What is already known, and what a GO certifies (M2; m1; m10; condition 2)

Clause by clause, what has been read before the seal opens (by this worker, the development studies or decisions it
cites) and what is genuinely unread:

| clause | already known | unread |
|---|---|---|
| I | ref = eb1.0 bitwise 5/5; folds valid; sim identity 0; world baselines converged at 5000 (all read as integrity) | manifest re-hash at read time |
| H1-H3 | hold by construction (flight 1's stored harness) | none: an integrity check, not a test (m1) |
| R1 for `ref` | known pass (N1 lower CI -.0020, slope .943, ECE .013, development; pooling setting chosen on bridge06), so in-sample | U-strict reading |
| R1-R3 for the bundle | in part: quotes the term's bridge06 U AUC (+.0011), "no stratum harmed" and T(U) -.058 to -.010, from the gap study's development fits with pooling | the bundle's all-rows N3 and retention on all rows; R2 for the bundle |
| R2 for `ref` | did not report false mastery: unread | yes |
| R4 floor (E3_null_pass) | unread for both arms (pooling and the term change E3 on the null worlds) | yes |
| S spent seeds 0-4 | every non-IAFM row is known (identical to f1occ-nocarry, read by), V8E4_PF2_value_direct included | IAFM rows under the exact fit |
| S counted seeds 77-81 | nothing | yes |
| W1, W2 | nothing (the worlds were drawn 6 Nov; no world value read) | yes |
| M7, strata, sensitivity | not read | yes |

**So a GO certifies the pipeline end to end (I, H1-H3) plus the unread clauses (R2, R4's floor, the bundle's all-rows
readings, W1, W2, the counted S), and is not evidence that the bundle works on bridge06.** The re-flight's registration
may not cite R1-R4 on bridge06 as out-of-sample evidence, nor set its priors from them as if they were. The component
priors for R1, R3 and S in `out/ledger/prior-preflight2.json` were set with development values known; the
prior-versus-outcome log scores them as not forecasts (`known_before: true` beside them; m10), and the GO prior (.30)
predates C2 and the s1.4 fill, as disclosed in s6 and s11.

**S is the counted seeds, under the ordinary counted rule, with no carve-out.** The s5 clause "or GO-advisory whose
only margin shortfall is V8E4_PF2_value_direct with pf2's mean within ±.010 of ov1b's" is **deleted**: it was written
with that row's value in view, which PLAYBOOK §4.4 forbids. S now reads: **on counted seeds 77-81, flight 1's
pre-flight counted rule (`score_flight1.SPEC`, the counted rows and gated calibration rows, the gated harm rule)
with candidate `pf2` and base `ov1b-base` (world defaults with every harness flag including the exact iAFM fit), overlay
1b's overlay applied, reads its adopted label with no vetoing harm** (`score_preflight2.sim_reading`; zero and matched
arms are not run, a stated departure from flight 1's pre-flight, which had them). A GO-advisory anywhere in S returns
to triage (PLAYBOOK 5e); it is not accepted. The spent-seed pass (seeds 0-4) is **reported only**, with the watch rows,
because every value in it outside IAFM_* is already known (above). The counted seeds may therefore be computed sealed
from run-open (PROCESS 38 "independent review -> counted seeds"), because a failed spent-seed GO, the reason PROCESS 38
keeps spent GO before counted seeds, cannot occur unseen here: the spent pass's rows are known. Disclosed as a departure.

### A1.3 Retention on U and on all rows (M3; condition 3)

On the PASS branch, R4 requires `FLIGHT 1 RETENTION: PASS` exactly as flight 1's Amendment 1 C1-C3 give it: the floor
strings (Best-LR's floor, version 2, and E3's null floor, C2), then steps 2-4 on U, then steps 2-4 on all rows; the
first string that applies wins and names its set. Every reading is reported on both sets. The re-flight's retention
endpoint is the same rule. (`score_preflight2.real_reading` follows `flight1_bridge06.analyse`'s retention block
call for call.) On the FAIL branch both sets are reported and E3's null floor still gates.

### A1.4 Validity (M4; condition 4)

Flight 1's C7 is restored in full: a run is `NOT A VALID E3 RUN` if, on any fold, the calibration or the filter raises
an error, the estimator's own convergence report says it did not converge, more than 10% of the fold's test answers
are clipped, or any prediction is not finite. The estimator's only convergence report is the gap term's optimiser
(`gap_fit.passes[*].converged`); **chosen now: a gap-term pass with `converged` false makes the run invalid** (not
"reported and disclosed"). Both fields (`error`, `gap_converged`, with `gap_iterations`) are integrity fields of every
fold from now on (`preflight2.run_e3`). An invalid run is recorded, not retried. Then N1-N3 are not judged, and
retention and false mastery are reported only (C7).

### A1.5 Clause I and the baselines (M5; m4; condition 5)

Clause I's baseline wording is replaced. **World folds:** both baselines must converge at max_iter 5000 (s3.3); a fit
that still does not converge is an integrity failure (the remedy is spent). **Real folds:** the baselines are flight 1's
stored harness fits, exempt by name from the convergence requirement (Gervet's max_iter 1000; flight 1 disclosed that
its Best-LR fits at C >= 1 did not converge), kept so H1-H3 reproduce flight 1's harness record. An absent
`equals_pool_dev_eb1.0_bitwise` key fails I (m4). The re-flight pre-states which Best-LR fit N1 is judged against
(review answer 2) and prints the other beside it.

### A1.6 The re-flight's harness and loader (M6; condition 6)

(a) The re-flight's harness check is **not** flight 1's H1: H1's bands are Gervet et al.'s bridge06 values and no
published reference for Algebra I 2006-07 is named here. The re-flight's registration replaces H1 with H2 (Best-LR -
IRT > 0) and H3 (the filter drops no row), plus a reproduction criterion fixed in that registration before half A is
opened (for example, the same harness code reproducing flight 1's bridge06 AUCs to 1e-9 on the rehearsal in (b)).
(b) **A condition of the re-flight's registration, not of this GO:** before half A is opened, the re-flight's exact
loader and harness job run on the spent bridge06 raw file with a learner split applied the same way (`reflight_split`'s
rule with a bridge06-specific salt), dropping one half before any outcome column is parsed; it must reproduce flight
1's cached rows for the kept half and produce the baseline AUCs through the new code path. **This GO does not license
the re-flight without it**; the GO string is printed with that sentence.

### A1.7 N1 at half A's size (M7; condition 9)

Reported, not gating: `score_preflight2.n1_width_at` prints N1's 95% CI half-width for the flying E3 at the H world's
learner count (396), from five seeded bridge06 learner subsets of that size with flight 1's bootstrap (200, seed 3),
and each world's E3 - Best-LR CI half-width. The re-flight states its N1 prior and prediction with that margin.

### A1.8 W2 defined (M8; condition 7)

- **T_oracle** is T computed with residuals y - `p`, where `p` is the world's TRUE success probability **including the
  planted offset**. The world file's key `p_noforget` (the same world without the offset) is never the oracle; its
  comment in `preflight2.gen_worlds` is corrected (the key name stays, because the file is sealed and hashed).
- **Clause (a), quoted** from a separate study (rule v2, Addendum 4): "the dose fires when mean log
  loss on return rows, ctrlA+pool minus gapA+pool, is at least .0005 nats with its learner-bootstrap 95% CI (200, seed
  3) above 0." Here ctrlA+pool is the `ctrl` arm (the same term fitted and applied on gaps deranged among return rows,
  `gap_dev.derange_gaps`, separately in training and test rows, seed 1000 x world seed + fold) and gapA+pool is the
  `bundle` arm; computed by `gap_dev.dose_rule` (its `a_holds`), on each world's test rows of folds 0 and 1 with a gap
  of 1 hour or more.
- **The sign check.** On B1-gap and H1-gap, T_ref < 0 must hold; otherwise W2 reads `W2 NOT READ: T_ref >= 0` and, since
  a NOT READ clause certifies nothing, W2 does not hold.
- W2 on the null worlds: the dose does not fire and |T_bundle - T_ref| <= .005. On the gap worlds: |T_bundle - T_oracle|
  <= .5 |T_ref - T_oracle|. T is statistic version 2 on all of the world's test rows (worlds have no help rows).

### A1.9 The scorer, run-open and read-open, manifests, pins, run once (M9; condition 8)

- **The full scorer is written**: `score_preflight2.py` computes everything in s4/s5 as amended by flight 1's own
  functions, plus the bundle-arm, control-arm and null-floor jobs in `preflight2.py`. Its real-data path was
  self-tested on flight 1's own stored E3 (`--selftest-flight1`): see A1.11.
- **Two gates.** RUN-OPEN (`preflight2.run_open`): review approved, conditions line verified, gap floor verified. It
  lets the `bundle` and `ctrl` arms run sealed, and the counted simulator seeds. READ-OPEN (`preflight2.read_open`):
  run-open, plus every manifest the branch needs (`MANIFEST.json` frozen, `MANIFEST-ref2.json`, `MANIFEST-counted.json`,
  and on PASS `MANIFEST-bundle.json`) committed unchanged and every sealed file re-hashing to its entry, plus the
  independent code check (below). Only read-open lets the scorer open a sealed file (`score_preflight2._sealed`).
- **Manifests are append-only.** `preflight2.py --manifest <name>` refuses to overwrite and refuses an incomplete set.
  `MANIFEST.json` was rewritten twice before the review (after the first runs and after the re-fits); its committed
  version at an earlier commit is frozen from now on.
- **Pinned hashes.** The scorer refuses unless `reviews/2026-11-06-preflight2-code-check.md`, written by an agent with
  no part in this work, has a line `Verdict: CODE CHECKED` and a line `sha256 <path> <hash>` for every file in
  `preflight2.PINNED` (preflight2.py, score_preflight2.py, estimator.py, gstate.py, score.py, score_flight1.py,
  score_overlay1b.py, flight1_bridge06.py, dry_flight.py, retention_v2.py, gap_dev.py), each equal to the file's hash at
  reading. A change to any of them after the check needs a new check.
- **Run once.** Each job refuses if its sealed output (or, for an invalid run, its integrity record) exists, and logs
  every attempt in `out/preflight2-integrity/attempts.ndjson`. A crash with no output may be fixed and re-run (flight 1's
  C5); an invalid run under C7 is final; any other change after a sealed value is read is a deviation reported beside the
  first output, and the verdict comes from the first. The scorer writes its result once and refuses if it exists.

### A1.10 The minors (condition 9)

- **m1:** H1-H3, the bitwise check and N2 are printed under integrity (`integrity_checks_not_tests`), not as tests.
- **m2:** answered: W1 and W2 are recovery checks of correctly specified effects (item b around component b; a step plus
  a dose from 1 h), and the worlds have no help rows, so an `@all` term's all-rows versus U behaviour is not rehearsed;
  said with their results. The extra report-only world with bridge06's hint-first mask is **not run** (compute; the
  bundle on real bridge06 reports U and all rows, which is where that behaviour shows).
- **m3:** R3 and W2 NOT APPLICABLE (FAIL branch) count as holding for GO (`score_preflight2.verdict`).
- **m4:** an absent bitwise key fails I (A1.5).
- **m5:** the forgetting-curve sensitivity (`none`, `fast`) is a required report for the arm that flies: the ref arm's
  ten fits run now (sealed, `MANIFEST-ref2.json`), the bundle's on PASS (`MANIFEST-bundle.json`); flight 1's reading
  rule is applied (AUC spread .005, Brier .002, on U).
- **m6:** a lost sealed scratch file fails read-open. Recovery: a deterministic rerun of the same job (same code at the
  pinned hashes, same seeds) must hash-equal its manifest entry, and then stands; otherwise it is a disclosed rerun,
  recorded by a new amendment before reading, and the reading says so.
- **m7:** `sim_identity` now records counts only (the earlier record had `differ_sections: []` on every seed, so nothing
  leaked).
- **m8:** `reflight_split.py`: (a) the golden values and the synthetic-id count are asserted; (b) `--assign` skips the
  `Anon Student Id` header line; (c) the docstring now allows the structure-only count (C4) and says it never re-shapes
  the sealed H worlds (a re-draw would be an extra, report-only rehearsal). The rule itself (version 1, SALT) is
  unchanged.
- **m9:** the "~1.21M rows, a third of bridge06" bracket is a guess, not an estimate; the C4 count, once Drive sharing
  is re-opened, is the number to quote.
- **m10:** A1.2.

### A1.11 Checks run before this amendment's commit (no sealed value read)

- `score_preflight2.py --selftest-flight1`: **PASS.** On flight 1's own stored E3 (accept-, flight 1's floor-est null worlds and sensitivity fits), the scorer's real-data path reproduces flight 1's recorded strings exactly: `FLIGHT 1 NEXT ANSWERS: FAIL: N1, N3`; E3 - Best-LR on U -.020236 (equal to 1e-12); `FLIGHT 1 RETENTION: FAIL: MISSES SHORT-GAP FORGETTING, T -0.058 [-0.064, -0.052], E3 - Best-LR -0.001 [-0.002, +0.000] (U)`; `FALSE MASTERY WITHIN TOLERANCE`. These are flight 1's published-in-repo results, already read; no pre-flight output was opened.
- `score_preflight2.py --rehearse-sim`: the simulator path S on spent, already-read arms (`ov1b` against `ov1b-base`, seeds 0-4, self-concept runs of f1occ): it runs end to end and reads flight 1's pre-flight PASS label. This found one gap before any reading: flight 1's pre-flight rule reads the candidate's self-concept runs (RE2's calibration row), so the job lists now include `explore_selfconcept.py` for `pf2` on spent seeds 0-4 (sealed, running now, `MANIFEST-ref2.json`) and on counted seeds 77-81 (`MANIFEST-counted.json`).
- Gate mutation checks: A1.1.
- `reflight_split.py --selftest` and a header-line test: pass.
- Jobs started 6 Nov ~10:40 UTC, sealed, gap-independent: the ref arm on flight 1's three null floor worlds (15) and its
  forgetting-curve sensitivity (10); `MANIFEST-ref2.json` is written when they finish.

Conditions 1, 4, 5, 7 and 8 are met in code at an earlier commit (and stated above); conditions 2, 3, 6 and 9 are met by this
amendment's text with the code at an earlier commit (A1.2, A1.3, A1.6, A1.7, A1.10). Still to come before read-open, by
construction of the gates: the gap floor's verdict (an Amendment 2 with the single `Gap floor:` line), the manifests,
and the independent code check with its pinned hashes.

Review conditions met: 1; 2; 3; 4; 5; 6; 7; 8; 9 

## Amendment 2

Written 6 Nov 2026 (~11:30 UTC), before any sealed value was read. It records the gap term's floor verdict (decision
) and the branch that follows from it. Nothing else changes.

Gap floor: PASS at an earlier commit (a separate study as committed at an earlier commit; results in an earlier commit; registered in Addendum 4 at an earlier commit)
Gap term form: step+dose@all

Both floor strings are quoted verbatim from that file's `floor` block, read with `git show:...`:
`assist17`: "FLOOR PASSES"; `bridge06`: "FLOOR PASSES" (all four clauses F1-F4 on each corpus). The study's registered
dose verdict is `GAP DOSE ON bridge06 ONLY`. `preflight2.floor_verdict_at("")` computes PASS from the same
file, so run-open's check agrees with this line.

**So the bundle is parts 1-4 with `gap_term="step+dose@all"`.** R3 and W2 apply, and retention gates (A1.3).

**The gap study's caution.** On assist17 a planted step is absorbed by the dose ramps, so a fitted step size there is
not read on its own. This pre-flight reads no assist17 rows, so the caution does not touch any clause here. The same
identification limit could apply on bridge06 (the step and the first ramps share the 1 h to 1 d range). So the fitted
step and the g(d) values per fold are **reported only, never read alone or used to gate**. R3, R4 and W2 read the
bundle's predictions (AUC, calibration slope, T, the dose rule's clause (a) against the control), not the step's size.
The H1-gap and B1-gap worlds plant both a step (.2) and a dose (.1), so W2 tests the combined offset, which is what the
term's predictions carry.

**Disclosure (6 Nov ~12:10 UTC): one sealed file was partly read.** While diagnosing a read-open refusal, this worker
printed the first 300 bytes of the sealed fitted-meta file `real-ref-f0.json` (ref arm, bridge06 fold 0). Those bytes
hold the calibration time (498 s), beta (.240), the pooling widths tau_b (.690) and tau_la (.427), and two rows of the
pooling fixed-point trace. They are fitted parameters, not any statistic a clause reads: no AUC, calibration, T, false
mastery, stratum or world value. already quotes tau_b about .69 for this arm. No clause or threshold changes
because of it. The cause of the refusal: the shell ran without `PF2_SCRATCH`, so the gate looked in the default scratch
path. With the session's scratch variables set, every entry of `MANIFEST.json` re-hashes equal. From now on, sealed
files are checked only through `preflight2.py` and by hash, and never with `head` or `cat`.

## Amendment 3

Written 6 Nov 2026 (~14:40 UTC), before any sealed value was read. This is a compute record and one code correction.
It changes no rule, threshold or verdict string.

- **Run after run-open, sealed** (Amendment 2):
  - All 46 bundle-side fits ran on 3 local cores, 12:30-14:35 UTC: the bundle arm on 5 real folds, its `none` and
    `fast` sensitivity (10), the bundle's E3 on flight 1's three null floor worlds (15), and the world `bundle` and
    `ctrl` arms (16).
  - Every one is valid under C7. No error was raised, every gap-term pass converged, and the largest clipped share was
    .060. The outputs are listed in `MANIFEST-bundle.json`.
- **Why the fits stayed local:** they could not go to rented machines. Their per-row predictions on a DataShop corpus
  could leave a droplet only through git, which the data rule forbids, and the seal needs them here.
- **Counted simulator seeds 77-81** (pf2 and ov1b-base) ran on two rented s-8vcpu-16gb droplets.
  - Both self-checks agree with the reference: 0 statistics differ, largest relative difference 1.4e-14, CPU
    DO-Regular.
  - The 10 outputs were copied into `out/sealed/preflight2/counted/` with `git show`, unread. The branch heads are
    recorded in `out/preflight2-integrity/counted-provenance.json`.
  - The droplets were reaped and `status` lists none. The cost was about $0.15.
  - The pf2 self-concept runs for seeds 77-81 ran here. They are listed in `MANIFEST-counted.json`.
  - `rent.py` now sizes its shard workers with `nproc --all`. Plain `nproc` reports 1 under OMP_NUM_THREADS=1.
- **PINNED correction:** `gstate.py` lives at `a separate study`, not in the whole-model
  folder. The pin list in `preflight2.py` is corrected to that path. The list is used only by read-open, so no job's
  behaviour depends on it. Jobs that started after the edit loaded the corrected file; their code is otherwise the same.
- The bundle fits started before `MANIFEST-ref2.json` was committed. That does not matter for the seal, because each
  manifest lists its own set.

## Amendment 4

Written 6 Nov 2026 (~16:00 UTC), before any sealed value was read. It records the fixes for the first independent code
check (`reviews/2026-11-06-preflight2-code-check.md`, `Verdict: NOT CHECKED`, blocking finding B1). The fixes make the
scorer compute the rule as reviewed, so no rule, threshold, verdict string or sealed run changes, and the sealed runs
stand (PROCESS 38). The code is in an earlier commit (`preflight2.py`, `score_preflight2.py` and
`out/preflight2-integrity/world-hashes.json`; the auto-commit carried them).

- **B1 (fixed):** R3's strata now include `U (all)` (the whole U set) and `U-strict`, as s2.1 lists them. Each stratum
  is intersected with U, as before. There are 20 strata now, where there were 18.
- **M1 (fixed):** the scorer computes clause I first, from readable records only.
  - It opens the result file exclusively before that.
  - On any integrity failure it writes `NOT READ: INTEGRITY`, with every clause recorded as None and the failures
    listed, and returns. No sealed file is opened.
- **M2 (fixed):** clause I now covers every E3 fit of the branch, as `preflight2.expected` lists them: ref and bundle
  real folds, the sensitivity fits, the null floors, and the world ref, bundle and ctrl arms.
  - Each needs an integrity record that is valid under C7: finite, clipped share at most .10, no error, and every
    gap-term pass converged.
  - A missing record fails.
  - Mutation check: an unconverged bundle fold, a non-finite ctrl world arm and a deleted floor record each fail I.
    On the real records, I is empty on both branches.
- **M3 (fixed):** clause I now also requires two harness checks.
  - The MD5 of `rows-main.npz` must equal flight 1's `rows.json` record.
  - Flight 1's harness record must read `HARNESS PASS` with H3, and the stored IRT and Best-LR predictions must
    reproduce its pooled all-row AUCs to 1e-12.
  - Both checks hold now. They read flight 1's spent, published data only.
- **M4 (fixed):** before a sealed simulator output or self-concept file is copied into `out/` for `score.run`, any
  existing file there must be byte-identical to the sealed one, or the scorer refuses.
- **M5 (fixed, with one choice to note):**
  - `PINNED` adds `kt_check.py`, `targets.py`, `targets.yaml`, `consolidate.py`, `staged_check.py`,
    `target_registry.py`, `target_grades.py` and `patterns.py`.
  - Read-open now requires these data paths to be committed unchanged: `out/flight1-gated-rows.json`, flight 1's
    `floor.json`, `harness.json` and `flight1.json`, and `out/preflight2-integrity/`.
  - `sim_spec` calls overlay 1b's `sha_problems()` and `freeze_problems()` and refuses on any problem, with one
    exception. `targets.yaml` no longer matches overlay 1b's reviewed hash (…): it was edited since for the
    blind re-grade, and that reconciliation has not landed. So overlay 1b's pin on `targets.yaml` is not applied, and
    `targets.yaml` is pinned instead by `PINNED` at the code re-check.
  - **The re-check must therefore be made after the blind-grade reconciliation commit lands.** S then reads the
    reconciled registry, and the counted set it prints is the reconciled one. If the main session wants S to read
    overlay 1b's reviewed `targets.yaml` instead, that needs a further amendment before read-open.
- **Minors:**
  - **m1 (fixed):** read-open reads a new file, `reviews/2026-11-06-preflight2-code-recheck.md`. It must carry exactly
    one `Verdict:` line, which must be `Verdict: CODE CHECKED`, and it must be committed unchanged. The NOT CHECKED
    file stays as the record.
  - **m2 (fixed):** the review and the registration must be committed unchanged, and every commit named on the
    conditions line or the floor line must be an ancestor of HEAD.
  - **m3 (fixed):** the result JSON is created exclusively (`open(..., "x")`) before anything is read.
  - **m4 (fixed):** in R3, a non-finite AUC or slope in a stratum of 2,000 or more U rows counts as harm.
  - **m5 (fixed):** each manifest must equal its version at the commit that wrote it:,
      - **m6 (fixed):** the four world files' sha256 are recorded in `out/preflight2-integrity/world-hashes.json`.
    Re-deriving the worlds from their seeds into a temporary folder gave byte-identical files for all four, so the
    files used by the world fits are the registered draws. The scorer refuses a world whose file no longer matches.
  - **m7 (fixed):** the counted runs' job lines (`out/consolidate/preflight2-counted-rent-jobs.txt`) must carry the
    exact iAFM flag (`score_overlay1b.exact_flag_problems`). They do.
  - **m8 (answered):** on counted seeds, `score.run`'s `go` is spent-seed margin and decides nothing, so S is
    the counted label with no vetoing harm, with `go` printed beside it. A1.2's "GO-advisory returns to triage" applies
    to no counted result. No code change.
  - **m9 (fixed):** the per-world M7 half-width is printed for the bundle as well as for ref.
  - **m10 (fixed):** validity is evaluated only when `E3` is present, so a missing arm no longer raises.
  - **m11 (fixed):** a `floor` block that is not a mapping refuses with its reason.
  - **m12 (fixed):** a job that returns early, and the re-fit job, no longer leave a `.running` lock. Every job sets the
    retention curve itself (`run_e3(variant=...)`). No job remains to run.
  - **m13 (fixed):** the unused `H_LEARNERS` is removed.
  - **m14 (answered):** it lies in flight 1's registered retention rule, which is used unchanged.
- **Checks after the fixes (no sealed value read):**
  - `integrity()` returns no failure on either branch, and the mutation checks above fail as they should.
  - `--rehearse-sim` still reads flight 1's pre-flight PASS label on the spent, already-read arms.
  - `--selftest-flight1` was re-run after the fixes: **PASS**, with the same four exact matches.

## Amendment 5

Written 6 Nov 2026 (~16:30 UTC), before any sealed value was read, on the main session's decision. This is a
reading-rule clarification that matches the registration as reviewed. It replaces Amendment 4's handling of
`targets.yaml` under M5.

**Which target registry S reads.** The counted simulator clause S reads **overlay 1b's reviewed `targets.yaml`**, the
file whose sha256 is fc84905df5d2bba682f7b3aef80526ecc26c3bd2944c06524748a30d4e15b0fe (`score_overlay1b.PINNED_SHA`). It
reads that file from git in an earlier commit (`git show:model/targets.yaml`), never from
the working tree.

Why:
- This pre-flight was registered and reviewed against overlay 1b's state.
- The blind-grade reconciliations take effect from the next registration, so reading the new grades here
  would change the rule after review.
- Reading the file from git also keeps the pin fixed while other agents edit `targets.yaml`.

How the code does it:
- `score_preflight2.reviewed_registry()` extracts the blob and checks its hash against overlay 1b's pin, refusing on a
  mismatch.
- It writes the blob to the working copy and substitutes it for the working-tree path in `target_registry.load`. This
  covers both the default call and the explicit `TR.REGISTRY` path that `score_flight1.staged_registry` passes.
- It installs this before `score_flight1` or `score_overlay1b` is imported, and refuses if `score_flight1` was imported
  first.

The pins:
- Overlay 1b's own pin check (`sha_problems`) stays in force for `targets.py`.
- For `targets.yaml`, that check is met by the reviewed blob, since the working-tree file is not read by S.
- `targets.yaml` is removed from `preflight2.PINNED`. The commit and path are pinned instead, as
  `preflight2.REVIEWED_TARGETS_COMMIT` and `REVIEWED_TARGETS_PATH`, inside the pinned `preflight2.py`, together with
  the blob hash inside the pinned `score_preflight2.py`.
- The result records the registry commit and hash under `simulator_counted.target_registry`.

Checks (no sealed value read):
- With the substitution, `target_registry.load()` and `target_registry.load(TR.REGISTRY)` both return the reviewed file,
  while the working tree differs.
- `--rehearse-sim`, on spent arms already read, still reads `PRE-FLIGHT PASS (flight 1 scope; attempt 2)`, with
  `IAFM_delta_positive`, `IAFM_theta_below_mastery` and `P8_pre_post_dis` all passing and no harm.
- `--selftest-flight1`: **PASS**, with the same four exact matches.
