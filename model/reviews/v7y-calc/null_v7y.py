"""v7y draft: null statistics on the current model (seed 0). Exploration of the null only; no mechanism run.
Captures the directed friend nominations inside world.build (before the union) with a line tracer."""
import os, sys, json
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
sys.path.insert(0, str(layout.MODEL))
os.chdir(str(layout.MODEL))
import numpy as np
import world as W
import patterns as P

CAP = {}
UNION_LINE = 759
def tracer(frame, event, arg):
    if frame.f_code is W.build.__code__:
        def local(fr, ev, a):
            if ev == "line" and fr.f_lineno == UNION_LINE and "T" not in CAP:
                CAP["T"] = fr.f_locals["tie"].copy()
                sys.settrace(None)
            return local
        return local
    return None
sys.settrace(tracer)

def skew(x):
    x = np.asarray(x, float); s = x.std()
    return float(((x - x.mean()) ** 3).mean() / s ** 3) if s > 0 else float("nan")

orig = P.m4_nominations
OUT = {}
def wrapped(w, q=None):
    r = orig(w, q)
    T = CAP["T"]; n = W.N_LEARNERS; cls = w.cls
    U = T | T.T
    # directed friendship
    arcs = np.argwhere(T)
    ret = T[arcs[:, 1], arcs[:, 0]]
    OUT["F_recip_pooled"] = float(ret.mean())
    OUT["F_recip_class"] = float(np.mean([ret[cls[arcs[:, 0]] == c].mean() for c in np.unique(cls[arcs[:, 0]])]))
    od = T.sum(1); OUT["F_out_mean"] = float(od.mean()); OUT["F_out_zero"] = float(np.mean(od == 0))
    OUT["F_union_deg"] = float(U.sum(1).mean()); OUT["F_union_zero"] = float(np.mean(U.sum(1) == 0))
    OUT["F_union_capped"] = float(np.mean(U.sum(1) > W.F_MAX))
    # help nominations, exactly as m4_nominations (checked against its reciprocity)
    ev = np.concatenate([e for e in w.help_edges if len(e)]); ev = ev[ev[:, 0] != ev[:, 1]]
    pairs, counts = np.unique(ev, axis=0, return_counts=True)
    total = np.bincount(pairs[:, 1], weights=counts, minlength=n)
    share = counts / total[pairs[:, 1]]
    qq = r["M4N_q_used"]; nom = pairs[share >= qq]  # (helper, asker)
    S = np.zeros((n, n), bool); S[nom[:, 1], nom[:, 0]] = True  # S[asker, helper]
    h, a = nom[:, 0], nom[:, 1]
    back = S[h, a]
    rc = float(np.mean([back[cls[a] == c].mean() for c in np.unique(cls[a])]))
    OUT["chk_recip_equal"] = abs(rc - r["M4N_reciprocity"]) < 1e-12
    mut = T[a, h] & T[h, a]; one_a = T[a, h] & ~T[h, a]; one_h = T[h, a] & ~T[a, h]; none = ~T[a, h] & ~T[h, a]
    for nm, m in (("mutual", mut), ("one_asker", one_a), ("one_helper", one_h), ("one", one_a | one_h), ("none", none)):
        OUT[f"HN3_share_{nm}"] = float(m.mean())
        OUT[f"HN2_recip_{nm}"] = float(back[m].mean()) if m.any() else float("nan")
    # degrees
    outd = S.sum(1); ind = S.sum(0)
    OUT["named_mean"], OUT["named_sd"], OUT["named_none"] = float(outd.mean()), float(outd.std()), float(np.mean(outd == 0))
    OUT["named_cv"] = OUT["named_sd"] / OUT["named_mean"]
    sk = [skew(outd[cls == c]) for c in np.unique(cls)]
    OUT["HN5a_skew_mean"] = float(np.nanmean(sk)); OUT["HN5a_share_pos"] = float(np.mean(np.array(sk) > 0))
    sd_in = [ind[cls == c].std() for c in np.unique(cls)]; sd_out = [outd[cls == c].std() for c in np.unique(cls)]
    OUT["HN5b_in_out_sd_ratio"] = float(np.mean(sd_in) / np.mean(sd_out))
    OUT["HN5b_never_named"] = float(np.mean(ind == 0))
    OUT["in_sd_class"], OUT["out_sd_class"] = float(np.mean(sd_in)), float(np.mean(sd_out))
    # mutual-friend pairs
    iu = np.argwhere(np.triu(T & T.T))
    anyh = S[iu[:, 0], iu[:, 1]] | S[iu[:, 1], iu[:, 0]]; both = S[iu[:, 0], iu[:, 1]] & S[iu[:, 1], iu[:, 0]]
    OUT["HN6_mutual_any"], OUT["HN6_mutual_both"] = float(anyh.mean()), float(both.mean())
    # competence and in-degree
    L = w.limit()
    ks = [W.comp(W.MATHS, j) for j in range(W.PER_DOMAIN)]
    lv = (w.theta[:, ks] / L[:, ks]).mean(1)
    z = np.empty(n)
    for c in np.unique(cls):
        m = cls == c; z[m] = (lv[m] - lv[m].mean()) / lv[m].std()
    OUT["HN7_r_in_z"] = float(np.corrcoef(ind, z)[0, 1])
    lt = w.theta[:, :W.PER_DOMAIN * len(W.TAUGHT)].mean(1)
    OUT["HN7_r_in_taught"] = float(np.corrcoef(ind, lt)[0, 1])
    # peer events per asker (year 2)
    E = np.bincount(ev[:, 1], minlength=n)
    OUT["E_mean"], OUT["E_median"], OUT["E_zero"] = float(E.mean()), float(np.median(E)), float(np.mean(E == 0))
    OUT["E_q10_q90"] = [float(np.quantile(E, .1)), float(np.quantile(E, .9))]
    OUT["E_zero_with_friends"] = float(np.mean(E[U.sum(1) > 0] == 0))
    Ep = np.where(U.sum(1) > 0, E, np.median(E))
    def p0(mv):
        return np.where(mv <= 1, (1 - np.minimum(mv, 1)) ** Ep, np.exp(-mv * Ep))
    for mav in (0.1, 0.3):
        OUT[f"pred_none_mix_av{mav}"] = float(np.mean(0.22 * p0(np.full(n, mav)) + 0.65 * p0(np.ones(n)) + 0.13 * p0(np.full(n, 2.5))))
    gr = np.random.default_rng(1)
    for k in (1.2, 1.5):
        mm = gr.gamma(k, 1 / k, size=(200, n))
        OUT[f"pred_none_gamma{k}"] = float(np.mean(np.exp(-mm * Ep)))
    # m needed for 20% zeros among avoidant 22%: (1-m)^E median
    # candidate-set nulls: count-matched random names from (a) union (as M4N_null), (b) own nominations, (c) own
    # nominations after upgrading one-sided pairs to mutual so friend reciprocity is .63
    rng = np.random.default_rng(4747)
    def cm_null(C):
        rows = []
        for i in np.flatnonzero(outd > 0):
            fr = np.flatnonzero(C[i])
            if len(fr):
                rows += [(j, i) for j in rng.choice(fr, size=min(outd[i], len(fr)), replace=False)]
        rows = np.array(rows); s = set(map(tuple, rows))
        b = np.array([(y, x) in s for x, y in rows]); cc = cls[rows[:, 1]]
        return float(np.mean([b[cc == c].mean() for c in np.unique(cc)])), float(np.mean([min(outd[i], C[i].sum()) for i in range(n)]))
    OUT["null_union"], OUT["null_union_named"] = cm_null(U)
    OUT["null_own"], OUT["null_own_named"] = cm_null(T)
    rho = 0.63; mu = rho / (2 - rho)
    one = np.argwhere(np.triu(U & ~(T & T.T)))
    mu0 = (np.triu(T & T.T)).sum() / np.triu(U).sum()
    p_up = max(0.0, (mu - mu0) / (1 - mu0))
    T2 = T.copy(); up = one[np.random.default_rng(7) .random(len(one)) < p_up]
    T2[up[:, 0], up[:, 1]] = True; T2[up[:, 1], up[:, 0]] = True
    a2 = np.argwhere(T2); OUT["T2_recip"] = float(T2[a2[:, 1], a2[:, 0]].mean()); OUT["p_up"] = p_up
    OUT["T2_out_zero"] = float(np.mean(T2.sum(1) == 0)); OUT["T2_out_mean"] = float(T2.sum(1).mean())
    OUT["null_own_up"], OUT["null_own_up_named"] = cm_null(T2)
    np.savez(os.environ["NULL_OUT"].replace(".json", ".npz"), T=T, S=S, ev=ev, cls=cls, z=z, E=E)
    OUT.update({k: r[k] for k in r})
    OUT.update({k: v for k, v in P.m4_help_network(w).items()})
    return r
P.m4_nominations = wrapped
sys.argv = ["patterns.py", "--seed", "0"]
P.main()
print(json.dumps(OUT, indent=1, default=float))
json.dump(OUT, open(sys.argv[0] if False else os.environ["NULL_OUT"], "w"), indent=1, default=float)
