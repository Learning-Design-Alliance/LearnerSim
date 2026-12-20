"""spent-data test of the state estimator's predictive spread (flagged gap `state-estimator-overconfidence`,
flight 2). Registration, verdict strings, floor rule, bins, k values and priors:
out/audit/estimator-spread-registration-2026-11-07.md and out/ledger/prior-estimator-spread-1107.json, committed before
any fit. Design: out/audit/estimator-reframe-2026-11-07.md section 3.

DATA: KDD Cup 2010 Algebra I 2006-07 train, HALF A ONLY (reflight_split.py v1; DataShop ds4524 terms, research use, no
redistribution), SPENT by the re-flight. Read only through the re-flight loader's half-A row cache
($REFLIGHT_SCRATCH/algebra0607-A/cache, written by reflight_loader.py with keep A: half B was dropped at pass 1 and no
half-B row is in it; checked on load.json below). The raw file is not opened. Half B is reserved for flight 2.
Per-row m, v, x, h, P and the item parameters stay in $ESTSPREAD_SCRATCH (scratch); only aggregates go to
out/estimator-spread-RESULT.json.

The E3 that flies (preflight2.run_e3's body: accept-CAL_KW + item pool eb 1 + gap term step+dose@all, variant cur)
is called as a library: preflight2, flight1_bridge06, estimator and reflight are imported, never edited. The only
difference from run_e3 is that the filter's per-row m, v, h and x are saved.

    python3 estimator_spread.py --structure        # block counts per cell from non-outcome fields (no fit, no y)
    python3 estimator_spread.py --fit <fold>       # one fold's E3 fit, per-row outputs to scratch (run once)
    python3 estimator_spread.py --read             # floor, then coverage, then T at k = 1, 1.5, 2 -> out/
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

HERE = Path(__file__).resolve().parent
ROOT = layout.repo(HERE)
CACHE = Path(os.environ.get("REFLIGHT_SCRATCH", "/tmp/reflight")) / "algebra0607-A" / "cache"
OUTS = Path(os.environ.get("ESTSPREAD_SCRATCH", "/tmp/estimator-spread"))
RESULT = HERE / "out" / "estimator-spread-RESULT.json"
os.environ["FLIGHT1_SCRATCH"] = str(CACHE)          # flight1_bridge06.rows() reads the half-A cache (as reflight._env)

# ---- registered constants (registration section 2)
N_MIN, N_MAX = 4, 8                 # answers per block
SAME = 1.0 / 24.0                   # same session: gap < 1 hour (retention_v2.SAME_MAX_DAYS)
GAP_BINS = [("same", 0.0, SAME), ("1h-1d", SAME, 1.0), ("1-7", 1.0, 7.0), ("7-28", 7.0, 28.0), ("28-56", 28.0, 56.0001),
            (">56", 56.0001, 1e9)]
JUDGED_GAPS = ("1-7", "7-28", "28-56")
COUNT_BINS = [("0", 0, 1), ("1-3", 1, 4), ("4-15", 4, 16), ("16-31", 16, 32), ("32+", 32, 10 ** 9)]
R_GRID = (1.0, 1.22, 1.40, 2.0)
R_JUDGED = 1.40
K_GRID = (1.0, 1.5, 2.0)
NULL_BAND = (0.78, 0.82)
SEE_BELOW = 0.75
MIN_BLOCKS = 200
TOL = 0.0025
DRAWS, DRAW_SEED, BOOT, BOOT_SEED = 5, 11, 200, 3
GH = 40                             # Gauss-Hermite nodes
LO_Q, HI_Q = 0.10, 0.90             # the 80% central interval


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def frame():
    sys.path.insert(0, str(HERE))
    lj = json.loads((CACHE / "load.json").read_text())
    assert lj["corpus"] == "algebra0607" and lj["keep"] == "A", "not the half-A cache"
    assert lj["pass1"]["kept_learners"] == lj["pass1"]["learners"]["A"], "cache holds learners outside half A"
    import preflight2 as PF
    FB = PF.flight1()
    assert Path(FB.SCR).resolve() == CACHE.resolve()
    return PF, FB


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


# ---------------------------------------------------------------- the fit (preflight2.run_e3's body, outputs saved)
def fit(fold):
    out_fp = OUTS / f"e3-f{fold}.npz"
    if out_fp.exists():
        raise SystemExit(f"{out_fp} exists (run once)")
    PF, FB = frame()
    RF = layout.need("reflight", "the first re-flight's driver")
    import estimator as ES
    DF = FB.DFm()
    DF.set_retention("cur")
    KT = FB.kt()
    df, _ = FB.rows("main")
    users = df.user_id.values
    te = np.isin(users, KT.folds(np.unique(users))[fold])
    I, K, item_comp, item_mc = FB.item_meta(df)
    ob = FB.obs_from(df, df.correct.values)
    rws = np.flatnonzero(te)
    t0 = time.time()
    m = ES.calibrate(ob.subset(~te), item_comp, item_mc, K, log=lambda *a: None, item_pool=PF.ITEM_POOL,
                     loadings_tau=None, nest=None, gap_term=RF.GAP_FORM, **PF.CAL_KW)
    t_cal = time.time() - t0
    at = ES.Att(ob.subset(te))
    assert np.array_equal(at.ob.t, df.t.values[rws]) and np.array_equal(at.ob.l, users[rws])
    assert at.S.shape[1] == 1, "multi-component rows: the block construction assumes one component per row"
    o = ES.run_filter(at, m, adf=True, decay_read=True, engine="own")
    a, b, c, d, beta = m.items()
    it = at.i
    OUTS.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out_fp, rows=rws, P=o["P"], m=o["m"], v=o["v"], h=o["h"], gd=o["gap_days"], x=at.x, R=at.R,
                        k=at.k, a=a[it], b=b[it], c=c[it], d=d[it], beta=np.float64(beta))
    meta = {"fold": fold, "gap_term": RF.GAP_FORM, "item_pool": list(PF.ITEM_POOL), "cal_kw": PF.CAL_KW,
            "item_var_none": m.item_var is None, "clipped": int(o["clipped"]), "n_test_rows": int(len(rws)),
            "calibration_seconds": round(t_cal), "seconds": round(time.time() - t0),
            "gap_converged": [bool(q.get("converged")) for q in (m.meta.get("gap_fit") or {"passes": []})["passes"]],
            "all_finite": bool(all(np.isfinite(o[k_]).all() for k_ in ("P", "m", "v", "h")))}
    (OUTS / f"e3-f{fold}.json").write_text(json.dumps(meta, indent=1, default=float))
    log("fold", fold, "done", meta["seconds"], "s")


# ---------------------------------------------------------------- blocks (structure only: no outcome is read here)
def dense_mask(item, fold_of):
    I = int(item.max()) + 1
    own = np.zeros(len(item), bool)
    for f in np.unique(fold_of[fold_of >= 0]):
        tem = fold_of == f
        ntr = np.bincount(item[~tem & (fold_of >= 0)], minlength=I)
        own[tem] = ntr[item[tem]] >= 30
    return own


def structure_arrays(FB):
    """Per row: fold, dense, U, component, prior count on (learner, component), gap since the previous answer on it
    (days), all from non-outcome fields. The filter's own gap and count are used after the fit; they are checked equal."""
    KT = FB.kt()
    df, _ = FB.rows("main")
    users = df.user_id.values
    fold_of = np.full(len(df), -1)
    for f, tu in enumerate(KT.folds(np.unique(users))):
        fold_of[np.isin(users, tu)] = f
    dense = dense_mask(df.item_id.values.astype(np.int64), fold_of)
    U = FB.sets(df)[0]["U"]
    k = df.combo.values.astype(np.int64)
    t = df.t.values
    o = np.lexsort((t, k, users))
    key = users[o] * (int(k.max()) + 1) + k[o]
    st = np.r_[True, key[1:] != key[:-1]]
    R = np.empty(len(df), np.int64)
    R[o] = np.arange(len(o)) - np.maximum.accumulate(np.where(st, np.arange(len(o)), 0))
    gd = np.full(len(df), np.nan)
    g = np.r_[np.nan, np.diff(t[o]) / 86400.0]
    g[st] = np.nan
    gd[o] = g
    return df, dict(fold_of=fold_of, dense=dense, U=U, k=k, users=users, t=t, R=R, gd=gd)


