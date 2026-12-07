"""
Accuracy after a long gap and day-to-day carry: three statistics read the same way on the simulator's log as on a
tutor's log (D0072). Each is a statistic of observed answers; none draws from the world's streams.

The real-data side is KDD Cup 2010, Bridge to Algebra 2008-09 (Stamper, Niculescu-Mizil, Ritter, Gordon & Koedinger,
2010; PSLC DataShop), one learner half (learners split by a hash of their id), read by a separate study whose
definitions these functions follow line for line. That half had already been read by another analysis, so its
estimates are development targets, never confirmatory evidence (decisions/D0072-gap-and-day-carry-rows.md).

Frame (the simulator's side of "one tutor's steps"): maths attempts on school days of the standard run's main world,
short items (comp >= 0), in log order. Component = the simulator's component (the source's KC combination). Calendar
day = world.calendar (weekends and the summer break counted). y = the attempt's correctness (the source's
first-attempt correctness on a step).

  MF_longgap_drop      successive attempts by one learner on one component at least GAP_LONG (60) calendar days apart:
                       mean(y_after - y_before), pooled over events.
  MF_longgap_vs_short  MF_longgap_drop minus the same mean over events 1-6 calendar days apart.
  ES_day_carry_r       c = y minus the mean y of the attempt's item over the OTHER learner half (halves(): the source
                       study's fixed split rule); where the item has no attempt there, the component's other-half
                       mean. A practice day's mean c (days with at least DAY_MIN_ROWS attempts), centred within the
                       learner over its practice days; the pooled correlation over pairs of successive practice days
                       at most ES_MAX_GAP calendar days apart; minus the mean of the same over ES_PERMS within-learner
                       permutations of the day order (the centring's own negative bias is what the baseline removes).
                       It reads the effort-state mechanism's day state together with every cross-day shift in a
                       learner's level, learning trends included: a statistic to fit, not a measure of effort.

Beside them, positivity and the pieces: MF_n_long, MF_n_short, MF_short_drop, ES_observed_r, ES_perm_baseline,
ES_n_pairs, ES_n_learners.
"""
from __future__ import annotations

import numpy as np

GAP_LONG = 60                 # calendar days
SHORT = (1, 6)                # calendar days, inclusive
DAY_MIN_ROWS, ES_MAX_GAP = 5, 7
ES_PERMS, ES_SEED = 100, 7001


def halves(n_learners: int) -> np.ndarray:
    """The source study's learner split for item centring: True for one half."""
    return np.random.default_rng(0).random(n_learners) < 0.5


