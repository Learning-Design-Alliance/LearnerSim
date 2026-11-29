"""C1 task-class-rich-tasks, signature 4a: the form's person x task / (person x task x occasion + residual) variance
ratio in a crossed p x t x o design. The P5 task set (patterns.p5_p6_rich's 12 tasks, the same 400 learners) is scored at
day 300 and again 15 school days later (occasion 2), and the ratio is estimated from the p x t x o ANOVA (one rater
call per cell, so rater noise sits in the residual, as in Shavelson et al. 1993's combined component). A prediction of
the form at world defaults; reads no target statistic. Usage (from model):
python3 diag/c1_rich_occasion.py <seed> [day1 day2] (default 300 315). 20 Nov, seeds 0-2: var p x t 10.73 / 10.81 /
10.56, var p x t x o + e .198 / .207 / .206, ratio 54.2 / 52.3 / 51.4. Row 258: the source's occasions were May
and October, a summer apart, so the world analogue is days 170 and 205 (end of year 1, then 25 school days after the
summer at day 180): 43.1 / 40.3 / 39.9 on seeds 0-2; out/release/disclosures-draft.md section 13."""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import world as W
seed = int(sys.argv[1]); w = W.build(seed)
D1, D2 = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (300, 315)
rng = np.random.default_rng(7); idx = rng.choice(W.N_LEARNERS, 400, replace=False); tasks = []
for _ in range(12):
    d1, d2 = rng.choice(W.TAUGHT, 2, replace=False)
    comps = sorted(set(W.comp(d1, q) for q in rng.choice(8, 3, replace=False)) | set(W.comp(d2, q) for q in rng.choice(8, 2, replace=False)))
    tasks.append((comps, len(tasks), rng.normal(scale=0.4)))
def score():
    return np.column_stack([W.rich_score(w, idx, c, ctx, task_class=ctx % W.N_TASK_CLASSES) - dlt for c, ctx, dlt in tasks])
while w.day < D1:
    W.school_day(w)
S1 = score()
while w.day < D2:
    W.school_day(w)
S2 = score()
X = np.stack([S1, S2], 2)  # p x t x o
P, T, O = X.shape; g = X.mean()
mp, mt, mo = X.mean((1, 2)), X.mean((0, 2)), X.mean((0, 1))
mpt, mpo, mto = X.mean(2), X.mean(1), X.mean(0)
ss_pt = O * ((mpt - mp[:, None] - mt[None, :] + g) ** 2).sum()
ss_pto = ((X - mpt[:, :, None] - mpo[:, None, :] - mto[None, :, :] + mp[:, None, None] + mt[None, :, None] + mo[None, None, :] - g) ** 2).sum()
ms_pt = ss_pt / ((P - 1) * (T - 1)); ms_pto = ss_pto / ((P - 1) * (T - 1) * (O - 1))
v_pto = ms_pto; v_pt = (ms_pt - ms_pto) / O
print(seed, D1, D2, "var p x t %.4f  var p x t x o,e %.4f  ratio %.3f" % (v_pt, v_pto, v_pt / v_pto))
