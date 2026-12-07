"""The practice-observation constants (D0064): the defaults are the release base's, and C4S_DIAG is draw-free.

    python3 checks/test_practice_switches.py

Builds one world of N 200 for 40 school days from seed 0, five times. With ATT_ETA0 0 (the base before D0064): C4S_DIAG
0; C4S_DIAG 1 with C4_ETA0 0 (the diagnostic outcome must equal the practice outcome, and nothing else may change);
C4S_DIAG 1 with C4_ETA0 1.5 (the practice log unchanged, the diagnostic outcome more often correct). At the release
defaults: C4S_DIAG 0 and 1 (the log and learner state identical). Prints pass or fail per test.
"""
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


def run(diag, eta, att=0.0):
    old = (W.C4S_DIAG, W.C4_ETA0, W.ATT_ETA0)
    W.C4S_DIAG, W.C4_ETA0, W.ATT_ETA0 = diag, eta, att
    try:
        w = W.build(0)
        for _ in range(40):
            W.school_day(w)
    finally:
        W.C4S_DIAG, W.C4_ETA0, W.ATT_ETA0 = old
    lg = {k: np.concatenate(v) for k, v in w.log.items() if isinstance(v, list) and v and isinstance(v[0], np.ndarray)}
    return w, lg


def main():
    sys.path.insert(0, str(MODEL))
    import release_base as R
    keys = ("ATT_ETA0", "ATT_ETA0_OBS", "C4S_DIAG", "C4_ETA0", "ASK_DT", "G_LESSON", "G_PRACTICE", "G9_M1_S1")
    check("defaults are the release base's (D0064)", all(getattr(W, k) == R.REL[k] for k in keys)
          and W.C4S_DIAG == 1 and W.ATT_ETA0 > 0)
    w0, l0 = run(0, 0.0)
    w1, l1 = run(1, 0.0)
    w2, l2 = run(1, 1.5)
    check("off: no diagnostic outcome is logged", "correct_diag" not in l0)
    check("on at C4_ETA0 0: the diagnostic outcome equals the practice outcome",
          np.array_equal(l1["correct_diag"], l1["correct"]), f"n {l1['correct'].size}")
    same = all(np.array_equal(l0[k], l1[k]) for k in l0) and np.array_equal(w0.theta, w1.theta)
    check("on at C4_ETA0 0: the log and the learner state are the release's", same)
    same2 = all(np.array_equal(l0[k], l2[k]) for k in l0) and np.array_equal(w0.theta, w2.theta)
    check("on at C4_ETA0 1.5: the log and the learner state are still the release's (draw-free)", same2)
    m, md = l2["correct"].mean(), l2["correct_diag"].mean()
    check("on at C4_ETA0 1.5: the diagnostic outcome is correct more often", md > m, f"{m:.3f} -> {md:.3f}")
    w3, l3 = run(0, W.C4_ETA0, W.ATT_ETA0)
    w4, l4 = run(1, W.C4_ETA0, W.ATT_ETA0)
    same4 = all(np.array_equal(l3[k], l4[k]) for k in l3) and np.array_equal(w3.theta, w4.theta)
    check("at the release defaults: C4S_DIAG changes no log entry and no learner state", same4)
    check("at the release defaults: practice is answered correctly more often than at ATT_ETA0 0",
          l3["correct"].mean() > l0["correct"].mean(), f"{l0['correct'].mean():.3f} -> {l3['correct'].mean():.3f}")
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
