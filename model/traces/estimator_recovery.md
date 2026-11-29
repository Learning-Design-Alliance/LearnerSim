# State-estimator recovery test (state-estimation, PLAYBOOK §5b; isolated level)

Design: `reviews/2026-11-04-state-estimator-design-note.md` §1-10 and Amendment 1 (the amendment governs where they
conflict); adversary `reviews/2026-11-04-adversary-state-estimator-design.md`; memory read
`reviews/2026-11-04-memory-estimation-observation.md`; decision (OBS_2PL screened: the estimator is run with it
off and on). Code: `estimator.py` (the estimator, reads observable answers only), `estimator_recovery.py` (worlds,
truth, criterion, metrics), tests in `checks.py` (`StateEstimator`). Nothing under the programme's private research folder or
`a separate study` was opened.

**Part A (the rules) was written on 4 Nov 2026 before any estimator output existed. Part B holds the results.** One
edit to Part A after a code smoke run (400 learners, 50 days; its numbers are not results and are not reported): the
Elo constant's grid was extended from {0.5, 1, 2, 4} to {.., 8, 16} because the smoke fit chose the grid's edge. No
recovery or criterion number had been computed when it was made.

## Part A. Pre-stated rules

### A.1 The estimand and the cut-off

- `s*_lk = logit[ kappa(frac_lk)(1 - SLIP) + (1 - kappa(frac_lk)) sigmoid(item_eta_ref) ]`, with `kappa` world.known,
  `item_eta_ref = A(theta_lk) - delta_ref,k + ZETA tau_ref,ld`, `A` world.ability; reference item: CR, `mem = idio = 0`,
  no load, no assist, discrimination 1, `delta_ref,k` = the mean `delta_item` over component k's practice items (the
  note's "delta = 0 (the component's mean offset)", read as the component's mean item); `tau_ref,ld` = the learner's
  typical practice effort, the mean of `world.effort` over 20 draws on a branch at claim time.
- The estimator's version of the same quantity (its "reference success logit") is
  `s^_lk = logit[ c_CR + (d_CR - c_CR) sigmoid(a_ref,k (s_lk - b_ref,k)) ]`, with `a_ref,k` the geometric mean and
  `b_ref,k` the mean of the fitted parameters of component k's practice items, `c_CR`, `d_CR` the fitted CR
  asymptotes. Both are logits of success on the component's mean item; no truth enters `s^`. Scale and location
  differences between `s^` and `s*` are reported raw and not equated away (Amendment A5, last row).
- Cut-off `c`: `s*` at `kappa(AUTOMATED) = 1/2`, median `theta`, median `delta_ref` and median `tau_ref`, over the
  calibration cohort's taught components at W1's claim day on seed 0, computed once per OBS_2PL setting and frozen
  (values in A.7, computed from the world only, before any estimator run).

### A.2 Worlds

- One world per (seed, OBS_2PL) at `N_LEARNERS = 4000`: learners 0-1999 are the **calibration cohort** (item, prior
  and rival parameters fitted on their logged answers only, by the EM / filter refit below), learners 2000-3999 the
  **evaluation cohort** (never used in fitting). Seeds: spent 0 and 1. OBS_2PL 0 and 1. Day range 0-180.
- **W0, native (implementation check).** Answers drawn from E3's own generative model at the calibration-fit
  parameters (g ~ N(0,1), u ~ N(0, D_k), the fitted 4PL items), on W1's item and count layout. Must pass before W1
  is read; failure means the code is wrong (verdict `UNCALIBRATED` for every arm).
- **W1, simulator, planted static states.** At day 90 (12 taught components) branch the world; for each evaluation
  learner one taught component is planted: `theta` solved so that `s*` hits a grid value (half the planted cells
  uniform in `c +- 0.5`, half uniform in `c +- 2`; `theta` capped at the learner's limit, cells that cannot reach the
  value are clipped and counted). The other taught components keep their simulated state. Answers: `world.answer_short`
  (no learning; effort, idio, recognition, guessing and intuitive traps on as the simulator generates them; it has no
  item memory term) on random practice items of the component, with per-cell counts drawn uniformly over the bins
  below (uniform within a bin; 32+ = 32-48). The estimator sees only these answers.
- **W2, simulator, moving states.** The ordinary run with learning (`school_day`), the evaluation cohort's own logged
  answers, truth = `s*_lk(t)` at claim days 2, 5, 12, 30, 46, 48, 52, 60, 75, 91, 93, 97, 105, 120, 136, 140, 150,
  180 (snapshots, dense after each component starts so low counts occur; the note's "read at each answer" is
  approximated by these days). Only components taught by the claim day are claims.
- **W3 is not run here**: it is the conditional follow-up when W1 fails.
- What the estimator reads: learner, item id, the item's component tag and format (item metadata), the answer's
  timestamp (day, order within day), correctness, the logged help code. Composite (multi-component) items are
  **left out of the estimator's input** in this first build (a deviation from §1, which allows them; their site
  bookkeeping is per component and is not needed for the first test). It never reads `theta`, `L`, `delta_item`,
  `item_a`, `idio`, `stab`, `tau`, `fam`, `lure` or any world field.

### A.3 Arms

E3 (primary: `s = mu_k + lambda_k g + u_k + beta x`, one general factor, moment-matching filter, `fstep.run_gauss`
with `adf=True`, imported, not copied), E0 (prior only, `N(mu_k, lambda_k^2 + D_k)`), E3-0 (`lambda = 0`, marginal prior
`D_k + lambda_k^2` kept), E3-L (the same filter with the Laplace step, `adf=False`), E1 (BKT per component, four
parameters by EM on the calibration cohort), E2 (Elo with g, `K_n = c / (5 + n)` on g and on each u, `c` chosen on the
calibration cohort's next-answer log loss over {0.5, 1, 2, 4, 8, 16}; Glicko-style variance from the prior and the direct
answers' Fisher information). E4 (full coupling) and the A5 rivals (E5-E8, E3-RW, E3-F) are not built in this round.
Item calibration (all arms share it): stage 1 JML (`gstate.static_items`, 4PL with per-format c, d chosen by a
profile likelihood on a grid, two rounds), stage 2 the population prior by EM on per-cell pseudo-measurements
(`gstate.cells`, `gstate.fit_dense` r = 1), stage 3 a, b and beta refitted twice on the moment-matching filter's own
predictive state (`gstate.fit_items_filter`). Never read from `delta_item`.

### A.4 Recovery (§5), per arm with a Gaussian state (E0, E3, E3-0, E3-L, E2), per world, per answer-count bin

Bins of direct answers on the component: 0, 1, 2-3, 4-7, 8-15, 16-31, 32+.

1. **Coverage.** Central 50 / 80 / 95% posterior intervals for `s*` cover at **0.45-0.55 / 0.75-0.85 / 0.92-0.97**.
2. **Bias.** Mean (posterior mean - `s*`) within **+-0.10 logits**; slope of `s*` on the posterior mean in
   **[0.90, 1.10]** for bins with 4+ answers (shrinkage below that is reported, not failed).
3. **Calibration of the state claim.** `P(s* > c | y)` in 10 equal-width bins: **ECE <= 0.03**; realised share above
   `c` among claims at `P >= 0.95` is **>= 0.93**.
4. Held-out next-answer log loss below E0 (lower bound above 0): **demoted by A1 to a reported diagnostic**.
5. **Sign.** Every failure is reported with its direction: coverage below band = over-confident, above =
   under-confident; bias sign; slope < 1 = posterior spread wider than truth's (under-shrunk), > 1 = shrunk.

Verdict strings (per arm and world, on 1-3 over bins with 1+ answers): `RECOVERED` (every bin passes),
`RECOVERED ABOVE n` (passes from bin n up; claims below n are labelled insufficient), `NOT RECOVERED` (fails at
16+ answers), and `UNCALIBRATED` if W0 fails.

### A.5 The external criterion (Amendment 1, A1)

- At claim time branch the world, advance 30 days with no practice (`world.decay_to`); 7-day version reported beside,
  not deciding.
- 10 fresh CR items per component from a held-out pool: `world.test_score(comps=[k], n_items=10, fmt="cr", dist=0,
  select=False, raw=True)` on the branch, its `rng` and `obs_rng` replaced by a stream seeded
  `[seed, 9100, day, k, replicate]` (the test_score difficulty draw: component offset plus item term; OBS_2PL's
  discriminations). Never calibrated, never practised. No assistance, no learning, no item memory, test-sitting effort
  as test_score sets it, CR (no recognition).
- Mastery of component k: at least 8 of 10 correct. **The 80% standard:** Bloom (1968) and Guskey (2007) were not read
  (read level NONE). A secondary summary of Guskey's later writing (Guskey 2010, Educational Leadership, as summarised
  in a Marshall Memo, and a mastery-learning manual giving "80%-85%") puts mastery at 80% or better; Bloom's original
  is reported second-hand as 80-90%. So **8 of 10 is a judgement**, chosen as a conventional standard and not tuned
  to `c`.
- Oracle: `P(criterion | true state)` from 200 replicate criteria per learner (fresh streams), the ceiling every
  result is reported beside.
- Transfer-distance version (`dist` > 0): not run in this round.

### A.6 Criterion-based acceptance (Amendment 1), on the evaluation cohort

Reports: decision calibration (10 bins of the claim probability, share passing the criterion, oracle beside);
false mastery (claimed at `P >= 0.95`, criterion failed) and false non-mastery (claimed at `P <= 0.05`, criterion
passed), for all claims and for learners whose oracle `P(criterion)` lies in [0.2, 0.8]; strata: MC share of the
answers observed (none / some / all), exposure (share of answers on items already seen: lowest and highest
tercile), effort (`tau_ref` tercile), any assisted (help > 0) answer, answer-count bin. The "any answer with
over > 0" stratum is **not available**: `over` is not logged. **Too few:** a cell with fewer than 200 claims, or
fewer than 30 at `P >= 0.95`, reads `TOO FEW` and decides nothing. Brier and log loss on the criterion for E3 against
E0, E1, E2, E3-0, E3-L, with learner-bootstrap 95% intervals (200 resamples).

**Accepted as a mastery claim** when all hold (else every claim carries "reference-practice-performance estimate"):
1. ECE of `P(s* > c | y)` against the criterion is within **0.03 of the oracle's** ECE.
2. False mastery at `P >= 0.95` is **at most 0.07** in every stratum not reading TOO FEW.
3. E3 beats **E0 and E3-0** on criterion Brier score with a lower bound above 0 (learner bootstrap).
A failing stratum is excluded from the claim's conditions. Every mastery claim carries "validated against the
simulator's criterion only" (A2).

### A.7 Support tier (§7 as replaced by A3)

Fixed-site decomposition from E3's own sites (the per-answer pseudo-measurements the filter formed, aggregated per
component with the filter's evidence decay): `V0` prior, `Vd` own component's sites, `Vl` other components' sites,
`V` all; shares direct-first and links-first and their interaction; negative sites counted (fstep clips observed
information at 1e-12, so the count of clipped sites is reported). Rerun sensitivity: E3-0 on the direct answers (the
filter rerun with `lambda = 0`). Widened prior: `D_k x 4`, `Var(g) x 4` (the loadings x 2). Claims: mastery
(`P_full >= 0.95`) and non-mastery (`P_full <= 0.05`) component claims on a sample of W2 claims. Tier: **direct** if
the decision holds under fixed-site `P_direct`, the rerun's `P_direct` and the widened-prior `P_full`, and the direct
share is at least `x`; **inferred** if it holds under `P_full` only; **insufficient** if it fails under `P_full`, or
its count bin is below the arm's `RECOVERED ABOVE n`. `x` is set from W1 before any W2 claim is tiered: the smallest
direct share (deciles) from which the fixed-site direct-only posterior's 80% coverage stays within 0.75-0.85.

### A.8 Cut-off values (computed from the world only, before any estimator run)

Filled by `estimator_recovery.py --cutoff` (no estimator code runs in it) and copied here unchanged:

- OBS_2PL = 0: median theta 0.6151, median delta_ref 0.0178, median tau_ref -0.0877 -> **c = 0.9613** (seed 0, day 90, calibration cohort; `out/estimator/cutoff.json`)
- OBS_2PL = 1: median theta 0.6030, median delta_ref 0.0217, median tau_ref -0.0875 -> **c = 0.9390** (seed 0, day 90, calibration cohort; `out/estimator/cutoff.json`)

## Part B. Results

