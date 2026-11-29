"""v7x review calculations: P2a pass probability, no-harm error rates, K7 U4 net multiplier."""
import math
from math import comb
from statistics import NormalDist
N = NormalDist()

print("== P2a: P(mean over seeds 1-8 <= .80) ==")
# predicted v7x mean = base mean(1-8) + seed-0 shift; uncertainty = shift-estimate noise + mean-of-8 noise
for pred in (0.735, 0.75, 0.77):
    for sd in (0.012, 0.02, 0.03, 0.04):  # between-seed SD of r per arm
        sd_shift = math.sqrt(2) * sd          # seed-0 paired shift, unpaired trajectories
        sd_pred = math.sqrt(sd_shift**2 + 2 * sd**2 / 8)
        print(f"pred {pred:.3f} sd {sd:.3f}: P(pass) = {N.cdf((0.80 - pred) / sd_pred):.4f}")
r, n = 0.735, 1500
print("sampling SE of r at N=1500:", round((1 - r * r) / math.sqrt(n - 1), 4))

print("\n== No-harm count rule: harmed if passes <= 3 of 8 ==")
def P_le(k, n, p):
    return sum(comb(n, j) * p**j * (1 - p)**(n - j) for j in range(k + 1))
for p in (0.95, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2):
    print(f"true pass rate {p:.2f}: P(flag harmed) = {P_le(3, 8, p):.3f}")
for p in (0.95, 0.9, 0.85):
    fa = 1 - (1 - P_le(3, 8, p))**18
    print(f"18 patterns all at {p}: P(any false harm) = {fa:.3f}")

print("\n== Edge-sitting rule: mean paired shift > 2 base SDs ==")
# per-seed paired difference SD ~ sqrt(2)*SD (trajectories diverge); SE of 8-seed mean = sqrt(2)/sqrt(8) SD = 0.5 SD
se = math.sqrt(2) / math.sqrt(8)
for true_shift in (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
    print(f"true shift {true_shift:.1f} SD: P(flag) = {1 - N.cdf((2 - true_shift) / se):.3f};"
          f" per-seed fail rate if base sits 1 SD from edge = {1 - N.cdf(1 - true_shift):.2f}")

print("\n== K7's proposed U4 at item level: net multiplier on S after failure + answer ==")
G, s, rr, FAIL_FRAC, STUDY_FRAC = 3.0, 0.17, 0.8, 0.5, 0.2
for S in (1, 5, 20, 50, 200):
    for q in (0.1, 0.3):
        for pi_rho in (0.0, 0.5):
            Sh = FAIL_FRAC * S
            g = 1 + G * Sh**-s * (math.exp(rr * (1 - q)) - 1)
            new = Sh * (1 + (1 + pi_rho) * STUDY_FRAC * (g - 1))
            cap = S * (1 + G * S**-s * (math.exp(rr * (1 - q)) - 1))
            print(f"S {S:>4} q {q} pi*rho {pi_rho}: net x{min(new, cap) / S:.2f}")
