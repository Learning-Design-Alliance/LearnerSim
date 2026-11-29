"""Flight 2 answerability: which secondary and tertiary candidates half B's log can answer, judged on SPENT
half A of KDD Algebra I 2006-07 (same tutor, format and school-year schedule). Prior and verdict rule committed first:
out/ledger/prior-flight2-answerability-1107.json. Output: out/audit/flight2-answerability-2026-11-07.{md,json}.

DATA:
  kddcup2010-algebra0607  Algebra I 2006-07 train ($KDD_ALGEBRA0607; DataShop ds4524 terms, research use, no
                          redistribution). HALF A ONLY (spent by the re-flight). The run-cache fields (cfa, inc,
                          hints, ts, combo, opp, gap) come from the re-flight's half-A cache, which flight2_loader's
                          rehearse mode reproduces byte for byte (G4, out/flight2-g4-rehearsal.json). The extra outcome
                          fields half A may be read for (Step Duration, Correct/Error Step Duration, Corrects, Step Start
                          Time) are read here through the loader's own half rule (flight2_loader._pass1, --keep A): half
                          B's rows are dropped by awk before cut, so no half-B byte reaches Python. Raw rows and per-row
                          arrays stay on the working copy ($FLIGHT2_SCRATCH/answerability). Only aggregates are committed.
  Half B: NOT READ, by any path. Every count stated for half B is half A's scaled (the structure file's counts are the
  only half-B numbers used, and they are non-outcome).

THE CANDIDATES (tiers; mechanisms.yaml records help-seeking-gaming, effort-state, attribution-persistence):
  H1   help after an engaged error, by attainment half (targets H1_bottom_1101b / H1_top_1101b; Wood & Wood 1999:
       top .27 > bottom .11; the model's base reads bottom .16 > top .122, the reverse). Statistic D = mean over top-half
       learners minus mean over bottom-half learners of the per-learner share of engaged errors (CFA 0, no hint) whose
       next opportunity on the same KC combination, within a day, has any hint. Attainment = U accuracy over the
       learner's first 25% of rows (a pre-test stand-in; half B has no pre-test); D is read on the remaining 75%.
  S4   error-triggered help (C1 draft S4): Mantel-Haenszel OR of any hint on the next opportunity (same combination,
       within a day) after an engaged error against after a correct first attempt, strata learner x decile of the next
       row's predicted success (a cross-fitted PFA-style logistic, the stand-in for E3's predictive P in flight).
  G    gaming by step-level rule proxies (bottom-out: hints >= the step's maximum over learners, max >= 2, step <= 10 s
       per hint; rapid guess-and-check: incorrects >= 3, error time <= 3 s per incorrect). G2_share / G2_heavy analogues,
       and C1 S1's problem-level r (gaming share vs accuracy on unflagged rows).
  E    effort: rapid answers (step <= 3 s and wrong first) and slow tail (step > 4x the learner's median), per
       learner-day; effort-state's attention rival says both shares rise together within a session.
  P    persistence: a problem view abandoned (fewer distinct steps than the problem's modal count among complete
       first views, and not the learner's last view of that problem ...), against the error run before it.

FLOORS: every statistic is re-read on worlds built on half A's own rows (structure, learners, sequence kept; the
outcome of the statistic replaced by draws with a planted effect of the target's size, or none), 20 seeds each, and on
a deranged control (the unit the contrast is assigned to, deranged within its family).

    nice -n 19 python3 flight2_answerability.py --stage load       # extra fields, aligned to the cache (scratch)
    nice -n 19 python3 flight2_answerability.py --stage all        # every statistic, positivity, floor; writes out/
"""
from __future__ import annotations

import argparse
import io
import json
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

HERE = Path(__file__).resolve().parent
ROOT = layout.repo(HERE)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
import flight2_loader as FL  # noqa: E402
import reflight_loader as L  # noqa: E402
from shared.paths import data_path  # noqa: E402
from shared import holdout  # noqa: E402  (the held-out budget, holdout.yaml; PROCESS 39)

SCR = Path(os.environ.get("FLIGHT2_SCRATCH", str(FL.SCRATCH_ROOT / "flight2"))) / "answerability"
CACHE_A = FL.REFLIGHT_HALF_A
OUT_JSON = HERE / "out" / "audit" / "flight2-answerability-2026-11-07.json"
EXTRA = ["Step Start Time", "Step Duration (sec)", "Correct Step Duration (sec)", "Error Step Duration (sec)",
         "Corrects"]
DAY = 86400.0
NSEED = 20


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)


