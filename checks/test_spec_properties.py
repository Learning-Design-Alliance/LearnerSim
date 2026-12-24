#!/usr/bin/env python3
"""Property tests that tie the Lean specification of version 1.1.0 (formal/supports/LearnerSimSpec/) to the Python.

Each test states, on the real code path, an invariant the spec proves of its Lean definition (SPEC.json lists which
definition each test backs). The simulator runs at world.py's defaults (the release base); tests that need a world
build one and run real school days (`school_day`), so the call structure is the one the spec models: `decay_to` once
at the start of each school day, effort read once per (day, domain), attempts at the day's calendar time.

    python3 checks/test_spec_properties.py      # exit 1 if any test fails (Hypothesis, derandomized)

Needs `hypothesis` (checks/requirements-spec.txt). Prints pass or fail, and counts only; never a target's value.
"""
from __future__ import annotations

import collections
import copy
import functools
import math
import sys
import traceback
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))
import world as W  # noqa: E402
import response as RSP  # noqa: E402
import e3_core as GS  # noqa: E402
import estimator as E  # noqa: E402
import claim_reader as CR  # noqa: E402

SET = settings(max_examples=25, deadline=None, derandomize=True, database=None,
               suppress_health_check=[HealthCheck.too_slow, HealthCheck.data_too_large])
U = 2.0 ** -53                                                # one rounding: half a unit in the last place, relative
SLACK: dict = {}                                              # per named comparison: [most roundings used, allowed]


SEEN: collections.Counter = collections.Counter()             # draws that reached each edge a test names


def _slack(name, excess, scale, n):
    used = float(np.max(np.asarray(excess) / (U * np.maximum(np.asarray(scale, float), 1e-300)), initial=0.0))
    was = SLACK.setdefault(name, [0.0, n])
    was[0] = max(was[0], used)
    assert used <= n, f"{name}: {used:.3g} roundings, {n} allowed"


def le(name, a, b, n, scale=1.0):
    """a <= b, allowing n roundings of size U x scale, the largest number that enters the computation. A claim that is an
    exact clamp or a monotone expression is asserted bare, with no allowance, and says so."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    assert np.isfinite(a).all() and np.isfinite(b).all(), name
    _slack(name, a - b, scale, n)


def eq(name, a, b, n, scale=1.0):
    """a = b within n roundings of size U x scale."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    assert np.isfinite(a).all() and np.isfinite(b).all(), name
    _slack(name, np.abs(a - b), scale, n)


DAYS = (1, 4, 12, 30, 55)                                     # the school days a test may start from


@functools.lru_cache(maxsize=None)
def _world_after(seed: int, days: int):
    w = W.build(seed)
    for _ in range(days):
        W.school_day(w)
    for key in w.log:                                         # the answer log is not read here: keep copies small
        w.log[key] = []
    return w


def world_after(seed: int, days: int):
    """A fresh copy of the world after `days` real school days from build(seed)."""
    w = copy.deepcopy(_world_after(seed, days))
    holds_invariants(w)
    return w


def holds_invariants(w):
    """The state invariants the memory tests' draws rest on, exactly: theta is at or below its running maximum `peak` (which
    school_day and end_of_day raise at the day's end), familiarity at or below `fam_peak`, ret in (0, 1], G >= 0."""
    assert (w.theta <= w.peak).all() and (w.fam <= w.fam_peak).all()
    assert (w.g9_ret > 0).all() and (w.g9_ret <= 1).all() and (w.g9_G >= 0).all()


def g9_ret_at(w, cal):
    i, k = np.indices(w.theta.shape)
    return W._g9_m1_ret(w, i.ravel(), k.ravel(), cal).reshape(w.theta.shape)


# ------------------------------------------------------------------------------------------------ memory: decay_to

@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), extra=st.integers(2, 150), cut=st.floats(0.05, 0.95))
def test_decay_split_above_floor(seed, days, extra, cut):
    """Memory.decayTo_split and decayTo_split_crossing: decay_to at c1 then c2 equals decay_to at c2 where the labile
    fall to c2 leaves theta above the floor (theta, G, ret, fam); elsewhere the split never leaves theta lower."""
    w0 = world_after(seed, days)
    dc = float(w0.decay_cal)
    c2 = dc + extra
    c1 = dc + max(1.0, math.floor(cut * extra))
    if c1 >= c2:
        c1 = c2 - 1
    w1, w2 = copy.deepcopy(w0), copy.deepcopy(w0)
    W.decay_to(w1, c1)
    W.decay_to(w1, c2)
    W.decay_to(w2, c2)
    lp, G, ret = w0.last_prac, w0.g9_G, w0.g9_ret
    n2 = np.minimum(ret, g9_ret_at(w0, c2))
    F = np.maximum(w0.theta0, W.FLOOR_FRAC * w0.peak)
    above = (lp >= 0) & (lp <= dc) & (G > 0) & (w0.theta + G * (n2 - ret) > F)
    assert above.any(), "no entry in the above-floor region"
    # ret is min(ret, exp(-t / S)) at c2 on both routes, so it is exact; G is multiplied by a ratio of two sums twice
    # rather than once, and theta adds the fall G (new - ret) to that: some ten roundings a call, two calls against one.
    assert np.array_equal(w1.g9_ret, w2.g9_ret)
    eq("split G", w1.g9_G[above], w2.g9_G[above], 16, G[above])
    scale = np.maximum(w0.theta, G)
    eq("split theta", w1.theta[above], w2.theta[above], 24, scale[above])
    eq("split fam", w1.fam, w2.fam, 16, w0.fam)
    le("split never lower", w2.theta, w1.theta, 24, scale)


EXP_ZERO = 745.13                                             # exp(-x) is 0 in float64 past x of 745.13...
EXP_NORMAL = 708.39                                           # and subnormal past 708.39...


