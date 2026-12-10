"""Checks against the real simulator code for formal/supports/LearnerSimSupports/OpenProofsCL.lean (issues #300, #301).

Every assumption the Lean file makes about the code is checked here by calling the real functions in model/world.py
(attempt, elements, capacity, rich_score) on a small built world, or by a short run of school_day. Nothing here
reads a band or a target value.

    cd <repo> && OMP_NUM_THREADS=1 python3 -m pytest formal/supports/tests/test_open_proofs_cl.py -q

#300 'extraneous load as task design'
  test_chunk_route_ignores_ext          the chunked route pays no item_ext (world.py:2941): theta gains of a chunked
                                        attempt are identical for item_ext 0 and 2 (chunk_route_ignores_ext)
  test_rival_switch_reads_ext_on_route  with EXT_ALL_ROUTES = 1 the chunked gain falls by exp(-GAMMA_L x the extra
                                        overload), strictly where capacity < .3 + item_ext (rival_chunk_route_strict)
  test_rival_inert_assisted_or_hinted   with the switch on, assisted or hinted chunked attempts still pay nothing
                                        (rival_inert_assisted, rival_inert_hinted)
  test_presentation_contrast_vanishes   off the route, the gain ratio between presentations item_ext e and 0 is
                                        exp(-GAMMA_L (max(0, load + e - cap) - max(0, load - cap))), so 1 for every
                                        learner with load + e <= cap (presentation_contrast_vanishes)
  test_short_items_pay_ext              short items pay item_ext too (time channel at high capacity), and the chunked
                                        route's time is RT_CHUNK whatever item_ext, even with EXT_ALL_ROUTES = 1
  test_capacity_transcription           capacity = 3 + .8 b + .25 day / 180 at the defaults (world.py:1461)
  test_run_reaches_low_capacity_route   a short run logs chunked attempts on items with item_ext > 0 by learners
                                        whose capacity is below .3 + item_ext: the separating set is not empty
#301 'context-dependent chunk retrieval'
  test_composites_one_context           every composite item is school-framed (item_ctx 0) and answered as
                                        constructed response (COMPOSITE_CR), so attempt() shows a procedure in one
                                        context only (riv_eq_cur)
  test_attempt_composite_ignores_context  planting item_ctx 1 and item_mc on every composite item, or forcing
                                        fmt='mc', leaves attempt() byte-identical (theta, route, correct, rt)
  test_rich_score_chunk_effect          rich_score uses a formed chunk in a setting never practised: the logit moves
                                        by exactly ability(level') - ability(level) - GAMMA_R (overload' - overload),
                                        and the cascade keeps its sign pathwise (rich_chunk_raises_level,
                                        cascade_score_mono)
  test_rich_chunk_can_raise_load        the mean replacement keeps sum theta, not sum theta / L: a chunk can raise the
                                        rich task's element count (rich_chunk_load_witness)
  test_run_reaches_rich_chunks          a short run forms chunks lying inside P5/P6 rich tasks
"""
import copy
import os
import sys
from pathlib import Path

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parents[3]
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
os.environ.setdefault("OMP_NUM_THREADS", "1")
for p in (MODEL / "lab", MODEL / "emulator", MODEL / "evaluator", MODEL):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
_cwd = os.getcwd()
os.chdir(MODEL)
import world as W  # noqa: E402

os.chdir(_cwd)

N = 60
HSET = settings(max_examples=25, deadline=None)


_BASE = {}


def _base():
    if "w" not in _BASE:
        old = W.N_LEARNERS
        W.N_LEARNERS = N
        try:
            _BASE["w"] = W.build(0)
        finally:
            W.N_LEARNERS = old
    return _BASE["w"]


@pytest.fixture(autouse=True)
def _small_world():
    old, old_ext = W.N_LEARNERS, W.EXT_ALL_ROUTES
    W.N_LEARNERS = N
    yield
    W.N_LEARNERS, W.EXT_ALL_ROUTES = old, old_ext


