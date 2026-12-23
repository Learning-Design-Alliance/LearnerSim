#!/usr/bin/env python3
"""A delayed check ends the day of the last practice before it jumps (world.end_of_day; evaluate.run_arm and
patterns.il_interleaving).

    python3 checks/test_end_of_day.py

The evaluator's delayed checks and interleaving's IL1_d1 / IL1_d30 branch the world on a day that no school_day has
ended and then jump with decay_to. Before end_of_day the gain made that day never entered peak, the floor decay_to
forgets toward, so it was forgotten toward an older, lower floor. Needs hypothesis (checks/requirements-spec.txt). Small
worlds (N 200, seed 0, 30 school days); prints pass or fail per test and counts only, never a target's value.

  E1  end_of_day is school_day's end of the day: from the state school_day reaches at its `extra` hook, end_of_day gives
      the helplessness, chunk flags and chunk days school_day leaves, bit for bit, and its peak when R_INTRINSIC's
      growth (which school_day applies before peak, and a reading does not owe) is off.
  E2  end_of_day draws no random number and does not move the clock: every random generator the world holds, and
      numpy's global one, are in the same state after it; day, decay_cal and theta are unchanged.
  E3  for any theta, peak, pK and helplessness: peak becomes max(peak, theta), helplessness HELP_DECAY times its value,
      a component is chunked once pK >= .5 (chunk_day the current day for the newly chunked only).
  E4  evaluate.run_arm: every delayed check's decay_to starts from a branch that end_of_day has ended (peak >= theta
      everywhere at that call), and the immediate check reads the day unended (no end_of_day before it).
  E5  patterns.il_interleaving: both sittings' decay_to (lags 1 and 30) start from a branch end_of_day has ended.
  E6  the fix acts: with a lesson on the last day, a delayed check differs from one jumped without the day's end
      (end_of_day replaced by a no-op), and the difference is in the direction of the floor (theta at the check no lower
      for any learner, higher for some). The day's end changes 0 to 3 of a check's 8,000 answers here, so on one stream
      of answers a check can come out the same with and without it; the scores are compared on eight streams.
"""
import copy
import os
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path[:0] = [str(MODEL), str(MODEL / "evaluator")]
os.chdir(MODEL)
import world as W  # noqa: E402
import evaluate as E  # noqa: E402
import patterns as P  # noqa: E402

RESULTS = []
_WARM = {}


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def warm(seed=0, days=30):
    if seed not in _WARM:
        w = W.build(seed)
        while w.day < days:
            W.school_day(w)
        _WARM[seed] = w
    return W.branch(_WARM[seed])


def rng_states(w):
    out = {k: copy.deepcopy(v.bit_generator.state) for k, v in vars(w).items() if isinstance(v, np.random.Generator)}
    out["<global>"] = np.random.get_state()[1].copy()
    return out


def same_states(a, b):
    if a.keys() != b.keys():
        return False
    return all(np.array_equal(a[k], b[k]) if k == "<global>" else a[k] == b[k] for k in a)


def e1():
    w = warm()
    got = {}

    def hook(x):  # school_day's `extra` runs just before its end-of-day updates
        c = W.branch(x)
        W.end_of_day(c)
        got.update(helpless=c.helpless.copy(), peak=c.peak.copy(), chunked=c.chunked.copy(), chunk_day=c.chunk_day.copy())

    old = W.R_INTRINSIC
    W.R_INTRINSIC = 0.0
    try:
        W.school_day(w, extra=hook)
    finally:
        W.R_INTRINSIC = old
    ok = all(np.array_equal(got[f], getattr(w, f)) for f in ("helpless", "peak", "chunked", "chunk_day"))
    check("E1 end_of_day is school_day's end of the day", ok)


def e2():
    w = warm()
    W.school_day(w)
    before = rng_states(w)
    day, dc, th = w.day, w.decay_cal, w.theta.copy()
    W.end_of_day(w)
    ok = same_states(before, rng_states(w)) and w.day == day and w.decay_cal == dc and np.array_equal(w.theta, th)
    check("E2 end_of_day draws no random number and leaves the clock", ok, f"({len(before) - 1} generators)")


