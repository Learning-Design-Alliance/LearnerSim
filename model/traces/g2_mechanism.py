"""G2_partial mechanism trace (spent seeds 0-2; exploration, not counted; 2026-11-04).

Question (written before the run, out/audit/g2-mechanism.md): is G2_partial = corr(resid(gaming | pre), resid(post |
pre)) attenuated toward 0 when the value that drives gaming (GAME_VALUE, through value_units) shares variance with
prior achievement, so the pre-score residualisation absorbs part of gaming's association with the post score? And do
V8E2 and V8F move G2_partial through that channel?

How: patterns.main() runs unchanged, at full size (N_LEARNERS 1500), under each arm's OVERRIDE. Nothing in world.py,
patterns.py, score.py or targets.py is edited; three hooks are installed in memory only:
  - world.build records the main world's id (branches are other objects and are ignored);
  - world.school_day, on the main world from day SUMMER_AT on, records before the day's events (no draws): z(value) in
    maths (the cohort z, which is what value_units feeds GAME_VALUE when VALUE_UNITS is on), prior_z (GAME_PRIOR's input),
    frustration 1 - yesterday_acc (GAME_FRUST's input), and under V8F the z of each value component;
  - patterns.v5b_patterns is wrapped to capture lg, w, pre and post exactly as patterns.py passes them.
patterns.main's JSON is redirected to the scratch directory (out/ is not written). Per-learner arrays (synthetic) go to
$G2M_DIR (default: a scratch path), never to the repo. --report reads them and prints the tables.

Run:  OMP_NUM_THREADS=1 python3 traces/g2_mechanism.py --arm base --seed 0
      python3 traces/g2_mechanism.py --report
"""
import argparse
import io
import os
import sys
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
HARNESS = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1"
ARMS = {
    "base": HARNESS,
    "v8e5": "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1," + HARNESS,
    "c2": ("V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25,V8E2_PSI=0.0,V8F_CA=0.30,V8F_BI=0.40,"
           + HARNESS),
}
SEEDS = [0, 1, 2]
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
DIR = Path(os.environ.get("G2M_DIR", str(layout.scratch('g2m'))))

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
    M = W.MATHS
    rec = {"main": None, "z": [], "prior": [], "frust": [], "comp": {}}
    zf = lambda x: (x - x.mean()) / (x.std() + 1e-9)

    build0 = W.build

    def build(*a, **k):
        w = build0(*a, **k)
        rec["main"] = id(w)
        return w

    day0 = W.school_day

    def school_day(w, *a, **k):
        if id(w) == rec["main"] and w.day >= W.SUMMER_AT:
            rec["z"].append(zf(w.value[:, M]))
            rec["prior"].append(W.prior_z(w, np.arange(W.N_LEARNERS), M))
            rec["frust"].append(1 - w.yesterday_acc[:, M])
            if W.V8F:  # the parts of v8f_value, recomputed without draws (same algebra as world.v8f_value)
                z = lambda x: (x - x.mean(0)) / (x.std(0) + 1e-9)
                sv = w.beta - w.f_bach
                bz = z(w.f_bbar)
                r = sv - bz * (z(sv) * bz).mean(0) * sv.std(0)
                Pp = w.tsup + w.v8_u
                Pc = (np.bincount(w.cls, weights=Pp) / np.bincount(w.cls))[w.cls]
                T = W.V8F_WT * bz + W.V8F_WC * z(w.f_C)[:, None] + np.sqrt(max(0.0, 1 - W.V8F_WT ** 2 - W.V8F_WC ** 2)) * w.f_e
                parts = {"trait": z(T)[:, M], "sv": z(r)[:, M], "support": z(Pp - Pc), "ach": z(w.f_bach)[:, M],
                         "state": z(w.f_S)[:, M]}
                for kk, v in parts.items():
                    rec["comp"].setdefault(kk, []).append(v)
        return day0(w, *a, **k)

    v5b0 = P.v5b_patterns

    def v5b(lg, w, pre, post):
        out = v5b0(lg, w, pre, post)
        m = (lg["domain"] == W.MATHS) & (lg["day"] >= W.SUMMER_AT)
        i = lg["learner"][m].astype(int)
        n = np.bincount(i, minlength=W.N_LEARNERS).astype(float)
        gaming = np.bincount(i, weights=(lg["behav"][m] == 1), minlength=W.N_LEARNERS) / np.maximum(n, 1)
        rec["arr"] = dict(gaming=gaming, n_att=n, pre=np.asarray(pre, float), post=np.asarray(post, float),
                          sc_end=w.beta[:, M].copy(), game_disp=w.game_disp.copy(), G2_partial=out["G2_partial"])
        return out

    class _Out:  # patterns.main writes Path(__file__).with_name("out")/...; send it to scratch
        def __init__(self, *_): pass
        def with_name(self, _): return DIR / "patterns-json"

    W.build, W.school_day, P.v5b_patterns, P.Path = build, school_day, v5b, _Out
    (DIR / "patterns-json").mkdir(parents=True, exist_ok=True)
    with redirect_stdout(io.StringIO()):
        P.main()
    a = rec["arr"]
    a["value"] = np.mean(rec["z"], 0)
    a["prior"] = np.mean(rec["prior"], 0)
    a["frust"] = np.mean(rec["frust"], 0)
    for kk, v in rec["comp"].items():
        a["comp_" + kk] = np.mean(v, 0)
    np.savez(DIR / f"{arm}-seed{seed}.npz", **a)
    print(arm, seed, "G2_partial", round(float(a["G2_partial"]), 4), "days", len(rec["z"]), "N", W.N_LEARNERS)


