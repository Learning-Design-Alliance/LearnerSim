"""V8E_value_to_ach on the source's estimand (spent seeds 0-4; exploration, not counted; 2026-11-04).

Question: the harness row V8E_value_to_ach = coef(observed post | observed pre, latent value at the start of year 2)
reads ~.077 on c2 + GAME_HARD 2 + GAME_BASE -6.25 (traces/value_pre_harness.md). Its source (Garon-Carrier et al. 2016,
latent CLPM) reports value -> later maths of -.01 (G1 -> G2) and .02 (G2 -> G4), latent on both sides, achievement
controlled for ability (Block Design). The adversarial review (reviews/2026-11-04-adversary-value-family-reliabilities.md)
objects that the harness and the source estimate different quantities. This script computes the source's quantity in
the model: standardised coef of LATENT later maths on latent value, controlling LATENT prior maths and the ability
parameter b (world.build: learning rate RATE_B * b, capacity 0.8 b, ceiling exp(.25 b + .15 h)), at lags of about one
and two school years; then the same (a) without b, (b) with an observed test as the prior-maths control, and the part
of the path carried by practice effort and practice volume (product of coefficients).

Latent maths = mean theta over the maths components (the definition patterns.py uses for level_y2).

How: patterns.main() runs unchanged (full size) under the arm's OVERRIDE; nothing in world.py / patterns.py is edited.
In-memory hooks only: world.build (keeps the main world), world.school_day (on the main world at the snapshot days,
before that day's events: theta, value, cumulative maths retrievals and skips; effort and, on wave days, a default
maths test on a BRANCH, so the main stream is not drawn) and patterns.v8e_stats (end state, pre, post, and the stored
statistic, which must reproduce). patterns JSON to the working copy; per-learner arrays (synthetic) to $VTA_DIR.

Run:  OMP_NUM_THREADS=1 python3 traces/value_to_ach_latent.py --seed 0
      python3 traces/value_to_ach_latent.py --report
"""
import argparse
import io
import json
import os
import sys
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1"
R = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25"
C2 = R + ",V8E2_PSI=0.0,V8F_CA=0.30,V8F_BI=0.40"
ARM = C2 + ",GAME_HARD=2.0,GAME_BASE=-6.25," + H
SEEDS = [0, 1, 2, 3, 4]
SNAP = tuple(range(0, 360, 15)) + (85, 255)
WAVES = (0, 85, 255)  # observed test on a branch (day 180 uses the harness pre-test itself)
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
DIR = Path(os.environ.get("VTA_DIR", str(layout.scratch('vta'))))

ap = argparse.ArgumentParser()
ap.add_argument("--seed", type=int)
ap.add_argument("--report", action="store_true")
args = ap.parse_args()


def run(seed):
    os.environ["OVERRIDE"] = ARM
    os.environ.pop("TAG", None)
    sys.path.insert(0, str(HERE))
    sys.argv = ["patterns.py", "--seed", str(seed)]
    import numpy as np
    import world as W
    import patterns as P
    rec = {"main": None, "snap": {}}
    build0, day0, v8e0 = W.build, W.school_day, P.v8e_stats
    M = W.MATHS
    mc = slice(W.comp(M, 0), W.comp(M, 0) + W.PER_DOMAIN)

    def snap(w, with_test):
        b = W.branch(w)
        s = {"theta": w.theta[:, mc].mean(1).copy(), "value": w.value[:, M].copy(),
             "pracn": w.prac_n[:, mc].sum(1).astype(float), "skip": w.skipped[:, M].astype(float).copy(),
             "effort": W.effort(b, np.arange(W.N_LEARNERS), M)}
        if with_test:
            s["test"] = W.test_score(b, M)
        return s

    def build(*a, **k):
        w = build0(*a, **k)
        if rec["main"] is None:
            rec["main"] = w
        return w

    def school_day(w, *a, **k):
        if w is rec["main"] and w.day in SNAP and w.day not in rec["snap"]:
            rec["snap"][w.day] = snap(w, w.day in WAVES)
        return day0(w, *a, **k)

    def v8e(v8, pre, post, start_full):
        out = v8e0(v8, pre, post, start_full)
        rec["stat"] = out["V8E_value_to_ach"]
        rec["r_value_pre"] = out["V8E_r_value_pre"]
        rec["pre"], rec["post"] = np.asarray(pre, float), np.asarray(post, float)
        rec["value_y2"], rec["level_y2"] = v8["value_y2"].copy(), v8["level_y2"].copy()
        rec["snap"][360] = snap(rec["main"], False)
        return out

    class _Out:
        def __init__(self, *_): pass
        def with_name(self, _): return DIR / "patterns-json"

    W.build, W.school_day, P.v8e_stats, P.Path = build, school_day, v8e, _Out
    (DIR / "patterns-json").mkdir(parents=True, exist_ok=True)
    with redirect_stdout(io.StringIO()):
        P.main()
    w = rec["main"]
    a = {"stat": rec["stat"], "r_value_pre": rec["r_value_pre"], "pre": rec["pre"], "post": rec["post"],
         "value_y2": rec["value_y2"], "level_y2": rec["level_y2"], "b": w.b, "h": w.h, "pi": w.pi}
    for d, s in rec["snap"].items():
        for k, v in s.items():
            a[f"d{d}_{k}"] = v
    np.savez(DIR / f"seed{seed}.npz", **a)
    chk = float(np.abs(rec["snap"][180]["value"] - rec["value_y2"]).max()), \
        float(np.abs(rec["snap"][180]["theta"] - rec["level_y2"]).max())
    print("seed", seed, "V8E_value_to_ach", round(float(rec["stat"]), 4), "V8E_r_value_pre",
          round(float(rec["r_value_pre"]), 4), "day180 snapshot vs v8 max|d| (value, theta)", chk)


