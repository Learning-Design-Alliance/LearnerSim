# Re-flight retention floor: why the null worlds read T > 0 (7 Nov 2026)

A diagnosis of the instrument (PLAYBOOK §1 levels 1-4), not of the model. Priors were committed before any per-row file
was opened: `out/audit/reflight-retention-floor-2026-11-07-priors.md`. Code: `reflight_floor_audit.py`.
Aggregates: `out/audit/reflight-retention-floor-2026-11-07.json`. Data: Algebra I 2006-07 half A only, which is spent
, read from the re-flight's own row cache and stored floor worlds in the working copy. Their sha256 equal the
sealed manifest (`out/sealed/reflight/MANIFEST.json`). The scorer was not re-run. Half B and the untouched KDD files
were not opened. No reflight.PINNED file was edited.

## Verdict

**Mostly chance, plus a small systematic offset, judged by a floor rule that fails a centred instrument about one
time in seven.** Null-a's T of +.0063 splits into outcome noise (+.0047) and Best-LR's misfit to the planted world
(+.0016). The noise term has expectation 0 exactly. The systematic part averages **+.0014** over the three stored nulls
(+.0016, +.0007, +.0019) and **+.0008** (SD .0012, SE .0004) over 11 worlds (8 new seeds). That is about half of one world's SE (.0027). Under
the registered N rule (each of three null CIs covers 0, and the mean is within .005), an instrument centred exactly at 0
fails 14-16% of the time. At +.0014 it fails about 22% of the time. The offset is diffuse across the strata. No single
candidate removes it (table below). The registered statistic version 2 is the bigger lesson. It was chosen on bridge06's
three nulls, and on half A it **adds** the offset: version 1 reads a systematic part of about 0 here (-.0006, .0000,
+.0007), and its three nulls all cover 0.

## 1. Plumbing (level 1)

The recorded version-2 T and CI of all six worlds reproduce to 0 (difference below 1e-12) from the stored worlds and the
cache. The scratch files' hashes equal the sealed manifest.

## 2. Decomposition: noise and misfit (level 2, the estimand)

T(y - pred) = T(y - p_true) + T(p_true - pred). The statistic is linear in the residual, so the identity is exact.
Best-LR's prediction of a row uses only that learner's earlier rows (out of fold), so the noise term is centred.

| world | total T [CI] | noise y - p_true | systematic p_true - pred |
|---|---|---|---|
| null-a | +.0063 [.0008, .0116] | +.0047 [-.0004, .0103] | +.0016 [.0000, .0034] |
| null-b | -.0004 [-.0056, .0045] | -.0011 | +.0007 [-.0016, .0026] |
| null-c | +.0031 [-.0022, .0088] | +.0011 | +.0019 [.0001, .0041] |
| phi .15 / .3 / .6 | -.043 / -.086 / -.178 | +.002 / +.004 / +.003 | -.045 / -.090 / -.181 |

The noise term is the planted control of this check. We redrew y' ~ Bernoulli(p_true) 200 times on null-a's world
with the registered strata and the learner bootstrap (seed 1000+i). The mean was +.0001, the SD .0026, and the 95% CI
covered 0 in 94.5% of draws. So the registered CI is nominal, and null-a's noise term alone sits at z of about 1.7.

The phi worlds also show what Best-LR absorbs. Its misfit to the no-forgetting part (p_noforget - pred) reads +.0075,
+.018 and +.033, so T recovers about 81-83% of the planted contrast. This is the S and K side of the floor, which passed.

## 3. Where the systematic part comes from (candidates against the priors)

Each row is the systematic part (p_true - pred) re-read under the candidate's change. The mean is over the three stored
nulls. The prior is the share of the bias I expected the candidate to explain.

