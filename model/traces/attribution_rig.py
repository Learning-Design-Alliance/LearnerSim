"""
Attribution-persistence alone: rig-1 isolation harness on the merged block B02+B06, schedule mode
(traces/attribution_rig.md holds the rules, verdict strings and priors, committed before any run).

The mechanism's code is world.py's own `attribute()` and `quit_chance()`, called directly. The only re-implemented
part is school_day's maths slot loop (attempt outcome -> attribute -> quit draw on the failed -> quit_days, prac_days ->
helpless decay), with the attempt stream scripted (boundary input held): per learner a fixed success probability drawn
from a schedule stream independent of the world, so outcomes do not depend on mindset, effort or helplessness.

Reads no corpus and no real data. Simulator seeds: spent only (0-31). Changes world.py's module constants only inside
this process (no pinned file edited).

    python3 traces/attribution_rig.py --floor     # instrument checks: mirror anchors, planted-effect detection floor
    python3 traces/attribution_rig.py --rig1      # the rig-1 worlds and the pre-stated verdict
"""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
sys.path.insert(0, str(MODEL))
import world as W  # noqa: E402

OUT = HERE / "attribution_rig"
SPENT = set(range(0, 32))
BAND = (-0.40, -0.10)
DAYS = 360
NO_ATTRIBUTION = dict(AB_BETA=0.0, AB_PAV=0.0, HELP_TAU=0.0, EFF_TAU=0.0, EXT_VAL=0.0, Q_RUN=0.0, Q_AB=0.0)
MIRROR_ANCHORS = [
    "stopped[failed[w.rng.random(len(failed)) < quit_chance(w, failed, d)]] = True",
    "w.quit_days[:, d] += stopped",
    "w.prac_days[:, d] += count > 0",
    "w.helpless *= HELP_DECAY",
    "attribute(w, idx[own], d, y[own], 1 / (1 + np.exp(-w.beta[idx[own], d])), p[own])",
]


def corr(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a - a.mean(), b - b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))


def run_world(seed, consts=None, plant_k=0.0, p_loc=0.6, p_scale=0.8, days=DAYS, return_arrays=False):
    """One block run. consts: world.py constants set for this run; plant_k: k x mindset added to the quit logit."""
    assert seed in SPENT, f"seed {seed} is not a spent seed"
    consts = consts or {}
    saved = {k: getattr(W, k) for k in consts}
    orig_quit = W.quit_chance
    try:
        for k, v in consts.items():
            setattr(W, k, v)
        if plant_k:
            def planted(w, idx, d, _q=orig_quit):
                q = np.clip(_q(w, idx, d), 1e-12, 1 - 1e-12)
                return 1 / (1 + np.exp(-(np.log(q / (1 - q)) + plant_k * w.mindset[idx])))
            quit = planted
        else:
            quit = orig_quit
        w = W.build(seed)
        n = len(w.mindset)
        sched = np.random.default_rng([seed, 7101])
        p_i = 1 / (1 + np.exp(-(p_loc + p_scale * sched.normal(size=n))))
        d = W.MATHS
        for _ in range(days):
            count = 2 + sched.poisson(1.5, size=n)
            stopped = np.zeros(n, bool)
            for slot in range(int(count.max())):
                idx = np.flatnonzero((count > slot) & ~stopped)
                y = sched.random(len(idx)) < p_i[idx]
                W.attribute(w, idx, d, y, 1 / (1 + np.exp(-w.beta[idx, d])), p_i[idx])
                failed = idx[~y]
                stopped[failed[w.rng.random(len(failed)) < quit(w, failed, d)]] = True
            w.quit_days[:, d] += stopped
            w.prac_days[:, d] += count > 0
            w.helpless *= W.HELP_DECAY
        quit_rate = w.quit_days[:, d] / np.maximum(w.prac_days[:, d], 1)
        c = w.attr_counts
        weight = np.array([2.0, 1.0, 0.5])
        comp = lambda o: (c[:, d, o] * weight).sum(1) / np.maximum(c[:, d, o].sum(1), 1)
        ok = (c[:, d, 0].sum(1) > 5) & (c[:, d, 1].sum(1) > 5)
        s_, f_ = comp(1)[ok], comp(0)[ok]
        res = {"seed": seed, "AT3_quit": corr(w.mindset, quit_rate),
               "AT1_d": float((s_.mean() - f_.mean()) / np.sqrt((s_.var(ddof=1) + f_.var(ddof=1)) / 2)),
               "quit_day_share": float(quit_rate.mean()),
               "fail_ability_share": float(c[:, d, 0, 0].sum() / c[:, d, 0].sum())}
        if return_arrays:
            res["_arrays"] = (w.mindset.copy(), quit_rate)
        return res
    finally:
        for k, v in saved.items():
            setattr(W, k, v)
        W.quit_chance = orig_quit


def _job(args):
    seed, kw = args
    return run_world(seed, **kw)


def summary(rows, key="AT3_quit"):
    v = np.array([r[key] for r in rows])
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)), "se": float(v.std(ddof=1) / np.sqrt(len(v))),
            "n_seeds": len(v), "values": [float(x) for x in v]}