def _exponent(w, cal):
    return np.maximum(cal - w.g9_tev, 0) / np.maximum(w.g9_S, 1e-9)


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), extra=st.one_of(st.floats(0.25, 200.0), st.floats(1e3, 1e5)))
def test_decay_bounds(seed, days, extra):
    """Memory.decayTo_θ_le, decayTo_θ0_le, setRet_fall_ge, ret_pos: decay never raises theta or familiarity, keeps theta
    at or above theta0 where it was, never raises ret or G, and keeps G non-negative. All exact, with no allowance.

    That theta never rises in floats rests on a condition the real-number proof does not need: floor + (theta - floor) x
    factor gives theta back at factor 1 only if theta - floor is exact, which Sterbenz's lemma gives where
    theta / 2 <= floor <= 2 theta. The floor is at least FLOOR_FRAC x peak, so theta <= peak and FLOOR_FRAC >= 1/2
    suffice; familiarity the same with fam_peak and FLOOR_FRAC x ROLE_FLOOR_FAM. Both conditions are checked here, on the
    drawn states and on the constants.

    ret > 0 is Memory.ret_pos, true of real numbers. In float64 exp underflows to 0 past an exponent of EXP_ZERO, so
    ret = 0 is allowed there and only there. The longer gaps are drawn to reach it."""
    assert W.FLOOR_FRAC >= 0.5 and min(W.FLOOR_FRAC * W.ROLE_FLOOR_FAM, 1.0) >= 0.5
    w0 = world_after(seed, days)
    w = copy.deepcopy(w0)
    cal = float(w0.decay_cal) + extra
    W.decay_to(w, cal)
    assert (w.theta <= w0.theta).all() and (w.fam <= w0.fam).all()
    was = w0.theta >= w0.theta0
    assert (w.theta[was] >= w0.theta0[was]).all()
    assert (w.g9_ret <= w0.g9_ret).all() and (w.g9_ret <= 1).all() and (w.g9_ret >= 0).all()
    zero = w.g9_ret == 0
    x = _exponent(w0, cal)
    assert (x[zero] > EXP_ZERO).all()
    assert (w.g9_G <= w0.g9_G).all() and (w.g9_G >= 0).all()
    SEEN["decay: ret underflows to 0"] += int(zero.sum())
    SEEN["decay: ret stays above 0"] += int((~zero & (w0.g9_G > 0)).sum())
    SEEN["decay: theta falls"] += int((w.theta < w0.theta).sum())


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), extra=st.floats(0.25, 400.0),
       x=st.sampled_from((1.0, 3.0)))
def test_familiarity_decay_law(seed, days, extra, x):
    """Memory.famStep's value: a practised component's familiarity above its floor falls to floor + (fam - floor) x
    (1 + t0 / h) / (1 + t1 / h), t0 and t1 the days since practice before and after the call; the floor is the share
    FLOOR_FRAC x ROLE_FLOOR_FAM (at most 1) of its running maximum and h is FAM_HALF_X times the component's half-life.
    A component never practised, or at its floor, keeps its familiarity. The bounds above pass a wrong half-life or
    floor; this does not. FAM_HALF_X is drawn at the base's 1 and at 3 (D0087): at 1 alone the law cannot see code that
    ignores the constant."""
    w0 = world_after(seed, days)
    w = copy.deepcopy(w0)
    cal = float(w0.decay_cal) + extra
    keep = W.FAM_HALF_X
    W.FAM_HALF_X = x
    try:
        W.decay_to(w, cal)
    finally:
        W.FAM_HALF_X = keep
    share = W.FLOOR_FRAC * W.ROLE_FLOOR_FAM
    floor = w0.fam_peak * (share if share < 1 else 1)
    h = x * w0.half
    t0, t1 = (np.where(cal_ > w0.last_prac, cal_ - w0.last_prac, 0) for cal_ in (w0.decay_cal, cal))
    falls = (w0.last_prac >= 0) & (w0.fam > floor)
    want = np.where(falls, floor + (w0.fam - floor) * (h + t0) / (h + t1), w0.fam)
    eq("familiarity after decay", w.fam, want, 16, np.maximum(w0.fam, 1e-3))
    SEEN["fam: falls"] += int(falls.sum())
    SEEN["fam: kept"] += int((~falls & (w0.fam > 0)).sum())


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), k=st.integers(0, 7),
       steps=st.lists(st.sampled_from(("attempt", "gap", "day")), min_size=2, max_size=5), gap=st.floats(0.25, 60.0))
def test_peaks_hold_across_steps(seed, days, k, steps, gap):
    """The states the other memory tests draw are states the model holds: through practice, decay and whole school days
    together, theta stays at or below peak and fam at or below fam_peak at every day's end, and fam within a day too.
    Within a day a gain may take theta past peak, which the day's end raises (school_day; end_of_day before a jump):
    the condition test_decay_bounds needs is about the state decay_to is given, so each jump here ends the day first."""
    w = world_after(seed, days)
    i = np.arange(0, W.N_LEARNERS, 5)
    for a in steps:
        if a == "attempt":
            W.attempt(w, i, k // W.PER_DOMAIN, np.full(len(i), k), np.full(len(i), -1), hints=False)
            SEEN["peaks: theta past peak within a day"] += int((w.theta > w.peak).sum())
            assert (w.fam <= w.fam_peak).all()
            W.end_of_day(w)
        elif a == "gap":
            W.decay_to(w, w.decay_cal + gap)
        elif w.decay_cal <= W.calendar(w.day):
            W.school_day(w)
        holds_invariants(w)


@settings(SET, max_examples=300)
@given(S=st.floats(1e-12, 1e4), tev=st.floats(0, 1000), c1=st.floats(-10, 2000), dt=st.floats(0, 2000),
       x=st.one_of(st.none(), st.floats(600, 800)))
def test_ret_bounds_and_antitone(S, tev, c1, dt, x):
    """Memory.ret_pos, ret_le_one, ret_antitone on `_g9_m1_ret`. ret_pos in floats: ret > 0 up to an exponent (time over
    stability) of EXP_ZERO, where exp underflows, and 0 past it; a normal float up to EXP_NORMAL. Half the draws set the
    second time by its exponent x, so that both sides of the edge are reached."""
    class Wx:
        g9_S = np.array([[S]])
        g9_tev = np.array([[tev]])
    z = np.array([0])
    c2 = c1 + dt if x is None else max(c1, tev + x * max(S, 1e-9))
    r1, r2 = float(W._g9_m1_ret(Wx, z, z, c1)[0]), float(W._g9_m1_ret(Wx, z, z, c2)[0])
    assert 0 <= r2 <= r1 <= 1
    for c, r in ((c1, r1), (c2, r2)):
        e = max(c - tev, 0) / max(S, 1e-9)
        assert (r > 0) if e <= EXP_ZERO else (r == 0 or e < EXP_ZERO + 0.01), (e, r)
        assert e > EXP_NORMAL or r >= sys.float_info.min
        SEEN["ret: normal" if e <= EXP_NORMAL else "ret: subnormal" if r > 0 else "ret: 0"] += 1


@SET
@given(S1=st.floats(0.05, 500), r=st.floats(0.2, 5.0), G1=st.floats(0.01, 2), G2=st.floats(0.01, 2),
       tev1=st.floats(0, 500), tev2=st.floats(0, 500), d1=st.floats(0, 300), dd=st.floats(1.0, 300))
def test_labile_log_gap(S1, r, G1, G2, tev1, tev2, d1, dd):
    """DecayGap.labile_gap_two_iff, labile_gap_level on `_g9_m1_ret`: two cells read a delay d after their own last
    event; the gap in log(G ret) is the same at two distinct delays when the stabilities are equal (and is then
    log(G1/G2)), and differs when they are not."""
    d2 = d1 + dd
    if d2 / (S1 * min(r, 1.0)) > 300:                         # keep ret a normal float (exp(-300) and above)
        return
    for S2, same in ((S1, True), (S1 * r, S1 * r == S1)):
        class Wx:
            g9_S = np.array([[S1, S2]])
            g9_tev = np.array([[tev1, tev2]])
        i, k = np.array([0, 0]), np.array([0, 1])
        G = np.array([G1, G2])

        def gap(d):
            lg = np.log(G * W._g9_m1_ret(Wx, i, k, np.array([tev1 + d, tev2 + d])))
            return float(lg[0] - lg[1])
        g1, g2 = gap(d1), gap(d2)
        if same:
            # each log(ret) is -(tev + d - tev) / S: the clock's rounding over S, and the logarithm's own size
            scale = (max(tev1, tev2) + d2) / S1 + d2 / S1 + abs(math.log(G1)) + abs(math.log(G2)) + 1
            eq("log gap, one stability", [g1, g1], [g2, math.log(G1 / G2)], 8, scale)
        else:
            # the slope (1/S1 - 1/S2) dd, away from rounding
            want = abs(1 / S1 - 1 / S2) * dd
            s_ = min(S1, S2)
            scale = (max(tev1, tev2) + d2) / s_ + d2 / s_ + abs(math.log(G1)) + abs(math.log(G2)) + 1
            eq("log gap, two stabilities", abs(g1 - g2), want, 8, scale)
            if want > 16 * U * scale:                         # a difference the rounding cannot make
                assert g1 != g2


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), r=st.floats(0.3, 3.0), t1=st.integers(1, 60),
       dt=st.integers(1, 200), pick=st.integers(0, 10_000))
