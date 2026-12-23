#!/usr/bin/env python3
"""The half-life of E3's practice count, a setting off by default (calibrate(practice=..., practice_half_life=...);
estimator.practice_fade, practice_obs, practice_count, Obs.ph).

    python3 checks/test_e3_practice_half_life.py          # exit 1 if any test fails

With the setting an earlier answer on a node counts 2^(-gap / half-life) in place of 1: x = log(1 + the sum of those).
The invariants stated with it, as property tests:

  OFF       with no half-life, or an infinite one, practice_count is the code before the setting, calibrate returns the
            same model with no key added, and the forecasts are the same, bit for bit
  LIMIT     the fading count's own code, at a half-life so long that nothing fades, is that count too, same doubles
  COUNT     the count equals the sum in exact arithmetic, within the roundings the code makes (bound(), derived there)
  BETWEEN   0 <= the fading count <= the count that does not fade, and it is never less at a longer half-life; exact
  PAST      x is 0 at first contact, counts an answer at the same time in full, and does not change when later answers,
            other learners or other nodes are dropped; exact
  ORDER     Att gives each answer the same x whatever order the rows come in; practice_count refuses times that fall
            between a learner's answers on a node, and a NaN gap
  CARRIED   subset, single, units_obs and Att keep the half-life
  STATE     at beta 0 the half-life changes no forecast, bit for bit (the state does not read it); at beta above 0 it does
  LEARNS    on answers whose practice fades, the model calibrated at that half-life forecasts new learners better than
            the one that never fades
  GUARDS    a half-life of 0, below 0 or NaN is refused, and one without practice nodes; a model refuses answers whose
            half-life is not its own
  FAULTS    each fault planted in the code is caught by the test named beside it
  REACH     the drawn cases include equal times, gaps past 1,075 half-lives, subnormal counts, times out of order and one
            learner on many nodes

Not claimed: that an old answer always counts above 0. That is true of real numbers and false of doubles: past about
1,075 half-lives 2^(-gap / half-life) underflows to 0. COUNT covers that region, to the last subnormal digits.
"""
from __future__ import annotations

import copy
import inspect
import math
import sys
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, example, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))
import estimator as E  # noqa: E402
from test_e3_practice_nodes import cal, forecasts, refuses, same, world  # noqa: E402

DAY = 86400.0
U = Decimal(2) ** -53                     # half an ulp, relative
TINY = Decimal(2) ** -1074                # the smallest double above 0
SET = dict(max_examples=8, deadline=None, report_multiple_bugs=False, suppress_health_check=[HealthCheck.too_slow])
QUICK = dict(max_examples=150, deadline=None, report_multiple_bugs=False,
             suppress_health_check=[HealthCheck.too_slow])
TESTS = ["test_off", "test_limit", "test_count", "test_between", "test_past", "test_order", "test_carried", "test_state",
         "test_learns", "test_guards", "test_reach", "test_faults"]


# ---------------------------------------------------------------- cases
# A case: a half-life h (days), a start time, and rows (learner, gap, nodes) in learner-time order. A gap is in seconds,
# or in half-lives, so that the underflow (past 1,022 half-lives subnormal, past 1,075 zero) is drawn at every h.
NODES = [0, 1, 2, 4096, 4097, 9000]
gaps = st.one_of(st.just(("s", 0.0)), st.integers(1, 10 ** 8).map(lambda s: ("s", float(s))),
                 st.floats(0, 1e6).map(lambda s: ("s", s)), st.floats(0, 40).map(lambda e: ("h", e)),
                 st.floats(1000, 1100).map(lambda e: ("h", e)), st.just(("h", 1e5)))
nodes_ = st.one_of(st.just([0]), st.lists(st.sampled_from(NODES), min_size=1, max_size=3, unique=True))
rows = st.lists(st.tuples(st.integers(0, 2), gaps, nodes_), min_size=1, max_size=24)
halves = st.one_of(st.sampled_from([1 / 24, 1.0, 2.0, 32.0]), st.floats(-6, 6).map(lambda e: 10.0 ** e),
                   st.sampled_from([5e-324, 1e-300, 1e300, 1.7e308]))
