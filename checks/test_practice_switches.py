"""The practice-observation switches (D0064): each is off by default, and C4S_DIAG is draw-free.

    python3 checks/test_practice_switches.py

Builds one world of N 200 for 40 school days from seed 0, three times: the release; C4S_DIAG 1 with C4_ETA0 0 (the
diagnostic outcome must equal the practice outcome, and nothing else may change); C4S_DIAG 1 with C4_ETA0 1.5 (the
practice log must be unchanged and the diagnostic outcome more often correct). Prints pass or fail per test.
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


def run(diag, eta):
    old = (W.C4S_DIAG, W.C4_ETA0)
    W.C4S_DIAG, W.C4_ETA0 = diag, eta
    try:
        w = W.build(0)
        for _ in range(40):
            W.school_day(w)
    finally:
        W.C4S_DIAG, W.C4_ETA0 = old
    lg = {k: np.concatenate(v) for k, v in w.log.items() if isinstance(v, list) and v and isinstance(v[0], np.ndarray)}
    return w, lg


def main():
    check("defaults are the release", W.ATT_ETA0 == 0.0 and W.ATT_ETA0_OBS == 0 and W.C4S_DIAG == 0
          and W.C4_ETA0 == 0.0 and W.ASK_DT == 0.0)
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
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