def test_defaults_this_file_rests_on():
    """The switches whose default values the Lean transcription assumes (world.py line numbers in the comments)."""
    assert W.EXT_ALL_ROUTES == 0          # world.py:921
    assert W.R407_NEW == 0                # world.py:721  chunked time is RT_CHUNK (3221)
    assert W.CHUNK_1104 == 0              # world.py:913  rich_score's mean replacement (4365-4369)
    assert W.COND_LEVEL == 0 and W.CARRY_KAPPA == 0  # world.py:827-828  capacity's plain branch (1461)
    assert W.R188_EI == 0                 # world.py:1137 red does not read n_un
    assert W.R188_RED == 2                # world.py:1117 red is added outside the max (2991-2992), 0 unassisted
    assert W.COMPOSITE_CR == 1            # world.py:677  composites never multiple choice (2946)
    assert W.XFER == 0                    # world.py:917  attempt() is _attempt_direct (4450)
    assert W.EXT_PROBS == (0.6, 0.3, 0.1)  # world.py:725, drawn per item at 1591


def _composite(w, e):
    lo = W.K * W.ITEMS_PER_COMP + e * W.COMPOSITE_ITEMS
    return np.arange(lo, lo + W.COMPOSITE_ITEMS)


def _plant(w, e, fracs, b, route):
    """theta on e's components (fractions of k_tilde), capacity via b, route on or off (pK 1: the draw
    rng.random() < pK at world.py:2747 is always true)."""
    comps = list(w.hyper[e][1])
    for j, c in enumerate(comps):
        w.theta[:, c] = fracs[j] * w.k_tilde[:, c]
    w.b[:] = b
    w.disc[:, e] = route
    w.pK[:, e] = 1.0 if route else 0.0
    w.prof[:, e] = W.PROF0 if route else 0.0  # set with disc on discovery (world.py:3337); the route level reads it
    return comps


def _one_attempt(w, e, ext, all_routes=0):
    x = copy.deepcopy(w)
    x.item_ext[_composite(x, e)] = ext
    W.EXT_ALL_ROUTES = all_routes
    comps = list(x.hyper[e][1])
    th0 = x.theta[:, comps].copy()
    L = x.limit()
    every = np.arange(N)
    W.attempt(x, every, x.hyper[e][0], np.full(N, -1), np.full(N, e), tau=np.full(N, 5.0), help_ok=False,
              log=False, learn=True)
    return x.theta[:, comps] - th0, L, x


def _load(w, e, L):
    """elements() at world.py:2748-2753 for the worked route: n_un, n_auto."""
    comps = list(w.hyper[e][1])
    frac = w.theta[:, comps] / L[:, comps]
    auto = frac > W.auto_at(W.ROLE_AUTO_LOAD)
    un = np.where(auto, 0, 1 + W.E_INNER * np.maximum(0, 1 - frac)).sum(1)
    return un, auto.sum(1)


def _caps(n, lo, hi):
    return np.linspace(lo, hi, n)


# ---------------------------------------------------------------- #300

@HSET
@given(f=st.lists(st.floats(0.05, 0.98), min_size=3, max_size=3), e=st.integers(0, 19), ext=st.integers(1, 2))
def test_chunk_route_ignores_ext(f, e, ext):
    w = copy.deepcopy(_base())
    _plant(w, e, f, _caps(N, -3.0, 2.0), route=True)
    d0, _, _ = _one_attempt(w, e, 0)
    d2, _, _ = _one_attempt(w, e, ext)
    assert np.array_equal(d0, d2)


@HSET
@given(f=st.lists(st.floats(0.05, 0.98), min_size=3, max_size=3), e=st.integers(0, 19), ext=st.integers(1, 2))
def test_rival_switch_reads_ext_on_route(f, e, ext):
    w = copy.deepcopy(_base())
    _plant(w, e, f, _caps(N, -3.0, 2.0), route=True)
    d0, _, x = _one_attempt(w, e, 0, all_routes=1)
    d2, _, _ = _one_attempt(w, e, ext, all_routes=1)
    cap = x.capacity()
    # chunked route: n_un 0, n_auto 1 (world.py:2752-2753); the switch adds item_ext (2941)
    pred = np.exp(-W.GAMMA_L * (np.maximum(0, ext + 0.3 - cap) - np.maximum(0, 0.3 - cap)))
    pos = d0[:, 0] > 1e-12
    assert pos.sum() > N // 2
    np.testing.assert_allclose(d2[pos] / d0[pos], np.repeat(pred[pos, None], d0.shape[1], 1), rtol=1e-9)
    low = pos & (cap < 0.3 + ext)
    assert low.any() and (d2[low, 0] < d0[low, 0]).all()


