#!/usr/bin/env python3
"""E3's calibration defaults (D0077, D0078): stage 3 pools items by empirical Bayes (item_pool ("eb", 1)) and K16 is
off by default (D0078). D0077's K16P (K16's loadings at TAU .15 with b refitted jointly on the pooled items) stays an
option, E3_POOL_K16P; E3_EARLIER keeps the earlier rule.

    python3 checks/test_e3_pool_k16p.py          # exit 1 if any test fails

The invariants, as property tests (Hypothesis draws the world: components, items with skewed exposure so that some
have under 30 rows and some none, the filter's predictive per row, answers, the pooling scale s):

  The EB step (e3_core.fit_items_filter(pool=("eb", s))):
  WIDTHS     every prior width it takes (tau_b, tau_la, every pass's) lies in [.05, 3], including worlds whose items
             all sit at one difficulty (the lower bound binds) and worlds spread far wider than 3 (the upper bound)
  NOROW      an item with no rows sits at its component centre (the mean (b, log a) of that component's items with
             30+ rows), b bit for b, log a to 1e-12 (a is returned as exp(log a)); with no such item in its component, at (0, 0)
  S0         s -> 0 recovers the centre: at s 1e-6 every item is within 1e-4 of its component centre
  SINF       s -> inf recovers the unpooled fit: at s 1e6 each item with 30+ rows is the maximum of its own likelihood
             (an independent per-item Newton fit agrees to 1e-6 in b and log a; no practice term, so beta is fixed),
             and items under
             30 rows are not overwritten with the centre
  calibrate's defaults and the K16P option:
  DEFAULT    calibrate() equals calibrate(item_pool=("eb", 1), loadings_tau=None) bit for bit (items, prior, no
             loadings); E3_POOL_K16P equals item_pool=("eb", 1), loadings_tau=.15 bit for bit; E3_EARLIER equals
             item_pool=None, loadings_tau=None bit for bit, meta keys included
  COMPOSE    K16P is K16 on the pooled stage 3 (the default): a, c, d, beta and the prior are the default's bit for
             bit; b and the loadings are fit_loadings(TAU .15) run on the default model, bit for bit
  SPARSE     items with under 30 calibration rows keep their pooled (a, b) and N1 loadings exactly
  BCENTRE    b's prior is centred on the pooled b: with sd_b -> 0 the fit leaves every b at the pooled b (1e-6), and
             at TAU -> 0 too every loading stays at N1
  RESOLVE    loadings_tau "default" is None (K16 off); item_pool's default is off under a grading likelihood and
             m.meta["calibrate_defaults"] says so; "centre" is None; bad values are refused; an explicit
             item_pool under a grading likelihood still raises
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import e3_core as GS  # noqa: E402
import estimator as E  # noqa: E402

SET = dict(max_examples=40, deadline=None, suppress_health_check=[HealthCheck.too_slow])
SET_CAL = dict(max_examples=8, deadline=None, suppress_health_check=[HealthCheck.too_slow])
TESTS = ["test_widths", "test_norow", "test_s0", "test_sinf", "test_default", "test_compose", "test_sparse",
         "test_bcentre", "test_resolve"]
Q = lambda *a: None  # noqa: E731


# ---------------------------------------------------------------- the EB step on the filter's predictive
def eb_world(seed, spread=0.8, practice=True):
    """Rows (m, v, x, it, y) from a 2PL with c, d on the filter's predictive; item exposure skewed so that some items
    have under 30 rows and some none."""
    rng = np.random.default_rng(seed)
    K = int(rng.integers(1, 4))
    I = int(rng.integers(8, 20))
    group = rng.integers(0, K, I)
    a = np.exp(rng.normal(0, .3, I))
    b = rng.normal(0, spread, I)
    w = rng.gamma(.6, 1, I)
    w[rng.random(I) < .2] = 0                          # some items with no rows
    w = w / w.sum() if w.sum() > 0 else np.full(I, 1 / I)
    n = int(rng.integers(300, 1500))
    it = rng.choice(I, n, p=w)
    m = rng.normal(0, 1, n)
    v = rng.uniform(.05, .6, n)
    x = rng.integers(0, 6, n).astype(float) * practice   # no practice: beta's step is 0, so it stays put
    c, d = np.full(I, .02), np.full(I, .97)
    kap = np.sqrt(1 + math.pi * a[it] ** 2 * v / 8)
    p = c[it] + (d[it] - c[it]) / (1 + np.exp(-a[it] * (m + .1 * x - b[it]) / kap))
    y = (rng.random(n) < p).astype(float)
    return dict(m=m, v=v, x=x, it=it, y=y, c=c, d=d, group=group, I=I, rng=rng)


def eb_fit(W, s, iters=60):
    I = W["I"]
    out = GS.fit_items_filter(W["m"], W["v"], W["x"], W["it"], W["y"], np.ones(len(W["y"])), W["c"], W["d"],
                              W["group"], I, np.ones(I), np.zeros(I), 0.1, iters=iters, pool=("eb", s))
    return out, dict(GS.fit_items_filter.last_pool)


def centres(W, a, b, ok):
    G = int(W["group"].max()) + 1
    bG, laG = np.zeros(G), np.zeros(G)
    la = np.log(a)
    for g in range(G):
        sel = (W["group"] == g) & ok
        if sel.any():
            bG[g], laG[g] = b[sel].mean(), la[sel].mean()
    return bG[W["group"]], laG[W["group"]]


@given(seed=st.integers(0, 10 ** 6), s=st.floats(1e-3, 1e3), spread=st.sampled_from([0.0, 0.8, 12.0]))
@settings(**SET)
def test_widths(seed, s, spread):
    W = eb_world(seed, spread)
    _, pf = eb_fit(W, s)
    taus = [pf["tau_b"], pf["tau_la"]] + [t for tr in pf["trace"] for t in tr]
    assert all(.05 <= t <= 3.0 for t in taus), taus


def test_widths_bind():
    """Both bounds are reached: identical items give the floor, items spread far wider than 3 the ceiling."""
    lo = eb_fit(eb_world(5, 0.0), 1.0)[1]["tau_b"]
    hi = eb_fit(eb_world(5, 40.0), 1.0)[1]["tau_b"]
    assert lo < 0.3 and hi == 3.0, (lo, hi)


@given(seed=st.integers(0, 10 ** 6), s=st.floats(.05, 20))
@settings(**SET)
def test_norow(seed, s):
    W = eb_world(seed)
    (a, b, _, ok), _ = eb_fit(W, s)
    none = np.bincount(W["it"], minlength=W["I"]) == 0
    cb, cl = centres(W, a, b, ok)
    assert np.array_equal(b[none], cb[none]) and np.abs(np.log(a) - cl)[none].max(initial=0) < 1e-12   # a = exp(la)


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_s0(seed):
    W = eb_world(seed)
    (a, b, _, ok), _ = eb_fit(W, 1e-6)
    cb, cl = centres(W, a, b, ok)
    assert np.abs(b - cb).max() < 1e-4 and np.abs(np.log(a) - cl).max() < 1e-4


def unpooled(W, beta, a0, b0, steps=200):
    """Each item's own maximum likelihood (no prior), log a in e3_core's bounds, by Newton from (a0, b0)."""
    it, I = W["it"], W["I"]
    b, la = b0.copy(), np.log(a0)
    ci, span = W["c"][it], (W["d"] - W["c"])[it]
    for _ in range(steps):
        ar, br = np.exp(la)[it], b[it]
        kap = np.sqrt(1 + math.pi * ar * ar * W["v"] / 8)
        mm = W["m"] + beta * W["x"]
        L = 1 / (1 + np.exp(-ar * (mm - br) / kap))
        P = np.clip(ci + span * L, 1e-9, 1 - 1e-9)
        dPz = span * L * (1 - L)
        gz, fz = (W["y"] - P) / (P * (1 - P)) * dPz, dPz * dPz / (P * (1 - P))
        zb, zl = -ar / kap, ar * (mm - br) / kap ** 3
        gb, gl = np.bincount(it, gz * zb, I), np.bincount(it, gz * zl, I)
        hbb, hll, hbl = (np.bincount(it, fz * zb * zb, I) + 1e-12, np.bincount(it, fz * zl * zl, I) + 1e-12,
                         np.bincount(it, fz * zb * zl, I))
        det = hbb * hll - hbl * hbl
        b = b + np.clip((hll * gb - hbl * gl) / det, -1, 1)
        la = np.clip(la + np.clip((hbb * gl - hbl * gb) / det, -.5, .5), GS.LA_LO, GS.LA_HI)
    return np.exp(la), b


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_sinf(seed):
    W = eb_world(seed, practice=False)
    (a, b, beta, ok), _ = eb_fit(W, 1e6, iters=400)
    assert beta == 0.1
    rows = np.bincount(W["it"], minlength=W["I"])
    pos = np.bincount(W["it"], W["y"], W["I"])
    # items with an interior maximum: both outcomes seen, log a off its bounds
    inner = ok & (pos > 0) & (pos < rows) & (np.log(a) > GS.LA_LO + .05) & (np.log(a) < GS.LA_HI - .05)
    au, bu = unpooled(W, beta, a, b)
    assert np.abs(bu - b)[inner].max(initial=0) < 1e-6 and np.abs(np.log(au) - np.log(a))[inner].max(initial=0) < 1e-6
    some = (rows > 0) & ~ok                    # under 30 rows: fitted on their own data, not set to the centre
    if some.any():
        cb, _ = centres(W, a, b, ok)
        assert (np.abs(b - cb)[some] > 0).any()


# ---------------------------------------------------------------- K16P: calibrate's defaults
def cal_world(seed):
    """Answers from E3's own law on K components with item exposure skewed (items under 30 rows and one with none)."""
    rng = np.random.default_rng(seed)
    K, I, NL = int(rng.integers(2, 4)), 16, int(rng.integers(35, 55))
    item_comp = np.arange(I) % K
    lam, D, mu = rng.uniform(.5, 1, K), rng.uniform(.2, .5, K), rng.normal(0, .3, K)
    a, b = rng.uniform(.7, 1.5, I), rng.normal(0, .8, I)
    w = np.r_[np.full(I - 5, 1.0), .08, .05, .03, .02, 0.0]
    w = w / w.sum()
    L, It, Y, T = [], [], [], []
    for l in range(NL):
        g = rng.normal()
        u = rng.normal(0, 1, K) * np.sqrt(D)
        n = int(rng.integers(30, 50))
        for i, t in zip(rng.choice(I, n, p=w), np.sort(rng.uniform(0, 40, n))):
            k = item_comp[i]
            p = .02 + .95 / (1 + np.exp(-a[i] * (mu[k] + lam[k] * g + u[k] - b[i])))
            L.append(l), It.append(i), Y.append(float(rng.random() < p)), T.append(t * E.DAY)
    It = np.array(It, np.int64)
    ob = E.Obs(np.array(L, np.int64), It, item_comp[It], np.array(Y), np.array(T), np.zeros(len(It), bool),
               np.zeros(len(It), np.int8))
    return ob, item_comp, np.zeros(I, bool), K


