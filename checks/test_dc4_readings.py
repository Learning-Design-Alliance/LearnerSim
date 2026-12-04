"""DC4 once per reading of the pair map (D0051): explore_selfconcept.dc4_readings against a constructed correlation
matrix, and against DC4_near_minus_far on constructed self-concepts under the default family map.

    python3 checks/test_dc4_readings.py

Constructed data only (no world is built, so no statistic of a run is printed); seconds. That no existing key moves is
the pull request's comparison of explore_selfconcept's whole output on a spent seed.
"""
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import explore_selfconcept as X  # noqa: E402
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def test_closed_form():
    T = X.T
    check("T is maths, science, verbal, history", T == [W.MATHS, W.SCIENCE, W.VERBAL, W.HISTORY])
    R = np.eye(4)
    vals = {(W.MATHS, W.SCIENCE): .60, (W.VERBAL, W.HISTORY): .50, (W.MATHS, W.VERBAL): .10,
            (W.MATHS, W.HISTORY): .20, (W.SCIENCE, W.VERBAL): .30, (W.SCIENCE, W.HISTORY): .40}
    for (a, b), v in vals.items():
        R[T.index(a), T.index(b)] = R[T.index(b), T.index(a)] = v
    k = X.dc4_readings(R)
    check("SC_r_ms, SC_r_vh are the two pairs' r", k["SC_r_ms"] == .60 and k["SC_r_vh"] == .50)
    check("DC4_vh_out = .60 - mean(.1,.2,.3,.4) = .35", abs(k["DC4_vh_out"] - .35) < 1e-12, f"{k['DC4_vh_out']:.6f}")
    check("DC4_vh_far = .60 - mean(.1,.2,.3,.4,.5) = .30", abs(k["DC4_vh_far"] - .30) < 1e-12, f"{k['DC4_vh_far']:.6f}")
    check("DC4_vh_near = mean(.6,.5) - .25 = .30", abs(k["DC4_vh_near"] - .30) < 1e-12, f"{k['DC4_vh_near']:.6f}")
    R2 = R.copy()
    R2[T.index(W.VERBAL), T.index(W.HISTORY)] = R2[T.index(W.HISTORY), T.index(W.VERBAL)] = -.9
    k2 = X.dc4_readings(R2)
    check("verbal-history's r moves vh_far and vh_near, never vh_out",
          k2["DC4_vh_out"] == k["DC4_vh_out"] and k2["DC4_vh_far"] > k["DC4_vh_far"] and k2["DC4_vh_near"] < k["DC4_vh_near"])
    check("vh_near - vh_out = (r_vh - r_ms) / 2, signed",
          abs((k2["DC4_vh_near"] - k2["DC4_vh_out"]) - (-.9 - .6) / 2) < 1e-12)


def test_against_stats():
    rng = np.random.default_rng(7)
    n = 600
    g = rng.standard_normal(n)
    fam = rng.standard_normal((n, 2))
    sc = np.column_stack([g + fam[:, 0], g + fam[:, 0], g + fam[:, 1], g + 0.3 * fam[:, 1]])
    sc += rng.standard_normal(sc.shape)
    tests = rng.standard_normal((n, 4)) + 0.3 * sc
    cls = np.repeat(np.arange(n // 25), 25)
    out = X.stats(X.z(tests), X.z(sc), cls)
    want = ("SC_r_ms", "SC_r_vh", "DC4_vh_far", "DC4_vh_out", "DC4_vh_near")
    check("stats() emits the five keys beside DC4_near_minus_far", all(k in out for k in want) and "DC4_near_minus_far" in out)
    check("under the default family map DC4_vh_near equals DC4_near_minus_far",
          W.FAMILY == {W.MATHS: W.SCIENCE, W.SCIENCE: W.MATHS, W.VERBAL: W.HISTORY, W.HISTORY: W.VERBAL}
          and abs(out["DC4_vh_near"] - out["DC4_near_minus_far"]) < 1e-12)
    check("SC_r_far is the mean of the four cross pairs, as DC4_vh_out's far side",
          abs(out["SC_r_ms"] - out["DC4_vh_out"] - out["SC_r_far"]) < 1e-12)
    saved = dict(W.FAMILY)
    try:
        W.FAMILY.clear(); W.FAMILY.update(W.FAMILY_FORMS[1])  # a family rival moves DC4_near_minus_far, not the readings
        alt = X.stats(X.z(tests), X.z(sc), cls)
    finally:
        W.FAMILY.clear(); W.FAMILY.update(saved)
    check("a family-map rival leaves the readings unchanged", all(alt[k] == out[k] for k in want)
          and alt["DC4_near_minus_far"] != out["DC4_near_minus_far"])


test_closed_form()
test_against_stats()
bad = [n for n, ok in RESULTS if not ok]
print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
sys.exit(1 if bad else 0)
