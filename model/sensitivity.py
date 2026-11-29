"""
Sensitivity map in the wind tunnel (exploration, seed 0, N = 500): each tunable constant of world.py is
moved to 0.5x and 1.5x in turn. For every failing pattern, which constants move its statistics toward
the band beyond seed noise (twice the between-seed SD of the N = 500 base, seeds 0-4), and what each
move costs among carried patterns. Only statistics safe in the wind tunnel (out/WINDTUNNEL.md) are read.

    python3 sensitivity.py jobs > jobs.sh     # the run list
    python3 sensitivity.py report             # out/SENSITIVITY.md

Morris elementary effects (the replacement for the two-point map when a constant screen is next run;
Santner, Williams & Notz, 2014 draft, §7.3; Morris 1991; tours spread as Campolongo et al. 2007). Behind --morris:

    python3 sensitivity.py jobs --morris [--r 4] > jobs.sh   # r tours of (d + 1) runs; out/morris-design.json
    python3 sensitivity.py report --morris                   # out/SENSITIVITY-MORRIS.md
    python3 sensitivity.py selftest --morris                 # the toy check (traces/morris_toy.md); no runs

Each constant moves on a p = 4 level grid over its log-multiplier box (0.5-1.5x, capped at UPPER), step
Delta = p / (2 (p - 1)) of the box. A tour changes one constant at a time from a random base point; the elementary
effect is the change in a statistic over Delta. Our addition (review item 2): every run of a tour uses **one seed**
(tour t on seed t), so a tour's differences share their random numbers and much of the seed noise cancels. Read per
statistic: mu* (mean |EE|) and sigma (SD of EE), both in base seed SDs: small mu* and sigma is inert, large mu* with
small sigma is linear, large sigma is nonlinear or interacting. Global where the map is local; the jobs are not
started by this file.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

import numpy as np

import consolidate as C
import patterns as P
import targets as T
import world as W

OUT = Path(__file__).with_name("out")
SKIP_PREFIX = ("N_", "USE_", "SC_", "RESP_", "APT_", "LAB_", "ONSET", "OPT", "TEST_")
SKIP = {"CLASS_SIZE", "PER_DOMAIN", "K", "ITEMS_PER_COMP", "SCHOOL_DAYS", "SUMMER_AT", "SUMMER_DAYS", "DAYS_PER_COMP",
        "MATHS", "SCIENCE", "VERBAL", "HISTORY", "CHESS", "TYPING", "TWO_STORE", "SPACE_RULE", "RIVAL", "MS_CLASSES",
        "CONS", "MS_W", "S_RESP", "CASCADE", "SP_FAIL"}
FACTORS = (0.5, 1.5)
# Natural upper limits: thresholds on a share of the limit, a spectral radius that must stay below 1, a
# daily decay, fractions and a probability. A move is capped here rather than taken into a degenerate
# regime (the first map took HELP_DECAY to 1.05, where helplessness never decays).
UPPER = {"AUTOMATED": 0.95, "CHUNK_LEVEL": 0.95, "C_COUPLING": 0.95, "HELP_DECAY": 0.95, "CUE_EVERY": 1.0,
         "HINT_GEN": 1.0, "MIS_PREV": 1.0,
         # shares and fractions (2026-11-02, for study pd's wider box; every earlier design stayed below them)
         "MC_SHARE": 0.95, "TRAP_SHARE": 0.95, "FLOOR_FRAC": 0.95, "HELP_PROP": 0.95, "FAM_REC": 0.95}


def moved(n, f):
    return min(getattr(W, n) * f, UPPER.get(n, float("inf")))


def constants():
    return [n for n in dir(W) if n.isupper() and isinstance(getattr(W, n), float) and getattr(W, n) != 0.0
            and n not in SKIP and not n.startswith(SKIP_PREFIX)]


def jobs():
    for n in constants():
        for f in FACTORS:
            v = moved(n, f)
            tag = f"sens-{n}-{f}"
            print(f"OVERRIDE=N_LEARNERS=500,{n}={v!r} TAG={tag} OMP_NUM_THREADS=1 python3 patterns.py --seed 0 > out/consolidate/{tag}.log 2>&1")


def safe_stats():
    text = (OUT / f"WINDTUNNEL{os.environ.get('WT_SFX', '')}.md").read_text()
    return {m.group(1) for m in re.finditer(r"^\| (\S+) \|[^\n]*\*\*safe\*\*", text, re.M)}


def load(tag, s):
    p = OUT / f"patterns-v7k-ee-{tag}-seed{s}.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text())
    return d.get("stats", d)


def report():
    safe = safe_stats()
    base = [load("wt500-base", s) for s in range(5)]
    bands = {k: v for k, v in T.bands().items() if k in safe}
    mean = {k: np.mean([b[k] for b in base]) for k in bands}
    sd = {k: np.std([b[k] for b in base], ddof=1) for k in bands}
    def dist(k, x):  # distance outside the band (0 inside)
        lo, hi = bands[k]
        return max(lo - x, 0.0, x - hi)
    failing = [k for k in bands if dist(k, mean[k]) > 0]
    passing = [k for k in bands if dist(k, mean[k]) == 0]
    moves = {k: [] for k in failing}
    costs = {}
    for n in constants():
        for f in FACTORS:
            st = load(f"sens-{n}-{f}", 0)
            if st is None:
                continue
            broke = [k for k in passing if k in st and dist(k, st[k]) > 0 and abs(st[k] - mean[k]) > 2 * sd[k]]
            costs[(n, f)] = broke
            for k in failing:
                if k not in st or sd[k] == 0:
                    continue
                gain = dist(k, mean[k]) - dist(k, st[k])
                if gain > 2 * sd[k]:
                    moves[k].append((n, f, st[k], dist(k, st[k]) == 0, len(broke)))
    lines = ["# Sensitivity map (wind tunnel: N = 500, seed 0, each constant at 0.5x and 1.5x)", "",
             "For each failing statistic (base mean over N = 500 seeds 0–4 outside its band), the constants whose move brings it "
             "toward the band by more than twice the base's seed SD. *Enters* marks moves that put it inside. *Costs* counts "
             "passing statistics pushed out of band beyond noise by the same move. Exploration only: seed 0, one constant at a time.", ""]
    for k in sorted(failing, key=lambda k: -len(moves[k])):
        lo, hi = bands[k]
        ms = sorted(moves[k], key=lambda m: (not m[3], m[4]))
        lines.append(f"**{k}** (base {mean[k]:+.3f}, band {lo} to {hi}): "
                     + (", ".join(f"{n}×{f} → {x:+.3f}{' (enters)' if inside else ''} [costs {c}]" for n, f, x, inside, c in ms[:8]) or "nothing moves it"))
        lines.append("")
    (OUT / "SENSITIVITY.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:40]))


# ------------------------------------------------------------------------------------------------ Morris
MORRIS_P = 4
MORRIS_SEED = 20261105


def morris_tours(d: int, r: int, rng, p: int = MORRIS_P, pool: int = 10):
    """r one-at-a-time tours in [0, 1]^d on a p-level grid: each (d + 1) x d points plus the order of the inputs
    changed and the sign of each step. Drawn from r * pool random tours, keeping r that are spread apart (greedy
    on the summed distance between tours, Campolongo et al. 2007)."""
    delta = p / (2 * (p - 1))
    levels = np.arange(p) / (p - 1)
    cand = []
    for _ in range(r * pool):
        x = rng.choice(levels[levels + delta <= 1 + 1e-12], size=d)  # base point from which +delta stays in [0, 1]
        order = rng.permutation(d)
        sign = rng.choice([-1, 1], size=d)
        start = np.where(sign < 0, x + delta, x)  # a down-step starts delta higher
        pts = [start.copy()]
        cur = start.copy()
        for j in order:
            cur = cur.copy()
            cur[j] += sign[j] * delta
            pts.append(cur)
        cand.append((np.array(pts), order, sign))
    P = np.vstack([c[0] for c in cand])  # every candidate point; tour i owns rows i (d + 1) .. (i + 1)(d + 1)
    sq = (P ** 2).sum(1)
    m = d + 1
    D = np.zeros((len(cand), len(cand)))
    for i in range(len(cand)):  # summed point-to-point distance between tours, one GEMM block per tour
        blk = np.sqrt(np.maximum(sq[i * m:(i + 1) * m, None] + sq[None, :] - 2 * P[i * m:(i + 1) * m] @ P.T, 0))
        D[i] = blk.reshape(m, len(cand), m).sum((0, 2))
    np.fill_diagonal(D, 0.0)
    chosen = [int(np.argmax(D.sum(1)))]
    while len(chosen) < r:
        rest = [i for i in range(len(cand)) if i not in chosen]
        chosen.append(max(rest, key=lambda i: D[i, chosen].sum()))
    return [cand[i] for i in chosen], delta


def elementary_effects(tours, ys, delta):
    """ys[t] is a statistic along tour t ((d + 1) values, NaN allowed). Returns EE as an (r, d) array, inputs in
    their own order."""
    d = len(tours[0][1])
    ee = np.full((len(tours), d), np.nan)
    for t, ((pts, order, sign), y) in enumerate(zip(tours, ys)):
        for step, j in enumerate(order):
            ee[t, j] = (y[step + 1] - y[step]) / (sign[j] * delta)
    return ee


def morris_summary(ee):
    """(mu, mu*, sigma) per input over tours."""
    return np.nanmean(ee, 0), np.nanmean(np.abs(ee), 0), np.nanstd(ee, 0, ddof=1)


def morris_box():
    """Each constant's log-multiplier interval: 0.5x to 1.5x of its value, capped at its natural limit (UPPER)."""
    names = constants()
    lo = np.log(np.full(len(names), FACTORS[0]))
    hi = np.log(np.array([min(FACTORS[1], UPPER[n] / getattr(W, n)) if n in UPPER and getattr(W, n) > 0 else FACTORS[1]
                          for n in names]))
    return names, lo, hi


