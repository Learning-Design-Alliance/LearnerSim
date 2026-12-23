"""M3_keep_right and its companions (model/pair_keep.py, D0088): the source's mixed logistic regression, fitted to simulated pairs.

    python3 checks/test_pair_keep.py

The cases are checked on hand-made pairs. The fit is checked three ways: planted effects come back; its likelihood is the
Laplace approximation written out densely by other code, and no nearby setting does better; and with many answers a group
it agrees with the likelihood integrated numerically. A built world (200 learners) checks that the reading leaves the world
as it was and that switching arguments off lowers it. No statistic of a built world is printed.
"""
import copy
import os
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import pair_keep as PK  # noqa: E402
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def expit(x):
    return 1 / (1 + np.exp(-x))


def planted(seed, sds=(.8, .6, .4), n=9000, n_who=1500, n_item=40, n_cls=60, right=1.5):
    g = np.random.default_rng(seed)
    who, item = g.integers(0, n_who, n), g.integers(0, n_item, n)
    cls = who % n_cls
    X = np.column_stack([np.ones(n), g.random(n) < .5, g.normal(size=n), g.normal(size=n)]).astype(float)
    eta = X @ [-.2, right, .2, -.2]
    for ids, sd, m in zip((who, item, cls), sds, (n_who, n_item, n_cls)):
        eta = eta + sd * g.normal(size=m)[ids]
    return X, g.random(n) < expit(eta), [who, item, cls]


def test_rows():
    #      pair 0 disagrees, 0 right and keeps; pair 1 disagrees, both move to the right answer; pair 2 agrees
    y = np.array([True, False, False, False, True, False])
    c = np.array([.9, .5, .3, .4, .2, .6])
    a, b = np.array([0, 1, 2]), np.array([3, 4, 5])
    na, nb = np.array([True, True, False]), np.array([True, True, False])
    who, right, own, other, kept = PK.keep_rows(y, c, a, b, na, nb)
    check("the pair that agreed is left out", list(who) == [0, 1, 3, 4])
    check("right is the learner's own first answer", list(right) == [True, False, False, True])
    check("own and partner's confidence", list(own) == [.9, .5, .4, .2] and list(other) == [.4, .2, .9, .5])
    check("kept is one's own answer unchanged", list(kept) == [True, False, False, True])


def test_no_finite_value():
    r = np.tile([True, False], 50)
    z = np.random.default_rng(0).random(100)
    k = PK.keep_fit(np.arange(100), r, z, z[::-1], r, np.zeros(100, int), np.zeros(100, int))
    check("being right always keeps: NaN, and the count is given", np.isnan(k["M3_keep_right"]) and k["M3_keep_n"] == 100)
    k = PK.keep_fit(*(np.zeros(0),) * 7)
    check("no disagreement: NaN and a count of 0", np.isnan(k["M3_keep_right"]) and k["M3_keep_n"] == 0)


def test_planted():
    B = np.array([(lambda b, se, sd: np.concatenate([b, sd, [se[1]]]))(*PK.mixed_logit(*planted(s))) for s in range(6)])
    m, se = B.mean(0), B[:, 7].mean()
    check("planted 1.50 comes back within 3 standard errors of a mean of 6", abs(m[1] - 1.5) < 3 * se / 6 ** .5, f"{m[1]:.3f}")
    check("planted confidence effects come back within .04", abs(m[2] - .2) < .04 and abs(m[3] + .2) < .04)
    check("planted SDs .8, .6, .4 come back within .15", np.all(np.abs(m[4:7] - [.8, .6, .4]) < .15), str(m[4:7].round(2)))
    check("the printed standard error matches the spread over draws within a factor of 2", .5 < B[:, 1].std(ddof=1) / se < 2)
    X, y, _ = planted(0)
    check("without the intercepts the coefficient is smaller", PK.plain_logit(X, y)[1] < B[0, 1] - .1)
    b0 = np.array([PK.mixed_logit(*planted(s, right=0.))[0][1] for s in range(6)]).mean()
    check("planted 0 reads as 0", abs(b0) < 3 * se / 6 ** .5, f"{b0:.3f}")