def test_durable_log_gap(seed, days, r, t1, dt, pick):
    """DecayGap.compStep_excess, durable_gap_two_iff on `decay_to`: two practised cells above their floors, with the
    labile part off (G 0, so `_g9_decay` leaves them alone) and last practised at the clock (t_prev 0); after a delay
    t the excess over the floor is (theta - floor) / (1 + t / half), and the gap in log excess is the same at two
    distinct delays when the half-lives are equal and differs when they are not."""
    w0 = world_after(seed, days)
    dc = float(w0.decay_cal)
    floor = np.maximum(w0.theta0, W.FLOOR_FRAC * w0.peak)
    cells = np.argwhere(w0.theta > floor + 1e-3)
    if len(cells) < 2:
        return
    a, b = cells[pick % len(cells)], cells[(pick * 7 + 1) % len(cells)]
    if (a == b).all():
        return
    (i1, k1), (i2, k2) = a, b
    t2 = t1 + dt
    for same in (True, False):
        w = copy.deepcopy(w0)
        w.last_prac[i1, k1] = w.last_prac[i2, k2] = dc
        w.g9_G[i1, k1] = w.g9_G[i2, k2] = 0.0
        w.half[i2, k2] = w.half[i1, k1] * (1.0 if same else r)
        h1, h2 = float(w.half[i1, k1]), float(w.half[i2, k2])
        logs, small = {}, {}
        for t in (t1, t2):
            wt = copy.deepcopy(w)
            W.decay_to(wt, dc + t)
            e1 = float(wt.theta[i1, k1] - floor[i1, k1])
            e2 = float(wt.theta[i2, k2] - floor[i2, k2])
            eq("durable excess", e1, (w.theta[i1, k1] - floor[i1, k1]) / (1 + t / h1), 8, w.theta[i1, k1])
            eq("durable excess", e2, (w.theta[i2, k2] - floor[i2, k2]) / (1 + t / h2), 8, w.theta[i2, k2])
            logs[t] = math.log(e1) - math.log(e2)
            small[t] = min(e1 / w.theta[i1, k1], e2 / w.theta[i2, k2])
        diff = abs(logs[t1] - logs[t2])
        # an excess read as theta - floor carries theta's rounding, so its log carries that over the excess
        scale = 1 / min(small.values()) + 10
        if same:
            eq("durable log gap, one half-life", diff, 0.0, 16, scale)
        else:
            want = abs(math.log((1 + t1 / h1) * (1 + t2 / h2) / ((1 + t2 / h1) * (1 + t1 / h2))))
            eq("durable log gap, two half-lives", diff, want, 16, scale)
            if want > 32 * U * scale:                         # a difference the rounding cannot make
                assert diff > 0


# ------------------------------------------------------------------------------------------------ memory: the limit cap

class _Cells:
    """Cells of one learner, with only the fields the updates below read. The limit is given, as the updates read it."""

    def __init__(self, theta, theta0, L, G, ret):
        self.theta, self.theta0, self._L, self.g9_G, self.g9_ret = (np.atleast_2d(np.asarray(x, float)).copy()
                                                                    for x in (theta, theta0, L, G, ret))

    def limit(self):
        return self._L.copy()

    def below_limit(self, i, k, x):
        return False                                         # certain of nothing, so the updates read limit()

    def pairs(self):
        k = np.arange(self.theta.shape[1])
        return np.zeros_like(k), k


# One rise that ended one float above the limit while the cap was written theta + min(d, L - theta): with theta < L / 2 the
# subtraction rounds, and adding theta back can round up past L (at theta >= L / 2 it is exact: Sterbenz's lemma).
_LIMIT_CASE = (0.1716202951907832, 0.7364428288762502)       # theta, L


def _cap_cells(seed, n=400):
    """n cells whose latent strength G covers the room below the limit in most: theta from 0 to above the limit (another
    component's fall can lower a limit below theta), G from well short of the room to well past it."""
    r = np.random.default_rng(seed)
    L = np.exp(r.uniform(np.log(1e-3), np.log(20.0), n))
    th = L * np.choose(r.integers(0, 4, n), [r.uniform(0, 0.5, n), r.uniform(0, 1, n), np.ones(n), r.uniform(1, 1.2, n)])
    G = np.abs(L - th) * np.exp(r.uniform(-1.5, 2.5, n)) + 1e-6
    th[0], L[0], G[0] = *_LIMIT_CASE, 5.0
    return th, th * r.uniform(0, 1, n), L, G, r.uniform(0, 1, n)


def _check_rise(th, L, rise, new):
    """The law of a capped rise, at zero tolerance: theta moves by the rise and stops at the limit, or stays where it is if
    it starts above it. So theta <= max(theta before, L), it never falls, and it reaches L exactly where the rise covers
    the room."""
    top = np.maximum(L, th)
    assert (new <= top).all(), ("theta above the limit", float((new - top).max()))
    assert (new >= th).all(), "a rise lowered theta"
    free = th + rise < top
    assert np.array_equal(new[free], (th + rise)[free]) and np.array_equal(new[~free], top[~free])
    return free