starts = st.sampled_from([0.0, 1.6e9])
EDGES = [  # always run: equal times; a repeat 1,050 half-lives on (subnormal), then 1,080 (zero); one learner, many nodes
    (2.0, 0.0, [(0, ("s", 0.0), [0])] * 6),
    (1.0, 0.0, [(0, ("h", 0.0), [1]), (0, ("h", 1050.5), [1]), (0, ("h", 1080.0), [1]), (0, ("s", 5.0), [1])]),
    (.5, 1.6e9, [(0, ("s", 3600.0), [k]) for k in list(range(3000, 3012)) * 2]),
]


def table(case):
    h, t0, rs = case
    rs = sorted(rs, key=lambda r: r[0])
    px, t, l, now = np.full((len(rs), 3), -1, np.int64), [], [], {}
    for i, (who, (unit, g), ks) in enumerate(rs):
        px[i, :len(ks)] = ks
        g = g * h * DAY if unit == "h" else g
        now[who] = min(now.get(who, t0) + g, 1e15)               # h may be 1e308 days
        t.append(now[who]), l.append(who)
    return np.array(l, np.int64), px, np.array(t), h


cases = st.tuples(halves, starts, rows)


def on(**kw):
    """@given cases, with EDGES always run."""
    def deco(f):
        for c in EDGES:
            f = example(case=c)(f)
        return settings(**{**QUICK, **kw})(given(case=cases)(f))
    return deco


# ---------------------------------------------------------------- the references
def before(l, px):
    """practice_count as pull request #592 added it, before the setting, copied."""
    M = px >= 0
    a_idx, slot = np.nonzero(M)
    li, k = np.asarray(l, np.int64)[a_idx], px[a_idx, slot]
    o = np.lexsort((k, li))
    st_ = np.ones(len(o), bool)
    st_[1:] = (li[o][1:] != li[o][:-1]) | (k[o][1:] != k[o][:-1])
    n = np.arange(len(o))
    R = np.zeros(px.shape, np.int64)
    R[a_idx[o], slot[o]] = n - np.maximum.accumulate(np.where(st_, n, 0))
    return (np.log1p(R) * M).sum(1) / M.sum(1)


def exact(l, px, t, h):
    """(x, bound) per answer in 40-digit arithmetic, straight from the definition: every earlier answer is discounted
    once, over its whole age.

    The bound. With u = 2^-53, an answer e half-lives old that has passed n later answers' updates carries, relative to
    its share of the sum: per update, exp2 (4 ulps, 8u), one addition and one product (2u); and 3 e ln 2 u, the
    roundings of the gap, of half-life x 86,400 and of their quotient, which the exponent multiplies. So (10 n + 2.08 e)
    u, taken as (11 n + 2.2 e) u for the second-order terms. log1p does not enlarge a relative error of s >= 0, and adds
    4 ulps; the mean over at most 3 nodes adds 3u: 11u, taken as 12u. Where a power or a product is subnormal its error
    is absolute: at most 4 units of 2^-1074 on a power, which up to n answers share, and 1 on each product, over at most
    n updates: 5 n^2, and 8 more for log1p and the mean."""
    with localcontext() as ctx:
        ctx.prec = 40
        hs = Decimal(float(h)) * 86400
        seen, x, b = {}, [], []
        for r in range(len(l)):
            ks, now = [int(k) for k in px[r] if k >= 0], Decimal(float(t[r]))
            tot, err = Decimal(0), Decimal(0)
            for k in ks:
                past = seen.setdefault((int(l[r]), k), [])
                s, e_s = Decimal(0), Decimal(0)
                for j, then in enumerate(past):
                    e, n = (now - then) / hs, len(past) - j
                    if e < 3000:                                  # beyond, the share is under 2^-3000: inside TINY
                        w = Decimal(2) ** -e
                        s, e_s = s + w, e_s + w * (11 * n + Decimal("2.2") * e) * U
                tot += (1 + s).ln() if s > Decimal("1e-18") else s - s * s / 2
                err += e_s + (5 * len(past) ** 2 + 8 * (len(past) > 0)) * TINY
                past.append(now)
            x.append(tot / len(ks))
            b.append((err + 12 * U * tot) / len(ks))
        return x, b


