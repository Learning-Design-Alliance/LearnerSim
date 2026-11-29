"""Flight 2's secondary endpoint S-H1 and its tertiary (exploratory) readouts, registration Amendment 2 (A2.3-A2.5;
three tiers, answerability check: out/audit/flight2-answerability-2026-11-07.md).

  SECONDARY (pre-registered prediction, pass/fail reported, never blocking the flight's verdict):
    S-H1  help after an engaged error, by attainment half. D = mean over top-half learners minus mean over bottom-half
          learners of the per-learner share of engaged errors (CFA 0, Hints 0) whose next opportunity on the same KC
          combination, within 24 h, has Hints >= 1. Attainment = U accuracy over each learner's first 25% of rows in
          time order, split at the median (ties to the bottom half); shares read on the remaining 75%, for learners
          with at least one paired error. 95% CI: learner bootstrap, 2,000 draws, seed 0. Model's prediction D < 0
          (or the sign recorded in out/flight2-sh1-model-sign.json, A2.3). Gates: positivity (>= 200 learners and
          >= 10,000 paired errors in each half) and the deranged-attainment control (20 derangements across learners,
          seeds 1000-1019, |mean| < .01).
  TERTIARY (exploratory, labelled so, no binding prediction; reading words describe, never judge):
    T-S4  matched OR of any hint after an engaged error against after a correct first attempt (next opportunity,
          same combination, within 24 h), Mantel-Haenszel over learner x decile of E3's P on the next row, with the
          Robins-Breslow-Greenland CI; read against C1's sink line (lower bound > 1.2). Needs E3.
    T-G   gaming rule-proxy shares (fast bottom-out, rapid guess-and-check) and C1 S1's problem-level r with the
          within-learner derangement control. Descriptive (no reference coding on this tutor). Needs the side file.
    T-E   effort: rapid-wrong share, slow-tail share and their within-learner r across learner-days (>= 20 rows),
          learner-bootstrap CI (200, seed 3). Needs the side file.
    T-P   persistence: the abandoned-view share; the slope of abandoning on wrong first attempts (logistic, steps
          held, as the audit) and within problem (a linear-probability slope with problem and steps demeaned,
          learner-bootstrap CI 200, seed 3). Needs the side file.
    T-A   attention slips (item attention-slips, David 7 Nov): on a KC combination the learner has mastered (after
          three consecutive correct first attempts with no hint on it), an error row followed by a hint (H) against
          an error row with no hint, practice alone (P); outcome a wrong first attempt on the next opportunity of that
          combination (not hint-first). Raw rates and the Mantel-Haenszel OR over learner x decile of E3's P on the
          next row. NEW, report only; selection into a hint after an error is not random, so neither direction is a
          finding about attention. Needs E3 (saved arrays only).

COPIED, marked: h1_parts and h1_stat from flight2_answerability.py (unchanged), its next_same_combo, derange,
derange_within, mh_or and the bodies of run_gaming, run_effort and run_persistence (their real-data parts; the floors
stay in the audit). flight2_answerability.py is not imported (it imports the loader for its half-A stage).

DATA: none of its own. It is handed arrays: in flight, half B's run cache and side file (`kddcup2010-algebra0607`,
DataShop terms, held out, read-open only, through score_flight2.py); in the self-tests, spent half A (the re-flight's
cache and the audit's extra-A.npz in $FLIGHT2_SCRATCH). Nothing here opens a file of half B.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DAY = 86400.0
NSEED = 20
SH1_B, SH1_SEED = 2000, 0                       # A2.3 (text): learner bootstrap, 2,000 draws, seed 0
SH1_MIN_LEARNERS, SH1_MIN_ERRORS = 200, 10000   # A2.3 positivity, in each half
SH1_CONTROL_MAX = 0.01                          # A2.3: |mean| of the deranged-attainment control
SH1_SIGN_FILE = HERE / "out" / "flight2-sh1-model-sign.json"
SINK_LINE = 1.2                                 # A2.4 T-S4: C1's sink line (lower bound > 1.2)
TA_MIN_LEARNERS, TA_MIN_ROWS = 200, 10000       # A2.4 T-A positivity, in each arm (NEW, report only)
TA_STREAK = 3                                   # A2.4 T-A: mastered after 3 consecutive correct first attempts, no hint
BOOT_T, SEED_T = 200, 3                         # T-E and T-P CIs (flight 1's learner bootstrap size and seed)
TER_KEYS = ("T-S4", "T-G", "T-E", "T-P", "T-A")


def _f3(v):
    return f"{v:+.3f}"


# ---------------------------------------------------------------- helpers (copied from flight2_answerability.py)
def next_same_combo(d):
    """Copied from flight2_answerability.py:next_same_combo. Index of the next row of the same learner on the same KC
    combination (-1 if none), and its gap in days."""
    n = len(d["ts"])
    key = d["user_id"].astype(np.int64) * (int(d["combo"].max()) + 1) + d["combo"]
    order = np.lexsort((np.arange(n), d["ts"], key))
    nxt = np.full(n, -1, np.int64)
    same = key[order][1:] == key[order][:-1]
    nxt[order[:-1][same]] = order[1:][same]
    gap = np.full(n, np.nan)
    m = nxt >= 0
    gap[m] = (d["ts"][nxt[m]] - d["ts"][m]) / DAY
    return nxt, gap


def derange(rng, n):
    """Copied from flight2_answerability.py:derange."""
    if n < 2:
        return np.arange(n)
    while True:
        p = rng.permutation(n)
        if not np.any(p == np.arange(n)):
            return p


def derange_within(rng, groups):
    """Copied from flight2_answerability.py:derange_within."""
    out = np.arange(len(groups))
    order = np.argsort(groups, kind="stable")
    g = groups[order]
    cut = np.flatnonzero(np.diff(g)) + 1
    for blk in np.split(order, cut):
        if len(blk) > 1:
            out[blk] = blk[derange(rng, len(blk))]
    return out


def mh_or(y, x, strata):
    """Copied from flight2_answerability.py:mh_or. Mantel-Haenszel common OR of y on binary x over strata, with the
    Robins-Breslow-Greenland 95% CI."""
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


# ---------------------------------------------------------------- S-H1 (secondary)
def h1_parts(d, nxt, gap):
    """Copied from flight2_answerability.py:h1_parts (unchanged)."""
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
    """Copied from flight2_answerability.py:h1_stat (unchanged)."""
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


def sh1_prediction(path: Path = SH1_SIGN_FILE, committed=None, timing=None):
    """A2.3: the model's predicted sign of D. The base harness reads bottom .16 above top .122 (D < 0); before RUN-OPEN
    H1_1101b is recomputed at the bundle's simulator setting and committed in out/flight2-sh1-model-sign.json
    ({"sign": -1 | +1, "command": <the command that computed it>, "code_sha256": {<file>: <sha256>}}); that recorded
    sign is the prediction. With no committed record S-H1 is NOT READ (prediction): a secondary never blocks, and a
    prediction never arrives after the data.
    G2 M2: in the real reading `timing` (flight2.sh1_sign_timing) must also hold: the file was first added in
    a commit that is a strict ancestor of the commit that first added out/flight2-integrity/load.json (the first record
    written after RUN-OPEN), and it equals that first-added blob. The record must name its command and code hashes
    (the recomputing code is not among flight2.PINNED). Returns (sign or None, basis)."""
    if not path.exists():
        return None, f"{path.name} missing (A2.3: the recomputed model sign, committed before RUN-OPEN)"
    if committed is not None and not committed(path):
        return None, f"{path.name} is not committed unchanged"
    rec = json.loads(path.read_text())
    s = rec.get("sign")
    if s not in (-1, 1):
        return None, f"{path.name} sign is {s!r}, not -1 or +1"
    if not isinstance(rec.get("command"), str) or not rec["command"].strip() or not isinstance(
            rec.get("code_sha256"), dict) or not rec["code_sha256"]:
        return None, f"{path.name} does not record the command and code_sha256 that computed the sign"
    basis = f"{path.name} sign {s:+d}"
    if timing is not None:
        ok, why = timing(path)
        if not ok:
            return None, f"{path.name}: {why}"
        basis += f"; {why}"
    return int(s), basis


def sh1_reading(D, ci, sign, gate=None):
    """A2.3's reading words. `gate` is None, 'positivity', 'control' or 'prediction'. With sign -1: PASS if the CI lies
    wholly below 0, FAIL if wholly above, NOT SEPARATED if it spans 0 (mirrored for sign +1)."""
    if gate:
        return f"S-H1: NOT READ ({gate})"
    lo, hi = ci
    below, above = hi < 0, lo > 0
    word = ("PASS" if (below if sign < 0 else above) else "FAIL" if (above if sign < 0 else below) else "NOT SEPARATED")
    return f"S-H1: {word}, D {_f3(D)} [{_f3(lo)}, {_f3(hi)}]"


def sh1(d, sign, nxt=None, gap=None, B=SH1_B, seed=SH1_SEED, n_control=NSEED):
    """A2.3 on the arrays of a run cache (user_id, combo, ts, cfa, inc, hints). Returns the record and its string."""
    if nxt is None:
        nxt, gap = next_same_combo(d)
    uid, err, y, att, nl = h1_parts(d, nxt, gap)
    D, mt, mb, nt, nb = h1_stat(uid, err, y, att, nl)
    ne = np.bincount(uid[err], minlength=nl)
    ny = np.bincount(uid[err], weights=y[err], minlength=nl)
    share = np.where(ne > 0, ny / np.maximum(ne, 1), np.nan)
    has = ne > 0
    med = np.median(att[has])
    top, bot = has & (att > med), has & (att <= med)
    lu = np.flatnonzero(has)
    rng = np.random.default_rng(seed)
    est = []
    for _ in range(B):
        ix = lu[rng.integers(0, len(lu), len(lu))]
        s, t, b = share[ix], top[ix], bot[ix]
        est.append(float(np.nanmean(s[t]) - np.nanmean(s[b])))
    ci = [float(np.nanpercentile(est, 2.5)), float(np.nanpercentile(est, 97.5))]
    ctrl = []
    for s in range(n_control):
        r = np.random.default_rng(1000 + s)
        att2 = att.copy()
        att2[lu] = att[lu][derange(r, len(lu))]
        ctrl.append(h1_stat(uid, err, y, att2, nl)[0])
    e_top, e_bot = int(err[top[uid]].sum()), int(err[bot[uid]].sum())
    pos = nt >= SH1_MIN_LEARNERS and nb >= SH1_MIN_LEARNERS and e_top >= SH1_MIN_ERRORS and e_bot >= SH1_MIN_ERRORS
    cmean = float(np.mean(ctrl))
    gate = ("prediction" if sign is None else "positivity" if not pos else
            "control" if not abs(cmean) < SH1_CONTROL_MAX else None)
    rec = {"D_top_minus_bottom": D, "ci95": ci, "top": mt, "bottom": mb, "learners_top": nt, "learners_bottom": nb,
           "errors_paired_top": e_top, "errors_paired_bottom": e_bot, "errors_followed_by_hint": int(y[err].sum()),
           "positivity": bool(pos), "control_deranged_attainment": {"mean": cmean, "sd": float(np.std(ctrl)),
                                                                   "n": n_control},
           "predicted_sign": sign, "bootstrap": {"B": B, "seed": seed}, "tier": "secondary (never blocks)",
           "floor_of_record": "half A (audit): +/-.04 found 20/20, null +.0007"}
    rec["string"] = sh1_reading(D, ci, sign if sign is not None else -1, gate)
    return rec


# ---------------------------------------------------------------- tertiary readouts
def t_s4(d, nxt, gap, p_e3):
    """A2.4 T-S4: copied from flight2_answerability.py:s4_pairs and s4_stat, with E3's P (out of fold) for the
    audit's stand-in predictor."""
    if p_e3 is None:
        return {"string": "T-S4: NOT READ (E3)"}
    cfa, h = d["cfa"].astype(np.int64), d["hints"]
    prev_err = (cfa == 0) & (h == 0)
    prev_ok = cfa == 1
    m = (prev_err | prev_ok) & (nxt >= 0) & (gap < 1.0)
    nx = np.where(nxt >= 0, nxt, 0)
    pn = p_e3[nx]
    m &= np.isfinite(pn)
    yany = h[nx] > 0
    dec = np.minimum((np.clip(pn, 0, 1) * 10).astype(int), 9)
    strata = d["user_id"][m].astype(np.int64) * 10 + dec[m]
    orr, ci = mh_or(yany[m], prev_err[m], strata)
    if not (np.isfinite(orr) and np.all(np.isfinite(ci))):
        return {"pairs": int(m.sum()), "string": "T-S4: NOT READ (positivity)"}
    word = "SINK LINE CROSSED" if np.isfinite(ci[0]) and ci[0] > SINK_LINE else "SINK LINE NOT CROSSED"
    return {"pairs": int(m.sum()), "after_error": int((m & prev_err).sum()), "after_correct": int((m & prev_ok).sum()),
            "hint_rate_after_error": float(yany[m & prev_err].mean()) if (m & prev_err).any() else None,
            "hint_rate_after_correct": float(yany[m & prev_ok].mean()) if (m & prev_ok).any() else None,
            "OR": orr, "ci95": ci, "sink_line": SINK_LINE,
            "note": "exploratory: the form's own null under any log-feasible match reads 1.06-1.17 (audit), so this is "
                    "not a test of the form",
            "string": f"T-S4: {word}, OR {orr:.3f} [{ci[0]:.3f}, {ci[1]:.3f}]"}