# ---------------------------------------------------------------- stage load: half A extra fields, aligned
def stage_load():
    holdout.require("kddcup2010-algebra0607", part="A", state="spent")    # half A only, and only while it is spent
    holdout.require("kddcup2010-algebra0607", part="B", state="reserved")  # half B is dropped before any field is parsed
    cfg = L.CORPORA["algebra0607"]
    if not os.environ.get(cfg["env"]):
        raise SystemExit(f"set ${cfg['env']}")
    path = data_path(cfg["env"])
    head = FL._header(path, cfg)
    SCR.mkdir(parents=True, exist_ok=True)
    kept, dropped, n_kept, ids_file, p1 = FL._pass1(path, cfg["salt"], "A", SCR)      # half A only
    log("pass1", json.dumps(p1))
    run_fields = ["Anon Student Id", "Problem Name", "Problem View", "Step Name", "First Transaction Time",
                  "Correct First Attempt", "Incorrects", "Hints", cfg["kc"]]
    fields = sorted(run_fields + EXTRA, key=head.index)            # cut keeps the file's column order
    idx = [head.index(c) + 1 for c in fields]
    q = shlex.quote
    cmd = (f"awk -F'\\t' 'NR==FNR{{k[$0]=1;next}} FNR==1 || ($2 in k)' {q(str(ids_file))} {q(str(path))} "
           f"| cut -f {','.join(map(str, idx))}")
    p2 = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
    raw = pd.read_csv(io.TextIOWrapper(p2.stdout, encoding="utf-8"), sep="\t", dtype=str, quoting=3,
                      keep_default_na=False, na_values=[""])
    assert p2.wait() == 0 and list(raw.columns) == fields
    assert len(raw) == n_kept and set(raw["Anon Student Id"].unique()) == set(kept)
    # the same row build as flight2_loader.build (with_outcome=True, variant main), carrying the extra columns
    cfa = pd.to_numeric(raw["Correct First Attempt"], errors="coerce")
    raw = raw[cfa.isin([0, 1]).values]
    raw = raw[raw[cfg["kc"]].notna()]
    ft = pd.to_datetime(raw["First Transaction Time"])
    st = pd.to_datetime(raw["Step Start Time"], errors="coerce")
    t0 = ft.min()
    df = pd.DataFrame({
        "user": raw["Anon Student Id"].values, "item": (raw["Problem Name"] + ":" + raw["Step Name"]).values,
        "problem": raw["Problem Name"].values, "view": raw["Problem View"].astype(int).values,
        "ts": ((ft - t0).dt.total_seconds()).astype(np.int64).values,
        "st": ((st - t0).dt.total_seconds()).values,
        "dur": pd.to_numeric(raw["Step Duration (sec)"], errors="coerce").values,
        "cdur": pd.to_numeric(raw["Correct Step Duration (sec)"], errors="coerce").values,
        "edur": pd.to_numeric(raw["Error Step Duration (sec)"], errors="coerce").values,
        "corrects": pd.to_numeric(raw["Corrects"], errors="coerce").values,
        "file_order": raw.index.values.astype(np.int64)})
    del raw
    df = df.drop_duplicates(["user", "item", "ts"])
    n_u = df.groupby("user")["user"].transform("size").values
    df = df[n_u >= L.MIN_ROWS]
    df = df.sort_values(["user", "ts", "file_order"], kind="stable").reset_index(drop=True)
    z = np.load(CACHE_A / "rows-main.npz")
    users = (CACHE_A / "users-main.txt").read_text().split("\n")[:-1]
    uid = pd.Categorical(df.user.values, categories=users).codes
    ok = {"rows": len(df) == len(z["ts"]), "user": bool(np.array_equal(uid, z["user_id"])),
          "ts": bool(np.array_equal(df.ts.values, z["ts"]))}
    log("alignment", ok)
    assert all(ok.values()), ok
    pid = pd.factorize(df.problem.values)[0]
    np.savez(SCR / "extra-A.npz", st=df.st.values, dur=df.dur.values, cdur=df.cdur.values, edur=df.edur.values,
             corrects=df.corrects.values, problem=pid.astype(np.int64), view=df.view.values.astype(np.int64))
    (SCR / "load-A.json").write_text(json.dumps({"pass1": p1, "alignment": ok, "rows": len(df)}, indent=1))
    return ok


def rows():
    z = np.load(CACHE_A / "rows-main.npz")
    e = np.load(SCR / "extra-A.npz")
    d = {k: z[k] for k in z.files if k != "Q"}
    d.update({k: e[k] for k in e.files})
    return d


# ---------------------------------------------------------------- helpers
def next_same_combo(d):
    """Index of the next row of the same learner on the same KC combination (-1 if none), and its gap in days."""
    n = len(d["ts"])
    key = d["user_id"] * (int(d["combo"].max()) + 1) + d["combo"]
    order = np.lexsort((np.arange(n), d["ts"], key))
    nxt = np.full(n, -1, np.int64)
    same = key[order][1:] == key[order][:-1]
    nxt[order[:-1][same]] = order[1:][same]
    gap = np.full(n, np.nan)
    m = nxt >= 0
    gap[m] = (d["ts"][nxt[m]] - d["ts"][m]) / DAY
    return nxt, gap


def derange(rng, n):
    if n < 2:
        return np.arange(n)
    while True:
        p = rng.permutation(n)
        if not np.any(p == np.arange(n)):
            return p


def derange_within(rng, groups):
    """A permutation of positions that moves every element to another position of the same group (groups of 1
    stay)."""
    out = np.arange(len(groups))
    order = np.argsort(groups, kind="stable")
    g = groups[order]
    cut = np.flatnonzero(np.diff(g)) + 1
    for blk in np.split(order, cut):
        if len(blk) > 1:
            out[blk] = blk[derange(rng, len(blk))]
    return out


