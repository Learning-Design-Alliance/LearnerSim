# G2_partial mechanism trace (2026-11-04; spent seeds 0-2; exploration, not counted)

Script: `traces/g2_mechanism.py` (patterns.main unchanged, full size N 1500; in-memory hooks on world.build,
world.school_day, patterns.v5b_patterns; patterns JSON and per-learner arrays to the working copy, out/ not written).
Arms: base (harness only), +V8E5 (V8E2, V8E4, VALUE_UNITS, V8E5), c2 candidate (the stated OVERRIDE). Value = mean over
year-2 school days of the cohort z of maths value (what value_units feeds GAME_VALUE). Means over seeds 0-2.

Hypothesis, as written before the trace: G2_partial is attenuated toward 0 when the value that drives gaming shares
variance with prior achievement, and V8E2 and V8F move G2_partial through that channel.

| stat | base | +V8E5 | c2 |
|---|---|---|---|
| G2_partial (patterns.py; re-computed identical) | [sealed] | [sealed] | [sealed] |
| r(gaming, value) | -0.345 | -0.221 | -0.262 |
| r(gaming, pre) | -0.302 | -0.220 | -0.220 |
| r(value, pre) | +0.807 | +0.379 | +0.363 |
| r(gaming, post) | -0.327 | -0.247 | -0.241 |
| r(pre, post) | +0.907 | +0.801 | +0.836 |
| r(gaming, self-concept end) | -0.357 | -0.154 | -0.201 |
| r(resid value, resid post), both on pre | +0.441 | +0.215 | +0.234 |
| G2_partial, value partialled (both sides) | [sealed] | [sealed] | [sealed] |
| G2_partial part via resid value | [sealed] | [sealed] | [sealed] |
| G2_partial part not via value | [sealed] | [sealed] | [sealed] |

Per-seed G2_partial: base -.171/-.137/[sealed], +V8E5 -.164/-.106/[sealed], c2 -.112/-.119/[sealed] (ladder means on seeds 0-4:
-.132, -.120, -.104).

Change in r(gaming, pre) through the exact formula, other inputs held at base: base->+V8E5 -0.178 alone, r(gaming, post)
alone +0.199, net +0.011; base->c2 [sealed], [sealed], net [sealed]. The fall in r(gaming, pre) would make G2_partial more
negative; it accounts for none of the observed rise, which comes from r(gaming, post) falling with it.

c2, value components (year-2 means): gaming vs achievement share z(f_bach) -0.402 (r with pre .801, resid-post .552);
trait -0.131 (.111, .096); support -0.116 (.132, .084); state -0.044; self-concept residual -0.011 (resid-post <= .10).

## Verdict
The hypothesis does not hold. Value's shared variance with pre is not absorbed to G2_partial's cost: the arm with the
most shared variance (base, r(value, pre) [sealed]) has the most negative G2_partial, and partialling value moves every arm
toward 0 (base -.131 -> -.059), so it does not restore base's value. Value acts as a common cause of gaming and of the
post residual: about [sealed] of base G2_partial ([sealed]) runs through the part of value pre does not explain. V8E2 halves
that part's post association (.44 -> .22), cutting the via-value share to -.033, partly offset by a larger
non-value part (-.087; prior_z, frustration, the no-learning cost of gamed attempts). Under c2 the via-value part rides
on the achievement share c_A z(f_bach), a running accuracy summary.

Implied change, not fitted: no value component raises |G2_partial|. Gaming reading only the non-achievement components
would remove most of the remaining value channel. So the lever is outside value: the post-side cost of a gamed attempt
and the achievement readers prior_z and frustration. The next arm to run is one with gaming reading value minus c_A
z(f_bach), with the expectation stated before it runs.

Caveat: value is a year-2 mean, so it is partly downstream of year-2 learning (f_bach tracks accuracy). Some of the
resid-value/resid-post association may be learning feeding value. A start-of-year-2 value reading, not recorded here,
would separate the two.