def fade(l, px, t, h):
    return E.practice_count(l, px, t, h)


def bits(a, b):
    return a.dtype == b.dtype and np.array_equal(a, b)


# ---------------------------------------------------------------- the properties
@on()
def prop_off(case):
    l, px, t, _ = table(case)
    x = before(l, px)
    assert bits(E.practice_count(l, px), x)
    for tt, h in ((t, None), (t, math.inf), (None, math.inf)):    # without a finite half-life the times are not read
        assert bits(fade(l, px, tt, h), x)


def test_off():
    prop_off()
    ob, comps, ic, K, I, _ = world(5)
    m0, m1 = cal(ob, ic, K, I, practice=np.arange(I)), cal(ob, ic, K, I, practice=np.arange(I), practice_half_life=math.inf)
    same(m0, m1)
    assert m0.meta.keys() == m1.meta.keys() and "practice_half_life" not in m1.meta
    o0, o1 = E.practice_obs(ob, m0.meta["practice"]), E.practice_obs(ob, m0.meta["practice"], math.inf)
    assert ob.ph is None and o0.ph is None and o1.ph is None
    a, b = forecasts(o0, m0), forecasts(o1, m1)
    assert all(np.array_equal(a[k], b[k]) for k in ("P", "m", "v", "J"))
    m2, m3 = cal(ob, ic, K, I), cal(ob, ic, K, I, practice_half_life=math.inf)
    same(m2, m3)
    assert m2.meta.keys() == m3.meta.keys()


@on()
def test_limit(case):
    l, px, t, _ = table(case)
    for h in (1e300, 1.7e308):                                    # times stop at 1e15 s: every power is exactly 1
        assert bits(fade(l, px, t, h), before(l, px))


@on(max_examples=250)
def test_count(case):
    l, px, t, h = table(case)
    got = fade(l, px, t, h)
    x, b = exact(l, px, t, h)
    with localcontext() as ctx:
        ctx.prec = 40
        for r in range(len(l)):
            assert np.isfinite(got[r]) and abs(Decimal(float(got[r])) - x[r]) <= b[r], (r, got[r], float(x[r]), float(b[r]))


@given(case=cases, longer=st.one_of(st.floats(1, 1e6), st.floats(1, 1.0001)))
@example(case=EDGES[0], longer=2.0)
@example(case=EDGES[1], longer=2.0)
@example(case=EDGES[2], longer=2.0)
@settings(**QUICK)
def test_between(case, longer):
    l, px, t, h = table(case)
    x, y, n = fade(l, px, t, h), fade(l, px, t, h * longer), before(l, px)
    assert (x >= 0).all() and (x <= y).all() and (y <= n).all()