def report():
    import numpy as np
    s = lambda x: (x - x.mean()) / x.std()

    def coef(y, *xs):
        X = np.column_stack([np.ones(len(y))] + [s(x) for x in xs])
        return np.linalg.lstsq(X, s(y), rcond=None)[0][1:]

    rows = {}
    for seed in SEEDS:
        f = DIR / f"seed{seed}.npz"
        if not f.exists():
            continue
        d = dict(np.load(f))
        q = {}
        q["harness V8E_value_to_ach (stored)"] = float(d["stat"])
        q["harness recomputed: obs post | obs pre, value_y2"] = float(coef(d["post"], d["pre"], d["value_y2"])[1])
        b, h = d["b"], d["h"]
        lags = [(0, 180, "day 0 -> 180 (yr1 + summer)"), (85, 255, "day 85 -> 255 (~1 yr incl. summer)"),
                (180, 360, "day 180 -> end (yr2)"), (0, 360, "day 0 -> end (2 yrs)"), (85, 360, "day 85 -> end (~1.5 yrs)")]
        for t0, t1, lab in lags:
            th0, th1, v0 = d[f"d{t0}_theta"], d[f"d{t1}_theta"], d[f"d{t0}_value"]
            q[f"[{lab}] latent | latent prior + b"] = float(coef(th1, th0, b, v0)[2])
            q[f"[{lab}] latent | latent prior"] = float(coef(th1, th0, v0)[1])
            q[f"[{lab}] latent | latent prior + b + h"] = float(coef(th1, th0, b, h, v0)[3])
            q[f"[{lab}] r(value, b)"] = float(np.corrcoef(v0, b)[0, 1])
            obs0 = d["pre"] if t0 == 180 else d.get(f"d{t0}_test")
            if obs0 is not None:
                q[f"[{lab}] latent | OBS prior + b"] = float(coef(th1, obs0, b, v0)[2])
                q[f"[{lab}] latent | OBS prior"] = float(coef(th1, obs0, v0)[1])
            if t1 == 360 and obs0 is not None:
                q[f"[{lab}] OBS post | OBS prior (harness form)"] = float(coef(d["post"], obs0, v0)[1])
                q[f"[{lab}] OBS post | OBS prior + b"] = float(coef(d["post"], obs0, b, v0)[2])
            # mediation (product of coefficients), mediators over the interval [t0, t1)
            days = [t for t in sorted({int(k[1:].split("_")[0]) for k in d if k.startswith("d") and k.endswith("_effort")})
                    if t0 <= t < t1]
            eff = np.mean([d[f"d{t}_effort"] for t in days], axis=0)
            vol = d[f"d{t1}_pracn"] - d[f"d{t0}_pracn"]
            tot = coef(th1, th0, b, v0)[2]
            for mname, m in (("effort", eff), ("retrievals", vol)):
                a_ = coef(m, th0, b, v0)[2]
                cm = coef(th1, th0, b, v0, m)
                q[f"[{lab}] indirect via {mname} (a*b)"] = float(a_ * cm[3])
                q[f"[{lab}] direct given {mname}"] = float(cm[2])
            both = coef(th1, th0, b, v0, eff, vol)
            q[f"[{lab}] direct given effort+retrievals"] = float(both[2])
            q[f"[{lab}] total (check)"] = float(tot)
        rows[seed] = q
    if not rows:
        print("no seeds")
        return
    keys = list(next(iter(rows.values())))
    out = {}
    for k in keys:
        vals = np.array([rows[sd][k] for sd in rows if k in rows[sd]])
        se = float(vals.std(ddof=1) / np.sqrt(len(vals))) if len(vals) > 1 else float("nan")
        out[k] = {"mean": float(vals.mean()), "se": se, "per_seed": [float(x) for x in vals]}
        print(f"{k:62s} {vals.mean():+.3f} (SE {se:.3f})  [" + " ".join(f"{x:+.3f}" for x in vals) + "]")
    (DIR / "report.json").write_text(json.dumps(out, indent=1))


if args.report:
    report()
else:
    run(args.seed)