def blocks(users, k, t, gd, R, cand):
    """Non-overlapping blocks per (learner, component) over candidate rows in time order: a block opens at a candidate
    row and takes the following candidate rows on the same pair while each one's gap since the previous answer on the
    component is under 1 hour, up to 8; blocks of fewer than 4 are dropped. Returns a list of row-index arrays, with
    the opening row's gap and prior count."""
    idx = np.flatnonzero(cand)
    o = idx[np.lexsort((t[idx], k[idx], users[idx]))]
    out, g0, r0 = [], [], []
    i = 0
    n = len(o)
    while i < n:
        j = i + 1
        while (j < n and j - i < N_MAX and users[o[j]] == users[o[i]] and k[o[j]] == k[o[i]]
               and np.isfinite(gd[o[j]]) and gd[o[j]] < SAME):
            j += 1
        if j - i >= N_MIN:
            out.append(o[i:j])
            g0.append(gd[o[i]])
            r0.append(R[o[i]])
        i = j
    return out, np.array(g0), np.array(r0)


def bin_of(vals, bins):
    lab = np.full(len(vals), "", dtype=object)
    for name, lo, hi in bins:
        lab[(vals >= lo) & (vals < hi)] = name
    lab[~np.isfinite(vals)] = "first"
    return lab


def structure():
    _, FB = frame()
    df, S = structure_arrays(FB)
    cand = S["dense"] & S["U"]
    bl, g0, r0 = blocks(S["users"], S["k"], S["t"], S["gd"], S["R"], cand)
    gb, cb = bin_of(g0, GAP_BINS), bin_of(r0.astype(float), COUNT_BINS)
    res = {"rows": int(len(df)), "dense_share": float(S["dense"].mean()), "candidate_rows": int(cand.sum()),
           "blocks": len(bl), "answers_in_blocks": int(sum(len(b) for b in bl)),
           "by_gap": {n: int((gb == n).sum()) for n in [g[0] for g in GAP_BINS] + ["first"]},
           "by_count": {n: int((cb == n).sum()) for n in [c[0] for c in COUNT_BINS]},
           "count16+": int((r0 >= 16).sum()),
           "gap_x_count": {g[0]: {c[0]: int(((gb == g[0]) & (cb == c[0])).sum()) for c in COUNT_BINS} for g in GAP_BINS}}
    print(json.dumps(res, indent=1))
    return res