def t_g(d, ex, n_control=NSEED):
    """A2.4 T-G: copied from flight2_answerability.py:run_gaming (its real-data part; the floor stays in the audit)."""
    if ex is None:
        return {"string": "T-G: NOT READ (fields)"}
    h, inc, cfa, dur, edur = d["hints"], d["inc"], d["cfa"], ex["dur"], ex["edur"]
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
    prob = ex["problem"]
    P = int(prob.max()) + 1
    nP = np.bincount(prob, minlength=P)
    okP = nP >= 50
    acc_un = np.bincount(prob[~flag], weights=cfa[~flag], minlength=P) / np.maximum(np.bincount(prob[~flag], minlength=P), 1)

    def r_of(fl):
        g = np.bincount(prob, weights=fl, minlength=P) / np.maximum(nP, 1)
        return float(np.corrcoef(g[okP], acc_un[okP])[0, 1])
    r_real = r_of(flag)
    ctrl = []
    for s in range(n_control):
        r = np.random.default_rng(4100 + s)
        ctrl.append(r_of(flag[derange_within(r, uid)]))
    rec = {"share_fast_bottom_out": float(fast_bottom.mean()), "share_rapid_guess_and_check": float(rapid_gc.mean()),
           "G2_share_analogue": float(flag.mean()), "flagged_rows": int(flag.sum()),
           "learners_with_any_flag": int((share_l > 0).sum()),
           "G2_heavy_analogue (share of learners > 10%)": float((share_l > 0.10).mean()),
           "S1_problems": int(okP.sum()), "S1_r": r_real,
           "S1_control_deranged_within_learner": {"mean": float(np.mean(ctrl)), "sd": float(np.std(ctrl))},
           "note": "descriptive: a rule-coded proxy with no reference coding on this tutor (CLAUDE.md, a construct a "
                   "model coded); it is not the observer-coded construct of G2_share"}
    rec["string"] = (f"T-G: DESCRIPTIVE, flagged {rec['G2_share_analogue']:.4f}, S1 r {r_real:+.3f} "
                     f"(control {rec['S1_control_deranged_within_learner']['mean']:+.3f})")
    return rec


