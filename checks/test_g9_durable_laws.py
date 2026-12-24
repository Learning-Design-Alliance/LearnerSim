#!/usr/bin/env python3
"""The durable-trace rules' values against their documented laws (model/world.py, the G9_TT and G9_CONS comments; every
rule off in the release). The other checks of these rules are one-sided (the kept share never rises, strength is never
created): a wrong share passes them. These pin the share itself.

The laws, as the comments beside the switches state them, worked out here in extended precision and written another way than
the code:

  CHAIN    G9_TT 1. As ret falls by f, the labile part G x ret falls by G f; a share c = min(1, G9_TT_MU x S) of that stays
           in theta as durable gain. So theta - G x ret rises by c G f, and G is left whole. The fall stops at theta0, or
           with G9_DL at the permanent level theta0 + phi (top - theta0), phi = 1 - (1 - G9_DL_PHI)^(sessions - 1). A
           cell already below that stop does not move.
  SPLIT    G9_TT 2. A share G9_TT_RHO of every gain never enters G; the rest enters so that G x ret rises by it.
  DOL      G9_CONS 3. c = min(1, K x theta / limit), theta and the limit read after the last G9 event or gain, and held
           from there: a fall of ret, the component's decay and other cells' events leave it alone.
  CHAINC   G9_CONS 4. c = min(1, K x S).
  DOL and CHAINC  dG = c G dret, so G falls to G exp(-c f) however the fall is split into calls; and what leaves G stays in
           theta, so theta + G (1 - ret), the strength at full retrievability, does not change. The fall of theta stops
           at theta0 before the move, and the move stops at the limit.

Each comparison allows a stated number of floating-point roundings (`near`), no more. Every edge a law has (c at 1, a stop
that binds, a cell below its stop or above its limit, a limit too small to divide by) must be reached, or the test fails.

    python3 checks/test_g9_durable_laws.py      # exit 1 if any test fails (Hypothesis, derandomized)

Builds no world: the updates run on cells that hold only the fields they read, through decay_to, _g9_event and _g9_add.
"""
from __future__ import annotations

import collections
import contextlib
import sys
import traceback
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import world as W  # noqa: E402

SET = settings(max_examples=40, deadline=None, derandomize=True, database=None,
               suppress_health_check=[HealthCheck.too_slow, HealthCheck.data_too_large])
N = 120                                                       # cells per example
LD = np.longdouble
REACH: collections.Counter = collections.Counter()


class Cells:
    """n learners with one component each, holding what decay_to and the G9 functions read. The limit is given."""

    def __init__(self, theta, theta0, L):
        n = len(theta)
        col = lambda x: np.broadcast_to(np.asarray(x, float), (n,)).reshape(n, 1).copy()  # noqa: E731
        self.theta, self.theta0, self._L = col(theta), col(theta0), col(L)
        self.peak, self.half = self.theta.copy(), col(W.KC_HALF)
        self.last_prac, self.decay_cal = col(-1.0), 0         # never practised: the component decay leaves theta alone
        self.fam, self.fam_peak = col(0.0), col(0.0)
        self.delta_item, self.g9_G, self.su_done = np.zeros(W.K * W.ITEMS_PER_COMP), None, True
        W._g9_init(self)

    def limit(self):
        return self._L.copy()

    def below_limit(self, i, k, x):
        return False                                          # certain of nothing, so the updates read limit()


@contextlib.contextmanager
def rule(**kw):
    """The module's switches set to a rule, and put back."""
    keep = {k: getattr(W, k) for k in kw}
    try:
        for k, v in kw.items():
            setattr(W, k, v)
        yield
    finally:
        for k, v in keep.items():
            setattr(W, k, v)


def near(got, want, scale, roundings, what):
    """got within `roundings` half-ulps of want at the working scale."""
    tol = LD(roundings) * LD(2.0) ** -53 * np.maximum(np.abs(LD(scale)), LD(1e-300))
    gap = np.abs(LD(got) - want)
    assert np.isfinite(got).all(), (what, "not finite")
    assert (gap <= tol).all(), (what, "off by, in roundings", float((gap / tol).max() * roundings))


def reached(**kw):
    for k, v in kw.items():
        REACH[k] += int(np.sum(v))


