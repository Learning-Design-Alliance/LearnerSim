# Near-null arm screen (c1 re-review finding 2; spent seeds 0-4, not counted): psi .05 against psi 0, both at c_A .30,
# on the r7 stack. Reports what the registered near-null comparison reads: each arm's harmed set against the psi .30
# stack (r5h1104, the nearest base stand-in on these seeds) and the patterns calibration rows whose pass/fail flips.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
import targets as T
seeds = [0, 1, 2, 3, 4]
ref, a0, a5 = S.load("r5h1104", seeds), S.load("r7psi0-ca0.30", seeds), S.load("r7psi05-ca0.30", seeds)
pids = [p for p in sorted(ref[0][1]) if S.live(p)]
h0, h5 = S.harmed_of(S.judge(ref, a0, pids, seeds)), S.harmed_of(S.judge(ref, a5, pids, seeds))
print(f"harmed vs psi .30 stack: psi 0 {h0 or 'none'}; psi .05 {h5 or 'none'}")
flips = []
for k, b in T.V8F_CALIB.items():
    m0, m5 = (float(np.mean([a[s][0][k] for s in seeds])) for a in (a0, a5))
    ok0, ok5 = b[0] <= m0 <= b[1], b[0] <= m5 <= b[1]
    print(f"  {k:32} psi0 {m0:+.3f}{'' if ok0 else ' OUT'}   psi.05 {m5:+.3f}{'' if ok5 else ' OUT'}")
    if ok0 != ok5:
        flips.append(k)
print("calibration flips:", flips or "none")
print("pass counts that differ:", [(p, sum(a0[s][1][p] for s in seeds), sum(a5[s][1][p] for s in seeds)) for p in pids
                                   if sum(a0[s][1][p] for s in seeds) != sum(a5[s][1][p] for s in seeds)])
