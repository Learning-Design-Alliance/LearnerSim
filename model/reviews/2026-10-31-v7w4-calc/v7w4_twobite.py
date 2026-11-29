"""P(adopt on DC3 near) as a function of the true mean, for three procedures, per-seed SD s (argv)."""
import sys
from scipy.stats import norm
s = float(sys.argv[1]) if len(sys.argv) > 1 else 0.03
se4, hi = s / 2, 0.15
print(f"per-seed SD {s}; 4-seed SE {se4:.4f}; 8-seed SE {s/8**.5:.4f}")
print(" true mu | one test (1-4) | best of two (1-4, then 5-8) | pooled 1-8 once")
for mu in (.13, .14, .145, .15, .155, .16, .17):
    p1 = norm.cdf((hi - mu) / se4)
    p2 = p1 + (1 - p1) * p1
    p8 = norm.cdf((hi - mu) / (s / 8 ** .5))
    print(f"  {mu:.3f} |      {p1:.2f}      |            {p2:.2f}             |   {p8:.2f}")
