"""How much being right helps a learner keep their answer when two learners disagree and talk (M3_keep_right; D0088).

    python3 pair_keep.py [--seed N] [--day 100]        # build a world, run it to that school day, print the four statistics

The source (Tullis & Goldstone 2020, https://doi.org/10.1186/s41235-020-00218-5, Table 5) had students answer alone with
a confidence, discuss with a neighbour, and answer again. Over the cases where partners first disagreed it fitted a mixed
logistic regression of keeping one's own answer on own confidence, partner's confidence and being right, with random
intercepts for question, student and class. The coefficient of being right is 1.50 (SE 0.22).

keep_stats(w) does the same in the simulator: PK_ITEMS short items on skills taught so far, everyone answers alone, meets
a random classmate, and the two discuss (world.discuss_pairs). mixed_logit fits the source's model to the disagreeing
cases. It runs on its own branch and its own stream, so no other statistic moves.

Statistics (report-only, and not yet part of the pattern run):
  M3_keep_right        coefficient of being right, log odds, in the source's model
  M3_keep_right_se     its standard error in the simulated sample, with the variances held at their estimates
  M3_keep_right_plain  the same coefficient in a logistic regression without the random intercepts, for comparison
  M3_keep_n            the cases (two for each disagreeing pair)
All but the count are NaN where the coefficient has no finite value: being right always, or never, keeps an answer, or no
learner who was right (or wrong) disagreed with a partner.

mixed_logit maximises the Laplace approximation to the marginal likelihood, the default of the usual software for this model.
"""
from __future__ import annotations

import argparse
import json

import numpy as np
from scipy.optimize import minimize

import world as W

PK_ITEMS = 16  # items discussed; judgement: enough disagreeing cases for a standard error under the source's
PK_STREAM = 5601


def _expit(x):
    return 1 / (1 + np.exp(-np.clip(x, -35, 35)))


def plain_logit(X, y):
    """Logistic regression by Newton's method, X with an intercept column. Raises if it does not settle."""
    b = np.zeros(X.shape[1])
    for _ in range(50):
        p = _expit(X @ b)
        step = np.linalg.solve(X.T @ (X * (p * (1 - p))[:, None]), X.T @ (y - p))
        b = b + step
        if np.abs(step).max() < 1e-9:
            return b
    raise RuntimeError("plain_logit did not settle")


def mixed_logit(X, y, groups):
    """(coefficients, standard errors, SDs of the random intercepts), by maximum Laplace-approximate likelihood.

    X: cases x predictors, with an intercept column. groups: one integer array a grouping factor (crossed or nested), the
    factor with the most levels first: its block of the penalised Hessian is diagonal and is eliminated, so each step
    solves a system the size of the other factors only. Raises if the search does not settle."""
    groups = [np.unique(g, return_inverse=True)[1] for g in groups]
    n = [int(g.max()) + 1 for g in groups]
    off = np.concatenate([[0], np.cumsum(n[1:])]).astype(int)
    q = int(off[-1])
    y = np.asarray(y, float)
    first, rest = groups[0], [g + o for g, o in zip(groups[1:], off)]
    warm = {"u": np.zeros(n[0]), "v": np.zeros(q)}

    def blocks(wt, s0, s1):
        """The penalised Hessian of the scaled intercepts: diagonal D (first factor), C (cross), B (the rest)."""
        D = 1 + s0 ** 2 * np.bincount(first, wt, n[0])
        C, B = np.zeros((n[0], q)), np.eye(q)
        for r in rest:
            np.add.at(C, (first, r), s0 * s1[r] * wt)
            for t in rest:
                np.add.at(B, (r, t), s1[r] * s1[t] * wt)
        return D, C, B

    def mode(eta0, s0, s1):
        """The random intercepts' mode given the fixed part: the penalised log likelihood, the log determinant of the
        Hessian and the fitted chances there."""
        u, v = warm["u"].copy(), warm["v"].copy()

        def eta_of(u, v):
            return eta0 + s0 * u[first] + sum((s1[r] * v[r] for r in rest), np.zeros(len(y)))

        def obj(eta, u, v):
            return float((y * eta - np.logaddexp(0, eta)).sum() - .5 * (u @ u + v @ v))
        eta = eta_of(u, v)
        now = obj(eta, u, v)
        for _ in range(100):
            p = _expit(eta)
            D, C, B = blocks(p * (1 - p), s0, s1)
            S = B - C.T @ (C / D[:, None])
            gu = s0 * np.bincount(first, y - p, n[0]) - u
            gv = sum((s1 * np.bincount(r, y - p, q) for r in rest), np.zeros(q)) - v
            dv = np.linalg.solve(S, gv - C.T @ (gu / D))
            du = (gu - C @ dv) / D
            if max(np.abs(du).max(), np.abs(dv).max(initial=0.)) < 1e-7:
                warm.update(u=u, v=v)
                return now, float(np.log(D).sum() + np.linalg.slogdet(S)[1]), p
            size = 1.
            while True:  # halved while it lowers the penalised likelihood, so the step cannot jump about
                u2, v2 = u + size * du, v + size * dv
                eta = eta_of(u2, v2)
                new = obj(eta, u2, v2)
                if new >= now - 1e-9 or size < 1e-6:
                    break
                size /= 2
            u, v, now = u2, v2, new
        raise RuntimeError("mixed_logit: the random intercepts did not settle")

    def split(theta):
        s = np.exp(theta)
        return s[0], np.repeat(s[1:], n[1:])

    k = X.shape[1]

    def loss(par):
        m, ld, _ = mode(X @ par[:k], *split(par[k:]))
        return .5 * ld - m

    def slope(par, h=1e-4):
        """Central differences. h suits a loss of thousands, known to about 1e-9: the search's own 1e-8 leaves the slope
        wrong by up to about .1, and the search then stops short of the maximum."""
        return np.array([(loss(par + e) - loss(par - e)) / (2 * h) for e in h * np.eye(len(par))])

    lo, hi = np.log(1e-3), np.log(10)
    start = np.concatenate([plain_logit(X, y), np.full(len(n), np.log(.3))])
    fit = minimize(loss, start, jac=slope, method="L-BFGS-B", options={"ftol": 1e-13, "gtol": 1e-3, "maxiter": 500, "maxfun": 10000},
                   bounds=[(-15, 15)] * k + [(lo, hi)] * len(n))
    if not fit.success or np.abs(fit.x[:k]).max() >= 15 or fit.x[k:].max() >= hi:
        raise RuntimeError(f"mixed_logit did not settle: {fit.message}")
    s0, s1 = split(fit.x[k:])
    p = mode(X @ fit.x[:k], s0, s1)[2]
    wt = p * (1 - p)
    D, C, B = blocks(wt, s0, s1)
    A0 = np.column_stack([s0 * np.bincount(first, wt * x, n[0]) for x in X.T])
    A1 = np.column_stack([sum((s1 * np.bincount(r, wt * x, q) for r in rest), np.zeros(q)) for x in X.T])
    low = A1 - C.T @ (A0 / D[:, None])
    info = X.T @ (X * wt[:, None]) - A0.T @ (A0 / D[:, None]) - low.T @ np.linalg.solve(B - C.T @ (C / D[:, None]), low)
    return fit.x[:k], np.sqrt(np.diag(np.linalg.inv(info))), np.exp(fit.x[k:])


