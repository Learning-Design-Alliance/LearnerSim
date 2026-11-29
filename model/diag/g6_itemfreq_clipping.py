"""G6 diagnosis (9 Nov 2026, after): why E3 (the bundle, gap term step+dose@all, item pool ('eb', 1.0))
clips more than 10% of its test answers on every item-frequency null world planted on spent Algebra 2006-07 half A,
while the plain and slopes worlds clip .032-.081 and real half A's E3 clipped at most .052.

Prior, committed before anything here ran: out/ledger/prior-g6-itemfreq-diagnosis.json.
Write-up: out/audit/g6-itemfreq-diagnosis-2026-11-09.md; aggregates: out/audit/g6-itemfreq-diagnosis-2026-11-09.json.

"Clipped" is estimator.run_filter's count of J < 1e-9, where J comes from fstep.step. Jo, the ADF observed
information, is floored at 1e-12. Under E3's 4PL it is negative on a surprising answer deep in a tail. With c = 0 (KDD
has no MC items) that is a wrong answer at L near 1, where
    sign(Jo | y = 0) = sign[(d - c) L (1 - L) / (1 - P) + 1 - 2L],
and with c > 0 a right answer at L near 0 by the mirror formula. The saved null fits keep only (rows, E3 P). So
`clip_proxy` rebuilds the flag from P, y and the fold's (c, d). c and d are global on KDD and read off the fit's P
range: d is the smallest grid value at or above max P, c the largest CR grid value at or below min P. The proxy is
checked twice before anything else is read. On real half A's spread fits (estimator-spread, every row's m, v, h, x, a,
b, c, d) it is checked against fstep.step's exact J. On every one of the 100 saved null fits it is checked against the
integrity record's clipped_share.

Modes:
  --decomp     proxy checks; decomposition of the saved null fits; the item-difficulty / frequency relation on planted
               worlds and on real half A (report-only exposure measure); the report-only s4.3b rule on 15 and on 20
               worlds. No refit.
  --refit W F V  one E3 fit of world W (fam:name) on fold F, variant V: base (preflight2.run_e3 exactly as job_e3
               calls it) or minab1 (calibrate.MIN_AB = 1 inside gstate.fit_items_filter only, so the EB pool's centre
               and tau_b are taken over every item with calibration rows). Writes scratch only.
               minab1all (stated after the decomposition, before any refit: calibrate.MIN_AB = 1 for the whole
               calibration, stages 1-2 included, where fit_ab_once also sets items under 30 rows at a frequent-item
               centre and c, d are profiled; run only if minab1 does not clear .10).
  --report     aggregates the above into the audit JSON.

DATA: spent algebra0607 half A only (`kddcup2010-algebra0607`; DataShop terms, research use, no redistribution),
through the re-flight's row cache, the G6 E3 null fits (flight2/g6-A), the rehearsal floor worlds' construction
(flight2_floor.planted, recomputed) and real half A's estimator-spread fits. Half B, its structure cache and its
floor folder are never opened. The script imports pinned code read-only and edits no pinned file. The MIN_AB patch is an
attribute set in this process around one call. Per-row values stay in <working copy>/g6diag; out/ gets aggregates only.
One core, nice 19.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)

os.nice(19)
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
SP = Path(layout.scratch(''))
os.environ["FLIGHT1_SCRATCH"] = str(SP / "reflight" / "algebra0607-A" / "cache")
os.environ["FLIGHT2_SCRATCH"] = str(SP / "flight2")
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

G6 = SP / "flight2" / "g6-A"
SPREAD = SP / "estimator-spread"
WORK = SP / "g6diag"
OUT = HERE / "out" / "audit" / "g6-itemfreq-diagnosis-2026-11-09.json"
GRID_D = (0.90, 0.93, 0.95, 0.97, 0.99, 1.0)        # estimator.GRID_D
CR_GRID_C = (0.0, 0.02, 0.05)                       # estimator.CR_GRID_C
FOLDS = range(5)

_C = {}


def ctx():
    if not _C:
        import preflight2 as PF
        import flight2 as F2
        import flight2_floor as FL
        FB = PF.flight1()
        df, Q = FB.rows("main")
        KT = FB.kt()
        users = df.user_id.values
        folds = KT.folds(np.unique(users))
        _C.update(PF=PF, F2=F2, FL=FL, FB=FB, KT=KT, df=df, Q=Q, folds=folds,
                  te={f: np.isin(users, folds[f]) for f in FOLDS})
    return _C


def world(fam, name):
    C = ctx()
    seed = {n: s for _, n, s in C["FL"].all_worlds()}[name]
    y, pt, _ = C["FL"].planted(C["df"], fam, name, seed)
    return y, pt


def cd_from_P(P):
    hi, lo = float(np.max(P)), float(np.min(P))
    d = min(g for g in GRID_D if g >= hi - 1e-12)
    c = max(g for g in CR_GRID_C if g <= lo + 1e-12)
    return c, d


def clip_proxy(P, y, c, d):
    """True where fstep.step's Jo is non-positive (or L(1 - L) underflows), from P, y, c, d alone."""
    L = np.clip((P - c) / (d - c), 0, 1)
    Pc = np.clip(P, 1e-9, 1 - 1e-9)
    q = (d - c) * L * (1 - L)
    br0 = q / (1 - Pc) + 1 - 2 * L
    br1 = q / Pc - (1 - 2 * L)
    br = np.where(y == 1, br1, br0)
    return (br <= 0) | (q < 1e-10)


