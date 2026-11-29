"""P8 Amendment 2 practice-equality check (change (3)), direct loop, spent seeds 0-9: Amendment 1's protocol (main-stream
world: build, SCHOOL_DAYS school days, summer decay at SUMMER_AT; N 1500; P8's harness OVERRIDE), with the amendment's
yoke. full_q0 records its schedule; space_off_q0y replays it. Read-only counters (a wrapper on world.attempt), no test
scored, no P8 value computed. Usage: traces/p8_amend2_pcheck.py <whole-model dir> <arm> <seed> <outdir>"""
import json, os, sys, time
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
WM, arm, seed, od = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
assert seed in range(10), "spent seeds 0-9 only"
sys.path.insert(0, WM); os.chdir(WM)
import rival_spacing_p8 as F
import rival_spacing_p8_amend2 as A
from pathlib import Path
cfg = {"full_q0": {"Q0": -50.0}, "space_off_q0y": {"SPACE_RULE": "none", "Q0": -50.0}}[arm]
os.environ["OVERRIDE"] = F.override(cfg)
import numpy as np
import world as W
assert W.Q0 == -50.0 and W.SPACE_RULE == ("none" if arm == "space_off_q0y" else "v7h")
t0 = time.time()
W.N_LEARNERS = 1500
rp = Path(od) / f"full_q0-{seed}.npz"
holder = A.hook(W, "record", None, seed) if arm == "full_q0" else A.hook(W, "replay", A.load_yoke(rp), seed)
w = W.build(seed)
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:
        W.decay_to(w, W.calendar(day))
    W.school_day(w)
assert holder["rng"].complete(W.SCHOOL_DAYS)
if arm == "full_q0":
    A.save_yoke(rp, holder["rng"].record())
c = holder["attempts"]
res = {"arm": arm, "seed": seed, "override": os.environ["OVERRIDE"], "maths_y1_mean": float(c[0].mean()),
       "maths_y2_mean": float(c[1].mean()), "maths_y2_quit_share": float(w.quit_day.sum() / max(w.prac_day.sum(), 1)),
       "maths_run_quit_share": float(w.quit_days[:, W.MATHS].sum() / max(w.prac_days[:, W.MATHS].sum(), 1)),
       "maths_y2_per_learner": c[1].tolist(), "assigned_all": w.assigned[:, list(W.TAUGHT)].sum(0).tolist(),
       "skipped_all": w.skipped[:, list(W.TAUGHT)].sum(0).tolist(), "wall_s": time.time() - t0}
json.dump(res, open(Path(od) / f"{arm}-{seed}.json", "w"))
print("ok", arm, seed, round(time.time() - t0))
