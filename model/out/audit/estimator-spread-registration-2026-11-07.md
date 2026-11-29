# Registration: spent-data test of the state estimator's predictive spread (7 Nov 2026)

Feeds flight 2's flagged gap `state-estimator-overconfidence` (flight.yaml). Design from
`out/audit/estimator-reframe-2026-11-07.md` section 3, adopted by. Script: `estimator_spread.py`. Prior:
`out/ledger/prior-estimator-spread-1107.json`. This file and the prior are committed before any E3 fit runs.

## 1. Verdict (exactly one, written now)

- `NO DEPENDENCE: |dT| <= .0025 at k = 2`
- `DEPENDS: dT <value> at k = 2` (value to four decimals, signed)
- `NOT READ: FLOOR`

Rule: if the floor (section 3) fails, the verdict is `NOT READ: FLOOR`, whatever T does. Otherwise dT = T(k = 2) -
T(k = 1) (point estimate); `NO DEPENDENCE` if |dT| <= .0025 (family tolerance), else `DEPENDS`. Coverage on real
learners and T at every k are reported beside the verdict and do not change it.

## 2. Data, model, statistic

- **Data:** KDD Cup Algebra I 2006-07 **half A** (reflight_split.py v1), spent by the re-flight, read only from
  the re-flight loader's half-A row cache (`load.json`: keep A, 647 learners kept, half B dropped at pass 1; the script
  asserts it). The raw file, half B, any untouched KDD file and ASSISTments 2012 are not opened. Variant `main`
  (851,236 rows, 635 learners).
- **Model:** the E3 that flew in the re-flight: `preflight2.run_e3`'s body (CAL_KW accept-, item pool eb 1, gap
  term `step+dose@all`, forgetting variant cur), 5 learner folds (`kt_check.folds`), called as a library. No pinned file
  is edited. The only addition is that the filter's per-row m, v, h, x and the item parameters are saved (scratch).
- **Rows scored for coverage:** dense items (30+ training rows in the fold, Part K's rule) in set U (every row but a
  known hint-first step). One component per row (the KC combination).
- **Blocks:** per (learner, component), in time order over those rows, non-overlapping: a block opens at a row and
  takes the following rows on the pair while each one's gap since the previous answer on the component is under 1 hour,
  up to 8 answers; blocks of fewer than 4 answers are dropped.
- **Predictive, scored without updating:** the state s ~ N(m1, k v1), where m1, v1 are the filter's predictive mean
  and variance before the block's first answer (decayed to it), held fixed over the block; answer j is Bernoulli(c + (d -
  c) sigmoid(a (s + beta x_j - h_j - b))); the count's distribution by 40-node Gauss-Hermite quadrature and an exact
  Poisson-binomial recursion.
- **Coverage statistic:** of the central 80% interval, randomised-PIT form: the share of the observed count's
  predictive mass inside [.10, .90] of the predictive CDF (so a calibrated predictive reads .80 in expectation, without
  the discreteness of a 4-8 answer count). Mean over blocks in a cell; learner-bootstrap 95% CI (200, seed 3).
