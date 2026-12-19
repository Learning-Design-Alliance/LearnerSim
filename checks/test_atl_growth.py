"""The approaches-to-learning growth switch (ATL_GROWTH): its invariants as property tests on the simulator's own code.

    python3 checks/test_atl_growth.py

Needs hypothesis (checks/requirements-spec.txt). Builds worlds of N 200 from seed 0 (about a minute). Off-identity is
checks/test_atl_growth_identity.py. The invariants, each a test below:

  I1  zero strength, no effect: with ATL_G 0, or the switch off, rate() is exactly the release's for every learner.
  I2  monotone: the multiplier rises with conscientiousness pi when ATL_G > 0 and falls when ATL_G < 0; two learners'
      rate ratio is exp(ATL_G (z_i - z_j)) exactly, z pi standardised over the cohort.
  I3  centred: the cohort mean of the log multiplier is 0 (the cohort's geometric-mean rate is unchanged); a shift or
      positive rescaling of pi leaves the multiplier unchanged.
  I4  positive and finite: every multiplier and rate is positive and finite, for any pi and |ATL_G| <= 2.
  I5  draw-free: rate() leaves the main stream's state unchanged.
  I6  the direction carries to learning: after 30 school days, the change in knowledge from switching on correlates
      with pi with the sign of ATL_G.
"""
import os
import sys
from pathlib import Path

import numpy as np
from hypothesis import given, settings, strategies as st, HealthCheck

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

RESULTS = []
SET = dict(max_examples=25, deadline=None, suppress_health_check=list(HealthCheck))
FL = dict(allow_nan=False, allow_infinity=False)
PIS = st.lists(st.floats(-5, 5, **FL), min_size=2, max_size=50)


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


class on:
    def __init__(self, g, sw=1):
        self.kw = {"ATL_GROWTH": sw, "ATL_G": g}

    def __enter__(self):
        self.old = {k: getattr(W, k) for k in self.kw}
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


W0 = W.build(0)


@settings(**SET)
@given(st.floats(-2, 2, **FL))
def t_zero(g):
    base = W.rate(W0)
    with on(0.0):
        assert np.array_equal(W.rate(W0), base), "I1: ATL_G 0 changed rate()"
    with on(g, sw=0):
        assert np.array_equal(W.rate(W0), base), "I1: switch off changed rate()"


@settings(**SET)
@given(PIS, st.floats(-2, 2, **FL))
def t_monotone(pi, g):
    pi = np.array(pi)
    if pi.std() < 1e-6 or abs(g) < 1e-6:
        return
    with on(g):
        m = W.atl_mult(pi)
    z = (pi - pi.mean()) / pi.std()
    order = np.argsort(pi)
    d = np.diff(m[order])
    assert ((d >= -1e-12) if g > 0 else (d <= 1e-12)).all(), "I2: multiplier not monotone in pi with ATL_G's sign"
    i, j = int(np.argmax(pi)), int(np.argmin(pi))
    assert np.isclose(m[i] / m[j], np.exp(g * (z[i] - z[j])), rtol=1e-9), "I2: ratio is not exp(ATL_G (z_i - z_j))"


@settings(**SET)
@given(PIS, st.floats(-2, 2, **FL), st.floats(-3, 3, **FL), st.floats(0.1, 10, **FL))
def t_centred(pi, g, shift, scale):
    pi = np.array(pi)
    if pi.std() < 1e-6:
        return
    with on(g):
        m = W.atl_mult(pi)
        assert abs(np.log(m).mean()) < 1e-9, "I3: log multiplier not centred"
        assert np.allclose(W.atl_mult(scale * pi + shift), m, rtol=1e-9), "I3: depends on pi's location or scale"
        assert (m > 0).all() and np.isfinite(m).all(), "I4: multiplier not positive and finite"


def t_rates():
    ok = True
    for g in (-2.0, -0.5, 0.5, 2.0):
        with on(g):
            r = W.rate(W0)
        ok &= bool((r > 0).all() and np.isfinite(r).all())
    s0 = repr(W0.rng.bit_generator.state)
    with on(0.5):
        W.rate(W0)
    ok5 = repr(W0.rng.bit_generator.state) == s0
    return ok, ok5


def t_direction():
    out = []
    for g in (0.3, -0.3):
        w_off, w_on = W.build(0), W.build(0)
        for _ in range(30):
            W.school_day(w_off)
        with on(g):
            for _ in range(30):
                W.school_day(w_on)
        dth = (w_on.theta - w_off.theta).mean(1)
        out.append(np.corrcoef(dth, w_on.pi)[0, 1])
    return out[0] > 0 and out[1] < 0, f"corr(change, pi): {out[0]:+.3f} at +0.3, {out[1]:+.3f} at -0.3"


def main():
    for name, fn in (("I1 zero strength, no effect", t_zero), ("I2 monotone, exact ratio", t_monotone),
                     ("I3+I4 centred, location-scale free, positive", t_centred)):
        try:
            fn()
            check(name, True)
        except AssertionError as e:
            check(name, False, str(e))
    ok4, ok5 = t_rates()
    check("I4 rates positive and finite", ok4)
    check("I5 draw-free", ok5)
    ok, note = t_direction()
    check("I6 direction carries to learning", ok, note)
    check("off is the default", W.ATL_GROWTH == 0)
    bad = [n for n, ok in RESULTS if not ok]
    print(f"ATL_GROWTH INVARIANTS: {'PASS' if not bad else 'FAIL'} ({len(RESULTS) - len(bad)} of {len(RESULTS)})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