def keep_rows(y, c, a, b, na, nb):
    """The disagreeing cases of one item, two a pair: learner, right, own and partner's confidence, kept own answer.
    y and c are every learner's first answer and confidence; na and nb the pair's answers after discussion."""
    dis = y[a] != y[b]
    return [np.concatenate([p[dis], q[dis]]) for p, q in
            ((a, b), (y[a], y[b]), (c[a], c[b]), (c[b], c[a]), (na == y[a], nb == y[b]))]


def keep_fit(who, right, own, other, kept, item, cls):
    """The keys, from the disagreeing cases (arrays, one entry a case)."""
    right, kept = np.asarray(right, bool), np.asarray(kept, bool)
    nan = float("nan")
    out = {"M3_keep_right": nan, "M3_keep_right_se": nan, "M3_keep_right_plain": nan, "M3_keep_n": int(len(right))}
    if min(int(np.sum((right == i) & (kept == j))) for i in (False, True) for j in (False, True)) == 0:
        return out
    X = np.column_stack([np.ones(len(right)), right, own - np.mean(own), other - np.mean(other)]).astype(float)
    b, se, _ = mixed_logit(X, kept, [who, item, cls])
    out.update(M3_keep_right=float(b[1]), M3_keep_right_se=float(se[1]), M3_keep_right_plain=float(plain_logit(X, kept)[1]))
    return out


def keep_stats(w):
    """The keys on a built world, on a branch of it: the world is left as it was."""
    b = W.branch(w)
    W.new_sitting(b)
    rng = np.random.default_rng([int(w.seed), PK_STREAM])
    rows, every = [], np.arange(W.N_LEARNERS)
    for j in range(PK_ITEMS):
        d = int(rng.choice(W.TAUGHT))
        k = W.comp(d, int(rng.integers(0, b.day // W.DAYS_PER_COMP + 1)))
        item = int(k * W.ITEMS_PER_COMP + rng.integers(W.ITEMS_PER_COMP))
        y, c = W.answer_short(b, every, d, item)
        halves = [(m[:len(m) // 2], m[len(m) // 2:len(m) // 2 * 2]) for m in
                  (rng.permutation(np.flatnonzero(b.cls == cl)) for cl in np.unique(b.cls))]
        p, q = (np.concatenate(h) for h in zip(*halves))
        r = keep_rows(y, c, p, q, *W.discuss_pairs(b, p, q, item, y, c))
        rows.append(r + [np.full(len(r[0]), j), b.cls[r[0]]])
    return keep_fit(*(np.concatenate(x) for x in zip(*rows)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--day", type=int, default=100, help="school days run before the reading")
    a = ap.parse_args()
    w = W.build(a.seed)
    for _ in range(a.day):
        W.school_day(w)
    print(json.dumps({"seed": a.seed, "day": a.day, **keep_stats(w)}))


if __name__ == "__main__":
    main()
