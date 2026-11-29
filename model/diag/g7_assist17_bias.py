"""G7 diagnosis: why Best-LR's systematic part T(p_true - pred) on the judged all-returns statistic reads +.014
on spent assist17's null worlds and ~0 on spent Algebra 2006-07 half A and bridge06.

Prior first: out/ledger/prior-g7-assist17-diagnosis.json (in an earlier commit). Write-up:
out/audit/g7-assist17-diagnosis-2026-11-09.md; aggregates out/audit/g7-assist17-diagnosis-2026-11-09.json.

DATA (all SPENT; read only through existing scratch caches and saved floor worlds; nothing new is downloaded):
  assist17   ASSISTments Longitudinal / 2017 (assist-longitudinal; research use, no redistribution): the flight-1-format
             cache $FLIGHT2_SCRATCH/assist17/cache (flight2.g6_cache) and G7's saved worlds $FLIGHT2_SCRATCH/assist17/floor.
  A          KDD Cup 2010 Algebra I 2006-07 half A (DataShop; research use, no redistribution), spent by: the
             re-flight cache and its stored v3 worlds (flight2_floor.halfA_worlds()).
  bridge06   KDD Cup 2010 Bridge to Algebra 2006-07 (DataShop ds4524), spent by flight 1: flight 1's cache and stored worlds.
  Only non-outcome arrays build the frames (flight2_floor.frame_from_arrays); outcomes are the planted ones in the
  world files. Half B, its structure cache and its floor folder are never opened; no KDD source file is opened.
No pinned file is edited: this file imports them read-only. Refits (--refit) write scratch files under
$FLIGHT2_SCRATCH/g7diag/ only. One core, nice 19.

    python3 diag/g7_assist17_bias.py --decompose          # saved worlds only, no refit
    python3 diag/g7_assist17_bias.py --refit <variant> <world> [...]
    python3 diag/g7_assist17_bias.py --report             # the aggregate JSON
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
SP = Path(layout.scratch(''))
os.environ.setdefault("FLIGHT2_SCRATCH", str(SP / "flight2"))

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import numpy as np  # noqa: E402

import flight2_floor as FF  # noqa: E402

A17_CACHE = FF.SCR2 / "assist17" / "cache"
A17_FLOOR = FF.SCR2 / "assist17" / "floor"
BR_CACHE = SP / "flight1"
WORK = FF.SCR2 / "g7diag"
OUTJ = HERE / "out" / "audit" / "g7-assist17-diagnosis-2026-11-09.json"
NULLS = FF.world_list()


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def frame(cache):
    z = np.load(Path(cache) / "rows-main.npz")
    return FF.frame_from_arrays({k: z[k] for k in FF.STRUCT_ARRAYS})


def world_paths(corpus):
    if corpus == "assist17":
        return [(f, n, FF.world_file(f, n, A17_FLOOR)) for f, n, _ in NULLS]
    if corpus == "A":
        return FF.halfA_worlds()
    out = []
    for f, n, _ in NULLS:
        if f == "plain" and n.startswith("null"):
            out.append((f, n, BR_CACHE / "jobs" / f"floor-world-{n}.npz"))
        else:
            out.append((f, n, SP / "floor-v3" / "bridge06" / f"null-{f}-{n}.npz"))
    return out


CACHES = {"assist17": A17_CACHE, "A": FF.HALF_A_CACHE, "bridge06": BR_CACHE}


# ---------------------------------------------------------------- the judged statistic as row weights
def judged_ctx(df):
    _, _, LB, _ = FF.libs()
    return LB.contexts(df)["all-returns"]


def row_weights(ctx):
    """flight1_bridge06.stat(2, ctx, r).mean() is linear in r: T = sum(w * r), w >= 0 on gap rows (summing to 1) and
    <= 0 on same-session rows (summing to -1). Returned with the stratum key used (kind x opportunity bin)."""
    ob = np.digitize(np.asarray(ctx.opp), [3, 10, 30])
    S = np.asarray(ctx.kind) * 4 + ob
    nk = int(S.max()) + 1
    key = ctx.u * nk + S
    M = ctx.nl * nk
    g, s = ctx.gap_rows, ctx.same_rows
    ng = np.bincount(key[g], minlength=M)
    ns = np.bincount(key[s], minlength=M)
    ok = (ng > 0) & (ns > 0)
    W = np.bincount(np.arange(M) // nk, np.where(ok, ng, 0), ctx.nl)
    has = W > 0
    N = has.sum()
    w = np.zeros(len(ctx.u))
    Wu = W[ctx.u]
    okr = ok[key]
    gi = g & okr & (Wu > 0)
    w[gi] = 1.0 / (N * Wu[gi])
    si = s & okr & (Wu > 0)
    w[si] = -(ng[key[si]] / (N * Wu[si] * ns[key[si]]))
    return w, S


def check_weights(df, ctx, w, worlds):
    F, _, _, _ = FF.libs()
    d = 0.0
    for _, _, z in worlds[:3]:
        r = z["p_true"] - z["pred"]
        d = max(d, abs(float(F.stat(2, ctx, r)[0].mean()) - float(w @ r)))
    return d


# ---------------------------------------------------------------- refits (scratch; one world per call)
VARIANTS = {
    "base": "flight2_floor.fit_world's fit exactly (must reproduce the saved pred)",
    "combo_kc": "Q replaced by the one-hot of the item's KC combination (Best-LR's per-KC counts become the planted opp)",
    "no_total": "the two learner-total count columns (log1p total attempts, log1p total wins) dropped",
    "no_item_counts": "the two item count columns (log1p prior attempts / wins on the item) dropped",
    "oracle_alpha": "the planted learner ability alpha_u added as one column (an oracle: tests ability estimation)",
    "C10": "C = 10 in place of 1",
}


def planted_alpha(df, fam, name, seed):
    """alpha_u as planted() draws it (planted_world and truth both draw alpha first from default_rng(seed))."""
    F, _, _, _ = FF.libs()
    sd = F.FLOOR_WORLDS[name][1] if name in F.FLOOR_WORLDS else seed
    return np.random.default_rng(sd).normal(0, 1, int(df.user_id.max()) + 1)


def design(df, Q, y, variant, alpha=None):
    from scipy import sparse
    _, _, _, KT = FF.libs()
    sim = df[["user_id", "item_id", "timestamp", "skill_id"]].copy()
    sim["correct"] = y
    if variant == "combo_kc":
        combo_of_item = np.unique(Q, axis=0, return_inverse=True)[1].ravel()
        Q = np.eye(int(combo_of_item.max()) + 1, dtype=np.int8)[combo_of_item]
    X = KT.encode(sim, Q, True)
    ni, ns = Q.shape
    att0 = ni + ns
    win0 = att0 + ns + 2
    drop = {"no_total": [att0 + ns + 1, win0 + ns + 1], "no_item_counts": [att0 + ns, win0 + ns]}.get(variant)
    if drop:
        keep = np.setdiff1d(np.arange(X.shape[1]), drop)
        X = X[:, keep]
    if variant == "oracle_alpha":
        X = sparse.hstack([X, sparse.csr_matrix(alpha[df.user_id.values][:, None])]).tocsr()
    return X


def refit(fam, name, variant):
    from sklearn.linear_model import LogisticRegression
    import warnings
    _, _, _, KT = FF.libs()
    os.nice(19)
    fp = WORK / f"refit-{variant}-{fam}-{name}.npz"
    if fp.exists():
        return fp
    df, Q = frame(A17_CACHE)
    seed = {n: s for f, n, s in NULLS}[name]
    zs = np.load(FF.world_file(fam, name, A17_FLOOR))
    y, pt, _ = FF.planted(df, fam, name, seed)
    assert np.array_equal(y, zs["y"]) and np.array_equal(pt, zs["p_true"]), "planted() does not reproduce the saved world"
    alpha = planted_alpha(df, fam, name, seed) if variant == "oracle_alpha" else None
    X = design(df, Q, y, variant, alpha)
    C = 10.0 if variant == "C10" else 1.0
    pred = np.zeros(len(df))
    users = df.user_id.values
    iters = []
    t0 = time.time()
    for tu in KT.folds(np.unique(users)):
        tem = np.isin(users, tu)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            m = LogisticRegression(solver="lbfgs", max_iter=1000, C=C).fit(X[~tem], y[~tem])
        iters.append(int(m.n_iter_[0]))
        pred[tem] = m.predict_proba(X[tem])[:, 1]
    WORK.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(fp, pred=pred, iters=np.array(iters))
    log("refit", variant, fam, name, f"{time.time() - t0:.0f}s", iters,
        "max |pred - saved|", float(np.abs(pred - zs["pred"]).max()))
    return fp


# ---------------------------------------------------------------- scoring refits, and option 2's cost
def score_refits():
    """systematic part T(p_true - pred) and T(y - pred) of every refit present, beside the saved fit's."""
    df, _ = frame(A17_CACHE)
    w, _ = row_weights(judged_ctx(df))
    out = {}
    for fp in sorted(WORK.glob("refit-*.npz")):
        variant, fam, name = fp.stem[len("refit-"):].split("-", 2)
        zs = np.load(FF.world_file(fam, name, A17_FLOOR))
        zr = np.load(fp)
        out[f"{variant}:{fam}:{name}"] = {
            "systematic": float(w @ (zs["p_true"] - zr["pred"])), "T": float(w @ (zs["y"] - zr["pred"])),
            "saved_systematic": float(w @ (zs["p_true"] - zs["pred"])),
            "max_abs_pred_diff_vs_saved": float(np.abs(zr["pred"] - zs["pred"]).max()),
            "converged": bool((zr["iters"] < 1000).all())}
    return out