def dense_laplace(par, X, y, groups):
    """The Laplace log likelihood by one dense matrix and a plain Newton loop."""
    k = X.shape[1]
    Z = np.column_stack([np.exp(t) * (g[:, None] == np.unique(g)) for t, g in zip(par[k:], groups)])
    u = np.zeros(Z.shape[1])
    for _ in range(200):
        p = expit(X @ par[:k] + Z @ u)
        H = Z.T @ (Z * (p * (1 - p))[:, None]) + np.eye(len(u))
        step = np.linalg.solve(H, Z.T @ (y - p) - u)
        u = u + step
        if np.abs(step).max() < 1e-11:
            break
    eta = X @ par[:k] + Z @ u
    return float((y * eta - np.logaddexp(0, eta)).sum() - .5 * u @ u - .5 * np.linalg.slogdet(H)[1])


def test_likelihood():
    X, y, groups = planted(3, n=700, n_who=70, n_item=12, n_cls=7)
    b, _, sd = PK.mixed_logit(X, y, groups)
    best = np.concatenate([b, np.log(sd)])
    top = dense_laplace(best, X, y, groups)
    moved = [dense_laplace(best + s * .05 * np.eye(len(best))[j], X, y, groups) for j in range(len(best)) for s in (-1, 1)]
    check("no step of .05 in any setting raises the densely computed likelihood", max(moved) < top, f"by {max(moved) - top:.1e} at most")
    again = minimize(lambda p: -dense_laplace(p, X, y, groups), best, method="BFGS", options={"gtol": 1e-3})
    check("a search on the dense likelihood ends at the same coefficients", np.abs(again.x[:4] - b).max() < .005)


def test_quadrature():
    g = np.random.default_rng(5)
    who = np.repeat(np.arange(120), 40)
    X = np.column_stack([np.ones(4800), g.random(4800) < .5]).astype(float)
    y = g.random(4800) < expit(X @ [-.2, 1.5] + .8 * g.normal(size=120)[who])
    b, _, sd = PK.mixed_logit(X, y, [who])
    x, w = np.polynomial.hermite_e.hermegauss(40)

    def nll(p):
        eta = (X @ p[:2])[:, None] + np.exp(p[2]) * x
        ll = np.where(y[:, None], -np.logaddexp(0, -eta), -np.logaddexp(0, eta))
        by = np.zeros((120, 40))
        np.add.at(by, who, ll)
        m = by.max(1, keepdims=True)
        return -float((np.log((np.exp(by - m) * w).sum(1)) + m[:, 0]).sum())
    q = minimize(nll, [0., 1., -.5], method="BFGS", options={"gtol": 1e-3}).x
    check("40 answers a learner: within .01 of the integrated likelihood", max(abs(b[1] - q[1]), abs(sd[0] - np.exp(q[2]))) < .01)


def test_built_world():
    w = W.build(0)
    for _ in range(90):
        W.school_day(w)
    before, state = copy.deepcopy({k: v for k, v in vars(w).items() if isinstance(v, np.ndarray)}), copy.deepcopy(w.rng.bit_generator.state)
    one, two = PK.keep_stats(w), PK.keep_stats(w)
    check("every array of the world is as it was", len(before) > 10 and
          all(np.array_equal(getattr(w, k), v, equal_nan=v.dtype.kind == "f") for k, v in before.items()))
    check("the world's own stream has not moved", w.rng.bit_generator.state == state)
    check("read twice, the same values", one == two and np.isfinite(one["M3_keep_right"]))
    check("the count is two for each disagreeing pair", one["M3_keep_n"] > 0 and one["M3_keep_n"] % 2 == 0)
    arg, W.ARG = W.ARG, 0.
    try:
        off = PK.keep_stats(w)
    finally:
        W.ARG = arg
    check("with arguments switched off (ARG 0) being right helps less, by over 3 standard errors",
          one["M3_keep_right"] - off["M3_keep_right"] > 3 * np.hypot(one["M3_keep_right_se"], off["M3_keep_right_se"]))


if __name__ == "__main__":
    for t in (test_rows, test_no_finite_value, test_planted, test_likelihood, test_quadrature, test_built_world):
        t()
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
    sys.exit(bool(bad))
