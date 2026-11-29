# Sobol' floor: the g-function through the GP emulator (exploration, no simulator runs)

Rule written 2026-11-05 (Denver), **before `sobol_gp.py floor` was run for the first time**. Nothing below the
Results heading was known when the rule was written. Code: `sobol_gp.py` (the emulator is `hm_gp.py`'s, unchanged).
Source of the test case: Santner, Williams & Notz, 2014 draft, (7.4.27), p. 181; review
`reviews/2026-11-05-santner-computer-experiments.md` item 1 and its pilot step 0.

## What is planted

- **Function.** g(u) = prod over i = 1..4 of (|4 u_i − 2| + a_i) / (1 + a_i), a = (0, 1, 9, 99), plus a fifth input
  u_5 that g never reads (the inert dummy). Inputs uniform on [0, 1]^5.
- **Analytic indices** (V_i = 1 / (3 (1 + a_i)²), V = prod(1 + V_i) − 1):
  S = .7419, .1855, .0074, .0001; T = .8064, .2481, .0107, .0001; V = .4493. Dummy S = T = 0.
- **Design.** 10d = 50 points, a maximin Latin hypercube from `history.maximin_lhd` (best of 1,000 random LHDs),
  generator seed [20261031, 500 + rep].
- **Noise.** White Gaussian noise added to every design point, variance = ratio × V, at **two ratios, .10 and .30**,
  one seed per point (k = 1). Three replicates per ratio (rep 0, 1, 2: a different design and noise draw each).
- **Emulator.** Exactly `hm_gp.py`'s: ridge quadratic mean (`history.emulate`, 5-fold CV lambda) plus an ARD
  squared-exponential GP on its residuals (`hm_gp.gp_fit`, 3 restarts), the nugget **fixed at the planted noise
  variance** (the analogue of `GP_NOISE=replicates`, the variant adopts).
- **Indices.** Saltelli (2010) main effects and Jansen totals by Monte Carlo on the posterior mean, N = 20,000.

## Pass rule (all six gating fits must pass)

For every ratio and replicate:
1. |S_i − analytic S_i| ≤ .10 and |T_i − analytic T_i| ≤ .10 for i = 1..4;
2. the dummy's T < .05;
3. T_1 > T_2 > max(T_3, T_4, T_dummy). (Inputs 3 and 4, whose analytic T are .011 and .0001, are not ordered
   against each other or the dummy: their difference is a tenth of the tolerance.)

**If any gating fit fails, the floor fails: no real index is read** (`sobol_gp.py study` refuses, by
`out/sobol-floor.json`), and the code is fixed and the floor re-run under this same rule, with the failure reported.

## Reported, never gating

- The same fits with the nugget **fitted** by marginal likelihood (hm_gp's default variant).
- A **control** with the nugget forced near zero (1e-4 × var(y)): the GP then interpolates the noise. Expected
  direction, stated now: the dummy's T and the interaction share (T − S) rise with the noise ratio. If they do not,
  the floor is not sensitive to the nugget, and that is reported as a weakness of the floor.
- Posterior-draw bands: 5–95% over 40 random-Fourier-feature draws (1,000 features) at the fixed nugget, and how
  many analytic T fall inside them.

## Use in study pc (demonstration only)

When the floor passes, `sobol_gp.py study` is run on study pc's stored design and runs (GP_NOISE=replicates, exactly
`out/HM-GP-COMPARE-pc-repnoise.md`'s setting). A statistic's indices are computed only if its emulator passes
held-out R² ≥ .7 and 2-SD coverage .80–1.0. Each row's noise-to-signal ratio (nugget / variance of its training
means) is printed; a row above .30 is beyond what this floor tested and is marked. The output is a demonstration:
it changes no decision, design, band or registered test.

## Results

### Run 1: the rule as written (hm_gp.py's ridge mean)

`python3 sobol_gp.py floor`, 2026-11-05, one core, 14 s. **The floor FAILS: 1 of 6 gating fits passes.**

Analytic (a = 0, 1, 9, 99): S = 0.7419, 0.1855, 0.0074, 0.0001; T = 0.8064, 0.2481, 0.0107, 0.0001; V = 0.4493. Dummy: S = T = 0.

| ratio | rep | nugget | S (x1..x4, dummy) | T (x1..x4, dummy) | max abs error S | max abs error T | T dummy | order T1>T2>rest | pass |
|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0 | fixed at planted | 0.672, 0.170, 0.019, 0.016, 0.009 | 0.712, 0.241, 0.061, 0.035, 0.030 | 0.070 | 0.094 | 0.030 | yes | **yes**  |
| 0.10 | 0 | fitted (reported) | 0.746, 0.098, 0.020, 0.018, 0.010 | 0.781, 0.156, 0.065, 0.037, 0.031 | 0.087 | 0.093 | 0.031 | yes | **yes** (not gating) |
| 0.10 | 0 | near zero (control) (reported) | 0.496, 0.209, 0.038, 0.030, 0.020 | 0.590, 0.331, 0.117, 0.067, 0.057 | 0.246 | 0.217 | 0.057 | yes | no (not gating) |
| 0.10 | 1 | fixed at planted | 0.657, 0.156, 0.003, 0.015, 0.007 | 0.738, 0.244, 0.054, 0.022, 0.068 | 0.085 | 0.069 | 0.068 | yes | no  |
| 0.10 | 1 | fitted (reported) | 0.758, 0.109, 0.003, 0.015, 0.009 | 0.789, 0.141, 0.056, 0.023, 0.072 | 0.077 | 0.107 | 0.072 | yes | no (not gating) |
| 0.10 | 1 | near zero (control) (reported) | 0.535, 0.203, 0.007, 0.027, 0.025 | 0.608, 0.261, 0.104, 0.042, 0.147 | 0.207 | 0.199 | 0.147 | yes | no (not gating) |
| 0.10 | 2 | fixed at planted | 0.721, 0.123, 0.029, 0.026, -0.000 | 0.820, 0.133, 0.051, 0.058, 0.076 | 0.063 | 0.115 | 0.076 | yes | no  |
| 0.10 | 2 | fitted (reported) | 0.711, 0.125, 0.030, 0.032, -0.000 | 0.811, 0.137, 0.050, 0.064, 0.077 | 0.060 | 0.111 | 0.077 | yes | no (not gating) |
| 0.10 | 2 | near zero (control) (reported) | 0.588, 0.141, 0.039, 0.042, 0.013 | 0.755, 0.163, 0.054, 0.125, 0.149 | 0.154 | 0.125 | 0.149 | yes | no (not gating) |
| 0.30 | 0 | fixed at planted | 0.601, 0.107, 0.052, 0.029, 0.034 | 0.680, 0.204, 0.112, 0.097, 0.062 | 0.141 | 0.127 | 0.062 | yes | no  |
| 0.30 | 0 | fitted (reported) | 0.480, 0.132, 0.053, 0.046, 0.024 | 0.619, 0.267, 0.112, 0.207, 0.147 | 0.262 | 0.207 | 0.147 | yes | no (not gating) |
| 0.30 | 0 | near zero (control) (reported) | 0.418, 0.159, 0.077, 0.041, 0.051 | 0.531, 0.301, 0.166, 0.143, 0.092 | 0.324 | 0.275 | 0.092 | yes | no (not gating) |
| 0.30 | 1 | fixed at planted | 0.640, 0.106, 0.009, 0.005, 0.089 | 0.676, 0.180, 0.097, 0.011, 0.163 | 0.102 | 0.131 | 0.163 | yes | no  |
| 0.30 | 1 | fitted (reported) | 0.663, 0.103, 0.009, 0.005, 0.076 | 0.694, 0.177, 0.095, 0.011, 0.146 | 0.082 | 0.113 | 0.146 | yes | no (not gating) |
| 0.30 | 1 | near zero (control) (reported) | 0.389, 0.176, 0.013, 0.008, 0.157 | 0.462, 0.293, 0.157, 0.018, 0.278 | 0.353 | 0.344 | 0.278 | yes | no (not gating) |
| 0.30 | 2 | fixed at planted | 0.731, 0.150, 0.033, 0.009, 0.004 | 0.816, 0.169, 0.045, 0.014, 0.061 | 0.035 | 0.079 | 0.061 | yes | no  |
| 0.30 | 2 | fitted (reported) | 0.726, 0.153, 0.033, 0.009, 0.004 | 0.812, 0.172, 0.046, 0.014, 0.062 | 0.033 | 0.076 | 0.062 | yes | no (not gating) |
| 0.30 | 2 | near zero (control) (reported) | 0.574, 0.235, 0.050, 0.012, 0.005 | 0.703, 0.264, 0.071, 0.022, 0.096 | 0.168 | 0.103 | 0.096 | yes | no (not gating) |

Posterior-draw bands (40 random-Fourier-feature draws, 1000 features; reported, not gating):

- ratio 0.10 rep 0: design min distance 0.298 (median random 0.186); analytic T inside the 5-95% posterior band for 1 of 4 inputs; T bands [0.66, 0.79], [0.22, 0.36], [0.06, 0.07], [0.03, 0.04], [0.02, 0.03]
- ratio 0.10 rep 1: design min distance 0.321 (median random 0.186); analytic T inside the 5-95% posterior band for 2 of 4 inputs; T bands [0.69, 0.82], [0.21, 0.33], [0.04, 0.06], [0.02, 0.02], [0.06, 0.10]
- ratio 0.10 rep 2: design min distance 0.308 (median random 0.186); analytic T inside the 5-95% posterior band for 1 of 4 inputs; T bands [0.80, 0.86], [0.10, 0.15], [0.03, 0.07], [0.04, 0.10], [0.06, 0.08]
- ratio 0.30 rep 0: design min distance 0.298 (median random 0.186); analytic T inside the 5-95% posterior band for 1 of 4 inputs; T bands [0.61, 0.72], [0.19, 0.27], [0.10, 0.15], [0.09, 0.13], [0.05, 0.08]
- ratio 0.30 rep 1: design min distance 0.321 (median random 0.186); analytic T inside the 5-95% posterior band for 0 of 4 inputs; T bands [0.61, 0.72], [0.16, 0.20], [0.08, 0.11], [0.01, 0.01], [0.13, 0.20]
- ratio 0.30 rep 2: design min distance 0.308 (median random 0.186); analytic T inside the 5-95% posterior band for 1 of 4 inputs; T bands [0.80, 0.88], [0.13, 0.20], [0.03, 0.05], [0.01, 0.02], [0.04, 0.07]

**Run 1 verdict: FAILS** (every gating fit, 2 noise ratios x 3 replicates, within ±0.10 on S and T, dummy T < 0.05, T1 > T2 > the rest).


**Diagnosis (after run 1; not a rule).** The Saltelli code itself is right: on the true g-function (no emulator) it
gives S = .745, .184, .008, .000, .000 and T = .821, .248, .011, .000, .000, within .015 of analytic. The leak is the
**ridge quadratic mean**. With 50 points it carries 21 features (constant, 5 linear, 5 squares, 10 products), and it
alone gives the dummy T = .10-.28 (.096 to .278 over the six fits). Even with **no noise at all** the full emulator gives the dummy T = .12-.13, all of
it from the ridge part (the GP then collapses to length scales near .05 and adds nothing between points). The
nugget is not the problem: the near-zero-nugget control does inflate the dummy and the interaction share, as stated in
advance (dummy T up to .28 at ratio .30), so the floor is sensitive to it. At 200 points, ratio .30, the same ridge-mean
emulator gives T = .875, .108, .016, .017 and dummy .006 (one fit, a check, not a floor): the leak is a small-sample
property of a quadratic mean with many cross terms, which study pc's 18-constant mean (190 features on about 460
points) may share. This is a finding about as written: **the indices cannot yet be read from hm_gp.py's
existing ridge-mean fits.** No pc index was computed under run 1.