@settings(SET, max_examples=60)
@given(seed=st.integers(0, 10**6))
def test_rises_stop_at_the_limit(seed):
    """Memory.setRet_le_limit in floats, MemoryM1.consMove_le_limit, and the savings gain's stop at the old peak: an update
    that raises theta never takes it past the limit it read (or past where it started), at zero tolerance. The invariant
    of the closed-form update theta' = min(theta + d, max(L, theta))."""
    th, th0, L, G, ret = _cap_cells(seed)
    # _g9_set_ret: a retrieval restores ret to 1
    w = _Cells(th, th0, L, G, ret)
    i, k = w.pairs()
    W._g9_set_ret(w, i, k, np.ones(len(k)))
    free = _check_rise(th, L, G * (1.0 - ret), w.theta[0])
    assert free.any() and (~free & (th < L / 2)).any()        # reach: both sides of the cap, and theta below L / 2
    # _g9_cons_move: all of G moves to the durable part, at half the drawn ret
    w = _Cells(th, th0, L, G, 0.5 * ret)
    W._g9_cons_move(w, i, k, G)
    free = _check_rise(th, L, G * (1.0 - 0.5 * ret), w.theta[0])
    assert free.any() and (~free & (th < L / 2)).any()
    assert np.array_equal(w.g9_G[0], np.zeros(len(k)))
    # _mem_gain (MEM_SAV): the savings gain stops at the old peak
    keep = W.MEM_SAV, W.MEM_INTF
    try:
        W.MEM_SAV, W.MEM_INTF = 1, 0
        w = _Cells(th, th0, np.full_like(L, 1.0), G, ret)
        w.mem_S = 1e6 * np.ones_like(w.theta)                 # a store so large that the peak binds
        W._mem_gain(w, np.atleast_2d(0.9 * th), np.atleast_2d(L))
        assert (w.theta[0] <= np.maximum(L, th)).all(), "theta above the old peak"
        assert (w.theta[0][(th < L) & (th > 0)] == L[(th < L) & (th > 0)]).mean() > 0.9
    finally:
        W.MEM_SAV, W.MEM_INTF = keep


# ------------------------------------------------------------------------------------------------ memory: practice

def _practised(w, k):
    """Learners who practised component k on an earlier day."""
    cal = W.calendar(w.day)
    return np.flatnonzero((w.last_prac[:, k] >= 0) & (w.last_prac[:, k] < cal))


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), k=st.integers(0, 7), ok=st.booleans())
def test_space_first_retrieval_only(seed, days, k, ok):
    """Memory.space, space_same_day, practice_then_space: a new day's first retrieval changes the half-life by the v7h
    rule; a retrieval on the day of the last practice does not; through `attempt`, the second attempt of a day on a
    component leaves the half-life the first one set."""
    w = world_after(seed, days)
    cal = W.calendar(w.day)
    i = _practised(w, k)
    if not len(i):
        return
    kk = np.full(len(i), k)
    y = np.full(len(i), ok)
    h0, gap = w.half[i, k].copy(), cal - w.last_prac[i, k]
    R = 1 / (1 + gap / h0)
    want = np.minimum(W.HALF_MAX, h0 * ((1 + W.SP_G2 * (1 - R)) if ok else W.SP_FAIL))
    w1 = copy.deepcopy(w)
    W.space(w1, i, kk, cal, y)
    eq("spacing rule", w1.half[i, k], want, 4, want)
    w2 = copy.deepcopy(w)
    w2.last_prac[i, k] = cal
    W.space(w2, i, kk, cal, y)
    assert np.array_equal(w2.half[i, k], h0)
    # the real path: two attempts today on component k
    d = k // W.PER_DOMAIN
    at = len(w.log["guess"])
    W.attempt(w, i, d, kk, np.full(len(i), -1), hints=False)
    counted = ~np.concatenate(w.log["guess"][at:])   # a guessed or gamed attempt is no retrieval: no spacing
    h1 = w.half[i, k].copy()
    W.attempt(w, i, d, kk, np.full(len(i), -1), hints=False)
    assert counted.any()
    assert np.array_equal(w.half[i, k][counted], h1[counted])


def _attempt_with_record(w, i, k, **kw):
    d = k // W.PER_DOMAIN
    before = {n: getattr(w, n)[i, k].copy() for n in ("theta", "g9_G", "g9_ret", "fam", "last_prac")}
    before["L"] = w.limit()[i, k].copy()
    at = len(w.log["guess"])
    y = W.attempt(w, i, d, np.full(len(i), k), np.full(len(i), -1), hints=False, **kw)
    guess = np.concatenate(w.log["guess"][at:])
    return before, y, guess


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), k=st.integers(0, 7), tau=st.one_of(st.none(),
       st.floats(-1.5, 3.0)))
def test_practice_memory_path(seed, days, k, tau):
    """Memory.practice, event_ret, event_restores, g9Add: after a counted retrieval ret is 1, tev and last_prac are the
    day, G grows by the theta gain dg, and theta grows by dg plus at most the labile loss G (1 - ret)."""
    w = world_after(seed, days)
    cal = W.calendar(w.day)
    i = np.arange(0, W.N_LEARNERS, 7)
    b, y, guess = _attempt_with_record(w, i, k, tau=tau)
    ev = ~guess
    if not ev.any():
        return
    assert (w.g9_ret[i, k][ev] == 1).all() and (w.g9_tev[i, k][ev] == cal).all()
    assert (w.last_prac[i, k][ev] == cal).all()
    dG = w.g9_G[i, k] - b["g9_G"]
    dth = w.theta[i, k] - b["theta"]
    assert (dG[ev] >= 0).all()                                # G + dg >= G, exactly
    scale = (np.maximum(w.theta[i, k], w.g9_G[i, k]))[ev]     # differences of stored values: their own rounding
    le("practice: at least the gain", dG[ev], dth[ev], 6, scale)
    le("practice: at most the gain and the labile loss", dth[ev],
       dG[ev] + b["g9_G"][ev] * (1 - b["g9_ret"][ev]), 6, scale)
    famw = b["fam"] + W.FAM_G * (1 - b["fam"])
    eq("practice familiarity", w.fam[i, k], famw, 2)


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), k=st.integers(0, 7))
def test_practice_gain_bounds(seed, days, k):
    """Practice.gain_nonneg, step_ge, step_le_limit, step_fixed: the gain dg = g max(0, 1 - theta / L) with g >= 0;
    no gain at or above the limit; a gain of at most L keeps theta at or below it."""
    w = world_after(seed, days)
    i = np.arange(W.N_LEARNERS)
    b, y, guess = _attempt_with_record(w, i, k)
    dG = w.g9_G[i, k] - b["g9_G"]
    frac = np.maximum(0, 1 - b["theta"] / b["L"])
    assert (dG >= 0).all()                                    # G + dg >= G, exactly
    assert (dG[frac == 0] == 0).all()
    pos = frac > 0
    g = dG[pos] / frac[pos]
    small = b["theta"][pos] <= b["L"][pos]
    small &= g <= b["L"][pos]
    assert small.any()
    le("a gain stops short of the limit", (b["theta"][pos] + dG[pos])[small], b["L"][pos][small], 6,
       np.maximum(w.g9_G[i, k][pos], b["L"][pos])[small])


# ------------------------------------------------------------------------------------------------ observation

