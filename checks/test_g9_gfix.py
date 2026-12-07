"""G9's labile part decays once (G9_GFIX; D0060): off, the component decay leaves the stored labile gain G alone, as in
the release; on, it multiplies G by the factor it applies to theta above the floor, and by nothing elsewhere.

    python3 checks/test_g9_gfix.py

Builds one world of N 200 for 40 school days from seed 0 (under a minute), then calls decay_to 30 days on with the
level's own loss held off, so only the component decay acts, and checks it against the closed form
factor = (1 + t_prev / half) / (1 + t_now / half). Prints pass or fail per test and counts only.
"""
import copy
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


def decayed(w0, gfix, days=30):
    w = copy.deepcopy(w0)
    old_fix, old_g9d = W.G9_GFIX, W._g9_decay
    W.G9_GFIX, W._g9_decay = gfix, (lambda w, cal: None)
    try:
        W.decay_to(w, w.decay_cal + days)
    finally:
        W.G9_GFIX, W._g9_decay = old_fix, old_g9d
    return w


def main():
    check("the release default is on (1.1.0 base, D0063)", W.G9_GFIX == 1)
    w0 = W.build(0)
    for _ in range(40):
        W.school_day(w0)
    if getattr(w0, "g9_G", None) is None:
        check("G9 is on in the base and its level exists", False)
        return 1
    used = w0.last_prac >= 0
    cal0, cal1 = w0.decay_cal, w0.decay_cal + 30
    t_prev = np.maximum(0, cal0 - w0.last_prac)
    t_now = np.maximum(0, cal1 - w0.last_prac)
    factor = (1 + t_prev / w0.half) / (1 + t_now / w0.half)
    floor = np.maximum(w0.theta0, W.FLOOR_FRAC * w0.peak)
    above = used & (w0.theta > floor)
    print(f"cells above the floor with a labile gain: {int((above & (w0.g9_G > 0)).sum())}")

    off, on = decayed(w0, 0), decayed(w0, 1)
    check("off: G is untouched by the component decay", np.array_equal(off.g9_G, w0.g9_G))
    check("off and on: theta is the same (the switch changes only G)", np.array_equal(off.theta, on.theta))
    check("on: above the floor, G is multiplied by the closed-form factor",
          np.allclose(on.g9_G[above], w0.g9_G[above] * factor[above], rtol=1e-12, atol=0))
    check("on: elsewhere G is untouched", np.array_equal(on.g9_G[~above], w0.g9_G[~above]))
    check("on: theta above the floor is floor + (theta - floor) x the same factor",
          np.allclose(on.theta[above], floor[above] + (w0.theta[above] - floor[above]) * factor[above]))
    check("on: some labile gain was shrunk (the test is not vacuous)",
          bool((above & (w0.g9_G > 0) & (factor < 1)).any()))
    nfail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - nfail} passed, {nfail} failed")
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
