"""G9_CONS (consolidation rules on M1): off it is absent; each rule keeps more of a taught gain a year on than M1 alone;
without practice the kept share never rises (30, 90, 180, 365 d);
latent strength is conserved at full retrievability (a retrieval after the transfer restores theta to no more than
before); RETR counts one transfer per learner, component and calendar day.

    python3 checks/test_g9_cons.py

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
I, K = np.array([0]), np.array([0])


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def setup(rule, k):
    W.G9_CONS, W.G9_CONS_K = rule, k
    w = W.build(0)
    w.g9_G = None
    W._g9_init(w)
    w.last_prac[0, 0] = 0
    w.decay_cal = 0
    return w


def lesson(w, d, kind=1):
    W.decay_to(w, d)
    th0 = w.theta[0, 0]
    w.theta[0, 0] += 0.5
    W._g9_event(w, I, K, np.array([kind]), np.array([0.5]), d)
    W._g9_add(w, I, K, np.array([w.theta[0, 0] - th0]))
    w.last_prac[0, 0] = d
    return th0


def kept(rule, k, days=(0, 1, 2), later=365):
    w = setup(rule, k)
    pre = lesson(w, days[0])
    for d in days[1:]:
        lesson(w, d)
    end = w.theta[0, 0]
    W.decay_to(w, days[-1] + later)
    return (w.theta[0, 0] - pre) / (end - pre), w


def main():
    check("off by default (the release)", W.G9_CONS == 0 and W.G9 == 5)
    w = setup(0, 0.0)
    check("off: no consolidation state", getattr(w, "cons_day", None) is None)
    base, _ = kept(0, 0.0)
    for rule, k in ((1, 0.02), (2, 0.3), (3, 0.05), (4, 0.03)):
        kk, w = kept(rule, k)
        check(f"rule {rule} keeps more than M1 a year on", kk > base + 0.01, f"{kk:.3f} > {base:.3f}")
        check(f"rule {rule}: G stays non-negative", (w.g9_G >= 0).all())
        ks = [kept(rule, k, later=t)[0] for t in (30, 90, 180, 365)]
        check(f"rule {rule}: the kept share never rises without practice",
              all(b <= a + 1e-9 for a, b in zip(ks, ks[1:])), "/".join(f"{x:.3f}" for x in ks))
    # conservation: after a fall and transfer, a successful retrieval restores theta to no more than M1 would
    for rule, k in ((1, 0.05), (3, 0.1), (4, 0.05)):
        out = {}
        for r_, k_ in ((0, 0.0), (rule, k)):
            w = setup(r_, k_)
            lesson(w, 0)
            W.decay_to(w, 30)
            W._g9_event(w, I, K, np.array([1]), np.array([0.5]), 30)
            out[r_] = w.theta[0, 0]
        check(f"rule {rule}: a retrieval after the fall restores no more than M1 (strength conserved)",
              out[rule] <= out[0] + 1e-9, f"{out[rule]:.4f} <= {out[0]:.4f}")
    w = setup(2, 0.3)
    lesson(w, 0)
    g0 = w.g9_G[0, 0]
    W._g9_event(w, np.array([0, 0]), np.array([0, 0]), np.array([1, 1]), np.array([0.5, 0.5]), 0)
    check("RETR: repeated successes on one day move nothing more", math.isclose(w.g9_G[0, 0], g0), f"{w.g9_G[0, 0]:.4f}")
    W._g9_event(w, I, K, np.array([1]), np.array([0.5]), 1)
    check("RETR: a success on the next day moves K x G", math.isclose(w.g9_G[0, 0], 0.7 * g0), f"{w.g9_G[0, 0]:.4f}")
    for rule in (1, 2):   # a time within the day (some readouts pass one) counts as its calendar day
        w = setup(rule, 0.05)
        lesson(w, 0)
        try:
            W.decay_to(w, 3.5)
            W._g9_event(w, I, K, np.array([1]), np.array([0.5]), 3.5)
            W.decay_to(w, 4.25)
            check(f"rule {rule}: a fractional calendar day is read as its day", w.cons_cal == 4)
        except TypeError as e:
            check(f"rule {rule}: a fractional calendar day is read as its day", False, repr(e))
    W.G9_CONS, W.G9_CONS_K = 0, 0.0
    n_fail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - n_fail} passed, {n_fail} failed")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
