"""
History matching at rig 2, the scale model (the full model at N = 500, PLAYBOOK §5d; called 'the wind tunnel' before the rig ladder of 4 Nov, so older discovery-ledger entries carry source 'wind-tunnel'): is any setting of the influential constants compatible with the
patterns, or is a failure structural? (Craig et al. 1997; Vernon, Goldstein & Bower 2010.)

1. params:  for each failing statistic, the constant that moved it furthest toward its band (beyond twice
            seed noise); then constants by how far they moved all safe banded statistics, to 20 in all.
            Written to out/history-params.json, fixed before the design runs.
2. design:  a Latin hypercube over multipliers 0.5-1.5 of those constants, capped at sensitivity.UPPER (seed
            0, N = 500), plus uniform points held out to test the emulators. Prints the job list; the design
            is out/history-design.json. From (Santner, Williams & Notz, 2014 draft, §5.4) the hypercube
            is maximin: the best of HM_LHD_K (1000) random LHDs by smallest pairwise distance, from a fixed
            generator seed. HM_DESIGN=random reproduces the pre-random design byte for byte, and a wave
            whose round-1 design exists keeps its kind (traces/maximin_lhd_check.md).
3. report:  per statistic, an emulator (ridge regression on the multipliers, their squares and pairwise
            products), its R² on the held-out points, and the implausibility I = distance outside the band /
            sqrt(emulator error var + seed var) over 200,000 sampled settings. A statistic with no setting
            at I <= 3 is out of reach of these constants: a structural failure, not a tuning one. Also
            reported: the share of settings compatible with all currently passing statistics at once, and
            with each failing one added. Writes out/HISTORY.md.

Gate before anything is read from it: held-out R² >= .7 for most failing statistics. A statistic below
.7 is reported but its reachability is not trusted.

Exploration only (seed 0). A setting found here is a hypothesis for a registered test on seeds 1-8.

    python3 history.py params
    python3 history.py design 300 60 > jobs.sh
    python3 history.py report
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np

import patterns as P
import sensitivity as S
import targets as T
import world as W

OUT = Path(__file__).with_name("out")
LO, HI = 0.5, 1.5
TOP = 20
SAMPLES = 200_000
CUT = 3.0
FLOOR = 0.0025  # smallest region a round samples: 500 of the 200,000 candidates


STUDY = os.environ.get("HM_STUDY", "")  # a named study keeps its own params, designs, runs and reports
SFX = f"-{STUDY}" if STUDY else ""
BASE_TAG = os.environ.get("HM_BASE", "wt500-base")  # rounds 1-2 ran before FIX_GUESS_FLOOR: HM_BASE=wt500-base-prefix
EXTRA_OV = os.environ.get("HM_OV", "")  # switches every design run carries (e.g. the deciding harnesses)
# PROCESS "History matching protocol" (2026-11-01): each design point runs on every seed in HM_SEEDS (default "0", the
# pre-protocol single seed); statistics are seed means and the seed-variance term shrinks by the number of seeds.
SEEDS = [int(x) for x in os.environ.get("HM_SEEDS", "0").split(",")]
# Registered calibration/test split: statistics named in the split's "test" list are never targeted (not in the
# implausibility, the compatibility search or the refocus region); they are reported as held out.
SPLIT = json.loads(Path(os.environ["HM_SPLIT"]).read_text()) if os.environ.get("HM_SPLIT") else {"test": []}


def base_stats():
    base = [S.load(BASE_TAG, s) for s in range(5)]
    bands = {k: v for k, v in T.bands().items() if k in S.safe_stats() and k not in SPLIT["test"]}
    mean = {k: float(np.mean([b[k] for b in base])) for k in bands}
    sd = {k: float(np.std([b[k] for b in base], ddof=1)) for k in bands}
    return bands, mean, sd


def dist(band, x):
    lo, hi = band
    return np.maximum(np.maximum(lo - x, 0.0), x - hi)


def params():
    bands, mean, sd = base_stats()
    score, gain = {}, {}
    failing = [k for k in bands if dist(bands[k], mean[k]) > 0 and sd[k] > 0]
    for n in S.constants():
        runs = [S.load(f"sens-{n}-{f}", 0) for f in S.FACTORS]
        if any(r is None for r in runs):
            continue
        score[n] = sum(abs(r[k] - mean[k]) / sd[k] for r in runs for k in bands if k in r and sd[k] > 0
                       and np.isfinite(r[k]))
        for k in failing:  # how far, in seed SDs, its better move brings k toward the band
            g = max((dist(bands[k], mean[k]) - dist(bands[k], r[k])) / sd[k] for r in runs
                    if k in r and np.isfinite(r[k]))
            gain[(n, k)] = g
    # each failing statistic's best mover beyond noise first (largest gains first), then overall influence
    best = sorted(((max(score, key=lambda n: gain.get((n, k), -np.inf)), k) for k in failing),
                  key=lambda nk: -gain[nk])
    top = []
    for n, k in best:
        if gain[(n, k)] > 2 and n not in top and len(top) < TOP:
            top.append(n)
    top += [n for n in sorted(score, key=lambda n: -score[n]) if n not in top][:TOP - len(top)]
    out = {"params": top, "base": {n: base_value(n) for n in top}, "score": {n: score[n] for n in top},
           "movers": {k: n for n, k in best if gain[(n, k)] > 2}, "ranked": len(score)}
    (OUT / f"history-params{SFX}.json").write_text(json.dumps(out, indent=1) + "\n")
    print("\n".join(f"{n:<16} {score[n]:8.1f}" for n in top))


def base_value(name: str) -> float:
    """A constant's current value; "open_tasks.GEN_B" names a constant of another module."""
    if "." in name:
        import importlib
        mod, attr = name.split(".", 1)
        return getattr(importlib.import_module(mod), attr)
    return getattr(W, name)


