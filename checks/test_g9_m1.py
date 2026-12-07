"""G9 form 5, M1 multiplicative stability (D0062): the form computes its closed form, event by event, and the release
(G9 1) does not reach it.

    python3 checks/test_g9_m1.py

Builds one world of N 200 (no school days), selects G9 5 and drives one learner and component through a known sequence
of events, checking S and ret against the rule written out in world.py. Prints pass or fail per test only.
"""
import math
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def main():
    check("the release form is M1 (G9 5, 1.1.0 base, D0063), registered as 5", W.G9 == 5 and 5 in W._G9_FORMS)
    old = W.G9
    W.G9 = 5
    try:
        w = W.build(0)
        w.g9_G = None
        W._g9_init(w)
        i, k = np.array([0]), np.array([0])
        T1, AS, S1, m = W.G9_T1, W.G9_R102_AS, W.G9_M1_S1, W.G9_M1_M
        ev = lambda kind, cal: W._G9_FORMS[5]["event"](w, i, k, np.array([kind]), np.array([0.5]), cal)  # noqa: E731
        check("init: S = G9_T1, no event yet", math.isclose(w.g9_S[0, 0], T1) and not w.g9_seen[0, 0])
        ev(2, 0.0)  # a lesson on a fresh trace: R 0, S = T1 + T1 AS
        check("a first study: S = T1 + T1 x AS", math.isclose(w.g9_S[0, 0], T1 + T1 * AS))
        ev(1, 1.0)  # the first success: S = max(S, S1)
        check("the first success: S = max(S, S1)", math.isclose(w.g9_S[0, 0], max(T1 + T1 * AS, S1)))
        s = w.g9_S[0, 0]
        ev(1, 1.0)  # a same-day repeat: R 1, nothing added
        check("a success at R 1 adds nothing", math.isclose(w.g9_S[0, 0], s))
        ev(1, 1.0 + s)  # a success at R = e^-1: S x m
        check("a success at R = e^-1 multiplies S by m", math.isclose(w.g9_S[0, 0], s * m))
        s = w.g9_S[0, 0]
        tev = w.g9_tev[0, 0]
        t = tev + s  # R = e^-1 on the new S
        r = math.exp(-1.0)
        got = W._G9_FORMS[5]["ret"](w, i, k, t)[0]
        check("ret(t) = exp(-(t - t_ev) / S)", math.isclose(got, r))
        ev(0, t)  # a failure followed by the answer at R = e^-1: S + T1 AS (1 - R)
        check("a failure: S = S + T1 x AS x (1 - R)", math.isclose(w.g9_S[0, 0], s + T1 * AS * (1 - r)))
        check("the event sets ret to 1", W._G9_FORMS[5]["event"](w, i, k, np.array([1]), np.array([0.5]), t)[0] == 1.0)
    finally:
        W.G9 = old
    nfail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - nfail} passed, {nfail} failed")
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