@HSET
@given(f=st.lists(st.floats(0.05, 0.98), min_size=3, max_size=3), e=st.integers(0, 19), ext=st.integers(1, 2))
def test_rival_inert_assisted_or_hinted(f, e, ext):
    """With EXT_ALL_ROUTES = 1, assisted chunked attempts (world.py:2988) and hinted ones (HINT_REMOVES 2, 3057) pay
    nothing for item_ext <= 2: the gains match item_ext 0 exactly (rival_inert_assisted, rival_inert_hinted)."""
    w = copy.deepcopy(_base())
    _plant(w, e, f, _caps(N, -3.0, 2.0), route=True)
    every = np.arange(N)
    for kw in (dict(assist=np.ones(N, bool)), dict(support=np.full(N, W.HINT))):
        ds = []
        for ext in (0, ext):
            x = copy.deepcopy(w)
            x.item_ext[_composite(x, e)] = ext
            W.EXT_ALL_ROUTES = 1
            comps = list(x.hyper[e][1])
            th0 = x.theta[:, comps].copy()
            W.attempt(x, every, x.hyper[e][0], np.full(N, -1), np.full(N, e), tau=np.full(N, 5.0), help_ok=False,
                      log=False, learn=True, **kw)
            ds.append(x.theta[:, comps] - th0)
        assert np.array_equal(ds[0], ds[1])
        assert (ds[0] > 0).any()  # a hinted failure is a bottom-out with no gain (gen 0, world.py:3230)


@HSET
@given(f=st.lists(st.floats(0.05, 0.98), min_size=3, max_size=3), e=st.integers(0, 19), ext=st.integers(1, 2))
def test_presentation_contrast_vanishes(f, e, ext):
    w = copy.deepcopy(_base())
    _plant(w, e, f, _caps(N, -3.0, 6.0), route=False)
    d0, L, x = _one_attempt(w, e, 0)
    d2, _, _ = _one_attempt(w, e, ext)
    un, na = _load(w, e, L)
    cap = x.capacity()
    load = un + 0.3 * na
    pred = np.exp(-W.GAMMA_L * (np.maximum(0, load + ext - cap) - np.maximum(0, load - cap)))
    pos = d0[:, 0] > 1e-12
    np.testing.assert_allclose(d2[pos] / d0[pos], np.repeat(pred[pos, None], d0.shape[1], 1), rtol=1e-9)
    under = pos & (load + ext <= cap)
    assert np.array_equal(d2[under], d0[under])


def test_short_items_pay_ext():
    """Short items pay item_ext (world.py:2941, route False for short items): at capacity 11 nobody is overloaded,
    so the draws match and rt differs by exactly the t_alg ratio (3219-3222). The chunked route's time is RT_CHUNK
    whatever item_ext, with EXT_ALL_ROUTES 0 or 1 (3221)."""
    w = copy.deepcopy(_base())
    w.b[:] = 10.0
    every = np.arange(N)
    k = W.comp(W.MATHS, 0)
    items = w.practice_items[k, :w.practice_n[k]]
    rts = {}
    for ext in (0, 2):
        x = copy.deepcopy(w)
        x.item_ext[items] = ext
        W.attempt(x, every, W.MATHS, np.full(N, k), np.full(N, -1), tau=np.full(N, 5.0), help_ok=False,
                  log=True, learn=False)
        lg = W.logs(x)
        rts[ext] = (lg["rt"][-N:].astype(float), lg)
    lg = rts[0][1]
    ok = (lg["behav"][-N:] == 0) & ~lg["guess"][-N:] & (lg["help"][-N:] == 0)
    assert ok.sum() > N // 2
    L = w.limit()
    frac = w.theta[:, k] / L[:, k]
    auto = frac > W.auto_at(W.ROLE_AUTO_LOAD)
    un = np.where(auto, 0, 1 + W.E_INNER * np.maximum(0, 1 - frac))
    speed = 0.5 + 0.5 * np.exp(-w.prac_n[:, k] / W.RT_SPEED)
    t0 = W.RT_BASE + W.RT_PER_ELEM * (un + 0.3 * auto) * speed
    t2 = W.RT_BASE + W.RT_PER_ELEM * (un + 2 + 0.3 * auto) * speed
    np.testing.assert_allclose(rts[2][0][ok] / rts[0][0][ok], (t2 / t0)[ok], rtol=1e-5)  # rt is float32 in the log
    # chunked route time
    e = 0
    _plant(w, e, [0.5, 0.5, 0.5], 10.0, route=True)
    out = []
    for ext, allr in ((0, 0), (2, 0), (2, 1)):
        x = copy.deepcopy(w)
        x.item_ext[_composite(x, e)] = ext
        W.EXT_ALL_ROUTES = allr
        W.attempt(x, every, 0, np.full(N, -1), np.full(N, e), tau=np.full(N, 5.0), help_ok=False, log=True,
                  learn=False)
        out.append(W.logs(x)["rt"][-N:])
    assert np.array_equal(out[0], out[1]) and np.array_equal(out[0], out[2])


