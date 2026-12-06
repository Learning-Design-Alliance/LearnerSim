# P8_pre_gain: the null check requires (4 Nov 2026)

staged P8_pre_gain (raw-gain CI [[sealed], [sealed]], Simonsmeier et al. via K21 [sealed]) as an acceptance test **after a
null check**: a world with pre-test noise and no learning relation must fail it. The cross-model adversary's point
(`reviews/2026-11-04-adversary-estimand-audit-reconciled.md` §3): `Cov(pre, post - pre) = Cov(pre, post) - Var(pre)`, so
pre-test error alone makes the statistic negative.

**Rule, written before any number below was computed.** Null world N0: pre = T + e1, post = T + G + e2, gain G
independent of T, e1 and e2. Pre variance 1, pre reliability rho, k = SD(post)/SD(pre). Closed form:
r_null = -(1 - rho) / sqrt(1 + k^2 - 2 rho). Central case: rho .855 (the model pre-test's KR-20 and split-half,
`traces/value_pre_harness.md` §2) and k = 1. The check passes (the null FAILS the band) only if r_null is outside
[-.370, -.149] in the central case. Reported, not deciding: rho .80-.95 and k up to 1.37 (the base's own SD ratio, solved
from its P8_pre_post and P8_pre_gain on spent seeds 0-4 of base-s2). No simulator run, no corpus, nothing under
a private research file of the programme. Script: `traces/p8_pre_gain_null.py`.

| rho | k = 1.00 | k = 1.25 | k = 1.37 |
|---|---|---|---|
| .80 | **-.316** in | -.204 in | -.177 in |
| .855 | **-.269 in (central)** | -.157 in | -.134 out |
| .90 | -.224 in | -.115 out | -.096 out |
| .95 | -.158 in | -.061 out | -.051 out |

**Verdict: the null passes the band in the central case (-.269), so the check fails.** A world with no relation
between prior knowledge and learning reads inside the source's interval at the harness's own reliability; the band
cannot tell the source's learning relation from test noise. Under P8_pre_gain is therefore a
**source-description band** (it may fit a constant as a tuned row, never an acceptance test), staged in
`targets.STAGED_ESTIMAND_1` (amended). It would become an acceptance test only on a harness that disattenuates the gain
for pre-test error (or reads gain on a second, independent pre-test), with the null re-run there.

For the record, not used above: the base reads P8_pre_gain [sealed] to [sealed] on base-s2 seeds 0-4 (a strong positive
learning relation), far from either band; that miss is a separate question.
