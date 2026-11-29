"""Spent seed: decompose ES1 inconsistency into known-state mixing vs within-state coin flips (calibration row only)."""
import sys, json, numpy as np
sys.path.insert(0, '.')
import world as W, patterns as P, response as RSP
seed = int(sys.argv[1])
w = W.build(seed)
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:
        W.test_score(w, W.MATHS, form=1301); W.decay_to(w, W.calendar(day)); W.test_score(w, W.MATHS, form=1301)
        pre = W.test_score(w, W.MATHS)
    W.school_day(w)
b = W.branch(w)
idx = np.arange(W.N_LEARNERS); L = b.limit(); inst = P.ES1_INST
ind, shr, obs = [], [], []
ONE, NFD, KN, QU, FB = [], [], [], [], []
for k in (k for k in b.mis_comps if k // W.PER_DOMAIN == W.MATHS):
    its = P.trap_items(b, k, 0)
    for i1, i2 in zip(its[0::2], its[1::2]):
        parts = []
        for it in (i1, i2):
            eta = W.ability(b.theta[idx, k]) - b.delta_item[it] + b.idio[idx, it] + W.ZETA * W.effort(b, idx, W.MATHS) + W.v8e4_es(b, idx, W.MATHS)
            p = W.logistic_resp(eta); kn = W.known(b.theta[idx, k] / L[idx, k])
            if W.RESP_RECOG_KIND:
                f = lambda q: RSP.observed(q, inst.mc, W.FAM_REC, b.fam[idx, k], 1 - b.lure[it], options=inst.options, keyed=inst.keyed)
                qk, qu = f(np.full_like(p, 1 - W.SLIP)), f(p)  # approximate: observed() applied per state
            else:
                qk, qu = np.full_like(p, 1 - W.SLIP), p
            fired = W.intuitive_fires(b, idx, it, L)
            parts.append((kn, qk, qu, fired))
        (kn, qk1, qu1, f1), (_, qk2, qu2, f2) = parts
        q1, q2 = kn * qk1 + (1 - kn) * qu1, kn * qk2 + (1 - kn) * qu2
        dis = lambda a, c: a * (1 - c) + c * (1 - a)
        nf = ~f1 & ~f2; one = f1 ^ f2
        ONE.append(one.astype(float)); NFD.append(np.where(nf, dis(q1, q2), 0.0)); KN.append(kn); QU.append((qu1+qu2)/2); FB.append((f1&f2).astype(float))
        ind.append(np.where(nf, dis(q1, q2), np.where(one, 1.0, 0.0)))
        shr.append(np.where(nf, kn * dis(qk1, qk2) + (1 - kn) * dis(qu1, qu2), np.where(one, 1.0, 0.0)))
ind, shr = np.array(ind).T.mean(1), np.array(shr).T.mean(1)
low = P.es1_low(pre)
third = np.minimum(2, (np.argsort(np.argsort(pre)) * 3) // len(pre))
out = {m: {"LA": float(v[low].mean()), "HA": float(v[~low].mean()), "gap": float(v[low].mean() - v[~low].mean()),
           "thirds": [float(v[third == t].mean()) for t in range(3)]} for m, v in (("independent", ind), ("shared_known", shr))}
agg = lambda A: np.array(A).T.mean(1)
for nm, A in (("one_fired", ONE), ("coinflip_contrib", NFD), ("kn", KN), ("q_unknown", QU), ("both_fired", FB)):
    v = agg(A); out[nm] = [round(float(v[third == t].mean()), 3) for t in range(3)]
print(json.dumps(out))
