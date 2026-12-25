#!/usr/bin/env python3
"""The norm of KNOWN_REF 3: three constants a skill, fitted to the release cohort's path by the rule of
preregistration.md section 2.

    cd model && OMP_NUM_THREADS=1 python3 ../experiments/fixed-reference/fit_norm.py path SEED [N]   # one release world, 360 school days
    ... fit_norm.py fit        # NORM_START, NORM_RISE, NORM_SUMMER from seeds 14, 15, 17, 18 at 1,500 learners; out/norm-fit.json
    ... fit_norm.py gap [N] [SEED]   # under the current OVERRIDE: a cohort's live ratio against world.py's stored norm,
                                     # over 360 school days and, after one new_cycle, 45 more

The path is r[d, k] = summed L over summed k_tilde at the start of school day d (0..360), with the switch off. Paths
are kept under cache/ (git ignores it). The first four paths were made by this code as a scratch file before the plan
was committed (the release only; no switch existed) and copied in; `path` makes the same file.

The fit: the four seeds' r averaged; for each skill, ordinary least squares on (1, d, -s[d]), s[d] = 1 for d > 180;
6 significant digits. Nothing else is tuned. Fit seeds are not counted anywhere in the study.
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE.parents[1] / "model"
CACHE, OUT = HERE / "cache", HERE / "out"
FIT_SEEDS, FIT_N = (14, 15, 17, 18), 1500


def world():
    os.chdir(MODEL)
    sys.path.insert(0, str(MODEL))
    import numpy as np
    import world as W
    return np, W


def path(seed, n):
    os.environ["OVERRIDE"] = ""
    np, W = world()
    W.N_LEARNERS = n
    w = W.build(seed)
    c, th = [], []
    for day in range(W.SCHOOL_DAYS + 1):
        c.append(w.limit().sum(0) / w.k_tilde.sum(0))
        th.append(w.theta.mean(0))
        if day < W.SCHOOL_DAYS:
            W.school_day(w)
    CACHE.mkdir(exist_ok=True)
    np.savez(CACHE / f"path-n{n}-s{seed}.npz", c=np.array(c), th=np.array(th), kt=w.k_tilde.mean(0))


def design(np, days=361):
    d = np.arange(float(days))
    return np.c_[np.ones(days), d, -(d > 180).astype(float)]


def sig6(x):
    return [float(f"{v:.6g}") for v in x]


def fit():
    import numpy as np
    r = np.mean([np.load(CACHE / f"path-n{FIT_N}-s{s}.npz")["c"] for s in FIT_SEEDS], 0)
    X = design(np)
    b = np.linalg.lstsq(X, r, rcond=None)[0]
    start, rise, summer = sig6(b[0]), sig6(b[1]), sig6(b[2])
    c = X @ np.array([start, rise, summer])
    res = {"rule": "preregistration.md section 2", "fit_seeds": list(FIT_SEEDS), "n": FIT_N,
           "NORM_START": start, "NORM_RISE": rise, "NORM_SUMMER": summer, "gap": {}}
    for f in sorted(CACHE.glob("path-*.npz")):
        g = np.load(f)["c"] / c - 1
        res["gap"][f.stem] = {"mean_abs": float(np.abs(g).mean()), "max_abs": float(np.abs(g).max()), "mean": float(g.mean()),
                              "mean_abs_by_subject": [float(np.abs(g[:, 8 * j:8 * j + 8]).mean()) for j in range(6)]}
        print(f.stem, {k: round(v, 4) if isinstance(v, float) else [round(x, 4) for x in v] for k, v in res["gap"][f.stem].items()})
    OUT.mkdir(exist_ok=True)
    (OUT / "norm-fit.json").write_text(json.dumps(res, indent=1) + "\n")
    for name in ("NORM_START", "NORM_RISE", "NORM_SUMMER"):
        print(f"{name} = ({', '.join(repr(v) for v in res[name])})")


def gap(n, seed):
    """Under the OVERRIDE in the environment (switch off or on): the live cohort ratio against the stored norm."""
    np, W = world()
    W.N_LEARNERS = n
    w = W.build(seed)
    g = []
    for day in range(W.SCHOOL_DAYS):
        g.append(w.limit().sum(0) / w.k_tilde.sum(0) / W.known_norm(w) - 1)
        W.school_day(w)
    g = np.array(g)
    W.start_adolescence(w, seed)
    W.new_cycle(w)
    g2 = []
    for day in range(45):
        g2.append(w.limit().sum(0) / w.k_tilde.sum(0) / W.known_norm(w) - 1)
        W.school_day(w)
    g2 = np.array(g2)
    res = {"override": os.environ.get("OVERRIDE", ""), "n": n, "seed": seed,
           "cycle0": {"mean_abs": float(np.abs(g).mean()), "max_abs": float(np.abs(g).max()), "mean": float(g.mean())},
           "cycle1_first_45_days": {"mean_abs": float(np.abs(g2).mean()), "max_abs": float(np.abs(g2).max()), "mean": float(g2.mean()),
                                    "day0_mean": float(g2[0].mean())}}
    print(json.dumps(res, indent=1))
    return res


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "path":
        path(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else FIT_N)
    elif what == "fit":
        fit()
    else:
        r = gap(int(sys.argv[2]) if len(sys.argv) > 2 else 500, int(sys.argv[3]) if len(sys.argv) > 3 else 14)
        f = OUT / "norm-fit.json"
        res = json.loads(f.read_text())
        res.setdefault("gap_runs", []).append(r)
        f.write_text(json.dumps(res, indent=1) + "\n")