@SET
@given(t1=st.floats(-5, 5), t2=st.floats(-5, 5), f1=st.floats(-1, 2), f2=st.floats(-1, 2), q=st.floats(0, 1),
       q2=st.floats(0, 1), kn=st.floats(0, 1), rec=st.floats(0, 1), mc=st.booleans())
def test_observation_functions(t1, t2, f1, f2, q, q2, kn, rec, mc):
    """Observation.ability_mono, known_mono, respond_mem, observed_mem, observed_mono, known_rise_lowers_answer on the
    real `ability`, `known`, `respond` and `response.observed`."""
    lo, hi = sorted((math.exp(t1), math.exp(t2)))
    assert W.ability(lo) <= W.ability(hi)                     # monotone, exactly
    a, b_ = sorted((f1, f2))
    ka, kb = float(W.known(a)), float(W.known(b_))
    assert 0 <= ka <= kb <= W.USE_KNOWN                       # exact: a division by 1 + exp(...) >= 1
    r = float(W.respond(q, kn))
    assert r >= 0
    le("a chance", r, 1.0, 4)
    if q > 1 - W.SLIP and kn < 1:
        le("knowing lowers a chance above 1 - slip", W.respond(q, min(1.0, kn + 0.1)), r, 6)
    o1, o2 = (float(RSP.observed(x, mc, rec)) for x in sorted((q, q2)))
    assert o1 >= 0
    le("observed is monotone", o1, o2, 6)
    le("observed is a chance", o2, 1.0, 6)
    if mc:
        assert o1 >= RSP.chance()                             # c + (1 - c) x something >= 0, exactly


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS))
def test_answer_chance_bounds(seed, days):
    """Observation.q_mem, observed_mem through a real school day: every answer chance `attempt` computes is in [0, 1]
    and, on multiple choice, at least the chance level."""
    w = world_after(seed, days)
    seen = []
    orig = W.RSP.observed

    def rec(q, mc, *r, **kw):
        out = orig(q, mc, *r, **kw)
        seen.append((np.asarray(out, float).ravel(), np.broadcast_to(mc, np.shape(out)).ravel()))
        return out
    W.RSP.observed = rec
    try:
        W.school_day(w)
    finally:
        W.RSP.observed = orig
    assert seen
    p = np.concatenate([s[0] for s in seen])
    mc = np.concatenate([s[1] for s in seen]).astype(bool)
    assert (p >= 0).all() and (p[mc] >= RSP.chance()).all()
    le("an answer chance", p, 1.0, 6)


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), conf=st.floats(0.01, 0.99))
def test_correction_never_switches_on(seed, days, conf):
    """Observation.misAfter_le, fires_after_imp, fires_switched_off: after `correct_error` the fragment answers a trap
    item only if it answered before; the priority never rises where it was at or above its floor."""
    w = world_after(seed, days)
    L = w.limit()
    ks = [k for k in range(W.K) if w.prim_of[k] >= 0 and k % W.PER_DOMAIN < 8 and k // W.PER_DOMAIN in W.TAUGHT]
    for k in ks[:6]:
        items = w.practice_items[k, :w.practice_n[k]]
        traps = items[w.item_trap[items]]
        if not len(traps):
            continue
        item = int(traps[0])
        i = np.arange(W.N_LEARNERS)
        kk = np.full(len(i), k)
        it = np.full(len(i), item)
        frac = w.theta[i, k] / L[i, k]
        before = W.fires(w, i, kk, it, frac)
        c = w.item_ctx[item]
        mis0 = W.mis_get(w, i, kk, c).copy()
        pk = w.prim_peak[i, np.maximum(w.prim_of[k], 0), c]
        w2 = copy.deepcopy(w)
        W.correct_error(w2, i, kk, it, np.full(len(i), conf), L)
        after = W.fires(w2, i, kk, it, frac)
        assert not (after & ~before).any()
        ok = mis0 >= W.MIS_FLOOR * pk
        assert (W.mis_get(w2, i, kk, c)[ok] <= mis0[ok]).all()   # max(floor, mis x a share <= 1), exactly


# ------------------------------------------------------------------------------------------------ the school day

@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS))
def test_school_day_calls(seed, days):
    """Memory.decayTo's call structure (README, "The call structure is part of the spec"): a real school day calls
    `decay_to` once, at the day's calendar time, before any lesson or attempt; every attempt of the day runs at that
    calendar time (so a component's practice gap is 0 after its first attempt of the day)."""
    w = world_after(seed, days)
    cal = W.calendar(w.day)
    events = []
    dec, les, att = W.decay_to, W.lessons, W.attempt

    def dec_rec(w_, c):
        events.append(("decay", c))
        return dec(w_, c)

    def les_rec(w_, *a, **kw):
        events.append(("lesson", None))
        return les(w_, *a, **kw)

    def att_rec(w_, *a, **kw):
        events.append(("attempt", W.calendar(w_.day)))
        return att(w_, *a, **kw)
    W.decay_to, W.lessons, W.attempt = dec_rec, les_rec, att_rec
    try:
        W.school_day(w)
    finally:
        W.decay_to, W.lessons, W.attempt = dec, les, att
    kinds = [e[0] for e in events]
    assert kinds.count("decay") == 1 and kinds[0] == "decay", kinds[:5]
    assert events[0][1] == cal
    assert all(c == cal for k, c in events if k == "attempt")
    assert "attempt" in kinds
    assert w.decay_cal == cal


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS))
def test_school_day_effort_once(seed, days):
    """SchoolDay.taus_fixed, effort_ignores_outcomes: in a real school day effort is computed once per taught domain,
    and slot j's attempt gets that tau less a constant times j, whatever the earlier slots returned."""
    w = world_after(seed, days)
    calls, passed = [], []
    eff, att = W.effort, W.attempt

    def eff_rec(w_, idx, d):
        out = eff(w_, idx, d)
        calls.append((d, np.asarray(idx).copy(), out.copy()))
        return out

    def att_rec(w_, idx, d, *a, **kw):
        passed.append((d, np.asarray(idx).copy(), np.asarray(kw.get("tau")).copy()))
        return att(w_, idx, d, *a, **kw)
    W.effort, W.attempt = eff_rec, att_rec
    try:
        W.school_day(w)
    finally:
        W.effort, W.attempt = eff, att
    assert [c[0] for c in calls] == list(W.TAUGHT)
    dec = None
    for d, idx, tau in calls:
        slot = 0
        for d2, idx2, tau2 in passed:
            if d2 != d:
                continue
            got = tau2 - tau[idx2]
            if slot == 0:
                assert (got == 0).all()                       # the day's effort itself
            else:
                step, scale = -got / slot, np.abs(tau).max() + 1
                dec = step[0] if dec is None else dec
                eq("effort falls by one constant a slot", step, dec, 8, scale)
            slot += 1


