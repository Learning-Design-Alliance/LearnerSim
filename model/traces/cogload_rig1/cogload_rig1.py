"""
Cognitive-load alone: rig-1 isolation harness, schedule mode, on the expertise-reversal contrast P4
(traces/cogload_rig1/README.md holds the rules, verdict strings and priors, committed before any run).

Block: cognitive-load's three units, B01 (P3 attempt: response; elements(), overload, -GAMMA_R overload in the
response), B48 (P4 attempt: learning; gain x exp(-GAMMA_L overload), assisted gain halved) and B57 (P6 weekly;
capacity's growth with age), as split in out/ledger/subsystems-phase.json. The other B01 members (effort-state,
known-state, observation-measurement, response) run their own code with their inputs held.

Boundary inputs, held:
- knowledge state (bus): theta on the unit's two components (science 3 and 4, hyperedge `e` as patterns.p4_assistance)
  PLANTED per learner from a schedule stream independent of the world: frac = sigmoid(-0.3 + 1.6 z_i + 0.4 e_ic),
  theta = frac x L0. The limit L is frozen at L0 (w.limit at build), so coupling is held.
- every other state array (memory stability and lags, familiarity, chunk discovery, discrimination, counters, value,
  goals, beliefs) is restored to its planted value after every attempt: only theta moves. A held-state check asserts
  it at the end of every run.
- effort: tau per learner per practice day from world.py's effort() on the frozen state (its own daily draw); the
  same for each probe repetition. help_ok=False: no self-help, no gaming/careless/harvest/protest behaviours.
- practice volume and selection: fixed schedule, 15 days x 4 attempts on the composite unit, assistance randomised
  50/50 by learner from the schedule stream. Day held at 270 (when P4 runs in patterns.py), so capacity is
  3 + .8 b + .375 per learner, held.
- chunking: no chunk is discovered at build and discovery state is restored, so the chunked route is never taken.

Statistic: patterns.p4_assistance's: d (pooled SD) of post-probe accuracy (10 non-learning probes), assisted minus
unassisted, among the bottom (P4_novice) and top (P4_expert) thirds of the pre-probe.

Reads no corpus and no real data. Simulator seeds: spent only (0-31). Changes world.py's module constants only inside
this process; no pinned file is edited.

    python3 traces/cogload_rig1/cogload_rig1.py --smoke     # mechanics only (timing, held-state check), no statistic
    python3 traces/cogload_rig1/cogload_rig1.py --floor     # mirror anchors, planted-effect detection floor
    python3 traces/cogload_rig1/cogload_rig1.py --rig1      # the rig-1 worlds and the pre-stated verdict
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent.parent
sys.path.insert(0, str(MODEL))
import world as W  # noqa: E402

OUT = HERE
SPENT = set(range(0, 32))
BAND_NOV = (0.2, 0.9)
BAND_EXP = (-0.8, -0.1)
DAY = 270
DAYS, PER_DAY, PROBE_REPS = 15, 4, 10
NULL = {"GAMMA_L": 0.0, "GAMMA_R": 0.0}  # mechanisms.yaml cognitive-load null_model
MIRROR_ANCHORS = [
    "n_un = n_un + (w.item_ext[item] if EXT_ALL_ROUTES else np.where(route, 0, w.item_ext[item]))",
    "over = np.maximum(0.0, np.where(assist, np.maximum(0, un - 2), un) + 0.3 * n_auto - cap)",
    "- GAMMA_R * over",
    "gain = (G_PRACTICE * rate(w, idx) * (1 / (1 + np.exp(-(1.5 + tau)))) * np.exp(-GAMMA_L * overload)",
    "mult = np.where(assist[m][:, None] & automated, 0.5, 1.0)",
    "w.theta[np.ix_(i, comps)] = th + 0.7 * gain[m][:, None] * mult * np.maximum(0, 1 - th / Lm)",
    "return 3.0 + 0.8 * self.b + CAP_GROWTH * (self.day + 360 * self.cycle) / 180",
    "inner = np.where(auto, 0, 1 + E_INNER * np.maximum(0, 1 - frac)).sum(1)",
]


def d_between(a, b):  # patterns.d_between
    return float((a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))


def run_world(seed, consts=None, plant_k=0.0, loc=-0.3, return_arrays=False, check_held=True):
    """One block run. consts: world.py constants for this run; plant_k: a planted assistance x prior-knowledge
    crossover on the gain (detection floor only): assisted learners gain an extra
    k x G_PRACTICE x rate x (1 - 2 frac0) x (1 - frac) on each component per practice attempt (frac0: planted prior
    knowledge; amendment 1)."""
    assert seed in SPENT, f"seed {seed} is not a spent seed"
    consts = consts or {}
    saved = {k: getattr(W, k) for k in consts}
    try:
        for k, v in consts.items():
            setattr(W, k, v)
        w = W.build(seed)
        n = W.N_LEARNERS
        d = W.SCIENCE
        e = next(ix for ix, (dd, comps) in enumerate(w.hyper)
                 if dd == W.SCIENCE and comps == tuple(W.comp(W.SCIENCE, q) for q in (3, 4)))
        comps = list(w.hyper[e][1])
        sched = np.random.default_rng([seed, 7301])
        L0 = w.limit().copy()
        z = sched.normal(size=n)
        frac0 = 1 / (1 + np.exp(-(loc + 1.6 * z[:, None] + 0.4 * sched.normal(size=(n, len(comps))))))
        w.theta[:, comps] = frac0 * L0[:, comps]
        w.limit = lambda: L0  # coupling held: the limit is frozen at its build value
        w.day = DAY
        held = {k: v.copy() for k, v in vars(w).items() if isinstance(v, np.ndarray) and k != "theta"}
        theta_other = np.delete(w.theta, comps, axis=1).copy()

        def restore():
            for k, v in held.items():
                np.copyto(getattr(w, k), v)

        every = np.arange(n)
        ks, es = np.full(n, -1), np.full(n, e)

        def probe():
            out = []
            for _ in range(PROBE_REPS):
                tau = W.effort(w, every, d)
                restore()
                out.append(W.attempt(w, every, d, ks, es, learn=False, log=False, tau=tau, help_ok=False))
                restore()
            return np.mean(out, 0)

        pre = probe()
        assist = sched.random(n) < 0.5
        for _ in range(DAYS):
            tau = W.effort(w, every, d)
            restore()
            for _ in range(PER_DAY):
                if plant_k:
                    th0 = w.theta[:, comps].copy()
                    r = W.rate(w, every)
                W.attempt(w, every, d, ks, es, assist=assist, learn=True, log=False, tau=tau, help_ok=False)
                restore()
                if plant_k:
                    fr = th0 / L0[:, comps]
                    # amendment 1: the crossover is set by PRIOR knowledge (frac0), not the current level (run 1's
                    # plant crossed its own pivot as novices learned, so it planted the wrong sign; README)
                    extra = plant_k * W.G_PRACTICE * r[:, None] * (1 - 2 * frac0) * np.maximum(0, 1 - fr)
                    w.theta[:, comps] += np.where(assist[:, None], extra, 0.0)
                    w.theta[:, comps] = np.maximum(w.theta[:, comps], 0.0)
        post = probe()
        if check_held:
            for k, v in held.items():
                assert np.array_equal(getattr(w, k), v, equal_nan=True), f"held state moved: {k}"
            assert np.array_equal(np.delete(w.theta, comps, axis=1), theta_other), "theta moved off the unit"
        lo, hi = np.quantile(pre, [1 / 3, 2 / 3])
        nov, exp_ = pre <= lo, pre >= hi
        gain_frac = (w.theta[:, comps] / L0[:, comps] - frac0).mean(1)
        res = {"seed": seed,
               "P4_novice": d_between(post[nov & assist], post[nov & ~assist]),
               "P4_expert": d_between(post[exp_ & assist], post[exp_ & ~assist]),
               "P4_n_novice": int(nov.sum()), "P4_n_expert": int(exp_.sum()),
               "gain_assisted_minus_not_novice": float(gain_frac[nov & assist].mean() - gain_frac[nov & ~assist].mean()),
               "gain_assisted_minus_not_expert": float(gain_frac[exp_ & assist].mean() - gain_frac[exp_ & ~assist].mean()),
               "pre_mean": float(pre.mean())}
        if return_arrays:
            res["_arrays"] = (pre, post, assist)
        return res
    finally:
        for k, v in saved.items():
            setattr(W, k, v)


def pooled_truth(arrs):
    """d on the pooled sample, terciles taken within each seed (as the reading does)."""
    pn, pe = [], []
    for pre, post, assist in arrs:
        lo, hi = np.quantile(pre, [1 / 3, 2 / 3])
        pn.append((post[pre <= lo], assist[pre <= lo]))
        pe.append((post[pre >= hi], assist[pre >= hi]))
    out = {}
    for key, parts in (("P4_novice", pn), ("P4_expert", pe)):
        p = np.concatenate([a for a, _ in parts]); s = np.concatenate([b for _, b in parts])
        out[key] = d_between(p[s], p[~s])
    return out


def _job(args):
    seed, kw = args
    return run_world(seed, **kw)


def _truth_job(args):
    seed, kw = args
    return run_world(seed, return_arrays=True, **kw)["_arrays"]


def summary(rows, key):
    v = np.array([r[key] for r in rows])
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)), "se": float(v.std(ddof=1) / np.sqrt(len(v))),
            "n_seeds": len(v), "values": [float(x) for x in v]}


KEYS = ("P4_novice", "P4_expert")
FLOOR_K = (0.0, 0.25, 0.3, 0.5, 1.0, 2.0, 4.0, 8.0)  # 0.3 added by amendment 2 (README)


def floor(pool):
    src = (MODEL / "world.py").read_text()
    mirror = {a: (a in src) for a in MIRROR_ANCHORS}
    out = {"mirror": mirror, "mirror_ok": all(mirror.values()), "worlds": {}}
    for k in FLOOR_K:
        kw = dict(consts=NULL, plant_k=k)
        truth = pooled_truth(list(pool.map(_truth_job, [(s, kw) for s in range(20, 32)])))
        rows = list(pool.map(_job, [(s, kw) for s in range(10, 20)]))
        wv = {"k": k, "truth_pooled_18000": truth}
        for key in KEYS:
            rd = summary(rows, key)
            wv[key] = {"read": rd, "within": abs(rd["mean"] - truth[key]) <= max(2 * rd["se"], 0.02)}
        out["worlds"][f"P_k={k}"] = wv
    p0 = out["worlds"]["P_k=0.0"]
    sep = {key: [] for key in KEYS}
    for name, wv in out["worlds"].items():
        if wv["k"] == 0.0:
            continue
        for key in KEYS:
            r0, r = p0[key]["read"], wv[key]["read"]
            z = (r["mean"] - r0["mean"]) / np.sqrt(r0["se"] ** 2 + r["se"] ** 2)
            wv[key]["z_vs_P0"] = float(z)
            if abs(z) >= 3:
                sep[key].append(abs(wv["truth_pooled_18000"][key] - p0["truth_pooled_18000"][key]))
    out["smallest_separated_shift"] = {key: (min(v) if v else None) for key, v in sep.items()}
    out["all_within"] = all(wv[key]["within"] for wv in out["worlds"].values() for key in KEYS)
    out["floor_ok"] = bool(out["mirror_ok"] and out["all_within"]
                           and all(v is not None and v <= 0.15 for v in out["smallest_separated_shift"].values()))
    out["verdict"] = "FLOOR PASSES" if out["floor_ok"] else (
        "INSTRUMENT FAILED (mirror)" if not out["mirror_ok"] else "INSTRUMENT FAILED")
    return out


WORLDS = {
    "N0_base": {},
    "N1_null_no_load": dict(consts=NULL),
    "N2_learning_route_only": dict(consts={"GAMMA_R": 0.0}),
    "N3_response_route_only": dict(consts={"GAMMA_L": 0.0}),
    "S1_more_experts": dict(loc=0.5),
}


def verdict(n0, n1):
    inside = lambda m, b: b[0] <= m <= b[1]
    in0 = {k: inside(n0[k]["mean"], b) for k, b in (("P4_novice", BAND_NOV), ("P4_expert", BAND_EXP))}
    in1 = {k: inside(n1[k]["mean"], b) for k, b in (("P4_novice", BAND_NOV), ("P4_expert", BAND_EXP))}
    if all(in1.values()):
        return "NULL PASSES: NOT DISCRIMINATING", in0, in1
    if all(in0.values()):
        return "PASSES RIG 1", in0, in1
    parts = []
    for k, b in (("P4_novice", BAND_NOV), ("P4_expert", BAND_EXP)):
        if not in0[k]:
            parts.append(f"{k} {'above' if n0[k]['mean'] > b[1] else 'below'} band")
    return "FAILS RIG 1 (" + "; ".join(parts) + ")", in0, in1


def rig1(pool):
    out = {"bands": {"P4_novice": BAND_NOV, "P4_expert": BAND_EXP}, "worlds": {}}
    for name, kw in WORLDS.items():
        rows = list(pool.map(_job, [(s, kw) for s in range(0, 10)]))
        out["worlds"][name] = {key: summary(rows, key) for key in
                               ("P4_novice", "P4_expert", "gain_assisted_minus_not_novice",
                                "gain_assisted_minus_not_expert", "pre_mean")}
    n0, n1 = out["worlds"]["N0_base"], out["worlds"]["N1_null_no_load"]
    v, in0, in1 = verdict(n0, n1)
    out["verdict"], out["N0_inside"], out["N1_inside"] = v, in0, in1
    out["edge"] = {k: bool(min(abs(n0[k]["mean"] - b[0]), abs(n0[k]["mean"] - b[1])) <= n0[k]["sd"])
                   for k, b in (("P4_novice", BAND_NOV), ("P4_expert", BAND_EXP))}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--rig1", action="store_true")
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args(argv)
    if a.smoke:  # mechanics only: timing and the held-state check; no statistic is printed
        t = time.time()
        run_world(31)
        print(json.dumps({"seconds_per_run": round(time.time() - t, 1), "held_state_check": "passed"}))
        return 0
    with ProcessPoolExecutor(a.workers) as pool:
        if a.floor:
            r = floor(pool)
            (OUT / "floor.json").write_text(json.dumps(r, indent=1))
            print(json.dumps({k: v for k, v in r.items() if k != "worlds"}, indent=1))
            for name, wv in r["worlds"].items():
                print(name, {key: (round(wv["truth_pooled_18000"][key], 3), round(wv[key]["read"]["mean"], 3),
                                   round(wv[key]["read"]["se"], 3), wv[key]["within"],
                                   round(wv[key].get("z_vs_P0", 0), 1)) for key in KEYS})
        if a.rig1:
            fl = json.loads((OUT / "floor.json").read_text()) if (OUT / "floor.json").exists() else {}
            if not fl.get("floor_ok"):
                raise SystemExit("floor has not passed: rig 1 is not run (traces/cogload_rig1/README.md)")
            r = rig1(pool)
            (OUT / "rig1.json").write_text(json.dumps(r, indent=1))
            for k, v in r["worlds"].items():
                print(k, {m: (round(s["mean"], 3), round(s["sd"], 3)) for m, s in v.items()})
            print(r["verdict"], {k: "EDGE" for k, e in r["edge"].items() if e})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