def option2_cost(rec):
    """The bias-corrected T on assist17's own nulls (registration DRAFT s4.2): each null in turn plays the real T and is
    corrected by the pooled mean of the other 19 (leave-one-out, so it is not centred by construction), its CI
    widened to sqrt(hw^2 + (1.96 SE of the null mean)^2). Reported: coverage of 0, the widened half-width against
    the plain one, and the cross-family transfer (each family corrected by the other two families' nulls)."""
    W = rec["worlds"]
    T = np.array([x["T"] for x in W])
    hw = np.array([(x["ci"][1] - x["ci"][0]) / 2 for x in W])
    fam = np.array([x["family"] for x in W])
    loo = []
    for j in range(len(W)):
        o = np.delete(T, j)
        m, se = o.mean(), o.std(ddof=1) / np.sqrt(len(o))
        h = np.sqrt(hw[j] ** 2 + (1.96 * se) ** 2)
        loo.append((T[j] - m, h))
    loo = np.array(loo)
    cross = {}
    for f in ("plain", "slopes", "itemfreq"):
        o = T[fam != f]
        m, se = o.mean(), o.std(ddof=1) / np.sqrt(len(o))
        sel = fam == f
        h = np.sqrt(hw[sel] ** 2 + (1.96 * se) ** 2)
        c = T[sel] - m
        cross[f] = {"mean_corrected": float(c.mean()), "covers0": int((np.abs(c) <= h).sum()), "k": int(sel.sum())}
    full_se = T.std(ddof=1) / np.sqrt(len(T))
    return {"loo_mean_corrected": float(loo[:, 0].mean()), "loo_sd_corrected": float(loo[:, 0].std(ddof=1)),
            "loo_covers0": int((np.abs(loo[:, 0]) <= loo[:, 1]).sum()), "k": len(W),
            "median_plain_halfwidth": float(np.median(hw)), "median_widened_halfwidth": float(np.median(loo[:, 1])),
            "widening_factor_median": float(np.median(loo[:, 1] / hw)),
            "null_mean": float(T.mean()), "null_mean_se": float(full_se),
            "corrected_halfwidth_at_median_hw_with_all_20": float(np.sqrt(np.median(hw) ** 2 + (1.96 * full_se) ** 2)),
            "sd_over_median_boot_se": float(T.std(ddof=1) / np.median([x["boot_se"] for x in W])),
            "cross_family": cross}


