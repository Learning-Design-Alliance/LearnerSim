# Floor rule version 3 rehearsal: rule text and priors (7 Nov 2026)

Written and committed before any new world is built or any world is scored. Proposal under rehearsal: 
(`out/audit/reflight-retention-floor-2026-11-07.md` §5). Code: `reflight_floor_v3_rehearsal.py` (committed with this
file). Corpora: Algebra I 2006-07 half A (spent) and Bridge to Algebra 2006-07 (bridge06, spent by flight 1),
each read only through its existing row cache and stored floor worlds in the working copy. Half B and every untouched
KDD file are not opened; score_reflight.py is not re-run; out/sealed/ and reflight.PINNED files are not touched.

## The rule applied (exact text; not changed after results)

Statistic: version 2's arithmetic (`flight1_bridge06.stat(2, ...)`), all rows, CI by `flight1_bridge06.summarise`
(learner bootstrap, B 200, seed 3). Bootstrap SE = SD of the same 200 draws.

Worlds, per corpus (the same seeds on both):
- **plain (10)**: the registered construction (phi 0): stored null-a/b/c (seeds 101-103) and seeds 1001-1007. On half A,
  seeds 1001-1007 are the audit's stored max_iter-1000 worlds, reused (same construction and fit).
- **slopes (5, seeds 2001-2005)**: learning slope 0.3 x L_u x M_c on log1p(opp); log L_u ~ N(0, .5) per learner, log
  M_c ~ N(0, .5) per KC combination. Otherwise the registered construction.
- **itemfreq (5, seeds 3001-3005)**: delta_i = -0.5 z_i + sqrt(.75) e_i, z_i the standardised log corpus row count of
  item i (over items), e_i ~ N(0, 1): frequent items are easier.
- Every world fitted as the real data were: Best-LR, kt_check encode and folds, C 1 (the harness chose C 1 in all five
  folds of both corpora), max_iter 1000, out of fold.

Verdict: **PASS** only if all of
1. **N-centring**: the pooled mean of the 20 null T, with CI mean ± t(.975, 19) x SD/√20 (2.093), lies inside ±.005.
2. **N-calibration**: across-world SD of T between 0.8 and 1.25 times the median within-world bootstrap SE, and at most
   3 of the 20 null CIs exclude 0.
3. **S**: the stored phi .3 world's CI is below 0.
4. **K**: the stored phi .15 and phi .6 CIs are below 0, and T(phi .6) < T(phi .3) < T(phi .15).
5. **K out to weeks**: on each gap bin (1-3, 3-7, 7-14, 14-28 days; these corpora's schedule ends at 28 days), every
   phi world's T is below 0, and phi .3's CI is below 0 in every bin.

Reported beside, not judged: per-family means with their t-CIs (k 10 / 5 / 5), read two ways (the CI inside ±.005; the
point mean inside ±.005), because the audit's detection-floor plan says "the N rule must hold on every family" while
the rule text above judges the pooled 20; the noise term T(y - p_true) and systematic term T(p_true - pred) of every
null, with the noise CI's coverage of 0; the bias-corrected real T (recorded real T minus the pooled null mean, CI
half-width sqrt(hw² + (1.96 x SE of the null mean)²)) for Best-LR and E3, from the recorded results (no re-run).
Plumbing first: the six stored worlds of each corpus must reproduce their recorded version-2 T and CI to 1e-12.

## Predictions

What is already known (said so the priors are read for what they are): on half A, 10 of the 20 worlds have been
scored before (the 3 stored and seeds 1001-1007 in audit); their mean is about +.0008, SD about .0032. On
bridge06 the 3 stored nulls read -.0021, -.0038, -.0005 under version 2. Nothing about the misspecified families or
bridge06's new seeds has been read.

| # | prediction | P |
|---|---|---|
| A1 | half A pooled null mean about +.001 (in [-.001, +.003]) | .75 |
| A2 | half A N-centring passes | .90 |
| A3 | half A N-calibration passes (SD ratio .85-1.25, 0-2 CIs excluding 0) | .75 |
| A4 | half A S, K and K-weeks pass (stored phi worlds; K-weeks is new) | .90 |
| A5 | **half A passes the rule** | .70 |
| B1 | bridge06 pooled null mean about -.002 (in [-.004, 0]) | .70 |
| B2 | bridge06 N-centring passes | .85 |
| B3 | bridge06 N-calibration passes (1-3 CIs excluding 0) | .70 |
| B4 | bridge06 S, K and K-weeks pass | .90 |
| B5 | **bridge06 passes the rule** | .60 |
| F1 | slopes family mean within ±.003 of its corpus's plain mean | .65 |
| F2 | itemfreq family mean within ±.003 of its corpus's plain mean | .70 |
| F3 | the every-family clause read as "each family's t-CI inside ±.005" fails on at least one corpus (k = 5 gives a half-width of about 2.78 x .003/√5 = .0037, so a family mean beyond about ±.0013 fails it by width alone) | .65 |
| F4 | the noise term's CIs cover 0 in 18-20 of 20 worlds on each corpus | .85 |
| R1 | the rehearsal suggests a change to the rule text (most likely: the family clause stated as a point-mean check or pooled over the two misspecified families, not a 5-world CI) | .60 |

Joint: P(both pass) about .45.
