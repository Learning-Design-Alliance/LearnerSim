"""README §21 run: MF_longgap_drop and MF_longgap_vs_short (gap_carry.mf_gap_stats) on the maths log of a short run.
Usage: mf_run.py SPEC SEED N END. SPEC: base, noforget (KC_HALF 1e6), nomem (MEM_FAST = MEM_DUR = 0), both, nodecay (NO_DECAY 1),
nodecay_nomem, nodecay_nomem_nodisc (and SIM_MAX 0).
Development seeds only."""
import json, os, sys
from pathlib import Path
spec, seed, n, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
ov = {"base": "", "noforget": "KC_HALF=1000000.0", "nomem": "MEM_FAST=0.0,MEM_DUR=0.0",
      "both": "KC_HALF=1000000.0,MEM_FAST=0.0,MEM_DUR=0.0", "nodecay": "NO_DECAY=1",
      "nodecay_nomem": "NO_DECAY=1,MEM_FAST=0.0,MEM_DUR=0.0",
      "nodecay_nomem_nodisc": "NO_DECAY=1,MEM_FAST=0.0,MEM_DUR=0.0,SIM_MAX=0.0"}[spec]
if ov:
    os.environ["OVERRIDE"] = ov
M = str(Path(__file__).resolve().parents[3] / "model"); sys.path.insert(0, M)
import numpy as np
import world as W
import gap_carry as G
W.N_LEARNERS = n
w = W.build(seed)
while w.day < end:
    W.school_day(w)
lg = {k: np.concatenate(w.log[k]) for k in ("learner", "comp", "correct", "day")}
m = (lg["comp"] >= 0) & (lg["comp"] // W.PER_DOMAIN == W.MATHS) & (lg["day"] < W.SCHOOL_DAYS)
cal = np.array([W.calendar(int(d)) for d in range(int(lg["day"].max()) + 1)])[lg["day"][m]]
print(json.dumps({"spec": spec, "seed": seed, **G.mf_gap_stats(lg["learner"][m], lg["comp"][m], cal, lg["correct"][m])}))
