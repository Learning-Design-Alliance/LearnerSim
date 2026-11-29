"""The item-memory form's spacing optima at two retention intervals (C1 item-memory, check gap 2), on facts.py's sp2
paradigm (two sessions, the second a retrieval with the answer; facts with a static per-learner ease, no component
level that learns), extended to RI 350 on Cepeda et al. 2008's RI-350 gap grid. Reads no target statistic; facts.py's
constants as committed. Usage (from model): python3 diag/c1_itemmem_optima.py <seed> [form|mcm]. 20 Nov, seeds 0-9: the best
gap is noise (the surface is nearly flat: best/zero 1.00-1.12); dLR = ln(recall at gap 21 / gap 1) at RI 350 minus at
RI 70 is +.041 (SE .018; 95% [+.005, +.077])."""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import world as W
import facts as F
import cascade as CA
MODEL = sys.argv[2] if len(sys.argv) > 2 else 'form'  # 'form' (facts.Facts) or 'mcm' (cascade.CFacts, the multiscale rival as committed)
seed = int(sys.argv[1])
w = W.build(seed)
ability = F.learners(w)
GRIDS = {70: [0, 1, 7, 14, 21, 105], 350: [0, 1, 7, 21, 35, 70, 105]}  # Cepeda 2008's tested gaps (K11 l.90-91)
LR = {}
for ri, gaps in GRIDS.items():
    rng = np.random.default_rng(7900 + seed)
    n = len(ability); arm = rng.integers(0, len(gaps), size=n)
    f = (CA.CFacts if MODEL == 'mcm' else F.Facts)(n, ability, 1.0, rng); every = np.ones(n, bool); f.study(0.0, every)
    for k in range(3):
        f.retrieve(0.01 * (k + 1), every)
    means = []
    for j, g in enumerate(gaps):
        who = arm == j
        f.retrieve(g + 0.05, who)
        means.append(float(f.p_recall(g + 0.05 + ri)[who].mean()))
    b = int(np.argmax(means)); LR[ri] = np.log(means[gaps.index(21)] / means[gaps.index(1)])
    print(seed, "RI", ri, "best gap", gaps[b], "ratio best/zero %.3f" % (means[b] / max(means[0], 1e-9)), "means", " ".join("%.3f" % m for m in means))
print(MODEL, seed, "dLR = ln(r21/r1) at RI 350 minus at RI 70: %.4f" % (LR[350] - LR[70]))