def boot_ci(vals_by_unit_fn, n_units, rng, B=1000):
    est = []
    for _ in range(B):
        est.append(vals_by_unit_fn(rng.integers(0, n_units, n_units)))
    return [float(np.nanpercentile(est, 2.5)), float(np.nanpercentile(est, 97.5))]


# ---------------------------------------------------------------- H1: help after an engaged error, by attainment
def h1_parts(d, nxt, gap):
    uid = d["user_id"]
    nl = int(uid.max()) + 1
    c, i, h = d["cfa"], d["inc"], d["hints"]
    hint_first = (c == 0) & (i == 0) & (h >= 1)
    # attainment from the first 25% of each learner's rows (U accuracy), D on the rest
    rank = pd.Series(np.arange(len(uid))).groupby(uid).cumcount().values
    nper = np.bincount(uid)
    early = rank < np.ceil(0.25 * nper[uid])
    U = ~hint_first
    att = np.bincount(uid[early & U], weights=c[early & U], minlength=nl) / np.maximum(
        np.bincount(uid[early & U], minlength=nl), 1)
    err = (c == 0) & (h == 0) & ~early & (nxt >= 0) & (gap < 1.0)
    y = np.zeros(len(uid), bool)
    y[err] = h[nxt[err]] > 0
    return uid, err, y, att, nl


def h1_stat(uid, err, y, att, nl, units=None):
    ne = np.bincount(uid[err], minlength=nl)
    ny = np.bincount(uid[err], weights=y[err], minlength=nl)
    share = np.where(ne > 0, ny / np.maximum(ne, 1), np.nan)
    has = ne > 0
    med = np.median(att[has])
    top = has & (att > med)
    bot = has & (att <= med)
    if units is None:
        return float(np.nanmean(share[top]) - np.nanmean(share[bot])), float(np.nanmean(share[top])), float(
            np.nanmean(share[bot])), int(top.sum()), int(bot.sum())
    s, t, b = share[units], top[units], bot[units]
    return float(np.nanmean(s[t]) - np.nanmean(s[b]))


def run_h1(d, nxt, gap, rng):
    uid, err, y, att, nl = h1_parts(d, nxt, gap)
    D, mt, mb, nt, nb = h1_stat(uid, err, y, att, nl)
    ne = np.bincount(uid[err], minlength=nl)
    ny = np.bincount(uid[err], weights=y[err], minlength=nl)
    share = np.where(ne > 0, ny / np.maximum(ne, 1), np.nan)
    has = ne > 0
    med = np.median(att[has])
    top = has & (att > med)
    bot = has & (att <= med)

    def Dfrom(sh, units):
        s, t, b = sh[units], top[units], bot[units]
        return float(np.nanmean(s[t]) - np.nanmean(s[b]))
    lu = np.flatnonzero(has)
    ci = boot_ci(lambda ix: Dfrom(share, lu[ix]), len(lu), rng)
    res = {"D_top_minus_bottom": D, "top": mt, "bottom": mb, "learners_top": nt, "learners_bottom": nb,
           "D_ci95_learner_bootstrap": ci, "errors_paired": int(err.sum()),
           "errors_paired_top": int(err[top[uid]].sum()), "errors_paired_bottom": int(err[bot[uid]].sum()),
           "errors_followed_by_hint": int(y[err].sum())}
    # deranged control: attainment deranged across learners (the unit the split is assigned to)
    ctrl = []
    for s in range(NSEED):
        r = np.random.default_rng(1000 + s)
        att2 = att.copy()
        att2[lu] = att[lu][derange(r, len(lu))]
        ctrl.append(h1_stat(uid, err, y, att2, nl)[0])
    res["control_deranged_attainment"] = {"mean": float(np.mean(ctrl)), "sd": float(np.std(ctrl)),
                                          "values": [round(x, 4) for x in ctrl]}
    # floor: per-learner rates kept (deranged across learners, so their dispersion is real but carry no attainment),
    # then an effect delta planted on the top half: next-hint draws per paired error. delta in {0, +.04, -.04, +.16}
    base = share.copy()
    floor = {}
    for delta in (0.0, 0.04, -0.04, 0.16):
        got, cover = [], []
        for s in range(NSEED):
            r = np.random.default_rng(2000 + s + int(1000 * delta) * 7)
            b2 = base.copy()
            b2[lu] = base[lu][derange(r, len(lu))]
            p = np.clip(b2 + np.where(top, delta / 2, -delta / 2), 0.001, 0.999)
            y2 = np.zeros(len(uid), bool)
            y2[err] = r.random(int(err.sum())) < p[uid[err]]
            ne2 = ne
            ny2 = np.bincount(uid[err], weights=y2[err], minlength=nl)
            sh2 = np.where(ne2 > 0, ny2 / np.maximum(ne2, 1), np.nan)
            est = Dfrom(sh2, lu)
            c2 = boot_ci(lambda ix: Dfrom(sh2, lu[ix]), len(lu), r, B=300)
            got.append(est)
            cover.append(c2)
        cover = np.array(cover)
        floor[f"{delta:+.2f}"] = {"mean": float(np.mean(got)), "sd": float(np.std(got)),
                                  "ci_excludes_0": int(((cover[:, 0] > 0) | (cover[:, 1] < 0)).sum()),
                                  "ci_covers_planted": int(((cover[:, 0] <= delta) & (cover[:, 1] >= delta)).sum()),
                                  "sign_right": int(np.sum(np.sign(got) == np.sign(delta))) if delta else None,
                                  "seeds": NSEED}
    res["floor"] = floor
    return res