def kc_learning_world(df, Q, seed):
    """DIAGNOSTIC world (not a floor world): truth's plain construction (alpha, delta, then y, from default_rng(seed)),
    with the learning term on Best-LR's own unit: 0.3 x the mean over the item's KCs of log1p(prior attempts on that
    KC), in place of 0.3 log1p(opp on the KC combination)."""
    import pandas as pd
    rng = np.random.default_rng(seed)
    nl, I = int(df.user_id.max()) + 1, int(df.item_id.max()) + 1
    alpha = rng.normal(0, 1, nl)
    delta = rng.normal(0, 1, I)
    n, item = len(df), df.item_id.values
    qi, qk = np.nonzero(Q)
    o = np.argsort(qi, kind="stable")
    qi, qk = qi[o], qk[o]
    starts = np.searchsorted(qi, np.arange(Q.shape[0]))
    rep = np.bincount(qi, minlength=Q.shape[0])[item]
    row = np.repeat(np.arange(n), rep)
    offs = np.arange(rep.sum()) - np.repeat(np.cumsum(rep) - rep, rep)
    kc = qk[np.repeat(starts[item], rep) + offs]
    att = pd.DataFrame({"u": df.user_id.values[row], "k": kc}).groupby(["u", "k"], sort=False).cumcount().values
    learn = np.bincount(row, np.log1p(att), n) / rep
    pt = 1 / (1 + np.exp(-(alpha[df.user_id.values] - delta[item] + 0.3 * learn)))
    y = (rng.random(n) < pt).astype(np.int32)
    return y, pt