### Amendment 1 (written after run 1 failed, before the variant ran)

One variant, the rule above unchanged in every other respect (same function, designs, noise draws, nugget fixed at the
planted variance, tolerances, dummy limit, order condition, all six gating fits): **a GP with a constant mean** (the
sample mean of y) in place of the ridge quadratic, so that every non-constant part of the emulator is the ARD GP,
whose length scale for an inert input can grow without bound. `python3 sobol_gp.py floor constant`. This is the
book's own model (§7.5.3, a GP with a constant mean). If it passes, the pc demonstration is run with a constant-mean
GP **refitted** on pc's runs (replicate nugget), reported as such and not as hm_gp.py's existing fits; if it fails,
no pc index is computed and waits for a method change decided by the main session.

### Run 2: amendment 1 (constant-mean GP)

`python3 sobol_gp.py floor constant`, 2026-11-05, one core. **The floor FAILS: 4 of 6 gating fits pass.** All three
fits at noise ratio .10 pass, with the dummy's T at .000 in every one. At ratio .30, rep 0 gives input 3 a spurious
T of .14 (order fails), and rep 2 loses input 2 entirely: its length scale goes to the bound, and T_1 reads 1.01.

Emulator mean: constant.

Analytic (a = 0, 1, 9, 99): S = 0.7419, 0.1855, 0.0074, 0.0001; T = 0.8064, 0.2481, 0.0107, 0.0001; V = 0.4493. Dummy: S = T = 0.