- **Bins (by the block's first answer):** gap since the previous answer on the component: same session (< 1 hour),
  1 hour-1 day (report only), 1-7, 7-28, 28-56 days, > 56 days (report only), first answer (report only). Prior answers
  on the pair: 0, 1-3, 4-15, 16-31, 32+, and 16+ pooled.
- **T:** statistic version 2 on U, exactly as `score_reflight.py` computes it (`flight1_bridge06.stat(2, ctx_for(df,
  U), y - P)`, `summarise` seed 3), over all half-A rows, with E3's predictive P recomputed with v scaled by k:
  P_k = c + (d - c) sigmoid(a (m + beta x - h - b) / sqrt(1 + pi a^2 k v / 8)), for k = 1, 1.5, 2. The scaling is at
  the predictive only (the filter's updates are not re-run); k = 1 must reproduce the filter's P.

## 3. Floor (Part K's method; must pass before anything is read)

Planted truth on the real schedule, items and E3 fits: per block s* = m1 + r sqrt(v1) z, z ~ N(0, 1), answers drawn
from the same conditional model; scored with E3's own predictive (k = 1). r = 1 (null), 1.22, 1.40, 2.0; 5 draws,
seed 11; mean over draws.

**Judged cells:** count 16+ (all gaps), gap 1-7, gap 7-28, gap 28-56 (all counts). A judged cell with fewer than 200
blocks is excluded from the floor and listed. **The floor passes** iff count 16+ and at least one gap bin are readable,
the null world reads in [.78, .82] in every readable judged cell, and r = 1.40 reads below .75 in every readable judged
cell. Otherwise `NOT READ: FLOOR`.

Disclosed: block counts per cell were counted before this registration from non-outcome fields only
(`estimator_spread.py --structure`; no fit, no outcome): 36,994 blocks; count 16+ 25,977; gap 1-7 11,834, 7-28 5,848,
28-56 1,479. Every judged cell is above 200.

## 4. Harness checks (reported; a failure is named in the report and stops the read only where marked)

- The filter's prior count and gap on the component equal the script's own from non-outcome fields; folds equal.
- P at k = 1 reproduces the filter's P (max abs difference < 1e-9; **stops the read** if not, since T at k would
  then not be E3's T).
- The quadrature marginal of a block's first answer against the filter's probit-approximation P (mean abs, reported).
- Every fold valid (finite outputs, gap optimiser converged).
- T at k = 1 against the re-flight's unread E3 T(U), -.0045: the re-fit is expected to reproduce it within
  .0006 (rounding). A miss is reported, not a stop.

## 5. Reading (written before the run)

- `NOT READ: FLOOR`: the count-coverage statistic cannot see a posterior 1.40 times too narrow on this corpus's
  schedule, so the test neither clears nor confirms the flag; flight 2 flies it flagged with T at k = 1, 1.5, 2 reported
  as its spread (report only), and the item stays PARKED (form) with this as a recorded miss of the instrument.
- `NO DEPENDENCE`: flight 2's retention statistic does not depend on the posterior width up to k = 2; the flag stays
  on flight 2 as flown-flagged with that spread, and stops blocking flight 2's retention claim. If real coverage at the
  gap bins is in [.78, .82] the flag is also cleared for flight 2's claims (proposal).
- `DEPENDS`: E3's width is a confound of the retention reading; flight 2 reports T at the fitted k beside T at k = 1,
  and E3's width returns to form triage on real learners (section 3.4).

Limits: 2 cores, nice 19; per-row outputs in the working copy only; stop within about 3 hours.

## 6. Results (after the run; sections 1-5 above are unchanged in an earlier commit)

Ran 7 Nov, five E3 folds on 2 cores (about 5.5 min each; every fold valid: clipped 4.9-5.2%, gap optimiser
converged, item_var none). Aggregates: `out/estimator-spread-RESULT.json`.

**Verdict, verbatim: `NOT READ: FLOOR`.**

**One stop, before any outcome was used.** The first `--read` stopped at the registered P check (max abs 0.055): the
read applied fold 0's calibrated beta to every row, but each fold has its own. Fixed to a per-row beta and re-run; no
result file had been written and no outcome had been used. After the fix: P at k = 1 reproduces the filter's P to
2e-16; folds, counts, components and gaps match the filter; the quadrature marginal is .0014 from the filter's probit
approximation (mean abs); **T at k = 1 is -.00451, the re-flight's -.0045 to 1e-5.**

**Floor (planted truth, 36,994 blocks; every judged cell readable).** The null is in band everywhere, and r = 1.40
never falls below .75:

| cell (blocks) | r = 1 | 1.22 | **1.40** | 2.0 |
| --- | ---: | ---: | ---: | ---: |
| count 16+ (25,977) | .799 | .789 | **.781** | .745 |
| gap 1-7 d (11,834) | .800 | .787 | **.777** | .736 |
| gap 7-28 d (5,848) | .798 | .786 | **.776** | .729 |
| gap 28-56 d (1,479) | .796 | .781 | **.764** | .724 |

A count of 4-8 answers barely sees the state's width. The state term is a small part of a short count's variance, so a
1.40 SD ratio on the state moves 80% coverage by only .02-.03. Even r = 2.0 reaches .72-.75.

**Real coverage (report only; the floor says it cannot tell r = 1 from r = 1.40).** At k = 1: count 16+ .787 [.784,
.791]; gap 1-7 .783 [.778, .788]; 7-28 .788 [.781, .794]; 28-56 .794 [.781, .808]; all blocks .787 [.784, .790]. At
k = 1.5: .796-.808 across those cells; at k = 2: .806-.821. Read against the floor table, the real value sits about where
planted r = 1.2 sits. That is a mild over-confidence of roughly Part J's fitted factor (sqrt 1.5). It is not
distinguishable from r = 1.40 at this block length.

**T (statistic v2 on U, half A, report only under this verdict).** k = 1: -.0045 [-.0107, +.0015]; k = 1.5: -.0048
[-.0110, +.0012]; k = 2: -.0053 [-.0113, +.0008]. **dT at k = 2: -.0008 [-.0010, -.0005]** (k = 1.5: -.0003). That is a
third of the .0025 tolerance, and its sign is the opposite of the reframe's arithmetic: widening v makes T slightly
more negative.

**Reading (section 5, as written).** The count statistic cannot see the flag on this schedule, so this test neither
clears nor confirms `state-estimator-overconfidence`. Flight 2 flies it flagged, with T's spread over k = 1-2
(-.0008 at k = 2) reported. The item stays PARKED (form). Its blocker is now a statistic that can see width on real
learners, and a 4-8 answer count is not one.

## Priors against outcomes

| | prior | outcome |
| --- | ---: | --- |
| NOT READ: FLOOR | .70 | **yes** |
| NO DEPENDENCE / DEPENDS | .17 / .13 | not read |
| null in [.78, .82] in every judged cell | .95 | yes (.796-.800) |
| r = 1.40 below .75 at count 16+ | .30 | no (.781) |
| r = 1.40 below .75 in every gap bin | .35 | no (.764-.777) |
| abs(dT) at k = 2 <= .0025, whatever the floor | .55 | yes (.0008) |
| dT at k = 2 positive | .85 | **no** (-.0008) |
| real coverage at k = 1 below .78 at 1-7 and 7-28 d | .55 | no (.783, .788) |
| real coverage at k = 1 in [.78, .82] at count 16+ | .35 | yes (.787) |
| T at k = 1 reproduces -.0045 within .0006 | .85 | yes (1e-5) |
