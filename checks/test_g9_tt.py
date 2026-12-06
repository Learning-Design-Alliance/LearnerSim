"""G9_TT 1, the memory chain on M1 (D0069): of each labile fall a share c = min(1, G9_TT_MU x S) stays as durable gain;
off (G9_TT 0) the whole fall leaves theta, as M1 alone.

    python3 checks/test_g9_tt.py

Builds one world of N 200 (no school days), sets one learner and component's labile gain G, retrievability and
stability by hand, and checks theta after one decay step against the closed form written out in world.py
(_g9_tt_chain). Prints pass or fail per test only.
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


def fall(tt, mu, S, G=0.4, ret0=1.0, new=0.6, theta=1.5, theta0=0.0):
    """theta after M1's labile trace falls from ret0 to new, with G9_TT tt and G9_TT_MU mu at stability S."""
    W.G9_TT, W.G9_TT_MU = tt, mu
    w = W.build(0)
    w.g9_G = None
    W._g9_init(w)
    i, k = np.array([0]), np.array([0])
    w.g9_G[0, 0], w.g9_ret[0, 0], w.g9_S[0, 0] = G, ret0, S
    w.theta[0, 0], w.theta0[0, 0] = theta, theta0
    if tt == 1:
        W._g9_tt_chain(w, i, k, np.array([new]))
    else:
        W._g9_set_ret(w, i, k, np.array([new]))
    return w.theta[0, 0], w.g9_ret[0, 0]


def main():
    check("the release default is the chain (G9_TT 1, G9_TT_MU .03, G9_M1_S1 7; D0069)",
          W.G9_TT == 1 and W.G9_TT_MU == 0.03 and W.G9_M1_S1 == 7.0 and W.G9 == 5)
    old = (W.G9_TT, W.G9_TT_MU)
    try:
        G, r0, r1, th = 0.4, 1.0, 0.6, 1.5
        off, ret = fall(0, 0.0, 10.0)
        check("off: theta falls by G x the fall (M1 alone)", math.isclose(off, th + G * (r1 - r0)), f"{off:.6f}")
        check("off and on: ret moves to the new value", ret == r1 and fall(1, 0.03, 10.0)[1] == r1)
        on, _ = fall(1, 0.03, 10.0)
        c = min(1.0, 0.03 * 10.0)
        check("on: theta falls by (1 - c) of it, c = min(1, mu x S)", math.isclose(on, th + (1 - c) * G * (r1 - r0)),
              f"{on:.6f}, c {c:.2f}")
        check("on: the durable share kept is c x G x the fall", math.isclose(on - off, c * G * (r0 - r1)))
        sat, _ = fall(1, 0.03, 50.0)
        check("on: c saturates at 1 (mu x S >= 1): nothing falls", math.isclose(sat, th), f"{sat:.6f}")
        z, _ = fall(1, 0.0, 10.0)
        check("on with mu 0 is M1 alone", math.isclose(z, off))
        low, _ = fall(1, 0.03, 10.0, G=4.0, theta=0.5, theta0=0.2)
        check("on: the fall stops at theta0", math.isclose(low, 0.2), f"{low:.6f}")
    finally:
        W.G9_TT, W.G9_TT_MU = old
    nfail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - nfail} passed, {nfail} failed")
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
