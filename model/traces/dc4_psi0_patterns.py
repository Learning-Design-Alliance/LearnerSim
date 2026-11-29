# psi 0 screen (follow-up; exploration on spent seeds 0-4, no counted statistic): the r7 stack with V8E2_PSI 0
# (tag r7psi0) against the same stack at psi .30 (tag r5h1104, same harness HARNESS_1101/1101B/1104), on the 14
# patterns calibration rows (targets.V8F_CALIB, pooled) and on every pattern's pass count, with the standing harm rule
# (score.judge, section10) of psi 0 against psi .30 for the patterns psi .30 carries.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
import targets as T
seeds = [0, 1, 2, 3, 4]
a, b = S.load("r5h1104", seeds), S.load("r7psi0", seeds)
print("calibration row".ljust(28), "psi .30".rjust(9), "psi 0".rjust(9), "  band")
for k, band in T.V8F_CALIB.items():
    va, vb = np.mean([a[s][0][k] for s in seeds]), np.mean([b[s][0][k] for s in seeds])
    fl = lambda v: "" if band[0] <= v <= band[1] else " OUT"
    print(k.ljust(28), f"{va:+.3f}{fl(va)}".rjust(9), f"{vb:+.3f}{fl(vb)}".rjust(9), " ", band)
pids = sorted(a[seeds[0]][1])
rec = S.judge(a, b, pids, seeds)
diff = [(p, sum(a[s][1][p] for s in seeds), sum(b[s][1][p] for s in seeds)) for p in pids]
print("\npass counts that differ (psi .30 -> psi 0):", [(p, x, y) for p, x, y in diff if x != y])
print("harmed under the standing rule:", [p for p, r in rec.items() if r.get("harmed")])