def kc_world_fit(seed):
    from sklearn.linear_model import LogisticRegression
    import warnings
    _, _, _, KT = FF.libs()
    os.nice(19)
    fp = WORK / f"kcworld-s{seed}.npz"
    if fp.exists():
        return fp
    df, Q = frame(A17_CACHE)
    y, pt = kc_learning_world(df, Q, seed)
    X = design(df, Q, y, "base")
    pred = np.zeros(len(df))
    users = df.user_id.values
    iters = []
    for tu in KT.folds(np.unique(users)):
        tem = np.isin(users, tu)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            m = LogisticRegression(solver="lbfgs", max_iter=1000, C=1.0).fit(X[~tem], y[~tem])
        iters.append(int(m.n_iter_[0]))
        pred[tem] = m.predict_proba(X[tem])[:, 1]
    WORK.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(fp, y=y, p_true=pt, pred=pred, iters=np.array(iters))
    log("kc world", seed, iters)
    return fp


def score_kc_worlds():
    F, R, _, _ = FF.libs()
    df, _ = frame(A17_CACHE)
    ctx = judged_ctx(df)
    out = {}
    for fp in sorted(WORK.glob("kcworld-s*.npz")):
        z = np.load(fp)
        r = R.summ(*F.stat(2, ctx, z["y"] - z["pred"]))
        out[fp.stem] = {"T": r["T"], "ci": r["ci"], "systematic": float(F.stat(2, ctx, z["p_true"] - z["pred"])[0].mean()),
                        "noise": float(F.stat(2, ctx, z["y"] - z["p_true"])[0].mean()),
                        "converged": bool((z["iters"] < 1000).all())}
    return out


def kc_structure(df, Q):
    """Structure only: how far Best-LR's per-KC counts can depart from the planted per-combination opportunity."""
    import pandas as pd
    n, item = len(df), df.item_id.values
    U = np.unique(Q, axis=0)
    qi, qk = np.nonzero(Q)
    o = np.argsort(qi, kind="stable")
    qi, qk = qi[o], qk[o]
    starts = np.searchsorted(qi, np.arange(Q.shape[0]))
    rep = np.bincount(qi, minlength=Q.shape[0])[item]
    row = np.repeat(np.arange(n), rep)
    offs = np.arange(rep.sum()) - np.repeat(np.cumsum(rep) - rep, rep)
    kc = qk[np.repeat(starts[item], rep) + offs]
    att = pd.DataFrame({"u": df.user_id.values[row], "k": kc}).groupby(["u", "k"], sort=False).cumcount().values
    mx = np.zeros(n)
    np.maximum.at(mx, row, att)
    la = np.bincount(row, np.log1p(att), n) / rep
    return {"kcs": int(Q.shape[1]), "kc_combinations": int(len(U)), "combinations_per_kc": float(len(U) / Q.shape[1]),
            "share_rows_multi_kc": float((Q[item].sum(1) > 1).mean()),
            "share_rows_kc_in_several_combinations": float(((Q[item] * (U.sum(0) > 1)).sum(1) > 0).mean()),
            "share_rows_kc_count_above_combination_opp": float((mx > df.opp.values).mean()),
            "mean_log_count_excess": float((la - np.log1p(df.opp.values)).mean())}


