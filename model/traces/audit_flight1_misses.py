"""Fresh-eyes audit of flight 1's misses (N1, N3, retention), levels 1-4: diagnostics on flight 1's saved per-row
predictions. Record: traces/audit_flight1_misses.md. NOT flight 1's result: the flight is spent; nothing here
re-scores it or changes a verdict.

DATA: reads flight 1's row cache ($FLIGHT1_SCRATCH/rows-main.npz, built from `kddcup2010-bridge06`, DataShop ds4524:
research use, no redistribution) and its per-row prediction files in $FLIGHT1_SCRATCH/jobs. Nothing leaves the
working copy except the aggregates printed and written to traces/audit_flight1_misses.json.

Checks (rules and priors written first in the .md):
  L3  AUC (sklearn) and the recalibration slope (unpenalised logistic of y on logit p, by an independent IRLS) recomputed
      from the saved predictions, all rows and U, E3 and Best-LR.
  L4  the per-row alignment of E3's output: Att(test rows) keeps df order (items, outcomes, help), including the 71,997
      tied-time rows, which the flight's own assertion (times and learners only) cannot see.
  L2  item information: share of test rows whose item has >= 30 training rows (estimator.calibrate's MIN_AB; below it
      an item gets its component's centre a, b); the E3 - Best-LR gap on each side; an out-of-fold item offset added to
      E3's logit (diagnostic only).
  N3  where the slope is lost: by opportunity band, mastery claimed or not, first step or not; slope after a per-
      component offset.
  Ret T (statistic version 2) on U-strict, by gap bin, and with help-coded rows dropped from gap rows only.
Usage: FLIGHT1_SCRATCH=... python3 traces/audit_flight1_misses.py
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)

HERE = Path(__file__).resolve().parent
ROOT = layout.repo(HERE.parent)
F1 = ROOT / layout.outside('flight1-bridge06')
sys.path.insert(0, str(F1))
FL = layout.need("flight1_bridge06", "flight 1's module (the flight1-bridge06 study)")  # noqa: E402

JOBS = FL.JOBS


def logit(p):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return np.log(p / (1 - p))


def recal(y, p):
    """Independent IRLS for y ~ a + b logit(p); returns (a, b)."""
    z = logit(p)
    X = np.column_stack([np.ones_like(z), z])
    w = np.array([0.0, 1.0])
    for _ in range(50):
        q = 1 / (1 + np.exp(-(X @ w)))
        W = q * (1 - q)
        step = np.linalg.solve((X * W[:, None]).T @ X, X.T @ (y - q))
        w = w + step
        if np.abs(step).max() < 1e-10:
            break
    return float(w[0]), float(w[1])


def main():
    from sklearn.metrics import roc_auc_score
    KT = FL.kt()
    DF = FL.DFm()
    df, Q = FL.rows("main")
    n = len(df)
    y = df.correct.values.astype(float)
    users = df.user_id.values
    groups = KT.folds(np.unique(users))
    S, hint_first, ambiguous = FL.sets(df)
    P = {}
    for m in ("IRT", "Best-LR"):
        p = np.full(n, np.nan)
        for f, tu in enumerate(groups):
            p[np.isin(users, tu)] = np.load(JOBS / f"harness-main-{m}-f{f}.npy")
        P[m] = p
    mast = np.full(n, np.nan)
    e3 = np.full(n, np.nan)
    fold_of = np.full(n, -1)
    for f in range(5):
        z = np.load(JOBS / f"est-cur-f{f}.npz")
        e3[z["rows"]] = z["E3"]
        mast[z["rows"]] = z["E3_mast"]
        fold_of[z["rows"]] = f
    P["E3"] = e3
    res = {"note": "diagnostic only; not flight 1's result"}

    # ---- L3: recompute
    f1 = json.loads((F1 / "out/flight1.json").read_text())
    l3 = {}
    for s in ("all", "U"):
        for m in ("E3", "Best-LR", "IRT"):
            ss = S[s]
            a, b = recal(y[ss], P[m][ss])
            l3[f"{s}/{m}"] = {"auc_sklearn": float(roc_auc_score(y[ss], P[m][ss])), "slope_irls": b, "int_irls": a,
                              "auc_printed": f1["models"][s][m]["auc"], "slope_printed": f1["models"][s][m]["cal_slope"]}
    res["L3"] = l3
    print("L3", json.dumps(l3, indent=0))

    # ---- L4: alignment of E3's rows, tied times included
    import estimator as ES
    ties = np.r_[False, (users[1:] == users[:-1]) & (df.t.values[1:] == df.t.values[:-1])]
    ties = ties | np.r_[ties[1:], False]
    al = {}
    for f in range(5):
        te = fold_of == f
        rws = np.flatnonzero(te)
        ob = FL.obs_from(df, y).subset(te)
        at = ES.Att(ob)
        al[f] = {"items_equal": bool(np.array_equal(at.ob.i, df.item_id.values[rws])),
                 "y_equal": bool(np.array_equal(at.ob.y, y[rws])),
                 "tied_rows_in_fold": int(ties[rws].sum())}
    res["L4_alignment"] = al
    print("L4", al)

    # ---- L2: item information E3 discards
    it = df.item_id.values
    I = int(it.max()) + 1
    l2 = {"per_fold": {}}
    own = np.zeros(n, bool)
    off = np.zeros(n)
    for f in range(5):
        te = fold_of == f
        ntr = np.bincount(it[~te], minlength=I)
        own[te] = ntr[it[te]] >= 30
        # out-of-fold item offset on E3's logit: residual sum / (count + 20) from the other folds' OOF predictions
        r = y[~te] - e3[~te]
        sr = np.bincount(it[~te], r, I)
        w = np.bincount(it[~te], e3[~te] * (1 - e3[~te]), I)
        off[te] = (sr / (w + 20.0))[it[te]]
        l2["per_fold"][f] = {"share_test_rows_item_ge30": float(own[te].mean()),
                             "share_test_rows_item_unseen": float((ntr[it[te]] == 0).mean())}
    e3o = 1 / (1 + np.exp(-(logit(e3) + off)))
    for s in ("all", "U"):
        ss = S[s]
        d = {}
        for lab, sel in (("item>=30", own), ("item<30", ~own)):
            q = ss & sel
            d[lab] = {"rows": int(q.sum()), "E3": float(roc_auc_score(y[q], e3[q])),
                      "Best-LR": float(roc_auc_score(y[q], P["Best-LR"][q])), "IRT": float(roc_auc_score(y[q], P["IRT"][q]))}
        d["E3+item_offset_auc"] = float(roc_auc_score(y[ss], e3o[ss]))
        d["E3+item_offset_slope"] = recal(y[ss], e3o[ss])[1]
        d["E3_auc"] = float(roc_auc_score(y[ss], e3[ss]))
        d["Best-LR_auc"] = float(roc_auc_score(y[ss], P["Best-LR"][ss]))
        l2[s] = d
    res["L2_items"] = l2
    print("L2", json.dumps(l2, indent=0))

    # ---- N3: where the slope is lost (all rows, the judged set)
    n3 = {}
    opp = df.opp.values
    cuts = {"opp 1": opp == 0, "opp 2-3": (opp >= 1) & (opp < 3), "opp 4-15": (opp >= 3) & (opp < 15),
            "opp 16+": opp >= 15, "mastery claimed": mast >= 0.95, "not claimed": mast < 0.95,
            "first step of view": df.first_step.values, "later step": ~df.first_step.values,
            "item>=30": own, "item<30": ~own}
    for lab, sel in cuts.items():
        a, b = recal(y[sel], e3[sel])
        a2, b2 = recal(y[sel], P["Best-LR"][sel])
        n3[lab] = {"rows": int(sel.sum()), "share": float(sel.mean()), "E3_slope": b, "E3_int": a, "BLR_slope": b2,
                   "E3_mean_pred": float(e3[sel].mean()), "obs": float(y[sel].mean())}
    n3["E3+item_offset_all_rows_slope"] = recal(y, e3o)[1]
    # per-component offset (OOF) on E3's logit
    k = df.combo.values
    K = int(k.max()) + 1
    offk = np.zeros(n)
    for f in range(5):
        te = fold_of == f
        r = y[~te] - e3[~te]
        sr = np.bincount(k[~te], r, K)
        w = np.bincount(k[~te], e3[~te] * (1 - e3[~te]), K)
        offk[te] = (sr / (w + 20.0))[k[te]]
    e3k = 1 / (1 + np.exp(-(logit(e3) + offk)))
    n3["E3+component_offset_all_rows_slope"] = recal(y, e3k)[1]
    n3["E3+component_offset_all_rows_auc"] = float(roc_auc_score(y, e3k))
    n3["share_mastery_claimed"] = float((mast >= 0.95).mean())
    res["N3"] = n3
    print("N3", json.dumps(n3, indent=0))

    # ---- retention: U-strict, gap bins, help rows
    ret = {}
    gap = df.gap_days.values
    for setname in ("U", "U-strict", "all"):
        ctx = FL.ctx_for(df, None if setname == "all" else S[setname])
        r = {}
        for m in ("E3", "Best-LR"):
            D, meta = FL.stat(2, ctx, y - P[m])
            r[m] = FL.summarise(D, meta)
        ret[setname] = r
    # by gap bin (gap rows restricted to the bin; same-session rows unchanged), on U, Best-LR
    bins = {}
    g = np.nan_to_num(gap, nan=-1)
    for lo, hi in ((1, 3), (3, 7), (7, 14), (14, 28.0001)):
        ctx = FL.ctx_for(df, S["U"])
        ctx.gap_rows = ctx.gap_rows & (g >= lo) & (g < hi)
        D, meta = FL.stat(2, ctx, y - P["Best-LR"])
        bins[f"{lo}-{round(hi)}"] = FL.summarise(D, meta)
    ret["Best-LR_U_by_gap_bin"] = bins
    # gap rows' share of each outcome kind vs same-session, all rows (v2 strata pooled)
    ctx = FL.ctx_for(df)
    ret["rates"] = {nm: {"rows": int(sel.sum()), "cfa": float(y[sel].mean()), "hint_first": float(hint_first[sel].mean()),
                         "ambiguous": float(ambiguous[sel].mean()),
                         "error_no_hint": float(((y == 0) & (df.hints.values == 0))[sel].mean())}
                    for nm, sel in (("gap", ctx.gap_rows), ("same", ctx.same_rows))}
    # help shift as a share of T (all rows, Best-LR): T with help-coded CFA-0 rows recoded as correct on gap AND same
    # rows (an upper bound on what help coding can carry)
    yh = y.copy()
    yh[(y == 0) & (df.hints.values >= 1)] = 1.0
    D, meta = FL.stat(2, ctx, yh - P["Best-LR"])
    ret["all_rows_help_recoded_correct_Best-LR"] = FL.summarise(D, meta)
    res["retention"] = ret
    print("RET", json.dumps(ret, indent=0))
    (HERE / "audit_flight1_misses.json").write_text(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
