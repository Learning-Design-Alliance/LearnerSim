"""
The precision sub-run (D0066): a second, larger world read only by BF1_context (with BF_ind and BF2_angle, from the
same regression), whose run-to-run noise is about a third of its spread across settings.

    OMP_NUM_THREADS=1 python3 precision_subrun.py --seed 0 [--learners 4500] [--out file.json]

Why a sub-run and not a larger main run. BF1_context is a regression coefficient on class means (60 classes of 25 at
1,500 learners), and its variance over seeds falls as 1 / learners (D0066 measured it at 500, 1,500 and 3,000). The
world's simulated days are the cost of a run, so a larger main run would multiply the cost of every statistic for one.
This module builds one world at --learners, runs it to the summer wave as explore_selfconcept.main does, and reads only
these statistics there, through the registered functions (explore_selfconcept.wave, stats and observed), never
restated; it stops at the wave, so it simulates half a year:

  BF1_context_sub, BF_ind_sub, BF2_angle_sub   year 1, observed self-concept, at the summer wave; the observation noise
                                               on explore_selfconcept's own stream (9910 + seed), so at the default
                                               learner count and the same seed BF1_context_sub is explore_selfconcept's
                                               year1.observed.BF1_context exactly (checks/test_precision_subrun.py)
  subrun_learners, subrun_classes              the sub-run's size

LD_high_paired is not read here: at the release base its variance over seeds did not fall with learners (500, 1,500,
3,000), its noise across fresh branch streams on one world is as large as across seeds and heavy-tailed, and even at
1 / learners its per-run ceiling would need about 46 times the learners to reach .85 (D0066).

Every main-run statistic is unchanged: the sub-run is a separate process with its own world, and it writes nothing a
main run reads. The estimands are the registered ones; only the sample is larger. OVERRIDE applies as in any run, so a
design point's settings reach the sub-run unchanged; --learners is set after OVERRIDE and wins over an N_LEARNERS in it.
Writes JSON (stdout, or --out); one world, so the run is restart-safe by relaunching it (it saves only at the end, and
at 4,500 learners it takes about a minute, far inside the 30-minute ceiling).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

import world as W

SUB_LEARNERS = 4500  # D0066: the smallest multiple of the 1,500-learner world that takes BF1_context's per-run ceiling
                     # to .85 or above (1 - seed share; 1 / learners measured); D0066 has the cost table and the rivals


def run(seed: int, learners: int = SUB_LEARNERS) -> dict:
    import explore_selfconcept as SC
    W.N_LEARNERS = learners
    w = W.build(seed)
    out = {"subrun_learners": int(W.N_LEARNERS), "subrun_classes": int(len(np.unique(w.cls)))}
    for day in range(W.SCHOOL_DAYS):
        if day == W.SUMMER_AT:
            tests, sc, cls = SC.wave(w)
            s = SC.stats(tests, SC.observed(sc, np.random.default_rng(9910 + seed)), cls)
            out.update({"BF1_context_sub": s["BF1_context"], "BF_ind_sub": s["BF_ind"], "BF2_angle_sub": s["BF2_angle"]})
            return out
        W.school_day(w)
    raise RuntimeError("the year ended before the summer wave")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--learners", type=int, default=SUB_LEARNERS)
    ap.add_argument("--out")
    a = ap.parse_args()
    t0 = time.time()
    r = run(a.seed, a.learners)
    r["seconds"] = time.time() - t0
    text = json.dumps(r, indent=1)
    if a.out:
        Path(a.out).write_text(text)
    else:
        print(text)


if __name__ == "__main__":
    sys.exit(main())
