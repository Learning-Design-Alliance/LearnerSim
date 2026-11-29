# b_I re-fit at psi 0, c_A .30 (PREREGISTRATION "b_I re-fit", written before this screen ran; spent seeds 0-4).
# For each b_I (V8F_BI) in {.25, .40, .60} on the r7 stack with V8E2_PSI 0 and V8F_CA .30: every patterns calibration row pooled, and harm
# against the psi .30 stack (tag r5h1104). Choice: TE1 and TE3 nearest their band centres (in half-widths), every other row in band,
# r(value, pre) <= .32, no harm; .60 is the grid top (extend to .80 before taking it). Self-concept rows are checked separately at
# the chosen value.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
import targets as T
seeds = [0, 1, 2, 3, 4]
ref = S.load("r5h1104", seeds)
pids = [p for p in sorted(ref[0][1]) if S.live(p)]
tags = {"0.25": "r7psi0-ca0.30", "0.40": "r7psi0-ca0.30-bi0.40", "0.60": "r7psi0-ca0.30-bi0.60"}
res = {}
for ca, tag in tags.items():
    a = S.load(tag, seeds)
    cal = {k: float(np.mean([a[s][0][k] for s in seeds])) for k in T.V8F_CALIB}
    bad = [k for k, b in T.V8F_CALIB.items() if not b[0] <= cal[k] <= b[1]]
    harmed = S.harmed_of(S.judge(ref, a, pids, seeds))
    dist = abs(cal["V8F_TE1_r_effort_score"] - .175) / .125 + abs(cal["V8F_TE3_effort_given_sc"] - .1125) / .0975
    res[ca] = (dist, bad, harmed, cal["V8E_r_value_pre"], cal["V8F_TE1_r_effort_score"])
    print(f"b_I {ca}: TE1 {cal['V8F_TE1_r_effort_score']:.3f} TE3 {cal['V8F_TE3_effort_given_sc']:.3f} distance {dist:.2f}; ach->value {cal['V8E_ach_to_value']:.3f}; r(value, pre) {cal['V8E_r_value_pre']:.3f}; "
          f"other rows out: {bad or 'none'}; harmed vs psi .30: {harmed or 'none'}")
    print("   " + "; ".join(f"{k} {v:.3f}" for k, v in cal.items()))
vals = [round(r[4], 6) for r in res.values()]
assert len(set(vals)) == len(vals), "INERT GRID: arms give identical TE1; the override does not reach the model"
ok = {ca: r for ca, r in res.items() if not r[1] and not r[2] and r[3] <= .32}
if not ok:
    print("CHOICE: none qualifies; report and stop")
else:
    pick = min(ok, key=lambda ca: ok[ca][0])
    print(f"CHOICE: b_I {pick}" + (" (grid top: extend to .80 before taking it)" if pick == "0.60" else ""))
