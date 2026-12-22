#!/usr/bin/env python3
"""ACT-R's claim is on the clock an answer at the claim's time would have (e3_forgetting_laws.ACTR._claim_clock; D0016,
D0081): h x the whole days plus EV_S per answer the learner gave earlier that day.

    python3 checks/test_claim_clock.py            # exit 1 if any test fails

The reference is the law's own answer path, not a copy of its formula: ACTR.psi and ACTR.r_rows on the state the same
answers before the claim leave. World: Hypothesis draws logs of 3 learners x 3 components (gaps of seconds, to midnight
exactly, of days and of years; bursts of up to 160 answers) and one claim per learner at any point of its log, so the
history also holds answers at and after the claim, which it must not read. Tests:

  CLOCK    the claim's psychological time equals ACTR.psi of an answer at that time, exactly
  DISCOUNT the claim's discount equals ACTR.r_rows of an answer at that time, within R_ULPS, on every component
  FLOATS   the discount is finite, not NaN, above 0 and at most 1; 1 on a component with no answer
  MUTANTS  CLOCK and DISCOUNT each fail on every broken clock in MUTANTS (the clock before the correction, the day
           moved by one either way, the day's answers dropped, or miscounted by one)
  REACH    the draws reach every edge region in REGIONS

No absolute tolerance is used. DISCOUNT's exact form is false in floats: the claim sums the same terms (at most 24) in
the other order, and the logistic magnifies the sum's rounding by up to 1 / s, about 4. R_ULPS, 128 units in the last
place, bounds that; the largest difference over 3,000 draws was about 30.
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import e3_forgetting_laws as FL  # noqa: E402

DAY = FL.DAY
NL, K = 3, 3
R_ULPS = 128
T_MAX = 9e8                       # sites_at's key x 1e9 + t index needs a log's span below 1e9 s
GAPS = ("seconds", "midnight", "past midnight", "days", "years")


def step(t, kind, x):
    """The next time after t: x in [0, 1] places it inside the kind's range."""
    night = (np.floor(t / DAY) + 1) * DAY
    new = {"seconds": t + 1.0 + np.floor(x * 7200), "midnight": night, "past midnight": night + 1.0,
           "days": t + 1.0 + x * 60 * DAY, "years": t + DAY * (365 + np.floor(x * 1500))}[kind]
    return min(float(new), T_MAX)


def strategy():
    from hypothesis import strategies as hs
    x = hs.floats(0, 1)
    ev = hs.tuples(hs.integers(0, NL - 1), hs.integers(0, K - 1), hs.sampled_from(GAPS), x,
                   hs.sampled_from((1, 1, 1, 1, 2, 5, 30, 160)))
    return hs.tuples(hs.lists(ev, min_size=1, max_size=12),
                     hs.lists(hs.tuples(hs.sampled_from(("a second", "same day") + GAPS), x, x), min_size=NL, max_size=NL))


def run_law(rows):
    """The law's own updates over rows (learner, component, time): its state and what each update records."""
    law = FL.ACTR()
    st = law.init(NL, K)
    snaps = []
    for l, k, t in rows:
        la, ka = np.array([l]), np.array([k])
        law.update(st, la, ka, np.array([t]), np.ones(1))
        snaps.append([float(v[0]) for v in law.snap(st, la, ka).values()])
    return law, st, snaps


