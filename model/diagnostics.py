"""Diagnostics for v2 failures that might be harness artefacts rather than model findings (not a pattern
check). P4: the true change in level under assistance, beside the observed posttest. P7b: forecast gain
of the item-adjusted domain level at several lags. No corpus is read.

    python3 diagnostics.py
"""
import json
import numpy as np
import world as W
import patterns as P

w = W.build(0)
for _ in range(270):
    W.school_day(w)
b = W.branch(w)
e = next(ix for ix, (d, comps) in enumerate(b.hyper) if d == W.SCIENCE and comps == tuple(W.comp(W.SCIENCE, q) for q in (3, 4)))
comps = list(b.hyper[e][1])
every = np.arange(W.N_LEARNERS)
L0 = b.limit()
frac0 = (b.theta[:, comps] / L0[:, comps]).mean(1)
cap = b.capacity()
th0 = b.theta[:, comps].mean(1).copy()
assist = b.rng.random(W.N_LEARNERS) < 0.5
def unit(x):
    for _ in range(4):
        W.attempt(x, every, W.SCIENCE, np.full(W.N_LEARNERS, -1), np.full(W.N_LEARNERS, e), assist=assist, log=False)
for _ in range(15):
    W.school_day(b, extra=unit)
gain = b.theta[:, comps].mean(1) - th0
lo, hi = np.quantile(frac0, [1 / 3, 2 / 3])
out = {}
for name, grp in (("novice", frac0 <= lo), ("expert", frac0 >= hi)):
    out[f"P4_true_gain_{name}_assist"] = float(gain[grp & assist].mean())
    out[f"P4_true_gain_{name}_none"] = float(gain[grp & ~assist].mean())
    out[f"P4_true_d_{name}"] = P.d_between(gain[grp & assist], gain[grp & ~assist])
    out[f"P4_overload_{name}"] = float(np.mean(np.maximum(0, (1 + W.E_INNER * (1 - frac0[grp])) * 2 - cap[grp])))
for _ in range(90):
    W.school_day(w)
lg = W.logs(w)
# P7b at several lags, same estimator as patterns.p7_memory
m = lg["comp"] >= 0
i, it, day, y = (lg["learner"][m].astype(np.int64), lg["item"][m].astype(np.int64), lg["day"][m].astype(np.int64), lg["correct"][m].astype(float))
cal = day + 2 * (day // 5)
order = np.lexsort((np.arange(len(y)), cal, it, i))
i, it, day, y = i[order], it[order], day[order], y[order]
first = np.r_[True, ~((i[1:] == i[:-1]) & (it[1:] == it[:-1]))]
mm = lg["domain"] == W.MATHS
di, dd, dy, dit = lg["learner"][mm].astype(int), lg["day"][mm].astype(int), lg["correct"][mm].astype(float), lg["item"][mm].astype(int)
imean = np.bincount(dit, weights=dy) / np.maximum(np.bincount(dit), 1)
nd = np.zeros((W.N_LEARNERS, W.SCHOOL_DAYS + 1)); cd = np.zeros_like(nd)
np.add.at(nd, (di, dd + 1), 1); np.add.at(cd, (di, dd + 1), dy - imean[dit])
Nc, Cc = nd.cumsum(1), cd.cumsum(1)
dom = lg["domain"][m][order]
sel = first & (dom == W.MATHS) & (day >= 200)
si, sd, sy, sit = i[sel], day[sel], y[sel], it[sel]
folds = si % 2
off = P.item_offset(sit, sy, folds)
base = P.cv_logloss(np.zeros((len(sy), 0)), sy, off, folds)
for Lag in (1, 3, 5, 10, 21, 42):
    hi_, lo_ = sd - Lag + 1, sd - Lag - 19
    n = Nc[si, hi_] - Nc[si, lo_]; c = Cc[si, hi_] - Cc[si, lo_]
    out[f"P7_gain_lag{Lag}"] = base - P.cv_logloss((c / np.maximum(n, 1))[:, None], sy, off, folds)
# Is the first exposure on the newest component? Share of targets on a component introduced <= 20 days before.
k_t = (sit // W.ITEMS_PER_COMP) % W.PER_DOMAIN
out["P7_targets_new_component_share"] = float(np.mean(sd - k_t * W.DAYS_PER_COMP <= 20))
if __name__ == "__main__":
    print(json.dumps(out, indent=1))
    open("out/diagnostics-v2.json", "w").write(json.dumps(out, indent=1))


def p4_by_automation(day=300, comps_q=(5, 6), seed=0):
    """Expertise reversal by prior automation of the unit's own content (diagnostic, not a pattern)."""
    x = W.build(seed)
    for _ in range(day):
        W.school_day(x)
    e = next(ix for ix, (d, c) in enumerate(x.hyper) if d == W.SCIENCE and set(c) >= {W.comp(W.SCIENCE, q) for q in comps_q})
    comps = list(x.hyper[e][1])
    every = np.arange(W.N_LEARNERS)
    L = x.limit()
    n_un = W.elements(x, every, np.full(W.N_LEARNERS, -1), np.full(W.N_LEARNERS, e), L)[1]
    th0 = x.theta[:, comps].mean(1).copy()
    assist = x.rng.random(W.N_LEARNERS) < 0.5
    def unit(z):
        for _ in range(4):
            W.attempt(z, every, W.SCIENCE, np.full(W.N_LEARNERS, -1), np.full(W.N_LEARNERS, e), assist=assist, log=False)
    for _ in range(15):
        W.school_day(x, extra=unit)
    g = x.theta[:, comps].mean(1) - th0
    res = {"hyperedge": [int(c) for c in comps], "day": day}
    for name, grp in (("unautomated_ge3", n_un >= 3), ("unautomated_0", n_un == 0)):
        res[name] = {"n": int(grp.sum()), "true_d": P.d_between(g[grp & assist], g[grp & ~assist])}
    return res


if __name__ == "__main__":
    extra = p4_by_automation()
    print(json.dumps(extra, indent=1))
    d = json.loads(open("out/diagnostics-v2.json").read())
    d["P4_by_automation"] = extra
    open("out/diagnostics-v2.json", "w").write(json.dumps(d, indent=1))