@SET
@given(seed=st.integers(0, 1), days=st.sampled_from(DAYS), delta=st.floats(0.05, 2.0), d_i=st.integers(0, 3))
def test_helplessness_reaches_effort_next_day(seed, days, delta, d_i):
    """SchoolDay.helpless_ignores_today, helpless_next: helplessness moved during a day does not reach that day's
    effort; helplessness at the day's start shifts its effort by exactly its change; at the day's end it is multiplied
    by HELP_DECAY."""
    d = W.TAUGHT[d_i]
    w0 = world_after(seed, days)
    taus = {}
    for tag, bump_now, bump_mid in (("base", 0.0, 0.0), ("start", delta, 0.0), ("mid", 0.0, delta)):
        w = copy.deepcopy(w0)
        w.helpless[:, d] += bump_now
        rec = []
        eff, att = W.effort, W.attempt
        done = [False]

        def eff_rec(w_, idx, dd):
            out = eff(w_, idx, dd)
            rec.append((dd, out.copy()))
            return out

        def att_mid(w_, idx, dd, *a, **kw):
            r = att(w_, idx, dd, *a, **kw)
            if dd == d and not done[0] and bump_mid:
                w_.helpless[:, d] += bump_mid
                done[0] = True
            return r
        W.effort, W.attempt = eff_rec, att_mid
        try:
            h_pre = w.helpless.copy()
            W.school_day(w)
        finally:
            W.effort, W.attempt = eff, att
        taus[tag] = (dict(rec), h_pre, w.helpless.copy())
    base = taus["base"][0][d]
    eq("helplessness shifts effort by its change", taus["start"][0][d], base - delta, 16, np.abs(base).max() + delta + 1)
    assert np.array_equal(taus["mid"][0][d], base)
    for dd in W.TAUGHT:
        if dd != d:
            assert np.array_equal(taus["mid"][0][dd], taus["base"][0][dd])
    # the end of the day: h(t + 1) = HELP_DECAY (h(t) + the day's attributions); a bump in the day adds HELP_DECAY x bump
    hb, hm = taus["base"][2][:, d], taus["mid"][2][:, d]
    gap = hm - hb
    eq("the day's end", np.median(gap), W.HELP_DECAY * delta, 8, np.abs(hm).max() + 1)


# ------------------------------------------------------------------------------------------------ E3

@SET
@given(a=st.floats(0.05, 4), b=st.floats(-4, 4), c=st.floats(0, 0.4), dd=st.floats(0.5, 1.0), Sm=st.floats(-6, 6),
       v=st.floats(1e-6, 10), y=st.sampled_from([0.0, 1.0]))
def test_e3_step(a, b, c, dd, Sm, v, y):
    """E3.J_pos, g_sign, post_var on `e3_core.step` (moment matching): J > 0, g has the sign of y - P, and the
    moment-matched variance 1 / (1/v + J) = v - v^2 J_o lies in [(1 - 0.95) v, v]."""
    d = max(dd, c + 0.05)
    g, J = GS.step(np.array([a]), np.array([b]), np.array([c]), np.array([d]), np.array([Sm]), np.array([v]),
                   np.array([y]), True)
    g, J = float(g[0]), float(J[0])
    assert J > 0
    assert (g >= 0) if y == 1 else (g <= 0)
    post = 1 / (1 / v + J)
    Jo = J / (1 + v * J)
    eq("posterior variance", post, v - v * v * Jo, 8, v)
    le("posterior variance, below", (1 - 0.95) * v, post, 8, v)
    assert post <= v                                          # 1 / (1/v + J) with J > 0


def _e3_world():
    import test_e3_re as R
    E.set_forgetting(None)                                   # ACT-R, E3's default law
    at, m = R.world()
    m.meta.pop("gap", None)                                  # the defaults: no gap term,
    m.meta["decay_read"] = False                             # the lazy decay
    return at, m


@SET
@given(row=st.integers(0, 10_000), shift_days=st.sampled_from(DAYS))
def test_e3_filter_lazy_read(row, shift_days):
    """E3.predictive_ignores_gap, update_prec on `run_filter`: moving a learner's later answers later (same order)
    leaves the moved answer's predictive mean, variance and P exactly as they were; with decay_read on the same move
    changes them (the test can see a change)."""
    at, m = _e3_world()
    ob = at.ob
    j = row % at.n
    if at.step[j] == 0:
        return
    l = at.l[j]
    mv = (at.l == l) & (np.arange(at.n) >= j)
    t2 = ob.t.copy()
    t2[mv] += shift_days * E.DAY
    ob2 = E.Obs(ob.l, ob.i, ob.k, ob.y, t2, ob.mc, ob.help)
    at2 = E.Att(ob2)
    assert np.array_equal(at2.ob.t, t2) and np.array_equal(at2.l, at.l)
    o1, o2 = E.run_filter(at, m), E.run_filter(at2, m)
    for key in ("m", "v", "P"):
        assert o1[key][j] == o2[key][j], key
    assert (o1["hist"]["q"] > 0).all()
    m.meta["decay_read"] = True
    p1, p2 = E.run_filter(at, m)["P"][j], E.run_filter(at2, m)["P"][j]
    m.meta["decay_read"] = False
    assert p1 != p2


def _one_learner(m, items, ys, gap_days, law):
    """One learner, one component: answers `items` at one time, then a last answer `gap_days` later. Returns the last
    answer's (m, v, P) under the lazy read and under decay_read, and the evidence (q, s) the earlier answers left."""
    E.set_forgetting(law)
    n = len(items)
    t = np.r_[np.full(n - 1, 40 * E.DAY), 40 * E.DAY + gap_days * E.DAY]
    ob = E.Obs(np.zeros(n, np.int64), np.asarray(items, np.int64), np.zeros(n, np.int64), np.asarray(ys, float), t,
               np.zeros(n, bool), np.zeros(n, np.int8))
    at = E.Att(ob)
    out = {}
    for arm, dr in (("lazy", False), ("read", True)):
        o = E.run_filter(at, m, adf=True, decay_read=dr)
        out[arm] = (float(o["m"][-1]), float(o["v"][-1]), float(o["P"][-1]))
    h = E.run_filter(E.Att(ob.subset(np.arange(n - 1))), m, adf=True, decay_read=False)["hist"]
    out["q"], out["s"] = float(h["q"][-1]), float(h["s"][-1])
    E.set_forgetting(None)
    return out


@settings(SET, max_examples=80)
@given(mu=st.floats(-1.5, 0.5), w=st.floats(0.3, 1.5), d=st.floats(0.1, 1.0),
       its=st.lists(st.tuples(st.floats(0.3, 2.5), st.floats(-2.5, 2.5), st.floats(0, 0.3), st.floats(0.85, 1.0)),
                    min_size=2, max_size=2),
       pre=st.lists(st.tuples(st.integers(0, 1), st.sampled_from((0, 1, 1))), min_size=1, max_size=6),
       gap=st.floats(0.0, 200.0), law=st.sampled_from(("actr", "pow", "exp")))