# ---------------------------------------------------------------- the matching predictor (stand-in for E3's P)
def predictor(d, cfa, rng_seed=0, folds=5):
    """Cross-fitted (by learner) PFA-style logistic for P(correct first attempt): combination intercepts, combination x
    log(1 + prior successes) and log(1 + prior failures) on that combination, problem intercepts, and the learner's
    running accuracy on earlier rows (logit, smoothed). Fitted on U rows of `cfa` (which may be synthetic)."""
    from scipy import sparse
    from sklearn.linear_model import LogisticRegression
    uid, combo, prob = d["user_id"], d["combo"], d["problem"]
    n = len(uid)
    hf = d["hint_first"]
    key = uid * (int(combo.max()) + 1) + combo
    s = pd.DataFrame({"k": key, "c": cfa.astype(float), "f": 1.0 - cfa})
    succ = s.groupby("k")["c"].cumsum().values - s.c.values
    fail = s.groupby("k")["f"].cumsum().values - s.f.values
    su = pd.DataFrame({"u": uid, "c": cfa.astype(float)})
    rs = su.groupby("u")["c"].cumsum().values - su.c.values
    rn = su.groupby("u").cumcount().values
    run = np.log((rs + 1.5) / (rn - rs + 1.0))
    K = int(combo.max()) + 1
    P = int(prob.max()) + 1
    rows_ = np.arange(n)
    Xc = sparse.csr_matrix((np.ones(n), (rows_, combo)), shape=(n, K))
    Xs = sparse.csr_matrix((np.log1p(succ), (rows_, combo)), shape=(n, K))
    Xf = sparse.csr_matrix((np.log1p(fail), (rows_, combo)), shape=(n, K))
    Xp = sparse.csr_matrix((np.ones(n), (rows_, prob)), shape=(n, P))
    X = sparse.hstack([Xc, Xs, Xf, Xp, sparse.csr_matrix(run[:, None])]).tocsr()
    users = np.unique(uid)
    r = np.random.default_rng(rng_seed)
    fold_of = r.integers(0, folds, len(users))[np.searchsorted(users, uid)]
    p = np.zeros(n)
    for f in range(folds):
        tr = (fold_of != f) & ~hf
        te = fold_of == f
        m = LogisticRegression(C=1.0, max_iter=300, solver="lbfgs")
        m.fit(X[tr], cfa[tr])
        p[te] = m.predict_proba(X[te])[:, 1]
    return p


def mh_or(y, x, strata):
    """Mantel-Haenszel common OR of y on binary x over strata, with the Robins-Breslow-Greenland 95% CI."""
    df = pd.DataFrame({"s": strata, "a": (x & y), "b": (x & ~y), "c": (~x & y), "dd": (~x & ~y)}).groupby("s").sum()
    nn = df.sum(axis=1).values.astype(float)
    a, b, c, dd = (df[k].values.astype(float) for k in ("a", "b", "c", "dd"))
    keep = nn > 1
    a, b, c, dd, nn = a[keep], b[keep], c[keep], dd[keep], nn[keep]
    R, S = a * dd / nn, b * c / nn
    if S.sum() == 0 or R.sum() == 0:
        return float("nan"), [float("nan")] * 2
    orr = R.sum() / S.sum()
    Pp, Q = (a + dd) / nn, (b + c) / nn
    v = (np.sum(Pp * R) / (2 * R.sum() ** 2) + np.sum(Pp * S + Q * R) / (2 * R.sum() * S.sum())
         + np.sum(Q * S) / (2 * S.sum() ** 2))
    se = np.sqrt(v)
    return float(orr), [float(orr * np.exp(-1.96 * se)), float(orr * np.exp(1.96 * se))]


def s4_pairs(d, nxt, gap, cfa, hints, inc):
    prev_err = (cfa == 0) & (hints == 0)
    prev_ok = cfa == 1
    m = (prev_err | prev_ok) & (nxt >= 0) & (gap < 1.0)
    return m, prev_err


def s4_stat(d, nxt, m, prev_err, hints_next_any, p_next):
    dec = np.minimum((p_next * 10).astype(int), 9)
    strata = d["user_id"][m] * 10 + dec[m]
    return mh_or(hints_next_any[m], prev_err[m], strata)