def check_proxy_real():
    """The proxy against fstep.step's exact J on real half A's five spread fits."""
    C = ctx()
    import estimator as ES
    F = ES.F                                        # the fstep module estimator.run_filter calls
    out = []
    for f in FOLDS:
        z = dict(np.load(SPREAD / f"e3-f{f}.npz"))
        rows = z["rows"] if "rows" in z else np.flatnonzero(C["te"][f])
        y = C["df"].correct.values[rows]
        sx = z["m"] + z["beta"] * z["x"] - z["h"]
        g, J = F.step(z["a"], z["b"], z["c"], z["d"], sx, z["v"], y, True)
        exact = J < 1e-9
        c, d = cd_from_P(z["P"])
        pr = clip_proxy(z["P"], y, c, d)
        out.append({"fold": f, "exact_share": float(exact.mean()), "proxy_share": float(pr.mean()),
                    "disagree_share": float((exact != pr).mean()), "c": c, "d": d,
                    "c_saved": sorted(set(np.round(np.unique(z["c"]), 4).tolist())),
                    "d_saved": sorted(set(np.round(np.unique(z["d"]), 4).tolist()))})
    return out


def null_list():
    return [(f, n) for f, n, _ in ctx()["FL"].world_list()]


def item_stats(f):
    """Per item: calibration rows in fold f's calibration set, and all-corpus rows."""
    C = ctx()
    it = C["df"].item_id.values
    I = int(it.max()) + 1
    return np.bincount(it[~C["te"][f]], minlength=I), np.bincount(it, minlength=I)


CAL_BINS = [(0, 0), (1, 2), (3, 9), (10, 29), (30, 99), (100, 10 ** 9)]


