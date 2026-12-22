#!/usr/bin/env python3
"""E3's practice counted on nodes of its own, an option off by default (calibrate(practice=...); estimator.practice_nodes,
practice_obs, practice_count, Obs.px).

    python3 checks/test_e3_practice_nodes.py          # exit 1 if any test fails

The invariants stated with the option, as property tests:

  OFF       calibrate with practice None adds no key and returns the model it returned before the option, bit for bit
  SELF      practice counted on the components themselves is the default: the same x, model and forecasts, bit for bit
  COUNT     practice_count equals a count by hand, same doubles, with node ids above 4,096 and items of several nodes
  PAST      x is never negative, NaN or infinite, is 0 at a learner's first contact with every node of the item, and
            does not change when later answers are dropped
  CARRIED   subset, single, units_obs and Att keep each answer's nodes, whatever the row order
  STATE     with practice on other nodes and beta 0, the forecasts are the default's bit for bit (the state, its prior
            and its forgetting stay on the components); with beta above 0 they move
  LEARNS    calibrate(practice=...) finds a larger slope on the nodes the world's practice is counted on
  GUARDS    practice_nodes refuses a wrong length, an item with no node, a repeated node and an id below -1; a model
            calibrated with practice nodes refuses answers without them, or with others
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import estimator as E  # noqa: E402

SET = dict(max_examples=12, deadline=None, suppress_health_check=[HealthCheck.too_slow])
TESTS = ["test_off", "test_self", "test_count", "test_past", "test_carried", "test_state", "test_learns", "test_guards"]


def world(seed, K=3, I=12, NL=40, multi=True, slope=.3, on="item"):
    """Answers from an E3-like world whose practice is counted on items or on components."""
    rng = np.random.default_rng(seed)
    comps = np.full((I, 2), -1, np.int64)
    comps[:, 0] = np.arange(I) % K
    if multi and K > 1:
        comps[I - 3:, 1] = (comps[I - 3:, 0] + 1) % K
    lam, D = rng.uniform(.5, 1, K), rng.uniform(.2, .5, K)
    a, b = rng.uniform(.7, 1.5, I), rng.normal(.3, .8, I)
    L, It, Y, T = [], [], [], []
    for l in range(NL):
        g, u = rng.normal(), rng.normal(0, 1, K) * np.sqrt(D)
        seen = {}
        for i, t in zip(rng.integers(0, I, int(rng.integers(30, 50))), np.sort(rng.uniform(0, 40, 50))):
            S = comps[i][comps[i] >= 0]
            nodes = [int(i)] if on == "item" else S.tolist()
            x = np.mean([np.log1p(seen.get(k, 0)) for k in nodes])
            for k in nodes:
                seen[k] = seen.get(k, 0) + 1
            p = .02 + .95 / (1 + np.exp(-a[i] * ((lam[S] * g + u[S]).mean() + slope * x - b[i])))
            L.append(l), It.append(i), Y.append(float(rng.random() < p)), T.append(t * E.DAY)
    It = np.array(It, np.int64)
    S = comps[It] if (comps[It][:, 1] >= 0).any() else comps[It][:, :1]
    ob = E.Obs(np.array(L, np.int64), It, S[:, 0].copy(), np.array(Y), np.array(T), np.zeros(len(It), bool),
               np.zeros(len(It), np.int8), S=S)
    return ob, comps, np.where((comps >= 0).sum(1) == 1, comps[:, 0], -1), K, I, rng


def cal(ob, item_comp, K, I, **kw):
    E.set_forgetting(None)
    return E.calibrate(ob, item_comp, np.zeros(I, bool), K, log=lambda *a: None, **{**E.E3_EARLIER, **kw})


def same(m0, m1):
    for f in ("a", "b", "c", "d", "a_ref", "b_ref", "bkt"):
        assert np.array_equal(getattr(m0, f), getattr(m1, f)), f
    assert m0.beta == m1.beta and m0.elo_c == m1.elo_c
    for f in ("W", "D", "mu"):
        assert np.array_equal(getattr(m0.prior, f), getattr(m1.prior, f)), f


def forecasts(ob, m):
    E.set_forgetting("actr")
    try:
        return E.run_filter(E.Att(ob), m)
    finally:
        E.set_forgetting(None)


def by_hand(l, px):
    seen, x = {}, np.zeros(len(l))
    for r in range(len(l)):
        ks = [(int(l[r]), int(k)) for k in px[r] if k >= 0]
        x[r] = np.array([np.log1p(seen.get(k, 0)) for k in ks]).sum() / len(ks)
        for k in ks:
            seen[k] = seen.get(k, 0) + 1
    return x


def test_off():
    ob, comps, ic, K, I, _ = world(5)
    m0, m1 = cal(ob, ic, K, I), cal(ob, ic, K, I, practice=None)
    assert ob.px is None and "practice" not in m1.meta and m0.meta.keys() == m1.meta.keys()
    same(m0, m1)


@given(seed=st.integers(0, 10 ** 6), K=st.integers(1, 4))
@settings(**SET)
def test_self(seed, K):
    ob, comps, ic, K, I, _ = world(seed, K=K, multi=False)
    nodes = comps[:, 0]
    op = E.practice_obs(ob, nodes[:, None])
    assert np.array_equal(E.Att(ob).x, E.Att(op).x)
    m0, m1 = cal(ob, ic, K, I), cal(ob, ic, K, I, practice=nodes)
    same(m0, m1)
    a, b = forecasts(ob, m0), forecasts(op, m1)
    assert all(np.array_equal(a[k], b[k]) for k in ("P", "m", "v"))


# learners' answers in learner-time order; ids k and k + 4,096 are both used, by neighbouring learners too
rows = st.lists(st.tuples(st.integers(0, 3), st.lists(st.sampled_from([0, 1, 2, 4096, 4097, 4098, 9000]), min_size=1,
                                                     max_size=3, unique=True)), min_size=1, max_size=40)


def table(rs):
    rs = sorted(rs, key=lambda r: r[0])
    px = np.full((len(rs), 3), -1, np.int64)
    for i, (_, ks) in enumerate(rs):
        px[i, :len(ks)] = ks
    return np.array([r[0] for r in rs], np.int64), px


@given(rs=rows)
@settings(max_examples=300, deadline=None)
def test_count(rs):
    l, px = table(rs)
    assert np.array_equal(E.practice_count(l, px), by_hand(l, px))


@given(rs=rows, cut=st.integers(1, 40))
@settings(max_examples=200, deadline=None)
def test_past(rs, cut):
    l, px = table(rs)
    x = E.practice_count(l, px)
    assert np.isfinite(x).all() and (x >= 0).all()
    seen = set()
    for r in range(len(l)):
        ks = {(int(l[r]), int(k)) for k in px[r] if k >= 0}
        assert (x[r] == 0) == (not ks & seen)
        seen |= ks
    n = min(cut, len(l))
    assert np.array_equal(E.practice_count(l[:n], px[:n]), x[:n])


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_carried(seed):
    ob, comps, ic, K, I, rng = world(seed)
    nodes = np.full((I, 2), -1, np.int64)
    nodes[:, 0] = 5000 + np.arange(I)
    nodes[::3, 1] = 7
    op = E.practice_obs(ob, nodes)
    assert ob.px is None and np.array_equal(op.px, nodes[ob.i])
    U = E.unit_level(np.arange(I)[:, None], np.arange(I) % K)
    for o in (op.subset(rng.permutation(len(op))), op.single(), E.units_obs(op, U)):
        assert np.array_equal(o.px, nodes[o.i])
    at = E.Att(op.subset(rng.permutation(len(op))))
    assert np.array_equal(at.ob.px, nodes[at.i]) and np.array_equal(at.x, by_hand(at.l, nodes[at.i]))


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_state(seed):
    ob, comps, ic, K, I, _ = world(seed)
    m = cal(ob, ic, K, I)
    op = E.practice_obs(ob, np.arange(I)[:, None])
    m.beta = 0.0
    a, b = forecasts(ob, m), forecasts(op, m)
    assert all(np.array_equal(a[k], b[k]) for k in ("P", "m", "v", "J"))
    m.beta = .3
    assert not np.allclose(forecasts(ob, m)["P"], forecasts(op, m)["P"], atol=1e-6)


def test_learns():
    """A world with its practice on items: the slope fitted on items is above the one fitted on components."""
    ob, comps, ic, K, I, _ = world(11, I=16, NL=300, multi=False, slope=.8)
    on_comp, on_item = cal(ob, ic, K, I), cal(ob, ic, K, I, practice=np.arange(I))
    assert on_item.beta > on_comp.beta + .1 and on_item.beta > .3, (on_comp.beta, on_item.beta)
    assert np.array_equal(on_item.meta["practice"], np.arange(I)[:, None])


def refuses(f):
    try:
        f()
    except ValueError:
        return
    raise AssertionError("accepted")


def test_guards():
    for bad in (np.arange(4), np.array([[0], [-1], [1]]), np.array([0, 1, -2]), np.array([[0, -2], [1, -1], [2, -1]]),
                np.array([[0, 0], [1, -1], [2, -1]]), np.array([[3, 3], [1, -1], [2, -1]])):
        refuses(lambda: E.practice_nodes(bad, 3))
    ok = np.array([[0, -1], [1, 9000], [0, -1]])
    assert np.array_equal(E.practice_nodes(ok, 3), ok)
    assert np.array_equal(E.practice_nodes(np.array([5, 0, 5]), 3), [[5], [0], [5]])
    ob, comps, ic, K, I, _ = world(3)
    m = cal(ob, ic, K, I, practice=np.arange(I))
    refuses(lambda: forecasts(ob, m))
    refuses(lambda: forecasts(E.practice_obs(ob, np.arange(I)[::-1, None]), m))
    forecasts(E.practice_obs(ob, m.meta["practice"]), m)


if __name__ == "__main__":
    fails = 0
    for t in TESTS:
        try:
            globals()[t]()
            print(f"  PASS  {t}")
        except Exception as x:                                     # noqa: BLE001
            fails += 1
            print(f"  FAIL  {t}: {type(x).__name__} {str(x)[:600]}")
    print("E3 PRACTICE NODES: " + ("all pass" if not fails else f"{fails} failed"))
    sys.exit(1 if fails else 0)
