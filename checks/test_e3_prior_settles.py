#!/usr/bin/env python3
"""E3's population prior (e3_core.fit_dense): the repaired fit, how="settled", settles and climbs one objective; the
earlier one, how="40 steps", is unchanged and stays calibrate's default.

    python3 checks/test_e3_prior_settles.py          # exit 1 if any test fails

  CLIMBS    (Hypothesis) every round of the settled fit raises prior_objective (to rounding), and it ends where one more
            step moves nothing by PRIOR_TOL and no nearby prior scores higher
  DRIFTS    a planted world with little evidence on each component: 40 steps into the earlier fit its variances are
            still falling, a third or more by 400, and its likelihood falls with them; the settled fit's do not depend on more steps
  RECOVERS  on a world with evidence enough, the settled fit returns the planted loadings and variances
  THIN      a component with too few learners takes the others' typical values and does not move them
  FLOOR     a world whose answers say almost nothing of a component's own variance: plain steps are still moving after
            5,000, and the settled fit ends, at least as high
  RAISES    too few steps allowed raise, and so does an unknown `how`
  SAME      calibrate() is calibrate(prior_fit="40 steps") bit for bit; "settled" changes the prior and says how many steps
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "model"), str(ROOT / "checks")]
import e3_core as GS  # noqa: E402
import estimator as E  # noqa: E402
from test_e3_pool_k16p import cal_world  # noqa: E402

TESTS = ["test_climbs", "test_drifts", "test_recovers", "test_thin", "test_floor", "test_raises", "test_same"]
SET = dict(max_examples=12, deadline=None, derandomize=True, database=None)


def cells(seed, nl, K, per, info, sd=.3, load=.7):
    """nl learners with `per` components each; a cell's value is mu + W z + noise of its own variance and of 1 / J."""
    rng = np.random.default_rng(seed)
    k = np.concatenate([rng.choice(K, per, replace=False) for _ in range(nl)])
    l = np.repeat(np.arange(nl), per)
    mu, W, D = rng.normal(0, .5, K), np.abs(rng.normal(load, .15, K)), sd ** 2 * np.exp(rng.normal(0, .4, K))
    J = info * np.exp(rng.normal(0, .5, len(l)))
    y = mu[k] + W[k] * rng.normal(size=nl)[l] + rng.normal(size=len(l)) * np.sqrt(D[k] + 1 / J)
    return {"l": l, "k": k, "y": y, "J": J, "nl": nl, "K": K}, (mu, W, D)


@given(seed=st.integers(0, 10 ** 6), info=st.sampled_from([.3, 1., 5.]), per=st.integers(1, 4))
@settings(**SET)
def test_climbs(seed, info, per):
    cl, _ = cells(seed, 300, 6, per, info)
    pr, o = GS.fit_dense(cl, 1, how="settled")
    assert np.diff(o).min(initial=0.0) > -1e-9 * abs(o[-1]), (seed, np.diff(o).min())
    top = GS.prior_objective(cl, pr)
    assert top >= max(o) - 1e-9 * abs(top)
    thin = np.zeros(6, bool)
    if np.bincount(cl["k"], None, 6).min() >= GS.MIN_CELLS:  # one plain step more moves nothing
        mu, W, D, _ = GS._em_step(cl, pr.mu, pr.W, pr.D, thin, GS.harmonic)
        assert max(np.abs(mu - pr.mu).max(), np.abs(W - pr.W).max(), np.abs(np.log(D / pr.D)).max()) < 2 * GS.PRIOR_TOL
        rng = np.random.default_rng(seed)                    # and no nearby prior is better
        for _ in range(20):
            q = GS.Prior("dense", pr.mu + rng.normal(0, .02, 6), np.clip(pr.D * np.exp(rng.normal(0, .05, 6)), GS.D_LO, GS.D_HI), W=pr.W + rng.normal(0, .02, (6, 1)), name="")
            assert GS.prior_objective(cl, q) <= top + 1e-6


def test_drifts():
    cl, _ = cells(4, 400, 300, 30, 1., sd=.3)                # planted variances about .09, 40 learners a component
    old = {n: GS.fit_dense(cl, 1, iters=n) for n in (40, 400)}
    D, ll = {n: float(np.median(p.D)) for n, (p, _) in old.items()}, {n: t[-1] for n, (_, t) in old.items()}
    assert D[400] < .67 * D[40] and ll[400] < ll[40] - 1, (D, ll)
    pr, o = GS.fit_dense(cl, 1, how="settled")
    tol = GS.PRIOR_TOL
    try:
        GS.PRIOR_TOL = tol / 100
        more, longer = GS.fit_dense(cl, 1, how="settled")
    finally:
        GS.PRIOR_TOL = tol
    assert len(longer) >= len(o) and np.abs(np.log(more.D / pr.D)).max() < 1e-3
    print(f"        earlier fit's median variance {D}, log likelihood {ll}; settled {np.median(pr.D):.4f} in {len(o)} rounds")