# ---------------------------------------------------------------- the predictive count distribution
def count_dist(m1, v1, kscale, sx_off, a, b, c, d, mask):
    """Per block: E3's predictive distribution of the success count over its answers, scored without updating: the
    state s ~ N(m1, k v1) (the posterior before the block's first answer, decayed to it), held fixed over the block;
    answer j is Bernoulli(c + (d - c) sigmoid(a (s + sx_off_j - b))), sx_off = beta x - h. Returns (B, N_MAX + 1)."""
    z, w = np.polynomial.hermite_e.hermegauss(GH)
    w = w / w.sum()
    s = m1[:, None] + np.sqrt(kscale * v1)[:, None] * z[None, :]                 # (B, G)
    p = c[:, :, None] + (d - c)[:, :, None] * sigmoid(a[:, :, None] * (s[:, None, :] + sx_off[:, :, None]
                                                                      - b[:, :, None]))   # (B, N, G)
    Bn, N, G = p.shape
    dist = np.zeros((Bn, G, N + 1))
    dist[:, :, 0] = 1.0
    for j in range(N):
        pj = np.where(mask[:, j, None], p[:, j, :], 0.0)                          # absent answer: never a success
        new = dist * (1 - pj)[:, :, None]
        new[:, :, 1:] += dist[:, :, :-1] * pj[:, :, None]
        dist = new
    return (dist * w[None, :, None]).sum(1), p


def coverage(dist, C):
    """Randomised-PIT coverage of the central 80% interval: the share of the observed count's probability mass that
    lies inside [.1, .9] of the predictive CDF (expected value .80 exactly under a calibrated predictive)."""
    F = np.cumsum(dist, 1)
    Fu = F[np.arange(len(C)), C]
    Fl = np.where(C > 0, F[np.arange(len(C)), np.maximum(C - 1, 0)], 0.0)
    width = np.maximum(Fu - Fl, 1e-15)
    inside = np.clip(np.minimum(Fu, HI_Q) - np.maximum(Fl, LO_Q), 0, None)
    return inside / width


# ---------------------------------------------------------------- the read
def load_fits(n):
    cols = {k_: np.full(n, np.nan) for k_ in ("P", "m", "v", "h", "gd", "x", "a", "b", "c", "d")}
    R = np.full(n, -1, np.int64)
    kk = np.full(n, -1, np.int64)
    fold_of = np.full(n, -1)
    beta = np.full(n, np.nan)
    metas = []
    for f in range(5):
        z = np.load(OUTS / f"e3-f{f}.npz")
        for k_ in cols:
            cols[k_][z["rows"]] = z[k_]
        R[z["rows"]], kk[z["rows"]], fold_of[z["rows"]] = z["R"], z["k"], f
        bf = float(z["beta"])
        beta[z["rows"]] = bf                      # each fold calibrates its own beta
        metas.append({**json.loads((OUTS / f"e3-f{f}.json").read_text()), "beta": bf})
    assert (fold_of >= 0).all() and np.isfinite(beta).all()
    cols["beta"] = beta
    return cols, R, kk, fold_of, metas


