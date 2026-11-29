"""Reviewer diagnostic (spent seeds only): which part of task-class growth moves P5_rich_pt?
Runs the main stream without harnesses; G_TASK does not touch the RNG, so psi0 and the grown psi share one world.
Variants at the end: grown psi; psi0 (G_TASK=0); psi0 + per-class mean growth (mean shift only);
psi0 + person-level growth with the mean removed (person part only)."""
import sys, os, time, json
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
sys.path.insert(0, str(layout.MODEL))
import numpy as np
import world as W
import patterns as P
seed = int(sys.argv[1])
t0 = time.time()
w = W.build(seed)
psi0 = w.psi.copy()
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:
        W.decay_to(w, W.calendar(day))
    W.school_day(w)
grown = w.psi.copy()
g = grown - psi0
out = {"seed": seed, "N": W.N_LEARNERS, "growth_mean": float(g.mean()), "growth_sd_person": float(g.mean(1).std()),
       "growth_sd_within_person": float((g - g.mean(1, keepdims=True)).std()),
       "corr_growth_classes": float(np.corrcoef(g.T).mean())}
variants = {"grown": grown, "psi0": psi0, "mean_shift_only": psi0 + g.mean(0, keepdims=True),
            "person_part_only": psi0 + g - g.mean(0, keepdims=True)}
for name, ps in variants.items():
    w.psi = ps.copy()
    st = [w.rng.bit_generator.state]
    res = P.p5_p6_rich(W.branch(w))
    out[name] = {k: round(float(v), 4) for k, v in res.items()}
out["secs"] = round(time.time() - t0)
print(json.dumps(out, indent=1))