| candidate (prior share) | change | sys null-a / b / c | mean | share removed |
|---|---|---|---|---|
| registered version 2 | (kind x opp 0-2/3-9/10-29/30+) | .0016 / .0007 / .0019 | .0014 | - |
| opportunity bins and edges (.35) | exact opp to 30, then 30-49/50-99/100-199/200+ | .0013 / .0005 / .0019 | .0012 | about .1 |
| | covariate log opp within strata | .0016 / .0006 / .0019 | .0014 | 0 |
| | version 1 (no opp bins) | -.0006 / .0000 / +.0007 | .0000 | (removes it, but it is the pre-v2 form) |
| learner history (.30) | v2 x total-history bins (50/200/500/1000/2000) | .0016 / .0001 / .0022 | .0013 | about 0 |
| | v2 x the learner's own history 3/5/10-tiles | .0014-.0017 / .0006-.0012 / .0011-.0016 | .0013-.0014 | 0 |
| | D_u minus a learner slope on log total history (same rows only) | .0014 / .0004 / .0020 | .0013 | about 0 |
| KC-vs-combination counts (.10) | covariate (mean log KC count - log combo opp) | .0026 / .0015 / .0027 | .0023 | negative (raises it) |
| learner weighting (.10) | every kept gap row equal | .0015 / .0015 / .0020 | .0017 | negative |
| | strata equal within learner | -.0004 / -.0006 / +.0020 | .0003 | about .8 (one world carries it) |
| null construction (.05) | p_true - p_noforget is 0 by construction; the oracle residual is centred | - | - | 0 (rules it out) |
| other: item frequency (not in the priors) | v2 x item rows in corpus (1-4/5-29/30-99/100+) | .0008 / .0000 / .0015 | .0008 | about .4 |
| other: Best-LR not converged at max_iter 1000 (not in the priors) | seeds 1001, 1002 refitted to convergence (1,886-2,558 iterations, max_iter 5000) | .0003 / .0018 against .0002 / .0024 at 1000 | - | about 0 (moves T by .0001 and .0006) |

Readings:
- **Opportunity is not it.** Finer bins and an opportunity covariate leave the offset in place. Gap rows sit early in
  the combination's history overall (median opportunity 8 against 27), but within a bin their medians nearly match
  (for example 17/17 and 56/64).
- **Learner history is not it, as far as these tests reach.** Gap rows do sit later in their learner's total history
  than same-session rows of the same stratum (+.23 in log rows). One first test regressed each learner's residual on
  history over all of that learner's rows, gap rows included, and predicted about 86% of the offset. That fit is
  circular, because the gap rows sit inside it. Fitted on same-session rows only, the learner slope removes nothing.
  It is reported here so that the 86% figure is not reused.
- **The KC-vs-combination mismatch pushes the other way.** Gap rows carry more KC practice relative to the combination,
  and the misfit falls with that difference. Adjusting for it raises the offset to +.0023.
- **Item composition explains about 40%.** Gap rows sit on items with more corpus rows (+.13 in log rows). In the 100+
  row bin, Best-LR under-predicts gap rows by +.009 to +.014 against +.002 to +.005 for same rows. The rest of the
  offset is unexplained and diffuse. The largest single cell is later-step first tries at opportunity 30+, which holds
  about 55% of the mean.
- **Weighting.** Weighting strata equally within a learner shrinks the offset on two of three worlds, but it changes
  the estimand and was chosen after looking. I do not propose it.

## 4. Chance and the floor rule (level 4)

- An unbiased instrument with nominal CIs fails "all three CIs cover 0" with probability 1 - .95^3 = .14 (.156 at the
  measured coverage of .945). The mean clause (|mean| <= .005) almost never binds at a mean SE of about .0016.
- At the measured offset (+.0014, SE .00275), each world excludes 0 with probability .08, and the rule fails with
  probability about .22 (.30 at +.002).
- **The rule cannot tell an offset of .0014 from chance with three worlds, and it does not need to.** The retention
  decision thresholds are E3's CI within ±.03 and Best-LR's real T of about -.07. An offset of .0014 is about 1/20 of
  the band half-width and about 2% of the contrast the corpus shows.
- **Across-world spread** (11 null worlds, the registered construction with new seeds 1001-1008, Best-LR at C 1,
  max_iter 1000): over the 3 stored and 8 new nulls, the mean T is **+.0007** (SE .0010) and the mean systematic part is **+.0008** (SD across worlds .0012, SE .0004). Only 1 of 11 CIs excludes 0 (null-a; 9%, against 5% expected; P(>=1 of 11 | 5%) = .43). The across-world SD of T is .0032, against a within-world bootstrap SE of about .0027 (ratio 1.16), so the CIs are close to nominal. The 8 new worlds read -.0006, -.0013, +.0017, +.0016, -.0042, +.0047, -.0033, +.0007. The three registered seeds were among the higher draws: on the pooled rule proposed below, the same instrument passes N on half A.
- Bridge06 tells the same story with the opposite sign. Its version-1 nulls read -.0043, -.0051 and -.0015 (one CI
  excluded 0), and version 2 was written from those three nulls. On half A, version 2 is the one that fails and version
  1 would have passed. Choosing a statistic version on three null seeds selects on noise and on one corpus's structure.

## 5. Proposal for flight 2 (to be registered there; not registered here)

