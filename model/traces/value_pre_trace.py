"""V8E_r_value_pre path trace on the c2 value stack (spent seeds 0-4; exploration, not counted; 2026-11-04).

Question: V8E_r_value_pre = corr(readout(value_maths at the start of year 2, rel .80), maths pre-test at the start of
year 2) reads ~.30-.31 on the c2 stack, at/above its ceiling .30 (targets.py). Under V8F, value has no memory: every
week world.v8f_value recomputes it as SIG0 [sqrt(HS) z(T) + CS z(r) + CP z(P - Pc) + CA z(f_bach) + rest z(S)], with
T = WT z(bbar) + WC z(C) + sqrt(1 - WT^2 - WC^2) e. So cov(value, pre) splits exactly into one term per part; this
script measures each part's share of corr(value, pre), and splits the achievement part f_bach into what is left of its
day-0 draw and what accumulated from accuracy feedback since.

How: patterns.main() runs unchanged (full size) under the arm's OVERRIDE; nothing in world.py / patterns.py is edited.
In-memory hooks only: world.build (main world id; day-0 parts), world.school_day (parts on the first main-world school
day from SUMMER_AT, i.e. the state patterns.py snapshots as value_y2, before that day's events), patterns.v8e_stats
(value_y2, pre, the statistic as patterns.py computes it). patterns JSON goes to the working copy (out/ untouched);
per-learner arrays (synthetic) to $VPT_DIR (working copy), never the repo.

Run:  OMP_NUM_THREADS=1 python3 traces/value_pre_trace.py --arm gb625 --seed 0
      python3 traces/value_pre_trace.py --report
"""
import argparse
import io
import os
import sys
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1"
R = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25"
C2 = R + ",V8E2_PSI=0.0,V8F_CA=0.30,V8F_BI=0.40"
ARMS = {"ref": C2 + "," + H, "gb625": C2 + ",GAME_HARD=2.0,GAME_BASE=-6.25," + H}
SEEDS = [0, 1, 2, 3, 4]
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
DIR = Path(os.environ.get("VPT_DIR", str(layout.scratch('vpt'))))

ap = argparse.ArgumentParser()
ap.add_argument("--arm", choices=list(ARMS))
ap.add_argument("--seed", type=int)
ap.add_argument("--report", action="store_true")
args = ap.parse_args()


def parts(W, w, np):
    """The parts of v8f_value, recomputed without draws (same algebra as world.v8f_value), maths domain."""
    M = W.MATHS
    z = lambda x: (x - x.mean(0)) / (x.std(0) + 1e-9)
    sv = w.beta - w.f_bach
    bz = z(w.f_bbar)
    r = sv - bz * (z(sv) * bz).mean(0) * sv.std(0)
    Pp = w.tsup + w.v8_u
    Pc = (np.bincount(w.cls, weights=Pp) / np.bincount(w.cls))[w.cls]
    rest_t = np.sqrt(max(0.0, 1 - W.V8F_WT ** 2 - W.V8F_WC ** 2))
    T = W.V8F_WT * bz + W.V8F_WC * z(w.f_C)[:, None] + rest_t * w.f_e
    return {"T": z(T)[:, M], "bbar": bz[:, M], "C": z(w.f_C), "e": w.f_e[:, M], "r": z(r)[:, M],
            "sup": z(Pp - Pc), "ach": z(w.f_bach)[:, M], "S": z(w.f_S)[:, M], "bach_raw": w.f_bach[:, M].copy(),
            "sv_raw": sv[:, M].copy(), "tsup": w.tsup.copy(), "beta": w.beta[:, M].copy(), "value": w.value[:, M].copy(),
            "theta": w.theta[:, W.comp(M, 0):W.comp(M, 0) + W.PER_DOMAIN].mean(1)}


def run(arm, seed):
    os.environ["OVERRIDE"] = ARMS[arm]
    os.environ.pop("TAG", None)
    sys.path.insert(0, str(HERE))
    sys.argv = ["patterns.py", "--seed", str(seed)]
    import numpy as np
    import world as W
    import patterns as P
    rec = {"main": None}
    build0, day0, v8e0 = W.build, W.school_day, P.v8e_stats

    def build(*a, **k):
        w = build0(*a, **k)
        if rec["main"] is None:
            rec["main"] = id(w)
            rec["d0"] = parts(W, w, np)
        return w

    def school_day(w, *a, **k):
        if id(w) == rec["main"] and w.day >= W.SUMMER_AT and "y2" not in rec:
            rec["y2"] = parts(W, w, np)
            rec["y2_day"] = w.day
        return day0(w, *a, **k)

    def v8e(v8, pre, post, start_full):
        out = v8e0(v8, pre, post, start_full)
        rec["stat"] = out["V8E_r_value_pre"]
        rec["value_y2"], rec["pre"], rec["start_full"] = v8["value_y2"].copy(), np.asarray(pre, float), np.asarray(start_full, float)
        rec["value_day0"] = v8["value_day0"].copy()
        rec["ach_to_value"] = out["V8E_ach_to_value"]
        return out

    class _Out:
        def __init__(self, *_): pass
        def with_name(self, _): return DIR / "patterns-json"

    W.build, W.school_day, P.v8e_stats, P.Path = build, school_day, v8e, _Out
    (DIR / "patterns-json").mkdir(parents=True, exist_ok=True)
    with redirect_stdout(io.StringIO()):
        P.main()
    a = {"stat": rec["stat"], "ach_to_value": rec["ach_to_value"], "pre": rec["pre"], "start_full": rec["start_full"],
         "value_y2": rec["value_y2"], "value_day0": rec["value_day0"], "SIG0": W.V8E_SIG0, "y2_day": rec["y2_day"],
         "w_HS": W.V8F_HS, "w_CS": W.V8F_CS, "w_CP": W.V8F_CP, "w_CA": W.V8F_CA, "w_WT": W.V8F_WT, "w_WC": W.V8F_WC}
    for t in ("d0", "y2"):
        for k, v in rec[t].items():
            a[f"{t}_{k}"] = v
    np.savez(DIR / f"{arm}-seed{seed}.npz", **a)
    err = float(np.abs(rec["y2"]["value"] - rec["value_y2"]).max())
    print(arm, seed, "V8E_r_value_pre", round(float(rec["stat"]), 4), "snapshot match max|dv|", err)


