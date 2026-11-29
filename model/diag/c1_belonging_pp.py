"""Prior-predictive check of the belonging form (C1 belonging-identity gap 1). At default constants, as coded:
r(belonging, standing) with standing the class-relative z averaged over the second half-year (less noisy than one
week), and the stability of belonging's residual after standing between mid-year and year end. Reads no target
statistic. Usage (from model): python3 diag/c1_belonging_pp.py <seed>. Seeds 0-2 at N 1500, 360 days, 20 Nov: r .498 / .453 / .470; residual stability .980 / .980 / .981; explained share of a monotone f (isotonic, two-fold cross-fitted) .316 / .272 / .282; residual stability after it .979 / .979 / .980"""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import world as W
seed = int(sys.argv[1]); Z, B = [], {}
orig = W.weekly_belonging
def wrap(w, z):
    orig(w, z)
    wk = w.day // 5
    if w.day >= W.SCHOOL_DAYS // 2:
        Z.append(np.where(np.isfinite(z), z, np.nan).copy())
    B[wk] = W.belonging(w).copy()
W.weekly_belonging = wrap
w = W.build(seed)
while w.day < W.SCHOOL_DAYS:
    W.school_day(w)
zs = np.nanmean(np.array(Z), 0)
ks = sorted(B); mid, end = B[ks[len(ks) // 2]], B[ks[-1]]
def cdm(x, d): return x[:, d] - (np.bincount(w.cls, x[:, d]) / np.bincount(w.cls))[w.cls]
from sklearn.isotonic import IsotonicRegression
def eta(y, s):
    """Monotone f of standing, fitted by isotonic regression, two-fold cross-fitted (the standing-only rival's f)."""
    m = np.empty_like(y); k = np.arange(len(y)) % 2
    for f in (0, 1):
        ir = IsotonicRegression(out_of_bounds="clip").fit(s[k != f], y[k != f]); m[k == f] = ir.predict(s[k == f])
    return m
r1, r2, rs, e2, r3 = [], [], [], [], []
for d in W.TAUGHT:
    s = zs[:, d]; ok = np.isfinite(s)
    be, bm = cdm(end, d)[ok], cdm(mid, d)[ok]; s = s[ok]
    r1.append(np.corrcoef(be, s)[0, 1])
    res = lambda y: y - np.polyval(np.polyfit(s, y, 1), s)
    r2.append(np.corrcoef(res(be), res(bm))[0, 1]); rs.append(np.corrcoef(be, bm)[0, 1])
    fe, fm = eta(be, s), eta(bm, s)
    e2.append(np.var(fe) / np.var(be)); r3.append(np.corrcoef(be - fe, bm - fm)[0, 1])
print(seed, "r(bel, half-year standing) %.3f | residual stability mid->end %.3f | raw stability %.3f" % (np.mean(r1), np.mean(r2), np.mean(rs)),
      "| R2 of monotone f (isotonic, cross-fitted) %.3f | residual stability after it %.3f" % (np.mean(e2), np.mean(r3)))