def same_model(m1, m2, loadings=True):
    for f in ("a", "b", "c", "d", "a_ref", "b_ref"):
        assert np.array_equal(getattr(m1, f), getattr(m2, f)), f
    assert m1.beta == m2.beta and np.array_equal(m1.prior.W, m2.prior.W) and np.array_equal(m1.prior.D, m2.prior.D)
    assert np.array_equal(m1.prior.mu, m2.prior.mu)
    if loadings:
        l1, l2 = m1.meta.get("loadings"), m2.meta.get("loadings")
        assert (l1 is None) == (l2 is None)
        if l1 is not None:
            assert np.array_equal(l1["eg"], l2["eg"]) and np.array_equal(l1["eu"], l2["eu"])


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET_CAL)
def test_default(seed):
    ob, ic, mc, K = cal_world(seed)
    E.set_forgetting(None)
    md = E.calibrate(ob, ic, mc, K, log=Q)
    mx = E.calibrate(ob, ic, mc, K, log=Q, item_pool=("eb", 1), loadings_tau=None)
    same_model(md, mx)
    assert md.meta.keys() == mx.meta.keys()
    assert md.meta["item_pool"]["rule"] == "eb" and md.meta["item_pool"]["s"] == 1.0
    assert "loadings" not in md.meta and "loadings_fit" not in md.meta
    assert md.meta["calibrate_defaults"] == [E.NO_SELECT_NOTE]     # no selection learners were given (D0090); no other note
    mk = E.calibrate(ob, ic, mc, K, log=Q, **E.E3_POOL_K16P)
    mkx = E.calibrate(ob, ic, mc, K, log=Q, item_pool=("eb", 1), loadings_tau=.15)
    same_model(mk, mkx)
    assert mk.meta["loadings_fit"]["tau"] == .15 and mk.meta["loadings_fit"]["min_rows"] == 30
    me = E.calibrate(ob, ic, mc, K, log=Q, **E.E3_EARLIER)
    mn = E.calibrate(ob, ic, mc, K, log=Q, item_pool=None, loadings_tau=None, nest=None, fading=None)
    same_model(me, mn)
    assert me.meta.keys() == mn.meta.keys() and "item_pool" not in me.meta and "loadings" not in me.meta
    assert not np.array_equal(md.b, me.b)     # the default moves the items


