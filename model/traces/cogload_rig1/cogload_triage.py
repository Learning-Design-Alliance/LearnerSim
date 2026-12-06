"""
Cognitive-load rig-1 miss, triage levels 5 (parameter) and 6 (form): item cognitive-load-rig1.
Rules, grid, verdict strings and priors: out/ledger/prior-cogload-triage-1106.json, committed before any run.
Write-up: out/audit/cogload-triage-2026-11-06.md.

Uses the committed rig-1 harness (cogload_rig1.run_world) unchanged: the same block, schedule, held state and
statistic (P4_novice / P4_expert, d of post-probe accuracy, assisted minus unassisted, pre-probe terciles).

world.py is never edited. For the level-6 bounds only, the harness is pointed at a scratch module built in memory
from world.py's text with ONE substitution on the composite theta-update line (the redundancy multiplier):
    mult = np.where(assist & automated, 0.5, 1.0)
 -> mult = np.where(assist & automated, TRIAGE_RED_MULT, 1.0) * np.where(assist, TRIAGE_ASSIST_MULT, 1.0)
with TRIAGE_RED_MULT = 0.5 and TRIAGE_ASSIST_MULT = 1.0 by default, so the default scratch module is world.py; an
identity check (N0 on seeds 0-9 equal to rig1.json) runs first and a mismatch stops the script. These bounds are
probes of what the gain route can carry, not candidate forms, and decide nothing.

Reads no corpus and no real data. Simulator seeds: spent only (0-9; the harness asserts seeds 0-31).
    nice -n 19 python3 traces/cogload_rig1/cogload_triage.py --grid --workers 2     # level 5 screen + confirm
    nice -n 19 python3 traces/cogload_rig1/cogload_triage.py --saturation --workers 2
"""
from __future__ import annotations

import argparse
import itertools
import json
import sys
import types
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent.parent
OUT = HERE / "triage"
OLD = "mult = np.where(assist[m][:, None] & automated, 0.5, 1.0)"
NEW = ("mult = np.where(assist[m][:, None] & automated, TRIAGE_RED_MULT, 1.0) * "
       "np.where(assist[m][:, None], TRIAGE_ASSIST_MULT, 1.0)")


def _install_scratch_world():
    """Build the scratch module from world.py's text (one substitution) and register it as `world`."""
    sys.path.insert(0, str(MODEL))
    src = (MODEL / "world.py").read_text()
    assert src.count(OLD) == 1, "redundancy line not found exactly once in world.py"
    src = src.replace(OLD, NEW) + "\nTRIAGE_RED_MULT = 0.5\nTRIAGE_ASSIST_MULT = 1.0\n"
    mod = types.ModuleType("world")
    mod.__file__ = str(MODEL / "world.py")
    sys.modules["world"] = mod
    exec(compile(src, str(MODEL / "world.py"), "exec"), mod.__dict__)
    sys.path.insert(0, str(HERE))
    import cogload_rig1 as R  # noqa: E402  (imports the scratch `world`)
    return R


R = _install_scratch_world()
W = R.W
BAND_NOV, BAND_EXP = R.BAND_NOV, R.BAND_EXP

GAMMA_L = (0.3, 0.6, 1.2, 2.4)
E_INNER = (1.0, 3.0, 6.0)
ROLE_AUTO_LOAD = (0.8, 1.0, 1.2)
EXT = {"base": [0.6, 0.3, 0.1], "heavy": [0.2, 0.4, 0.4]}
GAMMA_R_SIDE = (0.0, 1.5)


def grid_points():
    pts = []
    for gl, ei, ra, ex in itertools.product(GAMMA_L, E_INNER, ROLE_AUTO_LOAD, EXT):
        pts.append({"GAMMA_L": gl, "GAMMA_R": 0.5, "E_INNER": ei, "ROLE_AUTO_LOAD": ra, "EXT_PROBS": ex})
    for gr in GAMMA_R_SIDE:
        pts.append({"GAMMA_L": 0.6, "GAMMA_R": gr, "E_INNER": 3.0, "ROLE_AUTO_LOAD": 1.0, "EXT_PROBS": "base"})
    return pts


def consts_of(p):
    c = dict(p)
    c["EXT_PROBS"] = EXT[p["EXT_PROBS"]]
    return c


