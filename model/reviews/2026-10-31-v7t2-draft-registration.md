## v7t2: self-concept with a general self-view, and broad aptitudes (draft, before any run)

**Background.** v7t's draft was withdrawn after review (`reviews/2026-10-31-v7t-draft.md`).
- In the model, a self-concept in a domain is set only by comparison with classmates. Its fixed point
  is about 2.5 × own standing − 1.5 × the mean of the two far domains, plus a small near-domain term
  (RHO_SELF .10, KAPPA_SELF .15, KAPPA_NEAR .05; `world.py`, the weekly update).
- In Möller et al. 2009's meta-analytic paths, achievement explains only part of a self-concept:
  maths self-concept .61 from maths achievement and −.21 from verbal; verbal .49 and −.27. At an
  achievement r of .67, those paths imply R² ≈ .25 for maths self-concept, and a self-concept
  correlation of about −.03 from achievement alone. The observed .10 needs a residual covariance across
  domains of about .13.
- Base model values: achievement r .83 (band .55–.80), self-concept r −.11 (band −.05 to .25).

**Changes.**
1. **Broad aptitudes.** Two factors per learner, quantitative (maths, science, chess) and verbal
   (verbal, history), are drawn on their own random stream (seed + 7700); typing gets neither.
   - Each ceiling's learner-level part G = 0.25 b + 0.15 h becomes √(1 − s) · G + √(s · var G) · f,
     where f is the learner's factor for that domain's group (standard normal). This keeps the mean and
     variance of every ceiling.
   - s ∈ [0, 0.9] is calibrated (below).
2. **General self-view.** Each learner gets a stable general self-view g_i and a stable domain-specific
   residual u_{i,d}, all independent standard normals on their own stream (seed + 7701).
   - The weekly self-concept update's attractor becomes own standing + W · (g_i + u_{i,d}) / √2, in
     place of own standing. The cross-domain and near-domain comparison terms are unchanged.
   - g and u get equal weight. That is an assumption, not a fit: no source here splits the residual
     between them. It is what P2-SC tests.
   - W is calibrated (below).

**Calibration (seed 0; fitted, not tested).** Done in this order, each by bisection to within ±.02
(at most 8 evaluations each):
1. s: maths–verbal achievement r at the end of the run → .67.
2. W: R² of maths self-concept regressed on maths and verbal achievement → .25.

If a target cannot be reached within the range, the bound is used and the miss is reported. Möller's
.67 pools grades and tests across ages. The model observes a 40-item test at about age 10.5, so the
calibrated level carries that caveat.

**Tests (seeds 0–4, the calibrated s and W, all draws paired with the base by stream).**
- **P2-SC:** r(maths self-concept, verbal self-concept) in −.05 to .25, on at least 4 of 5 seeds.
- **IE-X:** standardised cross-domain paths (self-concept on both achievements, by OLS):
  - maths self-concept on verbal achievement in −.35 to −.07;
  - verbal self-concept on maths achievement in −.41 to −.13;
  - each on at least 4 of 5 seeds (Möller: −.21 and −.27, ±.14).
- **No-harm:** a carried pattern (one passing on all 5 base seeds; the list in
  `out/consolidate/REPORT.md`, 19 IDs counted once) is *harmed* if it passes on 2 or fewer of the 5
  v7t2 seeds. A pattern that passes 90% of the time falls that low with chance below .01. Harmed
  patterns are listed.
- **Decision.** v7t2 becomes the base only if P2-SC passes and none is harmed. Otherwise it is
  reported and not adopted.
- **Reported, not counted:**
  - total passes over the 58 patterns of the spacing comparison (base 116);
  - same-domain paths (Möller .61 and .49);
  - the calibrated s and W.