def report():
    import numpy as np
    c = lambda a, b: float(np.corrcoef(a, b)[0, 1])

    def res(y, *xs):
        X = np.column_stack([np.ones(len(y)), *xs])
        return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]

    rows = {}
    for arm in ARMS:
        per = []
        for s in SEEDS:
            f = DIR / f"{arm}-seed{s}.npz"
            if not f.exists():
                continue
            d = dict(np.load(f))
            g, v, pre, post = d["gaming"], d["value"], d["pre"], d["post"]
            gp, yp = res(g, pre), res(post, pre)
            q = {"r_gv": c(g, v), "r_gpre": c(g, pre), "r_vpre": c(v, pre), "r_gpost": c(g, post),
                 "r_prepost": c(pre, post), "r_gprior": c(g, d["prior"]), "r_vpost": c(v, post),
                 "G2p_pat": float(d["G2_partial"]), "G2p": c(gp, yp),
                 "G2p_v": c(res(g, pre, v), res(post, pre, v)),  # value partialled from both sides
                 "G2p_vg": c(res(g, pre, v), yp),  # value partialled from gaming only (semi-partial)
                 "G2p_vres": c(res(g, pre), res(v, pre)),  # part of resid gaming that is resid value
                 "r_vres_yres": c(res(v, pre), yp),  # residual value vs residual post
                 "r_sc_pre": c(d["sc_end"], pre), "r_gsc": c(g, d["sc_end"]),
                 "sd_resid_g_share": float(np.sqrt(1 - c(g, pre) ** 2)),
                 "share": float(g.mean())}
            # decomposition: G2p = (r_gpost - r_gpre r_prepost) / sqrt((1 - r_gpre^2)(1 - r_prepost^2))
            q["G2p_formula"] = (q["r_gpost"] - q["r_gpre"] * q["r_prepost"]) / np.sqrt((1 - q["r_gpre"] ** 2) * (1 - q["r_prepost"] ** 2))
            # Gaming's post association through value vs through the rest: regress resid gaming on resid value
            vr = res(v, pre)
            gr = res(g, pre)
            bv = float(np.dot(gr, vr) / np.dot(vr, vr))
            q["G2p_via_value"] = float(np.dot(bv * vr, yp) / (np.linalg.norm(gr) * np.linalg.norm(yp)))
            q["G2p_not_value"] = q["G2p"] - q["G2p_via_value"]
            for k in [k for k in d if k.startswith("comp_")]:
                q["r_vpart_" + k[5:]] = c(d[k], v)
                q["r_pre_" + k[5:]] = c(d[k], pre)
                q["r_g_" + k[5:]] = c(d[k], g)
                q["r_post_resid_" + k[5:]] = c(res(d[k], pre), yp)
            per.append(q)
        if per:
            rows[arm] = {k: float(np.mean([p[k] for p in per])) for k in per[0]}
            rows[arm]["n_seeds"] = len(per)
    keys = sorted({k for r in rows.values() for k in r}, key=lambda k: (k.startswith("r_vpart") or k.startswith("r_pre_")
                                                                        or k.startswith("r_g_") or k.startswith("r_post_resid"), k))
    print("stat".ljust(26) + "".join(a.rjust(10) for a in rows))
    for k in keys:
        print(k.ljust(26) + "".join((f"{rows[a][k]:+10.3f}" if k in rows[a] else " " * 10) for a in rows))
    # arm-to-arm: how much of the G2p change does the change in r(gaming, pre) carry? Hold r_gpost, r_prepost at the
    # base arm's values and move r_gpre alone (and the reverse), through the exact formula.
    f = lambda gpost, gpre, pp: (gpost - gpre * pp) / np.sqrt((1 - gpre ** 2) * (1 - pp ** 2))
    b = rows.get("base")
    for arm in [a for a in rows if a != "base" and b]:
        a = rows[arm]
        tot = f(a["r_gpost"], a["r_gpre"], a["r_prepost"]) - f(b["r_gpost"], b["r_gpre"], b["r_prepost"])
        only_gpre = f(b["r_gpost"], a["r_gpre"], b["r_prepost"]) - f(b["r_gpost"], b["r_gpre"], b["r_prepost"])
        only_gpost = f(a["r_gpost"], b["r_gpre"], b["r_prepost"]) - f(b["r_gpost"], b["r_gpre"], b["r_prepost"])
        only_pp = f(b["r_gpost"], b["r_gpre"], a["r_prepost"]) - f(b["r_gpost"], b["r_gpre"], b["r_prepost"])
        print(f"base -> {arm}: dG2p {tot:+.3f}; r(g,pre) alone {only_gpre:+.3f}; r(g,post) alone {only_gpost:+.3f}; "
              f"r(pre,post) alone {only_pp:+.3f}")


if args.report:
    report()
else:
    run(args.arm, args.seed)
