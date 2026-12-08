"""README §21 run: SM_slope (patterns.stamina_stats' statistic) on a branch at a given day, under overrides.
Usage: sm_slope_check.py SEED N DAY REPS [NAME=value,...]. Development seeds only. Prints mean slope and its SE over
learners x REPS test sittings (each sitting a fresh branch: fresh items, fresh draws)."""
import json, os, sys
from pathlib import Path
seed, n, day, reps = map(int, sys.argv[1:5])
ov = sys.argv[5] if len(sys.argv) > 5 else ""
if ov:
    os.environ["OVERRIDE"] = ov
M = str(Path(__file__).resolve().parents[3] / "model"); sys.path.insert(0, M)
import numpy as np
import world as W
W.N_LEARNERS = n
w = W.build(seed)
while w.day < day:
    W.school_day(w)
x = (np.arange(40) - 19.5) / 10.0
sl = []
for r in range(reps):
    b = W.branch(w)
    b.rng = np.random.default_rng([seed, 4401, r])
    y, _ = W.test_score(b, W.MATHS, n_items=40, raw=True)
    y = y.astype(float)
    sl.append((y - y.mean(1, keepdims=True)) @ x / (x @ x))
sl = np.concatenate(sl)
print(json.dumps({"override": ov or "base", "seed": seed, "slope": float(sl.mean()),
                  "se": float(sl.std(ddof=1) / np.sqrt(len(sl)))}))