| ratio | rep | nugget | S (x1..x4, dummy) | T (x1..x4, dummy) | max abs error S | max abs error T | T dummy | order T1>T2>rest | pass |
|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0 | fixed at planted | 0.790, 0.142, -0.000, -0.000, -0.000 | 0.849, 0.202, 0.000, 0.001, 0.000 | 0.048 | 0.046 | 0.000 | yes | **yes**  |
| 0.10 | 0 | fitted (reported) | 0.797, 0.141, -0.000, -0.000, -0.000 | 0.850, 0.194, 0.000, 0.000, 0.000 | 0.055 | 0.054 | 0.000 | yes | **yes** (not gating) |
| 0.10 | 0 | near zero (control) (reported) | 0.790, 0.047, -0.003, -0.000, -0.000 | 0.942, 0.170, 0.042, 0.000, 0.000 | 0.139 | 0.136 | 0.000 | yes | no (not gating) |
| 0.10 | 1 | fixed at planted | 0.685, 0.204, -0.000, 0.009, 0.000 | 0.764, 0.290, 0.000, 0.013, 0.000 | 0.057 | 0.043 | 0.000 | yes | **yes**  |
| 0.10 | 1 | fitted (reported) | 0.719, 0.206, -0.000, 0.005, 0.000 | 0.769, 0.266, 0.000, 0.005, 0.000 | 0.022 | 0.037 | 0.000 | yes | **yes** (not gating) |
| 0.10 | 1 | near zero (control) (reported) | 0.470, 1.453, 1.321, 0.409, 0.975 | 0.797, 0.981, 0.894, 0.894, 0.985 | 1.314 | 0.894 | 0.985 | no | no (not gating) |
| 0.10 | 2 | fixed at planted | 0.790, 0.175, 0.000, 0.003, 0.000 | 0.841, 0.208, 0.000, 0.005, 0.000 | 0.048 | 0.040 | 0.000 | yes | **yes**  |
| 0.10 | 2 | fitted (reported) | 0.794, 0.175, 0.000, 0.003, 0.000 | 0.842, 0.205, 0.000, 0.004, 0.000 | 0.052 | 0.043 | 0.000 | yes | **yes** (not gating) |
| 0.10 | 2 | near zero (control) (reported) | 0.655, 0.159, 0.004, 0.015, 0.001 | 0.821, 0.291, 0.013, 0.082, 0.003 | 0.087 | 0.082 | 0.003 | yes | **yes** (not gating) |
| 0.30 | 0 | fixed at planted | 0.696, 0.056, 0.063, 0.022, -0.000 | 0.827, 0.127, 0.143, 0.062, 0.000 | 0.130 | 0.132 | 0.000 | no | no  |
| 0.30 | 0 | fitted (reported) | 0.848, 0.073, -0.000, 0.000, -0.000 | 0.901, 0.130, 0.000, 0.000, 0.000 | 0.113 | 0.118 | 0.000 | yes | no (not gating) |
| 0.30 | 0 | near zero (control) (reported) | 0.597, 0.053, 0.000, 0.034, -0.009 | 0.847, 0.203, 0.000, 0.224, 0.120 | 0.145 | 0.223 | 0.120 | no | no (not gating) |
| 0.30 | 1 | fixed at planted | 0.801, 0.136, 0.000, 0.000, 0.000 | 0.854, 0.207, 0.000, 0.000, 0.001 | 0.059 | 0.047 | 0.001 | yes | **yes**  |
| 0.30 | 1 | fitted (reported) | 0.766, 0.123, 0.000, 0.000, 0.006 | 0.856, 0.237, 0.000, 0.000, 0.031 | 0.062 | 0.050 | 0.031 | yes | **yes** (not gating) |
| 0.30 | 1 | near zero (control) (reported) | -0.128, 0.044, 0.071, -0.162, -0.060 | 0.760, 0.827, 0.688, 0.809, 0.768 | 0.870 | 0.809 | 0.768 | no | no (not gating) |
| 0.30 | 2 | fixed at planted | 0.987, 0.000, -0.000, 0.006, -0.000 | 1.012, 0.000, 0.000, 0.020, 0.000 | 0.245 | 0.248 | 0.000 | no | no  |
| 0.30 | 2 | fitted (reported) | 1.006, 0.000, -0.000, 0.000, -0.000 | 1.016, 0.000, 0.000, 0.000, 0.000 | 0.264 | 0.248 | 0.000 | no | no (not gating) |
| 0.30 | 2 | near zero (control) (reported) | 0.836, 0.001, -0.000, 0.012, -0.000 | 0.992, 0.012, 0.032, 0.149, 0.000 | 0.185 | 0.236 | 0.000 | no | no (not gating) |

