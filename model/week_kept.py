"""How much of a newly practised skill is left some weeks later, on new questions (KW_change, KW_change_same).

    python3 week_kept.py [--seed N]                          # one world: the statistics below
    OVERRIDE="G9=0" python3 week_kept.py                     # the same under another memory form

Two kinds of study ask this, and they answer differently.
  Different learners at each delay, so nobody has met the test before. On new mathematics problems the later group does worse:
    Rohrer, Dedrick & Stershic 2015 (https://doi.org/10.1037/edu0000001, Figure 4), grade 7, 1 and 30 days: 80% then 74% after
    mixed practice, 64% then 42% after blocked. Ebersbach & Barzagar Nazari 2020 (https://doi.org/10.3389/fpsyg.2020.00811, p. 4),
    students, 1 and 5 weeks: 2.53 then 1.63 points of 5. Rohrer & Taylor 2006 (https://doi.org/10.1002/acp.1266, Figure 1),
    students, 1 and 4 weeks: 75% then 32%, 70% then 64%, 69% then 28%, 67% then 27%.
  The same learners at both delays, no feedback at any time. Little or nothing is lost:
    Barzagar Nazari & Ebersbach 2019 (https://doi.org/10.1002/acp.3485, Tables 1 and 2), 1 and 6 weeks: grade 7, 44% then 45% and
    51% then 51%; grade 3, 82% then 86% and 91% then 92%.
Sitting the first test may be what holds the skill in the second kind, so each is read with its own design.

From one school day the world is branched into two arms, as in Barzagar Nazari & Ebersbach: two lessons on a maths skill the
curriculum does not reach in the window, then nine attempts, all on one day or three on each of three days in a row. Ordinary school
days go on. The tests use one table of new questions, which teaches nothing and is not remembered. Each statistic is a change, in
log odds of the mean share right, so it does not need the simulator to start at a source's level.

  KW_change          five weeks less one week after the last practice day, for learners who sit one test only; practice shows the answer
  KW_change_same     six weeks less one week where the first test is also worked as three attempts, and neither practice nor test shows
                     an answer
  KW_before, KW_week1, KW_week5   the mean share right before the lessons and at the two tests of KW_change
  KW_spaced          the three-day arm less the one-day arm at one week, in share right (beside it; nothing rests on it)
All are means over the two arms. What it cannot see: skill that fades within days is gone before the first test, so a small loss is
not proof that little was forgotten; read it beside KW_week1.

Mismatches with the sources: one short unit stands for units of a few days to three months; the simulated learners start from what they
have on the skill; there is no summary sheet. Report-only; the pattern run does not call it. The branches draw from streams of their
own, and the world handed in is left as it was.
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
WEEK1, WEEK5, WEEK6 = 7, 35, 42  # calendar days after the last practice day
ITEMS = 40
STREAM = 5611


def _share(b, k):
    """Each learner's share right on the table of new questions; teaches nothing and is not remembered."""
    main, b.rng = b.rng, np.random.default_rng([int(b.seed), STREAM, 2])
    s = W.test_score(b, W.MATHS, n_items=ITEMS, comps=[k], form=STREAM, select=False)
    b.rng = main
    return np.asarray(s, float)


def arm(w, sheets, same=False):
    """[before, one week, later]: each learner's share right, for sheets = attempts on each of the PRACTICE days. same: the learners sit
    the first test as attempts too, no answer is ever shown, and the later test is at six weeks in place of five."""
    b = W.branch(w)
    every, none = np.arange(W.N_LEARNERS), np.full(W.N_LEARNERS, -1)
    k = W.comp(W.MATHS, SKILL)
    own = np.random.default_rng([int(w.seed), STREAM, 1])
    first = b.day
    last = W.calendar(first + PRACTICE[-1])
    tests = (WEEK1, WEEK6 if same else WEEK5)
    out = [_share(b, k)]

    def attempts(x, n):
        main, x.rng = x.rng, own
        for _ in range(n):
            W.attempt(x, every, W.MATHS, np.full(len(every), k), none, log=False, help_ok=False, feedback="none" if same else None)
        x.rng = main

    def extra(x):
        day = x.day - first
        if day in LESSONS:
            main, x.rng = x.rng, own
            W.lessons(x, every, [k])
            x.rng = main
        if day in PRACTICE:
            attempts(x, sheets[PRACTICE.index(day)])
        if W.calendar(x.day) - last in tests:
            out.append(_share(x, k))
            if same and len(out) == 2:
                attempts(x, SHEET)

    while len(out) < 3:
        assert W.calendar(b.day) <= last + tests[1], "a test day was missed"
        W.school_day(b, extra=extra)
    return out


def change(arms):
    """The mean over arms of the change in log odds of the mean share right, from [(before, first test, later test), ...]."""
    m = np.array([[np.mean(x) for x in a] for a in arms])[:, 1:]
    if not ((m > 0) & (m < 1)).all():
        return float("nan")
    lo = np.log(m / (1 - m))
    return float((lo[:, 1] - lo[:, 0]).mean())


def week_kept(w):
    assert w.day + PRACTICE[-1] + 32 < SKILL * W.DAYS_PER_COMP, "the curriculum teaches the skill inside the window"
    plans = ((3 * SHEET, 0, 0), (SHEET,) * 3)
    a = [arm(w, p) for p in plans]
    m = np.array([[x.mean() for x in y] for y in a])
    return {"KW_change": change(a), "KW_change_same": change([arm(w, p, same=True) for p in plans]), "KW_before": float(m[:, 0].mean()),
            "KW_week1": float(m[:, 1].mean()), "KW_week5": float(m[:, 2].mean()), "KW_spaced": float(m[1, 1] - m[0, 1])}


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
