"""README §20 run (development seeds 0-2, N 1500). V8E_r_effort_pre's channels at the start of year 2: corr of each effort term with the maths pre-test. Usage: SEED N"""
import json, sys
seed, n = int(sys.argv[1]), int(sys.argv[2])
from pathlib import Path
M = str(Path(__file__).resolve().parents[3] / "model"); sys.path.insert(0, M)
import numpy as np
import world as W
W.N_LEARNERS = n
w = W.build(seed)
while w.day < W.SUMMER_AT:
    W.school_day(w)
W.decay_to(w, W.calendar(w.day))
pre = W.test_score(W.branch(w), W.MATHS)
idx = np.arange(n)
e1 = W.effort(W.branch(w), idx, W.MATHS)
e2 = W.effort(W.branch(w), idx, W.MATHS)
c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
st, en = w.state[idx], w.engage[idx]
rest = e1 - st - en
print(json.dumps({"seed": seed, "r_eff_pre": c(e1, pre), "r_state_pre": c(st, pre), "r_engage_pre": c(en, pre),
                  "r_rest_pre": c(rest, pre), "r_state_rest": c(st, rest), "r_engage_rest": c(en, rest),
                  "branch_diff_sd": float((e1 - e2).std()), "two_daily_sd": float(np.sqrt(2) * W.DAILY_SD),
                  "var_eff": float(e1.var()), "var_state": float(st.var()), "var_engage": float(en.var())}))