Run 4 Nov 2026: spent seeds 0 and 1, OBS_2PL 0 and 1, 4,000 learners (2,000 calibration, 2,000 evaluation),
days 0-180, three cores. Jobs `python3 estimator_recovery.py --run SEED OBS`, pooled by `--report`; aggregates
`out/estimator/recovery.json`, per-job summaries `out/estimator/job-*.json`; per-claim rows stayed in the working copy
(simulated, regenerable). `checks.py StateEstimator`: 7 of 7 pass (closed-form one-answer posterior within 0.02 / 0.03 of
exact; closed form from sites equals fstep.run_gauss's own predictive to 1e-8; concentration; ordered fixed-site
decomposition; compensatory covariance through g; reference-logit claims against draws; no world field read). The full
fast suite has two failures that predate this work and are unrelated (CopyNoRetrieval mutation text and
Instrument2C source inspection, both broken by world.py's XFER wrapper).

### B.1 Verdicts (Part A.4; E3 is the primary)

| world | OBS_2PL 0 | OBS_2PL 1 | direction of E3's failure |
| --- | --- | --- | --- |
| W0 (implementation) | E3 **RECOVERED**; E3-0 RECOVERED; E3-L NOT RECOVERED (slope 1.08-1.12: means too compressed); E2 RECOVERED ABOVE 8-15 (under-confident below); E0 NOT RECOVERED (no practice term, bias -0.06 to -0.46 with count) | the same (E3-L RECOVERED ABOVE 16-31) | none: coverage 0.48-0.50 / 0.78-0.80 / 0.93-0.95, bias within +-0.04, slope 1.00-1.03, ECE <= 0.023 |
| W1 (planted static) | E3 **NOT RECOVERED** | E3 **NOT RECOVERED** | **over-confident and biased up**: 80% coverage 0.54 at 1 answer falling to 0.20 at 32+; bias +0.33 rising to +0.75 (posterior mean above s*), slope 0.63-0.89 |
| W2 (moving) | E3 **NOT RECOVERED** | E3 **NOT RECOVERED** | over-confident (80% coverage 0.45-0.57); biased up, most at low counts (+0.92 at 1 answer, +0.29 to +0.34 at 16+); the prior-only E0 is biased up by as much at 1-3 answers (+1.00) |

Every other arm reads UNCALIBRATED (W0 failed for it) or NOT RECOVERED in W1 and W2. No arm is recovered on the
simulator's answers, so by A.4 every claim from W1/W2 is labelled **insufficient** below "RECOVERED ABOVE n", which no
bin reached.

What the failures point to (diagnostics, not verdicts):
- **W1's rising upward bias is an observation-model mismatch**, the case §10 said W1 would measure: the estimator's
  reference logit (a CR item through the fitted 4PL) sits above the world's s* by more the more answers it has, i.e. the
  answers succeed more often than s* says. The fitted item difficulty b tracks delta_item (within-component median
  r = 0.52; b regressed on delta_item, extraneous load, MC and trap with component dummies: R^2 0.80, MC items
  -0.37 logits easier, traps +0.35 harder; seed 0, OBS_2PL 0, a scratch diagnostic), so the gap is in the response
  terms a 4PL cannot carry (recognition on MC, practice effort and its daily noise around tau_ref, known-state slip),
  not in the item fit. W3's probes are the next step to split it.
- **W2's low-count bias is the prior**: the stage-2 EM fits mu_k from cells pooled over the whole calibration
  period, so the prior mean is the average state, not the state at first encounter; beta (0.086-0.089 per log
  attempt) is too small to carry the growth. E0 shows the same +1.0.
- **The step**: in W0 the Laplace step over-shrinks (slope 1.08-1.12) where moment matching does not, as in
  filter-recheck; on the criterion the Laplace step is slightly *better* than moment matching (Brier -0.003 to
  -0.009, lower bound below 0 in all four cells), because it is less over-confident on these mis-specified answers.
- **Clipped sites**: fstep clips the observed information at 1e-12, so no site is negative (A3); 3.7-4.5% of E3's
  W2 sites (129,149-157,866 per job), 1.7-2.0% in W1 and 4.1-4.6% in W0 sit at that clip, i.e. would have been
  negative or zero.
- **Lazy decay** (estimator.py docstring): fstep decays a component's evidence when the component is next updated;
  the predictive before an answer reads it undecayed. The note's "decays before it is read" is not what the reused
  filter does. The claim-time posterior here matches the filter.
- Held-out next-answer log loss (A1: diagnostic only): E3 beats E0 by +0.093 to +0.101 nats per answer in W2 and
  +0.29 to +0.32 in W1, lower bounds far above 0; E3 beats E3-0 by 0.006 nats and E2 by 0.007-0.008 in W2. Next-answer
  prediction is good while the state claim is not calibrated: the adversary's central objection, observed.

### B.2 Criterion (Amendment 1): acceptance as a mastery claim

| | W1, OBS 0 | W1, OBS 1 | W2, OBS 0 | W2, OBS 1 |
| --- | --- | --- | --- | --- |
| criterion pass rate | 0.246 | 0.233 | 0.176 | 0.168 |
| oracle ECE / Brier (ceiling) | 0.017 / 0.085 | 0.016 / 0.083 | 0.002 / 0.065 | 0.002 / 0.063 |
| E3 ECE (minus oracle) | 0.250 (+0.233) | 0.245 (+0.228) | 0.100 (+0.098) | 0.098 (+0.095) |
| E3 false mastery at P >= .95 (n) | 0.495 (9,083) | 0.498 (8,611) | 0.229 (49,739) | 0.239 (49,011) |
| E3 false non-mastery at P <= .05 | 0.042 | 0.038 | 0.011 | 0.011 |
| near cut-off (oracle .2-.8): false mastery / non-mastery | 0.457 / 0.453 | 0.459 / 0.439 | 0.378 / 0.359 | 0.380 / 0.358 |
| Brier: E3, E3-L, E3-0, E0, E1, E2 | .256 .247 .261 .193 .292 .255 | .247 .238 .252 .187 .286 .246 | .114 .110 .117 .148 .330 .149 | .111 .108 .114 .144 .329 .147 |
| 1. ECE within .03 of oracle | fail | fail | fail | fail |
| 2. false mastery <= .07 every stratum | fail (all strata) | fail | fail (all strata, 0.18-0.59) | fail |
| 3. E3 beats E0 and E3-0 on Brier (lower bound > 0) | fail (E0 better by .060-.063) | fail | **pass** (E0 +.035 [+.032, +.038]; E3-0 +.004 [+.003, +.005]) | **pass** (+.033; +.003) |
| **label** | reference-practice-performance estimate | same | same | same |

False mastery is highest where the adversary predicted: low effort tercile (W1 0.77 against 0.39-0.41 in the high tercile; W2 0.34-0.40 against
0.20-0.22), high exposure (W1 0.56 against 0.40 low), and with more answers in W1 (0.38 at 1-3 answers to 0.58 at
32+: confidence grows faster than validity). The 7-day criterion (not deciding) gives E3 ECE 0.21 (W1) and 0.07-0.08
(W2). The `over > 0` stratum is unavailable (not logged). The transfer-distance version was not run.

### B.3 Support tier (A3 / A.7)

`x` is **undefined** from W1 on both settings: the fixed-site direct-only posterior's 80% coverage is below the band at
every direct-share decile (0.61-0.70 at shares below 0.4, falling to 0.10-0.29 above 0.8), so no share is "substantial".
With W1 NOT RECOVERED, every W2 claim is **insufficient** by rule (mastery claims: 49,739 and 49,011; non-mastery:
367,585 and 381,243). Descriptively, without the gate: of the W2 mastery claims at P >= .95, 47% hold under the
fixed-site direct posterior, the direct-only rerun and the widened prior (23,334 of 49,739; 23,021 of 49,011), almost
all at 16+ answers; the rest hold only with the links or the prior. The fixed-site and rerun direct decisions disagree on
3.2% of mastery claims. Mean precision shares, direct-first: direct 0.49-0.51, links 0.35-0.37 (the rest prior).

### B.4 What this earns (mechanisms.yaml)

- C0 (equation and a source per term, read levels recorded) and C1 (rivals, null, falsification signature,
  conditions) for the specification: certainty rung **C1** (integrated equals it, as the registry requires; the harness
  does not use the estimator yet).
- **isolated C2**: code matches the spec (checks.py closed-form cases; W0 RECOVERED for E3 on both settings).
- Not earned: C3 isolated (the calibration ran by its pre-stated rule but the first-encounter prior it produces is
  biased, W2), C4 (W1 does not recover, and E3 neither passes the criterion acceptance nor beats E3-L or, in W1, E0).
- Every state claim the estimator makes on simulator answers reads "reference-practice-performance estimate,
  insufficient".

### B.5 Full report (`python3 estimator_recovery.py --report`)

### OBS_2PL = 0 (seeds [0, 1]; c = 0.961)


**W0** (32000 claims; counts per bin {'0': 4565, '1': 4643, '2-3': 4541, '4-7': 4576, '8-15': 4672, '16-31': 4512, '32+': 4491})

| arm | verdict | bin 1: cov50/80/95, bias, slope, ECE | bin 2-3: cov50/80/95, bias, slope, ECE | bin 4-7: cov50/80/95, bias, slope, ECE | bin 8-15: cov50/80/95, bias, slope, ECE | bin 16-31: cov50/80/95, bias, slope, ECE | bin 32+: cov50/80/95, bias, slope, ECE |
|---|---|---|---|---|---|---|---|
| E3 | RECOVERED | 0.49/0.79/0.94, +0.03, 1.03, 0.010 | 0.49/0.79/0.95, +0.00, 1.00, 0.011 | 0.49/0.80/0.94, +0.02, 1.00, 0.015 | 0.49/0.80/0.94, -0.00, 1.02, 0.009 | 0.48/0.79/0.94, -0.00, 1.02, 0.010 | 0.49/0.78/0.94, +0.00, 1.02, 0.011 |
| E3-L | NOT RECOVERED | 0.49/0.78/0.93, +0.04, 1.12, 0.019 | 0.48/0.77/0.94, +0.02, 1.09, 0.013 | 0.47/0.78/0.93, +0.03, 1.10, 0.018 | 0.48/0.78/0.93, +0.01, 1.11, 0.012 x | 0.47/0.77/0.93, +0.01, 1.10, 0.019 x | 0.49/0.77/0.93, +0.00, 1.08, 0.009 |
| E3-0 | RECOVERED | 0.49/0.79/0.95, +0.03, 1.00, 0.008 | 0.51/0.79/0.94, +0.01, 0.99, 0.012 | 0.50/0.79/0.94, +0.02, 1.00, 0.014 | 0.50/0.79/0.94, +0.01, 1.01, 0.015 | 0.50/0.79/0.94, +0.00, 1.02, 0.005 | 0.47/0.78/0.93, +0.01, 1.02, 0.009 |
| E0 | NOT RECOVERED | 0.49/0.80/0.94, -0.06, 1.00, 0.019 | 0.50/0.81/0.95, -0.13, 0.95, 0.028 x | 0.49/0.80/0.95, -0.21, 1.04, 0.052 x | 0.49/0.79/0.95, -0.30, 0.90, 0.059 x | 0.49/0.79/0.94, -0.36, 0.87, 0.078 x | 0.48/0.78/0.94, -0.46, 0.85, 0.098 x |
| E2 | RECOVERED ABOVE 8-15 | 0.65/0.92/0.99, +0.03, 0.94, 0.062 x | 0.60/0.89/0.98, +0.00, 0.89, 0.042 x | 0.55/0.85/0.97, +0.00, 0.89, 0.030 x | 0.53/0.83/0.96, -0.01, 0.92, 0.023 | 0.51/0.81/0.95, -0.02, 0.95, 0.014 | 0.49/0.79/0.94, -0.02, 0.97, 0.012 |

**W1** (32000 claims; counts per bin {'0': 4565, '1': 4643, '2-3': 4541, '4-7': 4576, '8-15': 4672, '16-31': 4512, '32+': 4491})

| arm | verdict | bin 1: cov50/80/95, bias, slope, ECE | bin 2-3: cov50/80/95, bias, slope, ECE | bin 4-7: cov50/80/95, bias, slope, ECE | bin 8-15: cov50/80/95, bias, slope, ECE | bin 16-31: cov50/80/95, bias, slope, ECE | bin 32+: cov50/80/95, bias, slope, ECE |
|---|---|---|---|---|---|---|---|
| E3 | NOT RECOVERED | 0.31/0.54/0.72, +0.33, 0.81, 0.111 x | 0.30/0.54/0.72, +0.46, 0.89, 0.093 x | 0.27/0.48/0.66, +0.51, 0.85, 0.129 x | 0.21/0.41/0.59, +0.60, 0.81, 0.163 x | 0.15/0.28/0.44, +0.66, 0.69, 0.215 x | 0.10/0.20/0.33, +0.75, 0.63, 0.220 x |
| E3-L | UNCALIBRATED | 0.31/0.55/0.73, +0.26, 0.89, 0.098 x | 0.32/0.54/0.72, +0.39, 0.98, 0.077 x | 0.29/0.49/0.67, +0.44, 0.92, 0.118 x | 0.24/0.44/0.61, +0.53, 0.86, 0.156 x | 0.17/0.32/0.47, +0.58, 0.72, 0.211 x | 0.12/0.24/0.39, +0.66, 0.65, 0.217 x |
| E3-0 | NOT RECOVERED | 0.35/0.65/0.90, -0.09, 1.28, 0.125 x | 0.36/0.67/0.86, +0.15, 1.01, 0.047 x | 0.33/0.59/0.76, +0.32, 0.73, 0.142 x | 0.28/0.46/0.63, +0.47, 0.64, 0.203 x | 0.18/0.32/0.46, +0.57, 0.55, 0.234 x | 0.10/0.22/0.35, +0.67, 0.52, 0.225 x |
| E0 | UNCALIBRATED | 0.30/0.59/0.87, -0.36, 0.39, 0.182 x | 0.29/0.59/0.87, -0.36, 0.27, 0.177 x | 0.30/0.59/0.88, -0.34, 0.30, 0.169 x | 0.30/0.59/0.87, -0.29, 0.31, 0.160 x | 0.32/0.60/0.87, -0.33, 0.37, 0.161 x | 0.30/0.59/0.88, -0.38, 0.39, 0.185 x |
| E2 | UNCALIBRATED | 0.49/0.77/0.92, +0.24, 0.89, 0.035 x | 0.44/0.72/0.88, +0.36, 0.87, 0.070 x | 0.34/0.58/0.75, +0.40, 0.71, 0.141 x | 0.24/0.45/0.63, +0.45, 0.62, 0.191 x | 0.14/0.30/0.47, +0.49, 0.53, 0.230 x | 0.08/0.20/0.36, +0.54, 0.49, 0.228 x |

Criterion (30 days, >= 8/10 fresh CR): pass rate 0.246; oracle ECE 0.017, Brier 0.085

| arm | ECE (minus oracle) | Brier | log loss | false mastery (n at P>=.95) | false non-mastery (n at P<=.05) | near cutoff FM / FNM |
|---|---|---|---|---|---|---|
| E3 | 0.250 (+0.233) | 0.2558 | 1.3884 | 0.495 (9083) | 0.042 (11228) | 0.457 / 0.453 |
| E3-L | 0.236 (+0.219) | 0.2467 | 1.2417 | 0.494 (8091) | 0.042 (11274) | 0.459 / 0.452 |
| E3-0 | 0.216 (+0.199) | 0.2612 | 1.2916 | 0.580 (5955) | 0.069 (8227) | 0.474 / 0.490 |
| E0 | 0.080 (+0.063) | 0.1933 | 0.5798 | nan (0) | nan (0) | nan / nan |
| E2 | 0.250 (+0.233) | 0.2548 | 1.1838 | 0.523 (7198) | 0.050 (9202) | 0.459 / 0.471 |
| E1 | 0.238 (+0.221) | 0.2920 | 1.9936 | 0.619 (8194) | 0.069 (6896) | 0.478 / 0.490 |

E3 Brier gain over (lower bound > 0 = E3 better): 0 -0.0625 [-0.0700, -0.0547]; 3-0 +0.0054 [+0.0020, +0.0092]; 1 +0.0362 [+0.0326, +0.0405]; 2 -0.0010 [-0.0025, +0.0007]; 3-L -0.0091 [-0.0096, -0.0086]

E3 by stratum (false mastery at P>=.95, n_hi, TOO FEW):  bin 0: 0.461 (612); bin 1: 0.385 (768); bin 2-3: 0.383 (890); bin 4-7: 0.430 (1134); bin 8-15: 0.481 (1492); bin 16-31: 0.559 (1968); bin 32+: 0.575 (2219); MC none: 0.385 (532); MC some: 0.514 (7281); MC all: 0.406 (658); exposure low tercile: 0.398 (2135); exposure high tercile: 0.560 (4120); effort low tercile: 0.768 (1112); effort mid tercile: 0.573 (2972); effort high tercile: 0.388 (4999); any assisted: nan (0, TOO FEW); no assisted: 0.498 (8471)

Acceptance: 1 False, 2 False, 3 False -> **reference-practice-performance estimate**; failing strata: ['all: false mastery 0.495 (n_hi 9083)', 'bin 0: false mastery 0.461 (n_hi 612)', 'bin 1: false mastery 0.385 (n_hi 768)', 'bin 2-3: false mastery 0.383 (n_hi 890)', 'bin 4-7: false mastery 0.430 (n_hi 1134)', 'bin 8-15: false mastery 0.481 (n_hi 1492)', 'bin 16-31: false mastery 0.559 (n_hi 1968)', 'bin 32+: false mastery 0.575 (n_hi 2219)', 'MC none: false mastery 0.385 (n_hi 532)', 'MC some: false mastery 0.514 (n_hi 7281)', 'MC all: false mastery 0.406 (n_hi 658)', 'exposure low tercile: false mastery 0.398 (n_hi 2135)', 'exposure high tercile: false mastery 0.560 (n_hi 4120)', 'effort low tercile: false mastery 0.768 (n_hi 1112)', 'effort mid tercile: false mastery 0.573 (n_hi 2972)', 'effort high tercile: false mastery 0.388 (n_hi 4999)', 'no assisted: false mastery 0.498 (n_hi 8471)']

7-day criterion, E3 ECE (does not decide): 0.213

Support x (from W1): None; direct-only 80% coverage by direct-share decile: {'0.0': [0.6101716304896517, 7924], '0.1': [0.6628984851910468, 4423], '0.2': [0.6621180658558291, 3371], '0.3': [0.6119748594111809, 3023], '0.4': [0.4840743198407432, 3014], '0.5': [0.3809674359785014, 3163], '0.6': [0.2871880199667221, 3005], '0.7': [0.21936148300720906, 2913], '0.8': [0.1813236627379873, 1103], '0.9': [0.09836065573770492, 61]}

**W2** (720000 claims; counts per bin {'0': 6586, '1': 16961, '2-3': 28229, '4-7': 43273, '8-15': 49467, '16-31': 53747, '32+': 521737})

| arm | verdict | bin 1: cov50/80/95, bias, slope, ECE | bin 2-3: cov50/80/95, bias, slope, ECE | bin 4-7: cov50/80/95, bias, slope, ECE | bin 8-15: cov50/80/95, bias, slope, ECE | bin 16-31: cov50/80/95, bias, slope, ECE | bin 32+: cov50/80/95, bias, slope, ECE |
|---|---|---|---|---|---|---|---|
| E3 | NOT RECOVERED | 0.27/0.48/0.68, +0.92, 0.83, 0.089 x | 0.26/0.47/0.67, +0.88, 0.87, 0.077 x | 0.27/0.49/0.69, +0.75, 0.97, 0.052 x | 0.30/0.53/0.73, +0.52, 1.09, 0.027 x | 0.31/0.54/0.74, +0.29, 1.21, 0.023 x | 0.24/0.45/0.65, +0.34, 1.46, 0.032 x |
| E3-L | UNCALIBRATED | 0.26/0.48/0.68, +0.92, 0.86, 0.080 x | 0.26/0.47/0.67, +0.89, 0.91, 0.070 x | 0.26/0.47/0.67, +0.78, 1.02, 0.046 x | 0.29/0.52/0.71, +0.55, 1.14, 0.019 x | 0.30/0.53/0.72, +0.32, 1.27, 0.030 x | 0.23/0.43/0.63, +0.34, 1.52, 0.040 x |
| E3-0 | NOT RECOVERED | 0.39/0.69/0.89, +0.87, 0.71, 0.099 x | 0.37/0.65/0.85, +0.84, 0.69, 0.097 x | 0.33/0.59/0.79, +0.77, 0.77, 0.088 x | 0.35/0.60/0.79, +0.50, 0.93, 0.045 x | 0.33/0.58/0.77, +0.31, 1.14, 0.014 x | 0.27/0.49/0.70, +0.38, 1.55, 0.036 x |
| E0 | UNCALIBRATED | 0.40/0.70/0.91, +1.00, 0.86, 0.126 x | 0.40/0.70/0.91, +0.99, 0.69, 0.129 x | 0.39/0.68/0.89, +0.96, 0.48, 0.144 x | 0.46/0.75/0.93, +0.61, 0.60, 0.102 x | 0.43/0.74/0.93, +0.25, 0.38, 0.023 x | 0.30/0.59/0.87, -0.05, 0.91, 0.125 x |
| E2 | UNCALIBRATED | 0.46/0.77/0.94, +0.80, 0.92, 0.111 x | 0.42/0.70/0.89, +0.78, 0.84, 0.099 x | 0.37/0.63/0.82, +0.68, 0.83, 0.078 x | 0.35/0.61/0.80, +0.47, 0.94, 0.042 x | 0.31/0.55/0.74, +0.26, 1.09, 0.025 x | 0.13/0.24/0.36, +0.42, 1.35, 0.077 x |

Criterion (30 days, >= 8/10 fresh CR): pass rate 0.176; oracle ECE 0.002, Brier 0.065

| arm | ECE (minus oracle) | Brier | log loss | false mastery (n at P>=.95) | false non-mastery (n at P<=.05) | near cutoff FM / FNM |
|---|---|---|---|---|---|---|
| E3 | 0.100 (+0.098) | 0.1135 | 0.3696 | 0.229 (49739) | 0.011 (367585) | 0.378 / 0.359 |
| E3-L | 0.092 (+0.090) | 0.1103 | 0.3559 | 0.218 (43115) | 0.012 (368444) | 0.370 / 0.358 |
| E3-0 | 0.098 (+0.096) | 0.1174 | 0.3723 | 0.222 (27682) | 0.012 (307805) | 0.360 / 0.368 |
| E0 | 0.046 (+0.044) | 0.1482 | 0.4726 | nan (0) | nan (0) | nan / nan |
| E2 | 0.144 (+0.142) | 0.1493 | 0.8249 | 0.412 (130720) | 0.019 (380793) | 0.456 / 0.372 |
| E1 | 0.363 (+0.361) | 0.3301 | 3.4650 | 0.633 (319304) | 0.004 (200128) | 0.503 / 0.314 |

E3 Brier gain over (lower bound > 0 = E3 better): 0 +0.0347 [+0.0320, +0.0380]; 3-0 +0.0039 [+0.0031, +0.0047]; 1 +0.2166 [+0.2119, +0.2212]; 2 +0.0358 [+0.0345, +0.0373]; 3-L -0.0032 [-0.0034, -0.0031]

E3 by stratum (false mastery at P>=.95, n_hi, TOO FEW):  bin 0: nan (0, TOO FEW); bin 1: 0.714 (7, TOO FEW); bin 2-3: 0.594 (32); bin 4-7: 0.343 (105); bin 8-15: 0.341 (408); bin 16-31: 0.252 (1369); bin 32+: 0.226 (47818); MC none: 0.727 (11, TOO FEW); MC some: 0.228 (49691); MC all: 0.432 (37); exposure low tercile: 0.241 (3853); exposure high tercile: 0.246 (24013); effort low tercile: 0.342 (1618); effort mid tercile: 0.287 (11819); effort high tercile: 0.204 (36302); any assisted: 0.243 (37657); no assisted: 0.184 (12082)

Acceptance: 1 False, 2 False, 3 True -> **reference-practice-performance estimate**; failing strata: ['all: false mastery 0.229 (n_hi 49739)', 'bin 2-3: false mastery 0.594 (n_hi 32)', 'bin 4-7: false mastery 0.343 (n_hi 105)', 'bin 8-15: false mastery 0.341 (n_hi 408)', 'bin 16-31: false mastery 0.252 (n_hi 1369)', 'bin 32+: false mastery 0.226 (n_hi 47818)', 'MC some: false mastery 0.228 (n_hi 49691)', 'MC all: false mastery 0.432 (n_hi 37)', 'exposure low tercile: false mastery 0.241 (n_hi 3853)', 'exposure high tercile: false mastery 0.246 (n_hi 24013)', 'effort low tercile: false mastery 0.342 (n_hi 1618)', 'effort mid tercile: false mastery 0.287 (n_hi 11819)', 'effort high tercile: false mastery 0.204 (n_hi 36302)', 'any assisted: false mastery 0.243 (n_hi 37657)', 'no assisted: false mastery 0.184 (n_hi 12082)']

7-day criterion, E3 ECE (does not decide): 0.072

Support tiers on W2 claims (x = None): {"mastery P>=.95 (descriptive, without the W1 gate and x)": {"holds_direct_fixed_rerun_widened": 23334, "holds_full_only": 26405, "by_bin": {"0": [0, 0], "1": [0, 7], "2-3": [0, 32], "4-7": [1, 104], "8-15": [92, 316], "16-31": [716, 653], "32+": [22525, 25293]}}, "mastery P>=.95": {"n": 49739, "direct": 0, "inferred": 0, "insufficient (count bin below W1's verdict)": 49739, "fixed_site_vs_rerun_disagree": 1596, "by_bin": {"0": [0, 0, 0], "1": [0, 0, 7], "2-3": [0, 0, 32], "4-7": [0, 0, 105], "8-15": [0, 0, 408], "16-31": [0, 0, 1369], "32+": [0, 0, 47818]}}, "non-mastery P<=.05 (descriptive, without the W1 gate and x)": {"holds_direct_fixed_rerun_widened": 286485, "holds_full_only": 81100, "by_bin": {"0": [0, 3658], "1": [959, 8249], "2-3": [8434, 8431], "4-7": [18523, 8817], "8-15": [26451, 6328], "16-31": [31208, 4174], "32+": [200910, 41443]}}, "non-mastery P<=.05": {"n": 367585, "direct": 0, "inferred": 0, "insufficient (count bin below W1's verdict)": 367585, "fixed_site_vs_rerun_disagree": 12988, "by_bin": {"0": [0, 0, 3658], "1": [0, 0, 9208], "2-3": [0, 0, 16865], "4-7": [0, 0, 27340], "8-15": [0, 0, 32779], "16-31": [0, 0, 35382], "32+": [0, 0, 242353]}}}; mean shares direct-first (direct, links) [0.4912882851507999, 0.3704236103189944], links-first (links, direct) [0.3704236103189944, 0.4912882851507999]

Diagnostics (next-answer log loss gain over E0 [95%], sites clipped):
- seed 0: model {"mc_c": 0.2, "mc_d": 0.99, "cr_c": 0.0, "cr_d": 0.99, "n_cal_answers": 3492855, "n_cal_learners": 2000, "beta": 0.0879713195087661, "elo_c": 4.0, "median_lambda": 0.9348172007880757, "median_D": 0.23824553619170807, "corr_b_delta_item": 0.22430585486954102, "bkt_median_fitted": [0.17669469957287967, 0.007921872371261797, 0.3731202465963337, 0.2343144991370478]}
  - W0: E3 +0.0998 [+0.0938, +0.1049]; E3-L +0.0990 [+0.0932, +0.1041]; E3-0 +0.0866 [+0.0810, +0.0916]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.0918 [+0.0857, +0.0973]; E1 +0.0377 [+0.0332, +0.0416]; clipped {'E3': 7708, 'E3-L': 0, 'E3-0': 7280}
  - W1: E3 +0.3172 [+0.3092, +0.3253]; E3-L +0.3109 [+0.3032, +0.3187]; E3-0 +0.3375 [+0.3314, +0.3443]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.3632 [+0.3561, +0.3713]; E1 +0.1746 [+0.1689, +0.1809]; clipped {'E3': 3646, 'E3-L': 0, 'E3-0': 3277}
  - W2: E3 +0.0974 [+0.0942, +0.1005]; E3-L +0.0970 [+0.0938, +0.1000]; E3-0 +0.0915 [+0.0885, +0.0945]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.0902 [+0.0870, +0.0935]; E1 +0.0507 [+0.0475, +0.0539]; clipped {'E3': 129149, 'E3-L': 0, 'E3-0': 117004}
- seed 1: model {"mc_c": 0.2, "mc_d": 0.99, "cr_c": 0.0, "cr_d": 0.99, "n_cal_answers": 3516712, "n_cal_learners": 2000, "beta": 0.08881137886959721, "elo_c": 4.0, "median_lambda": 0.935705749299756, "median_D": 0.23887533299984648, "corr_b_delta_item": 0.3113950075602155, "bkt_median_fitted": [0.17194220139694205, 0.00756061872249904, 0.35795332509539574, 0.2365356929851517]}
  - W0: E3 +0.0964 [+0.0918, +0.1012]; E3-L +0.0958 [+0.0913, +0.1005]; E3-0 +0.0814 [+0.0772, +0.0857]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.0885 [+0.0838, +0.0936]; E1 +0.0311 [+0.0273, +0.0349]; clipped {'E3': 7716, 'E3-L': 0, 'E3-0': 6912}
  - W1: E3 +0.2938 [+0.2873, +0.3013]; E3-L +0.2894 [+0.2829, +0.2966]; E3-0 +0.3204 [+0.3142, +0.3259]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.3485 [+0.3411, +0.3550]; E1 +0.1538 [+0.1483, +0.1594]; clipped {'E3': 3163, 'E3-L': 0, 'E3-0': 2631}
  - W2: E3 +0.0926 [+0.0897, +0.0953]; E3-L +0.0922 [+0.0894, +0.0949]; E3-0 +0.0863 [+0.0836, +0.0889]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.0855 [+0.0826, +0.0883]; E1 +0.0417 [+0.0386, +0.0448]; clipped {'E3': 132658, 'E3-L': 0, 'E3-0': 117415}

### OBS_2PL = 1 (seeds [0, 1]; c = 0.939)


**W0** (32000 claims; counts per bin {'0': 4565, '1': 4643, '2-3': 4541, '4-7': 4576, '8-15': 4672, '16-31': 4512, '32+': 4491})

| arm | verdict | bin 1: cov50/80/95, bias, slope, ECE | bin 2-3: cov50/80/95, bias, slope, ECE | bin 4-7: cov50/80/95, bias, slope, ECE | bin 8-15: cov50/80/95, bias, slope, ECE | bin 16-31: cov50/80/95, bias, slope, ECE | bin 32+: cov50/80/95, bias, slope, ECE |
|---|---|---|---|---|---|---|---|
| E3 | RECOVERED | 0.49/0.79/0.94, +0.03, 1.03, 0.017 | 0.49/0.79/0.95, +0.00, 1.00, 0.017 | 0.49/0.80/0.95, +0.02, 1.00, 0.013 | 0.49/0.79/0.94, +0.00, 1.02, 0.012 | 0.49/0.79/0.94, +0.00, 1.02, 0.007 | 0.48/0.78/0.94, +0.01, 1.02, 0.006 |
| E3-L | RECOVERED ABOVE 16-31 | 0.49/0.78/0.93, +0.05, 1.11, 0.015 | 0.48/0.77/0.94, +0.03, 1.09, 0.015 | 0.47/0.78/0.93, +0.04, 1.09, 0.018 | 0.48/0.77/0.93, +0.02, 1.11, 0.011 x | 0.47/0.77/0.93, +0.02, 1.10, 0.012 | 0.48/0.77/0.93, +0.01, 1.08, 0.008 |
| E3-0 | RECOVERED | 0.49/0.79/0.94, +0.02, 0.98, 0.007 | 0.51/0.80/0.94, +0.01, 0.99, 0.010 | 0.50/0.79/0.94, +0.02, 1.00, 0.014 | 0.49/0.79/0.94, +0.00, 1.01, 0.014 | 0.50/0.79/0.94, +0.00, 1.02, 0.010 | 0.48/0.78/0.93, +0.01, 1.02, 0.008 |
| E0 | NOT RECOVERED | 0.49/0.80/0.94, -0.06, 0.99, 0.017 | 0.50/0.81/0.95, -0.13, 0.96, 0.029 x | 0.49/0.80/0.95, -0.21, 1.03, 0.049 x | 0.50/0.79/0.95, -0.30, 0.91, 0.054 x | 0.49/0.79/0.94, -0.36, 0.87, 0.072 x | 0.49/0.78/0.94, -0.46, 0.85, 0.095 x |
| E2 | RECOVERED ABOVE 8-15 | 0.64/0.91/0.99, +0.03, 0.94, 0.060 x | 0.59/0.89/0.98, +0.00, 0.89, 0.042 x | 0.55/0.85/0.97, +0.01, 0.89, 0.032 x | 0.52/0.83/0.96, -0.01, 0.92, 0.025 | 0.51/0.80/0.95, -0.01, 0.95, 0.012 | 0.48/0.79/0.94, -0.01, 0.97, 0.009 |

**W1** (32000 claims; counts per bin {'0': 4565, '1': 4643, '2-3': 4541, '4-7': 4576, '8-15': 4672, '16-31': 4512, '32+': 4491})

| arm | verdict | bin 1: cov50/80/95, bias, slope, ECE | bin 2-3: cov50/80/95, bias, slope, ECE | bin 4-7: cov50/80/95, bias, slope, ECE | bin 8-15: cov50/80/95, bias, slope, ECE | bin 16-31: cov50/80/95, bias, slope, ECE | bin 32+: cov50/80/95, bias, slope, ECE |
|---|---|---|---|---|---|---|---|
| E3 | NOT RECOVERED | 0.31/0.55/0.74, +0.27, 0.81, 0.103 x | 0.31/0.55/0.74, +0.40, 0.88, 0.092 x | 0.26/0.49/0.67, +0.44, 0.85, 0.123 x | 0.22/0.43/0.61, +0.54, 0.81, 0.155 x | 0.15/0.29/0.46, +0.60, 0.69, 0.203 x | 0.10/0.21/0.34, +0.67, 0.63, 0.209 x |
| E3-L | UNCALIBRATED | 0.31/0.55/0.74, +0.21, 0.88, 0.089 x | 0.32/0.55/0.74, +0.33, 0.97, 0.074 x | 0.28/0.50/0.68, +0.37, 0.91, 0.111 x | 0.25/0.46/0.63, +0.47, 0.87, 0.146 x | 0.18/0.33/0.50, +0.52, 0.72, 0.197 x | 0.12/0.24/0.39, +0.59, 0.65, 0.206 x |
| E3-0 | NOT RECOVERED | 0.36/0.66/0.90, -0.11, 1.29, 0.114 x | 0.38/0.69/0.87, +0.11, 1.00, 0.052 x | 0.35/0.60/0.77, +0.27, 0.75, 0.127 x | 0.30/0.49/0.65, +0.42, 0.66, 0.189 x | 0.18/0.33/0.47, +0.52, 0.56, 0.222 x | 0.09/0.22/0.37, +0.60, 0.52, 0.219 x |
| E0 | UNCALIBRATED | 0.31/0.61/0.86, -0.37, 0.46, 0.167 x | 0.31/0.60/0.88, -0.39, 0.28, 0.175 x | 0.31/0.59/0.88, -0.37, 0.39, 0.171 x | 0.31/0.59/0.87, -0.32, 0.36, 0.159 x | 0.31/0.61/0.88, -0.36, 0.37, 0.167 x | 0.30/0.59/0.89, -0.43, 0.38, 0.183 x |
| E2 | UNCALIBRATED | 0.50/0.78/0.93, +0.17, 0.87, 0.032 x | 0.46/0.73/0.89, +0.30, 0.85, 0.063 x | 0.35/0.59/0.77, +0.32, 0.71, 0.131 x | 0.25/0.47/0.65, +0.36, 0.63, 0.178 x | 0.14/0.31/0.47, +0.40, 0.52, 0.216 x | 0.08/0.20/0.36, +0.43, 0.48, 0.222 x |

Criterion (30 days, >= 8/10 fresh CR): pass rate 0.233; oracle ECE 0.016, Brier 0.083

| arm | ECE (minus oracle) | Brier | log loss | false mastery (n at P>=.95) | false non-mastery (n at P<=.05) | near cutoff FM / FNM |
|---|---|---|---|---|---|---|
| E3 | 0.245 (+0.228) | 0.2468 | 1.3324 | 0.498 (8611) | 0.038 (11806) | 0.459 / 0.439 |
| E3-L | 0.231 (+0.215) | 0.2375 | 1.1911 | 0.493 (7669) | 0.039 (11836) | 0.455 / 0.438 |
| E3-0 | 0.211 (+0.195) | 0.2523 | 1.2489 | 0.578 (5734) | 0.060 (8628) | 0.468 / 0.446 |
| E0 | 0.078 (+0.062) | 0.1870 | 0.5659 | nan (0) | nan (0) | nan / nan |
| E2 | 0.245 (+0.228) | 0.2461 | 1.1472 | 0.525 (6889) | 0.047 (9777) | 0.460 / 0.455 |
| E1 | 0.234 (+0.218) | 0.2855 | 1.9816 | 0.623 (8021) | 0.065 (7065) | 0.474 / 0.463 |

E3 Brier gain over (lower bound > 0 = E3 better): 0 -0.0598 [-0.0667, -0.0525]; 3-0 +0.0055 [+0.0019, +0.0091]; 1 +0.0386 [+0.0349, +0.0427]; 2 -0.0007 [-0.0021, +0.0007]; 3-L -0.0094 [-0.0098, -0.0089]

E3 by stratum (false mastery at P>=.95, n_hi, TOO FEW):  bin 0: 0.452 (609); bin 1: 0.393 (703); bin 2-3: 0.399 (809); bin 4-7: 0.438 (1049); bin 8-15: 0.469 (1425); bin 16-31: 0.557 (1881); bin 32+: 0.581 (2135); MC none: 0.373 (485); MC some: 0.516 (6912); MC all: 0.435 (605); exposure low tercile: 0.406 (1937); exposure high tercile: 0.562 (3963); effort low tercile: 0.770 (976); effort mid tercile: 0.560 (2806); effort high tercile: 0.407 (4829); any assisted: nan (0, TOO FEW); no assisted: 0.502 (8002)

Acceptance: 1 False, 2 False, 3 False -> **reference-practice-performance estimate**; failing strata: ['all: false mastery 0.498 (n_hi 8611)', 'bin 0: false mastery 0.452 (n_hi 609)', 'bin 1: false mastery 0.393 (n_hi 703)', 'bin 2-3: false mastery 0.399 (n_hi 809)', 'bin 4-7: false mastery 0.438 (n_hi 1049)', 'bin 8-15: false mastery 0.469 (n_hi 1425)', 'bin 16-31: false mastery 0.557 (n_hi 1881)', 'bin 32+: false mastery 0.581 (n_hi 2135)', 'MC none: false mastery 0.373 (n_hi 485)', 'MC some: false mastery 0.516 (n_hi 6912)', 'MC all: false mastery 0.435 (n_hi 605)', 'exposure low tercile: false mastery 0.406 (n_hi 1937)', 'exposure high tercile: false mastery 0.562 (n_hi 3963)', 'effort low tercile: false mastery 0.770 (n_hi 976)', 'effort mid tercile: false mastery 0.560 (n_hi 2806)', 'effort high tercile: false mastery 0.407 (n_hi 4829)', 'no assisted: false mastery 0.502 (n_hi 8002)']

7-day criterion, E3 ECE (does not decide): 0.206

Support x (from W1): None; direct-only 80% coverage by direct-share decile: {'0.0': [0.625046916051545, 7993], '0.1': [0.672294887039239, 4205], '0.2': [0.680492936579501, 3327], '0.3': [0.6321645313553608, 2966], '0.4': [0.521594684385382, 3010], '0.5': [0.39555277168806763, 3193], '0.6': [0.29868852459016393, 3050], '0.7': [0.22360457296570277, 2974], '0.8': [0.1957757920389927, 1231], '0.9': [0.27450980392156865, 51]}

**W2** (720000 claims; counts per bin {'0': 6626, '1': 16880, '2-3': 28600, '4-7': 43170, '8-15': 49327, '16-31': 53707, '32+': 521690})

| arm | verdict | bin 1: cov50/80/95, bias, slope, ECE | bin 2-3: cov50/80/95, bias, slope, ECE | bin 4-7: cov50/80/95, bias, slope, ECE | bin 8-15: cov50/80/95, bias, slope, ECE | bin 16-31: cov50/80/95, bias, slope, ECE | bin 32+: cov50/80/95, bias, slope, ECE |
|---|---|---|---|---|---|---|---|
| E3 | NOT RECOVERED | 0.29/0.51/0.72, +0.83, 0.81, 0.084 x | 0.29/0.51/0.71, +0.78, 0.87, 0.068 x | 0.30/0.53/0.73, +0.66, 0.97, 0.045 x | 0.33/0.57/0.76, +0.44, 1.07, 0.017 x | 0.33/0.57/0.76, +0.22, 1.20, 0.035 x | 0.25/0.46/0.66, +0.30, 1.43, 0.037 x |
| E3-L | UNCALIBRATED | 0.29/0.51/0.72, +0.83, 0.84, 0.075 x | 0.28/0.51/0.71, +0.80, 0.90, 0.060 x | 0.29/0.51/0.71, +0.70, 1.01, 0.039 x | 0.32/0.55/0.75, +0.47, 1.13, 0.011 x | 0.31/0.55/0.75, +0.25, 1.26, 0.042 x | 0.23/0.44/0.64, +0.31, 1.49, 0.044 x |
| E3-0 | NOT RECOVERED | 0.43/0.72/0.91, +0.79, 0.75, 0.091 x | 0.39/0.68/0.87, +0.74, 0.69, 0.085 x | 0.36/0.62/0.82, +0.68, 0.78, 0.076 x | 0.36/0.62/0.82, +0.42, 0.94, 0.033 x | 0.35/0.60/0.79, +0.24, 1.14, 0.026 x | 0.27/0.51/0.71, +0.34, 1.52, 0.041 x |
| E0 | UNCALIBRATED | 0.42/0.74/0.93, +0.94, 0.93, 0.120 x | 0.42/0.73/0.92, +0.91, 0.73, 0.120 x | 0.40/0.70/0.91, +0.89, 0.53, 0.132 x | 0.47/0.76/0.94, +0.54, 0.65, 0.091 x | 0.43/0.74/0.94, +0.19, 0.46, 0.020 x | 0.31/0.59/0.87, -0.07, 0.92, 0.125 x |
| E2 | UNCALIBRATED | 0.50/0.81/0.95, +0.70, 0.89, 0.103 x | 0.45/0.74/0.91, +0.68, 0.83, 0.089 x | 0.40/0.67/0.85, +0.59, 0.83, 0.069 x | 0.38/0.64/0.82, +0.39, 0.93, 0.031 x | 0.32/0.57/0.76, +0.18, 1.08, 0.033 x | 0.13/0.24/0.36, +0.39, 1.32, 0.075 x |

Criterion (30 days, >= 8/10 fresh CR): pass rate 0.168; oracle ECE 0.002, Brier 0.063

| arm | ECE (minus oracle) | Brier | log loss | false mastery (n at P>=.95) | false non-mastery (n at P<=.05) | near cutoff FM / FNM |
|---|---|---|---|---|---|---|
| E3 | 0.098 (+0.095) | 0.1108 | 0.3615 | 0.239 (49011) | 0.011 (381243) | 0.380 / 0.358 |
| E3-L | 0.091 (+0.088) | 0.1077 | 0.3482 | 0.228 (42450) | 0.011 (381976) | 0.374 / 0.360 |
| E3-0 | 0.095 (+0.093) | 0.1140 | 0.3619 | 0.228 (27379) | 0.012 (324381) | 0.363 / 0.376 |
| E0 | 0.046 (+0.044) | 0.1439 | 0.4623 | nan (0) | nan (0) | nan / nan |
| E2 | 0.142 (+0.140) | 0.1470 | 0.8263 | 0.423 (128546) | 0.018 (393204) | 0.457 / 0.370 |
| E1 | 0.362 (+0.359) | 0.3285 | 3.4806 | 0.642 (314952) | 0.003 (208214) | 0.502 / 0.343 |

E3 Brier gain over (lower bound > 0 = E3 better): 0 +0.0331 [+0.0298, +0.0362]; 3-0 +0.0031 [+0.0024, +0.0038]; 1 +0.2177 [+0.2124, +0.2225]; 2 +0.0361 [+0.0348, +0.0373]; 3-L -0.0031 [-0.0032, -0.0030]

E3 by stratum (false mastery at P>=.95, n_hi, TOO FEW):  bin 0: 1.000 (1, TOO FEW); bin 1: 0.600 (5, TOO FEW); bin 2-3: 0.488 (41); bin 4-7: 0.423 (137); bin 8-15: 0.362 (437); bin 16-31: 0.270 (1314); bin 32+: 0.236 (47076); MC none: 0.588 (17, TOO FEW); MC some: 0.238 (48972); MC all: 0.381 (21, TOO FEW); exposure low tercile: 0.252 (3824); exposure high tercile: 0.257 (23228); effort low tercile: 0.357 (1719); effort mid tercile: 0.299 (11823); effort high tercile: 0.213 (35469); any assisted: 0.252 (37651); no assisted: 0.195 (11359)

Acceptance: 1 False, 2 False, 3 True -> **reference-practice-performance estimate**; failing strata: ['all: false mastery 0.239 (n_hi 49011)', 'bin 2-3: false mastery 0.488 (n_hi 41)', 'bin 4-7: false mastery 0.423 (n_hi 137)', 'bin 8-15: false mastery 0.362 (n_hi 437)', 'bin 16-31: false mastery 0.270 (n_hi 1314)', 'bin 32+: false mastery 0.236 (n_hi 47076)', 'MC some: false mastery 0.238 (n_hi 48972)', 'exposure low tercile: false mastery 0.252 (n_hi 3824)', 'exposure high tercile: false mastery 0.257 (n_hi 23228)', 'effort low tercile: false mastery 0.357 (n_hi 1719)', 'effort mid tercile: false mastery 0.299 (n_hi 11823)', 'effort high tercile: false mastery 0.213 (n_hi 35469)', 'any assisted: false mastery 0.252 (n_hi 37651)', 'no assisted: false mastery 0.195 (n_hi 11359)']

7-day criterion, E3 ECE (does not decide): 0.071

Support tiers on W2 claims (x = None): {"mastery P>=.95 (descriptive, without the W1 gate and x)": {"holds_direct_fixed_rerun_widened": 23021, "holds_full_only": 25990, "by_bin": {"0": [0, 1], "1": [0, 5], "2-3": [0, 41], "4-7": [0, 137], "8-15": [100, 337], "16-31": [675, 639], "32+": [22246, 24830]}}, "mastery P>=.95": {"n": 49011, "direct": 0, "inferred": 0, "insufficient (count bin below W1's verdict)": 49011, "fixed_site_vs_rerun_disagree": 1582, "by_bin": {"0": [0, 0, 1], "1": [0, 0, 5], "2-3": [0, 0, 41], "4-7": [0, 0, 137], "8-15": [0, 0, 437], "16-31": [0, 0, 1314], "32+": [0, 0, 47076]}}, "non-mastery P<=.05 (descriptive, without the W1 gate and x)": {"holds_direct_fixed_rerun_widened": 302157, "holds_full_only": 79086, "by_bin": {"0": [0, 3874], "1": [1401, 8156], "2-3": [9237, 8445], "4-7": [19541, 8508], "8-15": [27496, 6067], "16-31": [32354, 4012], "32+": [212128, 40024]}}, "non-mastery P<=.05": {"n": 381243, "direct": 0, "inferred": 0, "insufficient (count bin below W1's verdict)": 381243, "fixed_site_vs_rerun_disagree": 13654, "by_bin": {"0": [0, 0, 3874], "1": [0, 0, 9557], "2-3": [0, 0, 17682], "4-7": [0, 0, 28049], "8-15": [0, 0, 33563], "16-31": [0, 0, 36366], "32+": [0, 0, 252152]}}}; mean shares direct-first (direct, links) [0.49540002084583823, 0.3662266394928612], links-first (links, direct) [0.3662266394928612, 0.49540002084583823]

Diagnostics (next-answer log loss gain over E0 [95%], sites clipped):
- seed 0: model {"mc_c": 0.2, "mc_d": 0.99, "cr_c": 0.0, "cr_d": 0.99, "n_cal_answers": 3493796, "n_cal_learners": 2000, "beta": 0.08672844469123035, "elo_c": 4.0, "median_lambda": 0.9356323312471642, "median_D": 0.24845384325924924, "corr_b_delta_item": 0.24734972531973648, "corr_loga_item_a": 0.13656170091318476, "bkt_median_fitted": [0.17031984797761304, 0.008240657964682967, 0.3561591823656286, 0.2425166127756455]}
  - W0: E3 +0.0998 [+0.0935, +0.1052]; E3-L +0.0991 [+0.0930, +0.1045]; E3-0 +0.0867 [+0.0808, +0.0917]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.0919 [+0.0854, +0.0976]; E1 +0.0379 [+0.0333, +0.0416]; clipped {'E3': 8552, 'E3-L': 0, 'E3-0': 8195}
  - W1: E3 +0.3192 [+0.3099, +0.3273]; E3-L +0.3132 [+0.3042, +0.3209]; E3-0 +0.3387 [+0.3300, +0.3451]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.3652 [+0.3555, +0.3728]; E1 +0.1775 [+0.1703, +0.1829]; clipped {'E3': 3763, 'E3-L': 0, 'E3-0': 3388}
  - W2: E3 +0.1005 [+0.0975, +0.1039]; E3-L +0.1001 [+0.0971, +0.1035]; E3-0 +0.0946 [+0.0916, +0.0979]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.0933 [+0.0903, +0.0968]; E1 +0.0533 [+0.0500, +0.0567]; clipped {'E3': 154145, 'E3-L': 0, 'E3-0': 142836}
- seed 1: model {"mc_c": 0.2, "mc_d": 0.99, "cr_c": 0.0, "cr_d": 0.99, "n_cal_answers": 3518526, "n_cal_learners": 2000, "beta": 0.08556991749425558, "elo_c": 4.0, "median_lambda": 0.9366921660637415, "median_D": 0.23942566215946226, "corr_b_delta_item": 0.331281974612811, "corr_loga_item_a": 0.11461834178822006, "bkt_median_fitted": [0.17614518743016083, 0.007251071193819334, 0.3492040443139638, 0.2514408893175974]}
  - W0: E3 +0.0978 [+0.0929, +0.1027]; E3-L +0.0972 [+0.0925, +0.1020]; E3-0 +0.0829 [+0.0786, +0.0874]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.0898 [+0.0847, +0.0949]; E1 +0.0332 [+0.0294, +0.0370]; clipped {'E3': 8817, 'E3-L': 0, 'E3-0': 8137}
  - W1: E3 +0.2942 [+0.2857, +0.3016]; E3-L +0.2895 [+0.2814, +0.2966]; E3-0 +0.3192 [+0.3118, +0.3253]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.3474 [+0.3391, +0.3546]; E1 +0.1557 [+0.1491, +0.1615]; clipped {'E3': 3460, 'E3-L': 0, 'E3-0': 2854}
  - W2: E3 +0.0941 [+0.0907, +0.0974]; E3-L +0.0938 [+0.0904, +0.0970]; E3-0 +0.0877 [+0.0845, +0.0908]; E0 +0.0000 [+0.0000, +0.0000]; E2 +0.0866 [+0.0832, +0.0900]; E1 +0.0428 [+0.0395, +0.0462]; clipped {'E3': 157866, 'E3-L': 0, 'E3-0': 144132}


## Part C. Triage down the ladder; each step's rule written before it was run

Acceptance criteria (Part A.4, A.6) are unchanged. Same spent seeds (0, 1), at most three cores.

### C.1 Step 1, code: decay before read, composite items (rule written 4 Nov, before any step-1 run)

- **Decay before read.** Before an answer is read (the predictive) and at claim time, every component's evidence of
  that learner is decayed to the current time by the filter's curve (`gstate.retention`); the update then adds the new
  site to the decayed evidence (unchanged). `fstep.run_gauss` decays only at a component's next update, and it is not
  edited (filter-recheck's code). The filter is therefore re-implemented once in estimator.py (dense, one factor,
  multi-component attempts), with `decay_read` a switch; with it off it must equal `fstep.run_gauss` to 1e-9
  (checks.py), and the claim-time posterior keeps being computed from the same sites.
- **Composite items.** A composite answer enters with its components, as world.py maps them (`w.hyper[e]`, item
  metadata: the curriculum names the components a composite exercises), under gstate's compensatory rule (the
  predictor is the mean of its components' states, each slot's site at precision J / nS). Calibration (JML, cells,
  filter refit) uses them too. **Amended (4 Nov, after the first composite calibrations proved too slow and before any composite
  variant had produced an output):** stage 1 (JML) and stage 2 (cells, EM) use the single-component answers, as the
  first build did, because `calibrate._scoring` does not converge on composite items within its 100 iterations (a
  calibration 6.6x as costly; profiled on a 300-learner subset); composite items start at a = 1 and b from their
  proportion correct, and the stage-3 filter refit (a, b, beta on the filter's state) and the estimator use every
  answer. E1 (BKT) and E2 (Elo) keep single-component answers.
- **Variants**, on cached world runs (the world, truth, criterion and oracle are generated once per seed and OBS_2PL;
  the cache is the first run's procedure exactly): `lazy-single` (the first run; must reproduce Part B), `read-single`
  (decay fix only), `lazy-comp` (composites only), `read-comp` (both).
- **W0 must still pass** (E3 RECOVERED) for a variant to be read; otherwise that variant is UNCALIBRATED and stops.
- **Reported:** E3's W1 coverage and bias per bin and verdict for every variant, and the share of the first run's W1
  loss each fix removes, per bin with 1+ answers: coverage share `(cov80_v - cov80_base) / (0.80 - cov80_base)`,
  bias share `(bias_base - bias_v) / bias_base`, with `base` = `lazy-single`; then their mean over bins. W2 and the
  criterion are reported for every variant and decide nothing new.

### C.2 Step 2, W3 probes on W1 (rule written 4 Nov, before any step-2 run)

- Estimator: the step-1 variant `read-comp` if its W0 passes, else `lazy-single`. OBS_2PL 0 (both seeds; OBS_2PL 1
  behaved the same in Part B). World to day 90 only; calibration on the calibration cohort's answers on days 0-89, so
  a **probe base** (nothing off) is run under the same procedure and is what each probe is compared with.
- Probes, one term off at a time, in the world (so both the calibration answers and W1's answers change; s* keeps its
  definition): **memory/retrieval** `MEM_FAST = MEM_DUR = 0`; **cognitive load** `GAMMA_R = 0`; **idio**
  `IDIO_SD = 0`; **effort variation** (within-learner) `DAILY_SD = STATE_SD = 0`; **MC guessing** (and recognition,
  which rides on the MC format) `MC_SHARE = 0`, every item CR; **within-task learning** `G_PRACTICE = 0`;
  **assistance** `HELP_PROP = PARENT_HELP = 0`. Note: W1's answers come from `answer_short`, which has no memory,
  load, assistance or learning term, so for those four probes only the calibration answers change.
- Reported per probe: E3 and E3-L 50/80/95% coverage, bias and slope per bin, verdict.
- Pre-stated reading, at 16+ answers (bins 16-31 and 32+ pooled), against the probe base: a term **accounts for** the
  gap if switching it off brings E3's 80% coverage to >= 0.75 and |bias| <= 0.10; it **contributes** if it removes at
  least 25% of the base's coverage shortfall (0.80 - cov80) or of its bias; otherwise **not this term**. The direction
  of every change is reported.

### C.3 Step 3, the first-encounter prior for W2 (rule written 4 Nov, before any step-3 run; run only after C.1-C.2 are read)

- Change: the population prior (stage-2 EM) is fitted on cells built only from each calibration (learner,
  component)'s **first 3 answers** (every slot's rank below 3), so `mu_k`, `lambda_k`, `D_k` describe the state when a
  component is first met; growth after that is carried by `beta x` and the filter. Everything else as the step-1
  estimator (`-fe` variants of `lazy-single` and `read-comp`).
- Run on the cached full worlds (seeds 0-1, OBS_2PL 0 and 1): W0 must pass; W1 and W2 reported with Part A's verdicts
  and the criterion acceptance (unchanged). Reported against the same variant without `-fe`: E3's W2 bias and 80%
  coverage at 1, 2-3 and 4-7 answers, and E0's W2 bias there (the prior alone).


## Part D. Triage results

Run 4 Nov on the cached worlds (seeds 0-1; OBS_2PL 0 and 1 for step 1, 0 for step 2). `lazy-single` reproduces Part B
exactly (W1 80% coverage .54/.54/.48/.41/.28/.20, bias +.33 to +.75; same W2 and criterion numbers), so the caches
and the new code path are faithful. `checks.py StateEstimator`: 9 of 9 (the own filter equals fstep.run_gauss to
1e-9 on single and composite attempts with decay-at-read off; decay-at-read matches its closed form and widens the
posterior after a gap). Aggregates: `out/estimator/triage.json`, per-job `out/estimator/triage/`. Several jobs were
killed for memory (other agents' runs shared the 15 GB) and re-run unchanged at lower concurrency; no output came
from a killed job.

### D.1 Step 1: the two code fixes remove almost none of the W1 loss

W0 stays **RECOVERED** under every variant (both OBS_2PL settings). W1 stays **NOT RECOVERED**: the share of the first
run's W1 loss removed, mean over bins with 1+ answers, is coverage -0.03 to +0.01 and bias -0.00 to +0.01 for every
variant. That is expected for the decay fix, because W1's answers are all given on the claim day, and it shows that
the composite items' extra calibration information does not touch W1's gap. In W2 the two fixes pull opposite ways:
- the **decay fix** helps slightly: W2 false mastery at P >= .95 falls from .229 to .208 (OBS_2PL 0) and from .239 to
  .217 (OBS_2PL 1); Brier gain over E0 rises from +.035 to +.037;
- **composite items** make W2 worse: bias at 1 answer rises from +0.92 to +1.09, 80% coverage falls from .48 to .37,
  false mastery rises to .29-.31. Why is not established: the prior is still fitted on single-component answers
  (C.1 amendment), so the rise comes from the composite sites (a composite success, predicted from the mean of its
  components, also raises a newly met component) or from the answer counts, which now include composite answers and
  so move claims between bins. Read as a W2 diagnostic only; nothing in C.1 decides on W2.
The criterion acceptance fails for every variant, as before (W1 ECE .23 above the oracle, false mastery .49-.50; W2
.09-.12 above, .21-.31).

### D.2 Step 2: the W3 probes. MC guessing and recognition carry the bias; no probed term carries the over-confidence

At 16+ answers against the probe base (E3 80% coverage .23, bias +0.75, slope 0.66):
- **MC guessing and recognition** (every item CR) **contributes**: bias +0.75 -> +0.15 (80% of it removed) and
  coverage .23 -> .31 (14% of the shortfall). The direction fits: on MC items the simulator's recognition and the
  guessing floor raise success in a way the 4PL's single lower asymptote does not capture, so the CR reference
  logit is read too high.
- **Memory, cognitive load, idio, within-learner effort variation and assistance: not this term** (each moves
  coverage by under 0.03 and bias by under 0.07; for memory, load and assistance only the calibration answers changed,
  since `answer_short` has none of them).
- **Within-task learning off** (`G_PRACTICE = 0`): not this term at 16+, and worse at low counts (coverage .30-.32,
  bias +0.9 at every count): with no practice growth the prior fitted on calibration answers no longer matches the
  learners' level, the same prior problem as W2.
- **What is left after MC is switched off**: coverage still .31 at 16+ and slope 0.65 (posterior means spread wider
  than the truth). No probed term explains it. Terms not probed that could: the known-state switch (kappa, SLIP),
  intuitive traps, and the scale mapping from the 4PL to the reference logit (a_ref, below the world's
  discrimination of 1 because the 4PL's slope absorbs the response noise).
- **E3-L** behaves the same way (16+: coverage .27 -> .34 and bias +0.68 -> +0.20 with MC off) and fails W0 in every
  probe world but the learning-off one.

#### Step 1, OBS_2PL = 0

| variant | W0 E3 | W1 E3 verdict | W1 E3 cov80 by bin (1 .. 32+) | W1 E3 bias by bin | share of W1 loss removed (cov, bias) | W2 E3 verdict | W1 / W2 false mastery |
|---|---|---|---|---|---|---|---|
| lazy-single | RECOVERED | NOT RECOVERED | 0.54 0.54 0.48 0.41 0.28 0.20 | +0.33 +0.46 +0.51 +0.60 +0.66 +0.75 | +0.000, +0.000 | NOT RECOVERED | 0.495 / 0.229 |
| read-single | RECOVERED | NOT RECOVERED | 0.54 0.54 0.48 0.41 0.28 0.20 | +0.33 +0.46 +0.51 +0.60 +0.66 +0.75 | +0.011, -0.002 | NOT RECOVERED | 0.495 / 0.208 |
| lazy-comp | RECOVERED | NOT RECOVERED | 0.52 0.51 0.47 0.41 0.29 0.21 | +0.35 +0.46 +0.50 +0.58 +0.63 +0.71 | -0.030, +0.010 | NOT RECOVERED | 0.492 / 0.308 |
| read-comp | RECOVERED | NOT RECOVERED | 0.52 0.51 0.47 0.41 0.29 0.21 | +0.35 +0.46 +0.50 +0.58 +0.63 +0.71 | -0.024, +0.011 | NOT RECOVERED | 0.492 / 0.294 |

#### Step 1, OBS_2PL = 1

| variant | W0 E3 | W1 E3 verdict | W1 E3 cov80 by bin (1 .. 32+) | W1 E3 bias by bin | share of W1 loss removed (cov, bias) | W2 E3 verdict | W1 / W2 false mastery |
|---|---|---|---|---|---|---|---|
| lazy-single | RECOVERED | NOT RECOVERED | 0.55 0.55 0.49 0.43 0.29 0.21 | +0.27 +0.40 +0.44 +0.54 +0.60 +0.67 | +0.000, +0.000 | NOT RECOVERED | 0.498 / 0.239 |
| read-single | RECOVERED | NOT RECOVERED | 0.55 0.55 0.49 0.44 0.29 0.21 | +0.27 +0.40 +0.44 +0.54 +0.60 +0.68 | +0.014, -0.001 | NOT RECOVERED | 0.498 / 0.217 |
| lazy-comp | RECOVERED | NOT RECOVERED | 0.53 0.53 0.48 0.43 0.30 0.22 | +0.30 +0.41 +0.43 +0.52 +0.57 +0.64 | -0.024, +0.001 | NOT RECOVERED | 0.495 / 0.310 |
| read-comp | RECOVERED | NOT RECOVERED | 0.53 0.53 0.48 0.43 0.30 0.22 | +0.30 +0.41 +0.43 +0.52 +0.57 +0.64 | -0.015, +0.003 | NOT RECOVERED | 0.494 / 0.297 |

#### Step 2, W3 probes on W1 (OBS_2PL 0, estimator read-comp, world to day 90)

| probe | E3 W0 | E3 W1 verdict | E3 cov80 by bin (1 .. 32+) | E3 bias by bin | E3 16+: cov50/80/95, bias, slope | reading (cov share, bias share) | E3-L 16+: cov80, bias |
|---|---|---|---|---|---|---|---|
| base | RECOVERED | NOT RECOVERED | 0.53 0.53 0.47 0.40 0.27 0.19 | +0.32 +0.47 +0.54 +0.64 +0.71 +0.80 | 0.12/0.23/0.37, +0.75, 0.66 | - | 0.27, +0.68 |
| memory | RECOVERED | NOT RECOVERED | 0.51 0.52 0.45 0.41 0.28 0.20 | +0.33 +0.45 +0.53 +0.63 +0.68 +0.77 | 0.12/0.24/0.38, +0.73, 0.67 | not this term (+0.02, +0.03) | 0.28, +0.65 |
| load | RECOVERED | NOT RECOVERED | 0.55 0.55 0.48 0.40 0.26 0.18 | +0.32 +0.44 +0.53 +0.65 +0.72 +0.80 | 0.11/0.22/0.36, +0.76, 0.64 | not this term (-0.01, -0.01) | 0.26, +0.67 |
| idio | RECOVERED | NOT RECOVERED | 0.52 0.52 0.45 0.40 0.28 0.19 | +0.34 +0.46 +0.53 +0.65 +0.72 +0.81 | 0.12/0.23/0.38, +0.76, 0.66 | not this term (+0.01, -0.02) | 0.27, +0.69 |
| effort | RECOVERED | NOT RECOVERED | 0.51 0.52 0.46 0.38 0.27 0.19 | +0.34 +0.48 +0.55 +0.65 +0.71 +0.82 | 0.11/0.23/0.37, +0.77, 0.67 | not this term (-0.00, -0.02) | 0.27, +0.69 |
| mc | RECOVERED | NOT RECOVERED | 0.57 0.58 0.53 0.46 0.35 0.26 | -0.05 +0.06 +0.09 +0.13 +0.11 +0.19 | 0.16/0.31/0.47, +0.15, 0.65 | contributes (+0.14, +0.80) | 0.34, +0.20 |
| learning | RECOVERED | NOT RECOVERED | 0.30 0.31 0.30 0.32 0.30 0.26 | +0.94 +0.92 +0.89 +0.86 +0.78 +0.77 | 0.15/0.28/0.41, +0.78, 0.51 | not this term (+0.09, -0.03) | 0.30, +0.75 |
| assistance | RECOVERED | NOT RECOVERED | 0.56 0.55 0.47 0.39 0.25 0.17 | +0.36 +0.50 +0.59 +0.71 +0.76 +0.85 | 0.10/0.21/0.35, +0.81, 0.63 | not this term (-0.03, -0.07) | 0.25, +0.74 |


### D.3 Step 3: the first-encounter prior fixes the prior, not the estimator's low-count bias

Run after D.1-D.2 were read, on the same caches (C.3's rule). W0 stays RECOVERED; W1 and W2 stay NOT RECOVERED.
- **The prior itself is corrected**: E0's W2 bias at 1 answer falls from +1.00 to +0.31 (OBS_2PL 0) and from +0.94 to
  +0.19 (OBS_2PL 1); at 4-7 answers from +0.96 to +0.24.
- **E3's bias barely moves**: +0.92 -> +0.84 at 1 answer, +0.75 -> +0.65 at 4-7 (OBS_2PL 0). The answers themselves
  pull the posterior up by about half a logit, which is what D.2 found in W1 (MC guessing and recognition read as
  competence). 80% coverage rises from .48 to .61 at 1 answer; W2 false mastery from .229 to .198; ECE above the
  oracle from +.098 to +.078.
- In W1 it removes 23-29% of the coverage loss and 66-76% of the bias (mean over bins), mostly at 1-7 answers (bias
  at 1 answer -0.19 to -0.23, now slightly below truth); at 16+ the bias stays +0.43 to +0.60.
- With composites (`read-comp-fe`) the gains are smaller (bin 1 bias +1.04, coverage .49).
- The criterion acceptance still fails everywhere (false mastery .54 in W1 and .20-.29 in W2, against .07).

#### Step 3, first-encounter prior, OBS_2PL = 0

| variant | W0 E3 | W1 E3 | W2 E3 | W2 bin 1: E3 bias / cov80 / E0 bias | bin 2-3 | bin 4-7 | W2 false mastery, ECE - oracle |
|---|---|---|---|---|---|---|---|
| lazy-single | RECOVERED | NOT RECOVERED | NOT RECOVERED | +0.92 / 0.48 / +1.00 | +0.88 / 0.47 / +0.99 | +0.75 / 0.49 / +0.96 | 0.229, +0.098 |
| lazy-single-fe | RECOVERED | NOT RECOVERED | NOT RECOVERED | +0.84 / 0.61 / +0.31 | +0.80 / 0.59 / +0.30 | +0.65 / 0.59 / +0.24 | 0.198, +0.078 |
| read-comp | RECOVERED | NOT RECOVERED | NOT RECOVERED | +1.09 / 0.37 / +1.25 | +1.06 / 0.38 / +1.15 | +0.92 / 0.41 / +1.22 | 0.294, +0.115 |
| read-comp-fe | RECOVERED | NOT RECOVERED | NOT RECOVERED | +1.04 / 0.49 / +0.58 | +0.94 / 0.51 / +0.44 | +0.82 / 0.52 / +0.49 | 0.280, +0.109 |

#### Step 3, first-encounter prior, OBS_2PL = 1

| variant | W0 E3 | W1 E3 | W2 E3 | W2 bin 1: E3 bias / cov80 / E0 bias | bin 2-3 | bin 4-7 | W2 false mastery, ECE - oracle |
|---|---|---|---|---|---|---|---|
| lazy-single | RECOVERED | NOT RECOVERED | NOT RECOVERED | +0.83 / 0.51 / +0.94 | +0.78 / 0.51 / +0.91 | +0.66 / 0.53 / +0.89 | 0.239, +0.095 |
| lazy-single-fe | RECOVERED | NOT RECOVERED | NOT RECOVERED | +0.76 / 0.63 / +0.19 | +0.71 / 0.62 / +0.17 | +0.57 / 0.62 / +0.12 | 0.202, +0.076 |
| read-comp | RECOVERED | NOT RECOVERED | NOT RECOVERED | +1.00 / 0.41 / +1.21 | +0.96 / 0.42 / +1.06 | +0.82 / 0.45 / +1.15 | 0.297, +0.111 |
| read-comp-fe | RECOVERED | NOT RECOVERED | NOT RECOVERED | +0.97 / 0.51 / +0.50 | +0.85 / 0.54 / +0.31 | +0.73 / 0.55 / +0.38 | 0.288, +0.103 |

### D.4 Where this leaves the estimator

The ladder steps named have been run. What they establish, on the simulator's answers:
1. The two code fixes are correct (checks.py) and change W1 by under 0.03 in coverage. Decay before read is kept, since
   it is what the design specifies and it helps W2 slightly; composites are not adopted until their W2 effect is
   understood.
2. The upward bias is mostly the observation model: the 4PL reads MC guessing and recognition as competence (80% of
   W1's 16+ bias). The candidate change is a format-specific observation term (recognition as a separate MC
   component, or a fitted MC/CR difficulty offset per component), which is the observation-measurement record's
   question and would be a change of form, not a fix.
3. The over-confidence (coverage .31 at 16+ with MC off, slope 0.65) is not any probed nuisance term. The next
   candidates are the known-state switch (a binary component the Gaussian state cannot carry), traps, and the 4PL-to-
   reference scale.
4. The first-encounter prior is the right prior (E0 bias +1.0 -> +0.2/+0.3) and does not by itself recover W2.
Every claim remains a reference-practice-performance estimate, support tier insufficient. No rung moves.

### C.4 Step 4 (continued; rules written 4 Nov, before any step-4 code ran)

**(a) A format-specific MC observation term.** For multiple-choice items the 4PL's lower asymptote becomes
`c_MC,k = c0 + (1 - c0) rho_k`: a guessing floor `c0` plus a recognition offset `rho_k` per component.
- `c0 = 0.18` = world.py's `OBS_C_MC`, the TIMSS 2019 G4 3PL median (observation-measurement record, read FULL;
  screened clean under). It is used under both OBS_2PL settings, as a platform would use a published
  value (the OBS_2PL-off world's own floor is .25, so there it is a misspecification on purpose).
- `rho_k` is **fitted**, not read. The record gives recognition's form only: `FAM_REC f (1 - lure)` (response.py),
  with `FAM_REC` = 0.6 an unsourced judgement constant, `f` a hidden per-learner familiarity state and `lure` a hidden
  per-item draw. Reading them would give the estimator the generator's hidden state. So `rho_k` is chosen per component
  on the calibration cohort by profile likelihood on the grid {0, .05, ..., .60} (stage-1 predictor, MC answers of
  that component), after the two c/d rounds and before the final stage-1 fit, cells and filter refit; CR items and the
  reference logit are unchanged.
- Estimator: `read-single-fe-mc` (decay before read, single-component answers, first-encounter prior, plus the MC
  term), against `read-single-fe` (the same without it). Both are run on W0 and W1 of the cached full worlds (seeds 0-1,
  OBS_2PL 0 and 1); W2 is not run for them.
- **Pass rule (the coordinator's, pre-stated):** at 16+ answers (bins 16-31 and 32+ pooled), E3's W1 |bias| <= 0.25
  and 80% coverage >= 0.65, on each OBS_2PL setting; W0 must stay RECOVERED. Part A's verdicts and acceptance are
  unchanged and are reported beside it.

**(b) Three probes for the over-confidence, on W1** (C.2's procedure: OBS_2PL 0, seeds 0-1, world to day 90,
estimator `read-comp` so the probe base of C.2 is the comparison; C.2's reading rule at 16+):
- **known-state switch** off: `USE_KNOWN = 0` (s* follows, since its kappa is world.known);
- **traps** off: `TRAP_SHARE = 0` (no intuitive-trap items; the draw is still made, so the stream is unchanged);
- **scale mapping** (an estimator-side oracle probe, no world change): on the probe base's W1 claims, an affine map
  `s* ~ alpha + beta s^` is fitted by least squares at 16+ on the even learners and applied to the posterior mean and
  interval bounds of the odd learners. If the 80% coverage at 16+ then reaches >= 0.75 with |bias| <= 0.10, the
  scale mapping **accounts for** the over-confidence; if it removes >= 25% of the base's shortfall it **contributes**.
  It uses the truth, so it diagnoses and is never an estimator.

**(c) Why composite items make W2 worse: bug check first.**
- **Differential native test (W0-comp).** On the evaluation cohort's real W2 layout (every answer, composites
  included, seed 0, OBS_2PL 0), answers are regenerated from E3's own model at the `read-comp` fit (static g, u;
  composites by the compensatory mean of their components, as the estimator assumes). The claims at W2's snapshot days
  are scored twice on those same native answers: with composite rows and with them removed. Under a correct
  implementation the composite answers are true under the model and can only help. **Bug suspected** if, with
  composites, any bin with 1+ answers is worse than without by more than 0.05 in 80% coverage or 0.05 in |bias|.
  Then the code is inspected before anything is read as a model finding.
- **If no bug:** on the real W2 (seed 0, OBS_2PL 0, `read-comp`), E3's bias and coverage by bin, split by whether
  the component had any composite answer before the claim. The candidate model reading is written down beside it
  before it is looked at: world.py answers a composite with no known-state term (`kn = 0`) and at level
  `0.5 min + 0.5 mean` of its components' theta (`elements`), against the estimator's compensatory mean of s.

### C.4d A correction to Part A.1's reference item (rule written 4 Nov, after D.5's diagnostics, before the corrected run)

Found by the step-4 diagnostics, before any corrected output: Part A.1 defines the reference item as CR but builds
`a_ref,k`, `b_ref,k` from **all** of component k's practice items, MC included. MC items' fitted b absorbs recognition
(-0.37 logits on average, Part B), so `b_ref` sits too low and the reference logit `s^` too high, by an amount that
varies with each component's MC share. That is the bias the MC-off probe removed, and a per-component offset error
is extra spread that no posterior variance carries and no single affine map removes. The truth side was checked
first: on W1's CR answers, success tracks sigmoid(s*) in every s* band, for planted and unplanted cells alike.
- **Correction:** `a_ref,k`, `b_ref,k` from component k's **CR** practice items only (all items if a component has
  none). Nothing else changes; the posterior on s is untouched, only its mapping to `s^`.
- **Run:** `read-single-fe-cr` (= `read-single-fe` with the corrected reference) on W0 and W1 of the cached worlds,
  seeds 0-1, OBS_2PL 0 and 1; and `read-comp-cr` on the C.2 probe base (seeds 0-1) so the step-2 base can be compared.
- **Read with the same pass rule** (16+: |bias| <= 0.25, 80% coverage >= 0.65; W0 RECOVERED) and Part A's verdicts.
  Because the correction was found by looking at W1 results, a pass here is reported as **found after the fact**;
  it must be confirmed on fresh seeds (W1 and W2, seeds 37-38) before it counts toward any rung.


### D.5 Step 4 (C.4): the MC term fails, no probed term carries the over-confidence, composites are no bug

Run 4 Nov under C.4's rules, seeds 0-1 (OBS_2PL 0 and 1 for (a), 0 for (b)-(c)); aggregates in
`out/estimator/triage.json` under `step4`.

**(a) MC observation term: FAIL** on both settings. With the floor fixed at .18, the fitted recognition offset is 0.05
for every component (an MC lower asymptote of .22, against the global .20 fitted before), so the term changes nothing:
at 16+ answers bias +0.57 / +0.50 and 80% coverage .29 / .30 (pass needs |bias| <= 0.25 and >= .65). A constant
per-component offset cannot carry recognition that, in world.py, depends on each learner's familiarity.

**(b) Over-confidence probes: none accounts for it, none contributes** (16+ against the probe base, cov80 .23, bias
+0.75): known-state switch off .21 / +0.69; traps off .24 / +0.76; the oracle affine scale map .22 / -0.02 (it
removes the average bias, as an affine map must, and none of the spread). With the seven step-2 probes, nine
nuisance or form terms have now been switched off one at a time and coverage at 16+ never passes .31.

**The truth side was checked and is sound**: on W1's CR answers, success tracks sigmoid(s*) in every s* band (planted:
.38 / .66 / .79 / .91 against .39 / .65 / .79 / .92). The over-confidence sits in planted and unplanted cells alike
(16+ coverage .22 and .23), so it is not the planting.

**One error found in my own Part A.1 (C.4d)**: the reference item is CR, but `a_ref`, `b_ref` averaged MC items too,
whose fitted b absorbs recognition. Corrected (CR items only): W1 16+ bias +0.56 -> +0.30 (OBS_2PL 0), +0.49 -> +0.28
(OBS_2PL 1); coverage .29 -> .33; W0 still RECOVERED; **pass rule still FAIL**. Bias now runs from -0.46 at 1 answer to
+0.36 at 32+: it still grows with the count. **Found after the fact**: it needs fresh seeds (37-38) before it counts.

**(c) Composites: no bug.** The differential native test (E3's own model on the real W2 layout) is never worse with the
composite rows than without (80% coverage .80-.85 against .81-.87, bias within +-0.02 in every bin). On the real W2, on
identical claims (same learner, component, day), composites still raise E3's bias by +0.05 to +0.19 (most for newly met
components) and lower coverage by .04-.11, and they do so also for claims whose component has no composite answer of
its own (seed 0, 1 answer: +0.96 against +0.76). So the effect runs through the calibration (the stage-3 refit of
items and beta, beta .087 -> .077) or the general level, not through the composite sites. That fits the candidate
model reading written in C.4c: world.py answers a composite with no known-state term and at `0.5 min + 0.5 mean` of its
components, where the estimator assumes the compensatory mean of s. It is a model finding (form), not a bug.
Composites stay out of the estimator.

**What remains open**, in the order the evidence points:
1. The over-confidence (slope 0.58-0.66 at 16+ in every variant) and the bias that grows with the count. The next
   probe is all terms off at once (world close to E3's own form). If that recovers, the gap is a combination; if not,
   the gap is the state form itself: world.py's success curve `kappa (1 - SLIP) + (1 - kappa) sigmoid(A - delta)` is not
   one logistic in one state with additive item difficulty, which the 4PL assumes.
2. The CR reference correction, confirmed on fresh seeds.

#### Step 2, W3 probes on W1 (OBS_2PL 0, estimator read-comp, world to day 90)

| probe | E3 W0 | E3 W1 verdict | E3 cov80 by bin (1 .. 32+) | E3 bias by bin | E3 16+: cov50/80/95, bias, slope | reading (cov share, bias share) | E3-L 16+: cov80, bias |
|---|---|---|---|---|---|---|---|
| base | RECOVERED | NOT RECOVERED | 0.53 0.53 0.47 0.40 0.27 0.19 | +0.32 +0.47 +0.54 +0.64 +0.71 +0.80 | 0.12/0.23/0.37, +0.75, 0.66 | - | 0.27, +0.68 |
| memory | RECOVERED | NOT RECOVERED | 0.51 0.52 0.45 0.41 0.28 0.20 | +0.33 +0.45 +0.53 +0.63 +0.68 +0.77 | 0.12/0.24/0.38, +0.73, 0.67 | not this term (+0.02, +0.03) | 0.28, +0.65 |
| load | RECOVERED | NOT RECOVERED | 0.55 0.55 0.48 0.40 0.26 0.18 | +0.32 +0.44 +0.53 +0.65 +0.72 +0.80 | 0.11/0.22/0.36, +0.76, 0.64 | not this term (-0.01, -0.01) | 0.26, +0.67 |
| idio | RECOVERED | NOT RECOVERED | 0.52 0.52 0.45 0.40 0.28 0.19 | +0.34 +0.46 +0.53 +0.65 +0.72 +0.81 | 0.12/0.23/0.38, +0.76, 0.66 | not this term (+0.01, -0.02) | 0.27, +0.69 |
| effort | RECOVERED | NOT RECOVERED | 0.51 0.52 0.46 0.38 0.27 0.19 | +0.34 +0.48 +0.55 +0.65 +0.71 +0.82 | 0.11/0.23/0.37, +0.77, 0.67 | not this term (-0.00, -0.02) | 0.27, +0.69 |
| mc | RECOVERED | NOT RECOVERED | 0.57 0.58 0.53 0.46 0.35 0.26 | -0.05 +0.06 +0.09 +0.13 +0.11 +0.19 | 0.16/0.31/0.47, +0.15, 0.65 | contributes (+0.14, +0.80) | 0.34, +0.20 |
| learning | RECOVERED | NOT RECOVERED | 0.30 0.31 0.30 0.32 0.30 0.26 | +0.94 +0.92 +0.89 +0.86 +0.78 +0.77 | 0.15/0.28/0.41, +0.78, 0.51 | not this term (+0.09, -0.03) | 0.30, +0.75 |
| assistance | RECOVERED | NOT RECOVERED | 0.56 0.55 0.47 0.39 0.25 0.17 | +0.36 +0.50 +0.59 +0.71 +0.76 +0.85 | 0.10/0.21/0.35, +0.81, 0.63 | not this term (-0.03, -0.07) | 0.25, +0.74 |
| known | RECOVERED | NOT RECOVERED | 0.49 0.49 0.44 0.37 0.25 0.18 | +0.41 +0.50 +0.54 +0.63 +0.65 +0.73 | 0.11/0.21/0.33, +0.69, 0.60 | not this term (-0.03, +0.08) | 0.23, +0.64 |
| traps | RECOVERED | NOT RECOVERED | 0.47 0.47 0.43 0.38 0.28 0.20 | +0.39 +0.50 +0.57 +0.66 +0.73 +0.80 | 0.12/0.24/0.38, +0.76, 0.71 | not this term (+0.03, -0.02) | 0.28, +0.70 |

#### Step 4a, MC observation term (pass: W1 16+ |bias| <= 0.25 and cov80 >= 0.65; W0 RECOVERED)

| OBS_2PL | variant | W0 E3 | W1 E3 verdict | W1 16+: cov50/80/95, bias, slope | pass rule | MC recognition offsets |
|---|---|---|---|---|---|---|
| 0 | read-single-fe | RECOVERED | NOT RECOVERED | 0.15/0.29/0.43, +0.56, 0.59 | FAIL | - |
| 0 | read-single-fe-mc | RECOVERED | NOT RECOVERED | 0.15/0.29/0.43, +0.57, 0.59 | FAIL | median 0.05, max 0.05; median 0.05, max 0.05 |
| 0 | read-single-fe-cr | RECOVERED | NOT RECOVERED | 0.19/0.33/0.47, +0.30, 0.58 | FAIL | - |
| 1 | read-single-fe | RECOVERED | NOT RECOVERED | 0.15/0.30/0.44, +0.49, 0.60 | FAIL | - |
| 1 | read-single-fe-mc | RECOVERED | NOT RECOVERED | 0.15/0.30/0.44, +0.50, 0.60 | FAIL | median 0.05, max 0.05; median 0.05, max 0.05 |
| 1 | read-single-fe-cr | RECOVERED | NOT RECOVERED | 0.18/0.33/0.48, +0.28, 0.59 | FAIL | - |

#### Step 4b, scale mapping (oracle affine map at 16+, fitted on even learners, scored on odd)

s* ~ -0.465 + 0.673 s^. 80% coverage 0.23 -> 0.22, bias -> -0.017; coverage share -0.02: **not this term**. (Known-state and trap probes: the step-2 table above.)

#### Step 4c, composite bug check (W0-comp: E3's own model on the real W2 layout, seed 0, OBS_2PL 0)

| bin | with composites: n, cov80, bias | without: n, cov80, bias | worse with composites by >0.05? |
|---|---|---|---|
| 1 | 6332, 0.80, +0.01 | 8642, 0.81, +0.00 | no |
| 2-3 | 14877, 0.80, +0.01 | 14049, 0.81, +0.00 | no |
| 4-7 | 18664, 0.80, +0.01 | 21560, 0.81, +0.00 | no |
| 8-15 | 24903, 0.81, +0.01 | 24867, 0.82, +0.00 | no |
| 16-31 | 24273, 0.82, +0.00 | 26813, 0.84, +0.00 | no |
| 32+ | 269131, 0.85, +0.02 | 260803, 0.87, +0.01 | no |

Verdict: **NO BUG (composite path behaves under its own model)**

Real W2 (read-comp, seed 0, OBS_2PL 0), E3 by whether the component had a composite answer before the claim:

| bin | no composite: n, cov80, bias | some composite: n, cov80, bias |
|---|---|---|
| 1 | 5466, 0.41, +0.96 | 866, 0.47, +0.95 |
| 2-3 | 9926, 0.41, +0.93 | 4951, 0.49, +0.92 |
| 4-7 | 13793, 0.42, +0.85 | 4871, 0.56, +0.69 |
| 8-15 | 12626, 0.46, +0.62 | 12277, 0.57, +0.51 |
| 16-31 | 13094, 0.50, +0.41 | 11179, 0.60, +0.25 |
| 32+ | 33849, 0.44, -0.02 | 235282, 0.44, +0.35 |

### C.5 Two cheap steps (continued; rules written 4 Nov, before either ran)

**(1) Confirm C.4d (CR-only reference) on fresh seeds 37 and 38.** These seeds were unspent (a working note not in this repository: 37-41).
After this run they are **spent for the estimator** (and only for it: no world constant is fitted on them). Procedure:
Part B's full worlds exactly (4,000 learners, days 0-180, W1 at day 90, oracle), OBS_2PL 0 and 1, estimators
`read-single-fe` and `read-single-fe-cr`, W0 and W1 only. **Confirmed** if, on both OBS_2PL settings, W0 stays
RECOVERED for both and the CR-only reference lowers E3's W1 bias at 16+ answers by at least 0.15 logits, in the same
direction as on seeds 0-1 (D.5: +0.56 -> +0.30, +0.49 -> +0.28). The coordinator's pass rule (|bias| <= 0.25, coverage
>= 0.65 at 16+) is reported beside it.

**(2) The all-terms-off W1 probe**, C.2's procedure (OBS_2PL 0, seeds 0-1, world to day 90, estimator `read-comp-cr`,
so its probe base is `read-comp-cr-base`). Two worlds:
- **A: every nuisance term off, known-state switch on**: memory, cognitive load, idio, within-learner effort
  variation, MC guessing and recognition (all items CR), assistance and traps off at once (the step-2 and step-4
  overrides together). Practice learning stays on: it is part of E3's own form (`beta x`), and turning it off breaks
  the prior (D.2).
- **B: A plus the known-state switch off** (`USE_KNOWN = 0`). With every listed term off, world.py's CR answer is then
  `sigmoid(A(theta) - delta + ZETA tau)`, a single logistic in one state with additive difficulty, which is E3's form.
- Reading, at 16+ answers (pass = 80% coverage >= 0.75 and |bias| <= 0.10), pre-stated:
  - **B passes, A fails**: the gap is the **state form**, the known-state mixture
    `kappa (1 - SLIP) + (1 - kappa) sigmoid(A - delta)`, which is not one logistic. The triage stops there (    back to a form diagnosis, no more parameter-level work); the smallest matching estimator form is proposed, not built.
  - **Both pass**: the gap is a combination of nuisance terms, the known-state switch not needed.
  - **Both fail**: the gap is not in these terms. What remains is the estimator itself (its dynamics or coupling) or
    the W1 harness. The triage stops, and that is reported.
  - **A passes, B fails**: switching the known state off breaks recovery. Reported as unexpected; no reading.

### D.6 C.5 results: the CR reference is confirmed; with every term off W1 still fails; triage stopped

**(1) CR-only reference, fresh seeds 37-38: CONFIRMED.** W0 RECOVERED for both estimators on both settings. E3's W1
bias at 16+ answers: OBS_2PL 0 +0.538 -> +0.303 (drop 0.235), OBS_2PL 1 +0.471 -> +0.290 (drop 0.181); both above the
0.15 required, same direction as seeds 0-1. Coverage .29 -> .33 / .29 -> .32, so the coordinator's pass rule
(|bias| <= 0.25, coverage >= .65) still fails. **Seeds 37 and 38 are now spent for the estimator** (no world constant
was fitted on them; 39-41 stay unspent).

**(2) All terms off (OBS_2PL 0, seeds 0-1, `read-comp-cr`), at 16+ answers:**

| world | W0 | W1 | 50/80/95% coverage | bias | slope | planted: cov80, slope | E3-L cov80, bias |
| --- | --- | --- | --- | --- | --- | --- | --- |
| probe base | RECOVERED | NOT RECOVERED | .14/.27/.43 | +0.51 | 0.65 | .25, 0.17 | .32, +0.42 |
| A: all nuisance terms off, known state on | RECOVERED | NOT RECOVERED | .14/.27/.42 | +0.16 | 0.59 | .16, 0.13 | .31, +0.22 |
| B: A + known state off (one logistic) | RECOVERED | NOT RECOVERED | .13/.25/.38 | +0.04 | 0.56 | .15, 0.14 | .27, +0.11 |

**Reading (C.5, pre-stated): both fail.** The bias is accounted for: the nuisance terms carry +0.35 of it and the
known-state mixture +0.12, and with both off it is +0.04. **The over-confidence is not**: with the world reduced to a
single logistic in one state with additive item difficulty (E3's own form), 80% coverage at 16+ is .25 and the
posterior means spread wider than the truth (slope 0.56). So the coordinator's state-form hypothesis is **excluded
as the cause of the over-confidence** (it explains only the +0.12 between A and B). Under and C.5 the triage
stops here.

**Where the remaining gap must be**, since W0 (E3's own generator on the same layout) recovers and world B differs
from it only in how states and answers are produced, not in the response curve:
- **the calibration**: the items' a, b and the prior are fitted on 90 days of practice in which every learner's state
  moves, by a stage-1 JML that holds each learner at one ability. Over-dispersed posterior means with too-narrow
  intervals is the signature of item discriminations or prior variances that do not match the evaluation answers'
  scale;
- **the population structure**: world.py's components share a general level through `k_tilde` and the coupling `M`,
  and the planted cells are deliberately off it (planted slope 0.13-0.17 against 0.6 overall);
- **the W1 harness** (one claim day, answers spread over a single day, decay applied at T).
The next check, not run: W1-B scored with item parameters and prior **re-fitted on W1-B's own answers** (an oracle
calibration). If coverage then passes, the calibration is the gap.

**Smallest estimator form for the known-state part (proposed, not built).** Per component, one state s with
`P(y = 1 | s, i) = pi_k(s) (1 - slip_k) + (1 - pi_k(s)) sigmoid(a_i (s - b_i))`, where
`pi_k(s) = sigmoid(kappa_k (s - s0_k))` is the chance of the known state, on the same state, with no item effect on
the known branch. It adds three parameters per component (`kappa_k`, `s0_k`, `slip_k`), fitted on the calibration
cohort. The filter keeps its Gaussian state, and the site is moment-matched by Gauss-Hermite quadrature instead of
the probit approximation. It is monotone, so P(s^ > c) stays one-dimensional. On today's evidence it would remove
about +0.12 of W1's bias and none of the over-confidence.

### C.6 Oracle calibration on world B (rule written 4 Nov, before the run)

World B of C.5 (every nuisance term and the known-state switch off), seeds 0-1, OBS_2PL 0, estimator settings of
`read-comp-cr`. Two calibrations: **cal** (the calibration cohort's 90 days of practice, as in C.5) and **own** (the
same procedure run on W1-B's own answers: the evaluation cohort's static, planted-state answers, the ones scored). W1
is scored with four models: cal (C.5 again), own (items and prior from W1-B), **items-own** (W1-B's items, a, b, c, d,
beta and the reference, with cal's prior), **prior-own** (cal's items, W1-B's prior mu, lambda, D).
- **If own reaches 80% coverage >= .65 at 16+ answers, the miss is calibration.** The stage is named by the swaps:
  items-own >= .65 -> the item stage (stage 1 JML with one ability per learner, and the stage-3 refit, which
  this check does not separate); prior-own >= .65 -> the prior; if neither alone does, the one whose swap closes more of
  the gap between cal and own is named, and both are reported.
- **If own does not reach .65**, the item is PARKED, blocker named: the remaining suspects are the population
  structure and the W1 harness.
The own calibration is fitted on the answers it scores (in-sample), so a pass is a diagnosis, never an estimator.

### D.7 C.6 result: own calibration does not recover W1-B; item PARKED

World B, seeds 0-1, OBS_2PL 0, E3 at 16+ answers (80% coverage; bias; slope):

| calibration | verdict | 50/80/95% coverage | bias | slope | 80% coverage by bin (1 .. 32+) |
| --- | --- | --- | --- | --- | --- |
| cal (C.5) | NOT RECOVERED | .13/.25/.38 | +0.04 | 0.56 | .55 .57 .50 .43 .28 .21 |
| own (W1-B's answers) | NOT RECOVERED | .03/.06/.10 | -1.26 | 0.23 | .88 .53 .24 .11 .07 .05 |
| items-own, cal prior | NOT RECOVERED | .03/.06/.11 | -0.73 | 0.28 | .62 .53 .31 .15 .08 .05 |
| cal items, prior-own | NOT RECOVERED | .11/.22/.35 | -0.05 | 0.41 | .84 .75 .57 .40 .27 .18 |

**Reading (C.6): own does not reach .65, so the item is PARKED.** Blocker: the remaining suspects are the population
structure (world.py's general level through `k_tilde` and the coupling `M`, which the planted cells leave) and the W1
harness. A caveat on the evidence: the own fit is worse than cal, with a large negative bias (-1.26). The procedure
anchors scale and location on the calibration sample's own spread (stage-1 standardisation, the practice slope on a
count that carries no learning in W1). W1-B's planted, static sample breaks those assumptions. So this check weakens,
but does not exclude, the calibration as a suspect. A calibration check that keeps the anchors (items re-fitted with
the cal cohort's ability scale fixed) would be the cleaner test.

### C.7 Anchored item re-fit on world B (rule written 4 Nov, before the run)

C.6's own fit re-anchored scale and location on W1-B's planted sample. This test keeps the anchors. Start from the
calibration cohort's model (cal, `read-comp-cr` settings, world B, seeds 0-1, OBS_2PL 0). Its prior (mu, lambda, D)
and hence its ability scale are held fixed. Only the items (a, b and the practice slope) are re-fitted on W1-B's own
answers, by the stage-3 procedure: two passes of the filter run with the cal prior, then `gstate.fit_items_filter` on
the filter's own predictive state. The reference a_ref, b_ref is recomputed from the re-fitted CR items. W1-B is scored
with these items and the cal prior. In-sample, so a diagnosis only.
- **80% coverage >= .65 at 16+ answers**: the miss is calibration at the item stage, with the anchors kept.
- **Otherwise** the PARKED blocker stands: population structure and the W1 harness.
At most one core.

### D.8 C.7 result: the anchored item re-fit does not recover W1-B; the PARKED blocker stands

World B, seeds 0-1, OBS_2PL 0. The cal prior and scale were held fixed, and the items were re-fitted on W1-B's own
answers (two stage-3 passes; the practice slope fell to +0.007 / -0.008, right for W1's static answers). Result: W1
**NOT RECOVERED**; at 16+ answers coverage .04 / .09 / .17 (50 / 80 / 95%), bias -0.56, slope 0.32. 80% coverage by
bin: .69 .60 .35 .20 .11 .06, with the bias negative throughout (-0.39 to -0.57).

Fitting the items to the very answers being scored, with the anchors kept, makes the over-confidence worse, not
better (the cal fit gave .25). So the item calibration is not the miss. **The blocker stands**: the population
structure and the W1 harness.

## Part E. A fresh reader's pass down the lower ladder levels (rules written 4 Nov, before any Part E number)

A second agent, briefed to check levels 1-3 (target, harness, arithmetic) and the dynamics before accepting Part D's
remaining suspects (population structure, W1 harness in general). Read first, before writing this: `plant_w1`,
`snapshot`, `s_star`, `native_w0`, `evaluate`, `recovery_cell` in estimator_recovery.py, and `answer_short`,
`probe_u`, `new_sitting` and the PSTATE comment in world.py. Spent seeds 0-1 only, world B (`alloffB`), OBS_2PL 0,
estimator `read-comp-cr`, at most one core.

**What the reading already shows (stated as a suspect, not a result).** W1's answers come from `world.answer_short`.
Since PSTATE was adopted (1 Nov, `PSTATE = 1`), `answer_short` draws right/wrong from `probe_u`, which returns **one
uniform U[i, k] shared by every item of component k in a sitting** (keyed by seed, day, sitting, component).
`plant_w1` calls `answer_short` up to 48 times per (learner, component) on one day and never calls `new_sitting`. So
every W1 answer of a learner on a component reads the same U: answer j is correct iff U < p_j. The estimator (and W0,
which draws fresh uniforms) assumes answers are conditionally independent given the state. If this holds, more
answers add almost no information while the posterior narrows as if each were independent: over-confidence that
grows with the count, posterior means pushed to the extremes (slope < 1), and in-sample item fits chasing the shared
draw. That is the Part B to D signature, including C.6-C.7's "own fit is worse". PSTATE's scope limit says it is
sourced for near-identical same-cue items only; W1 is a practice-answer harness (`attempt` is out of PSTATE's scope).

### E.1 Target and harness (level 1-2)

(a) **Truth timing and quantity**, by reading: s* is computed by `snapshot` on the planted branch after all W1
answers; `answer_short` writes no state, so s* is the same before and after every answer. It reads `w.theta` (the
same array `answer_short` reads), with `tau_ref` (W1-B: DAILY_SD = STATE_SD = 0, so effort is constant and equals
tau_ref). The estimator's claim time T is the end of day 90; answers sit within that day. Reported as a table of
field-by-field matches; any mismatch named.

(b) **Answer independence, from the cached W1-B answers (no new run).** In world B every W1 answer has
`p_j = sigmoid(s* + delta_ref,k - delta_item,j)` exactly (CR, no idio, known-state off, effort constant, OBS_2PL 0,
RESP_PERSIST 0); `delta_ref,k` is the mean `delta_item` over the items W1 drew for k. Per (learner, component) cell
with n answers, the **dispersion ratio** = mean over cells of (count correct - sum p)^2 / sum p(1-p), per count bin.
Independence gives 1; one shared U gives about n. Also the share of cells with 16+ answers that are all correct or all
wrong, against its expectation under independence (prod p + prod (1-p)). **Harness suspect confirmed** if the ratio at
16+ answers is above 3 on both seeds; **excluded** if it is within 0.8-1.25.

### E.2 Dynamics

W1-B: the true state's move between consecutive answers is measured directly as zero or not (theta before and after
`answer_short` on a sample, seed 0). The estimator's assumed moves: its practice term `beta log(1 + n)` (from the
fitted beta) and its evidence decay over the 0.9 day the answers span (`gstate.retention`). Reported as the ratio of
true movement to the estimator's assumed movement. Pre-stated reading: the filter has no random-walk process noise, so
"a static filter on a moving state" can only be the cause if the true state moves; if true movement is 0, dynamics is
**excluded for W1** (and an estimator-assumed move with no true move counts toward the bias, not the coverage).

### E.3 Arithmetic, on planted known values

`recovery_cell` and `bin_of`, fed synthetic claims whose truth is drawn from the stated Gaussian posterior (200,000
claims, means N(0, 1), sds U(0.2, 1.5), intervals at the Gaussian quantiles, counts uniform 0-48): must return
coverage .50/.80/.95 within +-0.01, bias within +-0.01, slope within 1 +- 0.02, and every count in its bin. A second
plant with every sd halved (over-confident by construction) must read coverage near .26/.47/.68 (the Gaussian values
for intervals at half width). Pass both: arithmetic excluded.

### E.4 The confirming run (only if E.1(b) confirms the suspect)

Probe `alloffB-indep` = world B plus `PSTATE = 0`. `probe_u` always makes its main-stream draw, and PSTATE is out of
`attempt`'s scope, so the world, the calibration cohort's answers and the truth are identical to world B; only W1's
right/wrong draws become independent. Seeds 0-1, OBS_2PL 0, `read-comp-cr`, scored by Part A's rules. Reading at 16+
answers (bins 16-31 and 32+ pooled), against world B's .25 coverage:
- **accounts for** the over-confidence: 80% coverage >= 0.75 and slope in [0.90, 1.10];
- **the main cause**: 80% coverage >= 0.65 (the coordinator's pass level), or >= 75% of the shortfall (.80 - .25)
  removed;
- otherwise **contributes** (>= 25% removed) or **not this**.
If it accounts for or is the main cause, the probe base with PSTATE off (`base-indep`, every term on) is run too, to
size it on the full world, and the harness fix is **staged**: `plant_w1` calls `new_sitting` before each answer
round, so each W1 answer is its own probe sitting (independent U, as practice answers are). It is not applied to the
recorded Part B-D numbers; it applies at the next registered recovery run, which must also re-read every Part B-D
verdict that rests on W1.

### F. Part E results (4 Nov; one core, seeds 0-1, OBS_2PL 0). The miss is at level 2, the W1 harness

Aggregates in `out/estimator/partE/` (`e1b.json`, `e23.json`, `e4a.json`, `e4b.json`); jobs in
`out/estimator/triage/job-read-comp-cr-{alloffB,base}-indep-seed*-obs0.json`.

**E.1(a) Truth timing: matches.** s* reads the same `w.theta` that `answer_short` reads, after all W1 answers. No
answer changes it (E.2). Effort in world B is constant and equals `tau_ref`. T is the end of the same day. No
recall/storage mixture is involved: `answer_short` and `s_star` both use `theta` alone. Same component, same scale.

**E.1(b) Answer independence: the suspect is confirmed.** In world B, the per-answer p predicts the mean (seed 0:
mean y .465 against mean p .469; seed 1: .430 against .422). The answers are not independent, though. The dispersion
ratio (1 = independent) rises with the count: .93 / 2.2 / 4.4 / 8.6 / 17.0 / 27.4 by bin on seed 0, and 1.02 / 1.8 /
4.2 / 8.3 / 16.7 / 29.1 on seed 1. At 16+ answers it is **22.2 and 22.9**, against the rule's threshold of 3. 70% and
67% of cells with 16+ answers are all correct or all wrong, where independence expects 5% and 7%. Under PSTATE, each
W1 cell is about one Bernoulli draw repeated up to 48 times.

**E.2 Dynamics: excluded for W1.** Up to 40 `answer_short` calls on a world-B branch changed no world array (theta's
maximum change was 0.0). So the true state's movement is 0, and the ratio of true to assumed movement is 0. The filter
has no random-walk process noise. Its assumed changes over W1's 0.9-day span are evidence retention of .958 and the
practice term `beta log(1 + n)` (beta .035 on world B: +.10 at 16 answers, +.13 at 40). That practice term has no
counterpart in W1's static truth, which is a small **upward bias** at high counts, not over-confidence. It is the
+.12 left in E.4.

**E.3 Arithmetic: excluded.** On the calibrated plant, the coverage was .501 / .801 / .950, bias -.003 and slope 1.000.
On the half-width plant it was .264 / .479 / .674 against the expected .264 / .478 / .673. Every count fell in its bin.

**E.4 Confirming run (independent W1 draws, `PSTATE = 0`; the world and the calibration are unchanged).** W0 stays
RECOVERED (.80 at 16+).

| world, at 16+ answers | 50/80/95% coverage | bias | slope | 80% coverage by bin (1 .. 32+) |
| --- | --- | --- | --- | --- |
| world B (D.6) | .13/.25/.38 | +0.04 | 0.56 | .55 .57 .50 .43 .28 .21 |
| world B, independent draws | .46/**.750**/.91 | +0.12 | **1.04** | .70 .71 .73 .72 .75 .75 |
| probe base (every term on, D.6) | .14/.27/.43 | +0.51 | 0.65 | .56 .57 .52 .45 .31 .23 |
| probe base, independent draws | .36/.61/.79 | +0.35 | 1.15 | .64 .66 .66 .65 .62 .60 |

**Reading (E.4, pre-stated).** On world B, 80% coverage at 16+ answers is .7499 (unrounded) and the slope is 1.04.
The coverage falls 0.0001 short of the strict "accounts for" bar (>= .75 and slope in [.90, 1.10]). It removes 91% of
the shortfall, so by the rule the shared probe uniform is **the main cause** of W1's over-confidence. The level is
**2, the harness**. The estimator's form, its calibration, the population structure and the dynamics are not
needed to explain it. This also explains C.6-C.7: fitting items to W1's own answers fitted the shared draws.

**What remains after the fix is real and smaller.** On world B there is a +0.12 bias (the practice term on a static
truth, E.2) and coverage of .70-.73 at 1-15 answers. On the full world, coverage at 16+ is .61 and the bias is +0.35:
the nuisance terms (mostly MC guessing and recognition, D.2) still push upward, and the slope is now 1.15, so the means
are slightly over-shrunk. Part D's findings on bias (MC/recognition, the CR-only reference, the first-encounter prior)
are untouched, because the shared draw leaves the mean unchanged. Its findings on **over-confidence and slope rest on
the broken harness and are void**. That covers D.2's "no probed term carries the over-confidence", D.5(b), D.6's
"not the state form", D.7-D.8, and B.3's support decile x.

**Staged fix.** In `estimator_recovery.py`, `W1_INDEP_SITTING = 1` makes `plant_w1` call `world.new_sitting` before
each answer round, so each W1 answer reads its own uniform. It makes no draw, so `w.rng` stays aligned. It is off by
default so Parts B-D reproduce. It applies at the next registered recovery run, which re-reads every W1 verdict and
the W1-derived support x. W2 is not affected: its answers come from `attempt`, which is out of PSTATE's scope.
Separately, PSTATE's own scope note says it is "over-applied to dissimilar items and repeats". W1 hit exactly that
case, so any other harness that calls `answer_short` many times in one sitting should be checked for the same
correlation.

## Part G. Re-judging step 4a under the fixed harness, and an audit of answer_short / probe_u callers (rules written 4 Nov, before any Part G run)

### G.1 Step 4a re-run with independent W1 draws (`W1_INDEP_SITTING = 1`)

C.4a's MC observation term (`read-single-fe-mc`: floor c0 = .18 plus a recognition offset rho_k fitted per component
on the grid {0, .05, ..., .60}) and C.4d's CR-only reference (`read-single-fe-cr`) were judged on W1 answers that
shared one probe uniform per cell (Part F). Both are re-run with the staged fix on, against their comparison
`read-single-fe`. Full worlds are rebuilt by Part B's procedure (4,000 learners, days 0-180, W1 at day 90, oracle).
They are cached under `-w1indep` names, so the shared-draw caches and jobs stay as they were. Seeds 0-1, OBS_2PL 0
and 1, one core. W0 and W1 only.
- **Pass rule (unchanged from C.4a):** at 16+ answers (bins 16-31 and 32+ pooled), E3's W1 |bias| <= 0.25 and 80%
  coverage >= 0.65, on each OBS_2PL setting, with W0 RECOVERED. Part A's verdicts are reported beside it.
- Reported per variant: 16+ 50/80/95% coverage, bias and slope; 80% coverage and bias by bin; the fitted rho.
- Reading: a variant that passes on both settings passes. The CR-only reference is judged the same way, and its
  bias drop against `read-single-fe` is reported (C.5 confirmed a drop of >= .15 under the old harness). Under the
  fixed harness all three variants are re-judged on the same footing; none is carried over from D.5 or D.6.

### G.2 Audit (report only, nothing changed)

Every call of `answer_short`, `answer_kind` or `probe_u` in the whole-model study's code (`*.py`) and in `traces/`,
and every caller of a function that wraps them, is listed. For each: how many answers it draws per (learner,
component) within one sitting (one value of `w.sitting` on one day), whether `new_sitting` is called between them,
and whether the analysis treats those answers as independent. Classification:
- **intended**: shared draws are the design (repeats of one item, or near-identical same-cue items, PSTATE's sourced
  scope);
- **same bug**: several distinct items per learner-component in one sitting, analysed as independent evidence;
- **benign**: one answer per learner-component per sitting.
Each "same bug" is listed with the committed results, traces or targets it touches. The audit itself is not a rule
with a threshold; it is a list.

### H.2 Audit results (G.2): callers of answer_short / answer_kind / probe_u (report only; nothing changed)

PSTATE ties right and wrong to one uniform per learner and component in a sitting. A **marginal** statistic (a mean
or a share over learners and items) is unchanged by it, because P(right) per item is unchanged. A **joint** statistic
is changed by it: a within-learner pattern across items, a learner's score spread, or answers read as independent
evidence. PSTATE's own note sources rho = 1 only for near-identical same-cue items and calls it "over-applied to
dissimilar items and repeats".

| caller | answers per learner x component in one sitting | statistic | class | touches |
| --- | --- | --- | --- | --- |
| `estimator_recovery.plant_w1` | 1-48 distinct practice items | Bernoulli likelihood (independent) | **same bug** (fix staged, F) | Part B W1 verdicts, B.2 W1 criterion, B.3 support x, D.2/D.5(b)/D.6-D.8 over-confidence readings; mechanism `state-estimation` rungs (none earned on W1) |
| `patterns.rf1_refutation` (RF1) | all trap items of one component | d = group difference / **SD across learners of mean trap accuracy** | **same class**: the SD is joint, inflated by the shared U, so d is attenuated; dissimilar trap items (outside the sourced scope) | target **RF1_d** (held-out, PART age; [PREREGISTRATION.md](../PREREGISTRATION.md) l.379), in every patterns run since PSTATE's adoption (1 Nov) |
| `patterns.kp_before`, `kp_end` (`kinds_on` + `density`) | 5 trap items per component; school vs everyday sets | density of answer-kind patterns per learner | **joint, outside the sourced scope**: misconception firing has its own readout, but right vs other-wrong is tied across dissimilar items | KPb_before, KPb_strong, KPb_weak_e/n, KPbT_*, KPc_l1, KPc_ratio (all **diagnostic**); KPa_intuitive and KPg_gap (held-out) are shares or gaps of marginals, so they are **benign** |
| `explore_confidence.py` | several trap items | within-learner Goodman-Kruskal gamma (confidence vs correctness) | **joint**: shared U plus `judged(p)` makes correctness monotone in p, pushing gamma towards 1 | `out/explore-confidence*-seed0.json` (exploration, no target) |
| `patterns.es1_answers` / ES1, `traces/sd5_split.py` | isomorphic item pairs | inconsistency share | **intended** (PSTATE's sourced case) | ES rows, SD5 split |
| `patterns.pstate_repeat` | the same item twice | share differing | **intended** (PSTATE's own diagnostic) | PSTATE_repeat |
| `patterns.hc1_hypercorrection` | 2 traps, then `new_sitting` before re-answers | fixed share | **intended / benign** | HC1 |
| `patterns.m1_m2_discussion` | concept item, then `new_sitting` for its isomorph | switch shares | **intended** | M1_*, M2_ratio (diagnostic) |
| `patterns.tk_teacher` (TK) | trap and non-trap items | population mean accuracy | **benign** (marginal) | TK_trap (held-out) |
| `patterns.ps4_helpless` (PS4) | 10 non-trap items, pre and post in one sitting | mean change by group | **benign** for the mean (the pre-post pairing shares U, which only removes noise) | PS4_* |
| `patterns.ee_check` (EE1) | all trap items | shares by decile and option | **benign** (marginal shares; option landing has its own draws) | EE1_* |
| `traces/c4_format.py` | trap items, each on a fresh branch | error and misconception shares by third | **benign** (marginal) | c4 format trace |
| `checks.py` tests | as each test constructs | PSTATE's own unit checks | **intended** | none |
| `versions/*.py` | pre-PSTATE snapshots | not run against the current world | **n/a** | none |

**Same bug or same class, beyond W1:** RF1_d (held-out) and the KPb/KPbT/KPc density diagnostics. Both read a joint
statistic over dissimilar items of one component in one sitting, which is the scope PSTATE's adoption note itself
flags as over-applied. Neither is changed here. Whether RF1_d's standardiser should come from independent draws is a
target/harness question for the RF1 owner (a fresh `new_sitting` per item, or PSTATE keyed on item rather than
component, as checks.py's "U per item" mutation already builds).

### H.1 G.1 results so far (OBS_2PL 0, seeds 0-1; OBS_2PL 1 still running after a container restart)

W1 with independent draws, at 16+ answers (`out/estimator/partE/g1-obs0.json`); W0 RECOVERED for all three:

| variant | 50/80/95% coverage | bias | slope | pass rule (|bias| <= .25, cov80 >= .65) |
| --- | --- | --- | --- | --- |
| read-single-fe | .34/.58/.76 | +0.46 | 1.16 | FAIL |
| read-single-fe-mc (rho fitted 0-.05) | .33/.57/.75 | +0.48 | 1.18 | FAIL |
| read-single-fe-cr | .42/**.69**/.85 | **+0.19** | 1.15 | **PASS on OBS_2PL 0** |

The rule requires a pass on both settings, so no verdict is final until OBS_2PL 1 is read. The MC term still changes
nothing (its fitted recognition offset stays at 0-.05).

### H.3 G.1 final (both settings, seeds 0-1; `out/estimator/partE/g1.json`)

W1 with independent draws, at 16+ answers; W0 RECOVERED for every variant and setting; Part A verdict NOT RECOVERED
for all (the strict bands are not met):

| OBS_2PL | variant | 50/80/95% coverage | bias | slope | 4a pass rule |
| --- | --- | --- | --- | --- | --- |
| 0 | read-single-fe | .34/.58/.76 | +0.46 | 1.16 | FAIL |
| 0 | read-single-fe-mc | .33/.57/.75 | +0.48 | 1.18 | FAIL |
| 0 | read-single-fe-cr | .42/.69/.85 | +0.19 | 1.15 | PASS |
| 1 | read-single-fe | .36/.62/.80 | +0.40 | 1.14 | FAIL |
| 1 | read-single-fe-mc | .36/.61/.79 | +0.41 | 1.15 | FAIL |
| 1 | read-single-fe-cr | .42/.69/.86 | +0.17 | 1.14 | PASS |

**Verdict (G.1, pre-stated): the CR-only reference PASSES on both settings; the MC observation term FAILS on both**
(its recognition offset stays at 0-.05 and it is slightly worse than no term). Under the fixed harness the CR-only
reference, once found after the fact, now also clears the coordinator's rule; it lowers bias by .27 / .22 against
`read-single-fe`. Part A's own bands still fail (coverage .69, slope 1.14-1.15: mildly over-shrunk, bias +.17-.19).

## Part I. Acceptance run of the configuration on fresh seeds 39-40 (header written 5 Nov, before the run)

**Configuration:** the estimator `accept-` in estimator_recovery.py: decay before read, single-component
answers, first-encounter prior (stage-2 EM on each calibration pair's first 3 answers), reference item from
**CR items only** (C.4d), **no MC observation term** (pruned under). The harness runs with
**`W1_INDEP_SITTING = 1`** (Part F), so each W1 answer draws its own uniform. Nothing else differs from Part B's
procedure: 4,000 learners (2,000 calibration, 2,000 evaluation), days 0-180, W1 planted at day 90, W2 at the Part A
claim days, the 30-day criterion with its 200-replicate oracle. The cut-off c is unchanged (A.8: .9613 / .9390).

**Seeds 39 and 40**, OBS_2PL 0 and 1: fresh, unspent before this run (a working note not in this repository), and spent for the estimator by it.
No world constant is fitted on them.

**Rules: Part A.4 (recovery verdicts per arm, world and count bin) and A.6 (criterion acceptance) unchanged**, and
A.7's support tier as written. The decision is Part A's:
- E3 must be **RECOVERED** (or RECOVERED ABOVE n, with claims below n labelled insufficient) on W0, W1 and W2, on both
  OBS_2PL settings; a W0 failure makes every arm UNCALIBRATED.
- The criterion acceptance (A.6: ECE within .03 of the oracle; false mastery <= .07 at P >= .95 in every stratum
  that is not TOO FEW; E3 beats E0 and E3-0 on Brier with lower bound > 0) decides the mastery-claim label.
- **Pass** = E3 recovered (at least above some n) on all three worlds and both settings, and the acceptance holds. On a
  pass, `state-estimator` moves to CALIBRATED and mechanisms.yaml's certainty for `state-estimation` is updated. On a
  fail, the failing criterion is named with its level on the PLAYBOOK §1 ladder.
At most 2 cores, detached. Report: `python3 estimator_recovery.py --report accept--w1indep` ->
`out/estimator/acceptance-accept-w1indep.json`.

### I.1 Result (5 Nov; seeds 39-40, OBS_2PL 0 and 1; `out/estimator/acceptance-accept-w1indep.json`)

**FAIL.** E3: W0 **RECOVERED** on both settings (80% coverage .77-.81, bias within +-.02). W1 and W2 **NOT RECOVERED**
on both, failing A.4.1 coverage in every bin with answers (over-confident throughout):

| world (OBS 0 / OBS 1) | 80% coverage, bins 1 .. 32+ | bias, bins 1 .. 32+ | slope |
| --- | --- | --- | --- |
| W1 | .63 .68 .70 .71 .70 .66 / .63 .66 .70 .69 .69 .66 | -.52 .. +.24 / -.44 .. +.20 | 1.17-1.50 |
| W2 | .75 .72 .72 .71 .66 .55 / .71 .70 .70 .70 .65 .53 | +.53 .. -.04 / +.55 .. -.01 | 0.89-1.54 |

Criterion acceptance (A.6): W1 fails 1 (ECE .058-.066 above the oracle) and 2 (false mastery at P >= .95 .32, every
16+ stratum .31-.34); W2 passes 1 (+.018/+.019) and 3 (E3 beats E0 by +.068/+.065 and E3-0 by +.010/+.009, lower bounds
above 0) and fails 2 (false mastery .13/.14; 8-15 answers .31/.37). Label: reference-practice-performance estimate.

**Failing criteria and their ladder level (PLAYBOOK §1).** A.4.1 coverage on W1 and W2, and A.6.2 false mastery.
- **Over-confidence: level 6, form.** Part F's world B with independent draws reached .75 at 16+. Every nuisance term
  switched back on lowers it to .61-.69. The estimator's single 4PL has no term for the simulator's per-learner
  response variation (recognition by familiarity, effort and idio), and the one fitted term tried, the MC offset, is
  pruned (offset 0-.05). So no parameter of the current form reaches the band.
- **W1's bias pattern (-.5 at 1 answer, +.2 at 16+): level 2, harness and estimand.** The estimator adds
  `beta log(1 + n)` practice growth, but W1's truth is static (E.2). The first-encounter prior sits below W1's planted
  day-90 states.
- **W2's over-shrinking at 32+ (slope 1.54) and its low-count bias (+.5)** are the moving-state case, recorded as
  observed. They are not separated here.
No rung moves; `state-estimator` stays TRIAGED, level form.

## Part J. Clearing the remaining levels in ladder order (rules written 5 Nov, before any Part J run)

Configuration as Part I (`accept-`, `W1_INDEP_SITTING = 1`). Spent seeds only: **0-1 to calibrate, 37-40
to check** (37-38 get `-w1indep` caches by Part B's procedure; 39-40 reuse Part I's). OBS_2PL 0 and 1. One job per
(seed, OBS_2PL) (`estimator_recovery.py --partj SEED OBS`) calibrates once, then scores W0, W2, W1 with the practice
term on (Part I) and W1 with it off (J.1), and summarises E3 with its posterior variance times every k in J.2's grid.
At most 2 cores, detached.

### J.1 Level 2: the practice-growth mismatch in W1

W1's answers come from `answer_short`, which has no learning, and its truth is static (E.2). The estimator adds
`beta log(1 + n)` to the state after n answers. **Choice:** W1 is scored with the practice term **off**: `beta = 0` in
the filter's predictor and at the claim (a copy of the fitted model; items, prior and reference unchanged).
- **Why not give W1's truth the growth instead.** W1's answers are drawn without growth, so a truth that grows would
  plant a new mismatch: a truth the answers never reflected.
- **Where real learning is tested.** The case where real learners learn between answers is W2: the simulator's own
  learning, its own logged answers, and the truth read at each claim day. There the practice term stays on.
- So W1 isolates the static case, and W2 the learning case.

Reported: W1's E3 bias and 80% coverage by bin, on versus off, on seeds 0-1 and 37-40. **Cleared** if, with the term
off, W1's E3 |bias| at 16+ answers is <= 0.10 on both settings (it was +.20-.24 in Part I). The remaining W1 and W2
failures go to J.2 whatever J.1 shows; Part A's verdict for W1-off is reported beside.

### J.2 Level 6: one form candidate, a single variance-inflation factor

**Reason first.** With every nuisance term off and independent draws, coverage at 16+ reached .75 at best (Part F).
With the terms on it is .61-.69, over-confident in every bin and on both W1 and W2. The posterior variance on s is
smaller than the world's real variation around the 4PL's prediction: per-learner recognition, effort and idio are
response variation the 4PL treats as information. The smallest candidate that addresses that is **one factor k**
multiplying E3's posterior variance on s at the claim. The mean is unchanged, so P(s^ > c) and the intervals widen.
k is one number for all components, counts and worlds.

- **Grid:** k in {1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 8}.
- **Calibration (seeds 0-1 only):** k minimises the mean of (cov80 - 0.80)^2 over the 24 cells: W1 (term off, J.1)
  and W2, OBS_2PL 0 and 1, the six count bins with 1+ answers. Ties go to the smaller k. An edge fit (k = 1 or 8) is
  reported as one (PLAYBOOK §1, a sign of form).
- **Check (seeds 37-40, k frozen). It passes only if both hold on both OBS_2PL settings, for W1 (term off) and W2:**
  - **A.4.1 coverage:** 50/80/95% coverage within .45-.55 / .75-.85 / .92-.97 in every bin with 1+ answers;
  - **A.6.2 false mastery:** at P >= .95, at most .07 in every stratum that is not TOO FEW (A.6's strata).
- Reported beside it, deciding nothing: bias, slope and ECE per bin, criteria A.6.1 and A.6.3, and W0 with the same k.
  W0 is over-covered by construction at k > 1, which is the cost of a single global factor.

### J.3 If J.2 fails: stop and fly flagged (PROCESS 27)

Triage stops. `state-estimator` is recorded as **flies flagged** for flight 1: its over-confidence is a stated
uncertainty, and flight 1 measures the estimator's coverage and false mastery on real learners. This goes into
flight.yaml as **revision 6**, with the numbers. mechanisms.yaml changes only on a J.2 pass; on a pass,
`state-estimator` moves to CALIBRATED (audit: Part E/F).

### J.4 Results (5 Nov; `out/estimator/partj/partj.json`, jobs `out/estimator/partj/job-seed*-obs*.json`)

**J.1 (level 2): CLEARED.** With the practice term off, W1's E3 bias at 16+ answers is:

| seeds | OBS_2PL 0 | OBS_2PL 1 |
| --- | --- | --- |
| 0-1 | +.19 -> +.03 | +.17 -> +.02 |
| 37-40 | +.21 -> +.05 | +.19 -> +.04 |

All are within +-.10. Coverage barely moves (.68-.69), so the practice term carried the bias, not the over-confidence.
The low-count bias (-.44 to -.52 at 1 answer) remains: the first-encounter prior sits below W1's planted day-90
states, which is shrinkage towards a prior that the planting ignores by design. **Applied:** W1 is scored without the
practice term from here on, and `W1_INDEP_SITTING` now defaults to 1 (Part F's fix, applied from Part I).

**J.2 (level 6): FAIL.** The calibration on seeds 0-1 chose **k = 1.5**, an interior fit: loss .0023, against .0030
at k = 2 and .0176 at k = 1. On the check seeds 37-40 with k frozen at 1.5:

| world | OBS_2PL | 50 / 80 / 95% coverage, bins 1 .. 32+ | A.4.1 | false mastery at P >= .95 (unscaled) | A.6.2 |
| --- | --- | --- | --- | --- | --- |
| W1 (term off) | 0 | .43-.50 / .77-.80 / .91-.96 | fail (50% at 1 answer, 95% at 32+) | .27 (.31) | fail |
| W1 (term off) | 1 | .44-.49 / .76-.80 / .91-.96 | fail | .27 (.30) | fail |
| W2 | 0 | .36-.52 / .65-.81 / .87-.96 | fail (16+ answers) | .11 (.14) | fail |
| W2 | 1 | .36-.50 / .64-.79 / .86-.95 | fail | .12 (.15) | fail |

W0 at k = 1.5 is over-covered (80% coverage .86-.88), the cost of a single global factor. A single factor almost
fixes W1's coverage, but not W2's at 16+ answers, where the over-confidence grows with the count. **False mastery
barely moves** (.31 -> .27): at 16+ answers in W1, the 80% coverage of s* is now about .80, yet a quarter of the
P >= .95 claims fail the 30-day criterion. That gap is between s* (today's reference performance) and the criterion
(fresh CR items after 30 days without practice), not in the width of the posterior. It is recorded here, not triaged
(J.3).

**J.3: triage stopped.** `state-estimator` **flies flagged** on flight 1. In flight.yaml it is revision 6,
flagged uncertainty `state-estimator-overconfidence`, accepted in flight 1's `fly_flagged`, with its numbers in
`traces/estimator_flag.json`. `flight_readiness.py` now reads estimation as "flies flagged" for flight 1. Whether flight
1's proxies depend on the interval width was **not run**. mechanisms.yaml is unchanged (no pass).

## Part K. Did flight 1's real-learner statistics measure the flag? (rules written 6 Nov, before any Part K number)

**Why.** The item was PARKED on 4-5 Nov with the blocker "real-learner coverage and false mastery measured by flight 1"
(J.3; flight.yaml revision 6, flag `state-estimator-overconfidence`). Flight 1 has flown (spent): false mastery within
tolerance (E3 excess +.002 [+.001, +.003], F1 and F2 hold), N3 failed on the slope (.863), and the fresh-eyes audit
(`traces/audit_flight1_misses.md`) put the slope loss on sparse items (items with 30+ training rows: slope .968;
claimed-mastery rows .980). So the blocker's work has landed. What has not been checked is whether either real-learner
statistic **can see** the failure the flag names. Both are read from E3's predictive P: the slope is the recalibration
of P, and flight 1's false mastery is the observed error on claimed rows minus the model's own mean 1 - P on those rows
(`dry_flight.false_mastery`), not the simulator's A.6.2 criterion (fresh CR items 30 days later). E3's P integrates the
posterior by the probit approximation, P = c + (d - c) sigmoid(a (m + x - b) / kappa), kappa = sqrt(1 + pi a^2 v / 8),
so a too-narrow v moves P only through kappa, which is near 1 once v is small. If neither statistic moves when the
posterior is planted too narrow by the size Part J measured, flight 1's in-band readings say nothing about the flag.
This is a level 2 question (does the statistic measure the estimand the blocker names), not a parameter or form step:
nothing in the estimator changes. Spent data only: flight 1's saved per-row outputs on KDD Cup Bridge to Algebra
2006-07 (spent by flight 1) and the dry run's on assist17 (spent); one core; no seed, no held-out corpus.

### K.1 The planted floor (assist17, where E3's posterior mean m, variance v and practice term x are saved)

- **Planted world.** The true posterior SD is r times E3's: truth's predictive is P_r = sigmoid(logit(P) kappa(v) /
  kappa(r^2 v)), computed per row from the saved v, with c = 0, d = 1 and a = 2. Both choices make the floor **more**
  sensitive than E3 is (an asymptote compresses the change by d - c; a = 2 is at the top of E3's fitted discrimination
  range), so a floor that cannot see at these settings cannot see at E3's. a = 1 is reported beside it.
- **r grid:** 1.22 (= sqrt 1.5, Part J's fitted variance factor), **1.40** (the judged size: 80% coverage .64 at 32+
  answers in W2, 1.2816 / z(.82)), 2.0.
- **Outcomes:** y* ~ Bernoulli(P_r), 5 draws, seed 11; the null world is y* ~ Bernoulli(P). Reported as the mean over
  draws: E3's recalibration slope of y* on P (unpenalised logistic of y on logit P, as flight 1), and the false-mastery
  excess on E3's own claims (E3_mast >= .95), mean(1 - y*) - mean(1 - P).
- **Cells:** rows whose item has 30+ training rows in its fold (dense items, as the audit), by prior answers on the
  component (opp): 0, 1-3, 4-15, 16-31, 32+. False mastery is also read over all claims at 16+.
- **Verdict at r = 1.40, a = 2, judged on the 16-31 and 32+ bins (where Part J's W2 failure sits):** the slope **sees**
  the flag if the planted slope is below .90 in either bin; false mastery **sees** it if the planted excess over the
  claims at 16+ is above +.05 (flight 1's F1 tolerance) with at least 30 claims (else TOO FEW, which counts as not
  seeing). Strings, verbatim:
  - `FLIGHT 1 STATISTICS SEE THE FLAG` (both see),
  - `ONLY THE SLOPE SEES THE FLAG`,
  - `ONLY FALSE MASTERY SEES THE FLAG`,
  - `FLIGHT 1 STATISTICS CANNOT SEE THE FLAG` (neither).
- **Priors:** cannot see .75; only the slope .10; only false mastery .05; both .10.
- **Instrument check (must pass before K.1 is read):** the null world's slope is within .02 of 1 in every bin with
  10,000+ rows, and a planted miscalibration of P itself (logit P times 1.25 in truth) gives a slope within .03 of 1.25
  at 16+. If either fails the script is wrong and K.1 is not read.

### K.2 What the flag would cost in claims (Bridge to Algebra 2006-07, report only)

From E3_mast alone: a claim made with posterior probability p_mast = sf(z) would be made with sf(z / r) if the true
SD were r times wider. Reported per opp bin, dense and sparse items: the share of E3's claims (p_mast >= .95) that would
survive at r = 1.22, 1.40, 2.0, and the share of rows where p_mast is saturated at 0 or 1 in double precision (for those
the survival is read as the limit). This is what the flag means on real learners, and it decides nothing.

### K.3 The real read (report only; it counts against the flag only for a statistic K.1 says can see it)

E3's and Best-LR's recalibration slope on dense items by opp bin, learner-bootstrap 95% CI (200 resamples, seed 3),
on Bridge to Algebra 2006-07 (all rows, flight 1's judged set) and assist17. Strings:
`REAL DENSE-ITEM SLOPE IN BAND AT EVERY COUNT` (every bin's CI overlaps [.9, 1.1]) or
`REAL DENSE-ITEM SLOPE OUT OF BAND AT <bins>`, with the direction (below .9 is over-confident). Prior in band: .60.

### K.4 What follows (written before the run)

- `CANNOT SEE`: flight 1 measured false mastery and calibration on real learners, as the blocker asked, but neither
  statistic can detect a posterior too narrow by the size the simulator shows, so flight 1 neither confirms nor clears
  the flag. The item moves PARKED -> TRIAGED at level **harness** (no real-learner statistic yet sees posterior width).
  Proposed next step (its own registration, not run here): a real-learner posterior-predictive coverage test that does
  depend on v (the 80% interval for a learner's success rate on the next n dense-item answers on a component, scored
  without updating), which needs E3 re-run on a spent corpus with its calibrated model saved (rented machines). Proposal
  for the main session: the flag's spread file and the re-flight registration state that F1/F2 and the slope cannot see
  it.
- `ONLY ... SEES` or `SEE THE FLAG`: flight 1's in-band readings (K.3) on the seeing statistic count as real-learner
  evidence against the flag in those bins; the item moves PARKED -> TRIAGED at level **form** with the flag narrowed to
  what no statistic saw (a proposal; the flag itself is the main session's to change).
- Either way the simulator-side failures (Part J: W1 false mastery .27, W2 coverage at 16+) stay recorded; the gap J.4
  named between s* and the 30-day criterion is a level 1-2 question for a fresh-eyes audit before any further form step.

Script: `traces/estimator_partk.py`; output `traces/estimator_partk.json`. Results go in K.5 below, after the run.

### K.5 Results (6 Nov; one core, about 25 minutes; `traces/estimator_partk.json`)

**Instrument check: PASS.** The null world's slope is .999-1.006 in every bin; a planted miscalibration (truth's logit
times 1.25) gives 1.247-1.252 at 16+.

**K.1 verdict, verbatim: `FLIGHT 1 STATISTICS CANNOT SEE THE FLAG`** (prior .75). At the judged size (true SD 1.40
times E3's) and the most sensitive bracket (a = 2, no asymptotes), the planted slope is .908 at 16-31 answers and .932
at 32+, both inside flight 1's band. The planted false-mastery excess over the 74 claims at 16+ is +.049, inside the
+.05 tolerance (all 1,996 claims: +.016). Both are close to their limits at a = 2. At a = 1 the slope is .968 and .979
and the excess +.009, so at E3's own settings neither statistic sees the flag.

| planted world (dense items, assist17) | slope 0 | 1-3 | 4-15 | 16-31 | 32+ | FM excess, claims 16+ (74) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| null | 1.006 | 1.001 | 1.000 | .999 | 1.001 | −.005 |
| a = 2, r = 1.22 | .934 | .933 | .939 | .952 | .962 | −.016 |
| **a = 2, r = 1.40 (judged)** | .879 | .875 | .889 | **.908** | **.932** | **+.049** |
| a = 2, r = 2.0 | .713 | .719 | .744 | .779 | .824 | +.033 |
| a = 1, r = 1.40 | .948 | .953 | .960 | .968 | .979 | +.009 |

Why it cannot see: E3's posterior variance on dense items falls with count (median v .30 at the first answer, .17 at
16-31, .12 at 32+), and P depends on v only through kappa. So a posterior that is too narrow by a fixed ratio moves P
least where Part J's W2 failure is largest. The slope sees the planted world best at low counts, which is the opposite
of the pattern the flag describes.

**K.2 (Bridge to Algebra 2006-07, report only).** If the true SD were 1.40 times E3's, 77% of flight 1's 951,588 E3
mastery claims would survive (45% at r = 2.0). On dense items, 32-39% would survive at 0-3 answers and 93% at 32+.
Fewer than 2% of claims are saturated. These are the claims that flight 1's false-mastery statistic accepted.

**K.3 real read (report only; K.1 says it does not bear on the flag at 16+).**
- Bridge 2006-07 dense items: `REAL DENSE-ITEM SLOPE IN BAND AT EVERY COUNT`. E3 is at .935-.990 (32+: .990
  [.972, 1.007]). Best-LR is at .864-.978.
- assist17 dense items: `REAL DENSE-ITEM SLOPE OUT OF BAND AT 0 (above 1.1), 1-3 (above 1.1)`. This is
  under-confidence at the first answers (1.174, 1.194), not over-confidence. 16-31 is .932 and 32+ is .915
  [.897, .934].
- Neither corpus shows a slope that falls with count the way W2's coverage does.

**What follows (K.4, applied).** Flight 1 measured calibration and false mastery on real learners, which is what the
blocker asked for. Neither statistic can see a posterior that is 1.4 times too narrow at 16+ answers, so flight 1
neither confirms nor clears `state-estimator-overconfidence`. The item moves PARKED -> TRIAGED at level **harness**:
no real-learner statistic yet sees posterior width. The next step is the posterior-predictive coverage test K.4 names.
It needs E3 re-run on a spent corpus with its calibrated model saved, so it has its own registration.
