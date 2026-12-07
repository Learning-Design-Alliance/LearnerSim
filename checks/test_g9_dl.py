"""G9_DL (degree-of-learning floor, two-trace study's C6): off it is absent; on, sessions are counted by G9_DL_GAP, the
permanent share follows 1 - (1 - G9_DL_PHI)^(n - 1), and neither the labile fall nor the component decay goes below it.

    python3 checks/test_g9_dl.py

Builds one world of N 200 (no school days) and drives one learner and component through lessons and decay.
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


def drive(phi, gap, days):
    """Lessons for learner 0 on component 0 on the given calendar days (a gain of .5 each), then decay a year on."""
    W.G9_DL, W.G9_DL_PHI, W.G9_DL_GAP = (1 if phi is not None else 0), (phi or 0.0), gap
    w = W.build(0)
    w.g9_G = None
    W._g9_init(w)
    i, k = np.array([0]), np.array([0])
    w.last_prac[0, 0] = days[0]
    w.decay_cal = days[0]
    for d in days:
        W.decay_to(w, d)
        th0 = w.theta[0, 0]
        w.theta[0, 0] += 0.5
        W._g9_event(w, i, k, np.array([1]), np.array([0.5]), d)
        W._g9_add(w, i, k, np.array([w.theta[0, 0] - th0]))
        w.last_prac[0, 0] = d
    top = w.theta[0, 0]
    W.decay_to(w, days[-1] + 365)
    return w, top


def main():
    check("off by default (the release)", W.G9_DL == 0 and W.G9 == 5)
    w, _ = drive(None, 14.0, [0, 1, 2])
    check("off: no floor state", getattr(w, "dl_n", None) is None)
    w, top = drive(0.3, 14.0, [0, 1, 2, 3])
    check("four days inside the gap are one session", w.dl_n[0, 0] == 1)
    t0 = w.theta0[0, 0]
    check("one session keeps no permanent share", math.isclose(W._g9_dl_floor(w, np.array([0]), np.array([0]))[0], t0))
    w, top = drive(0.3, 14.0, [0, 14, 28, 42])
    t0 = w.theta0[0, 0]
    phi = 1 - 0.7 ** 3
    fl = t0 + phi * (top - t0)
    check("four sessions 14 days apart count four", w.dl_n[0, 0] == 4)
    check("the floor is theta0 + phi (top - theta0)", math.isclose(W._g9_dl_floor(w, np.array([0]), np.array([0]))[0], fl))
    check("a year on, theta has not fallen below the floor", w.theta[0, 0] >= fl - 1e-12,
          f"theta {w.theta[0, 0]:.4f} floor {fl:.4f}")
    W.G9_DL = 0
    w0, _ = drive(None, 14.0, [0, 14, 28, 42])
    check("the same history without the floor falls below it (the test is not vacuous)", w0.theta[0, 0] < fl - 1e-6,
          f"{w0.theta[0, 0]:.4f} < {fl:.4f}")
    W.G9_DL, W.G9_DL_PHI = 0, 0.0
    n_fail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - n_fail} passed, {n_fail} failed")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
