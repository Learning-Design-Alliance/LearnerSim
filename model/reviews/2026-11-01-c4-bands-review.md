# Review: HARNESS_1101 and C4's recentred bands (2026-11-01)

Read: PREREGISTRATION draft section (l.2606–2619), the C4 row (l.83), the C4 statistic correction (l.557), the applied
blind-review section (l.2589); `eedi_m4_holdout.py` (docstring + amendment), `out/EEDI-M4-HOLDOUT.md`,
`out/eedi-m4-holdout-synthetic.json` (synthetic only); `reviews/2026-10-31-c4-la-ee1-target-review.md`; `patterns.py`
(v7d_end, c4_loo_thirds, loo_deciles); `world.py` l.1233–1243; PROCESS §10 correction rule. No raw data, no runs.

1. **Amendment and bracket: acceptable.** Made after the synthetic floor failed and before real data; the original
   verdict (UNCALIBRATED) is kept and both steps, including the second (.03 tolerance), are disclosed. The reading is
   sound by construction: E[in-sample min share] ≤ min share (S biased up); a holdout pick measured on independent
   learners has E = share of the picked option ≥ min share (S biased down). Two fixes to the wording: (a) the floor
   that held is primary − .03 ≤ S ≤ in-sample + .03, so the calibrated bracket is wider than the quoted [.254, .313];
   say so. (b) The full-sample in-sample value (M4 as published, .300 / .615) is also an upper bound and tighter than
   the odd half's .313 / .631 (almost the same questions). Using it gives midpoints .277 / .590 and, after rounding,
   the same proposed bands, so the result holds either way.
2. **Band rule: principled and model-free, but the midpoint is not the best-supported centre.** The shift
   (bracket midpoint − published) is mechanical and uses only Eedi aggregates. The midpoint, though, assumes S sits
   mid-bracket, and the synthetic check says otherwise: the planted S lay .00–.05 below the primary and .04–.14 below
   the odd-half in-sample value, on every seed and in both conditions. The honest treatment of a target known only to
   lie in an interval is the band that spans it: registered widths, shifted down by (primary − published) and up by
   (upper bound − published). That gives **bottom .15–.41, top .45–.77** (.15–.40 / .45–.75 with the published upper
   bound). Preferred. If the midpoint is kept, disclose the synthetic location evidence. Either way the choice decides
   nothing at seed 0 (.248 / .540). Fix the claim "fixed before comparison with the model": the rule and the seed-0
   model values are in the same commit. Say instead that it is fixed before any v8e2 run. Add the
   correction-rule lines: prompted by C4's loss in v8e (via the blind review), applies from now on, v8e and earlier
   verdicts stand. Gap ≥ .15 unchanged: agreed (holdout gap .310, published .315).
3. **Statistic: not the primary, and correctly so.** The model's C4S is computed from the misconception share,
   S = (3m − 1)/2. Nothing is picked, neither in-sample nor holdout. It estimates the population S, so the bracket,
   not the primary, is the right target (and that argues for item 2's span). The thirds match M4 (deciles 1–3 / 4–7 /
   8–10 of leave-one-out accuracy, edges over learners with ≥ 20 answers, error-weighted), except that ability is per
   domain over year-2 answers, repeats included, where Eedi uses one maths accuracy over latest answers. That
   difference is registered ("domain level") and minor. **Defect found:** guesses never set `miserr` (world.py l.1234,
   `~guess`), so a wrong guess counts entirely against the two other distractors. A wrong guess spreads evenly over all
   three distractors, so the right value is S = (3a − 1)/2 + g/2 (a = misconception share, g = guess share of errors).
   A pure guesser scores S = −.5 in the model, not 0 as l.563 states. At base's bottom-third guess share (25.6%,
   l.2580) this understates C4S_bottom by ≈ .13 and inflates the gap. v8e's 10.5% gives ≈ .05, which bears on the
   "guess floor" diagnosis at l.2580.
4. **Leave doubt? Not yet.** Recentring removes the target-side cause. The guess conversion is a harness-side
   mismatch of the same size or larger, and it also touches C4S_gap. Fix it under HARNESS_1101: credit a wrong guess
   to the misconception option with probability 1/3, or add g/2 per third. Re-report seed 0, then move C4S_bottom/top
   out of doubt with the spanned bands, before the v8e2 base re-run so base and candidate share it.

**ACCEPT WITH CHANGES**: span the bracket (or disclose the synthetic location evidence for the midpoint); restate
the bracket's tolerance and the timing claim; add the correction-rule lines; fix the guess conversion before the
levels leave doubt.
