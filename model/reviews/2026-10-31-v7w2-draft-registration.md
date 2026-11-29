# v7w2: self-concept from a mixed frame, a far contrast and a hierarchical residual (draft, before any run)

## Problem
The current self-concept rule fails every K14 row on seed 0
(`out/explore-selfconcept-seed0.json`; table under "Further exploration" in [PREREGISTRATION.md](../PREREGISTRATION.md)). Year 2,
observed:
- **Too local:** BF2 −.91 (band −.70 to −.25).
- **Comparisons too strong:** near path +.48, far path −.40.
- **No broad structure:** near − far self-concept r .89. In year 1 that row is close to 0 once
  comparisons are weakened.
- **Too stable:** RE4 .77.
- **Achievement barely updates self-concept:** RE1 .03.

P2 is a calibration target, not a test (v7t2 review).

## Cause
`world.py`, the weekly update:
- **Standing is purely class-relative,** which gives BF2 ≈ −1.
- **The far contrast is 1.5 × RHO and the near assimilation .5 × RHO.**
- **There is no residual,** so self-concept is set entirely by recent standing, and nothing ties
  near-pair self-concepts beyond their achievements.

## Sources
- K14 rows DC1–DC4, DV1–DV3, BF1–BF2, RE1–RE4, with their bands.
- **Design differences.**
  - DC/RE bands come from students aged 11–16 (Marsh et al. 2015, 2024); simulated learners are 9.5–10.5.
  - Self-concept here is beta plus noise at reliability .85 (observed). RE rows are computed on latent
    beta except where marked.
- **Unverified in K14:** RE3's band (Möller et al. 2011, abstract only).

## Change (switch `SC_V7W`, off by default; draws on stream seed + 7720)
1. **Standing.** .5 × (z within class) + .5 × (z within cohort).
2. **Comparison weights.** Far contrast SC_A × RHO with SC_A = 0.8; near weight 0 (SC_C = 0).
3. **Residual.** The attractor is own + σ·(√φ g + √ψ b_group + √(1 − φ − ψ) u_domain), with σ = 2,
   φ = .35 and ψ = .30.
   - g is general; b_group is shared by maths/science and by verbal/history; u is domain-specific.
   - Each drifts as AR(1) with a 24-week time constant (`SC_RESID_TAU`).

## Null
Switch off. Seed 0 is in the Problem section. Seeds 1–4 are run before review and disclosed with it,
for the held-out rows only.

## Calibration (fitted on seed 0 by exploration; not tested)
- **Exploration.** Three rounds, 24 settings (`out/explore-selfconcept-sc-{g,h,k}*-seed0.json`), chosen
  by year-1 rows only. The chosen setting k04 puts all eight year-1 DC/DV/BF rows in band: DC1 +.07,
  DC2 −.13, DC3 +.11/−.19, DC4 .28, DV1 .26, BF1 −.28, BF2 −.52. It also gives R² .28, RE1 .12, RE4
  coefficient .39 and RE4 r .59.
- **Spent as fit targets on seed 0:** every year-1 row above, plus RE1 and RE4. Seven quantities are
  fitted (λ, a, c, σ, φ, ψ, τ) against about 12 statistics.
- **Year 2 was computed but never read during selection.** Nor were DV2, DV3, RE2 or RE3 for the chosen
  structure; DV2 was printed for round 1's settings only.

## Tests (seeds 1–4, switch on)
| # | Statistic | Band | Pass rule | Why the fit does not set it |
|---|---|---|---|---|
| R-Y1 | Year-1 rows (8): replication | K14 bands | ≥ 7 of 8 in band on ≥ 3 of 4 seeds | It does: a stability check, reported separately |
| Y2 | Year-2 rows DC1, DC2, DC4, BF1, BF2, DV1 (observed) | K14 bands | ≥ 4 of 6 in band on ≥ 3 of 4 seeds | Development over a year; not inspected |
| DV2 | r(SC_maths, SC_verbal), year 2 − year 1 | −.10 to .00 | ≥ 3 of 4 seeds | Age dynamics; not used in selection |
| DV3 | \|far/matching\| (DC3) year 2 − year 1 | > 0 | ≥ 3 of 4 seeds | Direction of development; not inspected |
| RE2 | Self-concept → later achievement, observed: test₂ ~ test₁ + SC₁ | .03 to .13 | ≥ 3 of 4 seeds | The value → effort and learning-rate route, unchanged. **Expected to fail** (null and every explored setting .17–.25): a test of that route, not of v7w2 |
| RE3 | Cross-domain self-concept → achievement, observed | −.10 to +.02 | reported (band unverified) | Same route |

## Adoption and no-harm
- **No-harm.** Full `patterns.py` on seeds 1–4 with the switch on, paired with the base seeds 1–4
  already run. A carried pattern (19 IDs) is harmed if it passes on ≤ 1 of 4 seeds; chance for a pattern
  passing 90% of the time is .004.
- **Side-effect panel**, against the base:
  - mean and SD of value and beta;
  - P1–P13 statistics;
  - AT3, AT4 and PS4;
  - the maths–verbal achievement r (P2a).
- **Adoption:** R-Y1, Y2 and DV2 pass, and nothing is harmed. RE2 does not count toward adoption; its
  result goes to the value → learning route.

## Reported, not counted
- R²; RE1 and RE4 on seeds 1–4; RE3; latent versions of every row.

## Known caveats and expected result
- The Y2 rows correlate with year-1 rows through the same mechanism, so Y2 is partly a replication.
  DV2 and DV3 carry most of the development test.
- RE2 is expected to fail.
- The ages differ from the sources'.