def set_params(names: list[str]):
    """Fix a study's constants by hand (the identity test), instead of ranking them with `params`."""
    (OUT / f"history-params{SFX}.json").write_text(json.dumps({"params": names, "base": {n: base_value(n) for n in names},
                                                                "chosen_by": "hand"}, indent=1) + "\n")


def box(names):
    """The study's box: (lowest multipliers, highest multipliers before natural limits, log-uniform?). A study whose
    params file has no "box" uses LO-HI, sampled uniformly in the multiplier (every study before pd). A "box" entry
    {"lo", "hi", "log", "keep": {name: [lo, hi]}} sets its own bounds, with exceptions per constant (study pd)."""
    spec = json.loads((OUT / f"history-params{SFX}.json").read_text())
    b = spec.get("box")
    if not b:
        return np.full(len(names), LO), np.full(len(names), HI), False
    keep = b.get("keep", {})
    return (np.array([keep.get(n, [b["lo"], b["hi"]])[0] for n in names], float),
            np.array([keep.get(n, [b["lo"], b["hi"]])[1] for n in names], float), bool(b.get("log")))


def box_text(names):
    lo, hi, log = box(names)
    if not log and np.all(lo == LO) and np.all(hi == HI):
        return "0.5–1.5×"
    spec = json.loads((OUT / f"history-params{SFX}.json").read_text())["box"]
    keep = "; " + ", ".join(f"{n} {a:g}–{b:g}×" for n, (a, b) in spec.get("keep", {}).items()) if spec.get("keep") else ""
    return f"{spec['lo']:.3g}–{spec['hi']:g}×{' log-uniform' if log else ''}{keep}"


def in_box(lo, hi, u, log):
    """Points u in [0, 1)^d mapped into the box."""
    return np.exp(np.log(lo) + (np.log(hi) - np.log(lo)) * u) if log else lo + (hi - lo) * u


def upper(names, base):
    """Each constant's highest multiplier: the box's, or less where it would cross a natural limit."""
    hi = box(names)[1]
    return np.array([min(h, S.UPPER[n] / base[n]) if n in S.UPPER and base[n] > 0 else h for n, h in zip(names, hi)])


DESIGN_SEED = 20261031
LHD_K = int(os.environ.get("HM_LHD_K", "1000"))  # random LHDs drawn for the maximin choice


def random_lhd(rng, n: int, d: int) -> np.ndarray:
    """One random Latin hypercube in [0, 1)^d: a permutation per column, jittered within its cell. Exactly the draw
    every design before used (same calls on the generator, in the same order)."""
    return (np.argsort(rng.random((d, n)), axis=1).T + rng.random((n, d))) / n


