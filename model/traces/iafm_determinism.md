# iAFM fit determinism (code level, PLAYBOOK §1 level 4)

Asked: the iAFM estimation (`iafm.fit_iafm`, called by `patterns.iafm_stats` under `HARNESS_IAFM`) moved
15-17 `IAFM_*` statistics per run beyond a relative 1e-9 on a rented CPU without AVX-512 while ~430 simulator
statistics reproduced (`out/overlay1-go.md`; largest `IAFM_sd_delta_i` 3.6e-02, the rest up to 6e-04). Find why, fix
the fit, check it. Script: `traces/iafm_determinism.py`. Attempt logs: the four flight-1 runs below re-run on this
machine with the simulator unchanged and the log the harness receives saved to a working copy (not
committed: model output, regenerable by the script's `--dump` recipe).

## Rule for success (written 2026-11-05 before any check of the fixed fit was run)

The fixed fit passes when, on spent seeds 0 and 1 at the flight-1 stack (both arms, TAG and OVERRIDE lines as in
`out/consolidate/overlay1-rep-jobs.txt`: `f1occ` = the candidate switches + harness flags, `base-f1` = harness flags
only):

- **R1 determinism.** Every `IAFM_*` statistic `stats_from_log` returns agrees to a relative 1e-9 (the I2 rule:
  |a - b| <= 1e-9 max(|a|, |b|) + 1e-12) between this machine's native maths (AVX-512) and the same machine forced onto
  AVX2 with `OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES='AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL
  AVX512_ICL AVX512_SPR'`, all with `OMP_NUM_THREADS=1`, on the same attempt log.
- **R2 same estimate.** The fixed fit's converged estimates on this machine differ from the stored runs
  (`out/patterns-v7k-ee-{f1occ,base-f1}-seed{0,1}.json`) by no more than the precision the old fit reached, measured as
  its between-machine spread (stored vs rented `ov1rep`, `ov1rep-base` re-runs). **Stop rule:** if C1 `IAFM_theta` or
  C2 `IAFM_delta` moves from its stored value by more than |stored - rented| for that arm and seed, that is a finding,
  not a fix: report it and do not adopt.
- The differences from the stored runs are reported whatever they are. The stored counted results (flight 1,
  seeds 62-66) used the old fit; nothing is regenerated here.
- A check is not a floor unless it can fail: the old fit is put through R1 too, and must fail it on this machine.

Prior (recorded before the check): R1 passes for the fixed fit, p = 0.6; the R2 stop rule fires, p = 0.25.

## Why (diagnosis, `--diagnose`, f1occ seed 0, maths domain, 108,000 rows, 1,500 learners, 8 KCs; `out/audit/iafm-determinism-diag-f1occ-seed0-d0.json`)

- **The fragility is entirely in the fit, and it is the maths library's rounding.** The four attempt logs re-made here
  feed the old fit (iafm.py at an earlier commit) to the stored values bit for bit. The same old fit on the same logs with
  OpenBLAS forced to Haswell *and* numpy's AVX-512 loops off reproduces the rented machine's (`ov1rep`) values **bit for
  bit** (f1occ seeds 0 and 1: every key equal, max difference 0.0). So the rented CPU's 3.6e-02 is exactly this
  machine's maths without AVX-512.
- Note on the env in R1: in numpy 2.4 the names `AVX512F ... AVX512_SPR` do not disable numpy's AVX-512 loops (the
  dispatch targets are `X86_V3`/`X86_V4`; np.exp output is unchanged); that env changes OpenBLAS only. A third env,
  `NPY_DISABLE_CPU_FEATURES='X86_V4 AVX512_ICL AVX512_SPR'` plus Haswell OpenBLAS ("haswellv3"), does change numpy's exp
  and log1p, and is the one that matches the rented CPU. Both are reported.
