# DC3 near diagnosis (v8f r5 blocker; exploration on spent seeds, no counted statistic). Year-1 dimensional-comparison
# rows from explore_selfconcept.stats with the achievements read three ways: the registered tests, the latent level
# (mean theta over each domain's components) and practice accuracy over the year so far; plus the near-pair test r.
# Arm via OVERRIDE as usual (e.g. the v8f stack at b_V 0, b_I .25, with or without V8F_CS=0 to cut sc_resid's route into value).
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import world as W
import explore_selfconcept as E
seed = int(os.environ.get("SEED", "0"))
w = W.build(seed)
rng = np.random.default_rng(9910 + seed)
for day in range(W.SUMMER_AT):
    W.school_day(w)
tests, sc, cls = E.wave(w)
T = E.T
lat = E.z(np.column_stack([w.theta[:, W.comp(d, 0):W.comp(d, 0) + W.PER_DOMAIN].mean(1) for d in T]))
lg = W.logs(w)
acc = []
for d in T:
    m = lg["domain"] == d
    i = lg["learner"][m].astype(int)
    n = np.bincount(i, minlength=W.N_LEARNERS)
    acc.append(np.bincount(i, weights=lg["correct"][m].astype(float), minlength=W.N_LEARNERS) / np.maximum(n, 1))
acc = E.z(np.column_stack(acc))
obs = E.observed(sc, rng)
out = {}
for name, X in (("tests", tests), ("latent", lat), ("practice_acc", acc)):
    st = E.stats(X, obs, cls)
    near_r = np.mean([np.corrcoef(X[:, j], X[:, T.index(W.FAMILY[d])])[0, 1] for j, d in enumerate(T)])
    out[name] = {k: round(st[k], 3) for k in ("DC3_near_ratio", "DC3_far_ratio", "DC1_near", "DC2_far", "DC4_near_minus_far")}
    out[name]["achievement_r_near_pair"] = round(float(near_r), 3)
    out[name]["r_with_own_test"] = round(float(np.mean([np.corrcoef(X[:, j], tests[:, j])[0, 1] for j in range(len(T))])), 3)
    if hasattr(w, "pi"):
        pi = np.asarray(w.pi).reshape(len(X), -1).mean(1)
        out[name]["r_with_pi"] = round(float(np.mean([np.corrcoef(X[:, j], pi)[0, 1] for j in range(len(T))])), 3)
print(os.environ.get("OVERRIDE", ""), seed, json.dumps(out), flush=True)