def calendar_days(day, summer_at: int, summer_days: int) -> np.ndarray:
    """world.calendar, vectorised: school day -> calendar day (weekends and the summer break counted)."""
    day = np.asarray(day, np.int64)
    return day + 2 * (day // 5) + np.where(day >= summer_at, summer_days, 0)


def mf_gap_stats(who, comp, cal, y) -> dict:
    """MF_longgap_drop and MF_longgap_vs_short. who, comp, cal (calendar day) and y are per attempt, in log order."""
    who, comp, cal = (np.asarray(a, np.int64) for a in (who, comp, cal))
    y = np.asarray(y, float)
    o = np.lexsort((np.arange(len(who)), comp, who))           # (learner, component, log order)
    key = who[o] * (int(comp.max()) + 1 if len(comp) else 1) + comp[o]
    c, yo = cal[o], y[o]
    same = np.r_[False, key[1:] == key[:-1]]
    gap = np.r_[0, np.diff(c)]
    dlt = np.r_[0.0, np.diff(yo)]
    lg = same & (gap >= GAP_LONG)
    sh = same & (gap >= SHORT[0]) & (gap <= SHORT[1])
    drop = float(dlt[lg].mean()) if lg.any() else float("nan")
    short = float(dlt[sh].mean()) if sh.any() else float("nan")
    return {"MF_longgap_drop": drop, "MF_longgap_vs_short": drop - short, "MF_short_drop": short,
            "MF_n_long": int(lg.sum()), "MF_n_short": int(sh.sum())}


def es_day_carry(who, day, cal, item, comp, y, seed: int = ES_SEED) -> dict:
    """ES_day_carry_r. who, day (school day), cal (its calendar day), item, comp and y are per attempt."""
    u, d, cd, it, cp = (np.asarray(a, np.int64) for a in (who, day, cal, item, comp))
    yf = np.asarray(y, float)
    nl = int(u.max()) + 1
    h = halves(nl)[u].astype(np.int64)
    c = np.full(len(yf), np.nan)
    for key in (it, cp):                                        # item first; the component where the item has none
        nk = int(key.max()) + 1
        s_ = np.bincount(key * 2 + h, yf, 2 * nk)
        n_ = np.bincount(key * 2 + h, minlength=2 * nk)
        oth = key * 2 + (1 - h)
        fill = np.isnan(c) & (n_[oth] > 0)
        c[fill] = yf[fill] - s_[oth][fill] / n_[oth][fill]
    nd = int(d.max()) + 1
    uk, inv, cnt = np.unique(u * nd + d, return_inverse=True, return_counts=True)
    ok = cnt >= DAY_MIN_ROWS
    du, dd = uk[ok] // nd, uk[ok] % nd
    dcal = np.zeros(nd, np.int64)
    dcal[d] = cd                                                # calendar day of each school day
    nxt = np.r_[(du[1:] == du[:-1]) & (np.diff(dcal[dd]) <= ES_MAX_GAP), False]
    good = np.isfinite(c)
    ndays = len(ok)
    dm = np.bincount(inv[good], c[good], ndays) / np.maximum(np.bincount(inv[good], minlength=ndays), 1)
    m = dm[ok]
    lm = np.bincount(du, m, nl) / np.maximum(np.bincount(du, minlength=nl), 1)
    x = m - lm[du]
    i0 = np.flatnonzero(nxt)
    if not len(i0):
        return {"ES_day_carry_r": float("nan"), "ES_observed_r": float("nan"), "ES_perm_baseline": float("nan"),
                "ES_n_pairs": 0, "ES_n_learners": 0}

    def corr(xx):
        a, b = xx[i0], xx[i0 + 1]
        return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))

    obs = corr(x)
    rng = np.random.default_rng(seed)
    rng.random(len(x))      # the source study draws one vector here before its permutations; kept so the streams match
    base = []
    for _ in range(ES_PERMS):
        perm = np.argsort(du * 1.0 + rng.random(len(x)), kind="stable")   # day order shuffled within each learner
        base.append(corr(x[perm]))
    bl = float(np.mean(base))
    return {"ES_day_carry_r": obs - bl, "ES_observed_r": obs, "ES_perm_baseline": bl, "ES_n_pairs": int(len(i0)),
            "ES_n_learners": int(len(np.unique(du[i0])))}


def frame(lg, w, W) -> dict:
    """The attempt arrays of the main world's log: maths, school days, short items, log order."""
    m = (lg["domain"] == W.MATHS) & (lg["day"] < W.SCHOOL_DAYS) & (lg["comp"] >= 0)
    item = lg["item"][m].astype(np.int64)
    if W.SPARSE_ITEMS:
        item = np.asarray(w.var_base)[item]
    day = lg["day"][m].astype(np.int64)
    return {"who": lg["learner"][m].astype(np.int64), "day": day, "comp": lg["comp"][m].astype(np.int64),
            "item": item, "y": lg["correct"][m].astype(float),
            "cal": calendar_days(day, W.SUMMER_AT, W.SUMMER_DAYS)}


def gap_carry_stats(lg, w, W) -> dict:
    f = frame(lg, w, W)
    if not len(f["y"]):
        return {}
    out = mf_gap_stats(f["who"], f["comp"], f["cal"], f["y"])
    out.update(es_day_carry(f["who"], f["day"], f["cal"], f["item"], f["comp"], f["y"]))
    return out