@on()
def test_past(case):
    l, px, t, h = table(case)
    x, seen = fade(l, px, t, h), {}
    for r in range(len(l)):
        ks = [(int(l[r]), int(k)) for k in px[r] if k >= 0]
        if not any(k in seen for k in ks):
            assert x[r] == 0
        for k in ks:
            seen.setdefault(k, []).append(t[r])
        if all(len(set(seen[k])) == 1 for k in ks):               # every earlier answer is at this very time
            assert x[r] == before(l[:r + 1], px[:r + 1])[r]
    for n in {1, len(l) // 2, len(l) - 1} - {0}:
        assert bits(fade(l[:n], px[:n], t[:n], h), x[:n])
    for who in np.unique(l):
        a = l == who
        assert bits(fade(l[a], px[a], t[a], h), x[a])
    for k in np.unique(px[:, 0]):                                 # each node on its own, among rows of one node each
        a = px[:, 0] == k
        assert bits(fade(l[a], px[a, :1], t[a], h), fade(l, px[:, :1], t, h)[a])


@given(seed=st.integers(0, 10 ** 6), h=halves)
@settings(**QUICK)
def test_order(seed, h):
    rng = np.random.default_rng(seed)
    n, I = int(rng.integers(2, 40)), 5
    l, it = rng.integers(0, 3, n), rng.integers(0, I, n)
    t = rng.permutation(n) * float(rng.choice([1.0, 3600.0, 1e6]))    # no two answers at one time, in no order
    ob = E.Obs(l, it, np.zeros(n, np.int64), np.zeros(n), t, np.zeros(n, bool), np.zeros(n, np.int8))
    op = E.practice_obs(ob, np.arange(I)[:, None], h)
    o = np.lexsort((t, l))
    want = fade(l[o], it[o][:, None], t[o], h)
    p = rng.permutation(n)
    for q in (op, op.subset(p)):
        at = E.Att(q)
        assert np.array_equal(at.t, t[o]) and bits(at.x, want)
    a, tt = np.zeros(3, np.int64), np.array([5.0, 5.0, 4.0])
    refuses(lambda: fade(a, a[:, None], tt, h))
    refuses(lambda: fade(a, a[:, None], np.array([1.0, np.nan, 2.0]), h))
    fade(np.array([0, 0, 1]), a[:, None], tt, h)                  # another learner's clock may be behind


def test_carried():
    for seed in range(4):
        ob, comps, ic, K, I, rng = world(seed)
        op = E.practice_obs(ob, np.arange(I)[:, None], 2)
        assert ob.ph is None and op.ph == 2.0
        un = E.unit_level(np.arange(I)[:, None], np.arange(I) % K)
        for o in (op.subset(rng.permutation(len(op))), op.single(), E.units_obs(op, un), E.Att(op).ob,
                  E.Att(E.units_obs(op, un)).ob):
            assert o.ph == 2.0
        assert E.units_obs(ob, un).ph is None and ob.subset(np.arange(3)).ph is None


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_state(seed):
    ob, comps, ic, K, I, _ = world(seed)
    m = cal(ob, ic, K, I)
    nodes = np.arange(I)[:, None]
    m.meta["practice"] = nodes
    m0, m1 = m, copy.copy(m)
    m1.meta = {**m.meta, "practice_half_life": 2.0}
    m0.beta = m1.beta = 0.0
    a, b = forecasts(E.practice_obs(ob, nodes), m0), forecasts(E.practice_obs(ob, nodes, 2), m1)
    assert all(np.array_equal(a[k], b[k]) for k in ("P", "m", "v", "J"))
    m0.beta = m1.beta = .3
    a, b = forecasts(E.practice_obs(ob, nodes), m0), forecasts(E.practice_obs(ob, nodes, 2), m1)
    assert not np.allclose(a["P"], b["P"], atol=1e-6)


def fading_world(seed, h, NL, I=10, K=2, slope=1.5):
    """Answers from an E3-like world whose item practice fades at half-life h (days)."""
    rng = np.random.default_rng(seed)
    par = np.random.default_rng(77)                               # items and loadings: the same in every world
    a, b, lam = par.uniform(.8, 1.4, I), par.normal(.6, .7, I), par.uniform(.6, 1, K)
    L, It, Y, T = [], [], [], []
    for l in range(NL):
        g, u = rng.normal(), rng.normal(0, .5, K)
        past = {}
        for i, t in zip(rng.integers(0, I, 40), np.sort(rng.uniform(0, 40, 40))):
            x = math.log1p(sum(2 ** (-(t - s) / h) for s in past.get(i, [])))
            past.setdefault(i, []).append(t)
            p = .02 + .95 / (1 + math.exp(-a[i] * (lam[i % K] * g + u[i % K] + slope * x - b[i])))
            L.append(l), It.append(i), Y.append(float(rng.random() < p)), T.append(t * DAY)
    It = np.array(It, np.int64)
    n = len(It)
    return E.Obs(np.array(L, np.int64), It, It % K, np.array(Y), np.array(T), np.zeros(n, bool), np.zeros(n, np.int8)), K, I


def test_learns():
    h = 2.0
    ob, K, I = fading_world(1, h, 300)
    new, _, _ = fading_world(2, h, 300)
    ll = {}
    for q in (h, math.inf):
        m = cal(ob, np.arange(I) % K, K, I, practice=np.arange(I), practice_half_life=q)
        assert m.meta.get("practice_half_life") == (h if q == h else None)
        P = forecasts(E.practice_obs(new, m.meta["practice"], q), m)["P"]
        y = E.Att(new).y
        ll[q] = float((y * np.log(P) + (1 - y) * np.log(1 - P)).mean())
    assert ll[h] > ll[math.inf] + .002, ll


def test_guards():
    for bad in (0, 0.0, -0.0, -1, -math.inf, math.nan):
        refuses(lambda: E.practice_fade(bad))
        refuses(lambda: fade(np.zeros(2, np.int64), np.zeros((2, 1), np.int64), np.arange(2.0), bad))
    assert E.practice_fade(None) is None and E.practice_fade(math.inf) is None and E.practice_fade(2) == 2.0
    ob, comps, ic, K, I, _ = world(3)
    refuses(lambda: cal(ob, ic, K, I, practice_half_life=2.0))
    refuses(lambda: cal(ob, ic, K, I, practice=np.arange(I), practice_half_life=0))
    m0, m2 = (cal(ob, ic, K, I, practice=np.arange(I), practice_half_life=h) for h in (math.inf, 2.0))
    n = m0.meta["practice"]
    assert m2.meta["practice_half_life"] == 2.0
    refuses(lambda: forecasts(E.practice_obs(ob, n, 2.0), m0))
    refuses(lambda: forecasts(E.practice_obs(ob, n), m2))
    refuses(lambda: forecasts(E.practice_obs(ob, n, 3.0), m2))
    refuses(lambda: forecasts(ob, m2))
    forecasts(E.practice_obs(ob, n), m0), forecasts(E.practice_obs(ob, n, 2.0), m2)


def test_reach():
    """The generator draws each region the invariants are about (counted over its own draws, EDGES left out)."""
    seen = dict.fromkeys(("equal times", "past 1,075 half-lives", "a subnormal count", "five nodes a learner",
                          "four answers on a node", "two nodes an answer"), 0)

    @given(case=cases)
    @settings(max_examples=600, deadline=None, database=None)
    def count(case):
        l, px, t, h = table(case)
        x = fade(l, px[:, :1], t, h)
        n = np.round(np.expm1(before(l, px[:, :1])))
        prev = {}
        for r in range(len(l)):
            k = (l[r], px[r, 0])
            if k in prev:
                seen["equal times"] += t[r] == prev[k]
                seen["past 1,075 half-lives"] += Decimal(t[r] - prev[k]) > 1075 * Decimal(h) * 86400
            prev[k] = t[r]
        seen["a subnormal count"] += bool(((x > 0) & (x < 2.0 ** -1022)).any())
        seen["five nodes a learner"] += any(len(np.unique(px[l == w])) > 5 for w in np.unique(l))      # -1 is one of them
        seen["four answers on a node"] += bool((n >= 3).any())
        seen["two nodes an answer"] += bool((px[:, 1] >= 0).any())
    count()
    assert all(v > 0 for v in seen.values()), seen
    print("        reach: " + ", ".join(f"{k} {int(v)}" for k, v in seen.items()))


# ---------------------------------------------------------------- planted faults
# (name, function of estimator.py, its text, the fault, the test that must fail)
FAULTS = [
    ("the half-life read as a time constant", "_faded", "np.exp2(-gap", "np.exp(-gap", "test_count"),
    ("the half-life read in hours", "_faded", "(h * DAY)", "(h * DAY / 24)", "test_count"),
    ("the gap rounded to whole days", "_faded", "-gap / (h * DAY)", "-np.floor(gap / DAY) / h", "test_count"),
    ("a discount a few parts in 1e14 off", "_faded", "* w[a]", "* w[a] * (1 + 5e-14)", "test_count"),
    ("the last answer counted undiscounted", "_faded", "(s[a - 1] + 1.0) * w[a]", "s[a - 1] * w[a] + 1.0", "test_count"),
    ("only the last answer counted", "_faded", "(s[a - 1] + 1.0)", "1.0", "test_count"),
    ("subnormal counts flushed to 0", "_faded", "    return s\n", "    return np.where(s < 2.0 ** -1022, 0.0, s)\n", "test_count"),
    ("the gap taken from the row before, whatever its node", "practice_count", "np.asarray(t, float)[a_idx[o]]",
     "np.asarray(t, float)[a_idx]", "test_count"),
    ("an answer discounted at its own node only in its first slot", "practice_count", "R[a_idx[o], slot[o]] = r",
     "R[a_idx[o], slot[o]] = np.where(slot[o] > 0, np.floor(r), r)", "test_count"),
    ("long gaps cut at 1,000 half-lives", "_faded", "-gap / (h * DAY)", "np.maximum(-gap / (h * DAY), -1000.0)", "test_count"),
    ("a floor under the discount", "_faded", "w = np.exp2(-gap / (h * DAY))", "w = np.maximum(np.exp2(-gap / (h * DAY)), 1e-9)",
     "test_count"),
    ("the discount upside down", "_faded", "np.exp2(-gap", "np.exp2(gap", "test_between"),
    ("an answer at the same time not counted", "_faded", "w = np.exp2(-gap / (h * DAY))",
     "w = np.where(gap > 0, np.exp2(-gap / (h * DAY)), 0.0)", "test_past"),
    ("first contact counts itself", "_faded", "s = np.zeros(len(r))", "s = np.ones(len(r))", "test_past"),
    ("ages taken from the log's last answer", "_faded", "w = np.exp2(-gap / (h * DAY))",
     "w = np.exp2(-gap / (h * DAY)) * (1 - 1e-12 * (t.max() > t))", "test_past"),
    ("nothing fades completely at an endless half-life", "_faded", "* w[a]", "* np.minimum(w[a], 1 - 2.0 ** -53)", "test_limit"),
    ("an infinite half-life sent through a fading count", "practice_fade", "return None if h == math.inf else h",
     "return 1e6 if h == math.inf else h", "test_off"),
    ("times out of order accepted", "_faded", "if not (gap >= 0).all():", "if False:", "test_order"),
    ("NaN times accepted", "_faded", "if not (gap >= 0).all():", "if (gap < 0).any():", "test_order"),
    ("the half-life lost at unit grain", "units_obs", "o.px, o.ph = ob.px, ob.ph", "o.px = ob.px", "test_carried"),
    ("a half-life of 0 accepted", "practice_fade", "if not h > 0:", "if h < 0:", "test_guards"),
    ("a NaN half-life accepted", "practice_fade", "if not h > 0:", "if h <= 0:", "test_guards"),
]


def test_faults():
    missed = []
    for name, fn, old, new, test in FAULTS:
        orig = getattr(E, fn)
        src = inspect.getsource(orig)
        assert src.count(old) == 1, f"fault {name!r}: its text is in {fn} {src.count(old)} times"
        try:
            exec(compile(src.replace(old, new), f"<{name}>", "exec"), E.__dict__)
            f = globals()["prop_off" if test == "test_off" else test]
            with np.errstate(all="ignore"):
                f()
            missed.append(f"{name} ({test})")
        except AssertionError:
            pass
        finally:
            setattr(E, fn, orig)
    assert not missed, f"not caught: {missed}"
    print(f"        {len(FAULTS)} planted faults caught")


if __name__ == "__main__":
    fails = 0
    for name_ in TESTS:
        try:
            globals()[name_]()
            print(f"  PASS  {name_}")
        except Exception as err:                                   # noqa: BLE001
            fails += 1
            print(f"  FAIL  {name_}: {type(err).__name__} {str(err)[:900]}")
    print("E3 PRACTICE HALF-LIFE: " + ("all pass" if not fails else f"{fails} failed"))
    sys.exit(1 if fails else 0)
