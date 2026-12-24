"""KW_change and KW_change_same (model/week_kept.py): what is left of a new skill weeks after practice.

    python3 checks/test_week_kept.py

The arithmetic is checked by hand. A built world (200 learners) checks the design (the same practice in both arms, tests on days
7 and 35, or 7 and 42 for learners tested twice, no test that teaches or is remembered, the world handed in left as it was) and that the reading can fail: a loss planted between
the tests is found, fading switched off reads as no loss, and fading that is over within days is shown to escape it.
"""
import copy
import os
import sys
from multiprocessing import get_context
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import week_kept as KW  # noqa: E402
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def warm():
    w = W.build(3)
    for _ in range(KW.START):
        W.school_day(w)
    return w


def test_arithmetic():
    lo = lambda p: np.log(p / (1 - p))  # noqa: E731
    a = [(np.array([.1, .1]), np.array([.4, .6]), np.array([.2, .4])), (np.array([.1, .1]), np.array([.5, .7]), np.array([.6, .6]))]
    check("the change is the mean over arms of log odds, later test less first",
          abs(KW.change(a) - ((lo(.3) - lo(.5)) + (lo(.6) - lo(.6))) / 2) < 1e-12)
    check("a loss is negative", KW.change(a[:1]) < 0)
    check("nobody right: no finite value", np.isnan(KW.change([(a[0][0], np.zeros(2), np.array([.2, .4]))])))
    check("everybody right: no finite value", np.isnan(KW.change([(a[0][0], np.ones(2), np.array([.2, .4]))])))


def test_design(w):
    seen, tries, lessons = [], [], []
    share, attempt, teach = KW._share, W.attempt, W.lessons
    k = W.comp(W.MATHS, KW.SKILL)

    def spy_share(b, kk):
        th, rng = b.theta.copy(), copy.deepcopy(b.rng.bit_generator.state)
        r = share(b, kk)
        seen.append((W.calendar(b.day), np.array_equal(th, b.theta) and rng == b.rng.bit_generator.state, np.array_equal(r, share(b, kk))))
        return r

    def spy_attempt(b, idx, d, kk, *a, **kw):
        if len(idx) and np.all(np.asarray(kk) == k):
            tries.append((W.calendar(b.day), len(idx), kw.get("feedback")))
        return attempt(b, idx, d, kk, *a, **kw)

    def spy_lessons(b, idx=None, ks=None):
        if ks == [k]:
            lessons.append(b.day)
        return teach(b, idx, ks)
    before = copy.deepcopy(w)
    KW._share, W.attempt, W.lessons = spy_share, spy_attempt, spy_lessons
    try:
        got = {}
        for name, plan, same in (("one day", (9, 0, 0), False), ("three days", (3, 3, 3), False), ("tested twice", (3, 3, 3), True)):
            seen.clear(), tries.clear(), lessons.clear()
            KW.arm(w, plan, same)
            got[name] = (list(seen), list(tries), list(lessons))
    finally:
        KW._share, W.attempt, W.lessons = share, attempt, teach
    last = W.calendar(w.day + KW.PRACTICE[-1])
    for name, (s, t, le) in got.items():
        twice = name == "tested twice"
        later = 42 if twice else 35
        check(f"{name}: tested before, and 7 and {later} days after the last practice day", [x[0] - last for x in s][1:] == [7, later] and len(s) == 3)
        check(f"{name}: a test teaches nothing, moves no stream and repeats exactly", all(x[1] and x[2] for x in s))
        n = 12 if twice else 9
        check(f"{name}: {n} attempts by every learner, {'no answer' if twice else 'the answer'} shown",
              len(t) == n and all(x[1] == W.N_LEARNERS and x[2] == ("none" if twice else None) for x in t), str(len(t)))
        check(f"{name}: two lessons on the skill", len(le) == 2)
    check("tested twice: the three extra attempts are on the first test's day", [x[0] - last for x in got["tested twice"][1]][9:] == [7] * 3)
    check("the three practice days follow one another", [x[0] for x in got["three days"][1]][::3] == [last - 2, last - 1, last])
    check("the first practice is 5 to 7 days after the second lesson", 5 <= W.calendar(w.day + KW.PRACTICE[0]) - W.calendar(w.day + KW.LESSONS[1]) <= 7)
    same = all(np.array_equal(getattr(before, a), getattr(w, a)) for a in ("theta", "last_prac", "fam", "span"))
    check("the world handed in is left as it was", same and before.day == w.day and before.rng.bit_generator.state == w.rng.bit_generator.state)


def lose_half(w):
    """A plant: on the school day after the first test, every learner loses half of what they hold on the skill above their start."""
    k, day, when = W.comp(W.MATHS, KW.SKILL), W.school_day, W.calendar(w.day + KW.PRACTICE[-1]) + KW.WEEK1

    def planted(b, extra=None):
        was = W.calendar(b.day)
        r = day(b, extra=extra)
        if was == when:
            b.theta[:, k] -= .5 * np.maximum(b.theta[:, k] - b.theta0[:, k], 0)
        return r
    W.school_day = planted


READINGS = {"base": {}, "again": {}, "slow": {"G9_M1_S1": 15.}, "fast": {"G9_M1_S1": 5.}, "none": {"G9_M1_S1": 1e6, "KC_HALF": 1e6}, "half": "plant"}


def reading(name):  # on the world built before the fork
    s = READINGS[name]
    if s == "plant":
        lose_half(WORLD)
    else:
        for k, v in s.items():
            setattr(W, k, v)
    return KW.week_kept(WORLD)


def test_can_fail():
    with get_context("fork").Pool(min(4, os.cpu_count() or 1), maxtasksperchild=1) as pool:  # a fresh process each: no setting carries over
        r = dict(zip(READINGS, pool.map(reading, READINGS, chunksize=1)))
    c = {k: v["KW_change"] for k, v in r.items()}
    check("the reading repeats exactly", r["again"] == r["base"])
    check("all six keys are finite", all(len(v) == 6 and all(np.isfinite(x) for x in v.values()) for v in r.values()))
    check("half of the gain taken away between the tests: a much larger loss, and the first test unmoved",
          c["half"] < c["base"] - .2 and r["half"]["KW_week1"] == r["base"]["KW_week1"])
    check("fading over weeks made faster: a larger loss", c["slow"] < c["base"])
    check("fading switched off in the window: no loss, so the reading can also find none", c["none"] > -.05)
    check("half taken away is found in learners tested twice as well", r["half"]["KW_change_same"] < r["base"]["KW_change_same"] - .2)
    # what the reading cannot see, kept as a test so that nobody reads a small loss as "nothing was forgotten"
    check("fading over days is over before the first test: that test is lower and the change is not larger",
          r["fast"]["KW_week1"] < r["slow"]["KW_week1"] and c["fast"] > c["slow"])


if __name__ == "__main__":
    test_arithmetic()
    WORLD = warm()
    test_can_fail()
    test_design(WORLD)
    bad = [n for n, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(bad)} of {len(RESULTS)} passed")
    sys.exit(1 if bad else 0)
