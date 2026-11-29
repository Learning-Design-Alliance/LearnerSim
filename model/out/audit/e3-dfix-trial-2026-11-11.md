# E3 d-grid fix trial (step 1, 11 Nov 2026)

Can a finer or continuous profile of E3's slip asymptote d remove half A's invalid G6 v2 fits? Can the gap-pass
'ABNORMAL' stop be made robust? And why does bridge06's plain-type family read +.002512 against .0025? This is an
unpinned trial; no pinned file was edited.

**Verdicts**

- **d profile:** `NO VARIANT PASSES (half A validity: at the profile's continuous optimum, d about .91, the
  real-strength item-frequency worlds still clip over .10; s3002 and s3003 invalid under d1 and d2 alike)`
- **gap pass:** `ADOPT g2` (refit from the pass's start with ftol 1e-10 on an ABNORMAL stop). g1, the variant
  registered first (restart from the last iterate), reads `NO VARIANT PASSES`: the restart stops ABNORMAL again at 0
  iterations.
- **bridge06:** `CAUSE FOUND (E3's gap term: switched off, bridge06's two plain worlds' mean systematic part falls
  from +.0030 to +.0011, 63% of the way to 0; re-reading at d = 1 or c = 0 moves the plain-type mean away from 0)`.
  No d variant is adopted. d1 was not fitted on bridge06, and the fixed-state re-read says a higher d would not bring
  bridge06 inside the limit.

**Records**

- Prior, committed alone before any run: `out/ledger/prior-e3-dfix.json`.
- Addenda, each committed before the result it governs:
  - 1: bridge06 analyses B6-B8, added after reading the statistic's code;
  - 2: g1 fails, g2 registered;
  - 3: order only.
- Code: `e3_dfix.py`.
- Aggregates: `out/audit/e3-dfix-trial-2026-11-11.json` (fold tables, scores, diagnosis; no per-row value).

## Checks first

- **The off path is identical.** With every variant off and `skip_rivals` on, the assist17 plain null-a fold 0 fit
  matches the cached G6 fit: rows, E3 bytes, clipped share and gap convergence are all the same. `skip_rivals` replaces
  the E1/E2 parameter fits, which neither `run_filter` nor `run_e3(arms=False)` reads.
- **Only two non-converged passes exist.** A scan of all 525 committed G6/screen integrity records finds exactly the
  two known non-converged gap passes:
  - half A itemfreq_twin s3002 f1;
  - bridge06 itemfreq_real s3001 f3.
  - assist17 has none, and every recorded recovery model (Part L, Part M) converged on every pass.
- **The scorer reproduces the screen.** Rescoring all 35 worlds per corpus (`scoreall`, g2) gives the screen's own
  values. Every world's T and systematic part are equal, except the one world g2 refits on bridge06, which differs by
  under 1e-7. The plain-type mean is .00251244799726138 on both.

## The d profile (half A, itemfreq_real, the worlds that failed validity)

The two d variants:

- **d1** uses the grid .80, .81, ..., 1.00.
- **d2** is a bounded continuous profile on [.80, 1.00].

Both run with the gap fix on. Under the futility rule, a variant stops once more than one judged world is invalid:
d2 stopped at 03:55 UTC and d1 at 04:20, both on s3002 and s3003, after 14 folds each.

Each cell gives the profiled CR d (round 2) and the clipped share. A star marks a fold over the .10 cap.

| world, fold | registered (grid d / clip) | d1 | d2 |
|---|---|---|---|
| s3001 f0 | .90 / .0981 | .910 / .0875 | .913 / .0846 |
| s3001 f1 | .93 / .0698 | .920 / .0787 | .918 / .0815 |
| s3001 f2 | .93 / .0704 | .920 / .0799 | .923 / .0768 |
| s3001 f3 | .90 / .0990 | .910 / .0933 | .909 / .0938 |
| s3001 f4 | .90 / .0940 | .910 / .0846 | .910 / .0847 |
| s3002 f0 | .90 / .1117* | .910 / .1043* | .909 / .1051* |
| s3002 f1 | .90 / .1185* | .910 / .1106* | .912 / .1092* |
| s3002 f2 | .93 / .0842 | .910 / .1024* | .913 / .1000 |
| s3002 f3 | .90 / .1118* | .910 / .1020* | .910 / .1023* |
| s3002 f4 | .90 / .1103* | .910 / .1024* | .912 / .1005* |
| s3003 f0 | .90 / .1062* | .910 / .0975 | .908 / .0994 |
| s3003 f1 | .90 / .1134* | .910 / .1033* | .907 / .1056* |
| s3003 f2 | .90 / .1098* | .910 / .1000 | .909 / .1009* |
| s3003 f3 | .93 / .0878 | .910 / .1092* | .915 / .1040* |

**The finer and continuous profiles agree, and both land just above the old floor.** The continuous optimum is
.907-.923, and d1 picks .91 or .92.

- On folds the old grid put at .90, clipping falls by about .004.
- On folds it put at .93, clipping rises by about .009.
- Over the 14 folds the mean clip share moves from .0989 to .0968 (d1) and .0963 (d2). The paired mean change is
  -.0021 ± .0030 for d1 and -.0026 ± .0028 for d2 (± is SE).
- 7 of the 14 folds are over the cap under every version: registered, d1 and d2. They are mostly the same folds, at
  .100-.111.

So the grid is not the obstacle. The likelihood itself wants d at about .91 on these worlds, and at d .91 the fits
clip about .10. The prior's reasoning held: an optimum just above .90 helps only marginally (P(d1 half-A validity
passes) was .25).

