"""Relearning offsets after a long return (flight 2 registration s4.6, item `flight2-relearning`; report only).

ORIGIN: this file was committed byte for byte from the working copy script `retblock/check.py` in an earlier commit (registration
A1.12: "committed as flight2_relearning.py, unchanged except for its paths, and code-checked with the rest"). That
script produced the post hoc half-A table the registration cites (the 2nd answer after a 7-28 d return -.010
[-.015, -.005], against a level of +.010 on answers 11 and later). This commit turns it into functions so that
score_flight2.py can call it; the arithmetic, the order of operations and the order of the bootstrap draws are the
script's, line for line (`legacy_table` reproduces its printout exactly; `--legacy` runs it). One addition, marked NEW
below: `offsets()`, the registered s4.6 quantity (offset_j = mean residual at position j minus the level on answers
11 and later after any return, with a paired learner bootstrap).

DATA: per-row arrays only, passed in by the caller. `--legacy <run root>` reads a re-flight-shaped run root
(`<root>/cache/rows-main.npz`, `<root>/sealed/e3-cur-f<k>.npz|json`): run it only on SPENT half A of KDD Cup 2010
Algebra I 2006-07 (`kddcup2010-algebra0607`, DataShop ds4524 terms, research use, no redistribution; spent by),
whose run root is the re-flight's scratch folder. Nothing is written.

DEFINITIONS (the script's): rows are ordered by (learner, KC combination, time); a "return" is any row whose gap on the
combination is 1 hour or more (gap >= 1/24 d); it starts a new position count at 1 and records its gap as the
position's return gap RG; each later row on the same combination before the next return is position 2, 3, ... Rows
before any return on the combination have RG = nan. U is flight 1's U (not a hint-first step).

    python3 flight2_relearning.py --legacy <run root>   # the original printout (spent half A only)
    python3 flight2_relearning.py --selftest <run root> # legacy table == the committed script's printout; offsets run
"""
from __future__ import annotations

import json
import sys

import numpy as np

KNOTS = ["1h", "6h", "1d", "3d", "7d", "14d", "28d", "56d", "365d", "3000d"]
RETURN_DAYS = 1 / 24
LEGACY_BINS = ((1 / 24, 1), (1, 7), (7, 28), (28, 56), (56, 3000))
LEGACY_POS = ((1,), (2,), (3,), (4, 5), (6, 10))
# s4.6 (registered): returns of 7 d or more, and separately 28 d or more; positions 1, 2, 3, 4-5; level 11 and later
OFFSET_RETURNS = {">=7d": 7.0, ">=28d": 28.0}
OFFSET_POS = {"1": (1,), "2": (2,), "3": (3,), "4-5": (4, 5)}
LEVEL_FROM = 11
BOOT, SEED = 200, 3


def positions(uid, combo, ts, gap):
    """The script's loop (unchanged): return gap RG and position K of every row, in the caller's row order."""
    n = len(uid)
    o = np.lexsort((ts, combo, uid))
    u, c, gp = uid[o], combo[o], gap[o]
    newgrp = np.r_[True, (u[1:] != u[:-1]) | (c[1:] != c[:-1])]
    ret_gap = np.full(n, np.nan); k = np.zeros(n, int)
    cur_gap, cur_k = np.nan, 0
    for i in range(n):
        if newgrp[i]:
            cur_gap, cur_k = np.nan, 0
        elif gp[i] >= RETURN_DAYS:
            cur_gap, cur_k = gp[i], 1
        elif not np.isnan(cur_gap):
            cur_k += 1
        ret_gap[i], k[i] = cur_gap, cur_k
    RG = np.empty(n); RG[o] = ret_gap; K = np.empty(n, int); K[o] = k
    return RG, K


def u_set(cfa, inc, hints, pred):
    """The script's U: flight 1's U (not a hint-first step), on rows with a prediction."""
    return ~((cfa == 0) & (inc == 0) & (hints >= 1)) & ~np.isnan(pred)


def _boot_fn(uid, res, rng):
    users = np.unique(uid)

    def boot(m):
        # learner bootstrap of mean residual (the script's, unchanged; one shared rng, so call order matters)
        r = res[m]; uu = uid[m]
        sums = np.bincount(np.searchsorted(users, uu), weights=r, minlength=len(users))
        cnts = np.bincount(np.searchsorted(users, uu), minlength=len(users))
        bs = []
        for _ in range(BOOT):
            w = rng.integers(0, len(users), len(users))
            bs.append(sums[w].sum() / max(cnts[w].sum(), 1))
        return r.mean(), np.percentile(bs, [2.5, 97.5])
    return boot