def report():
    import numpy as np
    c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
    z = lambda x: (x - x.mean()) / x.std()
    for arm in ARMS:
        rows = []
        for s in SEEDS:
            f = DIR / f"{arm}-seed{s}.npz"
            if not f.exists():
                continue
            d = dict(np.load(f))
            pre = z(d["pre"])
            HS, CS, CP, CA, WT, WC = (float(d[k]) for k in ("w_HS", "w_CS", "w_CP", "w_CA", "w_WT", "w_WC"))
            rest = np.sqrt(max(0.0, 1 - HS - CS ** 2 - CP ** 2 - CA ** 2))
            wts = {"T": np.sqrt(HS), "r": CS, "sup": CP, "ach": CA, "S": rest}
            v = d["value_y2"] / float(d["SIG0"])
            recon = sum(wts[k] * d["y2_" + k] for k in wts)
            q = {"stat_patterns(readout)": float(d["stat"]), "r(value,pre) no readout": c(v, pre),
                 "recon_err": float(np.abs(recon - v).max()), "sd(value/SIG0)": float(v.std())}
            sdv = v.std()
            for k, wk in wts.items():  # exact additive shares of corr(v, pre)
                q[f"share {k} (w={wk:.3f})"] = float(wk * np.mean(d["y2_" + k] * pre) / sdv)
                q[f"  r({k},pre)"] = c(d["y2_" + k], pre)
            # trait: its three inputs (weights inside z(T))
            Traw = WT * d["y2_bbar"] + WC * d["y2_C"] + np.sqrt(1 - WT ** 2 - WC ** 2) * d["y2_e"]
            for k, wk in (("bbar", WT), ("C", WC), ("e", np.sqrt(1 - WT ** 2 - WC ** 2))):
                q[f"  T<-{k} share of corr"] = float(np.sqrt(HS) * wk * np.mean(d["y2_" + k] * pre) / Traw.std() / sdv)
            # achievement part: what is left of its day-0 draw vs accumulated since (OLS of bach_y2 on bach_d0)
            b0, b2 = d["d0_bach_raw"], d["y2_bach_raw"]
            g = np.dot(b0 - b0.mean(), b2 - b2.mean()) / np.dot(b0 - b0.mean(), b0 - b0.mean())
            carry = g * (b0 - b0.mean())
            acc = (b2 - b2.mean()) - carry
            q["  ach: r(bach_d0, bach_y2)"] = c(b0, b2)
            q["  ach: r(bach_d0, pre)"] = c(b0, pre)
            q["  ach: share via day-0 carry"] = float(CA * np.mean(carry * pre) / b2.std() / sdv)
            q["  ach: share via feedback since"] = float(CA * np.mean(acc * pre) / b2.std() / sdv)
            q["r(value_day0, pre)"] = c(d["value_day0"], pre)
            q["r(value_day0, start_full)"] = c(d["value_day0"], d["start_full"])
            q["r(tsup, pre)"] = c(d["y2_tsup"], pre)
            q["r(sv_raw, pre)"] = c(d["y2_sv_raw"], pre)
            q["r(beta, pre)"] = c(d["y2_beta"], pre)
            q["r(theta, pre)"] = c(d["y2_theta"], pre)
            q["r(ach, theta)"] = c(d["y2_ach"], d["y2_theta"])
            q["V8E_ach_to_value"] = float(d["ach_to_value"])
            rows.append(q)
        if not rows:
            continue
        print(f"\n## arm {arm} ({len(rows)} seeds): mean [per-seed]")
        for k in rows[0]:
            vals = [r[k] for r in rows]
            print(f"{k:38s} {np.mean(vals):+.3f}   [" + " ".join(f"{x:+.3f}" for x in vals) + "]")


if args.report:
    report()
else:
    run(args.arm, args.seed)
