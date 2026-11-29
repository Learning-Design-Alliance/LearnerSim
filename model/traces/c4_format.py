# C4 format diagnosis (PREREGISTRATION "C4o: review REDESIGN", next step; spent seeds, N 500; exploration, no counted
# statistic). After year 2, every learner answers every trap item of the maths misconception components once per format
# (answer_kind on a branch, no learning): multiple choice with elimination (MC), multiple choice without it (MC-noelim),
# constructed response (CR). Thirds by end-of-year latent maths level (prior_z). Per third: errors, misconception share
# of errors (C4S-like; ds1190's "typed share"), and for misconception errors the share from misconception j = 1 (the
# persistent one; ds1190's dominant-of-typed). MC also splits misconception errors into the fragment's own answers and
# eliminations onto the lure.
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import world as W
import response as RSP
arm, seed = sys.argv[1], int(sys.argv[2])
W.N_LEARNERS = 500
W.MISVAR = 1
if arm == "decoupled":
    W.V8E2 = W.V8E4 = W.VALUE_UNITS = W.V8E5 = W.V8F = 1
w = W.build(seed)
for day in range(W.SCHOOL_DAYS):
    W.school_day(w)
N = W.N_LEARNERS
idx = np.arange(N)
z = W.prior_z(w, idx, W.MATHS)
lo, hi = np.quantile(z, [1 / 3, 2 / 3])
third = np.where(z <= lo, 0, np.where(z > hi, 2, 1))
items = [it for it in range(len(w.item_trap)) if w.item_trap[it] and (it // W.ITEMS_PER_COMP) in w.mis_comps
         and W.comp(W.MATHS, 0) <= it // W.ITEMS_PER_COMP < W.comp(W.MATHS, 0) + W.PER_DOMAIN]
out = {}
for fmt, inst, elim in (("MC", RSP.MC4, 1), ("MC-noelim", RSP.MC4, 0), ("CR", RSP.CR, 1)):
    W.USE_ELIM = elim
    K, J, OWN, Q = [], [], [], []
    for it in items:
        b = W.branch(w)
        kind, _q, j = W.answer_kind(b, idx, W.MATHS, it, inst=inst, with_option=True)
        Q.append(_q)
        b2 = W.branch(w)
        fired, _ = W.intuitive_fires(b2, idx, it, with_frag=True)
        K.append(kind); J.append(j); OWN.append(fired)
    K, J, OWN, Q = map(np.array, (K, J, OWN, Q))
    res = {}
    for t in range(3):
        m = third == t
        k, j, own, q = K[:, m], J[:, m], OWN[:, m], Q[:, m]
        err = (k > 0).sum(); mis = (k == 1).sum()
        res[t] = {"err_rate": round(float((k > 0).mean()), 3), "mis_share_of_errors": round(float(mis / max(err, 1)), 3),
                  "j1_share_of_mis": round(float(((k == 1) & (j == 1)).sum() / max(mis, 1)), 3),
                  "elim_share_of_mis": round(float(((k == 1) & ~own).sum() / max(mis, 1)), 3)}
        # counterfactual (exploration): S from expected option shares, other errors spread evenly; then with each
        # 'other' error recovered with chance q (MC slip recovery), and the accuracy that adds
        nj = [float(((k == 1) & (j == jj)).sum()) for jj in (1, 2, 3)]
        oth = float((k == 2).sum()); oth_r = float(((k == 2) * (1 - q)).sum())
        S = lambda o: 1 - 3 * min((x + o / 3) / (sum(nj) + o) for x in nj)
        res[t].update({"S": round(S(oth), 3), "S_recover": round(S(oth_r), 3),
                       "acc_gain_recover": round((oth - oth_r) / k.size, 3)})
    out[fmt] = res
W.USE_ELIM = 1
print(arm, seed, len(items), json.dumps(out), flush=True)