Posterior-draw bands (40 random-Fourier-feature draws, 1000 features; reported, not gating):

- ratio 0.10 rep 0: design min distance 0.298 (median random 0.186); analytic T inside the 5-95% posterior band for 2 of 4 inputs; T bands [0.72, 0.90], [0.17, 0.31], [0.00, 0.00], [0.00, 0.01], [0.00, 0.00]
- ratio 0.10 rep 1: design min distance 0.321 (median random 0.186); analytic T inside the 5-95% posterior band for 2 of 4 inputs; T bands [0.71, 0.87], [0.24, 0.39], [0.00, 0.00], [0.02, 0.06], [0.00, 0.00]
- ratio 0.10 rep 2: design min distance 0.308 (median random 0.186); analytic T inside the 5-95% posterior band for 2 of 4 inputs; T bands [0.77, 0.90], [0.14, 0.33], [0.00, 0.00], [0.00, 0.02], [0.00, 0.00]
- ratio 0.30 rep 0: design min distance 0.298 (median random 0.186); analytic T inside the 5-95% posterior band for 2 of 4 inputs; T bands [0.64, 0.86], [0.11, 0.34], [0.11, 0.39], [0.04, 0.14], [0.00, 0.00]
- ratio 0.30 rep 1: design min distance 0.321 (median random 0.186); analytic T inside the 5-95% posterior band for 2 of 4 inputs; T bands [0.77, 0.93], [0.15, 0.35], [0.00, 0.00], [0.00, 0.00], [0.00, 0.01]
- ratio 0.30 rep 2: design min distance 0.308 (median random 0.186); analytic T inside the 5-95% posterior band for 0 of 4 inputs; T bands [1.01, 1.04], [0.00, 0.00], [0.00, 0.00], [0.01, 0.05], [0.00, 0.00]