def min_dist(u: np.ndarray) -> tuple[float, int]:
    """(smallest pairwise Euclidean distance, number of pairs at it): the maximin criterion with the Morris-Mitchell
    tie-break (fewer pairs at the minimum is better; Santner et al. 2014 draft, §5.4)."""
    g = u @ u.T
    sq = np.diag(g)
    d2 = sq[:, None] + sq[None, :] - 2 * g
    iu = np.triu_indices(len(u), 1)
    v = np.sqrt(np.maximum(d2[iu], 0.0))
    m = float(v.min())
    return m, int(np.sum(v <= m * (1 + 1e-9)))


def maximin_lhd(rng, n: int, d: int, k: int = LHD_K) -> tuple[np.ndarray, dict]:
    """The best of k random Latin hypercubes by the maximin criterion, in the unit cube (the box's own coordinates:
    the log-multiplier scale for a log box, the multiplier scale otherwise, each constant's range scaled to 1).
    Seeded through rng, so a design is reproduced exactly from its seed and k."""
    best, crit = None, None
    for _ in range(k):
        u = random_lhd(rng, n, d)
        m, c = min_dist(u)
        if crit is None or (m, -c) > crit:
            best, crit = u, (m, -c)
    ref = float(np.median([min_dist(random_lhd(np.random.default_rng([DESIGN_SEED, 7, i]), n, d))[0] for i in range(20)]))
    return best, {"kind": "maximin", "seed": DESIGN_SEED, "k": k, "min_dist": crit[0], "pairs_at_min": -crit[1],
                  "median_random_min_dist": ref}


def design_kind() -> str:
    """: new waves draw a maximin LHD; HM_DESIGN=random reproduces the pre-random design exactly. A
    wave whose round-1 design already exists keeps the kind it was drawn with (a design is never redrawn mid-wave):
    a file with no "design" entry is a random one."""
    asked = os.environ.get("HM_DESIGN")
    assert asked in (None, "maximin", "random"), f"HM_DESIGN={asked}: use maximin or random"
    f = design_file(1)
    if f.exists():
        had = json.loads(f.read_text()).get("design", {}).get("kind", "random")
        assert asked in (None, had), (f"{f.name} was drawn as a {had} design; HM_DESIGN={asked} would redraw a wave's "
                                      f"fixed design (change between waves, never during one)")
        return had
    return asked or "maximin"


def design(n_fit: int, n_val: int):
    """n_fit Latin-hypercube points to fit the emulators, then n_val uniform points held out to test them. Maximin
    (best of HM_LHD_K random LHDs) by default from; HM_DESIGN=random is the pre-random LHD."""
    spec = json.loads((OUT / f"history-params{SFX}.json").read_text())
    names, base = spec["params"], spec["base"]
    kind = design_kind()
    rng = np.random.default_rng(DESIGN_SEED)
    d = len(names)
    if kind == "random":
        u, meta = random_lhd(rng, n_fit, d), None
    else:
        u, meta = maximin_lhd(rng, n_fit, d)
    u = np.vstack([u, rng.random((n_val, d))])
    hi = upper(names, base)
    lo, _, log = box(names)
    mult = in_box(lo, hi, u, log)
    rec = {"params": names, "n_fit": n_fit, "hi": hi.tolist(), "mult": mult.tolist()}
    if meta:
        rec["design"] = meta
    design_file(1).write_text(json.dumps(rec) + "\n")
    for i in range(n_fit + n_val):
        ov = ",".join(f"{n}={float(base[n] * mult[i, j])!r}" for j, n in enumerate(names))
        tag = run_tag(1, i)
        for sd_ in SEEDS:
            print(f"OVERRIDE=N_LEARNERS=500,{EXTRA_OV + ',' if EXTRA_OV else ''}{ov} TAG={tag} OMP_NUM_THREADS=1 python3 patterns.py "
                  f"--seed {sd_} > out/consolidate/{tag}-{sd_}.log 2>&1")


def features(m):
    x = np.log(m)
    n, d = x.shape
    iu = np.triu_indices(d, 1)
    return np.hstack([np.ones((n, 1)), x, x ** 2, (x[:, :, None] * x[:, None, :])[:, iu[0], iu[1]]])


def ridge(F, y, lam):
    A = F.T @ F + lam * np.eye(F.shape[1])
    A[0, 0] -= lam
    return np.linalg.solve(A, F.T @ y)


