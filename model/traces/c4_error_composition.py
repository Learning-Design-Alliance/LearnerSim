# C4 trace (spent seed, N 500): composition of wrong answers on multiple-choice trap items in year 2, by LOO third:
# misconception, rapid guess, other wrong. Exploration of a carried/failing pattern; no counted statistic.
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import world as W
import patterns as P
arm, seed = sys.argv[1], int(sys.argv[2])
W.N_LEARNERS = int(os.environ.get("C4_N", "500"))  # full size: C4_N=1500 (work queue §4.2)
if arm == "v8e5":
    W.V8E2 = W.V8E4 = W.VALUE_UNITS = W.V8E5 = 1
if arm in ("decoupled", "base-misvar"):  # 3 Nov: the C4 top question (decoupled stack + MISVAR, or base + MISVAR)
    W.MISVAR = 1
    if arm == "decoupled":
        W.V8E2 = W.V8E4 = W.VALUE_UNITS = W.V8E5 = W.V8F = 1
w = W.build(seed)
for day in range(W.SCHOOL_DAYS):
    W.school_day(w)
lg = W.logs(w)
m = np.isin(lg["comp"], w.mis_comps) & (lg["day"] >= W.SUMMER_AT) & ~lg["correct"] & w.item_trap[lg["item"].astype(int)]
mc = w.item_mc[lg["item"][m].astype(int)]
third = P.c4_loo_thirds(lg, m)
mis, gs = lg["miserr"][m], lg["guess"][m]
out = {}
for t in range(3):
    s = mc & (third == t)
    out[t] = {"n": int(s.sum()), "mis": round(float(mis[s].mean()), 3), "guess": round(float(gs[s].mean()), 3),
              "other": round(float((~mis[s] & ~gs[s]).mean()), 3)}
print(arm, seed, json.dumps(out))
