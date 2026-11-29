## v7w: self-concept formation with weaker, less local comparisons and a residual (draft, before any run)

**Sources.**
- Review K14 (`a literature note`): pattern
  definitions and bands.
- The v7t and v7t2 reviews (`reviews/`): why P2 is a calibration target.

**Null (the current model, seed 0, `out/explore-selfconcept-seed0.json`).** Observed self-concept at
reliability .85, year 2 unless stated. Every K14 row fails:

| Pattern | Model | Band |
|---|---|---|
| DC1, near path | +.48 | −.03 to +.10 |
| DC2, far path | −.40 | −.03 to −.15 |
| DC3, ratios near / far | +.55 / −.45 | −.05 to .15 / −.25 to −.05 |
| DC4, near − far r | .89 | .15–.55 |
| DV1, year 1 | .02 | .15–.35 |
| BF1 | −.64 | −.10 to −.35 |
| BF2 | −.91 | −.25 to −.70 |
| RE1 | .03 | .08–.20 |
| RE2 | .18 | .03–.13 |
| RE4 coefficient | .77 | .35–.65 |
| RE4 r | .87 | .55–.80 |

**Current rule (weekly; `world.py`).**
beta_d += RHO (own_d − beta_d) − K (far_d − own_d) + KN (near_d − own_d), where own, far and near are
within-class z-scores of recent accuracy (RHO .10, K .15, KN .05). Its fixed point is
(1 + a − c)·own − (a/2)·Σ far + c·near, with a = K/RHO = 1.5 and c = KN/RHO = .5. The derived ratios
are near/matching +.25 and far/matching −.375 per far domain (K14). Purely class-relative standing gives
BF2 ≈ −1.

**Change (switch `SC_V7W`, off by default).**
1. **Frame of reference.** Standing in each domain becomes λ·(z within class) + (1 − λ)·(z within the
   cohort), the latter standing for absolute standards such as grades and criteria. It applies to own,
   far and near alike.
2. **Comparison weights.** K = a·RHO and KN = c·RHO, with a and c fixed by algebra from K14's centre
   ratios before any run. Solving c/(1 + a − c) = +.05 and (a/2)/(1 + a − c) = .12 gives a = .296 and
   c = .062.
3. **Residual.** The attractor becomes own_d + σ (√φ g_i + √(1 − φ) u_{i,d}).
   - g and u are standard normals on their own stream (seed + 7720), stable over the run.
   - g is a general self-view; u is domain-specific.
4. **Scale.** The attractor is multiplied by s_b, set so the SD of beta at the end of year 1 equals the
   null's, so the spread of beta that value, expectancy and attributions read is preserved. s_b follows
   from one correction step after each run, since the steady state is linear in s_b.

**Calibration (seed 0; fitted, not tested).**
- **By algebra, before any run:** a and c, as above.
- **By grid** (all combinations of λ ∈ {.3, .45, .6}, σ ∈ {.5, 1, 1.5}, φ ∈ {.2, .4, .6} and RHO ∈ {.05,
  .10}; at most 54 runs, each with its s_b step), minimising a loss over five fit targets, each a squared
  error over its tolerance:

  | Target | Value | Tolerance |
  |---|---|---|
  | BF2 | −.35 | .10 |
  | Maths R² on maths and verbal achievement | .22 | .05 |
  | DV1, year 1 | .25 | .07 |
  | RE4 coefficient | .50 | .10 |
  | DC3 ratios (a check that a and c hold) | +.05 / −.12 | .07 each |

- **Failure rule:** if the best loss leaves any fit target outside its K14 band, the version is
  reported as failing to calibrate. It is not tested.

**Tests (seeds 1–4, observed at reliability .85; each must pass on ≥ 3 of 4).** Implied statistics are
excluded:
- BF1 and DC1/DC2 follow from BF2 and DC3 given the matching path, and RE4's r follows from its
  coefficient. These are reported, not counted.

The counted tests:

| # | Statistic | Band | Why the fit does not set it |
|---|---|---|---|
| RE2 | Self-concept → later achievement, same domain (test₂ ~ test₁ + SC₁) | .03 to .13 | Set by the value → effort and learning-rate route, which v7w leaves unchanged |
| RE3 | Cross-domain self-concept → achievement (test_V2 ~ test_V1 + test_M1 + SC_V1 + SC_M1, coefficient of SC_M1; and the mirror) | −.10 to +.02 | Same route; the current `rate()` predicts positive |
| DV2 | Change in r(SC_maths, SC_verbal) from year 1 to year 2 | −.10 to .00 | Age dynamics; only year 1 is fitted |
| DC4 | Near − far self-concept r | .15 to .55 | Depends on how near-domain achievements correlate (mutualism, the curriculum), not fitted |
| DC5 | Coefficient of class-mean verbal test on SC_maths, controlling own maths and verbal and class-mean maths | > 0 | A cross-level contrast; the fit uses only within-domain BF2 |

**No-harm and adoption.**
- The full `patterns.py` runs on seeds 0–4 with the switch on, paired with the base runs already done.
- A carried pattern (19 IDs; `out/consolidate/REPORT.md`) is harmed if it passes on ≤ 2 of 5.
- **Side-effect panel**, reported against the base: mean and SD of value; P1–P13; the attribution
  patterns AT3, AT4 and PS4.
- **Adoption:** calibration succeeds, ≥ 3 of the 5 counted tests pass, and nothing is harmed.

**Known caveats.**
- K14's bands come from older samples (ages 11–16) for DC and RE. At age 10 the lower ends apply.
- Two-wave cross-lagged paths are biased; RI-CLPM is not possible with two waves. RE5, the check that
  cross-lagged paths recover a known path, is deferred.
- **Expected result:** RE2 is likely to fail, since the null gives .18. That would locate the excess
  in the motivation → learning route, which is the point of a test.