def run_s4(d, nxt, gap, out):
    cfa, h, inc = d["cfa"].astype(np.int64), d["hints"], d["inc"]
    m, prev_err = s4_pairs(d, nxt, gap, cfa, h, inc)
    log("S4 predictor (real)")
    p = predictor(d, cfa)
    out["predictor_auc_U"] = auc(cfa[~d["hint_first"]], p[~d["hint_first"]])
    nx = np.where(nxt >= 0, nxt, 0)
    yany = h[nx] > 0
    yfirst = d["hint_first"][nx]
    pn = p[nx]
    res = {"pairs": int(m.sum()), "pairs_after_error": int((m & prev_err).sum()),
           "pairs_after_correct": int((m & ~prev_err).sum()),
           "learners_with_both": int(len(np.intersect1d(np.unique(d["user_id"][m & prev_err]),
                                                        np.unique(d["user_id"][m & ~prev_err])))),
           "hint_rate_after_error": float(yany[m & prev_err].mean()),
           "hint_rate_after_correct": float(yany[m & ~prev_err].mean())}
    res["OR_any_hint"], res["OR_any_hint_ci"] = s4_stat(d, nxt, m, prev_err, yany, pn)
    res["OR_hint_first"], res["OR_hint_first_ci"] = s4_stat(d, nxt, m, prev_err, yfirst, pn)
    # deranged control: the previous outcome deranged within learner x combination (P of the next row kept)
    ctrl = []
    key = (d["user_id"] * (int(d["combo"].max()) + 1) + d["combo"])[m]
    for s in range(NSEED):
        r = np.random.default_rng(3000 + s)
        pe = prev_err.copy()
        sub = pe[m]
        pe[np.flatnonzero(m)] = sub[derange_within(r, key)]
        ctrl.append(s4_stat(d, nxt, m, pe, yany, pn)[0])
    res["control_prev_deranged_within_learner_x_combo"] = {"mean": float(np.mean(ctrl)), "sd": float(np.std(ctrl))}
    # the same, family-matched on position: within learner x combination x opportunity band (0-2, 3-9, 10-29, 30+)
    ctrl = []
    band = np.digitize(d["opp"], [3, 10, 30])[m]
    key2 = key * 4 + band
    for s in range(NSEED):
        r = np.random.default_rng(3100 + s)
        pe = prev_err.copy()
        sub = pe[m]
        pe[np.flatnonzero(m)] = sub[derange_within(r, key2)]
        ctrl.append(s4_stat(d, nxt, m, pe, yany, pn)[0])
    res["control_prev_deranged_within_learner_x_combo_x_opp_band"] = {"mean": float(np.mean(ctrl)),
                                                                       "sd": float(np.std(ctrl))}
    # stratified also by opportunity band (the statistic with position held), real and its control
    res["OR_any_hint_strata_plus_opp_band"], res["OR_any_hint_strata_plus_opp_band_ci"] = mh_or(
        yany[m], prev_err[m], (d["user_id"][m] * 10 + np.minimum((pn[m] * 10).astype(int), 9)) * 4 + band)
    out["real"] = res
    return p


def auc(y, p):
    from sklearn.metrics import roc_auc_score
    return float(roc_auc_score(y, p))


def s4_world(d, nxt, gap, theta, base_logit, sig_u, log_or, hint_k, seed, b_sens):
    """A world on half A's rows: P(correct) = sigmoid(base + theta_learner + u_learner x combination), u ~ N(0,
    sig_u) (the knowledge the match cannot see); a hint is asked before the attempt with logit a_l - hint_k * logit(p)
    + log_or * [previous opportunity on the combination an engaged error]; a hint-first row is CFA 0. Then the
    matching predictor is refitted on the synthetic CFA and S4 read as on the real rows."""
    r = np.random.default_rng(seed)
    uid, combo = d["user_id"], d["combo"]
    n = len(uid)
    K = int(combo.max()) + 1
    key = uid * K + combo
    ukeys, kinv = np.unique(key, return_inverse=True)
    u = r.normal(0, sig_u, len(ukeys))[kinv]
    lg = base_logit + theta[uid] + u
    # learning: +b_sens per earlier opportunity on the combination, log scale
    lg = lg + b_sens * np.log1p(d["opp"])
    pt = 1 / (1 + np.exp(-lg))
    a_l = r.normal(-2.2, 0.8, int(uid.max()) + 1)[uid]
    # sequential: the previous outcome on the combination drives the hint on this row
    prev = np.full(n, -1, np.int64)
    m0 = nxt >= 0
    prev[nxt[m0]] = np.flatnonzero(m0)
    cfa = np.zeros(n, np.int64)
    hint = np.zeros(n, bool)
    # rows processed by opportunity index on the combination (the previous opportunity is always done first)
    opp_c = pd.Series(np.arange(n)).groupby(key).cumcount().values
    prev_err = np.zeros(n, bool)
    oo = np.argsort(opp_c, kind="stable")
    cuts = np.flatnonzero(np.diff(opp_c[oo])) + 1
    for ix in np.split(oo, cuts):
        pe = np.zeros(len(ix), bool)
        has = prev[ix] >= 0
        pe[has] = prev_err[prev[ix][has]] & (gap[prev[ix][has]] < 1.0)
        lh = a_l[ix] - hint_k * np.log(pt[ix] / (1 - pt[ix])) + log_or * pe
        hint[ix] = r.random(len(ix)) < 1 / (1 + np.exp(-lh))
        cor = r.random(len(ix)) < pt[ix]
        cfa[ix] = (cor & ~hint[ix]).astype(np.int64)
        prev_err[ix] = (~cor) & (~hint[ix])
    return cfa, hint