def legacy_table(uid, combo, ts, cfa, inc, hints, gap, E3, thetas=None):
    """The script's printout as lines, and its rows as records. `thetas`: the five folds' gap_fit theta (or None)."""
    lines, recs = [], {}
    if thetas is not None:
        lines.append("theta[0]=step, then increments ending at knots 6h..3000d")
        for f, t in enumerate(thetas):
            g = np.cumsum(t[1:])
            lines.append(" ".join([str(f), "step %.3f" % t[0], " ".join(f"{k}:{v:.2f}" for k, v in zip(KNOTS[1:], g))]))
    RG, K = positions(uid, combo, ts, gap)
    U = u_set(cfa, inc, hints, E3)
    res = cfa - E3
    base = U & np.isnan(RG)
    lines.append("baseline (rows before any return on the combo) n=%d mean resid %+.4f" % (base.sum(), res[base].mean()))
    boot = _boot_fn(uid, res, np.random.default_rng(SEED))
    for lo, hi in LEGACY_BINS:
        for kk in LEGACY_POS:
            m = U & (RG >= lo) & (RG < hi) & np.isin(K, kk)
            if m.sum() < 200: continue
            mu, ci = boot(m)
            lines.append(f"gap [{lo:.2f},{hi}) d, answer {kk}: n={m.sum():6d} resid {mu:+.4f} [{ci[0]:+.4f}, {ci[1]:+.4f}]"
                         f"  pred {E3[m].mean():.3f} obs {cfa[m].mean():.3f}")
            recs[(round(lo, 4), hi, kk)] = {"n": int(m.sum()), "resid": float(mu), "ci": [float(ci[0]), float(ci[1])]}
    m = U & ~np.isnan(RG) & (K >= 11); mu, ci = boot(m)
    lines.append(f"after a return, answer 11+: n={m.sum()} resid {mu:+.4f} [{ci[0]:+.4f}, {ci[1]:+.4f}]")
    recs["level_11+"] = {"n": int(m.sum()), "resid": float(mu), "ci": [float(ci[0]), float(ci[1])]}
    return lines, recs


# ---------------------------------------------------------------- NEW: the registered s4.6 quantity
def offsets(uid, combo, ts, gap, y, P, U):
    """s4.6: offset_j = mean residual (y - P, on U) at position j after a return of >= 7 d (and >= 28 d) minus the mean
    residual on answers 11 and later after any return (the within-sitting level). CI: a paired learner bootstrap
    (200 resamples, seed 3): each resample draws learners with replacement and recomputes both means on the same
    draw. Positions count from the return to the next return (a gap of 1 hour or more), as `positions`. Report only."""
    RG, K = positions(uid, combo, ts, gap)
    res = y - P
    ok = U & np.isfinite(P)
    users, inv = np.unique(uid, return_inverse=True)
    nl = len(users)

    def sums(m):
        return (np.bincount(inv[m], weights=res[m], minlength=nl), np.bincount(inv[m], minlength=nl).astype(float))
    lvl_m = ok & ~np.isnan(RG) & (K >= LEVEL_FROM)
    ls, lc = sums(lvl_m)
    rng = np.random.default_rng(SEED)
    draws = [np.bincount(rng.integers(0, nl, nl), minlength=nl).astype(float) for _ in range(BOOT)]
    level = {"n": int(lvl_m.sum()), "mean": float(ls.sum() / max(lc.sum(), 1))}
    out = {"level_answers_11_and_later": level, "returns": {}}
    for rname, lo in OFFSET_RETURNS.items():
        rr = {}
        for pname, kk in OFFSET_POS.items():
            m = ok & (RG >= lo) & np.isin(K, kk)
            s, c = sums(m)
            if c.sum() == 0:
                rr[pname] = {"n": 0, "offset": None, "ci": None}
                continue
            pt = s.sum() / c.sum() - level["mean"]
            bs = [(w * s).sum() / max((w * c).sum(), 1) - (w * ls).sum() / max((w * lc).sum(), 1) for w in draws]
            rr[pname] = {"n": int(m.sum()), "learners": int((c > 0).sum()), "mean_resid": float(s.sum() / c.sum()),
                         "offset": float(pt), "ci": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]}
        out["returns"][rname] = rr
    o2 = out["returns"][">=7d"]["2"]
    if o2["offset"] is None:
        reading = "NOT COMPUTED"
    elif o2["ci"][1] < 0 and -0.03 <= o2["offset"] <= -0.005:
        reading = "AS PREDICTED (offset_2 >= 7 d below 0, point in [-.03, -.005])"
    elif abs(o2["offset"]) <= 0.005 and o2["ci"][0] <= 0 <= o2["ci"][1]:
        reading = "DISCONFIRMING (offset_2 >= 7 d inside +-.005, CI covers 0)"
    else:
        reading = "NEITHER"
    out["reading_s4_6"] = reading + "; report only: no floor was rehearsed, so this is no finding about relearning"
    return out


