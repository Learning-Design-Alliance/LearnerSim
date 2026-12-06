"""
Familiarity-recognition alone: rig-1 isolation harness, schedule mode, on the response-format contrast LA
(traces/familiarity_rig1/README.md holds the rules, verdict strings and priors, committed before any run).

Block: familiarity-recognition's five units merged (out/ledger/subsystems-phase.json): B13 (H refutation_lesson),
B17 (H restudy), B28 (P1 lesson), B38 (P3 attempt: response), B50 (P4 attempt: learning), plus the familiarity lines
of decay_to (forgetting at FAM_HALF_X x the component's half-life, floor ROLE_FLOOR_FAM x FLOOR_FRAC x peak), which
mechanisms.yaml names in the mechanism's current_form. The merged block holds every unit the mechanism has.

The mechanism's own statements are driven through world.py's own functions:
- init: w.fam = clip(theta / limit) (build's rule), applied to the planted theta;
- lesson gain: case_lesson(..., "tell") (the P1 lesson and refutation-lesson statement fam += FAM_LESSON (1 - fam));
- exposure gain: restudy() (fam += FAM_G (1 - fam), the same statement the P4 attempt and H restudy units carry);
- forgetting: decay_to() (familiarity lines);
- recognition on multiple choice: test_score() -> response.observed(q, mc, FAM_REC, fam, 1 - lure).

Boundary inputs, held:
- knowledge state (bus): theta on the eight maths components PLANTED per learner from a schedule stream independent of
  the world: frac = sigmoid(loc + 1.6 z_i + 0.4 e_ic), theta = frac x L0; the limit frozen at its build value (coupling
  held). theta, peak, span, half and every other state array except fam, fam_peak, last_prac and decay_cal are
  restored after every call, so recall q is held and only familiarity moves. A held-state check asserts it.
- schedule: component q taught at school day 45 q (one lesson), then EXPOSURES re-exposures on days spaced evenly
  through its 45 days; forgetting applied in calendar order; the test sitting at day 359 (year end, as la_formats),
  or after a further GAP calendar days with no exposure (the descriptive retention reading).
- observation (observation-measurement, option-elimination, discrimination, test effort): test_score's own code with
  its inputs held (value, state and the rest at build values), so a pass moves familiarity-recognition's rung only.

Statistic: patterns.la_formats's: LA_diff = (mean MC - mean CR) / sqrt of the mean of the two score variances, over
learners, the same 40 form-6101 maths items in both formats; LA_r disattenuated by odd/even split halves (report only).

Reads no corpus and no real data. Simulator seeds: spent only (0-31). Changes world.py's module constants only inside
this process; no pinned file is edited.

    python3 traces/familiarity_rig1/familiarity_rig1.py --smoke   # mechanics only (timing, held-state check), no statistic
    python3 traces/familiarity_rig1/familiarity_rig1.py --floor   # mirror anchors, planted-recognition detection floor
    python3 traces/familiarity_rig1/familiarity_rig1.py --rig1    # the rig-1 worlds and the pre-stated verdict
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
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

OUT = HERE
SPENT = set(range(0, 32))
BAND = (_SB.lit("model/traces/familiarity_rig1/familiarity_rig1.py@56-1"), _SB.lit("model/traces/familiarity_rig1/familiarity_rig1.py@56-2"))  # LA_diff, targets.yaml (Breuer et al. 2023; clauses dir and size soft, fit-band)
EXPOSURES = 6
TEST_DAY = 359
GAP = 28  # calendar days, descriptive retention reading (flight 2's weeks)
N_ITEMS, FORM = 40, 6101
NULL = {"FAM_REC": 0.0}  # consolidate.py no_familiarity
HELD_MOVING = {"fam", "fam_peak", "last_prac"}
MIRROR_ANCHORS = [
    "w.fam = np.clip(theta / w.limit(), 0, 1)",
    "w.fam[:, ks] += FAM_LESSON * (1 - w.fam[:, ks])",
    "w.fam[idx, k] += FAM_LESSON * (1 - w.fam[idx, k])",
    "w.fam[idx, k] += FAM_G * (1 - w.fam[idx, k])",
    "w.fam[i, k] += FAM_G * (1 - w.fam[i, k])  # seeing the answer still builds familiarity",
    "fam_f = FAM_REC * w.fam[idx, k_c] * (1 - w.lure[item])",
    "hf = FAM_HALF_X * w.half",
    "w.fam = np.where(used & (w.fam > floor_f), floor_f + (w.fam - floor_f) * factor_f, w.fam)",
    "p = RSP.observed(q, fmt == \"mc\", FAM_REC, np.take_along_axis(w.fam, k, 1), (1 - lure), options=options)",
]
RSP_ANCHOR = "rec = rec * f"


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def halves(y):  # patterns.halves
    a, b = y[:, 0::2].mean(1), y[:, 1::2].mean(1)
    r = corr(a, b)
    return 2 * r / (1 + r)


def la_stats(mc, cr):  # patterns.la_formats's statistic
    sm, sc = mc.mean(1), cr.mean(1)
    pooled = np.sqrt((sm.var(ddof=1) + sc.var(ddof=1)) / 2)
    return {"LA_diff": float((sm.mean() - sc.mean()) / pooled),
            "LA_r": float(corr(sm, sc) / np.sqrt(halves(mc) * halves(cr))),
            "mc_mean": float(sm.mean()), "cr_mean": float(sc.mean())}


def run_world(seed, consts=None, loc=0.0, plant=None, return_arrays=False, check_held=True):
    """One block run. consts: world.py constants for this run. plant (detection floor only): a planted recognition
    share r, with the null on: after the schedule every maths familiarity is set to 1 and FAM_REC to r for the test,
    so a learner who fails to recall recognises the keyed answer with chance r (1 - lure)."""
    assert seed in SPENT, f"seed {seed} is not a spent seed"
    consts = dict(consts or {})
    saved = {k: getattr(W, k) for k in list(consts) + ["FAM_REC"]}
    try:
        for k, v in consts.items():
            setattr(W, k, v)
        w = W.build(seed)
        n = W.N_LEARNERS
        comps = [W.comp(W.MATHS, q) for q in range(W.PER_DOMAIN)]
        sched = np.random.default_rng([seed, 7401])
        L0 = w.limit().copy()
        z = sched.normal(size=n)
        frac0 = 1 / (1 + np.exp(-(loc + 1.6 * z[:, None] + 0.4 * sched.normal(size=(n, len(comps))))))
        w.theta[:, comps] = frac0 * L0[:, comps]
        w.limit = lambda: L0
        w.fam = np.clip(w.theta / w.limit(), 0, 1)  # build's init rule on the planted theta
        w.fam_peak = w.fam.copy()
        held = {k: v.copy() for k, v in vars(w).items() if isinstance(v, np.ndarray) and k not in HELD_MOVING}
        every = np.arange(n)

        def restore():
            for k, v in held.items():
                np.copyto(getattr(w, k), v)

        events = []  # (school day, kind, component)
        for q, k in enumerate(comps):
            d0 = q * W.DAYS_PER_COMP
            events.append((d0, "lesson", k))
            for j in range(EXPOSURES):
                events.append((d0 + 1 + int(j * (W.DAYS_PER_COMP - 1) / EXPOSURES), "expose", k))
        for day, kind, k in sorted(events):
            w.day = day
            W.decay_to(w, W.calendar(day))
            restore()
            if kind == "lesson":
                W.case_lesson(w, every, k, "tell")
            else:
                W.restudy(w, every, k)
            restore()
        w.day = TEST_DAY
        W.decay_to(w, W.calendar(TEST_DAY))
        restore()
        res = {"seed": seed}
        fam_end = w.fam[:, comps].copy()

        def sitting(tag):
            if plant is not None:
                np.copyto(w.fam[:, comps], 1.0)
                W.FAM_REC = plant
            b = W.branch(w)
            mc = W.test_score(b, W.MATHS, form=FORM, fmt="mc", raw=True, n_items=N_ITEMS, upto=W.PER_DOMAIN - 1)[0]
            cr = W.test_score(b, W.MATHS, form=FORM, fmt="cr", raw=True, n_items=N_ITEMS, upto=W.PER_DOMAIN - 1)[0]
            s = la_stats(mc, cr)
            res.update({f"{k}{tag}": v for k, v in s.items()})
            # LB-shaped descriptive reading: recognition as share known, (p - .25)/.75, over recall
            kn = (s["mc_mean"] - 0.25) / 0.75
            res[f"known_over_recall{tag}"] = float(kn / max(s["cr_mean"], 1e-9))
            return mc, cr

        arrays = sitting("")
        res["fam_mean"] = float(fam_end.mean())
        if plant is None:
            W.decay_to(w, W.calendar(TEST_DAY) + GAP)
            restore()
            res["fam_mean_gap"] = float(w.fam[:, comps].mean())
            sitting("_gap")
        if check_held:
            for k, v in held.items():
                assert np.array_equal(getattr(w, k), v, equal_nan=True), f"held state moved: {k}"
        if return_arrays:
            res["_arrays"] = arrays
        return res
    finally:
        for k, v in saved.items():
            setattr(W, k, v)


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


FLOOR_R = (0.0, 0.05, 0.1, 0.2, 0.4, 0.8)
SHIFT_LIMIT = 0.15  # amendment 1 (README): sized on the null's per-seed SD, .10


def floor(pool):
    src = (MODEL / "world.py").read_text()
    mirror = {a: (a in src) for a in MIRROR_ANCHORS}
    mirror[RSP_ANCHOR] = RSP_ANCHOR in (MODEL / "response.py").read_text()
    out = {"mirror": mirror, "mirror_ok": all(mirror.values()), "worlds": {}}
    for r in FLOOR_R:
        kw = dict(consts=NULL, plant=r)
        arrs = list(pool.map(_truth_job, [(s, kw) for s in range(20, 32)]))
        pooled = la_stats(np.concatenate([a for a, _ in arrs]), np.concatenate([b for _, b in arrs]))["LA_diff"]
        tr = summary([la_stats(a, b) for a, b in arrs], "LA_diff")  # amendment 1: seed-mean truth
        truth = tr["mean"]
        rows = list(pool.map(_job, [(s, kw) for s in range(10, 20)]))
        rd = summary(rows, "LA_diff")
        se_d = float(np.sqrt(rd["se"] ** 2 + tr["se"] ** 2))
        out["worlds"][f"P_r={r}"] = {"r": r, "truth_seedmean_12": truth, "truth_seedmean": tr,
                                     "truth_pooled_18000": pooled, "read": rd,
                                     "within": abs(rd["mean"] - truth) <= max(2 * se_d, 0.02)}
    p0 = out["worlds"]["P_r=0.0"]
    sep = []
    truths = [wv["truth_seedmean_12"] for wv in out["worlds"].values()]
    for wv in out["worlds"].values():
        if wv["r"] == 0.0:
            continue
        z = (wv["read"]["mean"] - p0["read"]["mean"]) / np.sqrt(p0["read"]["se"] ** 2 + wv["read"]["se"] ** 2)
        wv["z_vs_P0"] = float(z)
        if z >= 3:  # signed: a planted recognition share must RAISE LA_diff
            sep.append(wv["truth_seedmean_12"] - p0["truth_seedmean_12"])
    out["smallest_separated_shift"] = min(sep) if sep else None
    out["direction_ok"] = bool(all(b > a for a, b in zip(truths, truths[1:])))
    out["all_within"] = all(wv["within"] for wv in out["worlds"].values())
    out["floor_ok"] = bool(out["mirror_ok"] and out["all_within"] and out["direction_ok"]
                           and out["smallest_separated_shift"] is not None
                           and out["smallest_separated_shift"] <= SHIFT_LIMIT)
    out["shift_limit"] = SHIFT_LIMIT
    out["verdict"] = "FLOOR PASSES" if out["floor_ok"] else (
        "INSTRUMENT FAILED (mirror)" if not out["mirror_ok"] else
        "INSTRUMENT FAILED (direction)" if not out["direction_ok"] else "INSTRUMENT FAILED")
    return out


WORLDS = {
    "N0_base": {},
    "N1_null_no_familiarity": dict(consts=NULL),
    "N2_fam_forgets_like_recall": dict(consts={"FAM_HALF_X": 1.0}),
    "N3_no_exposure_gain": dict(consts={"FAM_G": 0.0, "FAM_LESSON": 0.0}),
    "S1_lower_knowledge": dict(loc=-1.0),
}
READ = ("LA_diff", "LA_r", "mc_mean", "cr_mean", "known_over_recall", "fam_mean",
        "LA_diff_gap", "mc_mean_gap", "cr_mean_gap", "known_over_recall_gap", "fam_mean_gap")


def verdict(n0, n1):
    inside = lambda m: BAND[0] <= m <= BAND[1]
    if n0["LA_diff"]["mean"] <= n1["LA_diff"]["mean"]:
        return "INSTRUMENT FAILED (sign: familiarity does not raise LA_diff)"
    if inside(n1["LA_diff"]["mean"]):
        return "NULL PASSES: NOT DISCRIMINATING"
    m = n0["LA_diff"]["mean"]
    if inside(m):
        return "PASSES RIG 1"
    return f"FAILS RIG 1 (LA_diff {'above' if m > BAND[1] else 'below'} band)"


def rig1(pool):
    out = {"band": BAND, "worlds": {}}
    for name, kw in WORLDS.items():
        rows = list(pool.map(_job, [(s, kw) for s in range(0, 10)]))
        out["worlds"][name] = {key: summary(rows, key) for key in READ}
    n0, n1 = out["worlds"]["N0_base"], out["worlds"]["N1_null_no_familiarity"]
    out["verdict"] = verdict(n0, n1)
    out["edge"] = {nm: bool(min(abs(out["worlds"][nm]["LA_diff"]["mean"] - b) for b in BAND)
                            <= out["worlds"][nm]["LA_diff"]["sd"]) for nm in ("N0_base", "N1_null_no_familiarity")}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--rig1", action="store_true")
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    if a.smoke:
        t = time.time()
        r = run_world(31)
        print(json.dumps({"seconds": round(time.time() - t, 1), "held_state_check": "passed",
                          "keys": sorted(r)}, indent=1))
        return
    with ProcessPoolExecutor(a.workers) as pool:
        if a.floor:
            res = floor(pool)
            (OUT / "floor.json").write_text(json.dumps(res, indent=1))
            print(res["verdict"], res["smallest_separated_shift"], res["direction_ok"], res["all_within"])
        if a.rig1:
            fl = json.loads((OUT / "floor.json").read_text()) if (OUT / "floor.json").exists() else {}
            if fl.get("verdict") != "FLOOR PASSES":
                sys.exit("rig 1 refused: floor.json does not say FLOOR PASSES")
            res = rig1(pool)
            (OUT / "rig1.json").write_text(json.dumps(res, indent=1))
            print(res["verdict"])
            for nm, wv in res["worlds"].items():
                print(nm, {k: round(wv[k]["mean"], 3) for k in READ})


if __name__ == "__main__":
    main()
