# Cross-model adversarial review: calibration-uncertainty-design-deepseek-recheck

Reviewer: deepseek/deepseek-v4-pro-0813 (asked for deepseek/deepseek-v4-pro-0813), ; excerpts: CALIBRATION-UNCERTAINTY-DESIGN.md, target_uncertainty.py:200-262, score.py:283-331, history.py:331-333, reviews/2026-11-11-adversary-calibration-uncertainty-design-deepseek.md.
Advisory: objections to weigh, not a verdict; each is checked against the code and sources before anything changes.
Bears on: calibration-history-matching; UNCERTAINTY-DESIGN 7
(adversary.py's prompt; called with max_tokens 16000 through shared.llm)

VERDICT: BLOCKING ITEMS REMAIN: (1) coherent correlated misfit is only flagged, not gated; (2) no separability/emulator-error check at the proposed study size.

Re-check of the prior DeepSeek blockers  
- B1 variance double-counting: RESOLVED. `V_em = max(0, MSE_heldout - mean over held-out points of V_seed,n)` and the history denominator now separate seed noise from emulator error; `interval_contains` blocks adding `tau^2` where the CI already holds heterogeneity.  
- B2 max-rule correlation: PARTIALLY RESOLVED. The cut is no longer computed as `1 - .9973^m`; it is measured on synthetic draws with a correlated-noise sensitivity. But the decision still uses max rule; group coherent misfit is “reported, not gated.”  
- B3 direction rows as hard gates: RESOLVED. Section 4 gives a soft direction formula with `V_dir,k`; calibration no longer uses `target_uncertainty.implausibility`’s 0/inf.  
- B4 floor wrong point differs in many inputs: RESOLVED. Section 8 step 4 moves one constant at a time and runs directly, with a dummy-coordinate negative control.

New/remaining material:

1. Structural assumptions not stated
- `V_total,k = V_k + V_disc,k + V_em,k + V_seed,k/n` is additive with no covariance. That rules out correlated target errors within a source/instrument. Concrete: 12 effort rows sharing one instrument all biased +0.15 SD by wording; the denominator treats them as independent, so max `I` can pass.
- `V_disc,k` is fixed per metric family, not state-dependent. This rules out simulator discrepancy concentrated near boundaries or in particular subpopulations.
- The construct multiplier “multiplied by 4” is arbitrary; it converts hazy rows into weak constraints without source-specific evidence.

2. Mathematical restrictions
- `I_k = |z_k - f_k(theta)| / sqrt(...)` loses sign/direction. A setting consistently high on all rows is treated like one consistently low.
- Raw-scale shares near zero have the lower half unconstraining: boundedness is ignored. `G2_share` centre .035 sd .054 cannot rank values near or below zero meaningfully.
- `V_em = max(0, MSE_heldout - mean V_seed/n)` can clip to zero by construction. At a point with low seed variance, the denominator may understate emulator error if pointwise emulator error is larger than the held-out average.

3. Statistics that can pass for the wrong reason
- The coherent-misfit flag cannot change the verdict. A setting with 15 effort rows at +1.5 SD each passes `max I <= 3`; group chi-square flags it, but adoption still proceeds. That is a case the statistic cannot fail on correlation.
- The cut-setting procedure adjusts the cut only when the independent-noise rate exceeds .10; the correlated `.5` draw is sensitivity only. The actual false-exclusion rate under correlated errors can remain > .05 while the procedure reports acceptable.
- Redraw retention draws evidence centres independently; with large `V_k`, retention is near 100%, so it cannot fail to label a setting sensitive.

4. Most important change
Add a group-level decision, not just a flag: for rows sharing a source/instrument, gate on the mean signed standardized residual. Rule out if  
\[
|\bar r_g| > 3 \sqrt{(1+(m_g-1)\rho)/m_g}
\]
with `rho` either estimated from source-sharing rows or fixed as a sensitivity. Evidence: synthetic-truth simulation with correlated .5 noise should show the current max rule has false-exclusion > .05 while the group rule controls it.

5. Separability
No separability check exists. The floor tests one composite model only. It does not compare raw vs logit shares, fixed `V_disc` vs input-dependent discrepancy, or `V_em=0` vs seed-corrected emulator error at N 500. Likely pair that predicts the same: raw and logit share scoring for `G2_share` at the proposed sample size; both will pass all plausible settings because other rows dominate, so the data cannot distinguish them.