def at_grid_end(p):
    return (p["GAMMA_L"] in (GAMMA_L[0], GAMMA_L[-1]) or p["E_INNER"] in (E_INNER[0], E_INNER[-1])
            or p["ROLE_AUTO_LOAD"] in (ROLE_AUTO_LOAD[0], ROLE_AUTO_LOAD[-1]) or p["EXT_PROBS"] == "heavy"
            or p["GAMMA_R"] in GAMMA_R_SIDE)


def _job(args):
    seed, kw = args
    r = R.run_world(seed, **kw)
    r.pop("_arrays", None)
    return r


def _arr_job(args):
    seed, kw = args
    r = R.run_world(seed, return_arrays=True, **kw)
    pre, post, assist = r.pop("_arrays")
    # frac0 rebuilt from the harness's schedule stream (same draws, same order as run_world)
    n = W.N_LEARNERS
    sched = np.random.default_rng([seed, 7301])
    z = sched.normal(size=n)
    frac0 = 1 / (1 + np.exp(-(kw.get("loc", -0.3) + 1.6 * z[:, None] + 0.4 * sched.normal(size=(n, 2)))))
    return r, pre, post, assist, frac0


def summ(rows, key):
    v = np.array([r[key] for r in rows])
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)), "se": float(v.std(ddof=1) / np.sqrt(len(v)))}


def run(pool, kw, seeds):
    rows = list(pool.map(_job, [(s, kw) for s in seeds]))
    return {k: summ(rows, k) for k in ("P4_novice", "P4_expert", "gain_assisted_minus_not_novice",
                                       "gain_assisted_minus_not_expert", "pre_mean")}


def identity(pool):
    ref = json.loads((HERE / "rig1.json").read_text())["worlds"]["N0_base"]
    got = run(pool, {}, range(10))
    for k in ("P4_novice", "P4_expert"):
        assert abs(got[k]["mean"] - ref[k]["mean"]) < 1e-12, f"scratch world differs from world.py on {k}"
    return {k: got[k]["mean"] for k in ("P4_novice", "P4_expert")}


def grid(pool):
    out = {"identity_N0_seeds0_9": identity(pool), "screen": [], "confirm": []}
    for p in grid_points():
        s = run(pool, {"consts": consts_of(p)}, range(5))
        out["screen"].append({"point": p, **{k: s[k] for k in ("P4_novice", "P4_expert", "pre_mean",
                                                                "gain_assisted_minus_not_expert")}})
        print(json.dumps(p), round(s["P4_novice"]["mean"], 3), round(s["P4_expert"]["mean"], 3), flush=True)
    cand = [r for r in out["screen"] if r["P4_expert"]["mean"] <= _SB.lit("model/traces/cogload_rig1/cogload_triage.py@133-3")
            and _SB.lit("model/traces/cogload_rig1/cogload_triage.py@134-1") <= r["P4_novice"]["mean"] <= _SB.lit("model/traces/cogload_rig1/cogload_triage.py@134-2")]
    cand = sorted(cand, key=lambda r: r["P4_expert"]["mean"])[:5]
    for r in cand:
        p = r["point"]
        s = run(pool, {"consts": consts_of(p)}, range(10))
        nov, ex = s["P4_novice"], s["P4_expert"]
        q = BAND_NOV[0] <= nov["mean"] <= BAND_NOV[1] and BAND_EXP[0] <= ex["mean"] <= BAND_EXP[1]
        clean = q and not at_grid_end(p) and all(
            min(m["mean"] - b[0], b[1] - m["mean"]) >= m["sd"] for m, b in ((nov, BAND_NOV), (ex, BAND_EXP)))
        out["confirm"].append({"point": p, "P4_novice": nov, "P4_expert": ex, "qualifies": q, "clean": clean,
                               "grid_end": at_grid_end(p)})
    if any(c["clean"] for c in out["confirm"]):
        out["verdict"] = "PARAMETER REACHES (clean)"
    elif any(c["qualifies"] for c in out["confirm"]):
        out["verdict"] = "PARAMETER REACHES ONLY AT EDGE/GRID END: form sign"
    else:
        out["verdict"] = "NO SETTING REACHES: go to form"
    best = min(out["screen"], key=lambda r: r["P4_expert"]["mean"])
    out["lowest_expert_screen"] = best
    in_nov = [r for r in out["screen"] if BAND_NOV[0] <= r["P4_novice"]["mean"] <= BAND_NOV[1]]
    out["lowest_expert_with_novice_in_band_screen"] = min(in_nov, key=lambda r: r["P4_expert"]["mean"]) if in_nov else None
    return out


