#!/usr/bin/env python3
"""Worked examples with fixed numbers for the simulator's main memory and lesson rules, and a case at each edge.

    python3 checks/test_worked_examples.py      # a few seconds; exit 1 if an example is off

The property tests write a rule out again with the simulator's own names, so a wrong number inside a rule can hide in both
places, and a condition moved by one day shows only at the exact day. Here every expected number was worked out from the rule
as it is written down (by hand, or in a few separate lines where it needs an exponential), with the sum beside it, and each
condition is tried on both sides of its edge.

The settings are set below to round values, so that the sums can be followed. Some happen to equal the defaults, others do
not; none is a target or a result. So a deliberate change of a default doesn't fail here, and neither does an accidental one;
that is not what this file looks for. If a rule itself is changed on purpose, work its example out again by hand; never paste in what
the simulator returns.

One learner's numbers stand in one row of a small world whose states are all overwritten. Random draws are given, not drawn.
"""
from __future__ import annotations

import copy
import os
import sys
from pathlib import Path
from types import SimpleNamespace

os.environ.setdefault("OMP_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import numpy as np  # noqa: E402

import world as W  # noqa: E402

OFF = """WD_CLOCK KIND_KNOWN ABSENT_DAYS MNEMONIC XFER MEM_FLOOR MEM_INTF MEM_SAV TWO_STORE SUMMER_USE NO_DECAY R30_FLOOR_GAIN R30_LAB_DAYS
R30_RET_HALF CURRIC_LESSON M1S M1F DUR_FORM G9_CONS G9_DL G9_TT G9_M1_FB FADE_SPEED_C COND_LEVEL CARRY_KAPPA ATL_GROWTH RATE_COMMON PREREQ_GATE
ABL_ANCHOR ABL_MIS ABL_GROWTH_COUP LESSON_ONE_PATH HELP_DAY R401_SD R401_SDF R56_POT""".split()
MADE_UP = {
    "FLOOR_FRAC": .5, "ROLE_FLOOR_FAM": 1.0, "FAM_HALF_X": 2.0,                             # waiting
    "SPACE_RULE": "v7h", "SP_G2": 2.0, "SP_FAIL": .85, "HALF_MAX": 2000.0,                  # a review
    "G_LESSON": .16, "LESSON_PREP": 1.0, "G_UNANCHORED": .125, "ENC_FLOOR": .3, "ENC_K": 8.0, "ENC_MID": .3, "ACT_DAYS": 10.0,
    "KC_HALF": 200.0, "BETA_LAMBDA": 1.0, "MIS_GROW": .15, "SPILL": .3, "FAM_LESSON": .3,   # a lesson
    "SPAN_CASE": .05, "SPAN_CMP": .25, "SPAN_INV": .2, "SPAN_G": .05,                       # transfer span
    "G9": 5, "G9_GFIX": 1, "G9_T1": 10.0, "G9_R102_AS": .5, "G9_M1_S1": 30.0, "G9_M1_M": 3.0,   # the quick part
    "S0": 1.0, "G_STAB": 9.0, "S_EXP": .5, "R_EFF": .8, "FAIL_FRAC": .5, "STUDY_FRAC": .2, "FB_S": 1.0,   # one question
    "HELP_DECAY": .7,
}
for _name in OFF + list(MADE_UP):
    assert hasattr(W, _name), f"{_name} is gone from world.py: work its examples out again"
W.N_LEARNERS = 125
BASE = W.build(0)
for _name in OFF:
    setattr(W, _name, type(getattr(W, _name))(0))
for _name, _value in MADE_UP.items():
    setattr(W, _name, _value)
N = W.N_LEARNERS
EVERY = np.arange(N)


def fresh():
    """Every skill at level .5 of 1, started at 0, never practised; nothing leans on anything; no quick part, no wrong idea."""
    w = copy.deepcopy(BASE)
    for name, value in (("theta", .5), ("theta0", 0.), ("peak", .5), ("half", 100.), ("k_tilde", 1.), ("M", 0.), ("last_prac", -1),
                        ("fam", 0.), ("fam_peak", 0.), ("span", .3), ("prim", 0.), ("prim_peak", 0.), ("b", 0.), ("engage", 0.), ("drift", 0.)):
        getattr(w, name)[:] = value
    w.g9_G = w.r56_day = None
    w.day = w.decay_cal = 0
    return w


def same(what, got, want, rel=1e-9):
    got, want = np.broadcast_arrays(np.asarray(got, float), np.asarray(want, float))
    off = ~np.isclose(got, want, rtol=rel, atol=1e-12)
    assert not off.any(), f"{what}: worked out {want[off][:5].tolist()}, the simulator says {got[off][:5].tolist()}"


# ------------------------------------------------------------------------------------------------------------- waiting

def waited(rows, today, until):
    """rows: level, start, highest level, half-life, last practised. The levels after waiting."""
    w = fresh()
    for i, (level, start, peak, half, last) in enumerate(rows):
        w.theta[i, 0], w.theta0[i, 0], w.peak[i, 0], w.half[i, 0], w.last_prac[i, 0] = level, start, peak, half, last
    w.decay_cal = today
    W.decay_to(w, until)
    return w, w.theta[:len(rows), 0]


def test_waiting():
    """What stands above the floor falls by (1 + days before / half) / (1 + days now / half), the days counted from the last practice. The
    floor is the higher of the start and half of the highest level."""
    w, got = waited([
        (.6, .2, .7, 100, 10),    # floor .35; .35 + .25 x 1.1 / 1.4
        (.6, .5, .7, 100, 10),    # the start is the higher floor: .5 + .1 x 1.1 / 1.4
        (.3, .2, .7, 100, 10),    # below the floor already: stays
        (.35, .2, .7, 100, 10),   # exactly on it: stays
        (.6, .2, .7, 100, -1),    # never practised: stays
        (.6, .2, .7, 100, 0),     # practised on day 0 counts as practised: .35 + .25 x 1.2 / 1.5
        (.6, .2, .7, 100, 20),    # practised today: .35 + .25 / 1.3
        (.6, .2, .7, 30, 20),     # after one half-life half is left: .35 + .25 / 2
    ], 20, 50)
    same("30 days' wait", got, [.5464285714285714, .5785714285714286, .3, .35, .6, .55, .5423076923076923, .475])
    assert w.decay_cal == 50, "the clock has not moved to the new day"
    same("1000 days", waited([(.6, .2, .7, 100, 10)], 20, 1010)[1], [.375])           # .35 + .25 x 1.1 / 11


def test_waiting_starts_the_next_day():
    row = [(.6, .2, .7, 100, 20)]
    for until in (19, 20):                                                            # yesterday, today: nothing, and the clock stays
        w, got = waited(row, 20, until)
        same("no wait", got, [.6])
        assert w.decay_cal == 20, "the clock moved"
    same("one day", waited(row, 20, 21)[1], [.5975247524752475])                      # .35 + .25 / 1.01


def test_familiarity_waits_longer():
    """Familiarity falls the same way toward half of its own highest value, here with twice the half-life."""
    w = fresh()
    w.fam[:3, 0], w.fam_peak[:3, 0], w.last_prac[:3, 0], w.decay_cal = [.9, .4, .9], .9, [10, 10, -1], 20
    W.decay_to(w, 50)
    same("familiarity", w.fam[:3, 0], [.84375, .4, .9])                               # .45 + .45 x 1.05 / 1.2; below the floor; never practised


def quick(w, part, there, hold, since):
    """Give skill 0 a quick part: its size, the share still there, how long it holds, the day it was last used."""
    w.g9_G = None
    W._g9_init(w)
    w.g9_G[:, 0], w.g9_ret[:, 0], w.g9_S[:, 0], w.g9_tev[:, 0], w.g9_seen[:, 0] = part, there, hold, since, True
    return w


def test_the_quick_part_fades_first():
    """The quick part falls to exp(-days / hold), never taking the level below its start; then what stands above the floor falls as above."""
    w = fresh()
    w.theta[:, 0], w.peak[:, 0], w.last_prac[:, 0], w.decay_cal = .8, .4, 20, 20
    w.theta0[1, 0] = .7
    quick(w, .4, 1., 30., 20)
    W.decay_to(w, 50)
    # .8 - .4 x (1 - 1/e) = .5471517765; floor .2; .2 + .3471517765 / 1.3. The second stops at its start.
    same("level", w.theta[:2, 0], [.46703982805, .7])
    same("share still there", w.g9_ret[0, 0], .36787944117)
    same("size of the quick part", w.g9_G[:2, 0], [.30769230769, .4])           # .4 / 1.3; not moved where nothing stands above the floor


# ------------------------------------------------------------------------------------------------------------ a review

def reviewed(rows, today):
    """rows: half-life, last practised, right or not. The half-lives after the review."""
    w = fresh()
    half, last, right = (np.array(x) for x in zip(*rows))
    i = np.arange(len(rows))
    w.half[i, 0], w.last_prac[i, 0] = half, last
    W.space(w, i, np.zeros(len(i), int), today, right.astype(bool))
    return w.half[i, 0]


def test_a_review_that_was_right():
    """The half-life grows by 1 + 2 x (1 - R), with R = 1 / (1 + days / half), and stops at 2000."""
    same("right", reviewed([
        (100, 1000, True),    # the same day: nothing
        (100, 999, True),     # exactly one day: R = 100/101, 100 x 103/101
        (100, 975, True),     # 25 days: R = .8, x 1.4
        (100, 100, True),     # 900 days: R = .1, x 2.8
        (1000, 0, True),      # 1000 days: R = .5, x 2, just the cap; and a practice on day 0 counts
        (1500, 0, True),      # R = .6, x 1.8 would be 2700
        (100, -1, True),      # never practised before: nothing
    ], 1000), [100, 101.98019801980197, 140, 280, 2000, 2000, 100])


def test_a_review_that_was_wrong():
    """A wrong answer leaves .85 of the half-life, whatever the wait; a second one on the same day takes nothing."""
    same("wrong", reviewed([(100, 1000, False), (100, 999, False), (100, 975, False), (100, 100, False), (2000, 0, False), (100, -1, False)], 1000),
         [100, 85, 85, 85, 1700, 100])


def test_a_review_and_the_quick_part():
    """How long the quick part holds (made up: a study adds 5 x (1 - R), the first right answer makes it at least 30, a later one multiplies
    it by 1 + 2 x (1 - R) / (1 - 1/e)); any event brings the part back whole."""
    def then(kind, day, hold=30., since=10., had_success=True, seen=True, limit=1.):
        w = quick(fresh(), .4, .5, hold, since)
        w.k_tilde[0, 0], w.g9_seen[0, 0], w.g9_succ[0, 0] = limit, seen, had_success
        zero = np.array([0])
        W._g9_event(w, zero, zero, np.array([kind]), np.array([.5]), day)
        assert w.g9_tev[0, 0] == day and w.g9_ret[0, 0] == 1, "the event did not start the part anew"
        return w.g9_S[0, 0], w.theta[0, 0]
    wrong, right, lesson = 0, 1, 2
    same("a first lesson", then(lesson, 0, hold=10., seen=False, had_success=False)[0], 15)       # 10 + 5 x 1
    same("the first right answer", then(right, 10, hold=15., had_success=False)[0], 30)           # raised to 30
    same("the first one on a part that holds longer", then(right, 10, hold=40., had_success=False)[0], 40)
    same("right again the same day", then(right, 10)[0], 30)                                      # R = 1: nothing
    same("right a day later", then(right, 11)[0], 33.1118019239)                                  # R = exp(-1/30): x 1.1037267308
    same("right 30 days later", then(right, 40)[0], 90)                                           # R = 1/e: x 3
    same("wrong 30 days later", then(wrong, 40)[0], 33.1606027941)                               # 30 + 5 x (1 - 1/e)
    same("the level comes back", then(right, 11)[1], .7)                                          # .5 + .4 x (1 - .5)
    same("but not past the limit", then(right, 11, limit=.6)[1], .6)


# ------------------------------------------------------------------------------------------------------------ a lesson

def lesson(rows, day=45, before=None):
    """A lesson on skill 1, for one learner a row. Its anchor is skill 40: its level, and the day it was last used (63 is today).
    rows: level, anchor's level, anchor last used, draw for taking hold, strength of a wrong idea, draw for mixing with it."""
    w = fresh()
    w.day = day
    w.prim_of[:] = -1
    w.prim_of[1] = 0
    w.M[1, 40] = 1.0
    hold, mix = np.zeros((N, 4)), np.ones((N, 4))
    for i in EVERY:
        level, anchor, used, u, wrong, v = rows[i] if i < len(rows) else (.5, .3, 63, 0., 0., 1.)
        w.theta[i, 1], w.theta[i, 40], w.last_prac[i, 40], w.prim[i, 0, 0] = level, anchor, used, wrong
        w.k_tilde[i, 1] = 1 - anchor                                                  # so that every limit is 1
        hold[i], mix[i] = u, v
    w.fam[:, 1] = .2
    if before:
        before(w)
    w.k_tilde[:, 40] = 1.0
    draws = iter([hold, mix])
    w.rng = SimpleNamespace(random=lambda shape: next(draws))
    W.lessons(w)
    return w


HOLDS, NOT, NO_MIX = .64, .66, 1.          # on an anchor of .3 a lesson takes hold with chance .3 + .7 / 2 = .65
A_WRONG_IDEA = (.8, .95)                   # a wrong idea of .8 mixes with it with chance 1 / (1 + exp(-6 x .5)) = .9526


def test_what_a_lesson_adds():
    """.16 x the room left (1 - level / limit); an eighth of it if it did not take hold; half of either if it mixed with a wrong idea."""
    w = lesson([
        (.5, .3, 63, HOLDS, 0., NO_MIX),        # .16 x .5
        (.5, .3, 63, NOT, 0., NO_MIX),          # .08 / 8
        (.5, .3, 63, HOLDS, *A_WRONG_IDEA),     # .08 / 2
        (.5, .3, 63, NOT, *A_WRONG_IDEA),       # .08 / 8 / 2
        (.5, .3, 63, HOLDS, .8, .955),          # the draw is just past .9526: not mixed
        (.5, .3, 63, HOLDS, .3, 0.),            # a wrong idea exactly as strong as the anchor never mixes
        (.9, .3, 63, HOLDS, 0., NO_MIX),        # .16 x .1
        (1., .3, 63, HOLDS, 0., NO_MIX),        # no room
    ])
    same("level", w.theta[:8, 1], [.58, .51, .54, .505, .58, .58, .916, 1.])
    same("the wrong idea", w.prim[:6, 0, 0], [0, 0, .83, .83, .8, .3])                # mixed: .8 + .15 x .2
    same("the same idea in other settings", w.prim[:6, 0, 1], [0, 0, .009, .009, 0, 0])   # .3 of the .03
    same("familiarity", w.fam[:8, 1], .44)                                            # .2 + .3 x .8
    assert (w.last_prac[:, 1] == 63).all(), "day 45 is calendar day 45 + 9 weekends = 63"
    same("skills without a lesson", w.theta[:, 0], .5)
    assert (w.last_prac[:, 0] == -1).all(), "a skill without a lesson was marked as practised"


def test_what_a_lesson_stands_on():
    """The anchor is the related skill's level x exp(-days since it was used / 10), as a share of its limit. It sets the chance of taking hold,
    .3 + .7 / (1 + exp(-8 x (anchor - .3))), and the half-life, 200 x exp(anchor - .3)."""
    w = lesson([
        (.5, .3, 63, .649, 0., NO_MIX), (.5, .3, 63, .651, 0., NO_MIX),               # anchor .3: chance .65, half-life 200
        (.5, .3, 53, .425, 0., NO_MIX), (.5, .3, 53, .427, 0., NO_MIX),               # ten days ago: .3 / e = .1103638; chance .4259
        (.5, .3, -1, .358, 0., NO_MIX), (.5, .3, -1, .359, 0., NO_MIX),               # never used: 0; chance .3582
        (.5, .5, 63, .882, 0., NO_MIX), (.5, .5, 63, .883, 0., NO_MIX),               # anchor .5: chance .8824
    ])
    same("level", w.theta[:8, 1], [.58, .51] * 4)
    same("half-life", w.half[:8:2, 1], [200, 165.452012634, 148.163644136, 244.280551632])


def test_a_lesson_for_a_higher_limit():
    """A learner whose limit is above the class mean gains more: x limit / mean limit."""
    def limits(w):
        w.k_tilde[:, 1] = np.r_[np.full(62, .9), np.full(62, .5), .7]                 # with the anchor's .3: 1.2, .8 and 1, mean 1
    w = lesson([], before=limits)
    same("level", w.theta[[0, 62, 124], 1], [.612, .548, .58])                        # .16 x 1.2 x (1 - .5 / 1.2); .16 x .8 x (1 - .5 / .8); .16 x .5


def test_a_lesson_has_its_day():
    """Every 45 school days, the next skill of each subject; eight skills, so none on day 360."""
    for day, taught in ((0, 0), (44, None), (45, 1), (46, None), (315, 7), (360, None)):
        w = lesson([], day=day)
        got = np.flatnonzero((w.last_prac[:, :W.PER_DOMAIN] >= 0).any(0)).tolist()
        assert got == ([] if taught is None else [taught]), f"day {day}: a lesson on {got}, worked out {taught}"


def test_a_failed_try_readies_the_lesson():
    """A failed try the same day adds a share (made up: .1) of the lesson's own gain; one from the day before adds nothing."""
    def failed(w):
        W._r56_mark(w, np.array([0, 1]), np.array([1, 1]), np.array([63, 62]))
    W.R56_POT = .1
    try:
        w = lesson([], before=failed)
    finally:
        W.R56_POT = 0.0
    same("level", w.theta[:3, 1], [.588, .58, .58])                                   # .08 + .008; .08; .08


# ----------------------------------------------------------------------------------------------------- the day's end

def test_the_day_ends():
    """The highest level so far is raised to today's level, never lowered; helplessness keeps .7; a pair of skills is one from a chance of .5."""
    w = fresh()
    w.day = 45
    w.theta[:3, 0], w.peak[:3, 0] = [.8, .5, .6], [.4, .7, .6]
    w.helpless[:] = .5
    w.pK[:], w.chunked[:], w.chunk_day[:] = 0., False, -1
    w.pK[:4, 0], w.chunked[3, 0], w.chunk_day[3, 0] = [.499, .5, .9, .9], True, 12
    W.end_of_day(w)
    same("highest level", w.peak[:3, 0], [.8, .7, .6])
    same("level", w.theta[:3, 0], [.8, .5, .6])
    same("helplessness", w.helpless, .35)
    assert w.chunked[:4, 0].tolist() == [False, True, True, True] and w.chunk_day[:4, 0].tolist() == [-1, 45, 45, 12], "the pair of skills"


def test_the_day_has_to_end_before_a_wait():
    """The floor is half of the highest level, so ending the day (.8, was .4) moves it from .2 to .4 and less is lost in one half-life."""
    got = []
    for ended in (True, False):
        w = fresh()
        w.theta[:, 0], w.peak[:, 0], w.last_prac[:, 0] = .8, .4, 0
        if ended:
            W.end_of_day(w)
        W.decay_to(w, 100)
        got.append(w.theta[0, 0])
    same("level after 100 days", got, [.6, .5])                                       # .4 + .4 / 2; .2 + .6 / 2


# ----------------------------------------------------------------------------------------------------- transfer span

def test_lessons_widen_the_span():
    """Each takes a share of what is left to 1: one case .05, two apart .1, two compared .25, inventing first (made up) .2."""
    for kind, want in (("tell", .335), ("separate", .37), ("compare", .475), ("invent", .44)):   # .3 + share x .7
        w = fresh()
        W.case_lesson(w, np.array([0]), 0, kind)
        same(kind, w.span[:2, 0], [want, .3])
    same("the ordinary lesson", lesson([]).span[:3, 1], .335)


def test_answers_widen_the_span():
    """A right answer .8 away from what was taught adds .05 x .8 of what is left; a wrong or guessed one nothing; nor one at no distance."""
    for away, want in ((.8, .328), (0., .3)):                                         # .3 + .04 x .7
        w = fresh()
        w.item_dist[:] = away
        w.delta_item[:] = 0.
        w.last_prac[:, 0] = 0
        y = W.attempt(w, EVERY, 0, np.zeros(N, int), np.full(N, -1), help_ok=False, cued=np.ones(N, bool))
        real = y & ~w.log["guess"][-1]
        assert real.sum() >= 5 and (~y).sum() >= 5, f"too few of one kind to tell: {real.sum()} right, {(~y).sum()} wrong"
        same(f"right, {away} away", w.span[real, 0], want)
        same(f"wrong or guessed, {away} away", w.span[~real, 0], .3)


# ----------------------------------------------------------------------------------------- the memory for one question

def question(rows, today=30, **kw):
    """rows: strength, right or not, chance of being right, day of the last answer. The strengths after today's."""
    w = fresh()
    strength, right, chance, last = (np.array(x) for x in zip(*rows))
    i = np.arange(len(rows))
    w.stab[i, 3], w.r401_grev[i, 3] = strength, last
    W.update_stability(w, i, np.full(len(i), 3), right.astype(bool), chance.astype(float), today, **kw)
    return w.stab[i, 3]                                                               # kept in single precision, hence 1e-6 below


def test_one_question():
    """Right: x 1 + 9 / sqrt(strength) x (exp(.8 x (1 - chance)) - 1), or 1 if new. Wrong: half. Read again: a fifth of the growth."""
    old = -1
    same("right", question([(0., 1, .5, old), (1., 1, .5, old), (4., 1, .5, old), (4., 1, 1., old)]),
         [1, 5.42642227877, 12.8528455575, 4], 1e-6)   # e^.4 - 1 = .491824697641: 1 + 9 x it; 4 x (1 + 4.5 x it); sure: nothing
    wrong = [(0., 0, .5, old), (1., 0, .5, old), (4., 0, .5, old)]
    same("wrong", question(wrong), [0, .5, 2], 1e-6)
    same("wrong, then shown the answer", question(wrong, feedback=True), [1, 1, 2], 1e-6)   # at least 1
    same("read again", question([(0., 0, .5, old), (4., 0, .5, old)], study=True), [.2, 5.77056911151], 1e-6)   # 4 x (1 + .2 x 2.21321113939)


def test_one_question_twice_a_day():
    """A second answer on the same day has a rule of its own (made up: right, x exp(.2) / sqrt(strength) and never less than x 1; wrong and shown
    the answer, x exp(-.8) / sqrt(strength) and never less than half). The next day the ordinary rule holds again."""
    made_up = {"R401_SD": 3, "R401_SDF": 3, "R401_SD_W17": .5, "R401_SD_W18": .4, "R401_SD_W19": .5, "R401_SDF_SMIN": .001}
    before = {k: getattr(W, k) for k in made_up}
    try:
        for k, v in made_up.items():
            setattr(W, k, v)
        same("right", question([(1., 1, .5, 30), (4., 1, .5, 30), (4., 1, .5, 29)]), [1.22140275816, 4, 12.8528455575], 1e-6)
        same("wrong", question([(.25, 0, .5, 30), (4., 0, .5, 30), (4., 0, .5, 29)], feedback=True), [.224664482059, 2, 2], 1e-6)
        same("wrong, not shown", question([(.25, 0, .5, 30), (4., 0, .5, 30)]), [.125, 2], 1e-6)
    finally:
        for k, v in before.items():
            setattr(W, k, v)


def main() -> int:
    bad = 0
    tests = [(n, f) for n, f in globals().items() if n.startswith("test_") and callable(f)]
    for name, test in tests:
        try:
            test()
            print(f"PASS  {name}")
        except AssertionError as e:
            bad += 1
            print(f"FAIL  {name}: {e}")
        except Exception as e:  # noqa: BLE001  (a changed name or shape: say which test, and go on)
            bad += 1
            print(f"FAIL  {name}: stopped with {type(e).__name__}")
    print(f"{len(tests) - bad} of {len(tests)} passed")
    return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main())