**Keep the statistic and change the floor rule. Call it statistic version 3 = version 2's arithmetic with a
floor-rule version 3.** Do not re-stratify on half A's nulls: the offset is diffuse, no tested stratum removes it, and
re-tuning on three seeds is how version 2 was made.

Floor rule version 3 (null centring as equivalence, not as three exact tests):
1. **K = 20 null worlds** on flight 2's own schedule. Use the registered construction (`planted_world`, phi 0) with
   seeds fixed at registration, and the baseline fitted as on the real data. If the real-data fit uses max_iter 5000,
   the floor uses the same (see the convergence row).
2. **N (centring):** the pooled null mean, with a CI from the across-world spread (mean ± 2.09 x SD/√20), lies inside
   **±.005**. The ±.005 is one-sixth of the ±.03 pass band and is fixed at registration.
3. **N (calibration):** the across-world SD of T is between 0.8 and 1.25 times the median within-world bootstrap SE.
   No more than 3 of 20 null CIs exclude 0 (P(>= 4 | 5%) = .016).
4. **Report beside, not judged:** the bias-corrected T (real T minus the pooled null mean, its CI widened by the null
   mean's SE), and the noise/systematic decomposition of every null world.
5. S and K are unchanged (phi .15, .3, .6 on the same schedule; the phi .3 CI below 0; monotone order).

Detection-floor plan for flight 2 (retention over weeks), to be run on spent or non-outcome data before registration:
- **Planted floor:** the same construction with the gap term on flight 2's gap bins (for example 1-3, 3-7, 7-14, 14-28
  and 28-56 days). Phi .15/.3/.6 must be found, and each bin's own contrast must read with the correct sign.
- **Misspecified nulls (the floor needs a world where the structure varies):** 5 of the 20 nulls use learning slopes
  that vary by learner (0.3 x a lognormal, SD .5) and by KC. 5 more add the item-frequency structure (difficulty
  correlated with the item's corpus rows). The N rule must hold on every family. A null centred only on the plain
  construction is a smoke check.
- **Oracle control:** the noise term T(y - p_true) on every null, which must be centred with coverage in [.93, .97].
- **A rehearsal on spent data before any flight-2 outcome is opened:** rule version 3 on half A (spent) and on bridge06
  (spent), K = 20 each. Predictions to write down first: the pooled null means are about +.0014 (half A) and about
  -.002 (bridge06), both inside ±.005, so version 3 passes N on both.

Costs: about 6 core-minutes per null world on half A's 851k rows at max_iter 1000, and about 12 (converges at about 2,000-2,600 iterations) at 5000. K = 20
plus 3 phi worlds is about 2-3 core-hours per corpus.

## Priors against outcomes

| prior | stated | outcome |
|---|---|---|
| P1 systematic below .001 (chance alone) | .35 | No: +.0014 on three worlds (+.0008 (SD .0012, SE .0004) pooled). But 75% of null-a's excursion is noise |
| P2 systematic in [.001, .004], positive | .50 | Yes |
| P3 above .004 | .15 | No |
| P4 false-fail rate of a centred instrument in [.08, .20] | .80 | Yes: .143 (.156 at measured coverage) |
| P5 a re-stratification moves it by more than .0055 | .10 | No: the largest move was .0009 |
| shares: opportunity .35, learner history .30, KC mismatch .10, weighting .10, construction .05, other .10 | | opportunity about .1, history about 0, KC mismatch negative, weighting negative or about .8 (estimand change), construction 0, other: item frequency about .4, the rest unexplained |
| proposal: new strata + history covariate .55 / floor-rule change alone .30 / other .15 | | floor-rule change alone |

## Proposed decision line (for the decision log; not written by this audit)

`flight 1 retention floor on half A: the null worlds' T > 0 is mostly outcome noise (null-a +.0063 = noise
+.0047 + Best-LR misfit +.0016) plus a small, diffuse systematic offset (+.0014 on three worlds; +.0008 (SD .0012, SE .0004) on
11), which no stratum change removes (item frequency about 40%). The registered N rule (three CIs each covering
0) fails a centred instrument 14-16% of the time and an offset of .0014 about 22%; version 2, chosen on bridge06's
three nulls, adds the offset on half A (version 1 reads about 0). For flight 2: statistic version 2's arithmetic with
floor rule version 3 (20 nulls including misspecified families, the pooled null mean within ±.005 with its CI, SD
calibration, at most 3 of 20 CIs excluding 0; bias-corrected T reported beside), rehearsed on half A and bridge06
(spent) before registration. Diagnosis only; nothing about E3 changes. Evidence
out/audit/reflight-retention-floor-2026-11-07.md.`