def case(draw):
    """The state the answers before each claim leave, the whole log's history (run_filter's layout), the last answer
    before each claim (NaN when none) and one claim time per learner."""
    events, claims = draw
    t = np.full(NL, 9 * 3600.0)
    rows = []
    for l, k, kind, x, burst in events:
        t[l] = step(t[l], kind, x)
        for b in range(burst):
            t[l] += float(b > 0)
            if t[l] >= T_MAX:
                break
            rows.append((l, k, float(t[l])))
    T, last = np.zeros(NL), np.full(NL, np.nan)
    for l, (kind, x, u) in enumerate(claims):
        own = [r[2] for r in rows if r[0] == l] or [9 * 3600.0]
        t0 = own[min(int(u * len(own)), len(own) - 1)]           # the claim follows this answer; later ones may come first
        night = (np.floor(t0 / DAY) + 1) * DAY
        T[l] = t0 + 1.0 if kind == "a second" else t0 + 1.0 + np.floor(x * max(night - t0 - 2.0, 0.0)) \
            if kind == "same day" else step(t0, kind, x)
        T[l] = max(T[l], t0 + 1.0)
        last[l] = max([r[2] for r in rows if r[0] == l and r[2] < T[l]], default=np.nan)
    law, _, snaps = run_law(rows)
    _, st, _ = run_law([r for r in rows if r[2] < T[r[0]]])
    a = np.array(sorted((l * K + k, tt, *sn) for (l, k, tt), sn in zip(rows, snaps))).reshape(-1, 2 + len(law.hist_fields))
    hist = {"key": a[:, 0].astype(np.int64), "t": a[:, 1], "K": K,
            **{f: a[:, 2 + i] for i, f in enumerate(law.hist_fields)}}
    return law, st, hist, last, T


def cells(hist, T):
    """sites_at's rows: per learner and component, the last answer before the claim."""
    keys = np.arange(NL * K)
    TT = np.repeat(T, K)
    pos = np.array([np.flatnonzero((hist["key"] == k) & (hist["t"] < x)).max(initial=-1) for k, x in zip(keys, TT)])
    return np.maximum(pos, 0), pos >= 0, TT


def ulps(a, b):
    """Units in the last place between two float arrays; NaN or inf counts as infinitely far."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = np.abs(a - b) / np.spacing(np.maximum(np.maximum(np.abs(a), np.abs(b)), np.finfo(float).tiny))
    return np.where(np.isfinite(a) & np.isfinite(b), d, np.inf)


def clock_gap(draw):
    law, st, hist, _, T = case(draw)
    pp, ok, TT = cells(hist, T)
    got = law._claim_clock(hist, pp, ok, TT)[ok]
    want = np.repeat(law.psi(copy.deepcopy(st), np.arange(NL), T), K)[ok]
    return float(ulps(got, want).max(initial=0.0))


def discounts(draw):
    law, st, hist, _, T = case(draw)
    pp, ok, TT = cells(hist, T)
    got = law.claim(hist, pp, ok, TT)
    dt = np.where(ok, TT - hist["t"][pp], np.nan).reshape(NL, K)
    return got, law.r_rows(st, np.arange(NL), dt, T).ravel(), ok


def t_clock(draw):
    g = clock_gap(draw)
    assert g == 0, f"the claim's clock is {g} ulps from an answer's"


def t_discount(draw):
    got, want, ok = discounts(draw)
    g = float(ulps(got, want).max())
    assert g <= R_ULPS, f"the claim's discount is {g} ulps from an answer's"


def t_floats(draw):
    got, _, ok = discounts(draw)
    assert np.isfinite(got).all(), "NaN or inf"
    assert (got > 0).all(), "underflow to zero"
    assert (got <= 1).all(), "above 1"
    assert (got[~ok] == 1).all(), "a component with no answer is discounted"


# ------------------------------------------------------------------------------------------------ broken clocks
_CLOCK = FL.ACTR._claim_clock


def _today(self, hist, pp, ok, TT):
    """The day's answers as the clock counts them, in psychological seconds."""
    return _CLOCK(self, hist, pp, ok, TT) - self.h * (np.floor(TT / DAY) * DAY)