**Run 2 verdict: FAILS** (every gating fit, 2 noise ratios x 3 replicates, within ±0.10 on S and T, dummy T < 0.05, T1 > T2 > the rest).


## Verdict

**The floor fails under the rule as written and under amendment 1. No real index was read: `sobol_gp.py study`
refuses (`out/sobol-floor.json`), and no Sobol' index of study pc or any other study was computed.** 
"Sobol' indices from the GP emulators already fitted" does not hold up at 10d. The ridge quadratic mean of `hm_gp.py`
leaks variance into inert inputs, so its fits cannot carry the indices. A constant-mean GP recovers the g-function at
noise ratio .10 (3 of 3) but not reliably at .30 (1 of 3) from 50 points. No further variant was tried. The next
step is the main session's: a new rule written before it runs. Candidates, not tried: a constant-mean GP with a
stated noise ceiling, or more points per dimension.

For that decision, one figure from study pc that reads no index: across its 33 statistics with replicate seeds, the
ratio of replicate noise variance to the variance of the training means has median .087 (IQR .057-.267). 17 are below
.10 and 25 below .30, on 460 training points over 18 constants (about 26 per dimension, not 10).

## Re-test on the Ishigami function (rule written 5 Nov 2026, 16:50 Denver-UTC heartbeat, before any code ran)

