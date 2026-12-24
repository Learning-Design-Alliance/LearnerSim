#!/usr/bin/env python3
"""E3's graph prior and K16's loading fit, two options off by default (estimator.graph_prior, run_filter_graph,
run_filter_rank, fit_loadings; calibrate(graph=..., loadings_tau=...)).

    python3 checks/test_e3_graph_prior.py          # exit 1 if any test fails

The invariants stated with the options, as property tests (Hypothesis draws the world: components, items with one to
three component slots, learners, answers, prior, items, a graph, forgetting law, lazy or decay_read):

  OFF        graph None, absent from m.meta, and m.meta["graph"] None give run_filter's outputs byte for byte (with
             and without loadings); calibrate with both options None adds neither key, and with graph alone its
             items and prior are those of the default calibration, bit for bit
  W0         rank 1 + R at w 0 is E3: P, m, v and J equal run_filter's to 1e-9, and with loadings
             run_filter_loadings's, lazy and decay_read, under ACT-R, pow and no forgetting; a graph whose kernel rows
             are all 0 is E3 at any w
  PRIOR      the graph prior keeps every marginal variance, sets corr(u_j, u_k) = w <B_j, B_k>, and is positive
             semi-definite (D' >= 0) for w in [0, 1]
  KERNEL     band_kernel's rows are unit length or 0 (0 for a component with no edge), its columns orthonormal
             before row normalisation are eigenvectors of the normalised Laplacian with eigenvalue above 0
  ROTATION   rotating the graph factors (B -> B Q, Q orthogonal) leaves every forecast unchanged (1e-9)
  FIRST      a learner's first answer reads the prior exactly: m = mean mu over its slots, v = (sum gam)^2
             + |sum nu_k W~_k|^2 + sum nu_k^2 D'_k
  MOMENTS    the recorded moments reproduce m and v (1e-9): m = sum mu/nS + eg lambda-bar E g + sum eu E c / nS,
             v = w^T Cv w
  SCORE      the item fit's score (k16_rows: sum gz X) is the gradient of the log likelihood at fixed moments
             (central differences, 1e-5 relative)
  TAU0       the fit at TAU -> 0 keeps N1 (every multiplier within 1e-6 of 1); items under min_rows keep (b, 1, 1),
             padded slots stay 1
  REACHES    w > 0 moves the forecasts; a fit at TAU .25 moves the loadings
  GUARDS     the rank-r filter refuses the gap term, random effects, spare_general and item variances; graph_prior
             refuses w outside [0, 1] and kernel rows longer than 1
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
import estimator as E  # noqa: E402
from test_e3_loadings import close, law_of, small  # noqa: E402
from test_e3_re import world  # noqa: E402

SET = dict(max_examples=40, deadline=None, suppress_health_check=[HealthCheck.too_slow])
OUT = ("P", "m", "v", "J")
TESTS = ["test_off", "test_w0", "test_prior", "test_kernel", "test_rotation", "test_first", "test_moments",
         "test_score", "test_tau0", "test_reaches", "test_guards", "test_calibrate"]


def graph(K, rng, R=None):
    """A random symmetric graph on K components (some may be isolated) and its band kernel."""
    A = np.triu((rng.random((K, K)) < .5).astype(float), 1)
    A = A + A.T
    R = max(1, K - 1) if R is None else R
    return A, E.band_kernel(A, R)


def lo_random(m, rng, sm=3):
    return {"eg": np.exp(rng.normal(0, .4, len(m.a))), "eu": np.exp(rng.normal(0, .4, (len(m.a), sm)))}


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_off(seed):
    at, m, slots, rng = small(seed)
    E.set_forgetting("actr")
    try:
        base = E.run_filter(at, m)
        m.meta["graph"] = None
        o = E.run_filter(at, m, graph=None)
        assert all(np.array_equal(base[k], o[k]) for k in OUT) and "rank" not in o
        assert np.array_equal(base["hist"]["q"], o["hist"]["q"]) and np.array_equal(base["hist"]["s"], o["hist"]["s"])
        lo = lo_random(m, rng)
        b1 = E.run_filter_loadings(at, m, lo)
        o1 = E.run_filter(at, m, loadings=lo, graph=None)
        assert all(np.array_equal(b1[k], o1[k]) for k in OUT)
    finally:
        E.set_forgetting(None)


@given(seed=st.integers(0, 10 ** 6), law=st.sampled_from(["actr", "pow", "none"]), dr=st.booleans(),
       multi=st.booleans(), w=st.floats(0.05, 1.0))
@settings(**SET)
def test_w0(seed, law, dr, multi, w):
    at, m, slots, rng = small(seed, multi)
    _, B = graph(m.K, rng)
    lo = lo_random(m, rng)
    E.set_forgetting(law_of(law))
    try:
        base = E.run_filter(at, m, decay_read=dr)
        g0 = E.run_filter(at, m, decay_read=dr, graph={"B": B, "w": 0.0})
        assert close(base, g0), max(np.abs(base[k] - g0[k]).max() for k in OUT)
        z = E.run_filter(at, m, decay_read=dr, graph={"B": np.zeros_like(B), "w": w})
        assert close(base, z)
        bl = E.run_filter_loadings(at, m, lo, decay_read=dr)
        gl = E.run_filter(at, m, decay_read=dr, graph={"B": B, "w": 0.0}, loadings=lo)
        assert close(bl, gl), max(np.abs(bl[k] - gl[k]).max() for k in OUT)
    finally:
        E.set_forgetting(None)


@given(seed=st.integers(0, 10 ** 6), w=st.floats(0.0, 1.0))
@settings(**SET)
def test_prior(seed, w):
    _, m, _, rng = small(seed)
    K = m.K
    _, B = graph(K, rng)
    pg = E.graph_prior(m.prior, B, w)
    assert (pg.D >= -1e-15).all()
    assert np.allclose(pg.diag(), m.prior.diag(), rtol=0, atol=1e-12)
    U = pg.W[:, 1:] @ pg.W[:, 1:].T + np.diag(pg.D)                    # the components' own parts
    sd = np.sqrt(m.prior.D)
    corr = U / np.outer(sd, sd)
    want = w * B @ B.T
    off = ~np.eye(K, dtype=bool)
    assert np.allclose(corr[off], want[off], atol=1e-12)
    assert np.allclose(np.diag(U), m.prior.D, atol=1e-12)
    Sig = pg.W @ pg.W.T + np.diag(pg.D)
    assert np.linalg.eigvalsh(Sig).min() > -1e-10


@given(seed=st.integers(0, 10 ** 6), K=st.integers(2, 9))
@settings(**SET)
def test_kernel(seed, K):
    rng = np.random.default_rng(seed)
    A, B = graph(K, rng, R=K)
    nr = np.linalg.norm(B, axis=1)
    assert np.all((np.abs(nr - 1) < 1e-9) | (nr == 0))
    assert (nr[A.sum(1) == 0] == 0).all()
    deg = A.sum(1)
    di = np.where(deg > 0, 1 / np.sqrt(np.maximum(deg, 1e-12)), 0.0)
    L = np.eye(K) - di[:, None] * A * di[None, :]
    lam, V = np.linalg.eigh(L)
    keep = np.flatnonzero(lam > 1e-8)
    assert B.shape[1] == min(K, len(keep))
    # unnormalised columns are eigenvectors with eigenvalue above 0: B's rows are those of V[:, keep], rescaled
    Vk = V[:, keep][:, :B.shape[1]]
    vr = np.linalg.norm(Vk, axis=1)
    rows = (vr > 1e-9) & (deg > 0)
    assert np.allclose(B[rows] * vr[rows, None], Vk[rows], atol=1e-9)


@given(seed=st.integers(0, 10 ** 6), dr=st.booleans())
@settings(**SET)
def test_rotation(seed, dr):
    at, m, slots, rng = small(seed)
    _, B = graph(m.K, rng)
    Q, _ = np.linalg.qr(rng.normal(size=(B.shape[1], B.shape[1])))
    lo = lo_random(m, rng)
    E.set_forgetting("actr")
    try:
        o1 = E.run_filter(at, m, decay_read=dr, graph={"B": B, "w": .8}, loadings=lo)
        o2 = E.run_filter(at, m, decay_read=dr, graph={"B": B @ Q, "w": .8}, loadings=lo)
    finally:
        E.set_forgetting(None)
    assert close(o1, o2), max(np.abs(o1[k] - o2[k]).max() for k in OUT)


@given(seed=st.integers(0, 10 ** 6), w=st.floats(0.0, 1.0))
@settings(**SET)
def test_first(seed, w):
    at, m, slots, rng = small(seed)
    _, B = graph(m.K, rng)
    lo = lo_random(m, rng)
    pg = E.graph_prior(m.prior, B, w)
    E.set_forgetting("actr")
    try:
        o = E.run_filter_rank(at, m, pg, lo=lo)
    finally:
        E.set_forgetting(None)
    first = np.flatnonzero(at.step == 0)
    W = pg.W
    Wt = W[:, 1:]
    for r in first:
        S = at.S[r][at.S[r] >= 0]
        nS = len(S)
        i = at.i[r]
        gam = lo["eg"][i] * W[S, 0] / nS
        nu = lo["eu"][i][:len(S)] / nS
        v = gam.sum() ** 2 + np.sum((nu[:, None] * Wt[S]).sum(0) ** 2) + np.sum(nu ** 2 * pg.D[S])
        assert abs(o["m"][r] - pg.mu[S].mean()) < 1e-12
        assert abs(o["v"][r] - v) < 1e-12


@given(seed=st.integers(0, 10 ** 6), dr=st.booleans())
@settings(**SET)
def test_moments(seed, dr):
    at, m, slots, rng = small(seed)
    _, B = graph(m.K, rng)
    lo = lo_random(m, rng)
    pg = E.graph_prior(m.prior, B, .7)
    E.set_forgetting("actr")
    try:
        o = E.run_filter_rank(at, m, pg, lo=lo, decay_read=dr, record=True)
    finally:
        E.set_forgetting(None)
    M = at.M
    nS = at.nS.astype(float)
    Sc = np.where(M, at.S, 0)
    lbar = np.where(M, pg.W[:, 0][Sc], 0).sum(1) / nS
    eg = lo["eg"][at.i]
    eu = lo["eu"][at.i][:, :at.S.shape[1]]
    mm = np.where(M, pg.mu[Sc], 0).sum(1) / nS + eg * lbar * o["Eg"] + (eu * o["Ec"] * M).sum(1) / nS
    w = np.concatenate([(eg * lbar)[:, None], eu / nS[:, None] * M], 1)
    v = np.einsum("ni,nij,nj->n", w, o["Cv"], w)
    assert np.allclose(mm, o["m"], rtol=0, atol=1e-9) and np.allclose(v, o["v"], rtol=0, atol=1e-9)


def _ll(m, pg, mo, b, eg, eu, lbar):
    P, _, _, _ = E.k16_rows(m, pg, mo, b, eg, eu, lbar)
    y = mo["y"]
    return np.bincount(mo["item"], y * np.log(P) + (1 - y) * np.log(1 - P), len(m.a))


@given(seed=st.integers(0, 10 ** 6))
@settings(**dict(SET, max_examples=20))
def test_score(seed):
    at, m, slots, rng = small(seed)
    _, B = graph(m.K, rng)
    lo = lo_random(m, rng)
    pg = E.graph_prior(m.prior, B, .6)
    E.set_forgetting("actr")
    try:
        mo = E.k16_moments(at, m, pg, lo)
    finally:
        E.set_forgetting(None)
    sl = E.item_slot_table(at, len(m.a))
    _, _, lbar = E.k16_prior_sd(m, pg, sl, .25)
    b, eg, eu = m.b.copy(), lo["eg"].copy(), lo["eu"].copy()
    _, gz, _, X = E.k16_rows(m, pg, mo, b, eg, eu, lbar)
    I, sm = len(m.a), at.S.shape[1]
    G = np.stack([np.bincount(mo["item"], gz * X[:, j], I) for j in range(2 + sm)], 1)
    h = 1e-6
    for j in range(2 + sm):
        def shifted(s):
            b2, eg2, eu2 = b.copy(), eg.copy(), eu.copy()
            if j == 0:
                b2 = b2 + s
            elif j == 1:
                eg2 = eg2 + s
            else:
                eu2[:, j - 2] += s
            return _ll(m, pg, mo, b2, eg2, eu2, lbar)
        fd = (shifted(h) - shifted(-h)) / (2 * h)
        assert np.allclose(G[:, j], fd, rtol=1e-5, atol=1e-6), (j, np.abs(G[:, j] - fd).max())


@given(seed=st.integers(0, 10 ** 6), dr=st.booleans())
@settings(**dict(SET, max_examples=20))
def test_tau0(seed, dr):
    at, m, slots, rng = small(seed)
    _, B = graph(m.K, rng)
    E.set_forgetting("actr")
    try:
        b, lo, summ = E.fit_loadings(at, m, 1e-9, graph={"B": B, "w": .75}, min_rows=1, decay_read=dr,
                                     log=lambda *a: None)
        b2, lo2, _ = E.fit_loadings(at, m, .25, graph={"B": B, "w": .75}, min_rows=10 ** 6, decay_read=dr,
                                    log=lambda *a: None)
    finally:
        E.set_forgetting(None)
    assert np.abs(lo["eg"] - 1).max() < 1e-6 and np.abs(lo["eu"] - 1).max() < 1e-6
    sl = E.item_slot_table(at, len(m.a))
    assert (lo["eu"][sl < 0] == 1).all()
    assert np.array_equal(b2, m.b) and (lo2["eg"] == 1).all() and (lo2["eu"] == 1).all()
    assert summ["items_fitted"] == int((np.bincount(at.i, minlength=len(m.a)) >= 1).sum())


def test_reaches():
    at, m = world()
    for k in ("gap", "decay_read"):
        m.meta.pop(k)
    rng = np.random.default_rng(3)
    _, B = graph(m.K, rng)
    E.set_forgetting("actr")
    try:
        base = E.run_filter(at, m)
        o = E.run_filter(at, m, graph={"B": B, "w": .9})
        b, lo, summ = E.fit_loadings(at, m, .25, graph={"B": B, "w": .9}, min_rows=5, log=lambda *a: None)
    finally:
        E.set_forgetting(None)
    assert not np.allclose(base["P"], o["P"], atol=1e-6)
    assert np.abs(lo["eg"] - 1).max() > 1e-3 and summ["items_fitted"] > 0


def test_guards():
    at, m = world()
    lo = E.k16_identity(len(m.a), at.S.shape[1])
    _, B = graph(m.K, np.random.default_rng(1))
    for meta in ({"gap": m.meta["gap"]}, {"re": "EB"}, {"spare_general": True}):
        m2 = E.Model(**{k: getattr(m, k) for k in ("K", "a", "b", "c", "d", "beta", "prior", "a_ref", "b_ref",
                                                     "c_cr", "d_cr")})
        m2.meta.update(meta)
        for kw in ({"graph": {"B": B, "w": .5}}, {"graph": {"B": B, "w": .5}, "loadings": lo}):
            try:
                E.run_filter(at, m2, **kw)
            except NotImplementedError:
                continue
            raise AssertionError(f"not refused: {meta}")
    for bad in ({"B": B, "w": 1.2}, {"B": B, "w": -.1}, {"B": 2 * B + 1e-3, "w": .5}):
        try:
            E.graph_prior(m.prior, bad["B"], bad["w"])
        except ValueError:
            continue
        raise AssertionError("graph_prior accepted a bad input")


def test_calibrate():
    """calibrate's options: off adds no key; graph alone leaves stages 1-3 (items, prior) bit for bit as off."""
    rng = np.random.default_rng(11)
    K, I, NL = 3, 12, 40
    item_comp = np.arange(I) % K
    lam, D, mu = rng.uniform(.5, 1, K), rng.uniform(.2, .5, K), rng.normal(0, .3, K)
    a, b = rng.uniform(.7, 1.5, I), rng.normal(0, .8, I)
    L, It, Y, T = [], [], [], []
    for l in range(NL):
        g = rng.normal()
        u = rng.normal(0, 1, K) * np.sqrt(D)
        n = int(rng.integers(30, 50))
        its = rng.integers(0, I, n)
        for i, t in zip(its, np.sort(rng.uniform(0, 40, n))):
            k = item_comp[i]
            p = .02 + .95 / (1 + np.exp(-a[i] * (mu[k] + lam[k] * g + u[k] - b[i])))
            L.append(l), It.append(i), Y.append(float(rng.random() < p)), T.append(t * E.DAY)
    It = np.array(It, np.int64)
    ob = E.Obs(np.array(L, np.int64), It, item_comp[It], np.array(Y), np.array(T), np.zeros(len(It), bool),
               np.zeros(len(It), np.int8))
    mc = np.zeros(I, bool)
    q = lambda *a: None  # noqa: E731
    E.set_forgetting(None)
    m0 = E.calibrate(ob, item_comp, mc, K, log=q, **E.E3_EARLIER)   # the calibration before 7s's defaults
    m1 = E.calibrate(ob, item_comp, mc, K, log=q, graph=None, item_pool=None, loadings_tau=None, nest=None,
                     fading=None)
    assert "graph" not in m0.meta and "loadings" not in m0.meta and m0.meta.keys() == m1.meta.keys()
    for f in ("a", "b", "c", "d", "a_ref", "b_ref"):
        assert np.array_equal(getattr(m0, f), getattr(m1, f))
    _, B = graph(K, rng)
    mg = E.calibrate(ob, item_comp, mc, K, log=q, graph={"B": B, "w": .75}, **E.E3_EARLIER)
    for f in ("a", "b", "c", "d", "a_ref", "b_ref"):
        assert np.array_equal(getattr(m0, f), getattr(mg, f)), f
    assert m0.beta == mg.beta and np.array_equal(m0.prior.W, mg.prior.W) and np.array_equal(m0.prior.D, mg.prior.D)
    assert set(mg.meta) - set(m0.meta) == {"graph"}
    mk = E.calibrate(ob, item_comp, mc, K, log=q, graph={"B": B, "w": .75}, item_pool="centre", loadings_tau=.25,
                     nest=None)
    assert set(mk.meta) - set(m0.meta) == {"graph", "loadings", "loadings_fit"}
    assert np.array_equal(mk.a, m0.a) and mk.beta == m0.beta
    o = E.run_filter(E.Att(ob), mk)
    assert o["rank"] == 1 + B.shape[1] and o["loadings"]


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