def test_e3_decay_read_forecast(mu, w, d, its, pre, gap, law):
    """E3.predictive_mean_decay_one and predictive_mean_decay_le on `run_filter`, one component: decaying the evidence
    to the answer's time before the read (decay_read) leaves the forecast unchanged at a zero gap, and after a gap
    never raises it when the evidence lies at or above the prior (e = s - mu q >= 0): the predictive mean does not
    rise, and P does not rise while the decayed mean plus the practice term is at or above the item's difficulty
    (below it the wider variance can lift P). With e < 0 the decayed forecast rises toward the prior; not asserted."""
    its = [(a, b, c, max(dd, c + 0.05)) for a, b, c, dd in its]
    prior = GS.Prior("dense", np.array([mu]), np.array([d]), W=np.array([[w]]), name="test")
    m = E.Model(K=1, a=np.array([x[0] for x in its]), b=np.array([x[1] for x in its]),
                c=np.array([x[2] for x in its]), d=np.array([x[3] for x in its]), beta=0.15, prior=prior,
                a_ref=np.ones(1), b_ref=np.zeros(1), c_cr=0.02, d_cr=0.97)
    m.meta.pop("gap", None)
    m.meta.pop("re", None)
    items, ys = [p[0] for p in pre] + [1], [p[1] for p in pre] + [1]
    o0 = _one_learner(m, items, ys, 0.0, law)
    assert o0["lazy"] == o0["read"]
    o = _one_learner(m, items, ys, gap, law)
    if o["s"] - mu * o["q"] < 0:
        return
    (ml, _, pl), (mr, _, pr) = o["lazy"], o["read"]
    scale = abs(ml) + abs(mu) + abs(o["s"]) + 1
    le("a decayed mean", mr, ml, 16, scale)
    if mr + m.beta * math.log(1 + len(pre)) >= m.b[1]:
        le("a decayed forecast", pr, pl, 16, scale)


# ------------------------------------------------------------------------------------------------ the claim readers

# The claim readers find where a curve crosses the cut by iteration (brentq in `decide`, Newton in `_lapse_tail`), and the
# error of a root is the curve's rounding over its slope there. So two masses that are equal, or ordered, on paper are
# compared to the solver's precision, not to a count of roundings: ROOT is that precision, not slack on the claim.
ROOT = 1e-9


def _pool(seed: int):
    """A random monotone 4PL pool (the shape claim_reader's Domain4PL takes); seeded, so derandomized with the test."""
    rng = np.random.default_rng(seed)
    m = 5
    return CR.Domain4PL(rng.uniform(0.4, 2.5, m), rng.normal(0.0, 1.2, m), rng.uniform(0.0, 0.3, m),
                        rng.uniform(0.82, 1.0, m))


def _design(rng, n: int):
    """Design rows in FEATURES order, in the ranges the features take (NEW and OLD never both on)."""
    rec = rng.integers(0, 3, n)
    return np.column_stack([np.ones(n), rng.integers(0, 2, n), (rec == 1).astype(float), (rec == 2).astype(float),
                            rng.uniform(-0.5, 0.5, n), rng.uniform(-0.3, 0.3, n), rng.uniform(0, 4, n),
                            rng.uniform(0, 4, n)])


@SET
@given(seed=st.integers(0, 10**6), s=st.floats(-4.0, 6.0),
       p=st.lists(st.floats(1e-4, 0.999), min_size=2, max_size=8), v=st.floats(0.02, 0.5))
def test_claim_lapse_threshold(seed, s, p, v):
    """ClaimReader.lapse_event_iff, cutAdj_mono, cutAdj_ge, lapseScore_between on `_lapse_tail`: with no posterior
    spread (sd 0) the node's tail at the cut is the indicator of D = (1 - p) f(s) + p floor >= cut, which lies between
    the floor and f(s); with spread, the tail never rises with the lapse and never exceeds `decide`'s mass."""
    d = _pool(seed)
    cut = CR.CUT
    if not d.low < cut < d.high:
        return
    p = np.sort(np.asarray(p))
    f = float(d.score(s))
    D = (1 - p) * f + p * d.low
    le("lapse score, below", d.low, D, 6)
    le("lapse score, above", D, f, 6)
    one = np.array([s])
    for j in range(len(p)):
        if abs(D[j] - cut) <= 1e-7:                           # which side the root falls is the solver's question here
            continue
        t = float(CR._lapse_tail(d, one, np.array([0.0]), p[None, [j]], np.array([cut]))[0])
        assert t == float(D[j] >= cut), (t, D[j])
    sd = np.array([math.sqrt(v)])
    tails = np.array([float(CR._lapse_tail(d, one, sd, p[None, [j]], np.array([cut]))[0]) for j in range(len(p))])
    assert (np.diff(tails) <= ROOT).all()
    e3 = float(CR.decide(d, s, v, 1)["mass"])
    assert (tails <= e3 + ROOT).all() and ((tails >= 0) & (tails <= 1)).all()


@SET
@given(seed=st.integers(0, 10**6))
def test_claim_lapse_mass(seed):
    """ClaimReader.lapseMass_mem, node_pos, lapseMass_le_e3, lapseMass_lt_e3, lapseMass_mono_s, mass_raise_pos,
    mass_raise_neg, lapseMass_floor on `lapse_mass` with LAPSE-RLC's fitted theta and sigma: the mass is a probability,
    every lapse node lies in (0, 1), the mass is at most `decide`'s E3 mass at the same posterior (strictly where that
    mass is away from 0 and 1 and the lapse away from 0), it never falls with the posterior mean, raising one design
    input moves it against the sign of that input's coefficient, and with the cut at the floor it is E3's."""
    rng = np.random.default_rng(seed)
    d = _pool(seed)
    if not d.low < CR.CUT < d.high:
        return
    n = 6
    s, v = rng.normal(2.0, 1.5, n), rng.uniform(0.02, 0.4, n)
    cells = {"k": np.zeros(n, np.int64), "s": s, "v": v}
    X = _design(rng, n)
    m, p = CR.lapse_mass(cells, {0: d}, X)
    e3 = CR.decide(d, s, v)["mass"]
    assert ((m >= 0) & (m <= 1)).all() and ((p > 0) & (p < 1)).all()
    assert (m <= e3 + ROOT).all()
    away = (e3 > 0.01) & (e3 < 0.99) & (p.min(1) > 1e-3)
    assert (m[away] < e3[away]).all()
    m2, _ = CR.lapse_mass({**cells, "s": s + rng.uniform(0.0, 1.0, n)}, {0: d}, X)
    assert (m2 >= m - ROOT).all()
    theta = np.asarray(CR.LAPSE_RLC["theta"])
    for i in range(1, len(CR.FEATURES)):
        X2 = X.copy()
        X2[:, i] += rng.uniform(0.05, 1.0)
        m3, _ = CR.lapse_mass(cells, {0: d}, X2)
        if theta[i] > 0:
            assert (m3 <= m + ROOT).all(), CR.FEATURES[i]
        elif theta[i] < 0:
            assert (m3 >= m - ROOT).all(), CR.FEATURES[i]
    mf, _ = CR.lapse_mass(cells, {0: d}, X, cut=d.low)
    ef = CR.decide(d, s, v, cut=d.low)["mass"]
    assert np.allclose(mf, ef, rtol=0, atol=ROOT)


