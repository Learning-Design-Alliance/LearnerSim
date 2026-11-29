# v7w3: self-concept from a mixed frame, a far contrast and a hierarchical residual: a calibration step (draft, before any run)

This replaces v7w2. Its review (`reviews/2026-10-31-v7w2-draft.md`) showed the outcome was settled in
advance: on seed 0 the year-2 rows were already 5 of 6 in band, year 1 predicts year 2 at r
.95–.998, and nothing in the model changes with age. **This version is therefore registered as a
calibration of the self-concept module, decided by replication and no-harm.** The held-out rows are
reported against predictions written down here, and decide nothing.

## Problem
The current rule fails every K14 row (seed 0, year 2, observed):
- near path +.48 and far path −.40;
- near − far self-concept r .89;
- BF2 −.91;
- RE4 .77 and RE1 .03.

## Change (switch `SC_V7W`, off by default; draws on stream seed + 7720)
1. **Standing for self-concept** is .5 × (z within class) + .5 × (z within cohort). It is kept in its own
   variable (`zs`). Goals, belonging and the rest of the weekly update keep the class-relative z (a leak
   in v7w2's code, now fixed).
2. **Comparison weights.** Far contrast SC_A × RHO with SC_A = 0.8; near SC_C × RHO with SC_C = −0.05.
3. **Residual.** The target is own + σ (√φ g + √ψ b_group + √(1 − φ − ψ) u), with σ 2, φ .35, ψ .30.
   - g is general; b_group is shared by maths/science and by verbal/history; u is domain-specific.
   - Each part drifts as AR(1) with a 24-week time constant.
4. **Scale.** The whole update (target and comparison terms) is multiplied by SC_SCALE = 0.56. Its fixed
   point scales exactly, so standardised statistics keep their values while the spread of beta stays
   at the base's. On seed 0 the SD of beta at the end of year 1 is 1.24 against the null's 1.25, and
   value's SD is .97 against 1.01 (v7w2 review B2).

## Calibration record (seed 0)
- **Exploration.** 28 settings in five rounds (`out/explore-selfconcept-sc-*-seed0.json`):
  - g01–g12: λ, near weight, drift and σ;
  - h01–h08: broad-group share ψ, σ and drift at a = 1;
  - k01–k04: a and φ;
  - k04fix and k04s: the leak fixed, then scaled;
  - m01–m03: near weight at the preserved scale.
- **Selection rule.** The most year-1 K14 rows in band (DC1, DC2, DC3 near and far, DC4, DV1, BF1, BF2),
  then RE1 and RE4 in band, then the smallest change from the previous setting.
- **Chosen: m01.** All 8 rows in band: DC1 +.06, DC2 −.11, DC3 +.10/−.17, DC4 .25, DV1 .28, BF1 −.27,
  BF2 −.53. Also RE1 .14, RE4 coefficient .39, RE4 r .56.
- **Ranges explored:**
  - λ .3–.6;
  - SC_A .296–1.0;
  - SC_C −.3 to .062;
  - φ .1–.4;
  - ψ 0–.5;
  - σ .5–2;
  - drift: stable, 8, 16, 24 or 32 weeks;
  - RHO .05–.10;
  - scale 1 or .56.
- **Spent on seed 0:** every row named above.

## Decision (seeds 1–4 for replication; seeds 0–4 for no-harm)
- **Replication.** For each of the 8 year-1 rows, the mean over seeds 1–4 must lie in its K14 band, for
  ≥ 6 of the 8 rows. Each row is counted once; DC3's two ratios count as two rows.
- **No-harm.** Full `patterns.py` with the switch on, seeds 0–4, paired with the base seeds 0–4.
  - Seed 0 is included because the exploration never computed `patterns.py` statistics.
  - A carried pattern is harmed if it passes on ≤ 2 of 5 seeds (PROCESS.md). The 19 carried IDs: AT3,
    AT4, B2r, EE1, EE3, IL3, KP-g, LA, LF, M3, N1, N2, P13, P3, P6, PS4, S1, TG, TK.
- **Side-effect panel, with tolerances, against the base's seed means:**
  - value SD within ±15%;
  - value mean within ±.15;
  - the P2 achievement r within ±.05;
  - P1–P13 statistics reported.
- **Adoption:** replication holds, nothing is harmed, and the panel is inside its tolerances.

## Reported against predictions written now (not counted)
| Row | Prediction | Reason |
|---|---|---|
| Year-2 DC1, DC2, DC4, BF1, BF2, DV1 (seeds 1–4) | 5 of 6 in band; DC2 near or just past −.15 | Seed 0's year 2 under similar settings |
| DV2 (maths–verbal self-concept r, year 2 − year 1) | about −.03 (in band, by achievement drift only) | No age mechanism in the model |
| DV3 | positive | The null is positive too: not informative |
| RE2 (self-concept → achievement, observed) | .15–.25: fails .03–.13 | The value → learning route is unchanged and too strong |
| RE3 (cross-domain) | > 0: fails −.10 to +.02 (band unverified) | `rate()` reads mean value across domains |

RE2 and RE3 failing would locate the next problem in the value → learning route (K14's RE5 is the
check: cut the route and the paths should fall). That is a separate registration.

## Known caveats
- **Ages.** Bands come mostly from ages 11–16; the simulated learners are 9.5–10.5.
- **Test intercorrelations** are .80–.87 here against the sources' .42–.57. That inflates
  collinearity in the cross-path regressions, which is part of why P2's achievement r (.83) is a
  separate problem.
- **The change of age with grade** is not modelled.