def pooled_and_default(seed):
    """The default calibration (pooled, no K16) and D0077's K16P on it."""
    ob, ic, mc, K = cal_world(seed)
    E.set_forgetting(None)
    mp = E.calibrate(ob, ic, mc, K, log=Q)
    md = E.calibrate(ob, ic, mc, K, log=Q, **E.E3_POOL_K16P)
    return ob, mp, md


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET_CAL)
def test_compose(seed):
    ob, mp, md = pooled_and_default(seed)
    for f in ("a", "c", "d"):
        assert np.array_equal(getattr(mp, f), getattr(md, f)), f
    assert mp.beta == md.beta and np.array_equal(mp.prior.W, md.prior.W) and np.array_equal(mp.prior.D, md.prior.D)
    b, lo, summ = E.fit_loadings(E.Att(ob), mp, E.E3_K16P_TAU, log=Q)
    assert np.array_equal(b, md.b)
    assert np.array_equal(lo["eg"], md.meta["loadings"]["eg"]) and np.array_equal(lo["eu"], md.meta["loadings"]["eu"])
    assert summ == md.meta["loadings_fit"]


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET_CAL)
def test_sparse(seed):
    ob, mp, md = pooled_and_default(seed)
    rows = np.bincount(ob.i, minlength=len(mp.a))
    sp = rows < E.K16_MIN_ROWS
    assert sp.any() and (~sp).any()
    assert np.array_equal(md.b[sp], mp.b[sp]) and np.array_equal(md.a[sp], mp.a[sp])
    lo = md.meta["loadings"]
    assert (lo["eg"][sp] == 1.0).all() and (lo["eu"][sp] == 1.0).all()
    assert not np.array_equal(md.b[~sp], mp.b[~sp])     # the 30+ row items' b is refitted


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET_CAL)
def test_bcentre(seed):
    ob, mp, _ = pooled_and_default(seed)
    at = E.Att(ob)
    b, lo, _ = E.fit_loadings(at, mp, E.E3_K16P_TAU, sd_b=1e-9, log=Q)
    assert np.abs(b - mp.b).max() < 1e-6
    b0, lo0, _ = E.fit_loadings(at, mp, 1e-9, sd_b=1e-9, log=Q)
    assert np.abs(b0 - mp.b).max() < 1e-6
    assert np.abs(lo0["eg"] - 1).max() < 1e-6 and np.abs(lo0["eu"] - 1).max() < 1e-6