def boot_mean(vals, grp, rng):
    uu, inv = np.unique(grp, return_inverse=True)
    sums = np.bincount(inv, weights=vals, minlength=len(uu))
    cnts = np.bincount(inv, minlength=len(uu)).astype(float)
    out = []
    for _ in range(BOOT):
        c = np.bincount(rng.integers(0, len(uu), len(uu)), minlength=len(uu)).astype(float)
        out.append((c * sums).sum() / (c * cnts).sum())
    return [float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))]


def read():
    if RESULT.exists():
        raise SystemExit(f"{RESULT} exists (the read runs once)")
    _, FB = frame()
    df, S = structure_arrays(FB)
    n = len(df)
    E, Rf, kf, fold_of, metas = load_fits(n)
    y = df.correct.values.astype(float)
    res = {"registration": "out/audit/estimator-spread-registration-2026-11-07.md",
           "prior": "out/ledger/prior-estimator-spread-1107.json", "corpus": "algebra0607 half A (spent)",
           "fits": metas}
    # ---- harness checks (registration section 4)
    chk = {}
    chk["fold_assignment_equal"] = bool(np.array_equal(fold_of, S["fold_of"]))
    chk["count_equal_filter_R"] = bool(np.array_equal(Rf, S["R"]))
    chk["component_equal"] = bool(np.array_equal(kf, S["k"]))
    gdf, gds = E["gd"], S["gd"]
    both = np.isfinite(gdf) & np.isfinite(gds)
    chk["gap_equal_filter"] = bool(np.allclose(gdf[both], gds[both], atol=1e-6) and
                                   np.array_equal(np.isfinite(gdf), np.isfinite(gds)))
    sx = E["m"] + E["beta"] * E["x"] - E["h"]
    P1 = E["c"] + (E["d"] - E["c"]) * sigmoid(E["a"] * (sx - E["b"]) / np.sqrt(1 + math.pi * E["a"] ** 2 * E["v"] / 8))
    chk["P_k1_reproduces_filter_maxabs"] = float(np.abs(P1 - E["P"]).max())
    if not chk["P_k1_reproduces_filter_maxabs"] < 1e-9:      # registration s4: stops the read
        raise SystemExit(f"P at k = 1 does not reproduce the filter's P: {chk}")
    chk["all_item_var_none"] = all(mm["item_var_none"] for mm in metas)
    chk["all_valid"] = all(mm["all_finite"] and all(mm["gap_converged"]) for mm in metas)
    # ---- blocks
    cand = S["dense"] & S["U"]
    bl, g0, r0 = blocks(S["users"], S["k"], S["t"], S["gd"], S["R"], cand)
    B = len(bl)
    rows = np.full((B, N_MAX), -1, np.int64)
    for i_, b_ in enumerate(bl):
        rows[i_, :len(b_)] = b_
    mask = rows >= 0
    rr = np.where(mask, rows, rows[:, :1])
    first = rows[:, 0]
    m1, v1 = E["m"][first], E["v"][first]
    off = E["beta"][rr] * E["x"][rr] - E["h"][rr]
    a_, b_, c_, d_ = (E[q][rr] for q in ("a", "b", "c", "d"))
    C = (np.where(mask, y[rr], 0)).sum(1).astype(np.int64)
    learner = S["users"][first]
    gb, cb = bin_of(g0, GAP_BINS), bin_of(r0.astype(float), COUNT_BINS)
    cells = {f"gap {g[0]}": gb == g[0] for g in GAP_BINS}
    cells.update({f"count {c[0]}": cb == c[0] for c in COUNT_BINS})
    cells["count 16+"] = r0 >= 16
    cells["all"] = np.ones(B, bool)
    judged = ["count 16+"] + [f"gap {g}" for g in JUDGED_GAPS]
    sizes = {c: int(m_.sum()) for c, m_ in cells.items()}
    readable = [c for c in judged if sizes[c] >= MIN_BLOCKS]
    res["blocks"] = {"n": B, "answers": int(mask.sum()), "cell_sizes": sizes, "judged": judged, "readable": readable}
    dist1, pnode = count_dist(m1, v1, 1.0, off, a_, b_, c_, d_, mask)
    # quadrature check: the block's first answer's marginal against the filter's probit-approximation P
    z, w = np.polynomial.hermite_e.hermegauss(GH)
    w = w / w.sum()
    chk["first_answer_quadrature_vs_P_meanabs"] = float(np.abs((pnode[:, 0, :] * w).sum(1) - E["P"][first]).mean())
    res["harness_checks"] = chk
    # ---- floor (planted truth: s* ~ N(m1, r^2 v1), answers from the same conditional model; scored at k = 1)
    rng = np.random.default_rng(DRAW_SEED)
    floor = {}
    for r in R_GRID:
        covs = []
        for _ in range(DRAWS):
            zs = rng.standard_normal(B)
            s_star = m1 + r * np.sqrt(v1) * zs
            ps = c_ + (d_ - c_) * sigmoid(a_ * (s_star[:, None] + off - b_))
            ys = (rng.random(ps.shape) < ps) & mask
            covs.append(coverage(dist1, ys.sum(1).astype(np.int64)))
        cv = np.mean(covs, 0)
        floor[f"r{r:g}"] = {c: float(cv[m_].mean()) if m_.sum() else None for c, m_ in cells.items()}
    null_ok = {c: NULL_BAND[0] <= floor["r1"][c] <= NULL_BAND[1] for c in readable}
    sees = {c: floor[f"r{R_JUDGED:g}"][c] < SEE_BELOW for c in readable}
    has_gap = any(c.startswith("gap") for c in readable)
    floor_pass = bool("count 16+" in readable and has_gap and all(null_ok.values()) and all(sees.values()))
    res["floor"] = {"coverage_by_r": floor, "null_in_band": null_ok, "r1.40_below_.75": sees,
                    "excluded_too_few": [c for c in judged if c not in readable], "pass": floor_pass}
    # ---- real coverage at k = 1, 1.5, 2 (report; the verdict does not read it)
    rngb = np.random.default_rng(BOOT_SEED)
    real = {}
    for kk_ in K_GRID:
        dist_k = dist1 if kk_ == 1.0 else count_dist(m1, v1, kk_, off, a_, b_, c_, d_, mask)[0]
        cv = coverage(dist_k, C)
        real[f"k{kk_:g}"] = {c: ({"blocks": int(m_.sum()), "coverage": float(cv[m_].mean()),
                                  "ci": boot_mean(cv[m_], learner[m_], rngb)} if m_.sum() >= 20 else
                                 {"blocks": int(m_.sum()), "coverage": None})
                             for c, m_ in cells.items()}
    res["real_coverage"] = real
    # ---- T (statistic version 2 on U, as score_reflight) with E3's v scaled by k, at the predictive
    ctx = FB.ctx_for(df, S["U"])
    Ts, Ds = {}, {}
    for kk_ in K_GRID:
        Pk = E["c"] + (E["d"] - E["c"]) * sigmoid(E["a"] * (sx - E["b"]) /
                                                  np.sqrt(1 + math.pi * E["a"] ** 2 * kk_ * E["v"] / 8))
        D, meta = FB.stat(2, ctx, y - Pk)
        Ds[kk_] = D
        Ts[f"k{kk_:g}"] = FB.summarise(D, meta)
    res["T"] = Ts
    dT = {f"k{kk_:g}-k1": FB.summarise(Ds[kk_] - Ds[1.0], {}) for kk_ in K_GRID if kk_ != 1.0}
    res["dT"] = dT
    t1 = res["T"]["k1"]["T"]
    chk["T_k1_vs_reflight_-.0045_absdiff"] = abs(t1 - (-0.0045))
    d2 = float(dT["k2-k1"]["T"])
    if not floor_pass:
        verdict = "NOT READ: FLOOR"
    elif abs(d2) <= TOL:
        verdict = "NO DEPENDENCE: |dT| <= .0025 at k = 2"
    else:
        verdict = f"DEPENDS: dT {d2:+.4f} at k = 2"
    res["verdict"] = verdict
    RESULT.write_text(json.dumps(res, indent=1, default=float))
    log(verdict)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--structure", action="store_true")
    g.add_argument("--fit", type=int)
    g.add_argument("--read", action="store_true")
    a = ap.parse_args()
    if a.structure:
        structure()
    elif a.fit is not None:
        fit(a.fit)
    else:
        read()


if __name__ == "__main__":
    main()