def draw_cells(seed, above=False):
    """Cells with a live trace: limits over four orders of magnitude, ret anywhere in (0, 1], S from hours to years."""
    r = np.random.default_rng(seed)
    L = np.exp(r.uniform(np.log(1e-2), np.log(50.0), N))
    theta0 = L * r.uniform(0.0, 0.5, N)
    theta = theta0 + (L - theta0) * r.uniform(0.0, 1.0, N)
    # some below theta0: a fall must leave them where they are
    theta = np.where(r.random(N) < 0.15, theta0 * r.uniform(0.1, 1.0, N), theta)
    if above:                                                 # and some above the limit, which moves in the full model
        L = np.where(r.random(N) < 0.1, theta * r.uniform(0.5, 1.0, N), L)
    w = Cells(theta, theta0, L)
    w.g9_G[:, 0] = np.where(r.random(N) < 0.5, theta - np.minimum(theta0, theta), L) * r.uniform(0.01, 1.0, N) + 1e-6
    w.g9_ret[:, 0] = np.where(r.random(N) < 0.4, 1.0, r.uniform(0.2, 1.0, N))
    w.g9_S[:, 0] = np.exp(r.uniform(np.log(0.2), np.log(800.0), N))
    w.g9_tev[:, 0] = -np.where(w.g9_ret[:, 0] == 1.0, 0.0, -np.log(w.g9_ret[:, 0]) * w.g9_S[:, 0])
    return w, r


def state(w):
    return tuple(LD(x[:, 0].copy()) for x in (w.theta, w.theta0, w._L, w.g9_G, w.g9_ret, w.g9_S, w.g9_tev))


def ret_at(S, tev, ret, cal):
    """Ret after the call: M1's exp(-(time since the event) / S), never above what it was. Read from the code's own `ret`,
    since checks/test_spec_properties.py tests that function; here only the share of the fall is in question."""
    return np.minimum(ret, LD(np.exp(-np.maximum(cal - np.float64(tev), 0) / np.float64(S))))


# ------------------------------------------------------------------------------------------------ G9_TT: CHAIN, SPLIT

@SET
@given(seed=st.integers(0, 10**6), mu=st.floats(1e-3, 0.6), gap=st.floats(0.05, 400.0), dl=st.booleans(),
       phi=st.floats(0.05, 0.9))
def test_chain_share(seed, mu, gap, dl, phi):
    """CHAIN: theta - G x ret rises by c x G x (the fall of ret), G is whole, and the fall stops where it should."""
    with rule(G9_TT=1, G9_TT_MU=mu, G9_DL=int(dl), G9_DL_PHI=phi):
        w, r = draw_cells(seed)
        if dl:
            w.dl_n[:, 0] = r.integers(0, 6, N)
            w.dl_top[:, 0] = w.theta[:, 0] + (w._L[:, 0] - w.theta[:, 0]) * r.uniform(0, 1, N)
        th, th0, L, G, ret, S, tev = state(w)
        W.decay_to(w, gap)
        new = ret_at(S, tev, ret, gap)
        c = np.minimum(LD(1), LD(mu) * S)
        stop = th0
        if dl:
            n = w.dl_n[:, 0]
            keep = np.where(n >= 1, 1 - (1 - LD(phi)) ** np.maximum(n - 1, 0), 0)
            stop = th0 + keep * np.maximum(LD(w.dl_top[:, 0]) - th0, 0)
        durable = th - G * ret + c * G * (ret - new)          # the durable part after the fall, no stop
        want = np.maximum(durable + G * new, np.minimum(th, stop))
        assert np.array_equal(w.g9_ret[:, 0], np.float64(new)) and np.array_equal(w.g9_G[:, 0], np.float64(G))
        near(w.theta[:, 0], want, np.maximum(th, G) + L, 12, "CHAIN theta")
        free = durable + G * new > np.minimum(th, stop)
        reached(chain_c_is_1=c == 1, chain_c_below_1=(c < 1) & free, chain_stop_binds=~free & (th > stop),
                chain_below_stop=th < stop)
        if dl:
            reached(chain_permanent_level_binds=~free & (th > stop) & (stop > th0))


@SET
@given(seed=st.integers(0, 10**6), rho=st.floats(0.0, 1.0))
def test_split_share(seed, rho):
    """SPLIT: of a gain dg, rho never enters the labile part: G x ret rises by (1 - rho) dg. With no share, by dg."""
    for tt, share in ((2, rho), (0, 0.0)):
        with rule(G9_TT=tt, G9_TT_RHO=rho):
            w, r = draw_cells(seed)
            _, _, _, G, ret, _, _ = state(w)
            dg = np.where(r.random(N) < 0.2, 0.0, r.uniform(0, 1, N))
            i = np.arange(N)
            W._g9_add(w, i, np.zeros(N, int), dg)
            near(w.g9_G[:, 0], G + (1 - LD(share)) * LD(dg) / ret, G + LD(dg) / ret, 8, "SPLIT G")


