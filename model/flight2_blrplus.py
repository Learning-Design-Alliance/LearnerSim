"""Flight 2 Amendment 9 (decided by human:david): Best-LR+, a report-only SECONDARY comparator. Its prior,
out/ledger/prior-flight2-blrplus-floor-1108.json, was committed alone before this file existed.

WHAT IT IS. Gervet et al. (2020)'s Best-LR, exactly as the flight's baseline (kt_check.encode: item one-hot, KC
multi-hot, phi(prior attempts) and phi(prior correct) per KC of the item, on the item and in total, phi = log(1 + x)),
PLUS DAS3H-style time-window counts per KC (Choffin et al. 2019): for each KC of the row, phi(prior attempts on the KC)
and phi(prior correct answers on the KC) within each of the windows 1 h, 1 d, 7 d and 30 d. The windows are Gervet's:
`WINDOW_LENGTHS = [3600 * 24 * 30, 3600 * 24 * 7, 3600 * 24, 3600]` in their encode.py (`-tw`, the DAS3H flag; the
all-time count, their fifth counter, is Best-LR's own). Why: the baseline Best-LR carries no time at all
(a separate study: "No time windows"), so a drop at a return in its residual is expected
by construction; Best-LR+ asks whether a simple published time model already absorbs it.

HOW IT IS FITTED. As the baseline Best-LR (flight1_bridge06.job_harness, copied below with this encoder): the same five
learner folds, C chosen from flight 1's grid by AUC on 20% inner learners (seed 100 + fold), then refitted on all
training learners; lbfgs, max_iter 1,000.

WHAT IT REPORTS. Its retention T on U and on all rows, computed exactly as the primary T (score_flight2.retention_on
on the judged context), beside Best-LR's and E3's. It never enters the verdict or any suffix, and an error reads
NOT READ (error: <type>) (M1).

THE FLOOR (spent half A; the prior's rule): flight 1's plain truth plus +a log(1 + attempts on the row's KC combination
in the last day), sized so Best-LR's plain T reaches -.075 (up to 3 fits); Best-LR+ (C = 1, out of fold, as the floor's
Best-LR) must read a plain T whose CI covers 0 and lies inside +-.03, and its plain T pooled over the 20 Best-LR null
worlds (t-CI) must lie inside +-.005. Otherwise the readout reads NOT READ (floor) in flight.

DATA: spent algebra0607 half A (the re-flight cache and its null worlds) in --floor and --selftest; in flight, the
run's own cache through flight2.py's job (after RUN-OPEN, behind its gate).

    python3 flight2_blrplus.py --floor [--workers 3]     # out/flight2-blrplus-floor.json
    python3 flight2_blrplus.py --selftest
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
WINDOWS_S = (3600, 3600 * 24, 3600 * 24 * 7, 3600 * 24 * 30)     # Gervet's WINDOW_LENGTHS, shortest first
FLOOR_REC = HERE / "out" / "flight2-blrplus-floor.json"
TARGET = -0.075
SEED_WORLD = 9301


def window_block(df, Q):
    """Per-KC windowed counts: for each KC of the row's item and each window w, phi(prior attempts on the KC in
    (t - w, t]) and phi(prior correct on the KC in (t - w, t]), prior meaning earlier rows of the learner. Returns csr
    (n x n_skills * 8): columns k * 8 + 2 * window + (0 attempts, 1 correct)."""
    from scipy import sparse
    n = len(df)
    n_items, K = Q.shape
    item = df.item_id.values
    qi, qk = np.nonzero(Q)
    order = np.argsort(qi, kind="stable")
    qi, qk = qi[order], qk[order]
    starts = np.searchsorted(qi, np.arange(n_items))
    lens = np.bincount(qi, minlength=n_items)
    rep = lens[item]
    row = np.repeat(np.arange(n), rep)
    offs = np.arange(rep.sum()) - np.repeat(np.cumsum(rep) - rep, rep)
    kc = qk[np.repeat(starts[item], rep) + offs]
    u = df.user_id.values[row].astype(np.int64)
    t = df.timestamp.values[row].astype(np.int64)
    y = df.correct.values[row].astype(np.float64)
    key = u * K + kc
    srt = np.lexsort((row, t, key))
    ks, ts_, ys = key[srt], t[srt], y[srt]
    m = len(srt)
    gstart = np.r_[0, np.flatnonzero(ks[1:] != ks[:-1]) + 1]
    gid = np.cumsum(np.r_[True, ks[1:] != ks[:-1]]) - 1
    gs = gstart[gid]
    C0 = np.r_[0.0, np.cumsum(ys)]
    big = int(ts_.max()) + max(WINDOWS_S) + 2
    comp = ks * big + ts_
    j = np.arange(m)
    vals, cols = [], []
    for wi, w in enumerate(WINDOWS_S):
        lo = np.searchsorted(comp, ks * big + (ts_ - w), side="right")
        lo = np.maximum(lo, gs)
        att = j - lo
        win = C0[j] - C0[lo]
        for which, v in ((0, att), (1, win)):
            vals.append(np.log1p(v))
            cols.append(kc[srt] * 8 + 2 * wi + which)
    rows = np.tile(row[srt], 8)
    return sparse.csr_matrix((np.concatenate(vals), (rows, np.concatenate(cols))), shape=(n, K * 8))


def encode_plus(df, Q):
    """Best-LR's design (kt_check.encode, unchanged) with the window block appended."""
    from scipy import sparse
    import flight2_floor as FL
    _, _, _, KT = FL.libs()
    return sparse.hstack([KT.encode(df, Q, True), window_block(df, Q)]).tocsr()


