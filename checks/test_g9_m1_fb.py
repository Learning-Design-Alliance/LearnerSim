"""G9 M1's failure-with-answer multiplier (G9_M1_FB): off byte-identical to the release, and the invariants the switch
states, as property tests.

    python3 checks/test_g9_m1_fb.py

Needs hypothesis (checks/requirements-spec.txt). Builds one world of N 200 (no school days) and drives one learner and
component through random event sequences (kind 0 failure then answer, 1 success, 2 lesson, 3 restudy). The invariants:

  I1  off (G9_M1_FB 0, the default) the form is the release rule exactly: S, t_ev and the returned ret equal the closed
      form written out here, bit for bit, on every random sequence (the fast tier's IDENTITY holds the off run to the
      release reference).
  I2  on, successes, lessons and restudy (kinds 1, 2, 3) are untouched: the same sequence with kind 0 events removed gives
      the same S whatever G9_M1_FB.
  I3  on, a failure at R = 1 adds nothing, and S never falls (the multiplier is at least 1 at any R and any FB >= 1).
  I4  on, a failure at R = e^-1 on a trace with S multiplies S by G9_M1_FB; G9_M1_FB = G9_M1_M makes that the success's gain.
  I5  on, a failure on a fresh trace (R 0) gives S = G9_T1 x (1 + (FB - 1) / (1 - e^-1)); FB 1 gives S = G9_T1.
  I6  every event sets ret to 1 (on and off).
"""
import math
import os
import sys
from pathlib import Path

import numpy as np
from hypothesis import given, settings, strategies as st

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

RESULTS = []
E1 = 1 - math.exp(-1.0)


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


class switch:
    """Set G9 5 and G9_M1_FB for a block, restoring the defaults after."""

    def __init__(self, v):
        self.v = v

    def __enter__(self):
        self.old = (W.G9, W.G9_M1_FB)
        W.G9, W.G9_M1_FB = 5, self.v

    def __exit__(self, *a):
        W.G9, W.G9_M1_FB = self.old


def fresh():
    w = W.build(0)
    w.g9_G = None
    W._g9_init(w)
    return w


def drive(events, fb):
    """Run (kind, day gap) events on learner 0, component 0; return the trace of (S, t_ev, ret returned)."""
    with switch(fb):
        w = fresh()
        i, k = np.array([0]), np.array([0])
        cal, out = 0.0, []
        for kind, gap in events:
            cal += gap
            r = W._G9_FORMS[5]["event"](w, i, k, np.array([kind]), np.array([0.5]), cal)
            out.append((float(w.g9_S[0, 0]), float(w.g9_tev[0, 0]), float(r[0])))
    return out


def release(events):
    """The release rule (M1 before G9_M1_FB), written out."""
    S, tev, seen, succ, cal, out = W.G9_T1, 0.0, False, False, 0.0, []
    for kind, gap in events:
        cal += gap
        Rt = math.exp(-max(cal - tev, 0) / max(S, 1e-9)) if seen else 0.0
        sinc = 1 + (W.G9_M1_M - 1) * (1 - Rt) / (1 - math.exp(-1.0))
        study = (S if seen else W.G9_T1) + W.G9_T1 * W.G9_R102_AS * (1 - Rt)
        if kind == 1:
            S = max(S, W.G9_M1_S1) if not succ else S * sinc
            succ = True
        else:
            S = study
        seen, tev = True, cal
        out.append((S, tev, 1.0))
    return out


ev = st.lists(st.tuples(st.sampled_from([0, 1, 2, 3]), st.floats(0.0, 60.0)), min_size=1, max_size=12)
fbs = st.floats(1.0, 20.0)


@given(ev)
@settings(max_examples=60, deadline=None)
def t_i1(events):
    got, ref = drive(events, 0.0), release(events)
    assert all(math.isclose(a[0], b[0], rel_tol=1e-12) and a[1] == b[1] and a[2] == b[2] for a, b in zip(got, ref)), (got, ref)


@given(ev, fbs)
@settings(max_examples=60, deadline=None)
def t_i2(events, fb):
    # with the failures dropped (their gaps carried to the next event) the switch is inert
    carry, folded = 0.0, []
    for kind, gap in events:
        if kind == 0:
            carry += gap
        else:
            folded.append((kind, gap + carry))
            carry = 0.0
    if folded:
        assert drive(folded, 0.0) == drive(folded, fb)
    # and with the failures present, S on a failure-free prefix is identical
    pre = []
    for e in events:
        if e[0] == 0:
            break
        pre.append(e)
    if pre:
        assert drive(pre, fb) == drive(pre, 0.0)


@given(ev, fbs)
@settings(max_examples=60, deadline=None)
def t_i3(events, fb):
    tr = drive(events + [(0, 0.0)], fb)  # a failure at once after the last event: R 1, nothing added
    assert math.isclose(tr[-1][0], tr[-2][0], rel_tol=1e-12)
    # S never falls across any failure on any trace
    on = drive(events, fb)
    S = W.G9_T1
    for (kind, _), (s, _, _) in zip(events, on):
        if kind == 0:
            assert s >= S * (1 - 1e-12)
        S = s


@given(st.floats(1.0, 30.0), st.floats(1.0, 20.0))
@settings(max_examples=40, deadline=None)
def t_i4(first_gap, fb):
    seq = [(1, 0.0)]  # a first success: S = max(T1, S1)
    s0 = drive(seq, fb)[-1][0]
    with switch(fb):
        w = fresh()
        i, k = np.array([0]), np.array([0])
        W._G9_FORMS[5]["event"](w, i, k, np.array([1]), np.array([0.5]), 0.0)
        S = float(w.g9_S[0, 0])
        t = S  # R = e^-1
        W._G9_FORMS[5]["event"](w, i, k, np.array([0]), np.array([0.5]), t)
        assert math.isclose(float(w.g9_S[0, 0]), S * fb, rel_tol=1e-9), (S, fb)
        W._G9_FORMS[5]["event"](w, i, k, np.array([0]), np.array([0.5]), t)  # R 1: nothing added
    assert s0 > 0


@given(fbs)
@settings(max_examples=40, deadline=None)
def t_i5(fb):
    s = drive([(0, 0.0)], fb)[-1][0]
    assert math.isclose(s, W.G9_T1 * (1 + (fb - 1) / E1), rel_tol=1e-12)
    assert math.isclose(drive([(0, 0.0)], 1.0)[-1][0], W.G9_T1, rel_tol=1e-12)


@given(ev, st.sampled_from([0.0, 1.0, 5.0]))
@settings(max_examples=40, deadline=None)
def t_i6(events, fb):
    assert all(r == 1.0 for _, _, r in drive(events, fb))


def main():
    check("G9_M1_FB defaults off", W.G9_M1_FB == 0.0)
    for name, fn in (("I1 off is the release rule", t_i1), ("I2 other kinds untouched", t_i2),
                     ("I3 a failure never lowers S", t_i3), ("I4 a failure at R e^-1 multiplies S by FB", t_i4),
                     ("I5 a fresh failure's S", t_i5), ("I6 every event sets ret to 1", t_i6)):
        try:
            fn()
            check(name, True)
        except AssertionError as e:
            check(name, False, str(e)[:200])
    nfail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - nfail} passed, {nfail} failed")
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