@settings(max_examples=25, deadline=None, suppress_health_check=[HealthCheck.too_slow])
@given(seed=st.integers(0, 2**31 - 1))
def e3_prop(seed):
    w = warm()
    r = np.random.default_rng(seed)
    shape = w.theta.shape
    w.theta = r.normal(0, 2, shape)
    w.peak = r.normal(0, 2, shape)
    w.pK = r.random(w.pK.shape)
    w.chunked = r.random(w.chunked.shape) < 0.3
    w.helpless = r.random(w.helpless.shape)
    th, pk, pK, ch, hl, cd = (w.theta.copy(), w.peak.copy(), w.pK.copy(), w.chunked.copy(), w.helpless.copy(),
                              w.chunk_day.copy())
    W.end_of_day(w)
    new = (pK >= 0.5) & ~ch
    assert np.array_equal(w.peak, np.maximum(pk, th))
    assert np.array_equal(w.helpless, (0 * hl) if W.HELP_DAY else hl * W.HELP_DECAY)
    assert np.array_equal(w.chunked, ch | (pK >= 0.5))
    assert np.array_equal(w.chunk_day[new], np.full(new.sum(), w.day)) and np.array_equal(w.chunk_day[~new], cd[~new])
    assert np.array_equal(w.theta, th)


def e3():
    try:
        e3_prop()
        check("E3 end_of_day's updates for any state", True)
    except AssertionError as ex:
        check("E3 end_of_day's updates for any state", False, str(ex)[:200])


class Spy:
    """Record, at each decay_to call made from `fn` with `lag` in its frame, whether end_of_day ended that branch."""

    def __init__(self, fn, end_of_day=None):
        self.fn, self.calls, self.ended = fn, [], set()
        self.end_of_day = end_of_day

    def __enter__(self):
        self.dec, self.eod = W.decay_to, W.end_of_day
        spy = self

        def eod(c):
            spy.ended.add(id(c))
            return (spy.end_of_day or spy.eod)(c)

        def dec(c, cal):
            fr = sys._getframe(1)
            if fr.f_code.co_name == spy.fn and "lag" in fr.f_locals:
                spy.calls.append({"lag": fr.f_locals["lag"], "ended": id(c) in spy.ended,
                                  "floor": bool(np.all(c.peak >= c.theta))})
            return spy.dec(c, cal)

        W.decay_to, W.end_of_day = dec, eod
        return self

    def __exit__(self, *a):
        W.decay_to, W.end_of_day = self.dec, self.eod


ARM = {"leaderboard": False, "sessions": [{"day": 0, "ops": [{"op": "lesson"}]}]}
PLAN = {"checks": {"end_day": 0, "delayed_days": [7, 30], "format": "cr", "mc_options": 4}}


def targets(w):
    q = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP + 3)  # ahead of the taught position
    return [W.comp(W.MATHS, q)]


def e4():
    b = warm()
    with Spy("run_arm") as s:
        out = E.run_arm(W, b, ARM, PLAN, targets(b), 0)
    ok = (len(s.calls) == 2 and all(c["ended"] and c["floor"] for c in s.calls)
          and [c["lag"] for c in s.calls] == [7, 30] and "delayed_7" in out and "delayed_30" in out)
    check("E4 run_arm ends the last day before each delayed check", ok, f"({len(s.calls)} delayed checks)")


def e5():
    b = warm()
    with Spy("il_interleaving") as s:
        P.il_interleaving(b)
    ok = len(s.calls) == 2 and [c["lag"] for c in s.calls] == [1, 30] and all(c["ended"] and c["floor"] for c in s.calls)
    check("E5 il_interleaving ends the practice day before both sittings", ok, f"({len(s.calls)} sittings)")


def e6():
    differs = 0
    for stream in range(8):
        runs = []
        for eod in (None, lambda c: None):
            b = warm()
            b.rng = np.random.default_rng([stream, 6])
            with Spy("run_arm", end_of_day=eod):
                runs.append(E.run_arm(W, b, ARM, PLAN, targets(b), 0))
        assert runs[0]["immediate"] == runs[1]["immediate"], "the immediate check moved"
        differs += any(runs[0][k] != runs[1][k] for k in ("delayed_7", "delayed_30"))
    # theta at the 30-day check, ended and unended, on fresh branches of one warm world
    lo = []
    for eod in (None, lambda c: None):
        b = warm()
        got = {}
        old = W.decay_to

        def dec(c, cal, old=old):
            r = old(c, cal)
            fr = sys._getframe(1)
            if fr.f_code.co_name == "run_arm" and fr.f_locals.get("lag") == 30:
                got["theta"] = c.theta.copy()
            return r

        W.decay_to = dec
        eod_old = W.end_of_day
        if eod is not None:
            W.end_of_day = eod
        try:
            E.run_arm(W, b, ARM, PLAN, targets(b), 0)
        finally:
            W.decay_to, W.end_of_day = old, eod_old
        lo.append(got["theta"])
    direction = bool(np.all(lo[0] >= lo[1] - 1e-12)) and bool(np.any(lo[0] > lo[1]))
    check("E6 the fix acts, toward the floor", differs and direction, f"(scores differ on {differs} of 8 streams)")


def main():
    e1()
    e2()
    e3()
    e4()
    e5()
    e6()
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} passed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