- **What the old fit does wrong.** The covariance parameters x (log-Cholesky) were optimised by L-BFGS-B on a
  forward-difference gradient (eps 1e-5) with scipy's default stops (factr 1e7, gtol 1e-5, maxiter 200).
  1. The forward-difference gradient is biased by h f''/2: on the two Cholesky off-diagonals (curvature 2.2e5 and 1.1e5)
     the error is 1.10 and 0.69 against an exact gradient of -1.49 and -0.99 (central differences converge on the exact
     gradient as h falls: h 1e-6 gives -1.49103 vs exact -1.49103).
  2. On the log scale a variance near zero has gradient and curvature that vanish with it (d/dx = l d/dl). The outer
     Hessian at the optimum has eigenvalues 2.3e-4 ... 2.2e5: **condition number 1.0e9**. The flat direction is the log
     Cholesky diagonal of delta_i (the part of the slope SD not explained by its correlation with the intercept).
  3. L-BFGS-B stopped on "relative reduction of f <= factr*epsmch" (37 iterations, 336 evaluations) - i.e. where the
     per-step gain fell below ~1.6e-4 log-lik units in that flat valley, **0.21 log-likelihood units below the maximum**.
     Where in the valley it stops depends on line-search decisions, which flip with last-bit changes in `inv`/`solve`/
     `slogdet` (OpenBLAS kernels) and in exp/log1p (numpy SIMD). Starting values were already fixed and the inner mode
     (penalised Newton) converges to machine precision from any warm start (same x, different warm start: identical f),
     so neither is the cause. No random restarts exist.
- Across all 32 fits (4 logs x 4 domains x caps 9 and 20) the old fit is **below the maximum in every one**: by 3e-5 to
  3.8 log-likelihood units (median 0.10). Per-domain `sd_delta_i` was off by up to 40% (0.0105 -> 0.0064, 0.0236 ->
  0.0144); on maths in f1occ seed 0 the maximum is a boundary (singular) fit, corr(theta_i, delta_i) -> 1, where the old
  fit reported 0.77.

## Fix (`iafm.fit_iafm(..., exact=True)`; harness switch `patterns.HARNESS_IAFM_EXACT`, default 0)

1. The exact gradient of the Laplace log likelihood in x: the envelope term, the log-determinant term through the
   weights (dw/deta = w(1 - 2 mu)) with each row's leverage z' H_rr^-1 z, and the mode's own dependence on x by the
   implicit function theorem (one extra solve with the existing Schur pieces). Checked against central differences.
2. Optimised in the Cholesky factors themselves (diagonals bounded at 1e-4 as before: the same feasible set; lme4's
   choice), not their logs: condition of the free Hessian 981 instead of 1.0e9. A first version on the log scale passed
   cap-9 but its cap-20 maths fit stopped 2.3 units short and differed across envs by 1.1e-7; that is what forced (2).
3. L-BFGS-B with ftol 1e-15, gtol 1e-10, then Newton on the free parameters (Hessian by central differences of the exact
   gradient, backtracking) to the gradient's root; final gradients ~1e-11.
Cost: about the same as the old fit (3-4 min per run for the 8 fits, one core). With the switch off, the fit is the old
code path bit for bit (checked on f1occ seed 0: all 19 keys identical).

## Result (`out/audit/iafm-determinism-compare.txt`; `--compare`)

- **R1 PASS for the fixed fit**: on all four runs, 0 of 19 `IAFM_*` keys differ beyond 1e-9 between native and either
  AVX2 env; largest relative difference 3.7e-10 (`IAFM_sd_delta_i`; theta and delta ~1e-11). The old fit fails R1 on
  every run (15-17 of 19 keys; up to 5.4e-02), so the check can see the fragility.
- **R2 stop rule FIRED: this is a finding, not a fix.** The converged estimates move from the stored ones by more than
  the old between-machine spread on every run: C1 `IAFM_theta` by [sealed] to [sealed] (2 to 13 times the spread), C2
  `IAFM_delta` by [sealed] to [sealed] (8 to 24 times); `IAFM_sd_delta_i` by up to [sealed] (up to 440 times; 6% of its
  value); `IAFM_sd_theta_i` by up to 4.7e-04. The between-machine spread understated the old fit's error because both
  machines share the same biased gradient and stopping rule; its real precision was ~1e-5 on theta and delta and ~10%
  on sd_delta_i. Per the rule, the fix is not adopted: `HARNESS_IAFM_EXACT` stays 0 and nothing stored is regenerated.
- Size against the bands: C1 (theta about -0.60 against a band from -inf to .718 and a size band from .285 to .718) and
  C2 (delta about .043-.049 against .08) move in the fifth decimal, so no C1/C2 verdict in (C1 -0.633, C2 .047)
  could change; the stored values themselves, and any key read to 1e-9, would.

Prior was R1 pass .6, stop rule .25: R1 passed; the stop rule fired.