def decompose(corpus):
    df, Q = frame(CACHES[corpus])
    ctx = judged_ctx(df)
    w, S = row_weights(ctx)
    ws = []
    for f, n, p in world_paths(corpus):
        z = np.load(p)
        ws.append((f, n, {k: z[k] for k in ("y", "pred", "p_true")}))
    R = np.array([z["p_true"] - z["pred"] for _, _, z in ws])
    sysT = R @ w
    g, s_ = w > 0, w < 0
    rbar = R.mean(0)
    opp = df.opp.values
    prof = {}
    for a, b in [(1, 3), (3, 10), (10, 30), (30, 10 ** 9)]:
        m = (opp >= a) & (opp < b)
        prof[f"opp {a}-{b if b < 10 ** 9 else 'inf'}"] = {"gap_rows_mean_r": float(rbar[m & g].mean()),
                                                          "same_rows_mean_r": float(rbar[m & s_].mean())}
    return {"weights_reproduce_stat_maxdiff": check_weights(df, ctx, w, ws),
            "systematic_mean_20": float(sysT.mean()), "systematic_sd_20": float(sysT.std(ddof=1)),
            "gap_side_mean": float((R[:, g] @ w[g]).mean()), "same_side_mean": float((R[:, s_] @ -w[s_]).mean()),
            "first_opportunity_rows_mean_r": float(rbar[np.isnan(df.gap_days.values)].mean()),
            "residual_by_opportunity_at_matched_opp": prof, "structure": kc_structure(df, Q)}


def report():
    rec = json.loads((HERE / "out" / "flight2-blr-assist17-rehearsal.json").read_text())
    hb = json.loads((HERE / "out" / "reflight-halfb-structure-algebra0607.json").read_text())
    hbs = hb["after_filters_before_outcome_filter"]
    out = {"rule": "out/ledger/prior-g7-assist17-diagnosis.json, verdict_rule",
           "corpora": {c: decompose(c) for c in ("assist17", "A", "bridge06")},
           "refits_assist17": score_refits(), "kc_learning_worlds_assist17": score_kc_worlds(),
           "half_B_counted_structure": {"source": "out/reflight-halfb-structure-algebra0607.json (committed; no half-B file opened)",
                                        "kcs": hbs["kcs"], "kc_combinations": hbs["kc_combinations"],
                                        "combinations_per_kc": hbs["kc_combinations"] / hbs["kcs"],
                                        "share_rows_multi_kc": hbs["share_rows_multi_kc"],
                                        "mean_kcs_per_item": hbs["mean_kcs_per_item"]},
           "option2_on_assist17_nulls": option2_cost(rec)}
    OUTJ.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps(out, indent=1, default=float))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refit", nargs="+", metavar=("VARIANT", "FAM:NAME"))
    ap.add_argument("--score-refits", action="store_true")
    ap.add_argument("--option2", action="store_true")
    ap.add_argument("--kc-world", type=int, nargs="*")
    ap.add_argument("--score-kc-worlds", action="store_true")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    if a.report:
        return report()
    if a.kc_world:
        for sd in a.kc_world:
            kc_world_fit(sd)
    if a.score_kc_worlds:
        print(json.dumps(score_kc_worlds(), indent=1))
    if a.score_refits:
        print(json.dumps(score_refits(), indent=1))
    if a.option2:
        rec = json.loads((HERE / "out" / "flight2-blr-assist17-rehearsal.json").read_text())
        print(json.dumps(option2_cost(rec), indent=1))
    if a.refit:
        v = a.refit[0]
        assert v in VARIANTS, v
        for fn in a.refit[1:]:
            fam, name = fn.split(":")
            refit(fam, name, v)


if __name__ == "__main__":
    main()