def run_s4_floor(d, nxt, gap, out, cores):
    from concurrent.futures import ProcessPoolExecutor
    uid = d["user_id"]
    nl = int(uid.max()) + 1
    r = np.random.default_rng(7)
    theta = r.normal(0, 1.0, nl)
    worlds = {"form, sig_u 0 (match sees all)": (0.0, 0.0), "form, sig_u .8": (0.8, 0.0),
              "form, sig_u 1.2": (1.2, 0.0), "rival OR 1.5, sig_u 0": (0.0, np.log(1.5)),
              "rival OR 1.5, sig_u .8": (0.8, np.log(1.5))}
    jobs = []
    nseed = int(os.environ.get("ANSWER_S4_SEEDS", "8"))
    for name, (su, lo) in worlds.items():
        for s in range(nseed):
            jobs.append((name, su, lo, 5000 + s))
    res = {k: [] for k in worlds}
    with ProcessPoolExecutor(max_workers=cores) as ex:
        for name, val in zip([j[0] for j in jobs], ex.map(_s4_job, [(j, theta) for j in jobs])):
            res[name].append(val)
            log("S4 floor", name, val)
    summ = {}
    for name, vals in res.items():
        o = np.array([v[0] for v in vals])
        lo = np.array([v[1][0] for v in vals])
        hi = np.array([v[1][1] for v in vals])
        summ[name] = {"OR_mean": float(np.mean(o)), "OR_sd": float(np.std(o)), "seeds": len(vals),
                      "ci_excludes_1": int(((lo > 1) | (hi < 1)).sum()), "ci_excludes_1.2_above": int((lo > 1.2).sum()),
                      "ci_covers_planted": int(((lo <= np.exp(worlds[name][1])) & (hi >= np.exp(worlds[name][1]))).sum()),
                      "predictor_auc_mean": float(np.mean([v[2] for v in vals]))}
    out["floor"] = summ
    out["floor_note"] = ("world: theta ~ N(0,1) per learner, a learning slope .3 per log opportunity, base logit 1.2; "
                         "u ~ N(0, sig_u) per learner x combination is knowledge the match cannot recover; hints asked "
                         "before the attempt with logit N(-2.2, .8)_learner - 1.0 logit(p) + log OR [prev engaged error]")
    return summ


_G = {}


def _s4_job(arg):
    (name, su, lo, seed), theta = arg
    d, nxt, gap = _G["d"], _G["nxt"], _G["gap"]
    cfa, hint = s4_world(d, nxt, gap, theta, 1.2, su, lo, 1.0, seed, 0.3)
    dd = dict(d)
    hf = (cfa == 0) & hint
    dd["hint_first"] = hf
    p = predictor(dd, cfa, rng_seed=seed)
    nx = np.where(nxt >= 0, nxt, 0)
    prev_err = (cfa == 0) & ~hint
    m = ((cfa == 1) | prev_err) & (nxt >= 0) & (gap < 1.0)
    o, ci = s4_stat(dd, nxt, m, prev_err, hint[nx], p[nx])
    return (o, ci, auc(cfa[~hf], p[~hf]))


# ---------------------------------------------------------------- G: gaming by rule proxies
def run_gaming(d, nxt, gap, rng):
    h, inc, cfa, dur, edur = d["hints"], d["inc"], d["cfa"], d["dur"], d["edur"]
    item = d["item_id"]
    hmax = np.zeros(int(item.max()) + 1, np.int64)
    np.maximum.at(hmax, item, h)
    bottom = (h >= hmax[item]) & (hmax[item] >= 2)
    fast_bottom = bottom & (dur <= 10.0 * np.maximum(h, 1))
    rapid_gc = (inc >= 3) & (edur <= 3.0 * np.maximum(inc, 1))
    flag = fast_bottom | rapid_gc
    uid = d["user_id"]
    nl = int(uid.max()) + 1
    share_l = np.bincount(uid, weights=flag, minlength=nl) / np.bincount(uid, minlength=nl)
    res = {"rows": int(len(h)), "share_any_hint": float((h > 0).mean()), "share_hint_first": float(d["hint_first"].mean()),
           "share_bottom_out_proxy": float(bottom.mean()), "share_fast_bottom_out": float(fast_bottom.mean()),
           "share_rapid_guess_and_check": float(rapid_gc.mean()), "G2_share_analogue": float(flag.mean()),
           "G2_heavy_analogue (share of learners > 10%)": float((share_l > 0.10).mean()),
           "learners_with_any_flag": int((share_l > 0).sum()), "flagged_rows": int(flag.sum()),
           "dur_missing_share": float(np.isnan(dur).mean())}
    # C1 S1: problem-level r(gaming share, accuracy on unflagged rows of other... ) problems with >= 50 rows
    prob = d["problem"]
    P = int(prob.max()) + 1
    nP = np.bincount(prob, minlength=P)
    okP = nP >= 50
    acc_un = np.bincount(prob[~flag], weights=cfa[~flag], minlength=P) / np.maximum(np.bincount(prob[~flag], minlength=P), 1)

    def r_of(fl):
        g = np.bincount(prob, weights=fl, minlength=P) / np.maximum(nP, 1)
        return float(np.corrcoef(g[okP], acc_un[okP])[0, 1])
    res["S1_problems"] = int(okP.sum())
    res["S1_r_problem_gaming_vs_unflagged_accuracy"] = r_of(flag)
    ctrl = []
    for s in range(NSEED):
        r = np.random.default_rng(4000 + s)
        ctrl.append(r_of(flag[derange_within(r, prob)]))   # within problem: keeps every problem's share exactly
    # the derangement that removes item placement: learners' flags carried across problems (deranged within learner)
    ctrl2 = []
    for s in range(NSEED):
        r = np.random.default_rng(4100 + s)
        ctrl2.append(r_of(flag[derange_within(r, uid)]))
    res["S1_control_deranged_within_learner (removes placement, keeps who games)"] = {
        "mean": float(np.mean(ctrl2)), "sd": float(np.std(ctrl2))}
    res["S1_control_deranged_within_problem (identity check)"] = {"mean": float(np.mean(ctrl)), "sd": float(np.std(ctrl))}
    # floor for S1: flags redrawn at the real learner shares, placed on problems with a planted dependence on
    # unflagged accuracy, sized so the problem-level r is about -.21 (Vanacore); null: no placement
    floor = {}
    zacc = (acc_un - acc_un[okP].mean()) / acc_un[okP].std()
    for name, beta in (("null", 0.0), ("planted", 0.6)):
        vals = []
        for s in range(NSEED):
            r = np.random.default_rng(4200 + s + (100 if beta else 0))
            base = np.log(np.maximum(share_l[uid], 1e-4) / (1 - np.minimum(share_l[uid], 0.999)))
            lg = base - beta * zacc[prob]
            fl = r.random(len(uid)) < 1 / (1 + np.exp(-lg))
            vals.append(r_of(fl))
        floor[name] = {"mean_r": float(np.mean(vals)), "sd": float(np.std(vals)),
                       "r_le_-.10": int(np.sum(np.array(vals) <= -0.10)), "seeds": NSEED}
    res["S1_floor"] = floor
    return res


