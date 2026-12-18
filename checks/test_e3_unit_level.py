#!/usr/bin/env python3
"""E3's unit level in the flat form, an option off by default (calibrate(units=...); estimator.unit_level,
units_obs, units_item_comp, module_posterior).

    python3 checks/test_e3_unit_level.py          # exit 1 if any test fails

The invariants stated with the option, as property tests (Hypothesis draws the world: modules, items with one to
three module tags, learners, answers, the unit labels):

  OFF        calibrate with units None adds no key and returns the model it returned before the option, bit for bit
             (items, prior, reference, BKT, Elo)
  FLAT1      FLAT with one unit per module is the module model: with the units a relabelling of the modules, calibrate
             gives the same items and the relabelled prior (1e-9), the filter the same forecasts (1e-9), and
             module_posterior each module's own posterior; with the identity labelling, bit for bit
  AGG        module_posterior is the exact Gaussian law of the mean of a module's units: against the joint posterior
             built by brute force (prior covariance W W^T + D, site precision Q and linear term Sv), 1e-9
  TAGS       units_obs re-tags every answer with its item's units, keeping every other column; units_item_comp gives
             single-unit items their unit and composites -1
  REACHES    two units under one module move the forecasts away from the module model's
  GUARDS     unit_level refuses unit ids out of range, an untagged item, a unit listed twice and a unit with no module
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import e3_core as GS  # noqa: E402
import estimator as E  # noqa: E402

SET = dict(max_examples=12, deadline=None, suppress_health_check=[HealthCheck.too_slow])
TESTS = ["test_off", "test_flat1", "test_agg", "test_tags", "test_reaches", "test_guards"]
Q = lambda *a: None  # noqa: E731


def world(seed, K=3, I=12, NL=40, multi=True, split=None):
    """Answers from a module-grain E3-like world; item modules (I, 2). split: a module whose items alternate between
    two true units with independent states (for REACHES)."""
    rng = np.random.default_rng(seed)
    mods = np.full((I, 2), -1, np.int64)
    for i in range(I):
        mods[i, 0] = i % K
        if multi and i >= I - 3 and K > 1:
            mods[i, 1] = (i + 1) % K
    lam, D, mu = rng.uniform(.5, 1, K + 1), rng.uniform(.2, .5, K + 1), rng.normal(0, .3, K + 1)
    a, b = rng.uniform(.7, 1.5, I), rng.normal(0, .8, I)
    true = mods.copy()
    if split is not None:
        sel = np.flatnonzero(mods[:, 0] == split)[1::2]
        true[sel, 0] = K
    L, It, Y, T = [], [], [], []
    for l in range(NL):
        g = rng.normal()
        u = rng.normal(0, 1, K + 1) * np.sqrt(D)
        n = int(rng.integers(30, 50))
        for i, t in zip(rng.integers(0, I, n), np.sort(rng.uniform(0, 40, n))):
            S = true[i][true[i] >= 0]
            s = (mu[S] + lam[S] * g + u[S]).mean()
            p = .02 + .95 / (1 + np.exp(-a[i] * (s - b[i])))
            L.append(l), It.append(i), Y.append(float(rng.random() < p)), T.append(t * E.DAY)
    It = np.array(It, np.int64)
    S = mods[It]
    if not (S[:, 1] >= 0).any():
        S = S[:, :1]
    ob = E.Obs(np.array(L, np.int64), It, S[:, 0].copy(), np.array(Y), np.array(T), np.zeros(len(It), bool),
               np.zeros(len(It), np.int8), S=S)
    item_comp = np.where((mods >= 0).sum(1) == 1, mods[:, 0], -1)
    return ob, mods, item_comp, K, I, rng


def cal(ob, item_comp, K, I, **kw):
    E.set_forgetting(None)
    return E.calibrate(ob, item_comp, np.zeros(I, bool), K, log=Q, **{**E.E3_EARLIER, **kw})


def test_off():
    ob, mods, item_comp, K, I, _ = world(5)
    m0 = cal(ob, item_comp, K, I)
    m1 = cal(ob, item_comp, K, I, units=None)
    assert "unit_level" not in m1.meta and m0.meta.keys() == m1.meta.keys()
    for f in ("a", "b", "c", "d", "a_ref", "b_ref", "bkt"):
        assert np.array_equal(getattr(m0, f), getattr(m1, f)), f
    assert m0.beta == m1.beta and m0.elo_c == m1.elo_c
    assert np.array_equal(m0.prior.W, m1.prior.W) and np.array_equal(m0.prior.D, m1.prior.D)


@given(seed=st.integers(0, 10 ** 6), K=st.integers(2, 4), multi=st.booleans(), ident=st.booleans())
@settings(**SET)
def test_flat1(seed, K, multi, ident):
    ob, mods, item_comp, K, I, rng = world(seed, K=K, multi=multi)
    perm = np.arange(K) if ident else rng.permutation(K)        # module k is unit perm[k]
    item_units = np.where(mods >= 0, perm[np.maximum(mods, 0)], -1)
    unit_module = np.argsort(perm)
    U = E.unit_level(item_units, unit_module)
    mM = cal(ob, item_comp, K, I)
    mU = cal(ob, item_comp, K, I, units=U)
    tol = 0.0 if ident else 1e-9
    for f in ("a", "b", "c", "d"):
        assert np.allclose(getattr(mM, f), getattr(mU, f), rtol=0, atol=tol), (f, np.abs(getattr(mM, f)
                                                                                         - getattr(mU, f)).max())
    assert abs(mM.beta - mU.beta) <= tol
    assert np.allclose(mM.prior.mu, mU.prior.mu[perm], atol=tol) and np.allclose(mM.prior.D, mU.prior.D[perm], atol=tol)
    assert np.allclose(mM.prior.W, mU.prior.W[perm], atol=tol)
    E.set_forgetting("actr")
    try:
        oM = E.run_filter(E.Att(ob), mM)
        oU = E.run_filter(E.Att(E.units_obs(ob, U)), mU)
    finally:
        E.set_forgetting(None)
    for k in ("P", "m", "v", "J"):
        assert np.allclose(oM[k], oU[k], rtol=0, atol=tol), (k, np.abs(oM[k] - oU[k]).max())
    # module reads from the unit posterior equal the module model's posterior, per module
    Qm = rng.uniform(0, 3, (5, K))
    Sm = rng.normal(0, 1, (5, K))
    pM = E.posterior(mM.prior, Qm, Sm)
    pU = E.posterior(mU.prior, Qm[:, unit_module], Sm[:, unit_module])
    agg = E.module_posterior(pU, U)
    assert np.allclose(agg["m"], pM["m"], atol=max(tol, 1e-12)) and np.allclose(agg["v"], pM["v"], atol=max(tol, 1e-12))


@given(seed=st.integers(0, 10 ** 6), KU=st.integers(2, 8), KM=st.integers(1, 4))
@settings(**dict(SET, max_examples=60))
def test_agg(seed, KU, KM):
    rng = np.random.default_rng(seed)
    um = np.r_[np.arange(min(KM, KU)), rng.integers(0, KM, max(0, KU - KM))][:KU]
    U = E.unit_level(np.arange(KU).reshape(-1, 1), um)
    pr = GS.Prior("dense", rng.normal(0, .5, KU), rng.uniform(.1, 1, KU), W=rng.uniform(-.5, 1.5, (KU, 1)), name="r")
    n = 4
    Qx = rng.uniform(0, 4, (n, KU)) * (rng.random((n, KU)) < .7)
    Sx = rng.normal(0, 2, (n, KU)) * (Qx > 0)
    agg = E.module_posterior(E.posterior(pr, Qx, Sx), U)
    Sig = pr.W @ pr.W.T + np.diag(pr.D)
    Si = np.linalg.inv(Sig)
    for r in range(n):
        C = np.linalg.inv(Si + np.diag(Qx[r]))
        mean = C @ (Si @ pr.mu + Sx[r])
        for M in range(U["K_modules"]):
            w = (um == M).astype(float)
            if w.sum() == 0:
                assert np.isnan(agg["m"][r, M])
                continue
            w /= w.sum()
            assert abs(agg["m"][r, M] - w @ mean) < 1e-9 and abs(agg["v"][r, M] - w @ C @ w) < 1e-9


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_tags(seed):
    ob, mods, item_comp, K, I, rng = world(seed, multi=True)
    KU = 2 * K
    iu = np.full((I, 3), -1, np.int64)
    for i in range(I):
        ns = int(rng.integers(1, 4))
        iu[i, :ns] = rng.choice(KU, ns, replace=False)
    U = E.unit_level(iu, np.arange(KU) % K)
    o = E.units_obs(ob, U)
    assert np.array_equal(o.S, iu[ob.i]) and np.array_equal(o.k, iu[ob.i, 0])
    for f in ("l", "i", "y", "t", "mc", "help"):
        assert np.array_equal(getattr(o, f), getattr(ob, f))
    ic = E.units_item_comp(U)
    single = (iu >= 0).sum(1) == 1
    assert np.array_equal(ic[single], iu[single, 0]) and (ic[~single] == -1).all()
    assert U["K"] == KU and U["K_modules"] == K


def test_reaches():
    ob, mods, item_comp, K, I, _ = world(7, K=2, I=16, NL=80, multi=False, split=0)
    iu = mods[:, :1].copy()
    sel = np.flatnonzero(mods[:, 0] == 0)[1::2]
    iu[sel, 0] = K                                             # module 0's alternate items: a second unit
    U = E.unit_level(iu, np.r_[np.arange(K), 0])
    mM = cal(ob, item_comp, K, I)
    mU = cal(ob, item_comp, K, I, units=U)
    assert mU.K == K + 1 and mU.meta["unit_level"]["form"] == "flat"
    E.set_forgetting("actr")
    try:
        oM = E.run_filter(E.Att(ob), mM)
        oU = E.run_filter(E.Att(E.units_obs(ob, U)), mU)
    finally:
        E.set_forgetting(None)
    assert not np.allclose(oM["P"], oU["P"], atol=1e-6)


def test_guards():
    bad = [(np.array([[0], [3]]), np.array([0, 0, 1])),            # unit 3 out of range
           (np.array([[0, -1], [-1, -1]]), np.array([0])),         # an untagged item
           (np.array([[0, 0]]), np.array([0])),                    # a unit listed twice
           (np.array([[0], [1]]), np.array([0, -1]))]              # a unit with no module
    for iu, um in bad:
        try:
            E.unit_level(iu, um)
        except ValueError:
            continue
        raise AssertionError(f"accepted {iu.tolist()} {um.tolist()}")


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
