"""Reads the odds of a study day by days away back from study days, with or without people who stop for good unseen.

Used by checks/test_study_days.py. In a real course nobody writes down who has stopped for good, so this model never sees it.

The model, for each person from the day after their first study day to the end of the course:
  a study day    logit = the person's level + a term for the 30-day month (the same for all) + log odds of the band of days
                 since the last study day (1; 2 to 7, the reference; 8 to 14; 15 to 28; 29 or more).
  the level      one for the whole course, normal across people.
  stopping       each day, before that day's study, a chance of having stopped for good: logit = a term for the month + a
                 slope on the person's level, so people who study often may stop less or more. Left out: nobody ever stops.
The sum over the level is taken on an even grid; the day of stopping is summed over exactly. The slopes of the likelihood are
worked out, not approximated by differences, and `slope_error` compares them with differences.

A fit must say that it settled, and must agree from two starts, or it raises.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logsumexp

BANDS, REF, MONTH = 5, 1, 30
GRID = np.linspace(-4.5, 4.5, 46)
WEIGHT = -0.5 * GRID ** 2 - logsumexp(-0.5 * GRID ** 2)


def band_of(away):
    return np.searchsorted((1, 2, 8, 15, 29), away, side="right") - 1


class Data:
    """study: people x days, True on a study day. What the likelihood needs, counted once."""

    def __init__(self, study):
        n, T = study.shape
        self.T, self.M = T, -(-T // MONTH)
        yes, no = np.zeros((n, self.M, BANDS)), np.zeros((n, self.M, BANDS))
        last = np.full(n, -1)
        end = np.where(study.any(1), T - 1 - study[:, ::-1].argmax(1), -1)
        for t in range(T):
            i = np.flatnonzero((last >= 0) & (t <= end))       # up to the last study day the person had surely not stopped
            b = band_of(t - last[i])
            yes[i, t // MONTH, b] += study[i, t]
            no[i, t // MONTH, b] += ~study[i, t]
            last = np.where(study[:, t], t, last)
        keep = end >= 0
        self.yes, self.no, self.end = yes[keep], no[keep], end[keep]
        self.n = int(keep.sum())
        # after a last study day e: day t is in month t // MONTH, band (t - e)
        away = np.arange(T)[None, :] - np.arange(T)[:, None]
        self.after = away >= 1
        self.tail_band = np.where(self.after, band_of(np.maximum(away, 1)), 0)
        self.month = np.arange(T) // MONTH


def unpack(x, M, silent):
    odds = np.insert(x[M + 1:M + BANDS], REF, 0.0)
    stop = x[M + BANDS:2 * M + BANDS] if silent else None
    return x[:M], np.exp(x[M]), odds, stop, (x[-1] if silent else 0.0)


def loss(x, d: Data, silent: bool):
    """Minus the log-likelihood, and its slopes. x: months (M), log SD, 4 log odds, then with stopping its months (M) and slope."""
    M, T, G = d.M, d.T, len(GRID)
    month, sd, odds, stop, slope = unpack(x, M, silent)
    eta = month[:, None, None] + odds[None, :, None] + sd * GRID                      # month x band x grid
    lp, lq = -np.logaddexp(0, -eta), -np.logaddexp(0, eta)
    yes, no = d.yes.reshape(d.n, -1), d.no.reshape(d.n, -1)
    ll = yes @ lp.reshape(-1, G) + no @ lq.reshape(-1, G) + WEIGHT
    tail_q = lq[d.month[None, :], d.tail_band]                                        # last day x day x grid
    if silent:
        a = stop[:, None] + slope * GRID                                              # month x grid
        lh, ls = -np.logaddexp(0, -a)[d.month], -np.logaddexp(0, a)[d.month]          # day x grid
        stay = np.where(d.after[:, :, None], tail_q + ls[None], 0.0)
        through = np.cumsum(stay, 1)                                                  # still there and no study up to and with day t
        before = through - stay
        ends = np.where(d.after[:, :, None], before + lh[None], -np.inf)              # stopped on day t
        top = np.maximum(ends.max(1), through[:, -1])
        pe, pt = np.exp(ends - top[:, None]), np.exp(through[:, -1] - top)
        total = pe.sum(1) + pt
        tail = top + np.log(total)
        pe /= total[:, None]
        still = np.where(d.after[:, :, None], 1 - np.cumsum(pe, 1), 0.0)              # chance of not having stopped by day t
        months_n = d.yes.sum(2) + d.no.sum(2)                                         # days at risk before the last study day
        ll = ll + months_n @ -np.logaddexp(0, a)
    else:
        tail = np.where(d.after[:, :, None], tail_q, 0.0).sum(1)
        still = np.broadcast_to(d.after[:, :, None], tail_q.shape).astype(float)
    ll = ll + tail[d.end]
    each = logsumexp(ll, 1)
    post = np.exp(ll - each[:, None])                                                 # person x grid

    p = np.exp(lp).reshape(-1, G)
    by_end = np.zeros((T, G))
    np.add.at(by_end, d.end, post)
    days = np.zeros((M, BANDS, G))                                                    # expected days without study after the last one
    np.add.at(days, (np.broadcast_to(d.month[None], (T, T)), d.tail_band), still * by_end[:, None])
    g_eta = (yes.T @ post) * (1 - p) - (no.T @ post + days.reshape(-1, G)) * p
    g_eta = g_eta.reshape(M, BANDS, G)
    g = [g_eta.sum((1, 2)), [(g_eta * sd * GRID).sum()], np.delete(g_eta.sum((0, 2)), REF)]
    if silent:
        h = expit(a)
        hit, risk = np.zeros((M, G)), months_n.T @ post
        np.add.at(hit, d.month, np.einsum("etg,eg->tg", pe, by_end))
        np.add.at(risk, d.month, np.einsum("etg,eg->tg", still, by_end))
        g_a = hit * (1 - h) - risk * h
        g += [g_a.sum(1), [(g_a * GRID).sum()]]
    return -each.sum() / d.n, -np.concatenate(g) / d.n


def slope_error(d: Data, silent: bool, x, step=1e-5) -> float:
    """The largest gap between the worked-out slopes and differences."""
    g = loss(x, d, silent)[1]
    num = [(loss(x + e, d, silent)[0] - loss(x - e, d, silent)[0]) / (2 * step) for e in np.eye(len(x)) * step]
    return float(np.abs(g - num).max())


def start(M, silent, second=False):
    x = np.r_[np.full(M, -1.5 if not second else -0.5), np.log(0.8 if not second else 0.4), np.zeros(4) if not second else np.full(4, -0.4)]
    return np.r_[x, np.full(M, -6.0 if not second else -4.5), 0.0] if silent else x


def fit(study, silent: bool) -> dict:
    """The odds by band, the spread of levels and the share that stopped, from two starts that must agree."""
    d = Data(np.asarray(study, bool))
    got = []
    for second in (False, True):
        x0 = start(d.M, silent, second)
        low = [(-12, 6)] * d.M + [(np.log(0.02), 2)] + [(-6, 3)] * 4 + ([(-14, 1)] * d.M + [(-4, 4)] if silent else [])
        r = minimize(loss, x0, (d, silent), jac=True, method="L-BFGS-B", bounds=low, options=dict(maxiter=600, ftol=1e-12, gtol=1e-6))
        if not r.success:
            raise RuntimeError(f"the fit did not settle: {r.message}")
        got.append(r)
    a, b = (np.exp(unpack(r.x, d.M, silent)[2]) for r in got)
    if np.abs(a - b).max() > 0.01:
        raise RuntimeError(f"two starts disagree: {a.round(3)} and {b.round(3)}")
    best = min(got, key=lambda r: r.fun)
    _, sd, odds, stop, _ = unpack(best.x, d.M, silent)
    return dict(odds=np.exp(odds), sd=float(sd), loglik=float(-best.fun * d.n), people=d.n)