# ---------------------------------------------------------------- E: effort (time per step)
def run_effort(d):
    ts, dur, cfa = d["ts"].astype(float), d["dur"], d["cfa"]
    uid = d["user_id"]
    n = len(ts)
    # ts difference to the next row of the same learner (the only timing the run cache holds)
    dts = np.full(n, np.nan)
    same = uid[1:] == uid[:-1]
    dts[:-1][same] = ts[1:][same] - ts[:-1][same]
    pr = d["problem"]
    same_pv = np.zeros(n, bool)
    same_pv[:-1] = same & (pr[1:] == pr[:-1]) & (d["view"][1:] == d["view"][:-1])
    from scipy.stats import spearmanr
    ok = same_pv & np.isfinite(dur) & np.isfinite(dts)
    rho = float(spearmanr(dts[ok], dur[ok]).correlation)
    res = {"ts_diff_vs_step_duration_spearman (same problem view, next row)": rho, "pairs": int(ok.sum()),
           "share_rows_with_ts_diff_in_view": float(same_pv.mean()),
           "step_duration_median_s": float(np.nanmedian(dur)), "step_duration_missing": float(np.isnan(dur).mean())}
    rapid = (dur <= 3.0) & (cfa == 0) & (d["hints"] == 0)
    nl = int(uid.max()) + 1
    med = pd.Series(dur).groupby(uid).median().reindex(range(nl)).values
    slow = dur > 4 * med[uid]
    day = (ts // DAY).astype(np.int64)
    key = uid * (int(day.max()) + 1) + day
    g = pd.DataFrame({"k": key, "u": uid, "r": rapid, "s": slow}).groupby("k").agg(u=("u", "first"), r=("r", "mean"),
                                                                                 s=("s", "mean"), n=("r", "size"))
    g = g[g.n >= 20]
    # within learner: demeaned shares across that learner's days
    gr = g.r - g.groupby("u").r.transform("mean")
    gs = g.s - g.groupby("u").s.transform("mean")
    res.update({"share_rapid_wrong": float(rapid.mean()), "share_slow_tail": float(slow.mean()),
                "learner_days_ge20_rows": int(len(g)), "learners": int(g.u.nunique()),
                "within_learner_r(rapid share, slow share) across days": float(np.corrcoef(gr, gs)[0, 1])})
    # floor: plant a within-learner shared day factor that raises both (attention rival) vs one that trades them
    floor = {}
    users = g.u.values
    for name, c in (("null (independent)", 0.0), ("planted shared (r about .3)", 1.0)):
        vals = []
        for s in range(NSEED):
            r = np.random.default_rng(6000 + s + int(c * 50))
            f = r.normal(0, 1, len(g))
            a = r.normal(0, 1, len(g)) + c * 0.65 * f
            b = r.normal(0, 1, len(g)) + c * 0.65 * f
            pa = g.r.values.mean() * np.exp(0.5 * a)
            pb = g.s.values.mean() * np.exp(0.5 * b)
            ra = r.binomial(g.n.values, np.clip(pa, 0, 1)) / g.n.values
            rb = r.binomial(g.n.values, np.clip(pb, 0, 1)) / g.n.values
            sa = pd.Series(ra).groupby(users).transform("mean").values
            sb = pd.Series(rb).groupby(users).transform("mean").values
            vals.append(float(np.corrcoef(ra - sa, rb - sb)[0, 1]))
        floor[name] = {"mean_r": float(np.mean(vals)), "sd": float(np.std(vals)), "seeds": NSEED}
    res["floor"] = floor
    return res


# ---------------------------------------------------------------- P: persistence (abandoning a problem view)
def run_persistence(d):
    uid, pr, view, item, cfa, inc, h = d["user_id"], d["problem"], d["view"], d["item_id"], d["cfa"], d["inc"], d["hints"]
    corrects = d["corrects"]
    pv = pd.DataFrame({"u": uid, "p": pr, "v": view, "i": item, "c": cfa, "inc": inc, "h": h, "cor": corrects,
                       "t": d["ts"]})
    g = pv.groupby(["u", "p", "v"], sort=False).agg(steps=("i", "nunique"), errs=("inc", "sum"),
                                                    wrong_first=("c", lambda x: int((x == 0).sum())),
                                                    t0=("t", "min"), uncompleted=("cor", lambda x: int((x == 0).sum())))
    g = g.reset_index()
    mode = g[g.v == 1].groupby("p").steps.agg(lambda x: x.value_counts().idxmax())
    g["mode"] = g.p.map(mode)
    g["short"] = g.steps < g["mode"]
    lastv = g.groupby(["u", "p"]).v.transform("max")
    g["returned"] = g.v < lastv          # the learner came back to this problem in a later view
    g["abandon"] = g.short & g.returned
    res = {"problem_views": int(len(g)), "share_short_of_mode": float(g.short.mean()),
           "share_short_and_returned_later": float(g.abandon.mean()),
           "share_views_with_an_uncompleted_step (Corrects 0)": float((g.uncompleted > 0).mean()),
           "share_view_gt1": float((g.v > 1).mean()), "learners_with_an_abandon": int(g[g.abandon].u.nunique())}
    # P(abandon) by wrong first attempts in the view, a slope (log odds per wrong first attempt, capped at 5)
    x = np.minimum(g.wrong_first.values, 5)
    y = g.abandon.values
    from sklearn.linear_model import LogisticRegression
    m = LogisticRegression(C=1e6, max_iter=500).fit(np.c_[x, g.steps.values], y)
    res["slope_logodds_per_wrong_first_attempt (steps held)"] = float(m.coef_[0][0])
    res["abandon_rate_by_wrong_first (0..5+)"] = [float(y[x == k].mean()) if (x == k).any() else None for k in range(6)]
    res["views_by_wrong_first (0..5+)"] = [int((x == k).sum()) for k in range(6)]
    # floor: abandon redrawn at the real base with a planted slope .2, or none, steps kept
    base = np.log(y.mean() / (1 - y.mean()))
    floor = {}
    for name, b in (("null", 0.0), ("planted .2", 0.2)):
        vals = []
        for s in range(NSEED):
            r = np.random.default_rng(7000 + s + int(b * 100))
            lg = base + b * (x - x.mean())
            yy = r.random(len(x)) < 1 / (1 + np.exp(-lg))
            mm = LogisticRegression(C=1e6, max_iter=500).fit(np.c_[x, g.steps.values], yy)
            vals.append(float(mm.coef_[0][0]))
        floor[name] = {"mean": float(np.mean(vals)), "sd": float(np.std(vals)), "seeds": NSEED}
    res["floor"] = floor
    # the problem's own structure: how often the modal step count is itself rare (solution paths vary)
    res["share_first_views_at_mode"] = float((g[g.v == 1].steps == g[g.v == 1]["mode"]).mean())
    return res


def stage_all(cores):
    d = rows()
    d["hint_first"] = (d["cfa"] == 0) & (d["inc"] == 0) & (d["hints"] >= 1)
    nxt, gap = next_same_combo(d)
    rng = np.random.default_rng(0)
    out = {"corpus": "kddcup2010-algebra0607 half A (SPENT); half B not read",
           "rows": int(len(d["ts"])), "learners": int(d["user_id"].max()) + 1,
           "halfB_scale (structure file: 957,236 rows / 675 learners after filters, before the outcome filter)": None,
           "prior": "out/ledger/prior-flight2-answerability-1107.json",
           "run_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    log("H1")
    out["H1"] = run_h1(d, nxt, gap, rng)
    log("H1", json.dumps({k: out["H1"][k] for k in ("D_top_minus_bottom", "top", "bottom")}))
    log("gaming")
    out["gaming"] = run_gaming(d, nxt, gap, rng)
    log("effort")
    out["effort"] = run_effort(d)
    log("persistence")
    out["persistence"] = run_persistence(d)
    OUT_JSON.write_text(json.dumps(out, indent=1) + "\n")
    log("S4")
    out["S4"] = {}
    run_s4(d, nxt, gap, out["S4"])
    OUT_JSON.write_text(json.dumps(out, indent=1) + "\n")
    log("S4 real", json.dumps(out["S4"]["real"]))
    if os.environ.get("ANSWER_SKIP_S4_FLOOR"):
        return out
    _G.update(d=d, nxt=nxt, gap=gap)
    run_s4_floor(d, nxt, gap, out["S4"], cores)
    OUT_JSON.write_text(json.dumps(out, indent=1) + "\n")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=("load", "all"), required=True)
    ap.add_argument("--cores", type=int, default=3)
    a = ap.parse_args()
    if a.stage == "load":
        stage_load()
    else:
        stage_all(min(a.cores, 3))
    return 0


if __name__ == "__main__":
    sys.exit(main())
