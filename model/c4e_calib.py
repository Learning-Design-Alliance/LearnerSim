"""
c4e calibration (stub): ES1 only, on spent seeds 0-4, full size, current base (harness switches are
patterns-only and do not touch ES1). Never computes C4 or any other held-out statistic: asserted on the keys.

  OVERRIDE="FRAG=1,FRAG_H=0.2" OMP_NUM_THREADS=1 python3 c4e_calib.py --seed 0
"""
from __future__ import annotations

import argparse
import json
import os

ap = argparse.ArgumentParser()
ap.add_argument("--seed", type=int, required=True)
args = ap.parse_args()
assert args.seed in (0, 1, 2, 3, 4), "spent seeds 0-4 only"

import world as W  # noqa: E402
import patterns as P  # noqa: E402

w = W.build(args.seed)
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:  # as patterns.main: same-form tests around the break, then the year-2 pre-test
        W.test_score(w, W.MATHS, form=1301)
        W.decay_to(w, W.calendar(day))
        W.test_score(w, W.MATHS, form=1301)
        pre = W.test_score(w, W.MATHS)
    W.school_day(w)
r = P.es1_pairs(w, pre)
assert all(k.startswith(("ES1_", "ES2_", "ES3_")) for k in r), "calibration computes ES rows only"
os.makedirs("reviews/c4e-calc", exist_ok=True)
tag = os.environ.get("OVERRIDE", "").replace(",", "-").replace("=", "") or "base"
with open(f"reviews/c4e-calc/{tag}-seed{args.seed}.json", "w") as fh:
    json.dump(r, fh, indent=1)
print(tag, args.seed, round(r["ES1_gap"], 3))