@HSET
@given(b=st.floats(-3, 3), day=st.integers(0, 359))
def test_capacity_transcription(b, day):
    w = copy.deepcopy(_base())
    w.b[:] = b
    w.day = day
    np.testing.assert_allclose(w.capacity(), 3 + 0.8 * b + 0.25 * day / 180, rtol=1e-12)


@pytest.fixture(scope="module")
def run180():
    """A short run of the real school_day: 400 learners, 180 school days (the first year's school part)."""
    old = W.N_LEARNERS
    W.N_LEARNERS = 400
    try:
        w = W.build(0)
        for _ in range(180):
            W.school_day(w)
        yield w, W.logs(w)
    finally:
        W.N_LEARNERS = old


def test_run_reaches_low_capacity_route(run180):
    w, lg = run180
    W.N_LEARNERS = 400
    i, it, day, r = lg["learner"].astype(int), lg["item"].astype(int), lg["day"].astype(int), lg["route"]
    ext = w.item_ext[it]
    cap = 3 + 0.8 * w.b[i] + 0.25 * day / 180  # capacity at the attempt's day (world.py:1461, 2969)
    low = r & (ext > 0) & (cap < 0.3 + ext)
    assert r.sum() > 0 and low.sum() > 0
    # and short items carry item_ext > 0 in the practice log (the current_form text says composites only)
    assert ((lg["comp"] >= 0) & (ext > 0)).sum() > 0


# ---------------------------------------------------------------- #301

@settings(max_examples=5, deadline=None)
@given(seed=st.integers(0, 2 ** 16))
def test_composites_one_context(seed):
    w = W.build(seed)
    comp_items = np.arange(W.K * W.ITEMS_PER_COMP, len(w.item_ctx))
    assert len(comp_items) == len(w.hyper) * W.COMPOSITE_ITEMS
    assert (w.item_ctx[comp_items] == 0).all()   # world.py:1601: item_ctx needs item_trap, short items only
    assert not w.item_trap[comp_items].any()


@HSET
@given(f=st.lists(st.floats(0.05, 0.98), min_size=3, max_size=3), e=st.integers(0, 19), route=st.booleans(),
       pk=st.floats(0.0, 1.0))
def test_attempt_composite_ignores_context(f, e, route, pk):
    w = copy.deepcopy(_base())
    _plant(w, e, f, _caps(N, -2.0, 2.0), route=route)
    w.pK[:, e] = pk
    every = np.arange(N)
    res = []
    for plant, fmt in ((False, None), (True, None), (False, "mc"), (False, "cr")):
        x = copy.deepcopy(w)
        if plant:
            x.item_ctx[_composite(x, e)] = 1
            x.item_mc[_composite(x, e)] = True
        y = W.attempt(x, every, x.hyper[e][0], np.full(N, -1), np.full(N, e), log=True, learn=True, fmt=fmt)
        lg = W.logs(x)
        res.append((y, x.theta.copy(), x.pK.copy(), lg["route"][-N:], lg["rt"][-N:]))
    for other in res[1:]:
        for a, b in zip(res[0], other):
            assert np.array_equal(a, b)


def _task(w):
    """A 2-component hyperedge plus one more component of the same domain."""
    e = next(ix for ix, (_, comps) in enumerate(w.hyper) if len(comps) == 2)
    comps = list(w.hyper[e][1])
    other = next(c for c in range(W.PER_DOMAIN * w.hyper[e][0], W.PER_DOMAIN * (w.hyper[e][0] + 1)) if c not in comps)
    return e, comps + [other]


def _rich_eta(th, L, cap, scale=1.0):
    """rich_score's logit up to the terms that do not read the chunk (world.py:4365-4384, CHUNK_1104 off,
    task_class None, support False): ability(.5 min + .5 mean) - GAMMA_R max(0, n_un + .3 n_auto - cap)."""
    level = 0.5 * th.min(1) + 0.5 * th.mean(1)
    frac = th / L
    auto = frac > W.auto_at(W.ROLE_AUTO_LOAD)
    un = np.where(auto, 0, 1 + W.E_INNER * np.maximum(0, 1 - frac)).sum(1) * scale
    return W.ability(level) - W.GAMMA_R * np.maximum(0.0, un + 0.3 * auto.sum(1) - cap), un