def emulate(F, y, rng):
    """Ridge with lambda chosen by 5-fold CV; returns coefficients, CV residual variance, CV R²."""
    folds = rng.permutation(len(y)) % 5
    best = None
    for lam in (0.1, 1, 10, 100, 1000):
        res = np.empty_like(y)
        for f in range(5):
            tr = folds != f
            res[~tr] = y[~tr] - F[~tr] @ ridge(F[tr], y[tr], lam)
        mse = float(np.mean(res ** 2))
        if best is None or mse < best[1]:
            best = (lam, mse)
    lam, mse = best
    return ridge(F, y, lam), mse, 1 - mse / float(np.var(y))


def design_file(r: int) -> Path:
    return OUT / (f"history-design{SFX}.json" if r == 1 else f"history-design{SFX}-{r}.json")


def run_tag(r: int, i: int) -> str:
    return (f"hm-{i:03d}" if r == 1 else f"hm{r}-{i:03d}") if not STUDY else f"hm-{STUDY}{r}-{i:03d}"


def rounds() -> int:
    r = 1
    while design_file(r + 1).exists():
        r += 1
    return r


N_SEEDS_MIN = [len(SEEDS)]  # smallest number of seeds behind any loaded point (set by load); scales the seed variance


def seed_mean(tag: str):
    """Mean of each numeric statistic over the HM_SEEDS runs of one design point that exist (None if none does);
    a single-seed round 1 and a multi-seed refocus round can be loaded together."""
    runs = [r for r in (S.load(tag, s) for s in SEEDS) if r is not None]
    if not runs:
        return None
    keys = set.intersection(*[{k for k, v in r.items() if isinstance(v, (int, float))} for r in runs])
    out = {k: float(np.mean([r[k] for r in runs])) for k in keys}
    out["_n_seeds"] = len(runs)
    return out


def load(upto: int):
    """Runs of rounds 1..upto. The newest round's held-out points stay held out; earlier ones join the fit."""
    names = hi = None
    fit_x, fit_s, val_x, val_s = [], [], [], []
    for r in range(1, upto + 1):
        dz = json.loads(design_file(r).read_text())
        names, hi = dz["params"], np.array(dz["hi"])
        for i, m in enumerate(dz["mult"]):
            st = seed_mean(run_tag(r, i))
            if st is None:
                continue
            held = r == upto and i >= dz["n_fit"]
            (val_x if held else fit_x).append(m)
            (val_s if held else fit_s).append(st)
    ns = [st["_n_seeds"] for st in fit_s + val_s]
    N_SEEDS_MIN[0] = min(ns) if ns else len(SEEDS)
    return names, hi, np.array(fit_x), fit_s, np.array(val_x), val_s


def emulators(fx, fs, vx, vs, bands, rng):
    """Per statistic: coefficients, error variance (the larger of CV and held-out) and held-out R²."""
    F, Fv = features(fx), (features(vx) if len(vx) else None)
    em = {}
    for k in bands:
        y = np.array([r.get(k, np.nan) for r in fs], float)
        ok = np.isfinite(y)
        if ok.sum() < 0.8 * len(y) or np.var(y[ok]) == 0:
            continue
        coef, mse, r2 = emulate(F[ok], y[ok], rng)
        if len(vs):
            yv = np.array([r.get(k, np.nan) for r in vs], float)
            okv = np.isfinite(yv)
            if okv.sum() >= 10 and np.var(yv[okv]) > 0:
                res = yv[okv] - Fv[okv] @ coef
                mse, r2 = max(mse, float(np.mean(res ** 2))), 1 - float(np.mean(res ** 2)) / float(np.var(yv[okv]))
        em[k] = (coef, mse, r2)
    return em


def implausibility(em, bands, sd, Fs):
    return {k: dist(bands[k], Fs @ c) / np.sqrt(mse + sd[k] ** 2 / N_SEEDS_MIN[0]) for k, (c, mse, _) in em.items()}


