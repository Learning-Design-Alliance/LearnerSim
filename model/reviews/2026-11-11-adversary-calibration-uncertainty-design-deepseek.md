# Cross-model adversarial review: calibration-uncertainty-design-deepseek

Reviewer: deepseek/deepseek-v4-pro-0813 (asked for deepseek/deepseek-v4-pro-0813), ; excerpts: CALIBRATION-UNCERTAINTY-DESIGN.md, target_uncertainty.py:200-262, score.py:283-331, history.py:331-333.
Advisory: objections to weigh, not a verdict; each is checked against the code and sources before anything changes.
Bears on: calibration-history-matching; UNCERTAINTY-DESIGN 7
(adversary.py's prompt; called with max_tokens 16000 through shared.llm)

**BLOCKING**

1. **Variance double-counting makes calibration too easy to pass.** Section 3 adds `V_em,k(theta) + V_seed,k(theta)/n_seeds`, and `history.py:331` already has `sqrt(mse + sd[k]**2 / N_SEEDS_MIN[0])`. If `mse` is held-out MSE against simulator seed means, it already includes seed noise at the held-out points; adding `V_seed/n` again inflates the denominator. Same problem for meta-analytic `tau^2`: a random-effects CI already contains heterogeneity, so adding `V_hetero` double counts. Result: `I_k` too small, bad settings accepted. This is unfalsifiable as written.

2. **The max-rule assumes independent, exchangeable target errors.** Section 4 explicitly uses `max_k I_k <= 3` with no joint model. The 31 tuned rows share sources, constructs, and age-transport terms, so errors are correlated. Concrete case: all effort-related rows share a +1 SD common bias. Every `I_k` can sit near 1.5, so max passes, while the joint pattern is extremely unlikely under the independence assumption. The cut cost calculation (`1 - .9973^m`) is therefore wrong.

3. **Direction rows remain hard gates disguised as uncertainty.** `target_uncertainty.py:260` returns `0.0 if ok else math.inf` for direction rows, and the off-age/no-transport path sets `edge=0.0`. A setting with value `-0.001` gets infinite implausibility regardless of seed noise or evidence uncertainty. Section 4 even removes the evidence term from the denominator. If the sign is not hard knowledge, this violates. It is a hard pass/fail gate under a new name.

4. **The detection floor can pass for the wrong reason.** Section 8.4 chooses `theta_wrong` as the point farthest from `theta_star` on the planted coordinate. But that point differs in many inputs and may be ruled out by any other target. Section 8.3’s marginal `<50%` criterion can also be produced by rows unrelated to the planted constant. There is no counterfactual where only the planted coordinate moves by a quarter-box. Thus the floor does not identify the constant.

**NON-BLOCKING / ANSWERS**

- Section 5, as designed, keeps held-out targets out: `base_stats` must refuse non-tuned keys. The only path is failing to implement that ref usual.
- The design contains no separability check. The floor tests one composite model, not rivals: `V_disc=0, .5, 1.0`, raw vs logit shares, or single- vs double-counted seed variance. At the proposed size these will often give the same binary verdict.
- **Open Q1:** No. `V_disc = (0.5 sd_k)^2` ties model discrepancy to target uncertainty, which means a hazy row is penalized less for the wrong reason. Use statistic scale/historical misfit.
- **Open Q2:** Fix defaults before the floor, but do not add `tau^2` where the CI already includes it.
- **Open Q3:** Yes, bounded shares should be logit or beta; raw intervals crossing zero constrain nothing on one side.
- **Open Q4:** Max 3 with 25 rows is strict, but the floor can adjust the cut. The larger issue is the double-counted denominator.

**Single most important change:** Separate `V_em` from `V_seed/n` by fitting a GP to repeated seed runs with an explicit nugget, and report both terms. Evidence: a held-out set with ≥5 seeds per point, testing whether the emulator’s expected held-out MSE already equals the seed-mean noise term.
