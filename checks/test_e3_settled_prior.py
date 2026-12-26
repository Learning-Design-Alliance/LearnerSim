#!/usr/bin/env python3
"""E3's population prior fitted until it settles (model/e3_prior.py; calibrate(prior_fit="settled", prior_level=...)),
an option that is off by default. Made-up learners only. The Hypothesis tests draw the level too.

    python3 checks/test_e3_settled_prior.py          # exit 1 if any test fails

  STARTS    (Hypothesis) the low start alone, the high start alone, both, and starts scattered skill by skill end on the
            same prior
  ORDER     (Hypothesis) learners renumbered and their answers shuffled: the same prior
  EMPTY     (Hypothesis) a skill nobody answered takes the others' typical mean, loading and variance, and the others'
            values are what they are without it; the same for a skill with one learner too few
  STAYS     (Hypothesis) 1,000 more plain steps from the answer move no mean, loading or log spread
  PEAKS     planted courses on which the two starts, climbed without the scan, end on different priors: the fit returns
            the higher, and from either start alone the scan still reaches it
  RECOVERS  planted loadings and spreads come back where the answers say enough
  RAISES    too few steps allowed raise NotSettled; an unknown prior_fit, "settled" without a level, a level without
            "settled", a level outside the variances allowed and stage2 "mml" are refused
  OFF       calibrate() is calibrate(prior_fit=None) bit for bit and says nothing of the option; "settled" changes the
            prior and records what it did
  TIME      printed, not judged: this fit's seconds and the default's, on courses of three sizes
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np
from hypothesis import given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "model"), str(ROOT / "checks")]
import e3_core as GS  # noqa: E402
import e3_prior as P  # noqa: E402
import estimator as E  # noqa: E402
from test_e3_pool_k16p import cal_world  # noqa: E402

TESTS = ["test_starts", "test_order", "test_empty", "test_stays", "test_peaks", "test_recovers", "test_raises",
         "test_off", "test_time"]
SET = dict(max_examples=20, deadline=None, derandomize=True, database=None)
SAME = 1e-4                                                  # two priors agree: every mean, loading and log spread this close
WORLD = dict(seed=st.integers(0, 10 ** 6), info=st.sampled_from([.4, 1., 5.]), own=st.sampled_from([.05, .3, 1.2]),
             level=st.sampled_from([.1, .3, .7, 2.]))


def course(seed, info=1., own=.3, nl=200, K=12, met=.4):
    """(cells, planted (mu, W, D)): nl learners, each meeting a skill with chance met. info: how much a learner's answers
    on a skill say of it; own: the skills' own variances, about."""
    rng = np.random.default_rng(seed)
    mu, W, D = rng.normal(.4, .5, K), np.abs(rng.normal(.55, .15, K)), own * np.exp(rng.normal(0, .5, K))
    l, k = np.nonzero(rng.random((nl, K)) < met)
    J = np.maximum(info * np.exp(rng.normal(0, .6, len(l))), GS.MIN_J)
    y = mu[k] + W[k] * rng.normal(size=nl)[l] + rng.normal(size=len(l)) * np.sqrt(D[k] + 1 / J)
    return {"l": l, "k": k, "y": y, "J": J, "nl": nl, "K": K}, (mu, W, D)


def judged(pr, on=slice(None)):
    return np.concatenate([pr.mu[on], pr.W[on, 0], np.log(pr.W[on, 0] ** 2 + pr.D[on])])


def apart(p, q, on=slice(None)):
    return float(np.abs(judged(p, on) - judged(q, on)).max())


def without(cl, rows):
    return {**cl, **{f: np.delete(cl[f], rows) for f in ("l", "k", "y", "J")}}