# ------------------------------------------------------------------------------------------------ G9_CONS: DOL, CHAINC

def conserving_fall(w, before, c, new, what):
    """The conserving law of one fall of ret, and which of its stops bound."""
    th, th0, L, G, ret, _, _ = before
    G2 = G * np.exp(-c * (ret - new))
    fallen = np.maximum(th - G * (ret - new), np.minimum(th, th0))     # M1's fall, stopped at theta0
    top = np.maximum(L, fallen)
    want = np.minimum(fallen + (G - G2) * (1 - new), top)
    near(w.g9_G[:, 0], G2, G, 8, what + " G")
    near(w.theta[:, 0], want, np.maximum(th, G) + L, 16, what + " theta")
    assert np.array_equal(w.g9_ret[:, 0], np.float64(new))
    free = (th - G * (ret - new) >= np.minimum(th, th0)) & (want < top)
    # the same thing said without the fall: strength at full retrievability is conserved where no stop binds
    near(np.float64(LD(w.theta[:, 0]) + LD(w.g9_G[:, 0]) * (1 - new))[free], (th + G * (1 - ret))[free],
         (np.maximum(th, G) + L)[free], 32, what + " conservation")
    return free


@SET
@given(seed=st.integers(0, 10**6), kk=st.floats(1e-3, 0.3), gap=st.floats(0.05, 400.0), cut=st.floats(0.05, 0.95))
def test_chainc_share(seed, kk, gap, cut):
    """CHAINC: the share is min(1, K x S); the fall in two calls moves what the fall in one call moves."""
    with rule(G9_CONS=4, G9_CONS_K=kk):
        w, _ = draw_cells(seed, above=True)
        before = state(w)
        c = np.minimum(LD(1), LD(kk) * before[5])
        new = ret_at(before[5], before[6], before[4], gap)
        W.decay_to(w, gap)
        free = conserving_fall(w, before, c, new, "CHAINC")
        reached(chainc_c_is_1=c == 1, chainc_c_below_1=(c < 1) & free)
        w2, _ = draw_cells(seed, above=True)
        W.decay_to(w2, cut * gap)
        W.decay_to(w2, gap)
        near(w2.g9_G[:, 0], LD(w.g9_G[:, 0]), before[3], 24, "CHAINC in two calls")


@SET
@given(seed=st.integers(0, 10**6), kk=st.floats(0.05, 3.0), gap=st.floats(0.05, 200.0), gap2=st.floats(0.05, 200.0),
       half=st.floats(1.0, 60.0))
