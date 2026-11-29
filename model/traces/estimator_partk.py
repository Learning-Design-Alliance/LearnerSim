"""State estimator Part K (traces/estimator_recovery.md Part K; rules, strings and priors registered before this ran):
can flight 1's real-learner statistics (recalibration slope, false-mastery excess) see a posterior too narrow by the
size Part J measured on the simulator?

DATA: spent corpora only, read from the working copy, nothing raw leaves it.
  - assist17 (ASSISTments 2017, analysis only): the dry run's row cache ($DRY_SCRATCH/rows.pkl) and E3's saved per-row
    outputs ($DRY_SCRATCH/jobs/est-cur-f*.npz: P, m, v, x, mastery probability). Spent by the dry run.
  - KDD Cup Bridge to Algebra 2006-07 (DataShop, research use, no redistribution): flight 1's row cache
    ($FLIGHT1_SCRATCH/rows-main.npz) and per-row outputs ($FLIGHT1_SCRATCH/jobs). Spent by flight 1.
Only aggregates are written (traces/estimator_partk.json). Diagnostic: flight 1's verdict is unchanged.

Usage: DRY_SCRATCH=... FLIGHT1_SCRATCH=... python3 traces/estimator_partk.py
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
from scipy.stats import norm

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
ROOT = layout.repo(HERE.parent)
OUT = HERE / "estimator_partk.json"
R_GRID = (1.22, 1.40, 2.0)
R_JUDGED = 1.40
BINS = [("0", 0, 1), ("1-3", 1, 4), ("4-15", 4, 16), ("16-31", 16, 32), ("32+", 32, 10 ** 9)]
CLAIM = 0.95
BOOT, BOOT_SEED, DRAW_SEED, DRAWS = 200, 3, 11, 5


def logit(p):
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return np.log(p / (1 - p))


def sig(z):
    return 1 / (1 + np.exp(-z))


def recal(y, p, w=None):
    """Weighted IRLS for y ~ a + b logit(p); returns b (the recalibration slope)."""
    z = logit(p)
    X = np.column_stack([np.ones_like(z), z])
    w = np.ones_like(z) if w is None else w
    beta = np.array([0.0, 1.0])
    for _ in range(60):
        q = sig(X @ beta)
        W = w * q * (1 - q)
        step = np.linalg.solve((X * W[:, None]).T @ X, X.T @ (w * (y - q)))
        beta = beta + step
        if np.abs(step).max() < 1e-10:
            break
    return float(beta[1])


def boot_slope(y, p, users, rng):
    """Learner-bootstrap 95% CI of the slope: resample learners, weight rows by multiplicity."""
    uu, inv = np.unique(users, return_inverse=True)
    out = []
    for _ in range(BOOT):
        cnt = np.bincount(rng.integers(0, len(uu), len(uu)), minlength=len(uu)).astype(float)
        w = cnt[inv]
        s = w > 0
        out.append(recal(y[s], p[s], w[s]))
    return [float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))]


def dense_mask(item, fold_of):
    I = int(item.max()) + 1
    own = np.zeros(len(item), bool)
    for f in np.unique(fold_of[fold_of >= 0]):
        te = fold_of == f
        ntr = np.bincount(item[~te & (fold_of >= 0)], minlength=I)
        own[te] = ntr[item[te]] >= 30
    return own


def load_assist():
    scr = Path(os.environ["DRY_SCRATCH"])
    df = pd.read_pickle(scr / "rows.pkl")
    n = len(df)
    cols = {k: np.full(n, np.nan) for k in ("E3", "E3_m", "E3_v", "E3_x", "E3_mast")}
    fold_of = np.full(n, -1)
    for f in range(5):
        z = np.load(scr / "jobs" / f"est-cur-f{f}.npz")
        for k in cols:
            cols[k][z["rows"]] = z[k]
        fold_of[z["rows"]] = f
    assert (fold_of >= 0).all(), "assist17: rows without an E3 output"
    # Best-LR from the dry run's harness, if present (report only)
    return dict(y=df["correct"].values.astype(float), users=df.user_id.values, item=df.item_id.values.astype(np.int64),
                opp=df.opp.values, fold_of=fold_of, **cols)


def load_bridge():
    sys.path.insert(0, str(layout.elsewhere("the flight1-bridge06 study's code")))
    import flight1_bridge06 as FL
    df, Q = FL.rows("main")
    n = len(df)
    users = df.user_id.values
    KT = FL.kt()
    groups = KT.folds(np.unique(users))
    blr = np.full(n, np.nan)
    for f, tu in enumerate(groups):
        blr[np.isin(users, tu)] = np.load(FL.JOBS / f"harness-main-Best-LR-f{f}.npy")
    e3 = np.full(n, np.nan)
    mast = np.full(n, np.nan)
    fold_of = np.full(n, -1)
    for f in range(5):
        z = np.load(FL.JOBS / f"est-cur-f{f}.npz")
        e3[z["rows"]] = z["E3"]
        mast[z["rows"]] = z["E3_mast"]
        fold_of[z["rows"]] = f
    assert (fold_of >= 0).all() and np.isfinite(e3).all()
    return dict(y=df.correct.values.astype(float), users=users, item=df.item_id.values.astype(np.int64),
                opp=df.opp.values, fold_of=fold_of, E3=e3, E3_mast=mast, BLR=blr)


def bin_masks(opp):
    return {lab: (opp >= lo) & (opp < hi) for lab, lo, hi in BINS}


def floor(A):
    """K.1 on assist17."""
    y, P, v, mast = A["y"], A["E3"], A["E3_v"], A["E3_mast"]
    dense = dense_mask(A["item"], A["fold_of"])
    bm = bin_masks(A["opp"])
    rng = np.random.default_rng(DRAW_SEED)
    res = {"rows": int(len(y)), "dense_share": float(dense.mean()),
           "v_quantiles_dense_by_bin": {b: [float(q) for q in np.quantile(v[dense & m], [.1, .5, .9])]
                                        for b, m in bm.items() if (dense & m).sum()}}

    def draw(pt):
        return [(rng.random(len(pt)) < pt).astype(float) for _ in range(DRAWS)]

    def cells(ys):
        out = {}
        for b, m in bm.items():
            s = dense & m
            out[b] = {"rows": int(s.sum()), "slope": float(np.mean([recal(yy[s], P[s]) for yy in ys]))}
        cl = (mast >= CLAIM) & (A["opp"] >= 16)
        out["claims16+"] = {"claims": int(cl.sum()),
                            "excess": float(np.mean([(1 - yy[cl]).mean() - (1 - P[cl]).mean() for yy in ys]))
                            if cl.sum() else None}
        cla = mast >= CLAIM
        out["claims_all"] = {"claims": int(cla.sum()),
                             "excess": float(np.mean([(1 - yy[cla]).mean() - (1 - P[cla]).mean() for yy in ys]))}
        return out

    # instrument check
    null = cells(draw(P))
    mis = cells(draw(sig(1.25 * logit(P))))
    ok_null = all(abs(c["slope"] - 1) <= .02 for k, c in null.items() if k in dict((b[0], 0) for b in BINS)
                  and c["rows"] >= 10000)
    hi = [mis[b]["slope"] for b in ("16-31", "32+") if mis[b]["rows"] >= 10000]
    ok_mis = bool(hi) and all(abs(s - 1.25) <= .03 for s in hi)
    res["instrument_check"] = {"null": null, "miscal_1.25": mis, "null_ok": ok_null, "miscal_ok": ok_mis,
                               "pass": bool(ok_null and ok_mis)}
    planted = {}
    for a in (2.0, 1.0):
        kap = np.sqrt(1 + math.pi * a * a * v / 8)
        for r in R_GRID:
            kap_r = np.sqrt(1 + math.pi * a * a * r * r * v / 8)
            pt = sig(logit(P) * kap / kap_r)
            planted[f"a{a:g}/r{r:g}"] = {"mean_abs_dP_dense16+": float(np.abs(pt - P)[dense & (A["opp"] >= 16)].mean()),
                                         **cells(draw(pt))}
    res["planted"] = planted
    j = planted[f"a2/r{R_JUDGED:g}"]
    slope_sees = any(j[b]["slope"] < .90 for b in ("16-31", "32+") if j[b]["rows"])
    c16 = j["claims16+"]
    fm_sees = bool(c16["claims"] >= 30 and c16["excess"] is not None and c16["excess"] > .05)
    res["slope_sees"], res["fm_sees"], res["fm_too_few"] = slope_sees, fm_sees, c16["claims"] < 30
    res["verdict"] = ("FLIGHT 1 STATISTICS SEE THE FLAG" if slope_sees and fm_sees else
                      "ONLY THE SLOPE SEES THE FLAG" if slope_sees else
                      "ONLY FALSE MASTERY SEES THE FLAG" if fm_sees else
                      "FLIGHT 1 STATISTICS CANNOT SEE THE FLAG")
    return res


def claim_survival(B):
    """K.2 on Bridge to Algebra 2006-07."""
    mast = B["E3_mast"]
    dense = dense_mask(B["item"], B["fold_of"])
    bm = bin_masks(B["opp"])
    z = norm.isf(np.clip(mast, 1e-300, 1 - 1e-16))
    sat = (mast <= 0) | (mast >= 1 - 1e-16)
    out = {}
    for lab, dm in (("dense", dense), ("sparse", ~dense)):
        for b, m in bm.items():
            s = dm & m
            cl = s & (mast >= CLAIM)
            d = {"rows": int(s.sum()), "claims": int(cl.sum()), "claim_share": float(cl.sum() / max(s.sum(), 1)),
                 "saturated_share_of_claims": float(sat[cl].mean()) if cl.sum() else None}
            for r in R_GRID:
                d[f"survive_r{r:g}"] = float((norm.sf(z[cl] / r) >= CLAIM).mean()) if cl.sum() else None
            out[f"{lab}/{b}"] = d
    cl = mast >= CLAIM
    out["all"] = {"claims": int(cl.sum()), **{f"survive_r{r:g}": float((norm.sf(z[cl] / r) >= CLAIM).mean())
                                                for r in R_GRID}}
    return out


def real_read(D, name, models):
    dense = dense_mask(D["item"], D["fold_of"])
    rng = np.random.default_rng(BOOT_SEED)
    out = {}
    for b, m in bin_masks(D["opp"]).items():
        s = dense & m
        if s.sum() < 1000:
            out[b] = {"rows": int(s.sum()), "too_few": True}
            continue
        d = {"rows": int(s.sum()), "learners": int(len(np.unique(D["users"][s])))}
        for mm in models:
            d[mm] = {"slope": recal(D["y"][s], D[mm][s]), "ci": boot_slope(D["y"][s], D[mm][s], D["users"][s], rng)}
        out[b] = d
    bad = [b for b, d in out.items() if "E3" in d and (d["E3"]["ci"][1] < .9 or d["E3"]["ci"][0] > 1.1)]
    out["verdict"] = ("REAL DENSE-ITEM SLOPE IN BAND AT EVERY COUNT" if not bad else
                      "REAL DENSE-ITEM SLOPE OUT OF BAND AT " + ", ".join(
                          f"{b} ({'below .9, over-confident' if out[b]['E3']['ci'][1] < .9 else 'above 1.1'})"
                          for b in bad))
    return out


def main():
    res = {"note": "Part K, traces/estimator_recovery.md; diagnostic on spent data only; flight 1 unchanged"}
    A = load_assist()
    res["K1_floor_assist17"] = floor(A)
    print("K1", res["K1_floor_assist17"]["instrument_check"]["pass"], res["K1_floor_assist17"]["verdict"], flush=True)
    res["K3_real_assist17"] = real_read(A, "assist17", ("E3",))
    print("K3 assist17", res["K3_real_assist17"]["verdict"], flush=True)
    del A
    B = load_bridge()
    res["K2_claims_bridge06"] = claim_survival(B)
    res["K3_real_bridge06"] = real_read(B, "bridge06", ("E3", "BLR"))
    print("K3 bridge06", res["K3_real_bridge06"]["verdict"], flush=True)
    OUT.write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