@given(**WORLD)
@settings(**SET)
def test_starts(seed, info, own, level):
    cl, _ = course(seed, info, own)
    rng, (low, high) = np.random.default_rng(seed), P.STARTS
    pr, _ = P.settled_prior(cl, level)
    scattered = [(w * np.exp(rng.normal(0, .35, 12)), d * np.exp(rng.normal(0, .7, 12))) for w, d in (low, high)]
    for starts in ((low,), (high,), (high, low), scattered):
        q, _ = P.settled_prior(cl, level, starts=starts)
        assert apart(pr, q) < SAME, (seed, info, own, level, starts, apart(pr, q))


@given(**WORLD)
@settings(**SET)
def test_order(seed, info, own, level):
    cl, _ = course(seed, info, own)
    rng = np.random.default_rng(seed)
    row, name = rng.permutation(len(cl["l"])), rng.permutation(cl["nl"])
    other = {**cl, "l": name[cl["l"]][row], **{f: cl[f][row] for f in ("k", "y", "J")}}
    d = apart(P.settled_prior(cl, level)[0], P.settled_prior(other, level)[0])
    assert d < SAME, (seed, info, own, level, d)


@given(j=st.integers(0, 11), left=st.sampled_from([0, GS.MIN_CELLS - 1]), **WORLD)
@settings(**SET)
def test_empty(j, left, seed, info, own, level):
    cl, _ = course(seed, info, own)
    cl = without(cl, np.flatnonzero(cl["k"] == j)[left:])
    on = np.arange(12) != j
    pr, _ = P.settled_prior(cl, level)
    assert pr.mu[j] == np.median(pr.mu[on]) and pr.W[j, 0] == pr.W[on, 0].mean() and pr.D[j] == P.centre(pr.D[on], level)
    c = without(cl, np.flatnonzero(cl["k"] == j))            # the skill does not exist
    q, _ = P.settled_prior({**c, "k": c["k"] - (c["k"] > j), "K": 11}, level)
    assert all(np.array_equal(getattr(pr, f)[on], getattr(q, f)) for f in ("mu", "W", "D"))


@given(**WORLD)
@settings(**SET)
def test_stays(seed, info, own, level):
    cl, _ = course(seed, info, own)
    pr, _ = P.settled_prior(cl, level)
    mu, W, D, none = pr.mu, pr.W, pr.D, np.zeros(12, bool)
    for _ in range(1000):                                    # settles: whether it stays where it is is the test
        mu, W, D, _ll = GS.prior_step(cl, mu, W, D, none, lambda D: P.centre(D, level))
    d = apart(pr, GS.Prior("dense", mu, D, W=W, name=""))
    assert d < SAME, (seed, info, own, level, d)


def two_minded(seed):
    """A course whose first skill tells two stories: 9 learners measured well, whose level follows their general level
    steeply, and 51 measured badly, scattered without it."""
    cl, _ = course(seed, 20., .1, nl=300, met=.6)
    cl, rng = without(cl, np.flatnonzero(cl["k"] == 0)), np.random.default_rng([seed, 1])
    l, well = rng.choice(300, 60, replace=False), np.arange(60) < 9
    mean = np.bincount(cl["k"], cl["y"], 12) / np.maximum(np.bincount(cl["k"], None, 12), 1)
    z = np.bincount(cl["l"], cl["y"] - mean[cl["k"]], 300) / np.maximum(np.bincount(cl["l"], None, 300), 1)
    y = np.where(well, 1.4 * z[l] / z.std() + .05 * rng.normal(size=60), 4 * rng.normal(size=60))
    more = {"l": l, "k": np.zeros(60, int), "y": y, "J": np.where(well, 400., .2)}
    return {**cl, **{f: np.concatenate([cl[f], more[f]]) for f in more}}


def ends_apart(cl, level):
    """Where each start alone climbs to, without the scan."""
    mu, W, D = GS.prior_start(cl, 1, np.zeros(cl["K"], bool))
    return [P._climb(cl, np.concatenate([mu, w * W[:, 0], np.log(np.clip(d * D, GS.D_LO, GS.D_HI))]), level)[0]
            for w, d in P.STARTS]