def decomp():
    C = ctx()
    df = C["df"]
    it, opp = df.item_id.values, df.opp.values
    ncal = {f: item_stats(f)[0] for f in FOLDS}
    nall = item_stats(0)[1]
    lc = np.log(np.maximum(nall, 1).astype(float))
    zz = (lc - lc.mean()) / lc.std()
    res = {"fits": [], "bins": {}}
    acc = {}
    for fam, name in null_list():
        y, pt = world(fam, name)
        for f in FOLDS:
            e = dict(np.load(G6 / "sealed" / f"e3null-{fam}-{name}-f{f}.npz"))
            rec = json.loads((G6 / "integrity" / f"e3null-{fam}-{name}-f{f}.json").read_text())
            rows, P = e["rows"], e["E3"]
            c, d = cd_from_P(P)
            yy = y[rows]
            cl = clip_proxy(P, yy, c, d)
            res["fits"].append({"family": fam, "world": name, "fold": f, "c": c, "d": d,
                                "record": rec["clipped_share"], "proxy": float(cl.mean())})
            nc = ncal[f][it[rows]]
            key = {"cal_rows": np.select([(nc >= a) & (nc <= b) for a, b in CAL_BINS], range(len(CAL_BINS))),
                   "y": yy, "item_z": np.digitize(zz[it[rows]], [-0.5, 0.5, 1.5, 2.5]),
                   "opp": np.digitize(opp[rows], [1, 3, 10, 30]),
                   "E3_minus_ptrue": np.digitize(P - pt[rows], [-0.2, -0.05, 0.05, 0.2])}
            for k, b in key.items():
                a = acc.setdefault((fam, k), {})
                for v in np.unique(b):
                    s = b == v
                    t = a.setdefault(int(v), [0, 0, 0.0, 0.0])
                    t[0] += int(s.sum()); t[1] += int(cl[s].sum())
                    t[2] += float((P[s] - pt[rows][s]).sum()); t[3] += float((yy[s] == 0).sum())
            # learner concentration: share of clipped rows held by the top 10% learners
            u = df.user_id.values[rows]
            cu = np.bincount(u[cl], minlength=int(u.max()) + 1)
            cu = np.sort(cu[cu > 0])[::-1]
            res["fits"][-1]["top10pct_learner_share_of_clipped"] = float(cu[:max(1, len(cu) // 10)].sum() / max(cu.sum(), 1))
    nw = {"plain": 10, "slopes": 5, "itemfreq": 5}
    for (fam, k), a in acc.items():
        res["bins"].setdefault(k, {})[fam] = {
            str(v): {"rows_per_world": t[0] / nw[fam], "clipped_per_world": t[1] / nw[fam],
                     "clipped_share": t[1] / t[0], "mean_E3_minus_ptrue": t[2] / t[0], "share_wrong": t[3] / t[0]}
            for v, t in sorted(a.items())}
    res["bin_labels"] = {"cal_rows": [f"{a}-{b}" for a, b in CAL_BINS],
                         "item_z": ["<-.5", "-.5..0.5", ".5..1.5", "1.5..2.5", ">2.5"],
                         "opp": ["0", "1-2", "3-9", "10-29", "30+"],
                         "E3_minus_ptrue": ["<-.2", "-.2..-.05", "-.05...05", ".05...2", ">.2"]}
    return res


def item_relation(y, b_fit=None):
    """Item difficulty against frequency: per-item shrunken empirical logit of correct (k + 0.5 mean) / (n + 0.5), slope
    on standardised log row count over items, item-weighted; and mean logit(items < 30 rows) - mean(items >= 30)."""
    C = ctx()
    it = C["df"].item_id.values
    I = int(it.max()) + 1
    n = np.bincount(it, minlength=I)
    k = np.bincount(it, y, minlength=I)
    s = n > 0
    pbar = y.mean()
    p = (k[s] + 2 * pbar) / (n[s] + 2)
    lg = np.log(p / (1 - p))
    lc = np.log(n[s].astype(float))
    zz = (lc - lc.mean()) / lc.std()
    slope = float(np.polyfit(zz, lg, 1)[0])
    rare = n[s] < 30
    return {"slope_logit_on_z": slope, "rare_minus_frequent_logit": float(lg[rare].mean() - lg[~rare].mean()),
            "items": int(s.sum()), "items_ge30": int((~rare).sum())}


def exposure():
    C = ctx()
    out = {"real_halfA": item_relation(C["df"].correct.values.astype(float))}
    for fam, name in (("plain", "s1001"), ("plain", "null-a"), ("slopes", "s2001"),
                      ("itemfreq", "s3001"), ("itemfreq", "s3002"), ("itemfreq", "s3003")):
        out[f"{fam}:{name}"] = item_relation(world(fam, name)[0].astype(float))
    # real half A's E3 fitted b (estimator-spread, test rows), by the item's calibration rows
    rb = {}
    for f in FOLDS:
        z = dict(np.load(SPREAD / f"e3-f{f}.npz"))
        rows = np.flatnonzero(C["te"][f])
        assert len(rows) == len(z["b"])
        nc = item_stats(f)[0][C["df"].item_id.values[rows]]
        for j, (a, b) in enumerate(CAL_BINS):
            s = (nc >= a) & (nc <= b)
            t = rb.setdefault(f"{a}-{b}", [0, 0.0, 0.0])
            t[0] += int(s.sum()); t[1] += float(z["b"][s].sum()); t[2] += float(C["df"].correct.values[rows][s].sum())
    out["real_halfA_E3_b_by_cal_rows"] = {k: {"rows": t[0], "mean_b": t[1] / max(t[0], 1), "p_correct": t[2] / max(t[0], 1)}
                                          for k, t in rb.items()}
    return out


def d_counterfactual():
    """No refit: each saved null fit's own state (L = (P - c) / (d - c)) re-read with the slip asymptote set to d' (P' = c
    + (d' - c) L), clipped share by clip_proxy. Says how much of the clipping the profiled d alone carries at fixed L."""
    out = {}
    for fam, name in null_list():
        y, _ = world(fam, name)
        for f in FOLDS:
            e = dict(np.load(G6 / "sealed" / f"e3null-{fam}-{name}-f{f}.npz"))
            P, yy = e["E3"], y[e["rows"]]
            c, d = cd_from_P(P)
            L = np.clip((P - c) / (d - c), 0, 1)
            r = out.setdefault(fam, {})
            for d2 in GRID_D:
                r.setdefault(str(d2), []).append(float(clip_proxy(c + (d2 - c) * L, yy, c, d2).mean()))
    return {fam: {d2: {"mean": float(np.mean(v)), "min": float(np.min(v)), "max": float(np.max(v))}
                  for d2, v in r.items()} for fam, r in out.items()}


def null_rule_report():
    """s4.3b's clauses (score_flight2.e3_null_rule's arithmetic, called with its C7 gate bypassed: report only) on the
    15 valid worlds and on all 20."""
    import score_flight2 as S2
    C = ctx()
    S2.setup(Path(os.environ["FLIGHT1_SCRATCH"]))
    df = C["df"]
    U = S2.FB.sets(df)[0]["U"]                      # as score_flight2.g6_score builds S
    out = {}
    worlds_all = [(f, n, {"y": world(f, n)[0], "p_true": world(f, n)[1]}) for f, n in null_list()]
    for label, keep in (("valid15", ("plain", "slopes")), ("all20", ("plain", "slopes", "itemfreq"))):
        ws = [w for w in worlds_all if w[0] in keep]
        sets = {}
        for sname, mask in (("all", None), ("U", U)):
            cx = S2.ctx_judged(df, mask)
            W = []
            for fam, name, z in ws:
                p = np.full(len(df), np.nan)
                for k in FOLDS:
                    e = dict(np.load(G6 / "sealed" / f"e3null-{fam}-{name}-f{k}.npz"))
                    p[e["rows"]] = e["E3"]
                r = S2.RR.summ(*S2.FB.stat(2, cx, z["y"] - p))
                sy = float(S2.FB.stat(2, cx, z["p_true"] - p)[0].mean())
                W.append({"family": fam, "world": name, "T": r["T"], "ci": r["ci"], "covers0": r["covers0"],
                          "systematic": sy})
            Pp = S2.RR.pooled([w["T"] for w in W])
            fams = {f: float(np.mean([w["systematic"] for w in W if w["family"] == f])) for f in keep}
            sets[sname] = {"pooled": Pp, "ci_excluding_0": sum(not w["covers0"] for w in W), "n_worlds": len(W),
                           "family_mean_systematic": fams,
                           "N_centring": bool(-S2.EDGE_E3 <= Pp["ci"][0] and Pp["ci"][1] <= S2.EDGE_E3),
                           "N_calibration": sum(not w["covers0"] for w in W) <= S2.MAX_EXCL_E3,
                           "family": all(abs(v) <= S2.FAM_EDGE_E3 for v in fams.values()), "worlds": W}
        a, u = sets["all"], sets["U"]
        fails = [c for c, ok in (("N-centring all", a["N_centring"]), ("N-centring U", u["N_centring"]),
                                 ("N-calibration all", a["N_calibration"]), ("N-calibration U", u["N_calibration"]),
                                 ("family", a["family"])) if not ok]
        out[label] = {"sets": sets, "pass": not fails, "failed_clauses": fails,
                      "U_mask": "flight1_bridge06.sets(df)[0]['U'], as g6_score"}
    return out


def refit(wname, fold, variant):
    C = ctx()
    fam, name = wname.split(":")
    PF = C["PF"]
    y = world(fam, name)[0]
    te = C["te"][fold]
    import estimator  # noqa: F401  (puts gstate and calibrate on sys.path, as run_e3 does)
    import e3_core as GS
    import e3_core as CA
    orig = GS.fit_items_filter

    def patched(*a, **k):
        old = CA.MIN_AB
        CA.MIN_AB = 1
        try:
            r = orig(*a, **k)
        finally:
            CA.MIN_AB = old
        return r                    # gstate sets last_pool / last_post on its module-global name, i.e. on `patched`
    if variant == "minab1":
        GS.fit_items_filter = patched
    elif variant not in ("base", "minab1all"):
        raise SystemExit(f"unknown variant {variant}")
    old_ab = CA.MIN_AB
    if variant == "minab1all":                      # stages 1-2 (calibrate.fit_ab_once, where c, d are profiled) too
        CA.MIN_AB = 1
    t0 = time.time()
    try:
        out, fitted, integ = PF.run_e3(C["df"], y, te, C["F2"].GAP_FORM, arms=False, variant="cur")
        if out is None:
            raise SystemExit(f"run_e3 recorded an error: {integ.get('error')}")
    finally:
        GS.fit_items_filter = orig
        CA.MIN_AB = old_ab
    WORK.mkdir(parents=True, exist_ok=True)
    stem = f"refit-{fam}-{name}-f{fold}-{variant}"
    np.savez_compressed(WORK / f"{stem}.npz", rows=out["rows"], E3=out["E3"])
    saved = dict(np.load(G6 / "sealed" / f"e3null-{fam}-{name}-f{fold}.npz"))
    srec = json.loads((G6 / "integrity" / f"e3null-{fam}-{name}-f{fold}.json").read_text())
    rec = {"world": wname, "fold": fold, "variant": variant, "seconds": round(time.time() - t0),
           "clipped_share": integ["clipped_share"], "saved_clipped_share": srec["clipped_share"],
           "valid": integ["valid"], "gap_converged": integ["gap_converged"],
           "max_abs_P_diff_vs_saved": float(np.max(np.abs(out["E3"] - saved["E3"]))),
           "item_pool_fit": fitted.get("item_pool"), "beta": fitted.get("beta")}
    (WORK / f"{stem}.json").write_text(json.dumps(rec, indent=1, default=float))
    print(json.dumps(rec, default=float))


def report():
    parts = {k: json.loads((WORK / f"{k}.json").read_text()) for k in ("proxy_real", "decomp", "exposure", "nullrule", "dcf")
             if (WORK / f"{k}.json").exists()}
    parts["refits"] = [json.loads(p.read_text()) for p in sorted(WORK.glob("refit-*.json"))]
    agg = {"prior": "out/ledger/prior-g6-itemfreq-diagnosis.json", "script": "diag/g6_itemfreq_clipping.py",
           "read": "spent half A only: G6 E3 null fits (flight2/g6-A sealed npz and integrity records), planted worlds "
                   "recomputed by flight2_floor.planted, real half A estimator-spread fits; no half-B file opened",
           **parts}
    d = agg.get("decomp")
    if d:
        agg["decomp"] = {k: v for k, v in d.items() if k != "fits"}
        f = d["fits"]
        agg["proxy_vs_record_on_100_null_fits"] = {
            "max_abs_diff": max(abs(x["record"] - x["proxy"]) for x in f),
            "by_family": {fam: {"record": [min(x["record"] for x in f if x["family"] == fam),
                                           max(x["record"] for x in f if x["family"] == fam)],
                                "proxy": [min(x["proxy"] for x in f if x["family"] == fam),
                                          max(x["proxy"] for x in f if x["family"] == fam)],
                                "d_values": sorted({x["d"] for x in f if x["family"] == fam}),
                                "c_values": sorted({x["c"] for x in f if x["family"] == fam}),
                                "top10pct_learner_share_of_clipped_mean": float(np.mean(
                                    [x["top10pct_learner_share_of_clipped"] for x in f if x["family"] == fam]))}
                          for fam in ("plain", "slopes", "itemfreq")}}
    nr = agg.get("nullrule")
    if nr:
        for lab in nr:
            for s in nr[lab]["sets"].values():
                s.pop("worlds", None)
    OUT.write_text(json.dumps(agg, indent=1, default=float))
    print("wrote", OUT)


def main():
    a = sys.argv[1:]
    WORK.mkdir(parents=True, exist_ok=True)
    if a[:1] == ["--decomp"]:
        for k, fn in (("proxy_real", check_proxy_real), ("decomp", decomp), ("exposure", exposure),
                      ("nullrule", null_rule_report), ("dcf", d_counterfactual)):
            if k in a[1:] or len(a) == 1:
                r = fn()
                (WORK / f"{k}.json").write_text(json.dumps(r, indent=1, default=float))
                print(k, "done", flush=True)
    elif a[:1] == ["--refit"]:
        refit(a[1], int(a[2]), a[3])
    elif a[:1] == ["--report"]:
        report()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
