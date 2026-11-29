import numpy as np
from math import log
# Arens 2019 Table 2, maths INT-INT (first coefficient), read from the peDOCS author version
lag = {1: [.541, .538, .516, .640], 2: [.380, .459, .524], 3: [.380, .412], 4: [.323]}
m = {k: float(np.mean(v)) for k, v in lag.items()}
print("mean r by lag", {k: round(v, 4) for k, v in m.items()})
H = lambda phi: 36 * log(2) / -log(phi)
# three-part exact fit on lags 1-3: r(k) = T + S phi^k
r1, r2, r3 = m[1], m[2], m[3]
T = (r1 * r3 - r2 ** 2) / (r1 + r3 - 2 * r2); phi = (r3 - T) / (r2 - T); S = (r1 - T) / phi
print("3-part exact: T %.3f S %.3f phi %.3f occasion %.3f H %.1f; pred lag4 %.3f" % (T, S, phi, 1 - T - S, H(phi), T + S * phi ** 4))
# two-part T + (1-T) phi^k least squares
from itertools import product
def ls(ks):
    best = None
    for T_, p_ in product(np.linspace(0, .9, 901), np.linspace(.01, .99, 981)):
        e = sum((T_ + (1 - T_) * p_ ** k - m[k]) ** 2 for k in ks)
        if best is None or e < best[0]: best = (e, T_, p_)
    return best
for ks in ([1, 2, 3], [1, 2, 3, 4]):
    e, T_, p_ = ls(ks)
    print("2-part LS lags", ks, "T %.3f phi %.3f H %.1f pred %s" % (T_, p_, H(p_), [round(T_ + (1 - T_) * p_ ** k, 3) for k in [1, 2, 3, 4]]))
# three-part LS on lags 1-4 (T, S, phi free)
best = None
for T_, S_, p_ in product(np.linspace(0, .6, 121), np.linspace(.05, .9, 171), np.linspace(.05, .99, 189)):
    if T_ + S_ > 1: continue
    e = sum((T_ + S_ * p_ ** k - m[k]) ** 2 for k in [1, 2, 3, 4])
    if best is None or e < best[0]: best = (e, T_, S_, p_)
e, T_, S_, p_ = best
print("3-part LS lags 1-4: T %.3f S %.3f phi %.3f H %.1f" % (T_, S_, p_, H(p_)))
print("H at phi .55, .59:", round(H(.55), 1), round(H(.59), 1))
# EMA of a persistent input: lag-36 autocorrelation of bbar (stationary; 36 weekly updates per school year)
def acf_lag(poles, L=36, n=400000, burn=5000, seed=1):
    rng = np.random.default_rng(seed); x = rng.standard_normal(n)
    for a in poles:
        y = np.empty(n); s = 0.0
        for t in range(n):
            s = a * s + (1 - a) * x[t]; y[t] = s
        x = y
    x = x[burn:]
    return float(np.corrcoef(x[:-L], x[L:])[0, 1])
aH = 2 ** (-1 / 42)
print("EMA H42 of white input, lag 36:", round(aH ** 36, 3), "sim", round(acf_lag([aH], n=200000), 3))
print("EMA H42 of relax(.10) of AR1 tau36, lag 36 (sim):", round(acf_lag([np.exp(-1 / 36), 0.90, aH], n=200000), 3))
for Hx in (17, 20, 30, 42, 58, 78):
    a = 2 ** (-1 / Hx)
    print(" H", Hx, "white", round(a ** 36, 3), "cascade", round(acf_lag([np.exp(-1 / 36), 0.90, a], n=150000), 3))
# SC_A / SC_C algebra: c/(1+a-c) = n, (a/2)/(1+a-c) = f
def ac(n, f):
    D = 1 / (1 - 2 * f + n); return 2 * f * D, n * D
print("SC algebra, targets +.05/.12:", [round(v, 4) for v in ac(.05, .12)])
print("SC algebra, band centres +.05/.15:", [round(v, 4) for v in ac(.05, .15)])
print("SC algebra, Marsh means +.03/.10:", [round(v, 4) for v in ac(.03, .10)])
# KC_HALF: 6.5 months in days
print("6.5 months x 30 / x 30.4375:", 6.5 * 30, round(6.5 * 30.4375, 1))