# ---------------------------------------------------------------- the legacy entry (spent half A only)
def _load_run_root(B):
    z = np.load(f"{B}/cache/rows-main.npz")
    n = len(z["user_id"])
    E3 = np.full(n, np.nan)
    thetas = []
    for f in range(5):
        s = np.load(f"{B}/sealed/e3-cur-f{f}.npz"); E3[s["rows"]] = s["E3"]
        j = json.load(open(f"{B}/sealed/e3-cur-f{f}.json")); thetas.append(j["gap_fit"]["theta"])
    return z, E3, thetas


def legacy(B):
    z, E3, thetas = _load_run_root(B)
    lines, _ = legacy_table(z["user_id"], z["combo"], z["ts"], z["cfa"], z["inc"], z["hints"], z["gap_days"], E3, thetas)
    print("\n".join(lines))


def selftest(B, original_printout):
    """The legacy table equals the committed script's printout (captured from an earlier commit on the same run root) line for
    line; and offsets() runs and its level and position-2 means equal the legacy table's to 1e-12 where they overlap
    (the level is the same rows; position 2 at [7, 28) is checked through a restricted call)."""
    z, E3, thetas = _load_run_root(B)
    a = (z["user_id"], z["combo"], z["ts"], z["cfa"], z["inc"], z["hints"], z["gap_days"], E3)
    lines, recs = legacy_table(*a, thetas)
    want = [l for l in open(original_printout).read().splitlines() if l.strip()]
    same = lines == want
    U = u_set(z["cfa"], z["inc"], z["hints"], E3)
    off = offsets(z["user_id"], z["combo"], z["ts"], z["gap_days"], z["cfa"].astype(float), E3, U)
    lvl_ok = abs(off["level_answers_11_and_later"]["mean"] - recs["level_11+"]["resid"]) < 1e-12
    # position 2 on returns in [7, 28): offsets() with the 28+ rows' gap moved below a day reproduces the legacy row
    g2 = z["gap_days"].copy()
    RG, _ = positions(z["user_id"], z["combo"], z["ts"], z["gap_days"])
    m28 = np.nan_to_num(g2, nan=-1) >= 28
    g2[m28] = 0.5                                  # those returns become sub-day returns: not >= 7 d
    off2 = offsets(z["user_id"], z["combo"], z["ts"], g2, z["cfa"].astype(float), E3, U)
    leg = recs[(7.0, 28, (2,))]
    p2_ok = abs(off2["returns"][">=7d"]["2"]["mean_resid"] - leg["resid"]) < 1e-12
    ok = bool(same and lvl_ok and p2_ok)
    rep = {"legacy_printout_identical": same, "first_diff": next(((i, x, w) for i, (x, w) in enumerate(zip(lines, want))
                                                                 if x != w), None) if not same else None,
           "n_lines": [len(lines), len(want)], "level_equal_1e-12": lvl_ok, "pos2_7_28_equal_1e-12": p2_ok,
           "halfA_2nd_answer_7_28d": leg, "halfA_level": recs["level_11+"],
           "offsets_s4_6_halfA_post_hoc": off, "selftest": "PASS" if ok else "FAIL"}
    print(json.dumps(rep, indent=1, default=str))
    return rep


if __name__ == "__main__":
    if sys.argv[1:2] == ["--legacy"]:
        legacy(sys.argv[2])
    elif sys.argv[1:2] == ["--selftest"]:
        sys.exit(0 if selftest(sys.argv[2], sys.argv[3])["selftest"] == "PASS" else 1)
    else:
        print(__doc__)
        sys.exit(2)
