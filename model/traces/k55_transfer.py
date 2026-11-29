# K55 feasibility (rule 8; exploration on spent seeds, no counted statistic): how much does practising component B raise an
# untaught neighbour A, relative to practising A itself? Day 100 (q 0-2 taught); A = maths q5, B = maths q4 (same domain,
# both untaught); distant A' = verbal q5. Three branches: control, extra practice on B, extra practice on A (10 school days,
# 6 extra attempts a day, as Z1's unit). Tests on fixed forms of A and A'. K55-a: (A | teach B - control) / (A | teach A -
# control), band .25-.80; K55-b: (A' | teach B - control) / same denominator, |.| <= .20.
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import world as W
seed = int(os.environ.get("SEED", "0"))
W.N_LEARNERS = int(os.environ.get("N", "500"))
w = W.build(seed)
for day in range(100):
    W.school_day(w)
N = W.N_LEARNERS; every = np.arange(N)
A, B, A2 = W.comp(W.MATHS, 5), W.comp(W.MATHS, 4), W.comp(W.VERBAL, 5)
def arm(k):
    b = W.branch(w)
    def unit(x):
        if k is None:
            return
        for _ in range(6):
            W.attempt(x, every, W.MATHS, np.full(N, k), np.full(N, -1), log=False)
    for _ in range(10):
        W.school_day(b, extra=unit)
    return {"A": float(W.test_score(b, W.MATHS, form=5501, comps=[A]).mean()),
            "A2": float(W.test_score(b, W.VERBAL, form=5502, comps=[A2]).mean()),
            "theta_A": float(b.theta[:, A].mean()), "theta_B": float(b.theta[:, B].mean())}
c, tb, ta = arm(None), arm(B), arm(A)
den = ta["A"] - c["A"]
out = {"control": c, "teach_B": tb, "teach_A": ta, "M_AB": float(w.M[A, B]), "M_A2B": float(w.M[A2, B]),
       "theta_A_day100": float(w.theta[:, A].mean()),
       "K55a_ratio": (tb["A"] - c["A"]) / den if den else float("nan"),
       "K55b_ratio": (tb["A2"] - c["A2"]) / den if den else float("nan")}
print(seed, json.dumps(out), flush=True)
