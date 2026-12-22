#!/usr/bin/env python3
"""E3's day-split forgetting law (e3_forgetting_laws.DaySplit; an option, off by default): ACT-R's discount for evidence
last updated earlier the same day, one stateless curve of the whole gap otherwise.

    python3 checks/test_e3_day_split.py            # exit 1 if any test fails

The logs, claims and histories are test_claim_clock's Hypothesis world (gaps of seconds, to midnight exactly, of days and
of years), and logs of the same kind whose last answer falls in the hour before a midnight. Tests:

  SPLIT    an answer's discount is ACTR.r_rows's own value when the last update is on the same day, and the across-day
           curve's own value otherwise, bit for bit, on every component; the day is counted here in whole integers
  CLAIM    a claim's discount equals what an answer at the claim's time would have: bit for bit across days, within
           test_claim_clock's R_ULPS within a day (ACT-R's claim sums the same terms in another order)
  FLOATS   finite, above 0, at most 1; 1 on a component with no answer
  CURVE    the default curve is (1 + d / 10)^-.7: 1 at no gap, exact at three gaps, strictly falling to ten years
  FILTER   run_filter with decay_read: a log inside one day is ACT-R's, and a log with one answer a day is the curve's,
           bit for bit (both are the option's own limits)
  DEFAULT  ACT-R stays the default, and set_forgetting(None) restores it after the option was installed
  REFUSES  a stateful across-day law raises
  MUTANTS  SPLIT and CLAIM together fail on every broken day rule in MUTANTS
  REACH    the draws reach every edge region

Assumed, not shown: the filter passes a gap dt = t - t0 and the law recovers t0 as t - dt. That is exact for times in
whole seconds. For fractional times it can be off by one rounding, which would matter only for an update within that
rounding of midnight; these logs hold fractional times too, and none failed.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))
import e3_forgetting_laws as FL  # noqa: E402
import estimator as E  # noqa: E402
import test_claim_clock as TC  # noqa: E402
from test_e3_general_forgetting import same, small  # noqa: E402

DAY, NL, K = FL.DAY, TC.NL, TC.K


def strategy():
    """test_claim_clock's logs, and logs whose last answer is s seconds before a midnight (days later) with the claim a
    little after it."""
    from hypothesis import strategies as hs

    def late(z):
        s, day, k, far = z
        x = (day * DAY - s - 9 * 3600.0 - 1.0) / (60 * DAY)              # step's "days" then lands s seconds before midnight
        return [(0, k, "days", x, 1)], [(far, 0.0, 0.99)] * NL
    return hs.one_of(TC.strategy(), hs.tuples(hs.integers(1, 3500), hs.integers(2, 50), hs.integers(0, K - 1),
                                              hs.sampled_from(("midnight", "past midnight"))).map(late))


def prop(test, n):
    """None when the property holds on n derandomized draws, else its counterexample."""
    from hypothesis import HealthCheck, Phase, given, settings

    @settings(max_examples=n, deadline=None, derandomize=True, database=None, phases=(Phase.explicit, Phase.generate),
              suppress_health_check=list(HealthCheck), report_multiple_bugs=False)
    @given(strategy())
    def p(d):
        test(d)
    try:
        p()
    except AssertionError as ex:
        return str(ex).splitlines()[0][:200]
    return None


def view(draw):
    """The claim's discount, the answer path's, and the oracle's, per learner and component."""
    actr, st, hist, _, T = TC.case(draw)
    pp, ok, TT = TC.cells(hist, T)
    law = FL.DaySplit()
    t0 = np.where(ok, hist["t"][pp], np.nan)
    dt = (TT - t0).reshape(NL, K)
    got = law.r_rows(st, np.arange(NL), dt, T).ravel()
    ra, rx = actr.r_rows(st, np.arange(NL), dt, T).ravel(), law.across.r(dt).ravel()
    today = np.array([bool(o) and int(a) // 86400 == int(b) // 86400 for o, a, b in zip(ok, hist["t"][pp], TT)])
    want = np.where(today, ra, rx)
    return {"answer": got, "want": want, "claim": law.claim(hist, pp, ok, TT), "ok": ok, "today": today, "t0": t0, "T": TT}


def t_split(draw):
    v = view(draw)
    assert np.array_equal(v["answer"], v["want"]), "an answer's discount is not the split's"


def t_claim(draw):
    v = view(draw)
    far = v["ok"] & ~v["today"]
    assert np.array_equal(v["claim"][far], v["want"][far]), "a claim across days differs from an answer"
    g = float(TC.ulps(v["claim"], v["want"]).max())
    assert g <= TC.R_ULPS, f"a claim's discount is {g} ulps from an answer's"


def t_floats(draw):
    v = view(draw)
    for r in (v["answer"], v["claim"]):
        assert np.isfinite(r).all() and (r > 0).all() and (r <= 1).all(), "outside (0, 1]"
        assert (r[~v["ok"]] == 1).all(), "a component with no answer is discounted"


_SAME = FL.DaySplit.__dict__["same_day"]


def _f(t):
    return np.floor(np.asarray(t, float) / DAY)


MUTANTS = {
    "every gap within the day": lambda a, t: np.isfinite(np.broadcast_arrays(a, t)[0]),
    "no gap within the day": lambda a, t: np.zeros(np.broadcast(a, t).shape, bool),
    "the two laws exchanged": lambda a, t: _f(a) != _f(t),
    "within 24 hours, not the same day": lambda a, t: np.asarray(t, float) - a < DAY,
    "the day turning an hour late": lambda a, t: _f(np.asarray(a) - 3600) == _f(np.asarray(t) - 3600),
    "yesterday counted as today": lambda a, t: _f(t) - _f(a) <= 1,
    "an answer exactly at midnight put in the day before": lambda a, t: np.ceil(np.asarray(a) / DAY) == np.ceil(
        np.asarray(t, float) / DAY),
}


def regions(draw):
    v = view(draw)
    gap = np.where(v["ok"], v["T"] - v["t0"], np.nan)
    far = v["ok"] & ~v["today"]
    return {"the same day": bool(v["today"].any()), "another day": bool(far.any()),
            "midnight crossed within an hour": bool((far & (gap < 3600)).any()),
            "another day, within 24 hours": bool((far & (gap < DAY)).any()),
            "a last answer exactly at midnight, that day": bool((v["today"] & (v["t0"] % DAY == 0)).any()),
            "exactly at the next midnight": bool((far & (v["T"] % DAY == 0)).any()),
            "a gap over 30 days": bool((gap > 30 * DAY).any()), "a gap over a year": bool((gap > 365 * DAY).any()),
            "a component with no answer": bool((~v["ok"]).any())}


def relog(at, times):
    """The log of an Att with new times, one per answer in learner order."""
    ob = at.ob
    o = np.lexsort((ob.t, ob.l))
    t = np.empty(len(o))
    t[o] = times
    return E.Att(E.Obs(ob.l, ob.i, ob.k, ob.y, t, ob.mc, ob.help))


def filter_limits(seed):
    at, m = small(seed)
    n = at.n
    out = {}
    try:
        for name, times, law in (("one day", 9 * 3600.0 + 60.0 * np.arange(n), "actr"),
                                 ("one answer a day", 9 * 3600.0 + DAY * np.cumsum(1 + np.arange(n) % 5),
                                  FL.Power(u=10.0, b=0.7))):
            a = relog(at, times)
            E.set_forgetting("day-split")
            x = E.run_filter(a, m, decay_read=True)
            E.set_forgetting(law)
            y = E.run_filter(a, m, decay_read=True)
            E.set_forgetting("actr" if name != "one day" else FL.Power(u=10.0, b=0.7))
            z = E.run_filter(a, m, decay_read=True)
            out[name] = (same(x, y), not same(x, z))        # equal to its own limit; the other law is told apart
    finally:
        E.set_forgetting(None)
    return out


def main(n=300):
    bad = []

    def say(name, ok, note=""):
        print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")
        if not ok:
            bad.append(name)
    for name, test in (("SPLIT", t_split), ("CLAIM", t_claim), ("FLOATS", t_floats)):
        ex = prop(test, n)
        say(name, ex is None, ex or f"Hypothesis, {n} examples")

    r = FL.DaySplit().across.r
    d = np.array([0.0, 1.0, 10.0, 60.0])
    want = np.array([1.0] + [math.pow(1 + x / 10, -0.7) for x in d[1:]])
    grid = r(np.linspace(0, 3650, 5000) * DAY)
    say("CURVE", float(TC.ulps(r(d * DAY), want).max()) <= 1 and r(np.zeros(1))[0] == 1.0 and bool((np.diff(grid) < 0).all())
        and bool((grid > 0).all()), "one unit in the last place allowed between numpy's power and math.pow")
    res = [filter_limits(s) for s in range(25)]
    for k in res[0]:
        say(f"FILTER {k}", all(x[k][0] for x in res), "25 random worlds")
        say(f"FILTER {k} tells the other law apart", sum(x[k][1] for x in res) >= 20, f"{sum(x[k][1] for x in res)} of 25")
    first = type(E.FORGET).__name__
    E.set_forgetting("day-split")
    mid = type(E.FORGET).__name__
    E.set_forgetting(None)
    say("DEFAULT", (first, mid, type(E.FORGET).__name__, E.DEFAULT_FORGETTING) == ("ACTR", "DaySplit", "ACTR", "actr"))
    try:
        FL.DaySplit(across=FL.ACTR())
        say("REFUSES", False, "a stateful across-day law was accepted")
    except ValueError:
        say("REFUSES", True)
    try:
        for what, f in MUTANTS.items():
            FL.DaySplit.same_day = staticmethod(f)
            alive = [nm for nm, t in (("SPLIT", t_split), ("CLAIM", t_claim)) if prop(t, n) is None]
            say(f"MUTANT {what}", not alive, "passes " + ", ".join(alive) if alive else "fails both, as it should")
    finally:
        FL.DaySplit.same_day = _SAME
    tally = {}

    def reach(x):
        for k, v in regions(x).items():
            tally[k] = tally.get(k, 0) + v
    prop(reach, n)
    for k, v in tally.items():
        say(f"REACH {k}", v > 0, f"{v} of {n} draws")
    print("all pass" if not bad else "failed: " + "; ".join(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