def test_dol_share_held_from_the_last_event(seed, kk, gap, gap2, half):
    """DOL: after an event and after a gain c is min(1, K x theta / limit) of that moment; the component's decay, the falls
    of ret and other cells' events leave it, and both later falls use it."""
    with rule(G9_CONS=3, G9_CONS_K=kk):
        w, r = draw_cells(seed)
        w._L[:3, 0] = 0.0, 1.5e-9, 1e-9                       # limits too small to divide by, or nearly
        w.theta[:3, 0] = 0.0, 0.4e-9, 0.3e-9
        w.theta0[:3, 0] = 0.0
        w.peak[:] = w.theta
        w.half[:] = half
        k0 = np.zeros(N, int)

        def degree():
            """min(1, K x theta / limit) now; a cell with no limit has nothing to consolidate (0)."""
            th, L = LD(w.theta[:, 0]), LD(w._L[:, 0])
            return np.minimum(LD(1), LD(kk) * np.where(L > 0, th / np.where(L > 0, L, 1), 0))

        def marked(cells, what):
            near(w.cons_c[cells, 0], degree()[cells], np.ones(len(cells)), 4, what)
        W._g9_event(w, np.arange(N), k0, r.integers(0, 3, N), np.full(N, 0.5), 0)
        marked(np.arange(N), "DOL's c after an event")
        # a gain on half the cells: theta moves, then the gain enters G
        held = w.cons_c.copy()
        some = np.flatnonzero(r.random(N) < 0.5)
        rest = np.setdiff1d(np.arange(N), some)
        dg = (w._L[some, 0] - w.theta[some, 0]) * r.uniform(0.1, 0.9, len(some)).clip(0)
        some, dg = some[dg > 0], dg[dg > 0]
        w.theta[some, 0] += dg
        w.theta[rest, 0] *= 0.9                               # a theta that moved with no event or gain: c stays
        W._g9_add(w, some, np.zeros(len(some), int), dg)
        marked(some, "DOL's c after a gain")
        assert np.array_equal(w.cons_c[rest], held[rest]), "a gain elsewhere moved c"
        c = LD(w.cons_c[:, 0].copy())
        reached(dol_c_is_1=c == 1, dol_c_below_1=(c < 1) & (c > 0))
        # two falls, with component decay between: theta falls, c does not
        w.last_prac[:] = 0.0
        w.peak = np.maximum(w.peak, w.theta)
        for cal in (gap, gap + gap2):
            before = state(w)
            live = np.float64(before[3]) > 0
            new = np.where(live, ret_at(before[5], before[6], before[4], cal), before[4])
            G2, h = before[3] * np.exp(-c * (before[4] - new)), LD(half)
            t0, t1 = LD(w.decay_cal), LD(cal)
            floor = np.maximum(w.theta0[:, 0], W.FLOOR_FRAC * w.peak[:, 0])
            fallen = np.maximum(before[0] - before[3] * (before[4] - new), np.minimum(before[0], before[1]))
            moved = np.minimum(fallen + (before[3] - G2) * (1 - new), np.maximum(before[2], fallen))
            W.decay_to(w, cal)
            assert np.array_equal(LD(w.cons_c[:, 0]), c), "a fall moved DOL's c"
            sure = np.abs(moved - floor) > 1e-12 * (moved + 1)     # which side of the floor is not a rounding question
            f = np.where(moved > floor, (1 + t0 / h) / (1 + t1 / h), 1)
            want = np.where(moved > floor, floor + (moved - floor) * f, moved)
            scale = np.maximum(before[0], before[3]) + before[2]
            near(w.g9_G[sure, 0], (G2 * f)[sure], before[3][sure], 16, "DOL G")
            near(w.theta[sure, 0], want[sure], scale[sure], 32, "DOL theta")
            now = degree()
            reached(dol_c_now_differs=(np.abs(now - c) > 1e-3) & (new < before[4] - 1e-3))


@SET
@given(seed=st.integers(0, 10**6), kk=st.floats(0.05, 3.0), gap=st.floats(0.05, 400.0))
def test_dol_fall_conserves(seed, kk, gap):
    """DOL: one fall of ret with no component decay obeys the conserving law with the marked c."""
    with rule(G9_CONS=3, G9_CONS_K=kk):
        w, _ = draw_cells(seed, above=True)
        W._g9_cons_dol_mark(w, np.arange(N), np.zeros(N, int))
        before = state(w)
        c = np.minimum(LD(1), LD(kk) * before[0] / before[2])
        W.decay_to(w, gap)
        free = conserving_fall(w, before, c, ret_at(before[5], before[6], before[4], gap), "DOL")
        reached(dol_free=free, stops_bind=~free, above_limit=before[0] > before[2])


TESTS = [test_chain_share, test_split_share, test_chainc_share, test_dol_share_held_from_the_last_event,
         test_dol_fall_conserves]
EDGES = {"test_chain_share": ("chain_c_is_1", "chain_c_below_1", "chain_stop_binds", "chain_below_stop",
                              "chain_permanent_level_binds"),
         "test_chainc_share": ("chainc_c_is_1", "chainc_c_below_1"),
         "test_dol_share_held_from_the_last_event": ("dol_c_is_1", "dol_c_below_1", "dol_c_now_differs"),
         "test_dol_fall_conserves": ("dol_free", "stops_bind", "above_limit")}


def main() -> int:
    bad = 0
    for t in TESTS:
        REACH.clear()
        try:
            t()
            missed = [e for e in EDGES.get(t.__name__, ()) if not REACH[e]]
            assert not missed, f"never reached: {missed}"
            print(f"PASS  {t.__name__}  " + " ".join(f"{e} {REACH[e]}" for e in EDGES.get(t.__name__, ())))
        except Exception:
            bad += 1
            print(f"FAIL  {t.__name__}")
            traceback.print_exc(limit=3)
    print(f"G9 DURABLE LAWS {'PASS' if not bad else 'FAIL'}: {len(TESTS) - bad} of {len(TESTS)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
