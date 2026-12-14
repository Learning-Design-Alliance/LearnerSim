"""Detection floor for approaches to learning on growth (ATL_GROWTH): does the statistic that measured it on
ECLS-K:2011 (grades 4 to 5 maths, +0.036 [+0.021, +0.051] SD per SD), read on simulated cohorts, move with the planted
ATL_G with its sign, and where does the release (ATL_G 0) already read?

    cd model && OMP_NUM_THREADS=1 python3 ../experiments/sel-atl-growth-floor/floor.py [--smoke]

Plan, verdicts and thresholds: preregistration.md (committed before the first full run). Simulation only.

Design. Per seed and arm, a world of N 1,500 on the release base plus ATL_GROWTH 1 at the arm's ATL_G, run 350 school
days. The same fixed maths form (form 2001, 60 items over all eight maths components, constructed response, the
fresh-item table) is sat at school day 170 (spring of the first grade: pre) and 350 (spring of the second: post), one
year apart with the summer between. Arms are not paired draw for draw: a different learning rate changes later draws.

The statistic is the study's ATL arm: an errors-in-variables regression of z(post) on z(pre), z(NR) and z(AtL), where
AtL is the teacher rating of approaches to learning, simulated as conscientiousness pi through error at the rating's
reliability (.653: AtL_obs = sqrt(.653) z(pi) + sqrt(.347) e), and NR is Numbers Reversed (working memory), capacity b
through error at .687. The controls are corrected (HIGH, the study's bracket end that works against its verdict): their
error variances (1 - reliability; for pre, 1 - its split-half Spearman-Brown reliability on the form) are taken off the
diagonal of the covariance; AtL, the focal score, is left uncorrected, as in the study. The coefficient is SD of post per
SD of AtL_obs. Intervals: class-cluster bootstrap within seed (1,000 draws), the seeds pooled.

Per-seed runs are written to out/runs/ as each ends (a restart skips them); out/floor.json holds the reads and verdicts.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent.parent / "model"
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

SEEDS = (0, 1, 2, 3)  # development seeds (fast_tier.SD_SEEDS)
ARMS = {"NULL": 0.0, "G05": 0.05, "G10": 0.10, "G20": 0.20, "NEG10": -0.10}
STUDY = dict(est=0.036, lo=0.021, hi=0.051)
REL_ATL, REL_NR = 0.653, 0.687
FORM, N_ITEMS, PRE, POST = 2001, 60, 170, 350
BOOT = 1000


def one_run(args):
    seed, g, n, pre_day, post_day, path = args
    path = Path(path)
    if path.exists():
        return json.loads(path.read_text())
    W.N_LEARNERS = n
    W.ATL_GROWTH, W.ATL_G = 1, g
    w = W.build(seed)
    comps = np.arange(W.comp(W.MATHS, 0), W.comp(W.MATHS, W.PER_DOMAIN - 1) + 1)
    scores = {}
    for day in range(post_day + 1):
        if day in (pre_day, post_day):
            y, _ = W.test_score(w, W.MATHS, n_items=N_ITEMS, form=FORM, comps=comps, raw=True)
            scores[day] = y
        if day < post_day:
            W.school_day(w)
    y0, y1 = scores[pre_day].astype(float), scores[post_day].astype(float)
    odd, even = y0[:, 1::2].mean(1), y0[:, ::2].mean(1)
    r = np.corrcoef(odd, even)[0, 1]
    out = {"seed": seed, "ATL_G": g, "pre": y0.mean(1).tolist(), "post": y1.mean(1).tolist(),
           "rel_pre": float(2 * r / (1 + r)), "pi": w.pi.tolist(), "b": w.b.tolist(), "cls": w.cls.tolist()}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out))
    return out


def z(v):
    return (v - v.mean()) / v.std()


def measures(run):
    """The simulated ratings (own stream per seed, the same for every arm of a seed)."""
    g = np.random.default_rng([run["seed"], 4471])
    n = len(run["pi"])
    atl = np.sqrt(REL_ATL) * z(np.array(run["pi"])) + np.sqrt(1 - REL_ATL) * g.standard_normal(n)
    nr = np.sqrt(REL_NR) * z(np.array(run["b"])) + np.sqrt(1 - REL_NR) * g.standard_normal(n)
    return z(atl), z(nr)


def eiv(post, pre, nr, atl, rel_pre):
    """Coefficient on atl: z(post) on z(pre), z(nr), z(atl), controls corrected for their error variance."""
    X = np.column_stack([z(pre), z(nr), z(atl)])
    y = z(post)
    S = np.cov(X, rowvar=False)
    S[0, 0] -= 1 - rel_pre
    S[1, 1] -= 1 - REL_NR
    sxy = np.array([np.cov(X[:, j], y)[0, 1] for j in range(3)])
    return float(np.linalg.solve(S, sxy)[2])


def stat(runs, rng=None):
    """The pooled statistic over seeds (each seed standardised within itself); with rng, a class-cluster bootstrap draw."""
    parts = []
    for r in runs:
        atl, nr = measures(r)
        cols = [np.array(r["post"]), np.array(r["pre"]), nr, atl]
        if rng is not None:
            cls = np.array(r["cls"])
            ids = np.unique(cls)
            pick = rng.choice(ids, size=len(ids))
            idx = np.concatenate([np.flatnonzero(cls == c) for c in pick])
            cols = [c[idx] for c in cols]
        parts.append([z(c) for c in cols] + [r["rel_pre"]])
    post, pre, nr, atl = (np.concatenate([p[j] for p in parts]) for j in range(4))
    return eiv(post, pre, nr, atl, float(np.mean([p[4] for p in parts])))


def read(runs, base=None, seed=7):
    est = stat(runs)
    rng = np.random.default_rng(seed)
    draws, ddraws = [], []
    for _ in range(BOOT):
        s = rng.integers(1 << 31)
        draws.append(stat(runs, np.random.default_rng(s)))
        if base is not None:  # the same classes drawn for the arm and NULL: a paired difference
            ddraws.append(draws[-1] - stat(base, np.random.default_rng(s)))
    out = {"est": est, "lo": float(np.quantile(draws, .025)), "hi": float(np.quantile(draws, .975))}
    if base is not None:
        out["diff"] = {"est": est - stat(base), "lo": float(np.quantile(ddraws, .025)), "hi": float(np.quantile(ddraws, .975))}
    return out


def run_all(arms, seeds, n, pre, post, workers, tag):
    jobs = [(s, g, n, pre, post, str(HERE / "out" / "runs" / f"{tag}-{name}-s{s}.json"))
            for name, g in arms.items() for s in seeds]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(one_run, jobs))
    by = {}
    for (s, g, *_), r in zip(jobs, res):
        name = [k for k, v in arms.items() if v == g][0]
        by.setdefault(name, []).append(r)
    return by


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="N 300, 2 seeds, days 40/80: code check only, nothing kept")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    if a.smoke:
        global BOOT
        BOOT = 50
        by = run_all({"NULL": 0.0, "G20": 0.2}, (0, 1), 300, 40, 80, a.workers, "smoke")
        print(read(by["G20"], by["NULL"]))
        for p in (HERE / "out" / "runs").glob("smoke-*"):
            p.unlink()
        return
    by = run_all(ARMS, SEEDS, 1500, PRE, POST, a.workers, "main")
    reads = {k: read(v, None if k == "NULL" else by["NULL"]) for k, v in by.items()}
    gs = np.array([ARMS[k] for k in ARMS])
    ys = np.array([reads[k]["est"] for k in ARMS])
    slope, icpt = np.polyfit(gs, ys, 1)
    g_cal = float((STUDY["est"] - icpt) / slope)
    rng_box = sorted([float((STUDY["lo"] - icpt) / slope), float((STUDY["hi"] - icpt) / slope)])
    cal = run_all({"CAL": round(g_cal, 4)}, SEEDS, 1500, PRE, POST, a.workers, "main")["CAL"]
    reads["CAL"] = read(cal, by["NULL"])
    reads["CAL"]["ATL_G"] = round(g_cal, 4)
    v = {
        "PLANT": ("ATL PLANT RECOVERED WITH ITS SIGN" if reads["G10"]["diff"]["lo"] > 0
                  else "ATL PLANT NOT RECOVERED AT ATL_G 0.10"),
        "NEG": ("NEGATIVE PLANT READ WITH ITS SIGN" if reads["NEG10"]["diff"]["hi"] < 0
                else "NEGATIVE PLANT NOT READ AT ATL_G -0.10"),
        "SLOPE": "THE STATISTIC RISES WITH ATL_G" if slope > 0 else "FLOOR FAIL: THE STATISTIC DOES NOT RISE WITH ATL_G",
        "RELEASE": ("RELEASE READS BELOW THE STUDY'S INTERVAL" if reads["NULL"]["hi"] < STUDY["lo"] else
                    "RELEASE READS ABOVE THE STUDY'S INTERVAL" if reads["NULL"]["lo"] > STUDY["hi"] else
                    "RELEASE NOT SEPARATED FROM THE STUDY'S INTERVAL"),
        "CAL": ("CALIBRATED PLANT READS IN THE STUDY'S INTERVAL" if STUDY["lo"] <= reads["CAL"]["est"] <= STUDY["hi"]
                else "CALIBRATED PLANT READS OUTSIDE THE STUDY'S INTERVAL"),
    }
    out = {"design": {"seeds": SEEDS, "arms": ARMS, "n": 1500, "form": FORM, "n_items": N_ITEMS, "pre": PRE,
                      "post": POST, "rel_atl": REL_ATL, "rel_nr": REL_NR, "boot": BOOT, "study": STUDY},
           "rel_pre": {k: [r["rel_pre"] for r in v] for k, v in by.items()},
           "reads": reads, "map": {"slope": float(slope), "intercept": float(icpt), "ATL_G_at_study": g_cal,
                                   "ATL_G_for_study_interval": rng_box}, "verdicts": v}
    (HERE / "out" / "floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({"reads": reads, "map": out["map"], "verdicts": v}, indent=1))


if __name__ == "__main__":
    main()
