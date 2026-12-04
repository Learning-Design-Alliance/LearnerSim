# D0053 V8_lag_Q as an angle: atan2(r1, r0), with r1 and r0 kept

Recorded 4 Dec 2026. Proposed and tested by an agent for the maintainer, from the search's investigation of the
statistics no emulator could fit; adopted on the evidence under the maintainer's rule of 1 Dec 2026. Report-only keys
beside V8_lag_Q, which is unchanged.

**Why.** V8_lag_Q = r1 / r0, with r1 = r(maths value at the end of year 2, pre-test) and r0 = r(maths value at the start
of year 2, pre-test). Where value carries little competence information r0 nears 0, and the ratio runs to either
infinity: over the search's designs it was the most heavy-tailed statistic (excess kurtosis about 591), and replicate
runs at one point disagreed by more than the spread between points, so no emulator fitted it. D0041 met the same pole in
DC3_far_ratio and BF2_ratio and answered it with angles.

**What changes.** `patterns.v8_lag_ratios` also returns (`v8_lag_angle`):
- `V8_lag_Q_angle` = atan2(r1, r0), wrapped to [V8_LAG_CUT, V8_LAG_CUT + 2 pi) with V8_LAG_CUT = -3 pi / 4, the ray
  r1 = r0 < 0, opposite the predicted Q near 1 (angle near pi / 4). It is continuous through r0 = 0, and tan of it is
  r1 / r0 wherever r0 > 0, so a ratio band (q1, q2) on a positive r0 is the band (atan q1, atan q2) here;
- `V8_lag_r1`, `V8_lag_r0`: the two correlations.

NaN where either correlation is NaN (empty input). Nothing is drawn.

**Rival, not adopted: a log ratio.** log(r1 / r0) is undefined where the two differ in sign; the angle is defined
everywhere except the cut.

**What does not change.** V8_lag_Q and V8_lag_Q_end keep their definitions. No band, target, fast target or plant is
edited, and no key is scored: the band on the angle is restated from the source by a reader who has seen no simulated
value of these keys, with its own band review. The fast tier's reference gains the three keys and changes none.

**Test.** `checks/test_v8_lag_angle.py`, 16 of 16 on constructed data: tan of the angle is the ratio on r0 > 0 (six
values), Q = 1 is pi / 4, a ratio band maps to an angle band, continuity through r0 = 0 where the ratio has its pole, the
range, NaN handling; a constructed design with r0 spread around 0 gives the ratio an excess kurtosis in the tens of
thousands and the angle under 10, with no NaN; and `v8_lag_ratios` on constructed arrays returns the correlations
V8_lag_Q divides. Every existing key bit-identical on a second spent seed (seed 3, N 500).