MUTANTS = {
    "hours since midnight counted (the clock before the correction)": lambda s, h, p, o, T: s.h * T,
    "the day after": lambda s, h, p, o, T: _CLOCK(s, h, p, o, T) + s.h * DAY,
    "the day before": lambda s, h, p, o, T: _CLOCK(s, h, p, o, T) - s.h * DAY,
    "the day rounded up": lambda s, h, p, o, T: s.h * (np.ceil(T / DAY) * DAY) + _today(s, h, p, o, T),
    "the day's answers dropped": lambda s, h, p, o, T: s.h * (np.floor(T / DAY) * DAY),
    "one answer too few": lambda s, h, p, o, T: _CLOCK(s, h, p, o, T) - s.ev * (_today(s, h, p, o, T) > 0),
    "one answer too many": lambda s, h, p, o, T: _CLOCK(s, h, p, o, T) + s.ev * (_today(s, h, p, o, T) > 0),
}


# ------------------------------------------------------------------------------------------------ reach
def _where(draw):
    _, _, hist, last, T = case(draw)
    who, seen = hist["key"] // K, np.isfinite(last)
    before, day = hist["t"] < T[who], np.floor(T / DAY)
    today = np.floor(hist["t"] / DAY) == day[who]
    n = np.bincount(who[before & today], minlength=NL)
    per = np.bincount(hist["key"][before], minlength=NL * K)
    gap = np.where(seen, T - np.where(seen, last, 0.0), np.nan)
    return {"a claim a second after an answer that day": bool(((gap == 1) & (n > 0)).any()),
            "later on a day with answers": bool(((gap > 1) & (n > 0)).any()),
            "exactly at a day boundary": bool((seen & (T == day * DAY)).any()),
            "a second past a day boundary, no answer yet": bool((seen & (T == day * DAY + 1) & (n == 0)).any()),
            "an answer exactly at midnight, claimed that day": bool((before & (hist["t"] == day[who] * DAY)).any()),
            "an answer at the claim's own time": bool((hist["t"] == T[who]).any()),
            "answers later on the claim's day": bool((~before & today).any()),
            "a gap over a year": bool((gap > 365 * DAY).any()),
            "more answers on a component than the law keeps": bool(per.max() > FL.ACTR.NMAX),
            "a day of over 144 answers (its clock passes the next midnight's)": bool(n.max() > 144),
            "a component with no answer": bool((per == 0).any())}


REGIONS = tuple(_where(([(0, 0, "seconds", 0.0, 1)], [("a second", 0.0, 0.0)] * NL)))


# ------------------------------------------------------------------------------------------------ run
def prop(test, n, tally=None):
    """None when the property holds on n derandomized draws, else its counterexample."""
    from hypothesis import HealthCheck, Phase, given, settings

    @settings(max_examples=n, deadline=None, derandomize=True, database=None, phases=(Phase.explicit, Phase.generate),
              suppress_health_check=list(HealthCheck), report_multiple_bugs=False)
    @given(strategy())
    def p(d):
        if tally is not None:
            tally["draws"] = tally.get("draws", 0) + 1
            for k, v in _where(d).items():
                tally[k] = tally.get(k, 0) + v
        test(d)
    try:
        p()
    except AssertionError as ex:
        return str(ex).splitlines()[0][:200]
    return None


def main(n=300):
    bad = []

    def say(name, ok, note=""):
        print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")
        if not ok:
            bad.append(name)
    tally = {}
    for name, test in (("CLOCK", t_clock), ("DISCOUNT", t_discount), ("FLOATS", t_floats)):
        ex = prop(test, n, tally if name == "CLOCK" else None)
        say(name, ex is None, ex or f"Hypothesis, {n} examples")
    try:
        for what, f in MUTANTS.items():
            FL.ACTR._claim_clock = f
            alive = [nm for nm, test in (("CLOCK", t_clock), ("DISCOUNT", t_discount)) if prop(test, n) is None]
            say(f"MUTANT {what}", not alive, "passes " + ", ".join(alive) if alive else "fails both, as it should")
    finally:
        FL.ACTR._claim_clock = _CLOCK
    for r in REGIONS:
        say(f"REACH {r}", tally.get(r, 0) > 0, f"{tally.get(r, 0)} of {tally['draws']} draws")
    print(f"{'all pass' if not bad else 'failed: ' + '; '.join(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