The floor of .80 never bound: the lowest d on any fold was .907. Because half A had already failed, no other world
was fitted. No d1 fit was reused, since no fold kept its registered (c, d).

**Report only (registered in the prior): what drives d down.** At the chosen c, the continuous d optimum was found on
two subsets of the calibration rows. These subsets are the calibration call's single-component rows.

| subset | share of rows | d optimum |
|---|---|---|
| items with 30 or more rows | 38% | .957-.964 |
| items with under 30 rows | 62% | .869-.890 |

This holds on every fold of every world read, valid or not. The low d comes from the rarely seen items, whose
difficulty is placed at the component centre (mechanism). The answers to those items are surprising, and the
asymptote absorbs the surprise. This points to a d profiled on frequent items only as the next candidate. It was not
tried here.

## The gap pass

**g1 (restart from the last iterate) fails.** On both known folds, the restart stops `ABNORMAL` again at 0 iterations,
and both folds stay C7-invalid.

The half-A pass-1 problem was dumped by re-running the registered fit, and studied:

- the ABNORMAL point is a KKT point: the largest projected gradient is 2.7e-4, and all seven dose increments sit at
  their bound with a positive gradient;
- the analytic gradient equals central differences to 8e-7;
- a restart stops ABNORMAL at ftol 1e-14, at 2.2e-9 and at 1e-10;
- the same fit from the pass's own start, with ftol 1e-10, succeeds after 26 iterations at the same theta (|dtheta| 0)
  and the same nll.

So the flag is the stopping test. ftol 1e-14 asks for a relative reduction finer than a sum over 87,148 rows can
resolve.