def test_recovers():
    cl, (mu, W, D) = cells(5, 4000, 20, 8, 20.)
    pr, _ = GS.fit_dense(cl, 1, how="settled")
    s = np.sign(np.median(pr.W[:, 0]))
    assert np.abs(s * pr.W[:, 0] - W).max() < .1 and np.abs(pr.mu - mu).max() < .1 and np.abs(np.log(pr.D / D)).max() < .35


def test_thin():
    cl, _ = cells(7, 600, 8, 3, 2.)
    few = np.flatnonzero(cl["k"] == 2)[GS.MIN_CELLS - 1:]
    keep = np.setdiff1d(np.arange(len(cl["k"])), few)
    a = {**cl, **{x: cl[x][keep] for x in ("l", "k", "y", "J")}}
    none = a["k"] != 2
    b = {**a, **{x: a[x][none] for x in ("l", "k", "y", "J")}}
    p, q = GS.fit_dense(a, 1, how="settled")[0], GS.fit_dense(b, 1, how="settled")[0]
    assert all(np.array_equal(getattr(p, x), getattr(q, x)) for x in ("mu", "W", "D"))
    on = np.arange(8) != 2
    assert p.mu[2] == np.median(p.mu[on]) and p.W[2, 0] == p.W[on, 0].mean() and p.D[2] == GS.harmonic(p.D[on])
    tiny, _ = cells(8, 5, 4, 2, 2.)                          # every component thin: all are fitted
    assert np.isfinite(GS.fit_dense(tiny, 1, how="settled")[0].D).all()


def test_floor():
    cl, _ = cells(3, 1500, 120, 12, .15, sd=.25)
    thin, (mu, W, D) = np.zeros(120, bool), GS._prior_start(cl, 1, np.zeros(120, bool))
    for _ in range(5000):
        was = D
        mu, W, D, _ = GS._em_step(cl, mu, W, D, thin, GS.harmonic)
    assert np.abs(np.log(D / was)).max() > GS.PRIOR_TOL
    pr, o = GS.fit_dense(cl, 1, how="settled")
    assert GS.prior_objective(cl, pr) >= GS.prior_objective(cl, GS.Prior("dense", mu, D, W=W, name=""))
    print(f"        {len(o)} rounds; median variance {np.median(pr.D):.4f}, plain steps {np.median(D):.4f}")


def test_raises():
    cl, _ = cells(9, 300, 6, 3, 1.)
    keep, bad = GS.PRIOR_MAX, 0
    for how, most in (("settled", 3), ("until it settles", keep)):
        GS.PRIOR_MAX = most
        try:
            GS.fit_dense(cl, 1, how=how)
        except (RuntimeError, ValueError):
            bad += 1
        finally:
            GS.PRIOR_MAX = keep
    assert bad == 2


def test_same():
    ob, ic, mc, K = cal_world(5)
    E.set_forgetting(None)
    fit = lambda **kw: E.calibrate(ob, ic, mc, K, log=lambda *a: None, **kw)                                   # noqa: E731
    a, b, c = fit(), fit(prior_fit="40 steps"), fit(prior_fit="settled")
    for x in ("a", "b", "c", "d", "a_ref", "b_ref"):
        assert np.array_equal(getattr(a, x), getattr(b, x))
    assert all(np.array_equal(getattr(a.prior, x), getattr(b.prior, x)) for x in ("mu", "W", "D")) and "prior_fit" not in a.meta
    assert not np.array_equal(a.prior.D, c.prior.D) and c.meta["prior_fit"]["how"] == "settled" and c.meta["prior_fit"]["steps"] > 1


if __name__ == "__main__":
    bad = 0
    for t in TESTS:
        try:
            globals()[t]()
            print("PASS", t, flush=True)
        except Exception as e:                               # noqa: BLE001
            bad += 1
            print("FAIL", t, type(e).__name__, str(e)[:600], flush=True)
    print("E3 PRIOR SETTLES:", "all pass" if not bad else f"{bad} failed")
    sys.exit(bool(bad))
