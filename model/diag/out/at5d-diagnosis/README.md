# AT5_d near miss on the release base: diagnosis only

Script: `model/diag/at5d_diagnosis.py` (docstring holds the design and the verdict rule, written before the run).
Result: `at5d_diagnosis.json` (per-seed values in it), raw runs `runs.json`. No setting, band, target or check changed.

**What AT5_d is.** The growth-mindset branch effect (`patterns.at5_mindset`): at day 200 half of each class is given +1 SD
of latent mindset on a branch of the world, run to the end of the year; AT5_d is the standardised maths post-test
difference, treated minus control. Band [-0.02, 0.15] in `model/targets.py`: a floor and a ceiling set by hand, not
the Sisk et al. 2018 MA2 interval [.02, .14], which is staged (STAGED_ESTIMAND_1/GRADES_1) and not applied because
the harness gives +1 SD where the source's intervention moved mindset 0.33 SD. Pattern AT5 is report-only here.

**Result (16 spent seeds, 0-16 except 12, N 500).**

| | mean | SD | SE | 95% interval | seeds below -0.02 |
|---|---|---|---|---|---|
| R5 off (the fast tier's run) | +0.0150 | 0.0884 | 0.0221 | [-0.028, +0.058] | 6 of 16 |
| R5 on (the release base) | +0.0489 | 0.1083 | 0.0271 | [-0.004, +0.102] | 3 of 16 |
| paired on minus off | +0.0339 | 0.0657 | 0.0164 | [+0.002, +0.066] | |

Seed 0 re-runs to the stored -0.0221 exactly. The miss is 0.02 seed SDs (0.0021 of 0.0884).

**Verdict: SEED NOISE.** The R5-off mean is +0.015, 1.6 SE above the edge, and the sign is positive (the effect
raises achievement). Seed 0 sits at the 6th-lowest of 16 values. One 500-learner seed cannot place AT5_d relative to
-0.02: its SD (0.088) is about the sampling error of a 250 against 250 standardised difference (2/sqrt(500) = 0.089),
so the fast world resolves nothing finer than about 0.09 on this target. On the release base (R5 on) the mean is
higher still (+0.049, interval just touching -0.004).

**Mechanism.** Mindset enters through `world.attribute`: higher mindset lowers ability attributions after failure and
raises effort attributions (`MS_W`), which lowers helplessness and the performance-avoidance drift and so raises
practice and learning. That path is weak. R5 (the value and motivation stack, V8E2/V8E4/VALUE_UNITS/V8E5/V8F) adds
value-mediated paths, adding +0.034 on average (paired, 2 SE), so the fast tier's R5-off reading sits lower than
the release base's. Individual R5 keys were not ablated.

**Row 408.** the parent decision records that SKIP_PAV [sealed] and Q_RUN [sealed] each alone take AT5_d to [sealed] and [sealed] (N 500, seed 0).
That is 1.9 to 2.4 SD below this base's mean (0.088 SD), so a combination read at 500 learners would show a miss
beyond 2 SD; the re-score needs full size and several seeds, as that record already says. Not tested here.

**Options (the decision is the maintainer's).**
1. Leave it: the near miss is noise and the tier passes it as designed.
[sealed] Read AT5_d at full size over several seeds as part of row 408's re-score (no change to the tier).
3. Remeasure the fast tier's SDs and widen nothing; do not edit the band or the check.