def _dir_word(ci, up, down):
    return up if ci[0] > 0 else down if ci[1] < 0 else "NOT SEPARATED"


def t_e(d, ex, B=BOOT_T, seed=SEED_T):
    """A2.4 T-E: copied from flight2_answerability.py:run_effort (the shares and the within-learner r; the floor and
    the ts-difference check stay in the audit), with a learner-bootstrap CI for r (NEW)."""
    if ex is None:
        return {"string": "T-E: NOT READ (fields)"}
    ts, dur, cfa = d["ts"].astype(float), ex["dur"], d["cfa"]
    uid = d["user_id"]
    rapid = (dur <= 3.0) & (cfa == 0) & (d["hints"] == 0)
    nl = int(uid.max()) + 1
    med = pd.Series(dur).groupby(uid).median().reindex(range(nl)).values
    slow = dur > 4 * med[uid]
    day = (ts // DAY).astype(np.int64)
    key = uid.astype(np.int64) * (int(day.max()) + 1) + day
    g = pd.DataFrame({"k": key, "u": uid, "r": rapid, "s": slow}).groupby("k").agg(u=("u", "first"), r=("r", "mean"),
                                                                                 s=("s", "mean"), n=("r", "size"))
    g = g[g.n >= 20]
    gr = (g.r - g.groupby("u").r.transform("mean")).values
    gs = (g.s - g.groupby("u").s.transform("mean")).values
    r_real = float(np.corrcoef(gr, gs)[0, 1]) if len(g) > 2 else float("nan")
    if not np.isfinite(r_real):
        return {"learner_days_ge20_rows": int(len(g)), "string": "T-E: NOT READ (positivity)"}
    users = g.u.values
    lu = np.unique(users)
    rows_of = pd.Series(np.arange(len(users))).groupby(users).apply(lambda x: x.values).to_dict()
    rng = np.random.default_rng(seed)
    est = []
    for _ in range(B):
        ix = np.concatenate([rows_of[u] for u in lu[rng.integers(0, len(lu), len(lu))]])
        est.append(float(np.corrcoef(gr[ix], gs[ix])[0, 1]))
    ci = [float(np.percentile(est, 2.5)), float(np.percentile(est, 97.5))]
    word = _dir_word(ci, "RISE TOGETHER", "TRADE OFF")
    return {"share_rapid_wrong": float(rapid.mean()), "share_slow_tail": float(slow.mean()),
            "learner_days_ge20_rows": int(len(g)), "learners": int(len(lu)), "within_learner_r": r_real, "ci95": ci,
            "note": "exploratory: effort-state has no signed prediction (rung none, no signatures)",
            "string": f"T-E: {word}, r {_f3(r_real)} [{_f3(ci[0])}, {_f3(ci[1])}]"}


def t_p(d, ex, B=BOOT_T, seed=SEED_T):
    """A2.4 T-P: copied from flight2_answerability.py:run_persistence (the share and the logistic slope, steps held;
    the floor stays in the audit), and NEW: the within-problem slope (linear probability, problem and steps
    demeaned) with a learner-bootstrap CI, which the reading word is read from."""
    if ex is None:
        return {"string": "T-P: NOT READ (fields)"}
    uid, pr, view, item, cfa, inc, h = d["user_id"], ex["problem"], ex["view"], d["item_id"], d["cfa"], d["inc"], d["hints"]
    corrects = ex["corrects"]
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
    g["returned"] = g.v < lastv
    g["abandon"] = g.short & g.returned
    x = np.minimum(g.wrong_first.values, 5).astype(float)
    y = g.abandon.values.astype(float)
    from sklearn.linear_model import LogisticRegression
    m = LogisticRegression(C=1e6, max_iter=500).fit(np.c_[x, g.steps.values], y.astype(bool))
    # within problem: demean x, y and steps by problem; slope of y on x with steps partialled out
    grp = g.p.values

    def dm(v):
        return v - pd.Series(v).groupby(grp).transform("mean").values
    xd, yd, sd = dm(x), dm(y), dm(g.steps.values.astype(float))

    def slope(ix):
        X = np.c_[xd[ix], sd[ix]]
        beta = np.linalg.lstsq(X, yd[ix], rcond=None)[0]
        return float(beta[0])
    allix = np.arange(len(g))
    b_real = slope(allix)
    users = g.u.values
    lu = np.unique(users)
    rows_of = pd.Series(allix).groupby(users).apply(lambda s: s.values).to_dict()
    rng = np.random.default_rng(seed)
    est = [slope(np.concatenate([rows_of[u] for u in lu[rng.integers(0, len(lu), len(lu))]])) for _ in range(B)]
    ci = [float(np.percentile(est, 2.5)), float(np.percentile(est, 97.5))]
    word = _dir_word(ci, "RISES WITH ERRORS", "FALLS WITH ERRORS")
    return {"problem_views": int(len(g)), "share_abandoned": float(g.abandon.mean()),
            "learners_with_an_abandon": int(g[g.abandon].u.nunique()),
            "slope_logodds_per_wrong_first_attempt_steps_held": float(m.coef_[0][0]),
            "within_problem_lpm_slope": b_real, "ci95": ci,
            "note": "exploratory: attribution-persistence is at C0; its rivals have no signatures and all predict a "
                    "rise, so no direction separates them",
            "string": f"T-P: {word}, slope {_f3(b_real)} [{_f3(ci[0])}, {_f3(ci[1])}]"}


def mastered(d):
    """T-A's mastery latch: a row is on a mastered (learner, KC combination) when, earlier on that combination, the
    learner made TA_STREAK consecutive correct first attempts with no hint. Vectorised; returns a bool per row."""
    n = len(d["ts"])
    key = d["user_id"].astype(np.int64) * (int(d["combo"].max()) + 1) + d["combo"]
    order = np.lexsort((np.arange(n), d["ts"], key))
    ks = key[order]
    good = ((d["cfa"] == 1) & (d["hints"] == 0))[order]
    newg = np.r_[True, ks[1:] != ks[:-1]]
    brk = newg | ~good
    run = np.cumsum(brk) - 1
    start = np.flatnonzero(brk)
    pos = np.arange(n) - start[run]
    streak = np.where(good, pos + good[start[run]].astype(int), 0)
    reach = (streak >= TA_STREAK).astype(np.int64)
    grp = np.cumsum(newg) - 1
    before = pd.Series(reach).groupby(grp).cumsum().values - reach
    out = np.zeros(n, bool)
    out[order] = before > 0
    return out


def t_a(d, nxt, p_e3):
    """A2.4 T-A (NEW, report only): the attention-slips readout."""
    if p_e3 is None:
        return {"string": "T-A: NOT READ (E3)"}
    c, h, inc = d["cfa"].astype(np.int64), d["hints"], d["inc"]
    hf = (c == 0) & (inc == 0) & (h >= 1)
    mast = mastered(d)
    nx = np.where(nxt >= 0, nxt, 0)
    base = mast & (c == 0) & ~hf & (nxt >= 0) & ~hf[nx] & np.isfinite(p_e3[nx])
    H, Pm = base & (h >= 1), base & (h == 0)
    slip = c[nx] == 0
    uid = d["user_id"]
    nH, nP = int(H.sum()), int(Pm.sum())
    lH, lP = len(np.unique(uid[H])), len(np.unique(uid[Pm]))
    rec = {"mastery": f"{TA_STREAK} consecutive correct first attempts with no hint on the combination, latched",
           "rows_after_hint": nH, "rows_practice_alone": nP, "learners_after_hint": lH, "learners_practice_alone": lP,
           "slip_rate_after_hint": float(slip[H].mean()) if nH else None,
           "slip_rate_practice_alone": float(slip[Pm].mean()) if nP else None,
           "note": "exploratory, no prediction: a hint after an error on a mastered step is chosen by the learner, so "
                   "its rows select for not knowing; the match on E3's P removes only what E3 sees"}
    if min(lH, lP) < TA_MIN_LEARNERS or min(nH, nP) < TA_MIN_ROWS:
        rec["string"] = "T-A: NOT READ (positivity)"
        return rec
    sel = H | Pm
    dec = np.minimum((np.clip(p_e3[nx], 0, 1) * 10).astype(int), 9)
    orr, ci = mh_or(slip[sel], H[sel], uid[sel].astype(np.int64) * 10 + dec[sel])
    rec.update({"OR_matched": orr, "ci95": ci})
    if not (np.isfinite(orr) and np.all(np.isfinite(ci))):
        rec["string"] = "T-A: NOT READ (positivity)"
        return rec
    word = ("FEWER SLIPS AFTER A HINT" if ci[1] < 1 else "MORE SLIPS AFTER A HINT" if ci[0] > 1 else "NOT SEPARATED")
    rec["string"] = f"T-A: {word}, OR {orr:.3f} [{ci[0]:.3f}, {ci[1]:.3f}]"
    return rec


def tertiary(d, ex, p_e3, nxt=None, gap=None):
    """A2.4: every tertiary readout; each NOT READ string names what it lacked."""
    if nxt is None:
        nxt, gap = next_same_combo(d)
    return {"T-S4": t_s4(d, nxt, gap, p_e3), "T-G": t_g(d, ex), "T-E": t_e(d, ex), "T-P": t_p(d, ex),
            "T-A": t_a(d, nxt, p_e3), "label": "TERTIARY: exploratory, no binding prediction"}


# ---------------------------------------------------------------- the flight string's suffixes (A2.7)
def sh1_suffix(sh1_string: str) -> str:
    """` (SECONDARY S-H1: ...)`: the S-H1 string without its `S-H1: ` head."""
    assert sh1_string.startswith("S-H1: ")
    return f" (SECONDARY S-H1: {sh1_string[len('S-H1: '):]})"


def tertiary_suffix(ter: dict) -> str:
    """` (TERTIARY, EXPLORATORY: T-S4 READ|NOT READ, T-G ..., T-E ..., T-P ..., T-A ...)`, in that order."""
    parts = []
    for k in TER_KEYS:
        s = ter[k]["string"]
        parts.append(f"{k} {'NOT READ' if s.startswith(k + ': NOT READ') else 'READ'}")
    return " (TERTIARY, EXPLORATORY: " + ", ".join(parts) + ")"


_N3 = r"[+-]\d\.\d{3}"
_OR = r"\d+\.\d{3} \[\d+\.\d{3}, \d+\.\d{3}\]"
_ERR = r"error: [A-Za-z][A-Za-z0-9_]*"   # Amendment 9 (M1): an exception reads NOT READ (error: <type>)
GRAMMAR = {
    "S-H1": rf"^S-H1: ((PASS|FAIL|NOT SEPARATED), D {_N3} \[{_N3}, {_N3}\]|NOT READ \((positivity|control|prediction|{_ERR})\))$",
    "T-S4": rf"^T-S4: (SINK LINE (CROSSED|NOT CROSSED), OR {_OR}|NOT READ \((E3|positivity|{_ERR})\))$",
    "T-G": rf"^T-G: (DESCRIPTIVE, flagged \d\.\d{{4}}, S1 r {_N3} \(control {_N3}\)|NOT READ \((fields|{_ERR})\))$",
    "T-E": rf"^T-E: ((RISE TOGETHER|TRADE OFF|NOT SEPARATED), r {_N3} \[{_N3}, {_N3}\]|NOT READ \((fields|positivity|{_ERR})\))$",
    "T-P": rf"^T-P: ((RISES WITH ERRORS|FALLS WITH ERRORS|NOT SEPARATED), slope {_N3} \[{_N3}, {_N3}\]|NOT READ \((fields|{_ERR})\))$",
    "T-A": rf"^T-A: ((FEWER SLIPS AFTER A HINT|MORE SLIPS AFTER A HINT|NOT SEPARATED), OR {_OR}|NOT READ \((E3|positivity|{_ERR})\))$",
}
# the flight string's two suffixes (score_flight2.GRAMMAR embeds these; mandatory where a reading carries suffixes)
SFX_SH1 = (rf"( \(SECONDARY S-H1: ((PASS|FAIL|NOT SEPARATED), D {_N3} \[{_N3}, {_N3}\]"
           rf"|NOT READ \((positivity|control|prediction|{_ERR})\))\))")
SFX_TER = (r"( \(TERTIARY, EXPLORATORY: T-S4 (READ|NOT READ), T-G (READ|NOT READ), T-E (READ|NOT READ), "
           r"T-P (READ|NOT READ), T-A (READ|NOT READ)\))")
