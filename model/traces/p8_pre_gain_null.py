# P8_pre_gain null check ("a pre-test-noise-only world (no learning relation) must fail it first").
# Closed form, no simulator run and no corpus. Rule written before the numbers were computed (traces/p8_pre_gain_null.md).
# Null world N0: pre = T + e1, post = T + G + e2, with the gain G independent of T, e1, e2 (no learning relation), pre
# variance 1 and pre reliability rho; k = SD(post) / SD(pre). Then cov(pre, post - pre) = -(1 - rho) and
# r_null = -(1 - rho) / sqrt(1 + k^2 - 2 rho). Central case rho .855 (the model pre-test's KR-20, traces/value_pre_harness.md
# §2), k = 1; grid rho .80-.95, k 1.00-1.37 (1.37: the base's own post/pre SD ratio implied by its P8 rows).
# Run: python3 traces/p8_pre_gain_null.py
import math
LO, HI = -0.370, -0.149  # STAGED_ESTIMAND_1, the printed raw-gain CI
print("rho   k     r_null  inside [-.370, -.149]")
for k in (1.0, 1.25, 1.37):
    for rho in (0.80, 0.855, 0.90, 0.95):
        r = -(1 - rho) / math.sqrt(1 + k * k - 2 * rho)
        print(f"{rho:.3f} {k:.2f}  {r:+.3f}  {'PASSES (null passes)' if LO <= r <= HI else 'fails'}")
