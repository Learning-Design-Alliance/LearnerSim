"""G9_CONS (consolidation rules on M1): off it is absent; each rule keeps more of a taught gain a year on than M1 alone;
without practice the kept share never rises (30, 90, 180, 365 d);
latent strength is conserved at full retrievability (a retrieval after the transfer restores theta to no more than
before); RETR counts one transfer per learner, component and calendar day.

The property check (monotone): for every rule, at the consolidation study's arms and at stress settings (K up to 1,
G9_M1_S1 7, 15 and 33.6), after one lesson, three massed lessons or seven weekly ones, the kept share at 1, 7, 14, 30,
60, 90, 180, 270 and 365 days (each lesson gaining half the room below the limit) never rises with the gap, read both ways a readout reads it: one decay_to call per gap
from the end of practice, and one call per day. DOL (also at K 1.5, where its share starts at 1) and CHAINC are also
read for path independence (the two ways agree), since a rule's share of a fall must not depend on how often a readout
calls decay_to. A time within a day counts as its calendar
day under every rule.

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
S1_DEFAULT = W.G9_M1_S1
GAPS = (1, 7, 14, 30, 60, 90, 180, 270, 365)
SCHEDULES = {"one lesson": (0,), "three massed": (0, 1, 2), "seven weekly": tuple(range(0, 49, 7))}
# (rule, K, S1): the consolidation study's arms (SL, RT, CC at S1 7 and 15; DG .1 at S1 7), then stress settings
SETTINGS = ((1, 0.01, 7.0), (1, 0.03, 7.0), (1, 0.03, 15.0), (2, 0.3, 7.0), (2, 0.6, 7.0), (2, 0.3, 15.0),
            (4, 0.01, 7.0), (4, 0.03, 7.0), (4, 0.03, 15.0), (3, 0.1, 7.0),
            (1, 0.003, 7.0), (1, 0.02, 33.6053), (1, 0.3, 7.0), (1, 0.3, 15.0), (1, 1.0, 33.6053),
            (3, 0.3, 15.0), (3, 1.0, 7.0), (3, 1.0, 33.6053), (3, 1.5, 7.0), (3, 1.5, 33.6053),
            (4, 0.1, 15.0), (4, 0.03, 33.6053), (4, 1.0, 7.0), (4, 1.0, 33.6053))


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def setup(rule, k, s1=None):
    W.G9_CONS, W.G9_CONS_K = rule, k
    W.G9_M1_S1 = S1_DEFAULT if s1 is None else s1
    w = W.build(0)
    w.g9_G = None
    W._g9_init(w)
    w.last_prac[0, 0] = 0
    w.decay_cal = 0
    return w


def lesson(w, d, kind=1, gain=None):
    """A lesson on day d: theta gains .5, or (gain given) that share of the room left below the limit. As in
    world._g9_study, the event follows the gain and only the lesson's own gain enters G (not the event's restoring
    rise, which an earlier version of this helper added to G too, so G outgrew theta's gain)."""
    W.decay_to(w, d)
    th0 = w.theta[0, 0]
    w.theta[0, 0] += 0.5 if gain is None else gain * max(w.limit()[0, 0] - th0, 0.0)
    dg = w.theta[0, 0] - th0
    W._g9_event(w, I, K, np.array([kind]), np.array([0.5]), d)
    W._g9_add(w, I, K, np.array([dg]))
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


def kept_path(rule, k, s1, days, per_day):
    """Kept shares at GAPS after the lessons on days: one decay_to per gap from the end of practice, or one per day."""
    def start():
        w = setup(rule, k, s1)
        pre = lesson(w, days[0], gain=0.5)
        for d in days[1:]:
            lesson(w, d, gain=0.5)
        return w, pre, w.theta[0, 0]
    out = []
    if per_day:
        w, pre, end = start()
        for t in range(1, GAPS[-1] + 1):
            W.decay_to(w, days[-1] + t)
            if t in GAPS:
                out.append((w.theta[0, 0] - pre) / (end - pre))
        return out
    for g in GAPS:
        w, pre, end = start()
        W.decay_to(w, days[-1] + g)
        out.append((w.theta[0, 0] - pre) / (end - pre))
    return out


def monotone():
    """The kept share never rises with the gap, for every rule, setting, schedule and reading."""
    bad = []
    for (rule, k, s1), (name, days) in ((x, y) for x in SETTINGS for y in SCHEDULES.items()):
        reads = {m: kept_path(rule, k, s1, days, m == "per day") for m in ("per gap", "per day")}
        for m, ks in reads.items():
            if not all(b <= a + 1e-9 for a, b in zip(ks, ks[1:])):
                bad.append(f"rule {rule} K {k} S1 {s1} {name} {m}: " + "/".join(f"{x:.3f}" for x in ks))
        if rule in (3, 4) and not np.allclose(reads["per gap"], reads["per day"], rtol=0, atol=1e-6):
            bad.append(f"rule {rule} K {k} S1 {s1} {name}: per gap and per day differ by "
                       f"{max(abs(a - b) for a, b in zip(reads['per gap'], reads['per day'])):.4f}")
    check(f"monotone: the kept share never rises with the gap ({len(SETTINGS)} settings x {len(SCHEDULES)} "
          f"schedules x 2 readings), and DOL and CHAINC do not depend on the readout's step", not bad,
          "; ".join(bad[:8]) + (f" ... ({len(bad)} in all)" if len(bad) > 8 else ""))
    return bad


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
    for rule in (1, 2, 3, 4):   # a time within the day (some readouts pass one) counts as its calendar day
        w = setup(rule, 0.05)
        lesson(w, 0)
        try:
            W.decay_to(w, 3.5)
            W._g9_event(w, I, K, np.array([1]), np.array([0.5]), 3.5)
            W.decay_to(w, 4.25)
            check(f"rule {rule}: a fractional calendar day is read as its day",
                  w.cons_cal == 4 and isinstance(w.cons_cal, int))
        except (TypeError, IndexError) as e:
            check(f"rule {rule}: a fractional calendar day is read as its day", False, repr(e))
    monotone()
    W.G9_CONS, W.G9_CONS_K, W.G9_M1_S1 = 0, 0.0, S1_DEFAULT
    n_fail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - n_fail} passed, {n_fail} failed")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