def saturation(pool):
    out = {"identity_N0_seeds0_9": identity(pool)}
    # (a) unassisted post-probe accuracy by frac0 decile (mean over the unit's two components), base constants
    res = list(pool.map(_arr_job, [(s, {}) for s in range(10)]))
    post_un, f0_un, pre_all, f0_all, post_as, f0_as = [], [], [], [], [], []
    tercile = {"top_third": [], "top_tenth": []}
    for r, pre, post, assist, frac0 in res:
        f = frac0.mean(1)
        post_un.append(post[~assist]); f0_un.append(f[~assist])
        post_as.append(post[assist]); f0_as.append(f[assist])
        pre_all.append(pre); f0_all.append(f)
        hi3, hi10 = np.quantile(pre, 2 / 3), np.quantile(pre, 0.9)
        tercile["top_third"].append(float(post[(pre >= hi3) & ~assist].mean()))
        tercile["top_tenth"].append(float(post[(pre >= hi10) & ~assist].mean()))
    pu, fu = np.concatenate(post_un), np.concatenate(f0_un)
    pa, fa = np.concatenate(post_as), np.concatenate(f0_as)
    pr, fr = np.concatenate(pre_all), np.concatenate(f0_all)
    edges = np.quantile(fu, np.linspace(0, 1, 11))
    dec = []
    for i in range(10):
        mu = (fu >= edges[i]) & (fu <= edges[i + 1])
        ma = (fa >= edges[i]) & (fa <= edges[i + 1])
        mp = (fr >= edges[i]) & (fr <= edges[i + 1])
        dec.append({"frac0_lo": float(edges[i]), "frac0_hi": float(edges[i + 1]),
                    "pre_acc": float(pr[mp].mean()),
                    "post_acc_unassisted": float(pu[mu].mean()), "post_acc_assisted": float(pa[ma].mean()),
                    "post_sd_unassisted": float(pu[mu].std())})
    out["deciles"] = dec
    out["unassisted_post_top_third_vs_top_tenth"] = {k: float(np.mean(v)) for k, v in tercile.items()}
    # response ceiling: planted knowledge near the limit (loc +8, frac0 ~ 1), no change in anything else
    ceil = run(pool, {"loc": 8.0}, range(3))
    res_c = list(pool.map(_arr_job, [(s, {"loc": 8.0}) for s in range(3)]))
    out["ceiling_frac0_near_1"] = {"pre_acc": float(np.mean([p.mean() for _, p, _, _, _ in res_c])),
                                   "post_acc_unassisted": float(np.mean([po[~a].mean() for _, _, po, a, _ in res_c])),
                                   "P4_expert_d": ceil["P4_expert"]["mean"]}
    # (b) B0: assisted learners gain nothing on the unit; (c) B1: redundancy multiplier 0 (automated components only)
    for name, c in (("B0_assisted_gain_zero", {"TRIAGE_ASSIST_MULT": 0.0}),
                    ("B1_redundancy_mult_zero", {"TRIAGE_RED_MULT": 0.0})):
        out[name] = run(pool, {"consts": c}, range(10))
        print(name, {k: round(v["mean"], 3) for k, v in out[name].items()}, flush=True)
    b0, b1 = out["B0_assisted_gain_zero"]["P4_expert"]["mean"], out["B1_redundancy_mult_zero"]["P4_expert"]["mean"]
    if b0 > BAND_EXP[1]:
        out["reading"] = "SATURATION BINDS: no gain-side form reaches the band in this harness"
    elif b1 > BAND_EXP[1]:
        out["reading"] = "REDUNDANCY REACH BINDS: the cost on automated components alone cannot reach; a cost on all assisted components can"
    else:
        out["reading"] = "A STRONGER REDUNDANCY COST ALONE REACHES"
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--grid", action="store_true")
    ap.add_argument("--saturation", action="store_true")
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args(argv)
    OUT.mkdir(exist_ok=True)
    with ProcessPoolExecutor(a.workers) as pool:
        if a.grid:
            r = grid(pool)
            (OUT / "grid.json").write_text(json.dumps(r, indent=1))
            print(r["verdict"])
        if a.saturation:
            r = saturation(pool)
            (OUT / "saturation.json").write_text(json.dumps(r, indent=1))
            print(r["reading"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
