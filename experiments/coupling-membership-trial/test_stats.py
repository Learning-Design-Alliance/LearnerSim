"""Toy-array tests of stats.py: every wanted number is hand arithmetic written as a literal.

    python3 experiments/coupling-membership-trial/test_stats.py

Not covered: the simulator side of trial.py (the extra practice, the sittings, the planted link). Its planted link is
checked by trial.py's own `selfcheck` on a built world.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stats as S  # noqa: E402


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


def test_arm_gap():
    # group 0: 1, 3, 5 (mean 3, variance 4); group 1: 2, 2, 5, 7 (mean 4, variance 6)
    t, se = S.arm_gap([1, 2, 3, 2, 5, 5, 7], [0, 1, 0, 1, 0, 1, 1])
    assert close(t, -1.0)
    assert close(se, math.sqrt(4 / 3 + 6 / 4))  # 1.6833


def test_profile_slope():
    # group 0: d 0, 2 and y 1, 5 (centred -1, 1 and -2, 2); group 1: d 1, 3 and y 10, 12 (centred -1, 1 and -1, 1)
    # sxx = 4, sxy = 2 + 2 + 1 + 1 = 6, slope 1.5; residuals -.5, .5, .5, -.5; robust SE sqrt(4 x .25) / 4 = .25
    b, se = S.profile_slope([0, 2, 1, 3], [1, 5, 10, 12], [0, 0, 1, 1])
    assert close(b, 1.5) and close(se, 0.25)
    # a group shift alone gives no slope: d and y both 10 higher in group 1
    b, _ = S.profile_slope([0, 1, 10, 11], [0, 0, 10, 10], [0, 0, 1, 1])
    assert close(b, 0.0)


def test_pool():
    # estimates 1, 2, 3: mean 2, SD 1, between SE 1 / sqrt(3) = .57735; within SE sqrt(3 x .01) / 3 = .057735
    r = S.pool([1, 2, 3], [0.1, 0.1, 0.1])
    assert close(r["value"], 2.0) and close(r["se"], 0.5773502692) and close(r["se_within"], 0.0577350269)
    assert close(r["lo"], 2 - 4.303 * 0.5773502692) and close(r["hi"], 2 + 4.303 * 0.5773502692)
    # within larger: estimates 2, 2, 2 with se 3: within sqrt(27) / 3 = 1.7320508
    r = S.pool([2, 2, 2], [3, 3, 3])
    assert close(r["se"], 1.7320508076)


def test_paired():
    # differences 1, 3: mean 2, SD sqrt(2), SE 1; t(1) = 12.706
    r = S.paired([2, 5], [1, 2])
    assert close(r["value"], 2.0) and close(r["se"], 1.0) and close(r["lo"], 2 - 12.706) and close(r["hi"], 2 + 12.706)


def test_n80():
    # se equal to the effect at 1,500 learners: 1,500 x 2.801585^2 = 11,773.3
    assert close(S.n80(0.02, 0.02, 1500), 11773.32, 0.05)
    assert close(S.n80(-0.04, 0.02, 1500), 2943.33, 0.05)  # a quarter of it; the sign does not matter
    assert S.n80(0, 0.02, 1500) == float("inf")


def R(v, lo, hi):
    return {"value": v, "lo": lo, "hi": hi}


def test_verdicts():
    zero, pos, neg = R(0.001, -0.01, 0.012), R(0.05, 0.03, 0.07), R(-0.05, -0.07, -0.03)
    kw = dict(coupled=pos, matched=zero, common=zero, plant4_minus_matched=pos, coupled_minus_matched=pos,
              coupled_minus_anchor=pos, nonmember_coupled=zero, n80_coupled=2000.0, manip_ok=True)
    assert S.verdicts(**kw) == ["SEPARATES: THE COUPLED WORLD READS HIGHER THAN THE MATCHED COMMON CAUSE",
                                "THE CEILING TERM IS SEEN ON ITS OWN", "NON-MEMBER CONTROL CLEAN", "FEASIBLE AS A TRIAL"]
    assert S.verdicts(**{**kw, "coupled": neg, "coupled_minus_matched": neg, "coupled_minus_anchor": zero,
                         "n80_coupled": 3001.0}) == [
        "SEPARATES: THE COUPLED WORLD READS LOWER THAN THE MATCHED COMMON CAUSE",
        "THE CEILING TERM IS NOT SEEN ON ITS OWN", "NON-MEMBER CONTROL CLEAN", "NOT FEASIBLE AS A TRIAL AT THIS DOSE"]
    assert S.verdicts(**{**kw, "manip_ok": False})[0].startswith("UNANSWERABLE")
    assert S.verdicts(**{**kw, "plant4_minus_matched": zero})[0].startswith("FLOOR FAIL")
    assert S.verdicts(**{**kw, "coupled_minus_matched": zero}) == ["DOES NOT SEPARATE AT THIS SIZE"]
    # a common-cause world that reads .05 where the coupled reads .05: counted against the statistic
    assert S.verdicts(**{**kw, "common": pos})[0].startswith("DOES NOT SEPARATE: THE STATISTIC READS")
    # one that reads .01 +- .005, a fifth of the coupled reading: below the quarter share, not counted
    assert S.verdicts(**{**kw, "matched": R(0.01, 0.005, 0.015)})[0].startswith("SEPARATES")
    # the non-member control: .03 of .05 is over the half share
    assert "NON-MEMBER CONTROL MOVES TOO" in S.verdicts(**{**kw, "nonmember_coupled": R(0.03, 0.01, 0.05)})
    assert "NON-MEMBER CONTROL CLEAN" in S.verdicts(**{**kw, "nonmember_coupled": R(0.02, 0.01, 0.03)})
    assert len(S.verdicts(**kw, trial=False)) == 3


def test_planted_faults():
    """Each fault is a wrong version of one function; the toy case above must tell it from the right one."""
    y, g = [1, 2, 3, 2, 5, 5, 7], [0, 1, 0, 1, 0, 1, 1]
    swapped = S.arm_gap(y, [1 - v for v in g])[0]       # arms swapped: sign flips
    assert close(swapped, 1.0) and not close(swapped, -1.0)
    uncentred = float(np.dot([0, 2, 1, 3], [1, 5, 10, 12]) / np.dot([0, 2, 1, 3], [0, 2, 1, 3]))  # no group centring
    assert not close(uncentred, 1.5)
    halved = 1500 * (S.Z80 * 0.02 / 0.02)               # the square dropped
    assert not close(halved, 11773.32, 0.05)
    same = S.arm_gap(y, g)                              # the unchanged copy passes
    assert close(same[0], -1.0)


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
