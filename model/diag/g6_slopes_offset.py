"""G6 diagnosis (10 Nov 2026, after): why E3's systematic part T(p_true - E3) is negative on the varying-slope
null worlds (family mean -.0032 on spent half A, report only; -.0026 on spent assist17; limit +-.0025), while the plain
worlds read -.0004 / +.0018; and whether the same offset would plausibly sit under E3's real T on half B.

Prior and verdict rule, committed before anything here ran: out/ledger/prior-g6-slopes-diagnosis.json.
Write-up: out/audit/g6-slopes-diagnosis-2026-11-10.md; aggregates: out/audit/g6-slopes-diagnosis-2026-11-10.json.

The slopes worlds (reflight_floor_v3_rehearsal.truth, seeds 2001-2005) draw alpha_u ~ N(0,1), delta_i ~ N(0,1),
Lu ~ exp(N(0,.5)) per learner, Mc ~ exp(N(0,.5)) per KC combination, in that order, then the outcome uniforms:
    logit p_true = alpha_u - delta_i + .3 Lu[u] Mc[c] log(1 + opp).
`truth_variant` repeats those draws exactly and drops one multiplier ("lu": slope .3 Lu; "mc": slope .3 Mc), so a
Lu-only or Mc-only world shares alpha, delta, the kept multiplier and the uniforms with the full world of the same
seed (paired). Its "full" mode is asserted bit-equal to R.truth.

Modes (one corpus per process: flight1_bridge06 binds its cache at import):
  --decomp CORPUS     CORPUS in A | assist17 | B-structure. For A and assist17: the cached G6 E3 null fits of the plain
                      and slopes worlds (flight2/g6-<c>/sealed, read only), the systematic part re-computed and split
                      (gap part / same-session part, by stratum, by the learner's Lu); and on every corpus, no fit:
                      shared-slope ORACLES (true alpha and delta, slope components known or replaced by one fitted
                      common scale) read through the same statistic. B-structure reads half B's STRUCTURE-ONLY cache
                      through flight2_floor.structure_frame (its outcome guard asserted); no outcome column exists there.
  --refit MODE SEED FOLD   E3 on a Lu-only (MODE lu) or Mc-only (mc) world of spent half A, called exactly as
                      flight2.job_e3 calls preflight2.run_e3 for a null job (gap term GAP_FORM, arms False, variant
                      cur). Scratch only.
  --hetero CORPUS     real slope heterogeneity (A, assist17): per-learner and per-combination one-step slope deviations
                      from a common-slope fixed-effects logistic fit, method-of-moments variance; the same estimator on
                      planted plain, Lu-only and Mc-only worlds of that corpus calibrates it.
  --report            aggregates into the audit JSON.

DATA: spent algebra0607 half A (`kddcup2010-algebra0607`; DataShop terms, research use, no redistribution) through the
re-flight's half-A row cache; spent ASSISTments 2017 (`assistments-2017`, analysis only) through flight 2's assist17
cache; half B's structure-only cache (no outcome arrays, guard asserted; planted outcomes only, as G9). Never: half B's
outcomes or sealed outputs. Imports pinned code read-only, edits no pinned file. Per-row values stay in
<working copy>/g6slopes; out/ gets aggregates only. Nice 19, one thread per process, at most 2 processes.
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
os.environ["FLIGHT2_SCRATCH"] = str(SP / "flight2")
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

WORK = SP / "g6slopes"
OUT = HERE / "out" / "audit" / "g6-slopes-diagnosis-2026-11-10.json"
FOLDS = range(5)
CACHES = {"A": SP / "reflight" / "algebra0607-A" / "cache", "assist17": SP / "flight2" / "assist17" / "cache"}
G6DIR = {"A": SP / "flight2" / "g6-A", "assist17": SP / "flight2" / "g6-assist17"}
SLOPE_SEEDS = (2001, 2002, 2003, 2004, 2005)

_C = {}


def setup(corpus):
    """df (and the fold masks where outcomes are allowed) for one corpus; the judged context as score_flight2.ctx_judged
    builds it (no mask)."""
    if _C:
        assert _C["corpus"] == corpus
        return _C
    import copy
    if corpus == "B-structure":
        import flight2_floor as FL
        F, R, LB, KT = FL.libs()                          # binds flight1_bridge06 to half B's STRUCTURE cache
        df, Q = FL.structure_frame()                      # guard_cache: asserts no outcome arrays
        assert "correct" not in df.columns and "help" not in df.columns
        te = None
    else:
        os.environ["FLIGHT1_SCRATCH"] = str(CACHES[corpus])
        import flight2 as F2
        assert Path(F2.g6_cache(corpus)).resolve() == CACHES[corpus].resolve()   # the gate's own refusals apply
        import preflight2 as PF
        FB = PF.flight1()                                 # binds flight1_bridge06 to this corpus's cache first
        assert Path(FB.SCR).resolve() == CACHES[corpus].resolve()
        import flight2_floor as FL
        F, R, LB, KT = FL.libs()
        assert F is FB
        df, Q = F.rows("main")
        users = df.user_id.values
        folds = KT.folds(np.unique(users))
        te = {f: np.isin(users, folds[f]) for f in FOLDS}
    ctx = copy.copy(LB.contexts(df)["all-returns"])
    _C.update(corpus=corpus, F=F, R=R, LB=LB, FL=FL, df=df, Q=Q, te=te, ctx=ctx)
    return _C


# ---------------------------------------------------------------- worlds
def draws(df, seed):
    rng = np.random.default_rng(seed)
    nl, I = int(df.user_id.max()) + 1, int(df.item_id.max()) + 1
    alpha = rng.normal(0, 1, nl)
    delta = rng.normal(0, 1, I)
    Lu = np.exp(rng.normal(0, 0.5, nl))
    Mc = np.exp(rng.normal(0, 0.5, int(df.combo.values.max()) + 1))
    U = rng.random(len(df))
    return alpha, delta, Lu, Mc, U


def truth_variant(df, seed, mode, sd_scale=1.0):
    """mode full | lu | mc | none (the slope world's alpha, delta and uniforms with one shared .3 slope). sd_scale
    shrinks the log-multipliers (oracle only: never fitted)."""
    alpha, delta, Lu, Mc, U = draws(df, seed)
    u, i, c = df.user_id.values, df.item_id.values, df.combo.values
    Lu, Mc = Lu ** sd_scale, Mc ** sd_scale
    s = {"full": 0.3 * Lu[u] * Mc[c], "lu": 0.3 * Lu[u], "mc": 0.3 * Mc[c], "none": np.full(len(df), 0.3)}[mode]
    pt = 1 / (1 + np.exp(-(alpha[u] - delta[i] + s * np.log1p(df.opp.values))))
    y = (U < pt).astype(np.int32)
    return y, pt, {"alpha": alpha, "delta": delta, "Lu": Lu, "Mc": Mc}


def plain_world(name):
    C = _C
    seed = {n: s for _, n, s in C["FL"].all_worlds()}[name]
    y, pt, _ = C["FL"].planted(C["df"], "plain", name, seed)
    return y, pt


# ---------------------------------------------------------------- the statistic, re-implemented to split it
def stat_parts(ctx, r):
    """flight1_bridge06.stat(2, ...) (retention_v2.stat_v3 on kind x opportunity bin), returning per learner D_u and
    its gap part G_u and same-session part S_u (D_u = G_u - S_u), and per-stratum contributions to T."""
    ob = np.digitize(np.asarray(ctx.opp), [3, 10, 30])
    S = np.asarray(ctx.kind) * 4 + ob
    nk = int(S.max()) + 1
    key = ctx.u * nk + S
    M = ctx.nl * nk
    ng = np.bincount(key[ctx.gap_rows], minlength=M)
    sg = np.bincount(key[ctx.gap_rows], r[ctx.gap_rows], M)
    ns = np.bincount(key[ctx.same_rows], minlength=M)
    ss = np.bincount(key[ctx.same_rows], r[ctx.same_rows], M)
    ok = (ng > 0) & (ns > 0)
    gm = np.where(ok, sg / np.maximum(ng, 1), 0.0).reshape(ctx.nl, nk)
    sm = np.where(ok, ss / np.maximum(ns, 1), 0.0).reshape(ctx.nl, nk)
    w = np.where(ok, ng, 0).reshape(ctx.nl, nk).astype(float)
    W = w.sum(1)
    has = W > 0
    G = (gm * w).sum(1)[has] / W[has]
    Sm = (sm * w).sum(1)[has] / W[has]
    contrib = ((gm - sm) * w)[has] / W[has, None]          # learners x strata; mean over learners sums to T
    return {"D": G - Sm, "G": G, "S": Sm, "learners": np.flatnonzero(has), "contrib": contrib.mean(0),
            "contrib_gap": ((gm * w)[has] / W[has, None]).mean(0), "nk": nk}


def stratum_labels(nk):
    kinds = ["scaffold, retry", "scaffold, first try", "main, retry", "main, first try"]
    bins = ["opp 0-2", "opp 3-9", "opp 10-29", "opp 30+"]
    return [f"{kinds[s // 4]} | {bins[s % 4]}" for s in range(nk)]


def e3_pred(corpus, fam, name):
    p = np.full(len(_C["df"]), np.nan)
    for k in FOLDS:
        e = np.load(G6DIR[corpus] / "sealed" / f"e3null-{fam}-{name}-f{k}.npz")
        p[e["rows"]] = e["E3"]
    assert np.isfinite(p).all()
    return p


def refit_pred(mode, seed, suffix=""):
    p = np.full(len(_C["df"]), np.nan)
    for k in FOLDS:
        fp = WORK / f"refit-{mode}-s{seed}-f{k}{suffix}.npz"
        if not fp.exists():
            return None
        e = np.load(fp)
        p[e["rows"]] = e["E3"]
    return p if np.isfinite(p).all() else None


def fit_common(base, x, y, w=None):
    """One logistic Newton fit of a common scale k on x with offset `base` (the best shared-slope model given the true
    intercepts): returns k."""
    k = 1.0
    for _ in range(30):
        p = 1 / (1 + np.exp(-(base + k * x)))
        g = np.sum((y - p) * x)
        h = np.sum(p * (1 - p) * x * x)
        step = g / h
        k += step
        if abs(step) < 1e-10:
            break
    return float(k)


def oracles(df, seed, mode, sd_scale=1.0):
    """Oracle predictions for a world: true alpha, delta; slope replaced by
       shared: one common scale k on log(1+opp), fitted by likelihood against p_true (expected, no outcome noise)
       know_lu: k .3 Lu[u] log(1+opp) (the Mc part, if planted, not known)
       know_mc: k .3 Mc[c] log(1+opp)
    Each k is fitted to p_true (an expected-likelihood fit) so no outcome draw enters."""
    y, pt, d = truth_variant(df, seed, mode, sd_scale)
    u, i, c = df.user_id.values, df.item_id.values, df.combo.values
    base = d["alpha"][u] - d["delta"][i]
    lo = np.log1p(df.opp.values)
    out = {}
    for nm, x in (("shared", lo), ("know_lu", 0.3 * d["Lu"][u] * lo), ("know_mc", 0.3 * d["Mc"][c] * lo)):
        k = fit_common(base, x, pt)
        out[nm] = (1 / (1 + np.exp(-(base + k * x))), k)
    return y, pt, out, d


def summarise_parts(P):
    return {"T": float(P["D"].mean()), "gap_part": float(P["G"].mean()), "same_part": float(P["S"].mean())}


def decomp(corpus):
    C = setup(corpus)
    df, ctx = C["df"], C["ctx"]
    F = C["F"]
    res = {"corpus": corpus, "rows": int(len(df)), "learners": int(df.user_id.nunique()),
           "gap_rows": int(ctx.gap_rows.sum()), "same_rows": int(ctx.same_rows.sum())}
    lo = np.log1p(df.opp.values)
    res["structure"] = {
        "opp_mean_gap": float(df.opp.values[ctx.gap_rows].mean()), "opp_mean_same": float(df.opp.values[ctx.same_rows].mean()),
        "log1p_opp_mean_gap": float(lo[ctx.gap_rows].mean()), "log1p_opp_mean_same": float(lo[ctx.same_rows].mean()),
        "opp_median_gap": float(np.median(df.opp.values[ctx.gap_rows])),
        "opp_median_same": float(np.median(df.opp.values[ctx.same_rows]))}
    # check: full-mode truth equals R.truth bit for bit (seed 2001)
    yR, ptR = C["R"].truth(df, "slopes", 2001)
    yV, ptV, _ = truth_variant(df, 2001, "full")
    res["truth_variant_equals_R_truth"] = bool(np.array_equal(yR, yV) and np.array_equal(ptR, ptV))
    assert res["truth_variant_equals_R_truth"]
    # check: stat_parts reproduces F.stat(2, ...)
    ychk = yR.astype(float) - ptR
    D, _ = F.stat(2, ctx, ychk)
    Pp = stat_parts(ctx, ychk)
    res["stat_parts_max_abs_diff"] = float(np.max(np.abs(D - Pp["D"])))
    assert res["stat_parts_max_abs_diff"] < 1e-12
    labels = stratum_labels(Pp["nk"])
    # oracles on every slopes seed, modes full / lu / mc; plain-like 'none' as control; sd_scale .5 / .71 for linearity
    orc = []
    for seed in SLOPE_SEEDS:
        for mode in ("full", "lu", "mc", "none"):
            y, pt, o, _ = oracles(df, seed, mode)
            for nm, (p, k) in o.items():
                P = stat_parts(ctx, pt - p)
                orc.append({"seed": seed, "mode": mode, "oracle": nm, "k": k, **summarise_parts(P)})
        for sc in (0.5, 0.7071):
            y, pt, o, _ = oracles(df, seed, "full", sc)
            p, k = o["shared"]
            orc.append({"seed": seed, "mode": f"full@sd{0.5 * sc:.3f}", "oracle": "shared", "k": k,
                        **summarise_parts(stat_parts(ctx, pt - p))})
    res["oracles"] = orc
    agg = {}
    for r in orc:
        agg.setdefault(f"{r['mode']}|{r['oracle']}", []).append(r["T"])
    res["oracle_means"] = {k: {"mean": float(np.mean(v)), "se": float(np.std(v, ddof=1) / np.sqrt(len(v))), "n": len(v)}
                           for k, v in agg.items()}
    # shared-oracle stratum contributions, full worlds (mean over seeds)
    cs = []
    for seed in SLOPE_SEEDS:
        y, pt, o, _ = oracles(df, seed, "full")
        cs.append(stat_parts(ctx, pt - o["shared"][0])["contrib"])
    res["oracle_full_shared_by_stratum"] = dict(zip(labels, np.mean(cs, 0).round(6).tolist()))
    if corpus == "B-structure":
        return res
    # E3: cached G6 null fits
    e3 = []
    strata = {"plain": [], "slopes": []}
    byLu = []
    for fam, name, seed in C["FL"].world_list():
        if fam not in ("plain", "slopes"):
            continue
        if fam == "slopes":
            y, pt, d = truth_variant(df, seed, "full")
        else:
            y, pt = plain_world(name)
            d = None
        p = e3_pred(corpus, fam, name)
        P = stat_parts(ctx, pt - p)
        Dchk = float(F.stat(2, ctx, pt - p)[0].mean())
        assert abs(Dchk - P["D"].mean()) < 1e-12
        rec = {"family": fam, "world": name, **summarise_parts(P),
               "row_mean_ptrue_minus_E3": {"gap": float((pt - p)[ctx.gap_rows].mean()),
                                           "same": float((pt - p)[ctx.same_rows].mean()),
                                           "all": float((pt - p).mean())}}
        strata[fam].append(P["contrib"])
        if d is not None:
            Lu = d["Lu"][P["learners"]]
            q = np.digitize(np.log(Lu), np.quantile(np.log(Lu), [0.2, 0.4, 0.6, 0.8]))
            rec["D_by_Lu_quintile"] = [float(P["D"][q == j].mean()) for j in range(5)]
            rec["G_by_Lu_quintile"] = [float(P["G"][q == j].mean()) for j in range(5)]
            rec["S_by_Lu_quintile"] = [float(P["S"][q == j].mean()) for j in range(5)]
            # learner's mean Mc over its gap rows
            uu = df.user_id.values[ctx.gap_rows]
            mc = np.bincount(uu, np.log(d["Mc"][df.combo.values[ctx.gap_rows]]), minlength=ctx.nl) / np.maximum(
                np.bincount(uu, minlength=ctx.nl), 1)
            q2 = np.digitize(mc[P["learners"]], np.quantile(mc[P["learners"]], [0.2, 0.4, 0.6, 0.8]))
            rec["D_by_gaprow_logMc_quintile"] = [float(P["D"][q2 == j].mean()) for j in range(5)]
            # row-level: E3 error against the planted slope multiplier
            sl = np.log(d["Lu"][df.user_id.values] * d["Mc"][df.combo.values])
            for part, m in (("gap", ctx.gap_rows), ("same", ctx.same_rows)):
                qq = np.digitize(sl[m], [-0.6, -0.2, 0.2, 0.6])
                rec[f"{part}_rows_ptrue_minus_E3_by_logslope_mult"] = [float((pt - p)[m][qq == j].mean()) for j in range(5)]
            # same oracle on this world for direct pairing
            _, _, o, _ = oracles(df, seed, "full")
            rec["oracle_shared_T"] = float(stat_parts(ctx, pt - o["shared"][0])["D"].mean())
        e3.append(rec)
    res["e3_cached"] = e3
    res["e3_family_mean"] = {f: float(np.mean([r["T"] for r in e3 if r["family"] == f])) for f in ("plain", "slopes")}
    res["e3_family_se"] = {f: float(np.std([r["T"] for r in e3 if r["family"] == f], ddof=1)
                                    / np.sqrt(sum(r["family"] == f for r in e3))) for f in ("plain", "slopes")}
    res["e3_by_stratum"] = {f: dict(zip(labels, np.mean(v, 0).round(6).tolist())) for f, v in strata.items()}
    # refits (half A only)
    if corpus == "A":
        rf = []
        for mode in ("lu", "mc"):
            for seed in SLOPE_SEEDS:
                p = refit_pred(mode, seed)
                if p is None:
                    continue
                y, pt, d = truth_variant(df, seed, mode)
                P = stat_parts(ctx, pt - p)
                _, _, o, _ = oracles(df, seed, mode)
                rf.append({"mode": mode, "seed": seed, **summarise_parts(P),
                           "oracle_shared_T": float(stat_parts(ctx, pt - o["shared"][0])["D"].mean()),
                           "clipped_share": [json.loads((WORK / f"refit-{mode}-s{seed}-f{k}.json").read_text())["clipped_share"]
                                             for k in FOLDS],
                           "valid": all(json.loads((WORK / f"refit-{mode}-s{seed}-f{k}.json").read_text())["valid"]
                                        for k in FOLDS)})
        res["e3_refits"] = rf
    return res


# ---------------------------------------------------------------- refits
def world_y(mode, seed):
    """mode lu | mc | full (seed a slopes seed) or plain (seed the plain world's name)."""
    if mode == "plain":
        return plain_world(seed)
    y, pt, _ = truth_variant(_C["df"], int(seed), mode)
    return y, pt


def refit(mode, seed, fold, variant="base", corpus="A"):
    """E3 on one fold, called as flight2.job_e3 calls preflight2.run_e3 for a null job (variant base); variant nogap
    passes gap_term None (as flight2's e3nogap job does on real data): localisation only, never a candidate fix."""
    C = setup(corpus)
    import preflight2 as PF
    import flight2 as F2
    stem = (f"refit-{mode}-s{seed}-f{fold}" if corpus == "A" else f"r17-{mode}-s{seed}-f{fold}") + (
        "" if variant == "base" else f"-{variant}")
    if (WORK / f"{stem}.json").exists():
        print("present", stem)
        return
    y, _ = world_y(mode, seed)
    gap = {"base": F2.GAP_FORM, "nogap": None}[variant]
    t0 = time.time()
    out, fitted, integ = PF.run_e3(C["df"], y, C["te"][fold], gap, arms=False, variant="cur")
    WORK.mkdir(parents=True, exist_ok=True)
    rec = {"mode": mode, "seed": seed, "fold": fold, "variant": variant, "seconds": round(time.time() - t0),
           **{k: integ.get(k) for k in ("clipped_share", "valid", "gap_converged", "error")},
           "beta": fitted.get("beta"), "gap_fit": fitted.get("gap_fit")}
    if out is not None:
        np.savez_compressed(WORK / f"{stem}.npz", rows=out["rows"], E3=out["E3"])
        if mode in ("full", "plain") and variant == "base" and corpus == "A":
            fam = "slopes" if mode == "full" else "plain"
            name = seed if mode == "plain" else f"s{seed}"
            sv = np.load(G6DIR["A"] / "sealed" / f"e3null-{fam}-{name}-f{fold}.npz")
            rec["max_abs_P_diff_vs_saved"] = float(np.max(np.abs(sv["E3"] - out["E3"])))
    (WORK / f"{stem}.json").write_text(json.dumps(rec, default=float))
    print(json.dumps({k: v for k, v in rec.items() if k != "gap_fit"}, default=float), flush=True)


def refit_pool(jobs, workers=1):
    """jobs 'mode:seed:fold[:variant],...' run in `workers` processes, each its own python (one corpus binding per process)."""
    import subprocess
    from concurrent.futures import ThreadPoolExecutor
    todo = [j.split(":") for j in jobs.split(",")]

    def run(j):
        r = subprocess.run([sys.executable, __file__, "--refit", *j], capture_output=True, text=True)
        return " ".join(j), (r.stdout.strip().splitlines() or [""])[-1][:300], r.returncode, r.stderr[-500:]
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for res in ex.map(run, todo):
            print(time.strftime("%H:%M:%S"), *res, flush=True)


# ---------------------------------------------------------------- real heterogeneity
def onestep(group, lo, y, p, min_rows=30):
    """Per group g: one Newton step on (intercept dev, slope dev) for features (1, x - xbar_g) from the common fit's p.
    Returns slope deviations b_g and their sampling variances (2x2 inverse information), groups with >= min_rows rows
    and a non-degenerate x."""
    G = int(group.max()) + 1
    n = np.bincount(group, minlength=G).astype(float)
    xb = np.bincount(group, lo, G) / np.maximum(n, 1)
    x = lo - xb[group]
    wv = p * (1 - p)
    h00 = np.bincount(group, wv, G)
    h01 = np.bincount(group, wv * x, G)
    h11 = np.bincount(group, wv * x * x, G)
    g0 = np.bincount(group, y - p, G)
    g1 = np.bincount(group, (y - p) * x, G)
    det = h00 * h11 - h01 ** 2
    ok = (n >= min_rows) & (det > 1e-9 * np.maximum(h00 * h11, 1e-300)) & (h11 > 1e-6)
    b = (h00 * g1 - h01 * g0)[ok] / det[ok]
    v = h00[ok] / det[ok]
    return b, v, n[ok]


def _dl(b, v):
    w = 1 / v
    bw = (w * b).sum() / w.sum()
    Q = (w * (b - bw) ** 2).sum()
    return float((Q - (len(b) - 1)) / (w.sum() - (w ** 2).sum() / w.sum()))


def tau2(b, v, n, B=200, seed=5):
    """Between-group slope variance, DerSimonian-Laird (precision-weighted method of moments; may go below 0 by noise),
    with a bootstrap over groups. The unweighted moment (mean b^2 - mean v) is kept beside it, report only."""
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(B):
        ix = rng.integers(0, len(b), len(b))
        bs.append(_dl(b[ix], v[ix]))
    return {"tau2": _dl(b, v), "ci": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
            "se": float(np.std(bs, ddof=1)), "groups": int(len(b)),
            "unweighted_moment": float(np.mean(b ** 2) - np.mean(v)), "mean_v": float(np.mean(v))}


def common_fit(df, y):
    """Fixed-effects logistic: learner + item one-hot + log(1+opp), L2 C=1 (Best-LR's regulariser), all rows."""
    from scipy import sparse
    from sklearn.linear_model import LogisticRegression
    import warnings
    u, i = df.user_id.values, df.item_id.values
    nl, I = int(u.max()) + 1, int(i.max()) + 1
    n = len(df)
    lo = np.log1p(df.opp.values)
    rows = np.r_[np.arange(n), np.arange(n), np.arange(n)]
    cols = np.r_[u, nl + i, np.full(n, nl + I)]
    vals = np.r_[np.ones(n), np.ones(n), lo]
    X = sparse.csr_matrix((vals, (rows, cols)), shape=(n, nl + I + 1))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        m = LogisticRegression(solver="lbfgs", max_iter=2000, C=1.0).fit(X, y)
    return m.predict_proba(X)[:, 1], float(m.coef_[0, -1])


def hetero(corpus):
    C = setup(corpus)
    df = C["df"]
    lo = np.log1p(df.opp.values)
    u, c = df.user_id.values, df.combo.values
    out = {"corpus": corpus}

    def measure(y, label, truth=None):
        p, beta = common_fit(df, y)
        bl, vl, nl_ = onestep(u, lo, y, p)
        bc, vc, nc = onestep(c, lo, y, p)
        r = {"common_slope": beta, "learner": tau2(bl, vl, nl_), "combo": tau2(bc, vc, nc)}
        if truth is not None:
            r["planted_slope_var_learner_equal"] = truth
        out[label] = r
        print(label, json.dumps({k: (v if not isinstance(v, dict) else {"tau2": v.get("tau2"), "ci": v.get("ci")} if "tau2" in v else v)
                                 for k, v in r.items()}, default=float), flush=True)
    measure(df.correct.values.astype(float), "real")
    for seed in (2001, 2002):
        for mode in ("lu", "mc", "full"):
            y, pt, d = truth_variant(df, seed, mode)
            tl = float(np.var(0.3 * d["Lu"][np.unique(u)])) if mode in ("lu",) else None
            tc = float(np.var(0.3 * d["Mc"][np.unique(c)])) if mode == "mc" else None
            measure(y.astype(float), f"{mode}:s{seed}", {"learner": tl, "combo": tc})
    y, _ = plain_world("s1001")
    measure(y.astype(float), "plain:s1001")
    return out


def latent(P):
    """E3's latent logit from its 4PL P (c, d read off the P range as diag/g6_itemfreq_clipping.cd_from_P)."""
    grid_d, grid_c = (0.90, 0.93, 0.95, 0.97, 0.99, 1.0), (0.0, 0.02, 0.05)
    d = min(g for g in grid_d if g >= float(P.max()) - 1e-12)
    c = max(g for g in grid_c if g <= float(P.min()) + 1e-12)
    L = np.clip((P - c) / (d - c), 1e-6, 1 - 1e-6)
    return np.log(L / (1 - L)), c, d


def within_slope(e, x, g):
    """Pooled within-group OLS slope of e on x (group fixed effects)."""
    G = int(g.max()) + 1
    n = np.maximum(np.bincount(g, minlength=G), 1)
    xd = x - (np.bincount(g, x, G) / n)[g]
    ed = e - (np.bincount(g, e, G) / n)[g]
    return float((xd * ed).sum() / (xd * xd).sum())


def slopefit(corpus):
    """E3's effective practice slope against the planted one: within-learner (and within learner x combination) slope
    of logit p_true - E3's latent logit on log(1 + opp), by family and by Lu quintile; and the oracle whose slope is the
    best common slope minus E3's measured shortfall (true intercepts), read through the statistic."""
    C = setup(corpus)
    df, ctx = C["df"], C["ctx"]
    u, c = df.user_id.values, df.combo.values
    lo = np.log1p(df.opp.values)
    uc = u * (int(c.max()) + 1) + c
    _, uc = np.unique(uc, return_inverse=True)
    out = []
    for fam, name, seed in C["FL"].world_list():
        if fam not in ("plain", "slopes"):
            continue
        if fam == "slopes":
            y, pt, d = truth_variant(df, seed, "full")
        else:
            y, pt = plain_world(name)
            d = None
        P = e3_pred(corpus, fam, name)
        z, cc, dd = latent(P)
        e = np.log(pt / (1 - pt)) - z
        r = {"family": fam, "world": name, "c": cc, "d": dd, "within_learner": within_slope(e, lo, u),
             "within_learner_combo": within_slope(e, lo, uc)}
        if d is not None:
            q = np.digitize(np.log(d["Lu"]), np.quantile(np.log(d["Lu"]), [0.2, 0.4, 0.6, 0.8]))[u]
            r["within_learner_combo_by_Lu_quintile"] = [within_slope(e[q == j], lo[q == j], uc[q == j]) for j in range(5)]
            r["planted_mean_slope_by_Lu_quintile"] = [float((0.3 * d["Lu"][u] * d["Mc"][c])[q == j].mean()) for j in range(5)]
            r["planted_row_mean_slope"] = float((0.3 * d["Lu"][u] * d["Mc"][c]).mean())
            base = d["alpha"][u] - d["delta"][df.item_id.values]
            k = fit_common(base, lo, pt)
            r["best_common_slope"] = k
            for sh in (0.0, r["within_learner_combo"]):
                po = 1 / (1 + np.exp(-(base + (k - sh) * lo)))
                r[f"oracle_T_common_minus_{sh:.3f}"] = float(stat_parts(ctx, pt - po)["D"].mean())
            # oracle with E3's per-learner slope shortfall pattern: slope = true slope - measured shortfall in Lu quintile
            sl = 0.3 * d["Lu"][u] * d["Mc"][c]
            sf = np.array(r["within_learner_combo_by_Lu_quintile"])[q]
            po = 1 / (1 + np.exp(-(base + (sl - sf) * lo)))
            r["oracle_T_true_slope_minus_quintile_shortfall"] = float(stat_parts(ctx, pt - po)["D"].mean())
        out.append(r)
        print({k2: (round(v, 4) if isinstance(v, float) else v) for k2, v in r.items()}, flush=True)
    return out


def refit_T():
    """T(p_true - E3) and its gap / same parts for every complete 5-fold refit set in the scratch folder, beside the
    cached null fit of the same world where there is one (spent half A)."""
    C = setup("A")
    ctx, df = C["ctx"], C["df"]
    sets = sorted({(p.name.split("-")[1], p.name.split("-")[2][1:], "-" + p.stem.split("-", 4)[4] if p.stem.count("-") >= 4 else "")
                   for p in WORK.glob("refit-*-f0*.json")})
    out = []
    for mode, seed, suf in sets:
        p = refit_pred(mode, seed, suf)
        if p is None:
            continue
        y, pt = world_y(mode, seed)
        P = stat_parts(ctx, pt - p)
        recs = [json.loads((WORK / f"refit-{mode}-s{seed}-f{k}{suf}.json").read_text()) for k in FOLDS]
        r = {"mode": mode, "seed": seed, "variant": suf.strip("-") or "base", **summarise_parts(P),
             "valid": all(x["valid"] for x in recs), "clipped": [round(x["clipped_share"], 4) for x in recs],
             "beta": [round(x["beta"], 4) for x in recs],
             "gap_h_28d": [round(float(np.asarray(x["gap_fit"]["theta"]) @ _basis28()), 4) if x.get("gap_fit") else None
                           for x in recs]}
        if mode in ("lu", "mc", "full"):
            _, _, d = truth_variant(df, int(seed), mode)
            Lu = d["Lu"][P["learners"]]
            q = np.digitize(np.log(Lu), np.quantile(np.log(Lu), [0.2, 0.4, 0.6, 0.8]))
            r["D_by_Lu_quintile"] = [round(float(P["D"][q == j].mean()), 4) for j in range(5)]
        out.append(r)
        print(r, flush=True)
    return out


def refit_T17():
    """assist17: T of the paired 'none' controls (r17-none-*) beside the cached full slopes world of the same seed."""
    C = setup("assist17")
    ctx, df = C["ctx"], C["df"]
    out = []
    for seed in SLOPE_SEEDS:
        p = np.full(len(df), np.nan)
        ok = True
        for k in FOLDS:
            fp = WORK / f"r17-none-s{seed}-f{k}.npz"
            if not fp.exists():
                ok = False
                break
            e = np.load(fp)
            p[e["rows"]] = e["E3"]
        if not ok:
            continue
        _, pt, _ = truth_variant(df, seed, "none")
        Tn = float(stat_parts(ctx, pt - p)["D"].mean())
        _, ptf, _ = truth_variant(df, seed, "full")
        Tf = float(stat_parts(ctx, ptf - e3_pred("assist17", "slopes", f"s{seed}"))["D"].mean())
        recs = [json.loads((WORK / f"r17-none-s{seed}-f{k}.json").read_text()) for k in FOLDS]
        out.append({"seed": seed, "none_T": Tn, "full_cached_T": Tf, "full_minus_none": Tf - Tn,
                    "valid": all(x["valid"] for x in recs)})
        print(out[-1], flush=True)
    return out


def _basis28():
    import estimator as ES
    return ES.gap_basis(np.array([28.0]))[0]


def derive():
    """Paired heterogeneity effects (each slopes seed's world minus its 'none' control: the same alpha, delta and
    outcome uniforms with one shared .3 slope), the planted-measure calibration of the real heterogeneity, and the
    real-scaled offset. No fit; reads the scratch JSON only."""
    dA = json.loads((WORK / "decomp-A.json").read_text())
    rt = json.loads((WORK / "refitT.json").read_text())
    full = {e["world"][1:]: e["T"] for e in dA["e3_cached"] if e["family"] == "slopes"}
    plain = [e["T"] for e in dA["e3_cached"] if e["family"] == "plain"]
    T = {(r["mode"], r["seed"]): r["T"] for r in rt if r["variant"] == "base"}
    none = {s: T[("none", s)] for (m, s) in T if m == "none"}

    def ms(v):
        v = np.asarray(v, float)
        return {"mean": float(v.mean()), "se": float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else None,
                "n": int(len(v)), "values": [round(float(x), 5) for x in v]}
    out = {"plain_family_T": ms(plain), "plain_world_sd": float(np.std(plain, ddof=1)),
           "slopes_full_cached_T": ms([full[s] for s in sorted(full)]),
           "none_controls_T": ms([none[s] for s in sorted(none)]), "seeds_with_control": sorted(none)}
    out["paired_full_minus_none"] = ms([full[s] - none[s] for s in sorted(none)])
    for m in ("lu", "mc"):
        ss = sorted(s for (mm, s) in T if mm == m and s in none)
        out[f"paired_{m}_minus_none"] = ms([T[(m, s)] - none[s] for s in ss]) if ss else None
        if ss:
            out[f"paired_{m}_minus_none"]["seeds"] = ss
    # family-clause noise floor: a 5-world family mean of plain-like worlds
    sd = out["plain_world_sd"]
    out["family_mean_se_if_no_effect"] = sd / np.sqrt(5)
    hz = {}
    for c in ("A", "assist17"):
        fp = WORK / f"hetero-{c}.json"
        if not fp.exists():
            continue
        h = json.loads(fp.read_text())
        r = {}
        for lev, planted_mode in (("learner", "lu"), ("combo", "mc")):
            floor = h["plain:s1001"][lev]["tau2"]
            pm = [h[k][lev]["tau2"] for k in h if k.startswith(planted_mode + ":")]
            pse = [h[k][lev]["se"] for k in h if k.startswith(planted_mode + ":")]
            real, rse = h["real"][lev]["tau2"], h["real"][lev]["se"]
            den = float(np.mean(pm)) - floor
            R = (real - floor) / den
            # delta method: real se, planted se (mean of the seeds' bootstrap se / sqrt(n)), seed spread
            den_se = float(np.sqrt(np.mean(np.square(pse)) / len(pm) + (np.var(pm, ddof=1) / len(pm) if len(pm) > 1 else 0)))
            R_se = float(abs(R) * np.sqrt((rse / max(real - floor, 1e-12)) ** 2 + (den_se / den) ** 2))
            r[lev] = {"real_tau2": real, "real_se": rse, "planted_measured_tau2": pm, "plain_floor": floor,
                      "planted_true_var": [h[k].get("planted_slope_var_learner_equal", {}).get(lev) for k in h
                                           if k.startswith(planted_mode + ":")],
                      "R": float(R), "R_se": R_se}
        hz[c] = r
    out["heterogeneity_ratio"] = hz
    sc = {}
    lu, mc = out.get("paired_lu_minus_none"), out.get("paired_mc_minus_none")
    for c, r in hz.items():
        if not (lu and mc and lu["se"] and mc["se"]):
            continue
        RL, RC = r["learner"]["R"], r["combo"]["R"]
        est = lu["mean"] * RL + mc["mean"] * RC
        se = float(np.sqrt((RL * lu["se"]) ** 2 + (RC * mc["se"]) ** 2 + (lu["mean"] * r["learner"]["R_se"]) ** 2
                           + (mc["mean"] * r["combo"]["R_se"]) ** 2))
        # alternative: the full-world paired effect scaled by the larger of the two ratios (conservative)
        fm = out["paired_full_minus_none"]
        Rmax = max(RL, RC)
        alt = fm["mean"] * Rmax
        alt_se = float(abs(Rmax) * fm["se"]) if fm["se"] else None
        sc[c] = {"components": {"est": float(est), "se": se, "ci95": [float(est - 1.96 * se), float(est + 1.96 * se)],
                                "inside_pm_0025": bool(abs(est) + 1.96 * se <= 0.0025)},
                 "full_x_maxR": {"est": float(alt), "se": alt_se,
                                 "ci95": [float(alt - 1.96 * alt_se), float(alt + 1.96 * alt_se)] if alt_se else None,
                                 "inside_pm_0025": bool(alt_se is not None and abs(alt) + 1.96 * alt_se <= 0.0025)}}
    # assist17 paired controls (r17-none); no Lu-only / Mc-only refits there
    fp17 = WORK / "refitT17.json"
    if fp17.exists():
        r17 = json.loads(fp17.read_text())
        out["assist17_paired_full_minus_none"] = ms([r["full_minus_none"] for r in r17])
        out["assist17_none_controls_T"] = ms([r["none_T"] for r in r17])
        out["assist17_full_cached_T"] = ms([r["full_cached_T"] for r in r17])
    out["half_A_paired_full_minus_none_without_s2005"] = ms(
        [full[s] - none[s] for s in sorted(none) if s != "2005"])        # none s2005 f3 clipped .106 (C7 invalid)
    # structure: mean log(1 + opp) of same-session rows minus gap rows, per corpus
    st = {}
    for c in ("A", "assist17", "B-structure"):
        d = json.loads((WORK / f"decomp-{c}.json").read_text())["structure"]
        st[c] = d["log1p_opp_mean_same"] - d["log1p_opp_mean_gap"]
    out["structure_dlog1p_opp_same_minus_gap"] = st
    a, b = out["paired_full_minus_none"], out.get("assist17_paired_full_minus_none")
    if b:
        slope = (b["mean"] - a["mean"]) / (st["assist17"] - st["A"])
        eB = a["mean"] + slope * (st["B-structure"] - st["A"])
        out["half_B_structure_planted_effect_interpolated"] = {
            "est": float(eB), "slope_per_unit_dlog": float(slope),
            "note": "two-point linear interpolation in the same-minus-gap log(1+opp) difference; an assumption, not a fit"}
    # assist17 real-scaled: full-world paired effect x R (learner ratio as a floor, combo ratio as a ceiling)
    if b and "assist17" in hz:
        for lab, lev in (("x_R_learner", "learner"), ("x_R_combo", "combo")):
            R, Rse = hz["assist17"][lev]["R"], hz["assist17"][lev]["R_se"]
            est = b["mean"] * R
            se = float(np.sqrt((R * b["se"]) ** 2 + (b["mean"] * Rse) ** 2))
            sc.setdefault("assist17", {})[lab] = {"est": float(est), "se": se, "ci95": [est - 1.96 * se, est + 1.96 * se],
                                                  "inside_pm_0025": bool(abs(est) + 1.96 * se <= 0.0025)}
    out["real_scaled_offset"] = sc
    return out


def report():
    parts = {}
    for k in ("decomp-A", "decomp-assist17", "decomp-B-structure", "hetero-A", "hetero-assist17", "slopefit-A",
              "slopefit-assist17", "refitT", "refitT17", "derived"):
        fp = WORK / f"{k}.json"
        if fp.exists():
            parts[k] = json.loads(fp.read_text())
    for k in ("decomp-A", "decomp-assist17", "decomp-B-structure"):
        if k in parts:
            parts[k].pop("oracles", None)
    agg = {"prior": "out/ledger/prior-g6-slopes-diagnosis.json", "script": "diag/g6_slopes_offset.py",
           "read": "spent half A and spent assist17 (cached G6 E3 null fits, planted worlds recomputed, real outcomes "
                   "for the heterogeneity measure only); half B's structure-only cache (planted outcomes only); no half-B "
                   "outcome or sealed output opened", **parts}
    OUT.write_text(json.dumps(agg, indent=1, default=float))
    print("wrote", OUT)


def main():
    a = sys.argv[1:]
    WORK.mkdir(parents=True, exist_ok=True)
    if a[:1] == ["--decomp"]:
        r = decomp(a[1])
        (WORK / f"decomp-{a[1]}.json").write_text(json.dumps(r, indent=1, default=float))
        print("decomp done", a[1])
    elif a[:1] == ["--refit"]:
        refit(a[1], a[2], int(a[3]), *(a[4:6] or ["base"]))
    elif a[:1] == ["--refit-pool"]:
        refit_pool(a[1], int(a[2]) if len(a) > 2 else 1)
    elif a[:1] == ["--hetero"]:
        r = hetero(a[1])
        (WORK / f"hetero-{a[1]}.json").write_text(json.dumps(r, indent=1, default=float))
    elif a[:1] == ["--slopefit"]:
        r = slopefit(a[1])
        (WORK / f"slopefit-{a[1]}.json").write_text(json.dumps(r, indent=1, default=float))
    elif a[:1] == ["--refit-T"]:
        r = refit_T()
        (WORK / "refitT.json").write_text(json.dumps(r, indent=1, default=float))
    elif a[:1] == ["--refit-T17"]:
        r = refit_T17()
        (WORK / "refitT17.json").write_text(json.dumps(r, indent=1, default=float))
    elif a[:1] == ["--derive"]:
        r = derive()
        (WORK / "derived.json").write_text(json.dumps(r, indent=1, default=float))
        print(json.dumps(r, indent=1, default=float))
    elif a[:1] == ["--report"]:
        report()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
