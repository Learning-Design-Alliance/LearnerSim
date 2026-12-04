"""The log's `quit` column under QUIT_LOG (D0049): off, the world is byte-identical; on, the column marks exactly the
failed attempts whose quit draw ended the domain's sitting while planned slots remained.

    python3 checks/test_quit_log.py

Builds two worlds (N 200, the school year to SUMMER_AT, about two minutes), one with QUIT_LOG 0 and one with QUIT_LOG 1,
from the same seed. Prints pass or fail per test and counts only: no statistic of a built world is printed.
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


def built(quit_log, days=None):
    W.QUIT_LOG = quit_log
    try:
        w = W.build(0)
        for _ in range(days or W.SUMMER_AT):
            W.school_day(w)
    finally:
        W.QUIT_LOG = 0
    return w


def main():
    off, on = built(0), built(1)
    lo, ln = W.logs(off), W.logs(on)
    check("off: the log has no `quit` column", "quit" not in lo)
    same = set(ln) - {"quit"} == set(lo) and all(np.array_equal(lo[k], ln[k]) for k in lo)
    check("on: every other log column equals the off world's, element for element (no draw)", same)
    state = all(np.array_equal(getattr(off, a), getattr(on, a)) for a in ("theta", "stab", "quit_days", "prac_days"))
    check("on: theta, stability, quit days and practice days equal the off world's", state)
    check("on: the world's random stream is where the off world's is",
          off.rng.bit_generator.state == on.rng.bit_generator.state)

    q = ln.get("quit", np.array([], bool))
    check("on: `quit` is boolean, one per logged row", q.dtype == np.bool_ and len(q) == len(ln["learner"]))
    check("on: a quit is a failed attempt", not (q & ln["correct"]).any(), f"{int(q.sum())} quits")
    who, day, dom = ln["learner"].astype(np.int64), ln["day"].astype(np.int64), ln["domain"].astype(np.int64)
    o = np.lexsort((np.arange(len(who)), dom, day, who))
    w2, d2, m2, q2 = who[o], day[o], dom[o], q[o]
    last = np.r_[(w2[1:] != w2[:-1]) | (d2[1:] != d2[:-1]) | (m2[1:] != m2[:-1]), True]
    check("on: every quit is its learner x day x domain group's last logged attempt", not (q2 & ~last).any())
    fl = (~ln["correct"].astype(bool))[o] & last
    check("on: some failed last attempts are not quits (forced ends exist) and some are",
          (fl & ~q2).any() and q2.any(), f"{int((fl & ~q2).sum())} forced, {int(q2.sum())} quits")
    check("on: quits never exceed the days the quit draw fired (quit_days counts a fired draw on a last slot too)",
          int(q.sum()) <= int(on.quit_days.sum()) and int(q.sum()) > 0)

    fails = [n for n, ok in RESULTS if not ok]
    print(f"test_quit_log: {len(RESULTS) - len(fails)} of {len(RESULTS)} pass")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
