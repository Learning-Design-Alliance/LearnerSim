"""Each V1 default-off switch against the wrapper it was screened as (D0036, D0037). A check of the native code, not a
result: the numbers are the screens' own, read the same way.

CARRY (D0036). OVERRIDE COND_LEVEL=-1 (or +1), CARRY_KAPPA=0.5, CARRY_TAU=360, V8_ADOL=1, AGE_CYCLES=0, N 150, seeds 0
and 1; w.cond set to 0 on day 151 (before that day's update, as the wrapper did), and the same with w.cond held, and the
reference with COND_LEVEL 0. Standing = (mean of two 40-item grade-3 (day 150) or grade-4 (day 330) maths forms) minus
the reference, over the reference's true-score SD (sdA sqrt(rAB)). Persistence = mean over -1 and +1 of standing(330) /
standing(150) of the mover. The screen's wrapper read .405 (kappa .5, tau 360); passes within .01.

ABSENCE (D0037). ABSENT_DAYS on with each learner's absent days replaced by the screen's own draw (k days of 0-149,
stream 1_000_003 (seed + 1)), k in {10, 20}, N 150, seeds 0-5, V8_ADOL=1, AGE_CYCLES=0; plus the plain world.
Standing at day 150 as above; cost per day = minus the least-squares slope of seed-mean standing on k over {0, 10, 20},
in true-score SD. The screen's wrapper read .0037; passes within .001. Reported beside it, not checked: the native draw
(ABSENT_DAYS 20 over each school year, its own stream), as cost per absent day before the test.

    python3 checks/v1_switch_equivalence.py [--carry] [--absence]    # both by default; prints JSON, exit 1 on a miss
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"


def unit(kind, a, b, seed, n):
    """One world in a fresh interpreter: the day-150 and day-330 snapshots (and, for the native draw, days missed)."""
    import copy
    base = "N_LEARNERS=%d,V8_ADOL=1,AGE_CYCLES=0" % n
    if kind == "carry":
        d0, d1 = float(a), float(b)
        os.environ["OVERRIDE"] = base + (",COND_LEVEL=%g,CARRY_KAPPA=0.5,CARRY_TAU=360" % d0 if d0 else "")
    elif kind == "absence":
        k = int(a)
        os.environ["OVERRIDE"] = base + (",ABSENT_DAYS=%d" % k if k else "")
    else:  # native draw
        os.environ["OVERRIDE"] = base + ",ABSENT_DAYS=%d" % int(a)
    sys.path.insert(0, str(MODEL))
    os.chdir(MODEL)
    import world as W
    W.apply_overrides(vars(W))
    M = [W.comp(W.MATHS, q) for q in range(W.PER_DOMAIN)]
    w = W.build(seed)
    extra = {}
    if kind == "absence" and k:
        ar = np.random.default_rng(1_000_003 * (seed + 1))
        w.absent[:] = False
        for i in range(W.N_LEARNERS):
            w.absent[i, ar.choice(150, k, replace=False)] = True
    if kind == "native":
        extra["missed_before_150"] = float(w.absent[:, :150].sum(1).mean())
    snaps = {}
    while w.day < W.SCHOOL_DAYS:
        if kind == "carry" and w.day == 151:
            w.cond = d1
        W.school_day(w)
        if w.day in (150, 330):
            comps = M[:4] if w.day == 150 else M[4:]
            s = [W.test_score(copy.deepcopy(w), W.MATHS, n_items=40, form=9000 + 10 * (3 if w.day == 150 else 4) + f,
                              comps=comps) for f in (0, 1)]
            snaps[str(w.day)] = {"mA": float(s[0].mean()), "mB": float(s[1].mean()), "sdA": float(s[0].std()),
                                 "rAB": float(np.corrcoef(s[0], s[1])[0, 1])}
    snaps.update(extra)
    print(json.dumps(snaps))


def launch(job, n):
    out = subprocess.run([sys.executable, __file__, "--unit", *map(str, job), str(n)], capture_output=True, text=True,
                         check=True, env=dict(os.environ, OMP_NUM_THREADS="1")).stdout.strip().splitlines()[-1]
    return job, json.loads(out)


def standing(a, r, day):
    a, r = a[str(day)], r[str(day)]
    return ((a["mA"] + a["mB"]) / 2 - (r["mA"] + r["mB"]) / 2) / (r["sdA"] * math.sqrt(max(r["rAB"], 1e-6)))


def run_all(jobs, n):
    with ThreadPoolExecutor(int(os.environ.get("WORKERS", "4"))) as ex:
        return dict(ex.map(lambda j: launch(j, n), jobs))


def carry():
    seeds, n = (0, 1), 150
    combos = ((0.0, 0.0), (-1.0, -1.0), (1.0, 1.0), (-1.0, 0.0), (1.0, 0.0))
    R = run_all([("carry", a, b, s) for a, b in combos for s in seeds], n)
    st = {(a, b): {d: float(np.mean([standing(R[("carry", a, b, s)], R[("carry", 0.0, 0.0, s)], d) for s in seeds]))
                   for d in (150, 330)} for a, b in combos}
    p = float(np.mean([st[(a, 0.0)][330] / st[(a, 0.0)][150] for a in (-1.0, 1.0)]))
    x = [st[(d, d)][150] for d in (-1.0, 0.0, 1.0)]
    y = [st[(d, d)][330] for d in (-1.0, 0.0, 1.0)]
    res = {"n": n, "seeds": list(seeds), "persistence": p, "screen_value": 0.4052126386287088,
           "slope_330_on_150": float(np.polyfit(x, y, 1)[0]),
           "asymmetry_330": abs(st[(1.0, 1.0)][330]) - abs(st[(-1.0, -1.0)][330]),
           "standing": {f"{a:+.0f}->{b:+.0f}": v for (a, b), v in st.items()}}
    res["pass"] = abs(p - res["screen_value"]) <= 0.01
    return res


def absence():
    seeds, n, ks = tuple(range(6)), 150, (10, 20)
    R = run_all([("absence", k, 0, s) for k in (0, *ks) for s in seeds] + [("native", 20, 0, s) for s in seeds], n)
    y = [0.0] + [float(np.mean([standing(R[("absence", k, 0, s)], R[("absence", 0, 0, s)], 150) for s in seeds]))
                 for k in ks]
    c = -float(np.polyfit([0.0, *ks], y, 1)[0])
    nat = [standing(R[("native", 20, 0, s)], R[("absence", 0, 0, s)], 150) for s in seeds]
    miss = float(np.mean([R[("native", 20, 0, s)]["missed_before_150"] for s in seeds]))
    res = {"n": n, "seeds": list(seeds), "cost_per_day_true_sd": c, "screen_value": 0.0036721762467664845,
           "cost_per_day_state_sd": c * math.sqrt(0.91), "standing_day150_k0_10_20": y,
           "native_draw": {"absent_days_before_day150": miss, "standing_day150": float(np.mean(nat)),
                           "cost_per_day_true_sd": -float(np.mean(nat)) / miss}}
    res["pass"] = abs(c - res["screen_value"]) <= 0.001
    return res


def main() -> int:
    if sys.argv[1:2] == ["--unit"]:
        unit(*sys.argv[2:5], int(sys.argv[5]), int(sys.argv[6]))
        return 0
    which = [a for a in ("--carry", "--absence") if a in sys.argv] or ["--carry", "--absence"]
    out = {}
    if "--carry" in which:
        out["carry"] = carry()
    if "--absence" in which:
        out["absence"] = absence()
    print(json.dumps(out, indent=1))
    return 0 if all(v["pass"] for v in out.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