**g2 (registered after that study; refit from the pass's start with ftol 1e-10 on ABNORMAL) passes its rule.**

| fold | g2 converged | P against the registered fit | ABNORMAL point's projected gradient | world now |
|---|---|---|---|---|
| half A itemfreq_twin s3002 f1 | yes | byte-identical | 2.7e-4 | valid |
| bridge06 itemfreq_real s3001 f3 (out of sample) | yes | max \|dP\| 3.7e-6 | 6.3e-5 | valid |

The g2 harm rule allows no statistic to move by more than .0010. The clauses with the refit worlds against without
them:

| clause | half A | bridge06 |
|---|---|---|
| invalid judged worlds | 6 → 5 | 1 → 0 |
| pooled T | -.0012 → -.0010 [-.0024, +.0004] (25) | +.0018 → +.0019 [+.0012, +.0026] (30) |
| plain-type | -.0012 → -.0009 | +.002512, unchanged |
| H_s (slopes paired) | -.0012, unchanged | -.0021, unchanged |
| H_r (item frequency paired) | +.0038, one pair, unchanged | +.0016 → +.0016 [+.0011, +.0021] (5 pairs) |
| CIs excluding 0, all / U | 3 / 2 | 2 / 3 |

No statistic moves by more than .0010, and the verdict strings are unchanged:

- half A: `FAIL: validity, item frequency (real strength) paired`;
- bridge06: `FAIL: plain-type family`.

g2 is byte-identical wherever no pass stops ABNORMAL. That covers every other committed G6 fit and every recorded
recovery model, so the recovery harm rules H4 and H5 are met by construction. So g2 is adopted under its rule. On its
own it changes neither corpus's G6 v2 verdict.

## bridge06's plain-type near miss (no refit except B8)

The statistic is a within-learner contrast: gap-row residual minus same-session residual, inside strata. A positive
value means E3 predicts forgetting that the null worlds do not have.

**B1: profiled d by fold.** bridge06's plain-type folds profile d at .97 (82 folds) or .95 (18). The mean fold
systematic part is +.0023 at .97 and +.0033 at .95 (correlation -.19).

**B2: re-read at fixed state.** Changing the asymptotes without refitting moves the plain-type mean away from 0:

| re-read | plain-type mean |
|---|---|
| as fitted | +.00251 |
| d = 1 | +.00268 |
| c = 0 | +.00276 |
| both | +.00293 |

So the asymptotes are not the cause.

**B3: where the offset sits.** It is spread evenly over E3-P deciles (+.00003 to +.00042 each). Items under 30
calibration rows carry +.0009 and the rest +.0016.

**B6: gap rows against same-session rows.** The gap rows contribute +.0073 and the same-session rows -.0048. By gap
length:

| gap length | share of gap rows | share of the gap part |
|---|---|---|
| 1-7 d | 73% | 64% |
| 7-28 d | 25% | 30% |
| 28 d and over | 3% | 7% |

Per row, the contribution grows with the gap, as a dose would.

**B7: not available.** Null fits do not store the gap term's theta.

**B8: the gap term switched off (diagnostic refit, never judged).** E3 was refitted exactly as registered except for
`gap_term None`, on bridge06's plain null-a and s1001, 5 folds each.

| world | registered | gap term off |
|---|---|---|
| null-a | +.00295 | +.00056 |
| s1001 | +.00301 | +.00164 |
| mean of the two | +.00298 | +.00110 |

Removing the term moves the mean 63% of the way to 0. This meets the rule's "at least half". All gap rows here are
returns after a day or more, where the dose acts, so the concentration clause holds trivially.

So: `CAUSE FOUND`. In worlds with no forgetting, E3's gap term is fitted toward forgetting: its nine dose increments
are bounded at >= 0, so noise can only push it one way. That under-predicts gap rows, and the gap term alone accounts
for about two-thirds of bridge06's +.0025.

What this does and does not show:

- Two worlds is thin.
- The remaining +.0011 is inside the limit.
- The gap term flies for real forgetting, so switching it off is not a fix.
- On half A (plain-type -.0009) and assist17 (+.0011), the same split shows no near miss.
- Whether the term's one-signed dose is the specific route needs B7's theta, which a refit that records it would give.

## Priors against outcomes

| prior | p | outcome |
|---|---|---|
| identity byte-identical | .95 | yes |
| g1 converges on both known folds | .8 | **no** (restart stops ABNORMAL at 0 iterations) |
| no other non-converged pass in 525 records | .85 | yes |
| d1 floor binds on a judged world | .08 | no (lowest .907) |
| d1 itemfreq_real mostly below .90 / in .90-.93 | .45 / .45 | in .90-.93 (.91-.92) |
| d1 half A validity passes | .25 | no |
| d2 half A validity passes | .25 | no |
| d1, d2 CR d agree within .01 on 90% of folds | .85 | yes (14 of 14) |
| d verdict ADOPT / NO VARIANT PASSES / STOPPED | .05 / .60 / .35 | NO VARIANT PASSES |
| gap verdict ADOPT / NOT NEEDED / NO VARIANT PASSES | .7 / .1 / .2 (g1) | g1: NO VARIANT PASSES; g2 (addendum 2, ADOPT .75): ADOPT |
| g2 converges on bridge06 fold / half A fold | .85 / .97 | yes / yes |
| g2 half A fold P equal to registered within 1e-9 | .8 | yes (byte-identical) |
| bridge06 CAUSE FOUND / PARTLY / NOT FOUND | .4 / .35 / .25 | CAUSE FOUND (gap term) |
| B2 d = 1 re-read moves the mean by half (addendum) | .1 | no (moves it away) |
| B8 term off moves the mean by half (addendum) | .4 | yes (63%) |
| d variant moves bridge06 plain inside, if fitted | .45 | not fitted (no variant passed half A) |

## What Amendment 12 must change to fly g2

The change is the gap-pass fix (g2). No d change is adopted.

- **Pinned file: `estimator.py` (in `flight2.PINNED`).** `fit_gap` gains the ABNORMAL refit: from theta0, ftol 1e-10,
  everything else unchanged. Its info records the abnormal attempt, and `converged` is the refit's success. C7 is
  unchanged. Re-pin, and update `code_sha256` everywhere it is checked.
- **What the code check must cover:**
  - a pass that converges is byte-identical to today's, shown by re-running one G6 fit and one recovery job at the new
    pin;
  - the two known folds converge, and the half-A fold's P is bit for bit equal to today's;
  - the refit uses exactly the pinned objective and gradient;
  - no other fitting path calls `fit_gap` with different tolerances.
- **G5 and G6 at the new pins.** Only the two ABNORMAL folds change, so G6 v2 can be re-scored by refitting those two
  folds and reusing every other fit, if the reviewer accepts byte-identity as proof. Recovery needs no re-run, since
  every recorded pass converged.
- **The d problem stays open.** With g2, half A still reads `FAIL: validity, item frequency (real strength) paired`
  (5 invalid). The next candidate is a d profiled on items with 30 or more calibration rows (.96 on half A's
  real-strength worlds, against .87 on rare items). It needs its own registered trial, with the same pass rules and
  recovery harm checks.

## Run

- **Time:** 02:39-05:24 UTC.
- **Fits:** 43 fits, 4.6 core-hours:
  - identity 1;
  - g1 2;
  - g2 2;
  - d1 14;
  - d2 14;
  - B8 10.
- **Other work:** one dump re-run (about 5 min), and the scoring and diagnosis passes. Everything stayed inside 2
  processes at nice 19, one thread each.
- **Rented machines:** nothing rented. Corpus jobs have no rented route outside the benchmark's study: `bench_rent`
  refuses any other study, and `rent.py`'s clone-and-push route cannot carry corpus data.
- **Data read:** spent half A, bridge06 and assist17 caches only, planted outcomes only. No half-B, sealed, ASSISTments
  2012 or untouched KDD file was read.
- **Per-row files:** kept in the working copy and deleted after scoring.
