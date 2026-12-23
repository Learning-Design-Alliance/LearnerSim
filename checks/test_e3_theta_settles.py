#!/usr/bin/env python3
"""E3's stage-1 ability step (e3_core.settle_theta, used by static_items and e3_mml.theta_at) settles for every learner.

    python3 checks/test_e3_theta_settles.py          # exit 1 if any test fails

Until this test the step took a fixed number of full scoring steps clipped to +-2 and did not check them. With steep
items and answers all on one side of a learner, those steps jump between two points and never reach the maximum. Fixed
worlds and Hypothesis draws; simulated answers only.

  HARD      a planted learner (50 answers on items of slope 8, half right) on whom the unchecked steps are still over .5
            from the maximum after 6 steps and after 200. The checked step is at it (a bounded scalar search, to .01)
  SETTLES   random steep worlds, some learners unsettled under the unchecked steps: after the checked step every
            learner's next step is under THETA_TOL, and no learner's log posterior is below the unchecked steps'
  SAME      where a learner's unchecked steps rise and settle, the checked step returns the same number bit for bit
  GRADED    static_items under a grading likelihood ("partial") recovers the learners' order too
"""
from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import e3_core as GS  # noqa: E402

TESTS = ["test_hard", "test_settles", "test_same", "test_graded"]


def unchecked(terms, th, iters):
    """The step as it was: `iters` full scoring steps, each clipped to +-2."""
    for _ in range(iters):
        _, g, h = terms(th)
        th = th + np.clip(g / h, -2, 2)
    return th


def world(seed, a_lo, a_hi, shift, nl=60, per=50, n_items=30):
    """(terms, nl): learners answering items of slope a_lo to a_hi whose difficulties sit `shift` above them."""
    rng = np.random.default_rng(seed)
    l = np.repeat(np.arange(nl), per)
    it = rng.integers(0, n_items, nl * per)
    a, b = rng.uniform(a_lo, a_hi, n_items), rng.normal(shift, .5, n_items)
    y = (rng.random(len(l)) < np.repeat(rng.uniform(.3, 1, nl), per)).astype(float)
    x = np.log1p(np.tile(np.arange(per), nl) // 10)
    c, d = np.full(len(l), .02), np.full(len(l), .97)
    return (lambda t: GS.theta_terms(t, l, nl, it, y, x, a, b, c, d, .1)), nl


def test_hard():
    l, it, y = np.zeros(50, int), np.zeros(50, int), np.r_[np.ones(25), np.zeros(25)]
    c, d, a, b = np.full(50, .02), np.full(50, .97), np.array([8.0]), np.array([1.0])

    def terms(t):
        return GS.theta_terms(t, l, 1, it, y, np.zeros(50), a, b, c, d, 0.0)
    top = minimize_scalar(lambda x: -terms(np.array([x]))[0][0], bounds=(-6, 6), method="bounded",
                          options={"xatol": 1e-10}).x
    for iters in (6, 200):
        far = abs(unchecked(terms, np.zeros(1), iters)[0] - top)
        assert far > .5, ("the planted case no longer breaks the unchecked steps", iters, far)
    assert abs(GS.settle_theta(np.zeros(1), terms)[0] - top) < .01


def test_settles():
    stuck = 0
    for seed in range(8):
        terms, nl = world(seed, 3, 9, 1.5)
        th, old = GS.settle_theta(np.zeros(nl), terms), unchecked(terms, np.zeros(nl), 6)
        f, g, h = terms(th)
        assert np.abs(g / h).max() < GS.THETA_TOL, np.abs(g / h).max()
        fall = terms(old)[0] - f - (g / h) ** 2 * h         # a learner may stop a step under THETA_TOL short of the top
        assert (fall < 1e-6).all(), fall.max()
        stuck += int((np.abs(th - old) > .1).sum())
    assert stuck > 20, ("the unchecked steps settled here, so this tests nothing", stuck)


@given(seed=st.integers(0, 10 ** 6))
@settings(max_examples=60, deadline=None)
def test_same(seed):
    terms, nl = world(seed, .5, 1.5, 0.0)
    th, rises = np.zeros(nl), np.ones(nl, bool)
    for _ in range(GS.THETA_STEPS):
        f, g, h = terms(th)
        th = th + np.clip(g / h, -2, 2)
        rises &= terms(th)[0] >= f - 1e-10 * (1 + np.abs(f))
    f, g, h = terms(th)
    ok = rises & (np.abs(g / h) < GS.THETA_TOL)
    assert ok.mean() > .8, ok.mean()                        # the claim covers most learners of a mild world
    assert np.array_equal(GS.settle_theta(np.zeros(nl), terms)[ok], th[ok])


def test_graded():
    rng = np.random.default_rng(0)
    nl, per, n_items = 60, 50, 30
    l, it = np.repeat(np.arange(nl), per), rng.integers(0, n_items, nl * per)
    u = rng.uniform(.2, 1, nl)
    at = SimpleNamespace(i=it, y=rng.binomial(4, u[l]) / 4, l=l, nl=nl, x=np.zeros(nl * per))
    keep, GS.GRADE_LIK = GS.GRADE_LIK, "partial"
    try:
        a, b, th, beta = GS.static_items(at, np.full(n_items, .02), np.full(n_items, .97), np.zeros(n_items, int), n_items,
                                         rounds=2, log=lambda *_: None)
    finally:
        GS.GRADE_LIK = keep
    assert np.isfinite(np.r_[a, b, th, beta]).all() and np.corrcoef(th, u)[0, 1] > .9


if __name__ == "__main__":
    bad = 0
    for t in TESTS:
        try:
            globals()[t]()
            print(f"PASS {t}")
        except AssertionError as e:
            bad += 1
            print(f"FAIL {t}: {str(e)[:300]}")
    raise SystemExit(bool(bad))