def report(upto: int | None = None):
    upto = upto or rounds()
    names, hi_box, fx, fs, vx, vs = load(upto)
    bands, mean, sd = base_stats()
    rng = np.random.default_rng(1)
    em = emulators(fx, fs, vx, vs, bands, rng)
    lo, _, log = box(names)
    samp = in_box(lo, hi_box, rng.random((SAMPLES, len(names))), log)
    Fs = features(samp)
    imp = implausibility(em, bands, sd, Fs)
    fit = {}
    for k, (coef, mse, r2) in em.items():
        pred = Fs @ coef
        y_all = np.array([r.get(k, np.nan) for r in fs + vs], float)
        fit[k] = (r2, float(np.mean(imp[k] <= CUT)), float(pred.min()), float(pred.max()),
                  float(dist(bands[k], mean[k])) > 0, float(np.nanmin(y_all)), float(np.nanmax(y_all)),
                  int(np.sum(dist(bands[k], y_all[np.isfinite(y_all)]) == 0)), int(np.isfinite(y_all).sum()))
    passing = [k for k in fit if not fit[k][4]]
    failing = [k for k in fit if fit[k][4]]
    keep = np.all([imp[k] <= CUT for k in passing], axis=0) if passing else np.ones(SAMPLES, bool)
    n_runs = len(fs) + len(vs)
    lines = [f"# History matching, rounds 1–{upto} (wind tunnel: N = 500, seed{'s' if len(SEEDS) > 1 else ''} {', '.join(map(str, SEEDS))}"
             + (f"; held out, never targeted: {', '.join(SPLIT['test'])}" if SPLIT["test"] else "") + ")", "",
             f"{n_runs} design runs over {len(names)} constants at {box_text(names)}, capped at natural limits ({', '.join(names)}). "
             f"Emulators are fitted on every run except the newest round's held-out points ({len(vs)}), which test them. "
             f"Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not "
             f"implausible* for a statistic when its predicted distance outside the band is ≤ {CUT:g} × sqrt(emulator "
             f"error + seed variance). Shares are of the whole round-1 box. Exploration only.", "",
             f"Settings not implausible for all {len(passing)} currently passing statistics at once: "
             f"**{keep.mean():.1%}**.", "",
             "Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings "
             "look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs "
             "themselves, without the emulator.", "",
             "| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | "
             "Reachable alone | With all passing kept |",
             "|---|---|---|---|---|---|---|---|---|"]
    for k in sorted(failing, key=lambda k: -fit[k][1]):
        r2, alone, lo, hi, _, olo, ohi, nin, nall = fit[k]
        both = float(np.mean(keep & (imp[k] <= CUT)))
        lines.append(f"| {k} | {bands[k][0]} to {bands[k][1]} | {mean[k]:+.3f} | {r2:.2f}{' *weak*' if r2 < 0.7 else ''} | "
                     f"{lo:+.3f} to {hi:+.3f} | {olo:+.3f} to {ohi:+.3f} | {nin}/{nall} | {alone:.1%} | {both:.1%} |")
    good = [k for k in failing if fit[k][0] >= 0.7]
    lines += ["", f"Gate: held-out R² ≥ .7 for {len(good)} of {len(failing)} failing statistics"
              f" ({'passes' if len(good) > len(failing) / 2 else 'FAILS: read nothing below as settled'})."]
    out = structural(fit, failing)
    lines += ["", "**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a "
              "trusted emulator, or the emulator weak): " + (", ".join(out) or "none") + ". Out of reach of these "
              "constants in this box; the next step for them is a mechanism, or a check of the target.", "",
              "Emulator fit for passing statistics (R² < .5 means the box is mostly noise for it): "
              + ", ".join(f"{k} {fit[k][0]:.2f}" for k in sorted(passing))]
    target = sorted([k for k in failing if k not in out and fit[k][0] >= 0.7],
                    key=lambda k: -float(np.mean(keep & (imp[k] <= CUT))))
    accepted, region, clash = compatible(imp, keep, target, FLOOR)
    lines += ["", f"**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most "
              f"reachable first) while settings not implausible for them and every passing statistic remain at least "
              f"{FLOOR:.2%} of the box. Accepted together ({len(accepted)}): {', '.join(accepted) or 'none'}; region "
              f"{region.mean():.2%} of the box. Set aside ({len(clash)}), each with the accepted statistic it clashes "
              f"with most: " + ("; ".join(f"{k} vs {a} ({s:.2%} without it)" for k, (a, s) in clash.items()) or "none")
              + ". The next round samples the accepted region."]
    all_ok = keep & np.all([imp[k] <= CUT for k in failing], axis=0) if failing else keep
    if all_ok.any():
        best = samp[np.flatnonzero(all_ok)[0]]
        lines += ["", "A setting not implausible for every statistic: "
                  + ", ".join(f"{n}×{v:.2f}" for n, v in zip(names, best))]
    else:
        score = np.max([imp[k] for k in fit], axis=0)
        j = int(np.argmin(score))
        lines += ["", f"No setting is not implausible for every statistic. Least-bad (max I = {score[j]:.1f}): "
                  + ", ".join(f"{n}×{v:.2f}" for n, v in zip(names, samp[j]))
                  + "; worst there: " + ", ".join(f"{k} {imp[k][j]:.1f}" for k in sorted(fit, key=lambda k: -imp[k][j])[:5])]
    (OUT / f"HISTORY{SFX}.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def compatible(imp, keep, order, floor):
    """Add failing statistics in order while the region keeps at least `floor` of the box. Returns the
    accepted list, the final region, and for each rejected statistic the accepted one it clashes with
    most (the one whose removal would let it in with the largest region)."""
    accepted, region, clash = [], keep.copy(), {}
    for k in order:
        trial = region & (imp[k] <= CUT)
        if trial.mean() >= floor:
            accepted.append(k)
            region = trial
            continue
        best, size = None, 0.0
        for a in accepted:
            rest = keep & (imp[k] <= CUT) & np.all([imp[b] <= CUT for b in accepted if b != a] or [keep], axis=0)
            if rest.mean() > size:
                best, size = a, float(rest.mean())
        clash[k] = (best, size)
    return accepted, region, clash


def structural(fit, failing):
    return [k for k in failing if fit[k][7] == 0 and (fit[k][1] < 0.01 or fit[k][0] < 0.7)]


def refocus(n_fit: int, n_val: int):
    """The next round: points spread (maximin) over the settings not implausible for every passing statistic
    and every reachable failing one with a trusted emulator, fitted on all runs so far."""
    r = rounds() + 1
    names, hi_box, fx, fs, vx, vs = load(r - 1)
    fx, fs = np.vstack([fx, vx]) if len(vx) else fx, fs + vs  # every run informs the next design
    bands, mean, sd = base_stats()
    rng = np.random.default_rng(20261031 + r)
    em = emulators(fx, fs, np.empty((0, len(names))), [], bands, rng)
    lo, _, log = box(names)
    cand = in_box(lo, hi_box, rng.random((SAMPLES, len(names))), log)
    imp = implausibility(em, bands, sd, features(cand))
    y_in = {k: np.array([s.get(k, np.nan) for s in fs], float) for k in em}
    failing = [k for k in em if dist(bands[k], mean[k]) > 0]
    passing = [k for k in em if k not in failing]
    out = [k for k in failing if not np.any(dist(bands[k], y_in[k][np.isfinite(y_in[k])]) == 0)
           and (np.mean(imp[k] <= CUT) < 0.01 or em[k][2] < 0.7)]
    base_keep = np.all([imp[k] <= CUT for k in passing], axis=0)
    target = sorted([k for k in failing if k not in out and em[k][2] >= 0.7],
                    key=lambda k: -float(np.mean(base_keep & (imp[k] <= CUT))))
    accepted, keep, clash = compatible(imp, base_keep, target, FLOOR)
    use = passing + accepted
    pool = cand[keep]
    print(f"round {r}: {keep.mean():.2%} of the box kept ({len(pool)} candidates; {len(use)} statistics)", file=sys.stderr)
    assert len(pool) >= n_fit + n_val, "region too small for the design: stop the rounds"
    width = np.log(hi_box / lo) if log else np.full(len(names), np.log(HI / LO))
    z = np.log(pool) / width  # spread in log space, comparable across constants
    z = z[rng.permutation(len(z))[:20000]]
    chosen = [0]
    d2 = ((z - z[0]) ** 2).sum(1)
    for _ in range(n_fit + n_val - 1):
        j = int(np.argmax(d2))
        chosen.append(j)
        d2 = np.minimum(d2, ((z - z[j]) ** 2).sum(1))
    order = rng.permutation(len(chosen))  # held-out points are a random subset, not the last-chosen ones
    mult = np.exp(z[np.array(chosen)[order]] * width)
    spec = json.loads((OUT / f"history-params{SFX}.json").read_text())
    design_file(r).write_text(json.dumps({"params": names, "n_fit": n_fit, "hi": hi_box.tolist(), "round": r,
                                          "kept_share": float(keep.mean()), "statistics": use,
                                          "set_aside": {k: v[0] for k, v in clash.items()},
                                          "mult": mult.tolist()}) + "\n")
    for i in range(n_fit + n_val):
        ov = ",".join(f"{n}={float(spec['base'][n] * mult[i, j])!r}" for j, n in enumerate(names))
        tag = run_tag(r, i)
        for sd_ in SEEDS:
            print(f"OVERRIDE=N_LEARNERS=500,{EXTRA_OV + ',' if EXTRA_OV else ''}{ov} TAG={tag} OMP_NUM_THREADS=1 python3 patterns.py "
                  f"--seed {sd_} > out/consolidate/{tag}-{sd_}.log 2>&1")


def manifold(upto: int | None = None, axis: str = "SIG_routine"):
    """System diagnosis of the clashes, as the five-lens panel corrected it (reviews/panel/SYNTHESIS.md).
    1. Attainment curves: each live statistic fitted as a quadratic in one attainment measure (`axis`, mean
       routine test score) across all design runs; R² says how much of it is attainment, and the interval of
       attainment where the curve is in band says what level it needs. Disjoint intervals are a contradiction
       no tuning of these constants can cross while knowledge is one quantity.
    2. Best compromise within the box: the setting that minimises the summed squared distance outside the
       bands (seed-SD units; passing statistics free within their bands), found by optimisation on the
       emulators, with the statistics still out.
    3. Clashing pairs: cosines of distance-to-band gradients, raw and with the common first direction (the
       attainment axis) removed; a clash that survives its removal is not attainment alone."""
    from scipy.optimize import minimize
    upto = upto or rounds()
    names, hi_box, fx, fs, vx, vs = load(upto)
    fx, fs = (np.vstack([fx, vx]) if len(vx) else fx), fs + vs
    bands, mean, sd = base_stats()
    rng = np.random.default_rng(7)
    em = emulators(fx, fs, np.empty((0, len(names))), [], bands, rng)
    em = {k: v for k, v in em.items() if v[2] >= 0.7 and sd[k] > 0}
    ks = sorted(em)
    failing = [k for k in ks if dist(bands[k], mean[k]) > 0]
    lines = [f"# System diagnosis (rounds 1–{upto}; {len(ks)} live statistics with trusted emulators, {len(names)} constants)", ""]

    # 1. attainment curves
    a = np.array([s.get(axis, np.nan) for s in fs], float)
    grid = np.linspace(np.nanmin(a), np.nanmax(a), 400)
    base_a = float(np.mean([S.load(BASE_TAG, s_)[axis] for s_ in range(5)]))
    lines += [f"## 1. Each statistic as a function of attainment ({axis}; runs span {np.nanmin(a):.2f}–{np.nanmax(a):.2f}, "
              f"base {base_a:.2f})", "",
              "| Statistic | Status | R² on attainment | Attainment where in band |", "|---|---|---|---|"]
    need = {}
    for k in ks:
        y = np.array([s.get(k, np.nan) for s in fs], float)
        ok = np.isfinite(y) & np.isfinite(a)
        c = np.polyfit(a[ok], y[ok], 2)
        r2 = 1 - np.var(y[ok] - np.polyval(c, a[ok])) / np.var(y[ok])
        inb = grid[dist(bands[k], np.polyval(c, grid)) == 0]
        need[k] = (inb.min(), inb.max()) if len(inb) else None
        span = f"{inb.min():.2f}–{inb.max():.2f}" if len(inb) else "none in the runs' range"
        lines.append(f"| {k} | {'fails' if k in failing else 'passes'} | {r2:.2f} | {span} |")
    tight = [k for k in ks if need[k] is not None]
    lo_k = max(tight, key=lambda k: need[k][0]); hi_k = min(tight, key=lambda k: need[k][1])
    lines += ["", f"Highest lower limit: {lo_k} needs attainment ≥ {need[lo_k][0]:.2f}; lowest upper limit: {hi_k} needs "
              f"≤ {need[hi_k][1]:.2f}. " + ("**These do not overlap: while the statistics follow attainment this "
              "closely, no setting meets both.**" if need[lo_k][0] > need[hi_k][1] else "They overlap."), ""]

    # 2. best compromise within the box
    sdv = np.array([sd[k] for k in ks])

    def loss(x):
        F = features(np.atleast_2d(np.exp(x)))
        pred = np.array([(F @ em[k][0])[0] for k in ks])
        return float(np.sum((np.array([dist(bands[k], pred[i]) for i, k in enumerate(ks)]) / sdv) ** 2))

    lo_b, hi_b = np.log(box(names)[0]), np.log(hi_box)
    best = None
    for _ in range(12):
        x0 = lo_b + (hi_b - lo_b) * rng.random(len(names))
        r = minimize(loss, x0, method="L-BFGS-B", bounds=list(zip(lo_b, hi_b)))
        if best is None or r.fun < best.fun:
            best = r
    F = features(np.atleast_2d(np.exp(best.x)))
    out = [(k, dist(bands[k], (F @ em[k][0])[0]) / sd[k]) for k in ks]
    out = sorted([o for o in out if o[1] > 0.5], key=lambda o: -o[1])
    lines += ["## 2. Best compromise within the box", "",
              f"Summed squared distance outside the bands, seed-SD units: {best.fun:.1f}. Setting: "
              + ", ".join(f"{n}×{v:.2f}" for n, v in zip(names, np.exp(best.x))) + ".", "",
              "Still out (distance in seed SD): " + (", ".join(f"{k} {d:.1f}" for k, d in out) or "none") + ".", ""]

    # 3. clashing pairs, raw and with the attainment direction removed
    def stats_at(x):
        Fx = features(np.atleast_2d(np.exp(x)))
        return np.array([(Fx @ em[k][0])[0] for k in ks])

    pts = np.log(fx[rng.permutation(len(fx))[:120]])
    grads = {k: [] for k in failing}
    Js = []
    for x in pts:
        J = np.array([(stats_at(x + h) - stats_at(x - h)) / 2e-3 for h in np.eye(len(names)) * 1e-3]).T / sdv[:, None]
        Js.append(J)
        y = stats_at(x)
        for k in failing:
            i = ks.index(k)
            grads[k].append(np.sign(np.clip(y[i], *bands[k]) - y[i]) * J[i])
    s = np.linalg.svd(np.mean(Js, axis=0), compute_uv=False)
    ok = np.isfinite(a)  # the attainment direction: the gradient of the attainment measure's own emulator
    ca, _, _ = emulate(features(fx[ok]), a[ok], rng)
    va = np.mean([np.array([((features(np.atleast_2d(np.exp(x + h))) - features(np.atleast_2d(np.exp(x - h)))) @ ca)[0] / 2e-3
                            for h in np.eye(len(names)) * 1e-3]) for x in pts[:40]], axis=0)
    v1 = va / np.linalg.norm(va)
    lines += ["## 3. Clashing pairs", "", f"Singular values (mean Jacobian, SD per log unit): "
              + ", ".join(f"{v:.1f}" for v in s[:8]) + " …", "",
              f"| Pair | Cosine | Cosine with the attainment direction ({axis}) removed |", "|---|---|---|"]
    g = {k: np.mean(v, axis=0) for k, v in grads.items()}
    rows = []
    for x_, a_ in enumerate(failing):
        for b_ in failing[x_ + 1:]:
            ga, gb = g[a_], g[b_]
            if np.linalg.norm(ga) == 0 or np.linalg.norm(gb) == 0:
                continue
            c = ga @ gb / (np.linalg.norm(ga) * np.linalg.norm(gb))
            pa, pb = ga - (ga @ v1) * v1, gb - (gb @ v1) * v1
            c2 = pa @ pb / (np.linalg.norm(pa) * np.linalg.norm(pb)) if np.linalg.norm(pa) and np.linalg.norm(pb) else np.nan
            if c < -0.3:
                rows.append((c, a_, b_, c2))
    for c, a_, b_, c2 in sorted(rows)[:15]:
        lines.append(f"| {a_} vs {b_} | {c:+.2f} | {c2:+.2f} |")
    (OUT / f"MANIFOLD{SFX}.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "set":
        set_params(sys.argv[2].split(","))
    elif cmd in ("design", "refocus"):
        {"design": design, "refocus": refocus}[cmd](int(sys.argv[2]), int(sys.argv[3]))
    else:
        {"params": params, "report": report, "manifold": manifold}[cmd]()
