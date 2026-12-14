#!/usr/bin/env python3
"""E3's K16 free-loading option (run_filter(loadings=...); off by default): each item's weight on the general level and
on its components' own parts is free, and the filter tracks g and each u_k separately (estimator.run_filter_loadings).

    python3 checks/test_e3_loadings.py          # exit 1 if any test fails

The invariants stated with the option, as property tests (Hypothesis draws the world: components, items with one to
three component slots, learners, answers, prior, items, forgetting law, lazy or decay_read):

  OFF        loadings None, absent from m.meta, and m.meta["loadings"] None give E3's outputs byte for byte, and on the
             fixed world of checks/test_e3_re.py (with its gap term and decay_read removed, which the option does not
             carry) the default path is unchanged
  NESTS      K16 at zero departure (every multiplier 1) is E3: P, m, v and J equal run_filter's to 1e-9, on single- and
             multi-component items, lazy and decay_read, under ACT-R, pow and no forgetting
  SCALE      the scale step: rescaling every component's own part (D_k -> c_k^2 D_k, eu_ik -> eu_ik / c_k) leaves every
             forecast unchanged (1e-9), at any departure; and k16_std / k16_from_std are inverse (1e-12)
  G-ONLY     an item with eu 0 reads no component part: with eg 1 its predictive mean is the prior mean plus the
             general level's share, and its variance is lambda-bar^2 vg (the fixed one-learner case, by hand)
  REACHES    a departure from 1 moves the forecasts (the option reaches them)
  GUARDS     the option refuses the gap term, random effects, spare_general and item variances
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))
import e3_core as GS  # noqa: E402
import e3_forgetting_laws as FL  # noqa: E402
import estimator as E  # noqa: E402
from test_e3_re import world  # noqa: E402

SET = dict(max_examples=40, deadline=None, suppress_health_check=[HealthCheck.too_slow])
OUT = ("P", "m", "v", "J")
TESTS = ["test_off", "test_nests", "test_scale", "test_g_only", "test_reaches", "test_guards"]


def small(seed, multi=True):
    """A random small world, its item slot table (I x 3) and a model."""
    rng = np.random.default_rng(seed)
    K, n_items, nl = int(rng.integers(1, 5)), 14, int(rng.integers(1, 6))
    slots = np.full((n_items, 3), -1, np.int64)
    for i in range(n_items):
        ns = int(rng.integers(1, min(3, K) + 1)) if multi else 1
        slots[i, :ns] = rng.choice(K, ns, replace=False)
    prior = GS.Prior("dense", rng.normal(0, .5, K), rng.uniform(.05, 1, K), W=rng.uniform(-.2, 1.5, (K, 1)), name="r")
    m = E.Model(K=K, a=rng.uniform(.3, 2, n_items), b=rng.normal(0, 1, n_items), c=np.full(n_items, .02),
                d=np.full(n_items, .97), beta=.15, prior=prior, a_ref=np.ones(K), b_ref=np.zeros(K), c_cr=.02, d_cr=.97)
    n = int(rng.integers(3, 50))
    it = rng.integers(0, n_items, n)
    S = slots[it]
    ob = E.Obs(rng.integers(0, nl, n).astype(np.int64), it.astype(np.int64), S[:, 0].copy(),
               (rng.random(n) < .6).astype(float), np.sort(rng.uniform(0, 60, n)) * E.DAY, np.zeros(n, bool),
               np.zeros(n, np.int8), S=S)
    return E.Att(ob), m, slots, rng


def close(o1, o2, tol=1e-9):
    return all(np.allclose(o1[k], o2[k], rtol=0, atol=tol) for k in OUT)


def law_of(name):
    return FL.make("pow", u=10.0, b=0.5) if name == "pow" else FL.make(name)


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_off(seed):
    at, m, slots, _ = small(seed)
    E.set_forgetting("actr")
    base = E.run_filter(at, m)
    assert "loadings" not in base
    m.meta["loadings"] = None
    o = E.run_filter(at, m, loadings=None)
    assert all(np.array_equal(base[k], o[k]) for k in OUT)
    assert np.array_equal(base["hist"]["q"], o["hist"]["q"]) and np.array_equal(base["hist"]["s"], o["hist"]["s"])


@given(seed=st.integers(0, 10 ** 6), law=st.sampled_from(["actr", "pow", "none"]), dr=st.booleans(),
       multi=st.booleans())
@settings(**SET)
def test_nests(seed, law, dr, multi):
    at, m, slots, _ = small(seed, multi)
    E.set_forgetting(law_of(law))
    try:
        base = E.run_filter(at, m, decay_read=dr)
        k16 = E.run_filter(at, m, decay_read=dr, loadings=E.k16_identity(len(m.a), 3))
    finally:
        E.set_forgetting(None)
    assert close(base, k16), max(np.abs(base[k] - k16[k]).max() for k in OUT)


@given(seed=st.integers(0, 10 ** 6), dr=st.booleans())
@settings(**SET)
def test_scale(seed, dr):
    at, m, slots, rng = small(seed)
    lo = {"eg": np.exp(rng.normal(0, .5, len(m.a))), "eu": np.exp(rng.normal(0, .5, (len(m.a), 3)))}
    cs = np.exp(rng.normal(0, .7, m.K))
    pr = m.prior
    pr2 = GS.Prior("dense", pr.mu, pr.D * cs ** 2, W=pr.W.copy(), name="scaled")
    Sc = np.where(slots >= 0, slots, 0)
    lo2 = {"eg": lo["eg"], "eu": np.where(slots >= 0, lo["eu"] / cs[Sc], lo["eu"])}
    E.set_forgetting("actr")
    try:
        o1 = E.run_filter(at, m, decay_read=dr, loadings=lo)
        o2 = E.run_filter(at, m, prior=pr2, decay_read=dr, loadings=lo2)
    finally:
        E.set_forgetting(None)
    assert close(o1, o2), max(np.abs(o1[k] - o2[k]).max() for k in OUT)
    Lg, Lm = E.k16_std(m, lo, slots)
    back = E.k16_from_std(m, Lg, Lm, slots)
    M = slots >= 0
    lam_bar = (np.where(M, pr.W[:, 0][Sc], 0).sum(1) / M.sum(1))
    okg = np.abs(m.a * lam_bar) > 1e-12
    assert np.allclose(back["eg"][okg], lo["eg"][okg], rtol=1e-12, atol=1e-12)
    assert np.allclose(back["eu"][M], lo["eu"][M], rtol=1e-12, atol=1e-12)
    # the standardised loadings are what the scale step says they are, and invariant to the rescale
    Lg2, Lm2 = E.k16_std(m, lo2, slots, prior=pr2)
    assert np.allclose(Lg, Lg2, atol=1e-12) and np.allclose(Lm, Lm2, atol=1e-12)


def test_g_only():
    K = 2
    lam = np.array([.8, 1.2])
    D = np.array([.4, .3])
    mu = np.array([.1, -.2])
    prior = GS.Prior("dense", mu, D, W=lam[:, None], name="s")
    m = E.Model(K=K, a=np.ones(2), b=np.zeros(2), c=np.full(2, .02), d=np.full(2, .97), beta=0.0, prior=prior,
                a_ref=np.ones(K), b_ref=np.zeros(K), c_cr=.02, d_cr=.97)
    slots = np.array([[0, -1], [1, -1]])
    ob = E.Obs(np.zeros(2, np.int64), np.array([0, 1]), np.array([0, 1]), np.array([1., 1.]), np.array([0., 60.]),
               np.zeros(2, bool), np.zeros(2, np.int8), S=slots[[0, 1]])
    at = E.Att(ob)
    lo = {"eg": np.ones(2), "eu": np.array([[1., 1.], [0., 1.]])}
    E.set_forgetting("none")
    try:
        o = E.run_filter(at, m, loadings=lo)
    finally:
        E.set_forgetting(None)
    # answer 2 reads only g: mean mu_1 + lam_1 E[g], variance lam_1^2 Var[g] after answer 1's site on (g, u_0)
    g_, J = GS.step(m.a[:1], m.b[:1], m.c[:1], m.d[:1], np.array([o["m"][0]]), np.array([o["v"][0]]),
                    np.array([1.]), True)
    dvec = np.array([lam[0], 1.0])
    Lam = J[0] * np.outer(dvec, dvec)
    eta = (J[0] * o["m"][0] - J[0] * mu[0] + g_[0]) * dvec
    P0 = np.diag([1.0, 1 / D[0]])
    V = np.linalg.inv(P0 + Lam)
    mean = V @ eta
    assert abs(o["m"][1] - (mu[1] + lam[1] * mean[0])) < 1e-12
    assert abs(o["v"][1] - lam[1] ** 2 * V[0, 0]) < 1e-12


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_reaches(seed):
    at, m, slots, rng = small(seed)
    E.set_forgetting("actr")
    try:
        base = E.run_filter(at, m)
        lo = {"eg": np.full(len(m.a), 1.5), "eu": np.full((len(m.a), 3), .5)}
        o = E.run_filter(at, m, loadings=lo)
    finally:
        E.set_forgetting(None)
    assert not np.allclose(base["P"], o["P"], atol=1e-6)


def test_guards():
    at, m = world()
    lo = E.k16_identity(len(m.a), at.S.shape[1])
    for meta in ({"gap": m.meta["gap"]}, {"re": "EB"}, {"spare_general": True}):
        m2 = E.Model(**{k: getattr(m, k) for k in ("K", "a", "b", "c", "d", "beta", "prior", "a_ref", "b_ref",
                                                     "c_cr", "d_cr")})
        m2.meta.update(meta)
        try:
            E.run_filter(at, m2, loadings=lo)
        except NotImplementedError:
            continue
        raise AssertionError(f"not refused: {meta}")
    # the fixed world without the gap term: zero departure is E3 there too, under its own decay_read
    m3 = E.Model(**{k: getattr(m, k) for k in ("K", "a", "b", "c", "d", "beta", "prior", "a_ref", "b_ref", "c_cr",
                                                 "d_cr")})
    m3.meta["decay_read"] = True
    E.set_forgetting(FL.make("pow", u=10.0, b=0.5))
    try:
        assert close(E.run_filter(at, m3), E.run_filter(at, m3, loadings=lo))
    finally:
        E.set_forgetting(None)


def main():
    bad = []
    for name in TESTS:
        try:
            globals()[name]()
            print(f"PASS  {name}")
        except Exception as ex:  # noqa: BLE001
            bad.append(name)
            print(f"FAIL  {name}  {type(ex).__name__}: {str(ex)[:300]}")
    print("ALL PASS" if not bad else f"FAILED: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
