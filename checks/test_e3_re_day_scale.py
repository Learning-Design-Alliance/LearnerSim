#!/usr/bin/env python3
"""EB with its day variance scaled (estimator.re_day_scaled, pick_day_scale, select_re_day_scale; off: nothing calls
them), on test_e3_re.py's fixed world (no simulator run).

    python3 checks/test_e3_re_day_scale.py      # exit 1 if any test fails

The invariants stated with the option, as property tests (Hypothesis draws the factor, the arm and score tables):

  NESTS      factor 1 is the arm unchanged: EB's random-effect forecast, log predictive and state history bit for bit
  ZERO-W     factor 0 removes the day effect: w's mean and variance stay 0 at every answer, and the forecast equals
             the same arm with sw2 0 given directly
  E3-KEEPS   in mode parallel, E3's own outputs (P, m, v, J, q and s histories, h) are bit for bit those without the option, at any factor
  SCALES     the setting's sw2 is the arm's times the factor; every other component is unchanged
  WIDENS     at each learner's first answer (u and w at their prior means), the forecast moves toward the item's
             midpoint (c + d) / 2 as the factor grows: |P - (c + d) / 2| does not rise
  PICK       pick_day_scale returns a minimiser of the scores, and among tied minimisers the one nearest 1 (0 last)
  GUARDS     a negative or non-finite factor raises; select_re_day_scale returns its pick and a score per grid factor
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
sys.path.insert(0, str(ROOT / "checks"))
import estimator as E  # noqa: E402
import test_e3_re as T  # noqa: E402

RESULTS = []
AT, M = T.world()
SET = settings(max_examples=12, deadline=None, suppress_health_check=list(HealthCheck))


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def run(re):
    return E.run_filter(AT, M, adf=True, re=re)


def same(a, b):
    return np.array_equal(np.asarray(a), np.asarray(b))


def nests():
    a, b = run("EB"), run(E.re_day_scaled("EB", 1.0))
    return all(same(a["re"][k], b["re"][k]) for k in ("P", "lp", "hu"))


def zero_w():
    o = run(E.re_day_scaled("EB", 0.0))
    hu = o["re"]["hu"]
    direct = run({**E.RE_ARMS["EB"], "sw2": 0.0})
    return bool(np.all(hu[:, 2] == 0.0) and np.all(hu[:, 3] == 0.0) and same(o["re"]["P"], direct["re"]["P"]))


@SET
@given(st.floats(0.0, 6.0))
def e3_keeps(f):
    a, b = T.default_outputs(run(None)), T.default_outputs(run(E.re_day_scaled("EB", f)))
    assert all(same(a[k], b[k]) for k in a), f


@SET
@given(st.sampled_from(["EB", "RE-J"]), st.floats(0.0, 6.0))
def scales(arm, f):
    r, base = E.re_day_scaled(arm, f), E._re_par(arm)
    assert r["sw2"] == base["sw2"] * f
    assert all(r[k] == base[k] for k in ("mode", "su2", "rho", "qu"))


def first_rows():
    l = np.asarray(AT.l)
    return np.flatnonzero(np.r_[True, l[1:] != l[:-1]])


@SET
@given(st.floats(0.0, 3.0), st.floats(0.01, 3.0))
def widens(f, df):
    rows = first_rows()
    it = np.asarray(AT.i)[rows]
    mid = (np.asarray(M.c)[it] + np.asarray(M.d)[it]) / 2.0
    lo = run(E.re_day_scaled("EB", f))["re"]["P"][rows]
    hi = run(E.re_day_scaled("EB", f + df))["re"]["P"][rows]
    assert np.all(np.abs(hi - mid) <= np.abs(lo - mid) + 1e-12), (f, df)


GRID = list(E.RE_DAY_SCALE_GRID)


@settings(max_examples=300, deadline=None)
@given(st.lists(st.sampled_from([0.30, 0.31, 0.32]), min_size=len(GRID), max_size=len(GRID)))
def pick(vals):
    scores = dict(zip(GRID, vals))
    got = E.pick_day_scale(scores)
    best = min(vals)
    tied = [f for f in GRID if scores[f] == best]
    assert scores[got] == best
    want = min(tied, key=lambda f: abs(math.log(f)) if f > 0 else math.inf)
    assert got == want, (scores, got)


def guards():
    ok = True
    for bad in (-0.1, float("nan"), float("inf")):
        try:
            E.re_day_scaled("EB", bad)
            ok = False
        except ValueError:
            pass
    f, sc = E.select_re_day_scale(AT, M, grid=(1.0, 0.0, 0.5))
    return ok and set(sc) == {1.0, 0.0, 0.5} and f == E.pick_day_scale(sc) and all(math.isfinite(v) for v in sc.values())


def prop(name, fn):
    try:
        fn()
        check(name, True)
    except AssertionError as e:
        check(name, False, str(e)[:200])


def main():
    check("NESTS", nests())
    check("ZERO-W", zero_w())
    prop("E3-KEEPS", e3_keeps)
    prop("SCALES", scales)
    prop("WIDENS", widens)
    prop("PICK", pick)
    check("GUARDS", guards())
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass" + (f"; failed: {', '.join(bad)}" if bad else ""))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
