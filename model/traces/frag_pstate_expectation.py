"""PSTATE review F2: expected ES1 (LA, HA, gap, ES3) under FRAG at H on the adopted base (PSTATE = 1), computed
from the end-of-year-2 state without draws. Spent seeds only; ES rows only (calibration row); no C4 or other statistic.
Per pair of a learner: both fire -> each item fragmentary w.p. h = FRAG_H (1 - known), independently; a fragmentary CR
answer is right iff U < p (U shared in the sitting), else other-wrong. Neither fires -> inconsistent iff U falls between
p1 and p2 (prob |p1 - p2|)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import world as W, patterns as P, response as RSP

seed = int(sys.argv[1]); assert seed in (0, 1, 2, 3, 4)
w = W.build(seed)
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:
        W.test_score(w, W.MATHS, form=1301); W.decay_to(w, W.calendar(day)); W.test_score(w, W.MATHS, form=1301)
        pre = W.test_score(w, W.MATHS)
    W.school_day(w)
b = W.branch(w); idx = np.arange(W.N_LEARNERS); L = b.limit(); inst = P.ES1_INST
pairs = []
for k in (k for k in b.mis_comps if k // W.PER_DOMAIN == W.MATHS):
    its = P.trap_items(b, k, 0)
    for i1, i2 in zip(its[0::2], its[1::2]):
        ps, fs = [], []
        for it in (i1, i2):
            eta = W.ability(b.theta[idx, k]) - b.delta_item[it] + b.idio[idx, it] + W.ZETA * W.effort(b, idx, W.MATHS) + W.v8e4_es(b, idx, W.MATHS)
            q = W.respond(W.logistic_resp(eta), W.known(b.theta[idx, k] / L[idx, k]))
            if W.RESP_RECOG_KIND:
                q = RSP.observed(q, inst.mc, W.FAM_REC, b.fam[idx, k], 1 - b.lure[it], options=inst.options, keyed=inst.keyed)
            ps.append(q); fs.append(W.intuitive_fires(b, idx, it, L))
        kn = W.known(b.theta[idx, k] / L[idx, k])
        pairs.append((ps[0], ps[1], fs[0] & fs[1], ~fs[0] & ~fs[1], kn))
low = P.es1_low(pre)
res = {}
for H in (0, .05, .1, .15, .2, .3, .4, .5, .6, .8, 1.0):
    inc, cw = [], []
    for p1, p2, both, none, kn in pairs:
        h = H * (1 - kn)
        d = np.abs(p1 - p2)
        # both fire: exactly one fragmentary -> inconsistent (misconception vs right/other); correct-vs-wrong if that one is right
        one = 2 * h * (1 - h)
        right_one = h * (1 - h) * (p1 + p2)  # the fragmentary one is right
        i_both = one + h * h * d
        c_both = right_one + h * h * d
        inc.append(np.where(both, i_both, np.where(none, d, 1.0)))
        cw.append(np.where(both, c_both, np.where(none, d, 0.0)))
    inc, cw = np.array(inc).T, np.array(cw).T
    sh = inc.mean(1)
    res[str(H)] = {"LA": float(sh[low].mean()), "HA": float(sh[~low].mean()), "gap": float(sh[low].mean() - sh[~low].mean()),
                   "ES3_LA": float(cw[low].sum() / inc[low].sum()), "ES3_HA": float(cw[~low].sum() / inc[~low].sum())}
print(json.dumps({"seed": seed, "grid": res}))