The g-function result was seen, so the amended rule is tested on a function nothing here has touched.

- **Planted:** Ishigami, f = sin x1 + 7 sin² x2 + 0.1 x3⁴ sin x1 on [-π, π]³ (uniform), plus an inert fourth column.
  Analytic indices: S = (.3139, .4424, 0), T = (.5576, .4424, .2437); dummy 0.
- **Design:** 10d = 40 points, maximin LHS (history.py), unit coordinates mapped to the box.
- **Emulator:** constant-mean GP, nugget fixed at the planted noise variance (the gating mode, as before);
  fitted nugget and near-zero nugget reported, never gating.
- **Fits:** noise ratio (noise variance / Var f) .05 and .10, three replicate designs each: six gating fits.
- **Pass rule (unchanged):** a fit passes when every S and T of x1..x3 is within ±.10 of the analytic value and
  T of the dummy is below .05. The floor passes when at least 5 of the 6 gating fits pass.
- **If it passes:** Sobol' indices are used only for GP fits whose measured seed-noise ratio is at most .10; above
  that, form signs are tested with Morris elementary effects on direct runs. **If it fails:** no Sobol' index is read
  from any study, and Morris on direct runs is the only sensitivity tool; no further variant is tried without a new
  rule written first.

### Results (5 Nov 2026, run once under the rule above)

`python3 sobol_gp.py ishigami` (out/sobol-floor-ishigami.log, out/sobol-floor-ishigami.json): **0 of 6 gating fits
passed; the floor FAILS.** At 40 points (10d) the constant-mean GP misreads the Ishigami indices at both noise ratios:
T errors .22-.44, and in two of six designs (rep 1 at both ratios) the inert dummy took x2's effect (T dummy .67-.69).
The fitted nugget swallows everything but x1 (S1 ≈ 1) in all six.

Harness checks (level 1-4, reported, never gating): the same Saltelli/Jansen estimator on the true function at
n = 50,000 gives S = (.314, .439, -.003, 0), T = (.552, .444, .241, 0) against the analytic (.314, .442, 0) and
(.558, .442, .244), so the estimator and the analytic values are right and the failure is the emulator's. One
diagnostic fit at 160 points (40 per dimension, ratio .05) read S = (.320, .440, -.002, 0), T = (.539, .500, .224, 0),
inside ±.06: the shortfall is points per dimension, not the method. That fit was seen after the rule and is **not**
adopted from; any further attempt needs a new rule written first.

### Verdict

**Per: no Sobol' index is read from any study. Morris elementary effects on direct runs are the only
sensitivity tool.** Study pc's ~26 points per dimension sits between the failing 10 and the one diagnostic 40, so
its indices are not read either.
