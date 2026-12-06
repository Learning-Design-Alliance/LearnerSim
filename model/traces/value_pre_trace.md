# V8E_r_value_pre: which part of value carries prior achievement (2026-11-04; spent seeds 0-4; exploration, not counted)

Scripts: `traces/value_pre_trace.py` (patterns.main unchanged; in-memory hooks on world.build, world.school_day and
patterns.v8e_stats; per-learner arrays to the working copy) and `traces/value_pre_screen.py` (screen read, gated harm rule
against the pooled reference). Screen commands: `a working note not in this repository vpre`.

## What the statistic reads
`patterns.v8e_stats`: corr(readout(maths value at the start of year 2, rel .80), maths pre-test at the start of year 2).
Band (.12, .30), centre .21. The trace reproduces the stored values exactly (gb-6.25 seeds 0-4: .322 .308 .265 .334 .318).

## How value is formed under V8F
`world.v8f_value` recomputes value every week from z-scored parts; there is no relaxation and no memory in value itself:
value / SIG0 = sqrt(HS) z(T) + c_S z(r) + c_P z(P - P_class) + **c_A z(f_bach)** + rest z(S),
T = w_T z(beta_bar) + w_C z(C) + sqrt(1 - w_T^2 - w_C^2) e. `f_bach` is self-concept's accuracy-only shadow: each week it
relaxes (RHO_SELF) toward the learner's standardised accuracy, with the same far/near comparison terms as beta. So
corr(value, pre) splits exactly into one term per part (reconstruction error .08 on a value SD of 1.06; shares sum to the
total within .005).

## Decomposition (unattenuated corr .338 on gb-6.25; readout x ~.91 gives .309). Reference c2 in brackets.

| path | share of corr(value, pre) | r(part, pre) |
|---|---|---|
| c_A z(f_bach), accuracy feedback accumulated since day 0 | **+.229** (+.227) | .815 |
| c_A z(f_bach), what is left of its day-0 draw | +.001 (+.001) | r(bach_d0, bach_y2) -.05 |
| trait via beta_bar (beta - f_bach, which keeps the AB_BETA ability-attribution hits after failures) | +.044 (+.046) | |
| trait via fixed interest e (no achievement input: value -> effort -> learning, the reverse path) | +.026 (+.025) | |
| trait via class support C | +.001 | |
| support deviation P - P_class (tsup follows engagement, TS_AE) | +.034 (+.036) | .12 |
| self-concept residual r | +.010 | .05 |
| state S | -.006 | -.01 |

Day-0 value correlates .08 with the year-2 pre-test and .00 with the day-0 test: the initial draw carries nothing; what it
carries forward is value's effect on year-1 learning. **The carrying path is the direct term c_A z(f_bach): about 68% of the
correlation, all of it accumulated accuracy feedback.** The rest is small: attribution hits through beta_bar (~13%),
value's reverse effect on learning through e (~8%), engagement-driven support (~10%).

## Screen (gb-6.25 arm + one knob; seeds 0-4; gated harm rule against the reference c2 and against gb-6.25)

| arm | r_value_pre | ach_to_value ([sealed]-[sealed]) | G2_partial | G2_share | G2 pass | calibration out | harmed |
|---|---|---|---|---|---|---|---|
| reference c2 | .304 | .104 | -.104 | .053 | 5/5 | r_value_pre | — |
| c2 gb-6.25 | .309 | .098 | -.125 | .037 | 5/5 | r_value_pre | none |
| + c_A .27 | **.287** | .097 | -.113 | .037 | 4/5 | none | none |
| + c_A .25 | .275 | .089 | -.116 | .037 | 5/5 | ach_to_value | none |
| + w_T .50 (off-path control) | .300 | .096 | -.121 | .037 | 5/5 | r_value_beta (.548), r_value_pre | none |

Per-seed SD of r_value_pre is about .03, so the standard error of a 5-seed mean is about .013.

## Reading
- c_A moves V8E_r_value_pre and V8E_ach_to_value together, because both come from the same f_bach term. Neither the
  band centre (.21) nor a point well inside it can be reached by c_A without taking ach_to_value below .09. This is the
  "form" signal in §13: two statistics moving in a fixed ratio.
- w_T barely moves the statistic (-.009) and breaks r_value_beta. It is not a lever.
- Recommendation: **c_A .27** is the only single knob tried that puts every calibration row in band with no harm. It is
  an edge fit on both sides: r is about 1 SE under its ceiling and ach_to_value about 1 SE over its floor (§20 rule 2
  `edge-fit`). G2 drops to 4/5 and G2_partial moves [sealed] -> [sealed]. To adopt it, write a re-fit rule first (§19b) and
  aim at the joint distance from both centres.
- The durable fix is one of form, not of setting: for example, value reading a slower or lagged accuracy summary so
  that the cross-lagged effect (ach_to_value) can stay while the concurrent overlap falls.

## Rivals (§21)
1. **Not a real miss / harness.** .309 is 0.7 SE above .30. The readout reliability (.80) and the pre-test's own
   reliability set the attenuation. A harness audit against the source's value instrument could move the statistic
   by .02-.03 with no model change. Discriminating check: recompute with the source's alpha and test reliability.
2. **Reverse causation (value -> effort -> achievement) instead of achievement -> value.** In the model this is the
   e and day-0 paths (~.03-.05 of .34), so it is minor. In the data, a cross-lagged panel separates the two. The
   model's own ablation would be V8F_AV = 0 (effort reads no value), which should remove the e share.
3. **Attribution route instead of accuracy-share route.** Ability attributions after failure (AB_BETA, through
   beta_bar) carry ~.045. An AB_BETA = 0 arm would size it. It cannot replace c_A, because it is too small.