def _cohort(seed: int):
    import test_claim_reader as TCR
    return TCR.world(seed=seed, nl=3, ndom=1)


@SET
@given(seed=st.integers(0, 10**6), cell=st.integers(0, 10**6))
def test_claim_lapse_features(seed, cell):
    """ClaimReader.LI_bounds, LI_mono_E, LI_no_answers, CI_mono_O, isNew_add_isOld, taught_reference, isNew_on,
    isOld_on, nb2_mem, lcount_mono on `lapse_features` (a constructed cohort, no simulator run): |LI| < 1 and LI = 0
    for a learner with no unannounced answer that day; NEW and OLD are never both on, both off while the component is
    taught, NEW on for 0 <= rec <= N and OLD for rec > N; nb2 is 0 or 1; log(1 + n_u) >= 0; and one more unannounced
    error on a cell (its answers fixed) never lowers that learner's LI that day or the cell's CI."""
    cells, curves, nbr = _cohort(seed)
    F = CR.lapse_features(cells, curves, nbr)
    N = CR.LAPSE_RLC["N"]
    rec, nu = np.asarray(cells["rec"], float), np.asarray(cells["n_u"], float)
    assert (np.abs(F["LI"]) < 1).all()
    key = np.stack([cells["l"], cells["day"]], 1)
    for lk in np.unique(key, axis=0):
        mm = (key == lk).all(1)
        if nu[mm].sum() == 0:
            assert (F["LI"][mm] == 0).all()
    assert (F["NEW"] + F["OLD"] <= 1).all()
    assert ((F["NEW"][rec < 0] == 0) & (F["OLD"][rec < 0] == 0)).all()
    assert (F["NEW"][(rec >= 0) & (rec <= N)] == 1).all() and (F["OLD"][rec > N] == 1).all()
    assert np.isin(F["nb2"], (0.0, 1.0)).all() and (F["lnu"] >= 0).all() and np.allclose(F["lnu"], np.log1p(nu))
    can = np.flatnonzero(np.asarray(cells["x_u"]) >= 1)
    if not can.size:
        return
    i = int(can[cell % can.size])
    c2 = {k: np.array(x, copy=True) for k, x in cells.items()}
    c2["x_u"] = np.asarray(c2["x_u"], float)
    c2["x_u"][i] -= 1
    F2 = CR.lapse_features(c2, curves, nbr)
    same = (key == key[i]).all(1)
    le("one more error, the learner's load", F["LI"][same], F2["LI"][same], 6)
    le("one more error, the component's load", F["CI"][i], F2["CI"][i], 6)


@SET
@given(seed=st.integers(0, 10**6))
def test_claim_reader_verdicts(seed):
    """ClaimReader.lapse_nb0, lapse_issue_iff, lapse_review_iff, verdict_ineligible, lapse_is_mass_rule,
    rival_lapse_issue_e3, e3_issue_mass, default_unannounced on `read_claims` (a constructed cohort): with no taught
    neighbour LAPSE-RLC's mass and decisions are E3's exactly; with one it issues exactly where the cell has an answer
    and mass - tau clears the band, and reviews exactly where it is within the band; no cell without an answer is
    issued or reviewed under either reader; where LAPSE-RLC issues, E3 issues or reviews; E3 issues only at mass >= tau
    and withholds an eligible cell only below it; the default reader is LAPSE-RLC, unannounced."""
    cells, curves, nbr = _cohort(seed)
    lap = CR.read_claims(cells, curves, nbr, reader="lapse-rlc", interval=False)
    e3 = CR.read_claims(cells, curves, nbr, reader="e3", interval=False)
    assert CR.CLAIM_READER == "lapse-rlc" and lap["condition"] == "unannounced" and e3["condition"] == "announced"
    nb, n = np.asarray(cells["nb"]), np.asarray(cells["n"], float)
    m0 = nb == 0
    for x in ("mass", "issue", "unresolved"):
        assert np.array_equal(lap[x][m0], e3[x][m0])
    m = ~m0
    el = n >= 1
    gap = lap["mass"] - CR.TAU
    assert np.array_equal(lap["issue"][m], (el & (gap > CR.REVIEW_BAND))[m])
    assert np.array_equal(lap["unresolved"][m], (el & (np.abs(gap) <= CR.REVIEW_BAND))[m])
    for o in (lap, e3):
        assert not (o["issue"] | o["unresolved"])[~el].any()
    assert (e3["issue"] | e3["unresolved"])[lap["issue"] & m].all()
    wh = el & ~e3["issue"] & ~e3["unresolved"]
    assert (e3["mass"][e3["issue"]] >= CR.TAU - ROOT).all() and (e3["mass"][wh] < CR.TAU + ROOT).all()


# Edges a test must reach, or it fails: a claim about floats is only tested where its float edge is drawn.
EDGES = {"test_decay_bounds": ("decay: ret underflows to 0", "decay: ret stays above 0", "decay: theta falls"),
         "test_familiarity_decay_law": ("fam: falls", "fam: kept"),
         "test_peaks_hold_across_steps": ("peaks: theta past peak within a day",),
         "test_ret_bounds_and_antitone": ("ret: normal", "ret: subnormal", "ret: 0")}


TESTS = [test_decay_split_above_floor, test_decay_bounds, test_ret_bounds_and_antitone, test_labile_log_gap,
         test_durable_log_gap, test_familiarity_decay_law, test_peaks_hold_across_steps, test_rises_stop_at_the_limit,
         test_space_first_retrieval_only, test_practice_memory_path, test_practice_gain_bounds,
         test_observation_functions, test_answer_chance_bounds, test_correction_never_switches_on,
         test_school_day_calls, test_school_day_effort_once, test_helplessness_reaches_effort_next_day, test_e3_step,
         test_e3_filter_lazy_read,
         test_e3_decay_read_forecast, test_claim_lapse_threshold, test_claim_lapse_mass, test_claim_lapse_features,
         test_claim_reader_verdicts]


def main() -> int:
    bad = 0
    for t in TESTS:
        try:
            SLACK.clear(), SEEN.clear()
            t()
            missed = [e for e in EDGES.get(t.__name__, ()) if not SEEN[e]]
            assert not missed, f"never reached: {missed}"
            print(f"PASS  {t.__name__}" + "".join(f"\n        {n}: {u:.2g} of {m} roundings" for n, (u, m) in SLACK.items())
                  + "".join(f"\n        {e}: {SEEN[e]}" for e in EDGES.get(t.__name__, ())))
        except Exception:
            bad += 1
            print(f"FAIL  {t.__name__}")
            traceback.print_exc(limit=3)
    print(f"SPEC PROPERTY TESTS {'PASS' if not bad else 'FAIL'}: {len(TESTS) - bad} of {len(TESTS)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