def job_harness_plus(df, Q, fold):
    """COPIED from flight1_bridge06.job_harness, with encode_plus: the fold's test predictions and the record."""
    from sklearn.metrics import roc_auc_score
    import flight2_floor as FL
    F, _, _, KT = FL.libs()
    X = encode_plus(df, Q)
    users = df.user_id.values
    y = df.correct.values
    groups = KT.folds(np.unique(users))
    te = np.isin(users, groups[fold])
    tr_users = np.setdiff1d(np.unique(users), groups[fold])
    rng = np.random.default_rng(F.SEED + 100 + fold)
    va = np.isin(users, rng.choice(tr_users, size=int(round(0.2 * len(tr_users))), replace=False))
    inner = ~te & ~va
    sel = {}
    for C in F.CS:
        p, it = KT.fit_predict(X[inner], y[inner], X[va], C)
        sel[str(C)] = {"val_auc": float(roc_auc_score(y[va], p)), "n_iter": it}
    C_best = max(F.CS, key=lambda c: sel[str(c)]["val_auc"])
    p, it = KT.fit_predict(X[~te], y[~te], X[te], C_best)
    return p, {"model": "Best-LR+", "fold": fold, "C": C_best, "n_iter": it, "n_test_rows": int(te.sum()),
               "inner": sel, "windows_s": list(WINDOWS_S)}


# ---------------------------------------------------------------- the floor (spent half A)
def recent_attempts(df, Q):
    """Attempts on the row's KC combination in the last day (prior rows), from the structure arrays."""
    u = df.user_id.values.astype(np.int64)
    c = df.combo.values.astype(np.int64)
    t = df.ts.values.astype(np.int64)
    key = u * (int(c.max()) + 1) + c
    srt = np.lexsort((np.arange(len(t)), t, key))
    ks, tt = key[srt], t[srt]
    gstart = np.r_[0, np.flatnonzero(ks[1:] != ks[:-1]) + 1]
    gs = gstart[np.cumsum(np.r_[True, ks[1:] != ks[:-1]]) - 1]
    big = int(tt.max()) + 86400 + 2
    lo = np.maximum(np.searchsorted(ks * big + tt, ks * big + (tt - 86400), side="right"), gs)
    out = np.zeros(len(t))
    out[srt] = np.arange(len(t)) - lo
    return out


def _fit(df, Q, y, plus):
    """Out of fold, C = 1, max_iter 1,000 (the floor's Best-LR, flight2_floor.fit_world), with or without the block."""
    from sklearn.linear_model import LogisticRegression
    import warnings
    import flight2_floor as FL
    _, _, _, KT = FL.libs()
    sim = df[["user_id", "item_id", "timestamp", "skill_id"]].copy()
    sim["correct"] = y
    X = encode_plus(sim, Q) if plus else KT.encode(sim, Q, True)
    pred = np.zeros(len(sim))
    users = sim.user_id.values
    iters = []
    for tu in KT.folds(np.unique(users)):
        tem = np.isin(users, tu)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            mdl = LogisticRegression(solver="lbfgs", max_iter=1000, C=1.0).fit(X[~tem], y[~tem])
        iters.append(int(mdl.n_iter_[0]))
        pred[tem] = mdl.predict_proba(X[tem])[:, 1]
    return pred, iters


def _job(kind, a, null_path=None):
    os.nice(19)
    import flight2_floor as FL
    import flight2_rivals as FR
    df, Q, ctx, struct = FR.halfA_inputs()
    if null_path is None:
        _, R, _, _ = FL.libs()
        y0, pt = R.truth(df, "plain", SEED_WORLD)
        lg = np.log(pt / (1 - pt)) + a * np.log1p(recent_attempts(df, Q))
        y = (np.random.default_rng(SEED_WORLD + 50000).random(len(df)) < 1 / (1 + np.exp(-lg))).astype(np.int32)
    else:
        y = np.load(null_path)["y"]
    pred, iters = _fit(df, Q, y, kind == "plus")
    fp = FR.SCR2 / "blrplus-floor" / f"{kind}-{'world-a%.4f' % a if null_path is None else Path(null_path).stem}.npz"
    fp.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(fp, y=y, pred=pred, iters=np.array(iters))
    return kind, a, str(null_path), str(fp)


