#!/usr/bin/env python3
"""A delayed reading reads the delayed day (world.today): after decay_to(b, day), answers, tests, rich tasks, restudy and
lessons on the branch b take their item memory, their occasion and their stamps from that day.

    python3 checks/test_delayed_clock.py          # exit 1 if any test fails

A delayed check branches the world, calls decay_to(b, calendar(b.day) + gap) and reads b. decay_to does not move b.day,
and the readings used to take the day from calendar(b.day): forgetting stood a week on while an item practised that day
still had its same-day trace in full, and the delayed test drew the immediate test's occasion state. Needs hypothesis
(checks/requirements-spec.txt). One small world (200 learners, seed 0, 20 school days). Prints pass or fail and counts.

  CLOCK    today(w) is calendar(w.day) at the start, in the middle and at the end of every school day, before the day's
           forgetting has run, and across the summer; so nothing outside a delayed reading changes
  DAY      after decay_to to any later day, a weekend or a day past the summer included, today is that day; a target
           already passed changes nothing
  MOVED    where the target is a school day, every reading on the branch equals, bit for bit, the reading on a branch
           whose school day was moved there (day + k): scores, answers, rich tasks and the state they leave. Weaker than
           "every reading is the delayed day's": working-memory capacity is held still here. It grows with the count of
           school days (World.capacity, .25 a school year), which a delayed reading does not move, so after a jump an
           overloaded learner is read at the practice day's capacity: .007 too low after a week. test_capacity shows it
           is the only difference
  CAPACITY the gap MOVED leaves out, stated as a test: with capacity free, only learners over capacity read differently
  ANY-DAY  on any target, a test equals one told its day (occ_cal), bit for bit, and an item practised on the branch's
           day is read at a lag of the whole gap
  OCCASION with everything but the occasion draw held, the delayed test's occasion differs from the immediate one's
  MUTANTS  each broken clock fails the test named beside it, the code before the fix among them
  REACH    the draws include weekends, a gap of 0 and gaps past the summer
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path[:0] = [str(MODEL), str(MODEL / "evaluator")]
os.chdir(MODEL)
import workarounds as WA  # noqa: E402
import world as W  # noqa: E402

SET = dict(max_examples=20, deadline=None, derandomize=True, database=None, report_multiple_bugs=False,
           suppress_health_check=[HealthCheck.too_slow])
DAY0 = 20                                                 # a Monday, in the first component's block (days 0 to 44)
STATE = ("theta", "fam", "last_prac", "last_seen", "wd_seen", "stab", "rev_day", "wd_rev", "half", "peak", "span")
_WARM = []


def warm():
    """The world after 20 school days, with one item of the first component just answered by everyone."""
    if not _WARM:
        w = W.build(0)
        while w.day < DAY0:
            W.school_day(w)
        W.decay_to(w, W.calendar(w.day))
        answer(w)
        _WARM.append(w)
    return W.branch(_WARM[0])


K0 = W.comp(W.MATHS, 0)
ITEM = K0 * W.ITEMS_PER_COMP


def answer(b):
    """Every learner answers one fixed item of the first component."""
    n = W.N_LEARNERS
    keep = W.short_item
    W.short_item = lambda w, k, idx=None: np.full(len(k), ITEM)
    try:
        return W.attempt(b, np.arange(n), W.MATHS, np.full(n, K0), np.full(n, -1), cued=np.full(n, True), fmt="cr",
                         hints=False)
    finally:
        W.short_item = keep


def restudy(b):
    return W.restudy(b, np.arange(W.N_LEARNERS), K0, item_memory=True)


READINGS = {
    "a test": lambda b: W.test_score(b, W.MATHS, form=5, comps=[K0]),
    "the evaluator's check": lambda b: WA.test_score_items(W, b, W.MATHS, [K0]),
    "an answer": answer,
    "a rich task": lambda b: W.rich_score(b, np.arange(W.N_LEARNERS), [K0, K0 + 1], 0),
    "restudy": restudy,
    "a case lesson": lambda b: W.case_lesson(b, np.arange(W.N_LEARNERS), K0, "tell"),
    "the evaluator's lesson": lambda b: WA.lesson(W, b, np.arange(W.N_LEARNERS), [K0]),
}


def jumped(gap):
    b = warm()
    W.decay_to(b, W.calendar(b.day) + gap)
    return b


def equal(a, b):
    return (a is None and b is None) or np.array_equal(np.asarray(a), np.asarray(b), equal_nan=False)


# ------------------------------------------------------------------------------------------------ the tests
def test_clock():
    for day in range(2 * W.SCHOOL_DAYS):                  # before the day's forgetting, and after it
        prev = W.calendar(day - 1) if day else 0
        for seen in (prev, W.calendar(day)):
            assert W.today(SimpleNamespace(day=day, decay_cal=seen)) == W.calendar(day)
    w = warm()
    w.day = W.SUMMER_AT - 3                                # the last days before the summer and the first after it
    keep, bad = W.decay_to, []

    def spy(x, cal):
        bad.append(W.today(x) != W.calendar(x.day)) if x is w else None
        keep(x, cal)
        bad.append(W.today(x) != W.calendar(x.day)) if x is w else None
    W.decay_to = spy
    try:
        for _ in range(6):
            W.school_day(w, extra=lambda x: bad.append(W.today(x) != W.calendar(x.day)))
            bad.append(W.today(w) != W.calendar(w.day))
    finally:
        W.decay_to = keep
    assert len(bad) >= 24 and not any(bad), f"{sum(bad)} of {len(bad)} readings of the clock are off in school days"


@settings(**{**SET, "max_examples": 300})
@given(day=st.integers(0, 359), gap=st.integers(-30, 400))
def test_day(day, gap):
    cal = W.calendar(day)
    assert W.today(SimpleNamespace(day=day, decay_cal=max(cal, cal + gap))) == max(cal, cal + gap)


def test_moved():
    keep = W.World.capacity
    W.World.capacity = lambda w: 3.0 + 0.8 * w.b + 0.25 * DAY0 / 180

    @settings(**SET)
    @given(k=st.integers(0, 44 - DAY0))
    def p(k):
        for name, read in READINGS.items():
            a, b = jumped(W.calendar(DAY0 + k) - W.calendar(DAY0)), warm()
            b.day += k
            W.decay_to(b, W.calendar(b.day))
            assert equal(read(a), read(b)), f"{name}, {k} school days on"
            for f in STATE:
                assert equal(getattr(a, f, None), getattr(b, f, None)), f"{name}, {k} school days on: {f}"
    try:
        p()
    finally:
        W.World.capacity = keep


def test_capacity():
    a, b = jumped(7), warm()
    b.day += 5
    W.decay_to(b, W.calendar(b.day))
    assert np.allclose(b.capacity() - a.capacity(), 0.25 * 5 / 180, rtol=0, atol=1e-12)
    n, L = np.arange(W.N_LEARNERS), a.limit()
    un, auto = W.elements(a, n, np.full(len(n), K0), np.full(len(n), -1), L)[1:3]
    answer(a), answer(b)
    moved = a.theta[:, K0] != b.theta[:, K0]
    assert moved.any() and not (moved & (un + a.item_ext[ITEM] + 0.3 * auto <= a.capacity())).any()


def test_any_day():
    @settings(**{**SET, "max_examples": 40})
    @given(gap=st.one_of(st.integers(0, 14), st.integers(15, 400)))
    def p(gap):
        cal = W.calendar(DAY0) + gap
        a, b = jumped(gap), jumped(gap)
        assert equal(W.test_score(a, W.MATHS, form=5, comps=[K0]), W.test_score(b, W.MATHS, form=5, comps=[K0], occ_cal=cal))
        lags, keep = [], W.item_lag

        def spy(w, idx, item, c):
            lags.append((c, keep(w, idx, item, c)))
            return lags[-1][1]
        W.item_lag = spy
        try:
            answer(jumped(gap))
        finally:
            W.item_lag = keep
        c, lag = lags[0]
        assert c == cal, f"an answer {gap} days on was read on day {c}, not {cal}"
        if not W.WD_SLEEP:                                 # the clock's seconds between the two answers are under a day
            assert ((lag >= gap) & (lag < gap + 1)).all(), f"an item answered {gap} days before is read at another lag"
    p()


def test_occasion():
    draws, real = [], np.random.default_rng

    def spy(seed=None):
        if isinstance(seed, list) and len(seed) == 4 and seed[1] in (9971, 9977):
            draws.append(tuple(seed))
        return real(seed)
    np.random.default_rng = spy
    try:
        for gap in (0, 1, 5, 7, 30, 365):
            for name in ("a test", "the evaluator's check", "a rich task"):
                draws.clear()
                READINGS[name](jumped(gap))
                assert [d[2] for d in draws] == [W.calendar(DAY0) + gap], f"{name} {gap} days on: occasion {draws}"
    finally:
        np.random.default_rng = real


def test_reach():
    seen = dict.fromkeys(("a weekend", "no gap", "past the summer"), 0)

    @settings(**{**SET, "max_examples": 40})
    @given(gap=st.one_of(st.integers(0, 14), st.integers(15, 400)))
    def p(gap):
        cal = W.calendar(DAY0) + gap
        seen["a weekend"] += cal % 7 > 4 and cal < W.calendar(W.SUMMER_AT - 1)
        seen["no gap"] += gap == 0
        seen["past the summer"] += cal >= W.calendar(W.SUMMER_AT)
    p()
    assert all(seen.values()), seen
    print("        reach: " + ", ".join(f"{k} {int(v)}" for k, v in seen.items()))


MUTANTS = [
    ("the day not moved by decay_to (the code before the fix)", lambda w: W.calendar(w.day),
     ("test_day", "test_moved", "test_any_day", "test_occasion")),
    ("forgetting's day alone, a day behind before the day's forgetting", lambda w: int(w.decay_cal), ("test_clock",)),
    ("a day ahead", lambda w: max(W.calendar(w.day), int(w.decay_cal)) + 1, ("test_clock", "test_day", "test_any_day")),
    ("the school day before a weekend's", lambda w: max(W.calendar(w.day), int(w.decay_cal) - max(int(w.decay_cal) % 7 - 4, 0)),
     ("test_any_day",)),
]


def test_mutants():
    keep, missed = W.today, []
    for name, f, tests in MUTANTS:
        for t in tests:
            W.today = f
            try:
                globals()[t]()
                missed.append(f"{name} ({t})")
            except AssertionError:
                pass
            finally:
                W.today = keep
    assert not missed, f"not caught: {missed}"
    print(f"        {len(MUTANTS)} broken clocks caught")


TESTS = [test_clock, test_day, test_moved, test_capacity, test_any_day, test_occasion, test_reach, test_mutants]

if __name__ == "__main__":
    fails = 0
    for f in TESTS:
        try:
            f()
            print(f"  PASS  {f.__name__}")
        except Exception as err:                           # noqa: BLE001
            fails += 1
            print(f"  FAIL  {f.__name__}: {type(err).__name__} {str(err)[:600]}")
    print("DELAYED CLOCK: " + ("all pass" if not fails else f"{fails} failed"))
    sys.exit(1 if fails else 0)
