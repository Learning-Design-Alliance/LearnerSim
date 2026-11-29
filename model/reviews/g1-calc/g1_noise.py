"""G1 reporting check: run the harness in-process (N = 500, seed 0; patterns.py untouched), capture the
inputs of v5b_patterns, then add independent reporting noise to the goal scores so their reliability is
`rel`, and recompute G1 / G4. Also tries goals read at the start of year 2 (lagged, as in prospective
studies). Writes nothing to out/ that survives (TAG tmp-g1noise; the JSON is deleted).

    cd model && python3 reviews/g1-calc/g1_noise.py
"""
import os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[2]
os.environ.setdefault("OVERRIDE", "N_LEARNERS=500")
os.environ["TAG"] = "tmp-g1noise"
sys.path.insert(0, str(HERE)); os.chdir(HERE)
import numpy as np
import patterns as P
import world as W

cap = {}
_v5b, _p3 = P.v5b_patterns, P.p3_far_transfer
def v5b(lg, w, pre, post):
    out = _v5b(lg, w, pre, post)
    m = (lg["domain"] == W.MATHS) & (lg["day"] >= W.SUMMER_AT)
    i = lg["learner"][m].astype(int)
    n = np.maximum(np.bincount(i, minlength=W.N_LEARNERS), 1)
    cap.update(g=W.goals(w, np.arange(W.N_LEARNERS), W.MATHS).copy(), post=post.copy(), pre=pre.copy(),
               harvest=np.bincount(i, weights=lg["behav"][m] == 3, minlength=W.N_LEARNERS) / n,
               skip=w.skipped[:, W.MATHS] / np.maximum(w.assigned[:, W.MATHS], 1), stats=out)
    return out
def p3(w):
    cap["g_start"] = W.goals(w, np.arange(W.N_LEARNERS), W.MATHS).copy()  # start of year 2
    return _p3(w)
P.v5b_patterns, P.p3_far_transfer = v5b, p3
sys.argv = ["patterns.py", "--seed", "0"]
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    P.main()
Path("out", f"patterns-{P.VERSION}-seed0.json").unlink(missing_ok=True)

c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
def stats(g):
    return {"G1_map": c(g[:, W.MAP], cap["post"]), "G1_pap": c(g[:, W.PAP], cap["post"]), "G1_pav": c(g[:, W.PAV], cap["post"]),
            "G4_skip": c(cap["skip"], cap["post"]), "G4_wa": c(g[:, W.WA], cap["harvest"]), "G4_map": c(g[:, W.MAP], cap["harvest"])}
def noisy(g, rel, rng):
    return g + rng.normal(size=g.shape) * g.std(0) * np.sqrt((1 - rel) / rel)

keys = ["G1_map", "G1_pap", "G1_pav", "G4_skip", "G4_wa", "G4_map"]
print("harness check (should equal):", {k: round(cap["stats"][k], 4) for k in keys})
print("goal SDs (map pap pav wa):", np.round(cap["g"].std(0), 3), " r(start,end goals):",
      [round(c(cap["g_start"][:, j], cap["g"][:, j]), 3) for j in range(4)])
print("r(goals_end, pre):", [round(c(cap["g"][:, j], cap["pre"]), 3) for j in range(4)])
rows = [("true, end of year (harness)", stats(cap["g"])), ("true, start of year 2 (lagged)", stats(cap["g_start"]))]
for rel in (0.85, 0.80, 0.75, 0.70):
    one = stats(noisy(cap["g"], rel, np.random.default_rng(0)))
    many = [stats(noisy(cap["g"], rel, np.random.default_rng(s))) for s in range(1, 201)]
    rows.append((f"rel {rel:.2f}, seed-0 draw", one))
    rows.append((f"rel {rel:.2f}, mean of 200 draws", {k: float(np.mean([m[k] for m in many])) for k in keys}))
    rows.append((f"rel {rel:.2f}, lagged, 200 draws", {k: float(np.mean([stats(noisy(cap["g_start"], rel, np.random.default_rng(s)))[k] for s in range(1, 201)])) for k in keys}))
print("| condition | " + " | ".join(keys) + " |")
for name, s in rows:
    print(f"| {name} | " + " | ".join(f"{s[k]:+.3f}" for k in keys) + " |")