def floor(workers=3):
    from concurrent.futures import ProcessPoolExecutor
    import flight2
    import flight2_floor as FL
    import flight2_rivals as FR
    _, R, _, _ = FL.libs(FR.HALF_A_CACHE)
    df, Q, ctx, struct = FR.halfA_inputs()
    A = FR.inputs(df, ctx, struct)
    rec = {"rule": "flight 2 Amendment 9: Best-LR+'s floor on spent half A (prior)",
           "windows_s": list(WINDOWS_S), "sizing": []}
    a = 0.3
    with ProcessPoolExecutor(max_workers=min(3, workers)) as ex:
        for step in range(3):                                 # size on Best-LR
            _, _, _, fp = ex.submit(_job, "base", a).result()
            z = np.load(fp)
            T = FR.plain_T(A, z["y"] - z["pred"])["T"]
            rec["sizing"].append({"a": a, "best_lr_plain_T": T})
            if T <= TARGET:
                break
            a = float(min(3.0, a * (TARGET / T if T < 0 else 3.0) * 1.1))
        rec["a"] = a
        rec["sized"] = bool(rec["sizing"][-1]["best_lr_plain_T"] <= TARGET)
        nulls = [p for _, _, p in FL.halfA_worlds()]
        jobs = [("plus", a, None)] + [("plus", 0.0, p) for p in nulls]
        res = list(ex.map(_job, *zip(*jobs)))
    zw = np.load(res[0][3])
    tw = FR.plain_T(A, zw["y"] - zw["pred"])
    tn = [FR.plain_T(A, np.load(r[3])["y"] - np.load(r[3])["pred"])["T"] for r in res[1:]]
    pooled = R.pooled(tn)
    cover = bool(tw["ci"][0] <= 0 <= tw["ci"][1] and -0.03 <= tw["ci"][0] and tw["ci"][1] <= 0.03)
    cent = bool(-0.005 <= pooled["ci"][0] and pooled["ci"][1] <= 0.005)
    rec.update(best_lr_plus_on_world=tw, best_lr_plus_converged_on_world=bool((zw["iters"] < 1000).all()),
               nulls_plain_T=tn, nulls_pooled=pooled, covers_0_within_03=cover, nulls_centred=cent,
               code_sha256=flight2.code_hashes(), run_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               verdict="BEST-LR+ FLOOR: PASS" if (rec["sized"] and cover and cent) else "BEST-LR+ FLOOR: FAIL")
    FLOOR_REC.write_text(json.dumps(rec, indent=1, default=float) + "\n")
    print(rec["verdict"], {"world_T": tw["T"], "ci": tw["ci"], "nulls": pooled["ci"]})
    return rec


def floor_status(committed=None, at_code=None):
    if not FLOOR_REC.exists():
        return False, "Best-LR+ floor record missing"
    if committed is not None and not committed(FLOOR_REC):
        return False, "Best-LR+ floor record not committed unchanged"
    if at_code is not None:
        ok, why = at_code(FLOOR_REC, ((layout.MODEL_REL + '/flight2_blrplus.py'),))
        if not ok:
            return False, why
    rec = json.loads(FLOOR_REC.read_text())
    return rec.get("verdict") == "BEST-LR+ FLOOR: PASS", f"{FLOOR_REC.name}: {rec.get('verdict')}"


def selftest():
    chk = {}
    import pandas as pd
    # a hand-checked toy: one learner, one KC, rows at 0 s, 1,800 s, 2 d, 2 d + 60 s; correct 1, 0, 1, 1
    df = pd.DataFrame({"user_id": [0, 0, 0, 0], "item_id": [0, 0, 0, 0], "timestamp": [0, 1800, 172800, 172860],
                       "correct": [1, 0, 1, 1], "skill_id": [0, 0, 0, 0]})
    Q = np.array([[1]], np.int8)
    B = window_block(df, Q).toarray()
    att_1h = np.expm1(B[:, 0]).round().astype(int)
    win_1h = np.expm1(B[:, 1]).round().astype(int)
    att_30d = np.expm1(B[:, 6]).round().astype(int)
    chk["window counts: 1 h attempts 0,1,0,1; 1 h correct 0,1,0,1; 30 d attempts 0,1,2,3"] = (
        list(att_1h) == [0, 1, 0, 1] and list(win_1h) == [0, 1, 0, 1] and list(att_30d) == [0, 1, 2, 3])
    chk["the windows are Gervet's (1 h, 1 d, 7 d, 30 d)"] = WINDOWS_S == (3600, 86400, 604800, 2592000)
    import flight2_rivals as FR
    dfA, QA, ctx, struct = FR.halfA_inputs()
    ra = recent_attempts(dfA, QA)
    chk["recent attempts are 0 at every return of 1 day or more"] = bool(
        (ra[np.nan_to_num(dfA.gap_days.values, nan=-1) >= 1.0] == 0).all())
    chk["recent attempts count prior rows only (0 at each pair's first row)"] = bool((ra[dfA.opp.values == 0] == 0).all())
    ok = all(chk.values())
    print(json.dumps({"selftest": "PASS" if ok else "FAIL", "checks": chk}, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["--floor"]:
        floor(int(a[a.index("--workers") + 1]) if "--workers" in a else 3)
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