def many(seeds, kw, pool):
    return list(pool.map(_job, [(s, kw) for s in seeds]))


def floor(pool):
    src = (MODEL / "world.py").read_text()
    mirror = {a: (a in src) for a in MIRROR_ANCHORS}
    out = {"mirror": mirror, "mirror_ok": all(mirror.values()), "worlds": {}}
    for k in (0.0, -0.03, -0.05, -0.15, -0.3, -0.6):  # -0.03, -0.05 added by amendment 1 (attribution_rig.md)
        kw = dict(consts=NO_ATTRIBUTION, plant_k=k)
        # truth: pooled r over seeds 20-31 (in parallel; arrays pooled)
        tr = list(pool.map(_truth_job, [(s, kw) for s in range(20, 32)]))
        ms = np.concatenate([t[0] for t in tr]); qr = np.concatenate([t[1] for t in tr])
        truth = corr(ms, qr)
        read = summary(many(range(10, 20), kw, pool))
        out["worlds"][f"P_k={k}"] = {"k": k, "truth_pooled_18000": truth, "read": read,
                                    "within": abs(read["mean"] - truth) <= max(2 * read["se"], 0.01)}
    p0 = out["worlds"]["P_k=0.0"]["read"]
    out["p0_zero"] = abs(p0["mean"]) <= 2 * p0["se"]
    sep = []
    for name, wv in out["worlds"].items():
        if wv["k"] == 0.0:
            continue
        r = wv["read"]
        z = (p0["mean"] - r["mean"]) / np.sqrt(p0["se"] ** 2 + r["se"] ** 2)
        wv["z_vs_P0"] = float(z)
        if abs(z) >= 3:
            sep.append(abs(wv["truth_pooled_18000"]))
    out["smallest_separated_truth"] = min(sep) if sep else None
    out["floor_ok"] = (out["mirror_ok"] and all(v["within"] for v in out["worlds"].values()) and out["p0_zero"]
                       and out["smallest_separated_truth"] is not None and out["smallest_separated_truth"] <= 0.05)
    out["verdict"] = "FLOOR PASSES" if out["floor_ok"] else (
        "INSTRUMENT FAILED (mirror)" if not out["mirror_ok"] else "INSTRUMENT FAILED")
    return out


def _truth_job(args):
    seed, kw = args
    r = run_world(seed, return_arrays=True, **kw)
    return r["_arrays"]


WORLDS = {
    "N0_base": {},
    "N1_no_attribution": dict(consts=NO_ATTRIBUTION),
    "N2_MS_W0": dict(consts={"MS_W": 0.0}),
    "R1_error_run_only": dict(consts={"Q_AB": 0.0}),
    "S1_easier_stream": dict(p_loc=1.2),
}


def rig1(pool):
    out = {"band": BAND, "worlds": {}}
    for name, kw in WORLDS.items():
        rows = many(range(0, 10), kw, pool)
        out["worlds"][name] = {"AT3_quit": summary(rows), "AT1_d": summary(rows, "AT1_d"),
                               "quit_day_share": summary(rows, "quit_day_share"),
                               "fail_ability_share": summary(rows, "fail_ability_share")}
    lo, hi = BAND
    n0 = out["worlds"]["N0_base"]["AT3_quit"]
    n1 = out["worlds"]["N1_no_attribution"]["AT3_quit"]
    inside = lambda m: lo <= m <= hi
    if inside(n1["mean"]):
        v = "NULL PASSES: NOT DISCRIMINATING"
    elif inside(n0["mean"]):
        v = "PASSES RIG 1"
    elif n0["mean"] > hi:
        v = "FAILS RIG 1 (above band: too weak alone)"
    else:
        v = "FAILS RIG 1 (below band)"
    edge = min(abs(n0["mean"] - lo), abs(n0["mean"] - hi)) <= n0["sd"]
    out["verdict"] = v
    out["edge"] = bool(edge)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--rig1", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args(argv)
    OUT.mkdir(exist_ok=True)
    with ProcessPoolExecutor(a.workers) as pool:
        if a.floor:
            r = floor(pool)
            (OUT / "floor.json").write_text(json.dumps(r, indent=1))
            print(json.dumps({k: v for k, v in r.items() if k != "worlds"}, indent=1))
            for k, v in r["worlds"].items():
                print(k, round(v["truth_pooled_18000"], 4), round(v["read"]["mean"], 4), round(v["read"]["se"], 4),
                      v["within"], round(v.get("z_vs_P0", 0), 2))
        if a.rig1:
            fl = json.loads((OUT / "floor.json").read_text()) if (OUT / "floor.json").exists() else {}
            if not fl.get("floor_ok"):
                raise SystemExit("floor has not passed: rig 1 is not run (traces/attribution_rig.md)")
            r = rig1(pool)
            (OUT / "rig1.json").write_text(json.dumps(r, indent=1))
            for k, v in r["worlds"].items():
                print(k, {m: (round(s["mean"], 4), round(s["sd"], 4)) for m, s in v.items()})
            print(r["verdict"], "EDGE" if r["edge"] else "")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
