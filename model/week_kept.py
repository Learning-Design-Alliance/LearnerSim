"""How much of a newly practised skill is still there five weeks later, on new questions (KW_change).

    python3 week_kept.py [--seed N]                          # one world: the statistics below
    OVERRIDE="G9=0" python3 week_kept.py                     # the same under another memory form

The source (Barzagar Nazari & Ebersbach 2019, https://doi.org/10.1002/acp.3485; open copy at the University of Kassel, handle
123456789/11972) taught 118 seventh graders (mean age 13 years 5 months) basic probability in two lessons. Five to seven days
later they worked three practice sheets of three exercises, all on one day or one sheet on each of three consecutive days. They
were tested one week and six weeks after the practice, on "tasks similar but not identical to those that were worked on" (p. 291),
with no feedback on practice or tests and the topic not reviewed. Mean share right (Table 2, p. 294): one day 44% then 45%, three
days 51% then 51%. The same children sat both tests.

week_kept(w) does the nearest thing the simulator has. From one school day the world is branched into the same two arms. Both get
two lessons on a maths skill the curriculum does not reach in the window, then nine attempts, and live ordinary school days. Both
are tested 7 and 42 days after the third practice day, on the same table of new questions, which neither teaches nor is
remembered. The statistic is a change between two tests of the same learners, so it does not need the simulator to start at the
source's level; it is taken in log odds because the two levels differ.

  KW_change          log odds of the mean share right at six weeks less that at one week, mean of the two arms
  KW_change_tested   the same with the first test also worked as three practice attempts: how far taking the test could itself
                     hold the skill. The simulator's attempts show the answer, the source's test did not, so it is an upper reading
  KW_week1, KW_week6 the mean share right at each test; KW_before, the same test before the lessons
  KW_spaced          the three-day arm less the one-day arm at one week, in share right (beside it; nothing rests on it)

Mismatches with the source: the simulator's practice shows the answer after each attempt and has no summary sheet; one skill stands
for a short unit; its learners start from what they already have on the skill, the source gives no such baseline. Report-only; the
pattern run does not call it. The branches draw from streams of their own, and the world handed in is left as it was.
"""
from __future__ import annotations

import argparse
import json

import numpy as np

import world as W

START = 62                  # school day of the first lesson; the skill's own lesson comes on day SKILL x DAYS_PER_COMP, after the window
SKILL = 3                   # the maths skill taught
LESSONS = (0, 3)            # school days after START
PRACTICE = (8, 9, 10)       # three consecutive school days; the first is 7 calendar days after the second lesson
SHEET = 3                   # attempts a sheet
WEEK1, WEEK6 = 7, 42        # calendar days after the last practice day
ITEMS = 40
STREAM = 5611


def _share(b, k):
    """Each learner's share right on the table of new questions; teaches nothing and is not remembered."""
    main, b.rng = b.rng, np.random.default_rng([int(b.seed), STREAM, 2])
    s = W.test_score(b, W.MATHS, n_items=ITEMS, comps=[k], form=STREAM, select=False)
    b.rng = main
    return np.asarray(s, float)


def arm(w, sheets, tested=False):
    """(before, one week, six weeks): each learner's share right, for sheets = attempts on each of the PRACTICE days."""
    b = W.branch(w)
    every, none = np.arange(W.N_LEARNERS), np.full(W.N_LEARNERS, -1)
    k = W.comp(W.MATHS, SKILL)
    own = np.random.default_rng([int(w.seed), STREAM, 1])
    first = b.day
    last = W.calendar(first + PRACTICE[-1])
    out = [_share(b, k)]

    def attempts(x, n):
        main, x.rng = x.rng, own
        for _ in range(n):
            W.attempt(x, every, W.MATHS, np.full(len(every), k), none, log=False, help_ok=False)
        x.rng = main

    def extra(x):
        day = x.day - first
        if day in LESSONS:
            main, x.rng = x.rng, own
            W.lessons(x, every, [k])
            x.rng = main
        if day in PRACTICE:
            attempts(x, sheets[PRACTICE.index(day)])
        if W.calendar(x.day) - last in (WEEK1, WEEK6):
            out.append(_share(x, k))
            if tested and len(out) == 2:
                attempts(x, SHEET)

    while len(out) < 3:
        assert W.calendar(b.day) <= last + WEEK6, "a test day was missed"
        W.school_day(b, extra=extra)
    return out


def change(arms):
    """KW_change from [(before, one week, six weeks), ...], one entry an arm: the mean over arms of the change in log odds."""
    m = np.array([[np.mean(x) for x in a] for a in arms])[:, 1:]
    if not ((m > 0) & (m < 1)).all():
        return float("nan")
    lo = np.log(m / (1 - m))
    return float((lo[:, 1] - lo[:, 0]).mean())


def week_kept(w):
    assert w.day + PRACTICE[-1] + 32 < SKILL * W.DAYS_PER_COMP, "the curriculum teaches the skill inside the window"
    plans = ((3 * SHEET, 0, 0), (SHEET,) * 3)
    a = [arm(w, p) for p in plans]
    t = [arm(w, p, tested=True) for p in plans]
    m = np.array([[x.mean() for x in y] for y in a])
    return {"KW_change": change(a), "KW_change_tested": change(t), "KW_before": float(m[:, 0].mean()),
            "KW_week1": float(m[:, 1].mean()), "KW_week6": float(m[:, 2].mean()), "KW_spaced": float(m[1, 1] - m[0, 1])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    w = W.build(a.seed)
    for _ in range(START):
        W.school_day(w)
    print(json.dumps({"seed": a.seed, **week_kept(w)}))


if __name__ == "__main__":
    main()
