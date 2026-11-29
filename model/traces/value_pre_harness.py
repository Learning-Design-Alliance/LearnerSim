"""V8E_r_value_pre and V8E_ach_to_value at the sources' reliabilities (rival 1 of traces/value_pre_trace.md), and the
reverse-path rival V8F_AV = 0 (spent seeds 0-4; exploration, not counted; 2026-11-04).

Question: is r(value, pre) = .309 against the ceiling .30 a harness artefact? patterns.v8e_stats reads value through
readout(rel .80) against the observed 40-item pre-test; the band (.12, .30) is observed-scale (blind target review
2026-11-03): Garon-Carrier 2016 (motivation alpha .75-.81 quoted from Guay 2010; achievement alpha CAT .76 G2, .81 G4),
Lepper 2005 and TIMSS 2019 G4 (test reliabilities not read). V8E_ach_to_value's source is a latent CLPM (both sides
latent), while the harness reads latent value against the observed pre-test.

How: patterns.main() runs unchanged (full size) under the arm's OVERRIDE; nothing in world.py / patterns.py is edited.
In-memory hooks only: world.test_score is wrapped so that a main-world default maths test also returns its item matrix
(same call, raw=True, same draws, so the stream and every statistic are unchanged; checked against the stored value);
patterns.v8e_stats is wrapped to keep value_y2, value_end, pre, post and the item matrix of the pre-test. The pre-test's
own reliability is read from that matrix (odd/even split-half, Spearman-Brown; and alpha), beside SIG_retest_r.
patterns JSON goes to the working copy (out/ untouched); per-learner arrays (synthetic) to $VPH_DIR, never the repo.

Run:  OMP_NUM_THREADS=1 python3 traces/value_pre_harness.py --arm gb625 --seed 0
      python3 traces/value_pre_harness.py --report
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
GB = C2 + ",GAME_HARD=2.0,GAME_BASE=-6.25"
ARMS = {"gb625": GB + "," + H, "gb625-av0": GB + ",V8F_AV=0.0," + H}
SEEDS = [0, 1, 2, 3, 4]
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
DIR = Path(os.environ.get("VPH_DIR", str(layout.scratch('vph'))))

ap = argparse.ArgumentParser()
ap.add_argument("--arm", choices=list(ARMS))
ap.add_argument("--seed", type=int)
ap.add_argument("--report", action="store_true")
args = ap.parse_args()


def run(arm, seed):
    os.environ["OVERRIDE"] = ARMS[arm]
    os.environ.pop("TAG", None)
    sys.path.insert(0, str(HERE))
    sys.argv = ["patterns.py", "--seed", str(seed)]
    import numpy as np
    import world as W
    import patterns as P
    rec = {"main": None, "raw": []}
    build0, ts0, v8e0 = W.build, W.test_score, P.v8e_stats

    def build(*a, **k):
        w = build0(*a, **k)
        if rec["main"] is None:
            rec["main"] = id(w)
        return w

    def test_score(w, d, n_items=40, upto=None, form=None, fmt="cr", dist=0.0, comps=None, select=True, raw=False,
                   options=4):
        if (id(w) == rec["main"] and d == W.MATHS and not raw and form is None and upto is None and comps is None
                and n_items == 40 and fmt == "cr" and dist == 0.0 and select and options == 4):
            y, _ = ts0(w, d, n_items, upto, form, fmt, dist, comps, select, True, options)
            rec["raw"].append((w.day, y.copy()))
            return y.mean(1)
        return ts0(w, d, n_items, upto, form, fmt, dist, comps, select, raw, options)

    def v8e(v8, pre, post, start_full):
        out = v8e0(v8, pre, post, start_full)
        rec.update(stat=out["V8E_r_value_pre"], a2v=out["V8E_ach_to_value"], value_y2=v8["value_y2"].copy(),
                   value_end=v8["value_end"].copy(), pre=np.asarray(pre, float), post=np.asarray(post, float),
                   level_y2=np.asarray(v8["level_y2"], float))
        return out

    class _Out:
        def __init__(self, *_): pass
        def with_name(self, _): return DIR / "patterns-json" / f"{arm}-seed{seed}"  # a directory: patterns writes into it

    W.build, W.test_score, P.v8e_stats, P.Path = build, test_score, v8e, _Out
    (DIR / "patterns-json").mkdir(parents=True, exist_ok=True)
    with redirect_stdout(io.StringIO()):
        P.main()
    items = [y for _, y in rec["raw"] if np.array_equal(y.mean(1), rec["pre"])]
    if len(items) != 1:
        raise SystemExit(f"pre-test item matrix not identified uniquely ({len(items)} matches)")
    np.savez(DIR / f"{arm}-seed{seed}.npz", stat=rec["stat"], a2v=rec["a2v"], value_y2=rec["value_y2"],
             value_end=rec["value_end"], pre=rec["pre"], post=rec["post"], level_y2=rec["level_y2"],
             items=items[0].astype(np.int8))
    print(arm, seed, "V8E_r_value_pre", round(float(rec["stat"]), 4), "ach_to_value", round(float(rec["a2v"]), 4))


def report():
    import numpy as np
    c = lambda a, b: float(np.corrcoef(a, b)[0, 1])

    def a2v(rvp, rve, rpe):
        """Standardised coefficient of pre in value_end ~ value_y2 + pre, from the three correlations
        (identical to patterns.coef on standardised columns)."""
        return (rpe - rve * rvp) / (1 - rvp ** 2)

    # source reliabilities (value scale alpha, achievement test reliability); NE = not read in the files cited
    SRC = {"Garon-Carrier G2 (a_v .75-.81 mid .78; CAT .76)": (.78, .76),
           "Garon-Carrier G4 (a_v .78; CAT .81)": (.78, .81),
           "Garon-Carrier G4, a_v at .75 (low)": (.75, .81),
           "Garon-Carrier G4, a_v at .81 (high)": (.81, .81),
           "Lepper/TIMSS-like (a_v .80; test .90, NE)": (.80, .90)}
    out = {}
    for arm in ARMS:
        rows = []
        for s in SEEDS:
            f = DIR / f"{arm}-seed{s}.npz"
            if not f.exists():
                continue
            d = dict(np.load(f))
            jd = DIR / "patterns-json" / f"{arm}-seed{s}"
            jd = jd if jd.exists() else DIR / "patterns-json" / f"{arm}-seed{s}.json"
            js = json.load(open(next(jd.glob("patterns-*.json"))))
            flat = {}

            def walk(x):
                for kk, vv in x.items():
                    if isinstance(vv, dict):
                        walk(vv)
                    elif isinstance(vv, (int, float)):
                        flat.setdefault(kk, vv)
            walk(js)
            Y = d["items"].astype(float)
            h1, h2 = Y[:, 0::2].mean(1), Y[:, 1::2].mean(1)
            rsh = c(h1, h2)
            k = Y.shape[1]
            alpha = k / (k - 1) * (1 - Y.var(0).sum() / Y.sum(1).var())
            rel_sb = 2 * rsh / (1 + rsh)
            rho_pre = rel_sb
            v, ve, pre, post, lev = d["value_y2"], d["value_end"], d["pre"], d["post"], d["level_y2"]
            rvp, rve, rpe = c(v, pre), c(v, ve), c(pre, ve)
            q = {"stat (patterns, readout draw)": float(d["stat"]), "r(value, pre) latent value": rvp,
                 "expected stat at readout .80 (x sqrt .8)": rvp * np.sqrt(.8),
                 "pre split-half (SB)": rel_sb, "pre alpha (KR-20)": alpha,
                 "SIG_retest_r": flat.get("SIG_retest_r", float("nan")),
                 "r(pre, level_y2)": c(pre, lev), "r(value, level_y2)": c(v, lev),
                 "r(value, true pre) = rvp / sqrt(rho_pre)": rvp / np.sqrt(rho_pre)}
            rlat = rvp / np.sqrt(rho_pre)
            for name, (av, rt) in SRC.items():
                q[f"at {name}"] = rlat * np.sqrt(av * rt)
            q["ach_to_value (patterns)"] = float(d["a2v"])
            q["ach_to_value check (formula)"] = a2v(rvp, rve, rpe)
            q["ach_to_value, pre disattenuated (latent CLPM)"] = a2v(rvp / np.sqrt(rho_pre), rve, rpe / np.sqrt(rho_pre))
            q["ach_to_value, pre -> level_y2 (true mean theta)"] = a2v(c(v, lev), rve, c(lev, ve))
            q["V8E_value_to_ach (patterns)"] = flat.get("V8E_value_to_ach", float("nan"))
            for kk in ("V8E5_effort_on_value_given_sc", "V8E_r_effort_pre", "V8E_r_value_beta", "G2_partial",
                       "P8_pre_post"):
                q[kk] = flat.get(kk, float("nan"))
            rows.append(q)
        if not rows:
            continue
        print(f"\n## arm {arm} ({len(rows)} seeds): mean [per-seed]")
        for kk in rows[0]:
            vals = [r[kk] for r in rows]
            print(f"{kk:52s} {np.mean(vals):+.3f}   [" + " ".join(f"{x:+.3f}" for x in vals) + "]")
        out[arm] = {kk: [r[kk] for r in rows] for kk in rows[0]}
    (DIR / "report.json").write_text(json.dumps(out, indent=1))


if args.report:
    report()
else:
    run(args.arm, args.seed)
