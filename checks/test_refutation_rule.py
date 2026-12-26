"""What changes a misconception, worked by hand: a refutation lesson, a correction after an error, a teacher's weekly reminder.

world.refutation_lesson, world.correct_error (with SPILL) and world.weekly_teaching. Each learner holds two numbers per wording (school,
everyday): the cue of the right idea, and the strength of the wrong one.

THE RULE  a refutation lesson is the plain lesson, and then in both wordings
              cue      -> cue + RF_SC (SC_MAX - cue)      a share of the way to the cap, not a fixed amount
              strength -> strength (1 - RF_PRIM)
          A correction and a weekly reminder also move the cue by a share of its distance to the cap.

HAND      cases worked by hand, the settings written out here so that a new default does not move them. At a cue of 1 and a cap of 1.6 a
          refutation lesson gives 1.18, and at 1.6 it changes nothing. (Adding .3 would give 1.3 and 1.9.)
SHARE     the distance left to the cap is 1 - RF_SC of what it was, and strength is 1 - RF_PRIM of what it was, in both wordings.
RISE      the lesson never lowers a cue, never takes one past SC_MAX and never strengthens the wrong idea. Claimed only for cues at or
          below SC_MAX, which every default start is. ABOVE the cap the rule as written pulls a cue DOWN toward it; whether it should is
          open, and nothing here tests it.
ORDER     of two cues the higher one stays at least as high.
LOCAL     other learners' cues and strengths, and the taught learners' other cues and wrong ideas, keep their bytes.
PLAIN     everything else in the world is what the plain lesson, case_lesson(kind "tell"), leaves, byte for byte.
FAULTS    each planted fault in FAULTS fails at least one of HAND to PLAIN.

Doubles: HAND and SHARE allow 8 units in the last place of 1.6 or of the strength's scale, 1; the rest are exact. Cues are drawn in
[0, SC_MAX], SC_MAX in [.8, 3.2], RF_SC and RF_PRIM in [0, .95], strengths in [0, 1].

    python3 checks/test_refutation_rule.py
"""
import math
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
for p in (MODEL / "lab", MODEL / "emulator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

Q = settings(max_examples=200, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
SETTINGS = dict(SC_MAX=1.6, SC_REF=.04, SC_ERR=.10, RF_SC=.3, RF_PRIM=.4, MIS_CORRECT=.15, MIS_FLOOR=.3, SPILL=.3, REFUTE=.2, REFUTE_TEACH=1.0)
BEFORE = {k: getattr(W, k) for k in SETTINGS}
TOL, N = 8 * math.ulp(1.6), 6
SCHOOL, EVERYDAY = 0, 1

W.N_LEARNERS = N
WORLD = W.build(0)
LIM = WORLD.limit()
K_MIS = int(WORLD.mis_comps[0])
FRAG = int(WORLD.prim_of[K_MIS])
START = dict(vars(WORLD))
KEEP = {k: v.copy() for k, v in START.items() if isinstance(v, np.ndarray)}


def put(**const):
    for k, v in (SETTINGS | const).items():
        setattr(W, k, v)


def reset(cue=None, strength=None, peak=None, share=None):
    """The start world again, with these (school, everyday) values for every learner on the first component that has a wrong idea."""
    for k in set(vars(WORLD)) - set(START):  # the memory rule makes its arrays at the first lesson
        delattr(WORLD, k)
    for k, v in START.items():
        setattr(WORLD, k, KEEP[k].copy() if k in KEEP else v)
    if cue is not None:
        WORLD.sc[:, K_MIS] = cue
    if strength is not None:
        WORLD.prim[:, FRAG] = strength
        WORLD.prim_peak[:, FRAG] = strength if peak is None else peak
    if share is not None:
        WORLD.theta[:, K_MIS] = share * LIM[:, K_MIS]
    return WORLD


def near(got, want):
    return bool(np.all(np.abs(np.asarray(got) - np.asarray(want)) <= TOL))


def same(a, b):
    return a.tobytes() == b.tobytes()


def variant(cue=None, only=None, prim=None, spill=0.0, others=False, plain=True):
    """refutation_lesson with one fault planted."""
    def f(w, idx, k):
        if plain:
            W.case_lesson(w, idx, k, "tell")
        who = np.arange(N) if others else np.asarray(idx)
        c = w.sc[who, k].copy()
        new = c + W.RF_SC * (W.SC_MAX - c) if cue is None else cue(c)
        if only is not None:
            new[:, 1 - only] = c[:, 1 - only]
        w.sc[who, k] = new
        for x in (0, 1):
            W.mis_set(w, idx, k, x, W.mis_get(w, idx, k, x) * (1 - W.RF_PRIM) if prim is None else prim(W.mis_get(w, idx, k, x)), spill=spill)
    return f


FAULTS = {"a fixed amount": variant(cue=lambda c: c + W.RF_SC),
          "a fixed amount, stopped at the cap": variant(cue=lambda c: np.minimum(W.SC_MAX, c + W.RF_SC)),
          "a share of the cue, not of the distance": variant(cue=lambda c: c * (1 + W.RF_SC)),
          "a low cue overtakes a high one": variant(cue=lambda c: np.maximum(c, W.SC_MAX - c / 2)),
          "the cue left alone": variant(cue=lambda c: c),
          "school wording only": variant(only=SCHOOL),
          "the wrong idea left alone": variant(prim=lambda p: p),
          "a fixed amount off the wrong idea": variant(prim=lambda p: np.maximum(0, p - W.RF_PRIM)),
          "each wording's change spills into the other": variant(spill=.3),
          "every learner's cue": variant(others=True),
          "no lesson beside it": variant(plain=False)}


# ------------------------------------------------------------------------------------------------------ worked by hand
def hand(f):
    put()
    who = np.array([0, 2])
    #         cue before    strength      cue after      strength after
    cases = [((1.0, .7), (.5, .8), (1.18, .97), (.30, .48)),    # 1 + .3 x .6 and .7 + .3 x .9;  .5 x .6 and .8 x .6
             ((1.6, 1.6), (1.0, 0.0), (1.6, 1.6), (.60, 0.0)),  # at the cap nothing is left to gain; no wrong idea, none made
             ((1.18, .97), (.30, .48), (1.306, 1.159), (.18, .288))]  # a second lesson: 1.18 + .3 x .42 and .97 + .3 x .63
    for cue, strength, cue2, strength2 in cases:
        w = reset(cue, strength)
        f(w, who, K_MIS)
        assert near(w.sc[who, K_MIS], cue2) and near(w.prim[who, FRAG], strength2)


def test_hand_correction():
    """A learner at half their limit, corrected on a school-worded trap question. h = .5 + confidence."""
    put()
    items = np.flatnonzero(WORLD.item_trap & (np.arange(len(WORLD.item_trap)) // W.ITEMS_PER_COMP == K_MIS))
    item = int(items[0])
    here = int(WORLD.item_ctx[item])
    #  confidence, strength, peak, strength after: here, in the other wording; cue after: here, other
    cases = [(.5, .8, .8, .74, .782, 1.06, 1.018),      # h 1: .8 (1 - .15 x .5) = .74; other .8 - .3 x .06;  1 + .1 x .6; 1 + .3 x .06
             (1.0, .8, .8, .71, .773, 1.09, 1.027),     # h 1.5: .8 (1 - .1125); other .8 - .3 x .09;  1 + .15 x .6; 1 + .3 x .09
             (0.0, .8, .8, .77, .791, 1.03, 1.009),     # h .5
             (.5, .25, .8, .24, .247, 1.06, 1.018)]     # .23125 is under the floor, .3 x .8 = .24; other .25 - .3 x .01
    for conf, s, peak, s_here, s_other, c_here, c_other in cases:
        w = reset(1.0, s, peak, share=.5)
        others = np.delete(w.sc, 1, 0), np.delete(w.prim, 1, 0)
        W.correct_error(w, np.array([1]), np.array([K_MIS]), np.array([item]), np.array([conf]), LIM)
        assert near(w.prim[1, FRAG, [here, 1 - here]], (s_here, s_other)), (conf, w.prim[1, FRAG])
        assert near(w.sc[1, K_MIS, [here, 1 - here]], (c_here, c_other)), (conf, w.sc[1, K_MIS])
        assert same(np.delete(w.sc, 1, 0), others[0]) and same(np.delete(w.prim, 1, 0), others[1]), "another learner moved"


def test_hand_weekly():
    """One week of a teacher who knows the wrong idea: the cue gains .04 of the distance; strength x (1 - .2 x share of limit)."""
    put()
    w = reset((1.0, .7), .8, share=.5)
    w.day = (K_MIS % W.PER_DOMAIN) * W.DAYS_PER_COMP
    w.teacher_knows[:] = False
    try:
        W.weekly_teaching(w, LIM)
        assert near(w.sc[:, K_MIS], (1.0, .7)) and near(w.prim[:, FRAG], .8), "a teacher who does not know it changed something"
        w.teacher_knows[:, K_MIS] = True
        W.weekly_teaching(w, LIM)
        assert near(w.sc[:, K_MIS], (1.024, .736)) and near(w.prim[:, FRAG], .72)  # 1 + .04 x .6; .7 + .04 x .9; .8 x .9
    finally:
        w.day = 0


# --------------------------------------------------------------------------------- properties of the refutation lesson
@st.composite
def cases(draw):
    cap = draw(st.floats(.8, 3.2))
    const = dict(SC_MAX=cap, RF_SC=draw(st.floats(0, .95)), RF_PRIM=draw(st.floats(0, .95)))
    cue = st.one_of(st.floats(0, cap), st.just(cap), st.floats(cap * .97, cap))
    sc = np.array(draw(st.lists(cue, min_size=2 * N, max_size=2 * N))).reshape(N, 2)
    prim = np.array(draw(st.lists(st.floats(0, 1), min_size=2 * N, max_size=2 * N))).reshape(N, 2)
    who = np.array(sorted(draw(st.lists(st.integers(0, N - 1), min_size=1, max_size=N - 1, unique=True))))
    return const, sc, prim, who


def prop(check):
    def p(f):
        @Q
        @given(cases())
        def t(case):
            const, sc, prim, who = case
            put(**const)
            w = reset(sc, prim)
            before = dict(sc=w.sc.copy(), prim=w.prim.copy())
            f(w, who, K_MIS)
            check(w, before, who)
        t()
    p.__name__ = check.__name__
    return p


@prop
def share(w, b, who):
    left, left2 = W.SC_MAX - b["sc"][who, K_MIS], W.SC_MAX - w.sc[who, K_MIS]
    tol = 8 * math.ulp(W.SC_MAX)
    assert (np.abs(left2 - (1 - W.RF_SC) * left) <= tol).all()
    assert (np.abs(w.prim[who, FRAG] - (1 - W.RF_PRIM) * b["prim"][who, FRAG]) <= tol).all()


@prop
def rise(w, b, who):
    old, new = b["sc"][who, K_MIS], w.sc[who, K_MIS]
    assert (new >= old).all() and (new <= W.SC_MAX).all() and (w.prim[who, FRAG] <= b["prim"][who, FRAG]).all()


@prop
def order(w, b, who):
    for x in (SCHOOL, EVERYDAY):
        at = np.argsort(b["sc"][who, K_MIS, x], kind="stable")
        assert (np.diff(w.sc[who, K_MIS, x][at]) >= 0).all()


@prop
def local(w, b, who):
    for a, j in (("sc", K_MIS), ("prim", FRAG)):
        got = getattr(w, a).copy()
        got[who, j] = b[a][who, j]
        assert same(got, b[a]), a


def plain(f):
    put()
    who = np.array([0, 3, 4])
    w = reset((1.0, .7), (.5, .8))
    W.case_lesson(w, who, K_MIS, "tell")
    lesson = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray) and k not in ("sc", "prim")}
    w = reset((1.0, .7), (.5, .8))
    theta = w.theta.copy()
    f(w, who, K_MIS)
    assert {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray) and k not in ("sc", "prim")} == lesson
    assert (w.theta[who, K_MIS] > theta[who, K_MIS]).any(), "the plain lesson taught nothing: the comparison is empty"


PROPERTIES = (hand, share, rise, order, local, plain)


def holds(p, f):
    try:
        p(f)
    except AssertionError:
        return False
    finally:
        for k, v in BEFORE.items():
            setattr(W, k, v)
        reset()
    return True


def test_properties():
    for p in PROPERTIES:
        assert holds(p, W.refutation_lesson), f"{p.__name__.upper()} fails"
    assert BEFORE["SC_MAX"] >= KEEP["sc"].max(), "a default cue starts above the cap, where RISE is not claimed"


def test_faults():
    for name, f in FAULTS.items():
        by = [p.__name__.upper() for p in PROPERTIES if not holds(p, f)]
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")
    assert all(holds(p, variant()) for p in PROPERTIES), "the faults' template fails with no fault planted"


if __name__ == "__main__":
    test_properties()
    test_faults()
    test_hand_correction()
    test_hand_weekly()
    print("REFUTATION RULE: PASS (hand-worked lesson, correction and weekly reminder; SHARE, RISE, ORDER, LOCAL, PLAIN; every fault caught)")