@HSET
@given(a=st.floats(0.05, 0.60), gap=st.floats(0.02, 0.40), c_extra=st.floats(-0.3, 0.3), b=st.floats(-3, 3))
def test_rich_score_chunk_effect(a, gap, c_extra, b):
    """A formed chunk inside a rich task replaces its components' theta by their mean in every setting
    (world.py:4365-4369); the logit moves by exactly the transcribed amount. The element count is NOT preserved
    when the components' limits differ (sum theta is kept, sum theta / L is not), so the chunk's effect can have
    either sign; the cascade keeps the sign pathwise (wrong_turn at 4389 is monotone in eta)."""
    w = copy.deepcopy(_base())
    w.b[:] = b
    e, task = _task(w)
    vals = np.array([a, a + gap, a + gap / 2 + c_extra]).clip(0.02)
    for c, v in zip(task, vals):
        w.theta[:, c] = v
    L = w.limit()[:, task]
    cap = w.capacity()
    idx = np.arange(N)
    out = {}
    for ch in (False, True):
        for tc in (None, 0):
            x = copy.deepcopy(w)
            x.chunked[:, :] = False
            x.chunked[:, e] = ch
            out[ch, tc] = W.rich_score(x, idx, task, 0, task_class=tc)
    th_n = np.tile(vals, (N, 1))
    th_c = th_n.copy()
    th_c[:, :2] = th_n[:, :2].mean(1, keepdims=True)
    eta_c, un_c = _rich_eta(th_c, L, cap)
    eta_n, un_n = _rich_eta(th_n, L, cap)
    want = eta_c - eta_n
    np.testing.assert_allclose(out[True, None] - out[False, None], want, rtol=1e-9, atol=1e-9)
    # task_class 0: n_un scaled by 2 sigmoid(-psi) (4378-4379), then the cascade, monotone in eta
    sc = 2 / (1 + np.exp(w.psi[idx, 0]))
    want_tc = _rich_eta(th_c, L, cap, sc)[0] - _rich_eta(th_n, L, cap, sc)[0]
    big = np.abs(want_tc) > 1e-9
    d = out[True, 0] - out[False, 0]
    assert (np.sign(d)[big] == np.sign(want_tc[big])).all()
    assert (np.abs(d)[big] >= np.abs(want_tc[big]) - 1e-9).all()


def test_rich_chunk_can_raise_load():
    """A synthetic state where the chunk raises n_un: the lower component has the larger limit."""
    w = copy.deepcopy(_base())
    e, task = _task(w)
    w.theta[:, task] = np.array([0.2, 0.5, 0.4])
    L = w.limit()[:, task]
    th_n = np.tile(np.array([0.2, 0.5, 0.4]), (N, 1))
    th_c = th_n.copy()
    th_c[:, :2] = 0.35
    _, un_c = _rich_eta(th_c, L, w.capacity())
    _, un_n = _rich_eta(th_n, L, w.capacity())
    lower_has_larger_L = L[:, 0] > L[:, 1]
    unauto = (th_n / L < 0.75).all(1) & (th_c / L < 0.75).all(1)
    sel = lower_has_larger_L & unauto
    assert sel.any() and (un_c[sel] > un_n[sel]).all()


def test_run_reaches_rich_chunks(run180):
    """P5/P6's rich tasks (patterns.p5_p6_rich: rng(7), 12 tasks of 3 + 2 components) contain formed chunks after a
    short run, and the setting index of every task is one attempt() never presents."""
    w, _ = run180
    rng = np.random.default_rng(7)
    rng.choice(1500, 400, replace=False)  # p5_p6_rich draws 400 of the full 1,500 learners before the tasks
    tasks = []
    for _ in range(12):
        d1, d2 = rng.choice(W.TAUGHT, 2, replace=False)
        comps = sorted(set(W.comp(d1, q) for q in rng.choice(8, 3, replace=False))
                       | set(W.comp(d2, q) for q in rng.choice(8, 2, replace=False)))
        tasks.append((comps, len(tasks), rng.normal(scale=0.4)))
    inside = 0
    for comps, _, _ in tasks:
        for e, (_, hc) in enumerate(w.hyper):
            if set(hc) <= set(comps):
                inside += int(w.chunked[:, e].sum())
    assert inside > 0
