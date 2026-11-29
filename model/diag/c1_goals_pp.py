"""Prior-predictive check of the goals form (C1 goals-behaviour, check gap 4): at world defaults, one school year,
the zero-order and value-partial correlations of the latent goals (trait + state) with the share of assigned work
skipped, per taught domain, and r(goal, value). Reads no target statistic. Usage (from model):
python3 diag/c1_goals_pp.py <seed>"""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import world as W
seed = int(sys.argv[1])
w = W.build(seed)
while w.day < W.SCHOOL_DAYS:
    W.school_day(w)
g = w.goal_trait + w.goal_state
out = {}
for name, j in (("MAP", W.MAP), ("WA", W.WA)):
    zs, ps, gv = [], [], []
    for d in W.TAUGHT:
        ok = w.assigned[:, d] > 0
        s = (w.skipped[:, d] / np.maximum(w.assigned[:, d], 1))[ok]; x = g[ok, d, j]; v = w.value[ok, d]
        r = np.corrcoef([x, s, v]); rxs, rxv, rsv = r[0, 1], r[0, 2], r[1, 2]
        zs.append(rxs); gv.append(rxv); ps.append((rxs - rxv * rsv) / np.sqrt((1 - rxv ** 2) * (1 - rsv ** 2)))
    out[name] = (np.mean(zs), np.mean(ps), np.mean(ps) / np.mean(zs), np.mean(gv))
for k, (z, p, ratio, gv) in out.items():
    print(seed, k, "r(goal, skip) %.3f  partial | value %.3f  ratio %.3f  r(goal, value) %.3f" % (z, p, ratio, gv))