def morris_jobs(r: int = 4):
    names, lo, hi = morris_box()
    tours, delta = morris_tours(len(names), r, np.random.default_rng(MORRIS_SEED))
    mult = [np.exp(lo + (hi - lo) * pts) for pts, _, _ in tours]
    (OUT / "morris-design.json").write_text(json.dumps({
        "params": names, "r": r, "p": MORRIS_P, "delta": delta, "seed": MORRIS_SEED, "lo": lo.tolist(), "hi": hi.tolist(),
        "tours": [{"order": o.tolist(), "sign": sg.tolist(), "mult": m.tolist()} for (_, o, sg), m in zip(tours, mult)]}) + "\n")
    for t, m in enumerate(mult):
        for j, row in enumerate(m):
            ov = ",".join(f"{n}={float(getattr(W, n) * v)!r}" for n, v in zip(names, row))
            tag = f"morris-t{t}-{j:03d}"
            print(f"OVERRIDE=N_LEARNERS=500,{ov} TAG={tag} OMP_NUM_THREADS=1 python3 patterns.py --seed {t} "
                  f"> out/consolidate/{tag}.log 2>&1")


def morris_report():
    spec = json.loads((OUT / "morris-design.json").read_text())
    tours = [(None, np.array(t["order"]), np.array(t["sign"])) for t in spec["tours"]]
    safe = safe_stats()
    base = [load("wt500-base", s) for s in range(5)]
    sd = {k: float(np.std([b[k] for b in base], ddof=1)) for k in T.bands() if k in safe}
    runs = [[load(f"morris-t{t}-{j:03d}", t) for j in range(len(spec["params"]) + 1)] for t in range(spec["r"])]
    lines = [f"# Morris elementary effects (wind tunnel: N = 500; {spec['r']} tours of {len(spec['params']) + 1} runs, "
             f"tour t on seed t; p = {spec['p']}, Delta = {spec['delta']:.3f} of each log box)", "",
             "Per safe statistic, the constants with the largest mu* (mean |elementary effect|), in base seed SDs per Delta, "
             "with sigma beside it. Exploration only.", ""]
    for k in sorted(sd):
        if sd[k] == 0:
            continue
        ys = [np.array([r[k] if r is not None and k in r else np.nan for r in tour], float) for tour in runs]
        mu, mus, sig = morris_summary(elementary_effects(tours, ys, spec["delta"]) / sd[k])
        top = np.argsort(-np.nan_to_num(mus))[:6]
        lines.append(f"**{k}**: " + ", ".join(f"{spec['params'][i]} mu* {mus[i]:.1f} sigma {sig[i]:.1f}" for i in top))
        lines.append("")
    (OUT / "SENSITIVITY-MORRIS.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:40]))


def morris_selftest():
    """Toy check (traces/morris_toy.md): f = 4 x1 + 6 x2² + 6 x3 x4 + 2 sin(2 pi x7), x5 and x6 inert, on [0, 1]^7.
    x7 is reported, not checked: on the p = 4 grid with Delta = 2/3 a period-1 sine gives the same secant from both
    admissible starts, so Morris reads it as linear (sigma 0), a known grid blind spot."""
    f = lambda x: 4 * x[:, 0] + 6 * x[:, 1] ** 2 + 6 * x[:, 2] * x[:, 3] + 2 * np.sin(2 * np.pi * x[:, 6])
    tours, delta = morris_tours(7, 20, np.random.default_rng(MORRIS_SEED))
    ys = [f(pts) for pts, _, _ in tours]
    mu, mus, sig = morris_summary(elementary_effects(tours, ys, delta))
    rng = np.random.default_rng(1)  # common random numbers: one offset per tour, shared by its runs
    ys_crn = [y + rng.normal(0, 5.0) for y in ys]
    _, mus_c, sig_c = morris_summary(elementary_effects(tours, ys_crn, delta))
    ys_ind = [y + rng.normal(0, 0.3, len(y)) for y in ys]  # independent noise per run, for contrast
    _, mus_i, _ = morris_summary(elementary_effects(tours, ys_ind, delta))
    checks = {
        "x1 linear: mu* = 4 and sigma = 0": abs(mus[0] - 4) < 1e-9 and sig[0] < 1e-9,
        "x2 nonlinear: sigma > 0.2 mu*": sig[1] > 0.2 * mus[1],
        "x3, x4 interacting: sigma > 0.3 mu*": sig[2] > 0.3 * mus[2] and sig[3] > 0.3 * mus[3],
        "x5, x6 inert: mu* = 0": mus[4] < 1e-12 and mus[5] < 1e-12,
        "active inputs all rank above the inert ones": min(mus[:4]) > max(mus[4:6]),
        "a per-tour offset (shared seed) cancels exactly": np.allclose(mus_c, mus) and np.allclose(sig_c, sig),
        "independent per-run noise (sd .3) does not cancel: inert mu* > 0": min(mus_i[4:6]) > 0.1,
    }
    print("input  mu      mu*     sigma   mu*(indep. noise)")
    for i in range(7):
        print(f"x{i + 1}    {mu[i]:+.3f}  {mus[i]:.3f}   {sig[i]:.3f}   {mus_i[i]:.3f}")
    for c, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {c}")
    return all(checks.values())


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--morris" in args:
        r = int(args[args.index("--r") + 1]) if "--r" in args else 4
        ok = {"jobs": lambda: morris_jobs(r), "report": morris_report, "selftest": morris_selftest}[args[0]]()
        sys.exit(0 if ok is not False else 1)
    {"jobs": jobs, "report": report}[args[0]]()
