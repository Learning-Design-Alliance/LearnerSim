# c_A re-fit at psi 0 (PREREGISTRATION "c_A re-fit rule", written before this screen ran; spent seeds 0-4). The first
# version re-fitted V8E2_WB, which the V8F stack never reads (void; outputs in out/void/). For each c_A (V8F_CA) in
# {.25, .30, .35} on the r7 stack with V8E2_PSI 0: every patterns calibration row pooled, and harm
# against the psi .30 stack (tag r5h1104). Choice: nearest ach -> value .115 with every row in band, r(value, pre)
# <= .32 and no harm. Self-concept rows are checked separately at
# the chosen value.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
import targets as T
seeds = [0, 1, 2, 3, 4]
ref = S.load("r5h1104", seeds)
pids = [p for p in sorted(ref[0][1]) if S.live(p)]
tags = {"0.25": "r7psi0", "0.30": "r7psi0-ca0.30", "0.35": "r7psi0-ca0.35"}
res = {}
for ca, tag in tags.items():
    a = S.load(tag, seeds)
    cal = {k: float(np.mean([a[s][0][k] for s in seeds])) for k in T.V8F_CALIB}
    bad = [k for k, b in T.V8F_CALIB.items() if not b[0] <= cal[k] <= b[1] and k != "V8E_ach_to_value"]
    harmed = S.harmed_of(S.judge(ref, a, pids, seeds))
    res[ca] = (cal["V8E_ach_to_value"], bad, harmed, cal["V8E_r_value_pre"])
    print(f"c_A {ca}: ach->value {cal['V8E_ach_to_value']:.3f}; r(value, pre) {cal['V8E_r_value_pre']:.3f}; "
          f"other rows out: {bad or 'none'}; harmed vs psi .30: {harmed or 'none'}")
    print("   " + "; ".join(f"{k} {v:.3f}" for k, v in cal.items()))
vals = [round(r[0], 6) for r in res.values()]
assert len(set(vals)) == len(vals), "INERT GRID: arms give identical ach -> value; the override does not reach the model"
ok = {ca: r for ca, r in res.items() if .09 <= r[0] <= .14 and not r[1] and not r[2] and r[3] <= .32}
if not ok:
    print("CHOICE: none qualifies; report and stop")
else:
    pick = min(ok, key=lambda ca: abs(ok[ca][0] - .115))
    print(f"CHOICE: c_A {pick} (range 0-.50: interior)")
