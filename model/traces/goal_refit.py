# GOAL_SCALE re-fit on the c2 stack (PREREGISTRATION "GOAL_SCALE re-fit", rule written before the screen; spent seeds 0-4).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
import targets as T
seeds = [0, 1, 2, 3, 4]
B = T.bands()
ROWS = ["G1R_map", "G1R_pap", "G1R_pav", "G2_share", "H1_bottom", "H1_top", "S1_harvesters"]
ref = S.load("r7psi0-ca0.30-bi0.40", seeds)
pids = [p for p in sorted(ref[0][1]) if S.live(p)]
tags = {"0.15": "c2goal0.15", "0.30": "r7psi0-ca0.30-bi0.40", "0.50": "c2goal0.50", "0.80": "c2goal0.80"}
res = {}
for g, tag in tags.items():
    a = S.load(tag, seeds)
    m = {k: float(np.mean([a[s][0][k] for s in seeds])) for k in ROWS if k in a[0][0]}
    dist = sum(abs(m[k] - (B[k][0] + B[k][1]) / 2) / ((B[k][1] - B[k][0]) / 2) for k in m)
    cal_out = [k for k, b in T.V8F_CALIB.items() if not b[0] <= np.mean([a[s][0][k] for s in seeds]) <= b[1]]
    harmed = S.harmed_of(S.judge(ref, a, pids, seeds)) if tag != tags["0.30"] else []
    res[g] = (dist, cal_out, harmed)
    print(f"GOAL_SCALE {g}: distance {dist:.2f}; " + "; ".join(f"{k} {v:+.3f}" for k, v in m.items())
          + f"; calibration out {cal_out or 'none'}; harmed (standing rule) {harmed or 'none'}")
vals = [round(r[0], 6) for r in res.values()]
assert len(set(vals)) == len(vals), "INERT GRID"
ok = {g: r for g, r in res.items() if not r[1] and not r[2]}
pick = min(ok, key=lambda g: ok[g][0]) if ok else None
print("CHOICE:", pick or "none qualifies; report and stop", "(grid top: extend)" if pick == "0.80" else "", "(near zero: run a 0 arm)" if pick == "0.15" else "")