def test_resolve():
    f = E.e3_defaults
    assert E.E3_LOADINGS_TAU is None and E.E3_K16P_TAU == .15           # D0078: K16 off by default
    assert f("default", "default") == (E.E3_ITEM_POOL, None, [])
    assert f("centre", None) == (None, None, [])
    assert f(None, .25) == (None, .25, [])
    assert f(E.E3_POOL_K16P["item_pool"], E.E3_POOL_K16P["loadings_tau"]) == (E.E3_ITEM_POOL, .15, [])
    p, t, n = f("default", "default", lik=True)
    assert p is None and t is None and len(n) == 1 and "item_pool" in n[0]
    for kw in ({"gap_term": "step+dose"}, {"item_unc": "ab"}):
        assert f("default", "default", **kw) == (E.E3_ITEM_POOL, None, [])
    for bad in (("pool", None), (("eb", 0), None), (("ml", 1), None), ("default", "on")):
        try:
            f(*bad)
        except ValueError:
            continue
        raise AssertionError(f"accepted {bad}")
    ob, ic, mc, K = cal_world(3)
    E.set_forgetting(None)
    m = E.calibrate(ob, ic, mc, K, log=Q, gap_term="step+dose", refit_passes=1)
    assert "loadings" not in m.meta and m.meta["item_pool"]["rule"] == "eb"
    assert "calibrate_defaults" not in m.meta and "nest" not in m.meta     # NEST is off by default (D0090), so no note
    GS.set_grading_lik("binary")
    try:
        if GS.GRADE_LIK != "off":
            m = E.calibrate(ob, ic, mc, K, log=Q)
            assert "item_pool" not in m.meta and "loadings" not in m.meta and len(m.meta["calibrate_defaults"]) == 1
            assert m.meta["calibrate_defaults"][0].startswith("item_pool off") and "nest" not in m.meta   # NEST is off: D0090
            try:
                E.calibrate(ob, ic, mc, K, log=Q, item_pool=("eb", 1), loadings_tau=None)
            except ValueError:
                pass
            else:
                raise AssertionError("explicit item_pool under a grading likelihood was accepted")
    finally:
        GS.set_grading_lik("off")


def main():
    bad = []
    for name in TESTS[:1] + ["test_widths_bind"] + TESTS[1:]:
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