def test_peaks():
    split = crossed = 0
    level = .5
    for seed in range(20):
        cl = two_minded(seed)
        ends = ends_apart(cl, level)
        if np.abs(P._judged(ends[0], 12) - P._judged(ends[1], 12)).max() < .01:
            continue
        split += 1
        pr, did = P.settled_prior(cl, level)
        assert did["objective"] >= max(P.objective(cl, x, level) for x in ends) - 1e-6, seed
        for start in P.STARTS:                               # from one side alone the scan finds the other
            q, d = P.settled_prior(cl, level, starts=(start,))
            crossed += d["better_peaks"] > 0
            assert apart(pr, q) < SAME, (seed, start, apart(pr, q))
    assert split >= 3 and crossed >= 3, (split, crossed)     # else the test shows nothing
    print(f"        the starts end apart on {split} of 20 courses; the scan crossed from the lower peak {crossed} times")


def test_recovers():
    cl, (mu, W, D) = course(5, 20., .3, nl=5000)
    level = .5
    pr, _ = P.settled_prior(cl, level)
    assert np.abs(pr.mu - mu).max() < .1 and np.abs(np.abs(pr.W[:, 0]) - W).max() < .1
    assert np.abs(np.log((pr.W[:, 0] ** 2 + pr.D) / (W ** 2 + D))).max() < .2


def refused(kind, f):
    try:
        f()
    except kind:
        return True
    return False


def test_raises():
    cl, _ = course(9)
    level = .5
    keep = P.CAP
    try:
        P.CAP = 3
        assert refused(P.NotSettled, lambda: P.settled_prior(cl, level))
    finally:
        P.CAP = keep
    ob, ic, mc, K = cal_world(5)
    for kw in ({"prior_fit": "until it settles", "prior_level": .5}, {"prior_fit": "settled"}, {"prior_level": .5},
               {"prior_fit": "settled", "prior_level": 0.}, {"prior_fit": "settled", "prior_level": .5, "stage2": "mml"}):
        assert refused(ValueError, lambda: E.calibrate(ob, ic, mc, K, log=lambda *_: None, **kw)), kw


def test_off():
    ob, ic, mc, K = cal_world(5)
    a, b, c = (E.calibrate(ob, ic, mc, K, log=lambda *_: None, **kw)
               for kw in ({}, {"prior_fit": None}, {"prior_fit": "settled", "prior_level": .5}))
    assert all(np.array_equal(getattr(a, f), getattr(b, f)) for f in ("a", "b", "c", "d", "a_ref", "b_ref"))
    assert all(np.array_equal(getattr(a.prior, f), getattr(b.prior, f)) for f in ("mu", "W", "D")) and a.beta == b.beta
    assert "prior_fit" not in a.meta and "prior_fit" not in b.meta
    assert not np.array_equal(a.prior.D, c.prior.D)
    assert c.meta["prior_fit"]["level"] == .5 and c.meta["prior_fit"]["steps"] > 1


def test_time():
    level = .5
    for nl, K, met in ((200, 12, .4), (1000, 100, .3), (4000, 200, .3)):
        cl, _ = course(1, 1., .3, nl=nl, K=K, met=met)
        t = time.perf_counter()
        GS.fit_dense(cl, 1)
        u = time.perf_counter()
        _, did = P.settled_prior(cl, level)
        v = time.perf_counter()
        print(f"        {len(cl['l']):,} learner-skill pairs, {K} skills: default {u - t:.2f} s, settled {v - u:.2f} s "
              f"({did['steps']} steps, {did['peaks_tried']} other peaks tried)")


if __name__ == "__main__":
    bad = 0
    for t in TESTS:
        try:
            globals()[t]()
            print("PASS", t, flush=True)
        except Exception as e:                               # noqa: BLE001
            bad += 1
            print("FAIL", t, type(e).__name__, str(e)[:600], flush=True)
    print("E3 SETTLED PRIOR:", "all pass" if not bad else f"{bad} failed")
    sys.exit(bool(bad))
