"""What a lesson does, worked by hand: its gain, the chance that it is encoded, the half-life it sets, and the strength of its anchors.

world.lessons (the scheduled lesson, the targeted lesson and the lesson for those present) and world.anchor_strength.

THE RULE  A     = sum_j M_kj theta_j e^(-days since j was used / ACT_DAYS) / sum_j M_kj L_j; an anchor never used counts 0, and with an
                  organiser every anchor counts in full
          gain  = G_LESSON rate (L_k / mean L_k) max(0, 1 - theta / L_k), the mean over the cohort
          chance encoded = ENC_FLOOR + (1 - ENC_FLOOR) / (1 + e^(-ENC_K (A - ENC_MID))); not encoded, the gain is G_UNANCHORED of it
          half-life = KC_HALF e^(BETA_LAMBDA (A - ENC_MID)), encoded or not

ANCHOR    A at four histories of two anchors, with and without the organiser.
GAIN      four learners by four components, encoded and not; at the limit and above it the gain is 0.
GATE      the chance itself: the lesson is given a uniform draw 1e-9 below the hand-worked chance, and one 1e-9 above it.
HALF      the half-life at each A, at two values of BETA_LAMBDA, the same whether or not the lesson was encoded.
HYBRID    a wrong idea stronger than A halves the gain, with its own hand-worked chance, and grows by MIS_GROW of the way to 1.
WHO       the targeted lesson and the lesson for those present give the same numbers and leave the other learners alone.
WRAPPED   what the shipped wrappers add: a failed try the same day adds R56_POT of the gain; under G9 the whole gain is also booked as
          the part that fades with the trace.
FADING    where the half-life acts. With G9 off, half of the gain above the floor is left after one half-life. With the shipped G9 5
          the trace fades as well: e^(-days / S) times the half-life's own factor.
OFF       the switch no_lesson_attachment (clean_switches.py) encodes every lesson and sets every half-life to KC_HALF. It leaves the
          factor L / mean L in the gain; LESSON_PREP 0 removes that.
FAULTS    each planted fault fails at least one of ANCHOR to WHO; the functions put back unchanged pass them all.

The wanted numbers were worked outside the code and are written as literals. Not covered: the options that are off by default
(PREREQ_GATE, MNEMONIC, CURRIC_LESSON, XFER, MEM_SAV, MEM_INTF; SETTINGS holds them off), what a second lesson restores under G9, the
familiarity and span a lesson adds, and whether the rule is true of learners.

    python3 checks/test_lesson_rule.py
"""
import copy
import inspect
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = ""
for p in (MODEL / "lab", MODEL / "emulator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import clean_switches  # noqa: E402
import numpy as np  # noqa: E402
import world as W  # noqa: E402

OPTIONS = dict(CURRIC_LESSON=0, PREREQ_GATE=0, MNEMONIC=0, XFER=0, MEM_SAV=0, MEM_INTF=0, ABL_ANCHOR=0, ABL_GROWTH_COUP=0, ABL_MIS=0,
               LESSON_PREP=1.0, G9=5, V8E2=1, COND_LEVEL=0.0, CARRY_KAPPA=0.0, ATL_GROWTH=0, RATE_COMMON=0, ABSENT_DAYS=0)
SHIPPED = {k: getattr(W, k) for k in OPTIONS}
SETTINGS = OPTIONS | dict(G_LESSON=.12, RATE_B=.5, ENC_FLOOR=.3, ENC_K=8.0, ENC_MID=.3, G_UNANCHORED=.125, ACT_DAYS=10.0, BETA_LAMBDA=1.0,
                          KC_HALF=200.0, MIS_GROW=.15, SPILL=.3, R56_POT=.5)
N, TOL, EPS = 4, 1e-12, 1e-9
W.N_LEARNERS = N
BASE = W.build(0)
BEFORE = {k: getattr(W, k) for k in (*SETTINGS, "G9_T1", "G9_R102_AS", "_lessons_direct", "_lesson_targeted", "_lesson_present",
                                     "anchor_strength")}
ALL = np.arange(N)
A1, A2 = W.comp(0, 4), W.comp(0, 6)  # the two anchors
DAY, CAL = 90, 126                   # the third lesson of the year: 90 school days are 18 weeks, 126 calendar days
KS = [W.comp(d, 2) for d in W.TAUGHT]

# four learners (rows). The anchors hold .5 and .2 of limits 1.5 and 1; they weigh .2 and .1. The bottom of A is .2 x 1.5 + .1 x 1 = .4
#          first anchor used   second used
HISTORY = ((CAL, -1),          # A = .2 x .5 / .4 = .25
           (CAL - 10, CAL),    # A = (.1 e^-1 + .02) / .4 = .14196986029285
           (-1, -1),           # A = 0
           (CAL, CAL))         # A = (.1 + .02) / .4 = .3
STRENGTH = (.25, .14196986029285, 0.0, .3)
CHANCE = (.58091863792128, .45417127003158, .35822088754574, .65)  # .3 + .7 / (1 + e^.4), / (1 + e^1.26424111765720), / (1 + e^2.4), / 2
HALF_LIFE = (190.245884900142, 170.764809514782, 148.163644136342, 200.0)  # 200 e^-.05, 200 e^-.15803013970715, 200 e^-.3, 200
RATE = (1.0, 2.0, 1.0, .5)
# four components (columns). In the first and third the limits are 1, 2, 1.5, 1.5, mean 1.5; in the others all are 1
LIMIT = np.array([[1, 1, 1, 1], [2, 1, 2, 1], [1.5, 1, 1.5, 1], [1.5, 1, 1.5, 1]])
THETA = np.array([[.25, .5, 0, .25], [.5, .5, 0, .25], [1.5, .5, 0, .25], [.75, 1.2, 0, .25]])
GAIN = np.array([[.06, .06, .08, .09],    # .12 x 1 x 2/3 x 3/4;  .12 x 1/2;      .12 x 2/3;      .12 x 3/4
                 [.24, .12, .32, .18],    # .12 x 2 x 4/3 x 3/4;  .12 x 2 x 1/2;  .12 x 2 x 4/3;  .12 x 2 x 3/4
                 [0.0, .06, .12, .09],    # at the limit
                 [.03, 0.0, .06, .045]])  # .12 x 1/2 x 1/2; above the limit; .12 x 1/2; .12 x 1/2 x 3/4


class Draws:
    """The world's random stream, replaced: random(shape) gives the planted arrays in turn."""
    def __init__(self, *planted):
        self.planted = [np.asarray(u, float) for u in planted]

    def random(self, shape):
        return np.broadcast_to(self.planted.pop(0), shape)


def put(**const):
    for k, v in (SETTINGS | const).items():
        setattr(W, k, v)


def planted(ks=KS, day=DAY, cal=CAL, encode=0.0, hybrid=.999):
    w = copy.deepcopy(BASE)
    w.day = day
    w.b = np.log(np.array(RATE)) / .5  # rate = e^(RATE_B b), RATE_B .5
    w.engage, w.drift = np.zeros(N), np.zeros(N)
    w.M = np.zeros_like(w.M)
    w.M[ks, A1], w.M[ks, A2] = .2, .1
    w.theta[:, A1], w.theta[:, A2] = .5, .2
    w.k_tilde[:, A1], w.k_tilde[:, A2] = 1.5, 1.0
    w.k_tilde[:, ks] = LIMIT - .12  # the limit is k_tilde + .2 x .5 + .1 x .2
    w.theta[:, ks] = THETA
    w.theta0, w.peak = w.theta.copy(), w.theta.copy()
    w.last_prac[:] = -1
    w.last_prac[:, [A1, A2]] = np.array(HISTORY) + (cal - CAL) * (np.array(HISTORY) >= 0)
    w.rng = Draws(encode, hybrid)
    return w


def near(got, want, tol=TOL):
    got, want = np.asarray(got, float), np.asarray(want, float)
    assert got.shape == want.shape or want.ndim == 0, (got.shape, want.shape)
    assert np.all(np.abs(got - want) <= tol), f"got {got}, want {want}"


def column(x):
    return np.asarray(x, float)[:, None]


# ------------------------------------------------------------------------------------------------------ worked by hand
def anchor():
    put()
    w = planted()
    near(W.anchor_strength(w, KS, w.limit()), np.tile(column(STRENGTH), 4))
    near(W.anchor_strength(w, KS, w.limit(), organiser=True), np.full((N, 4), .3))  # (.1 + .02) / .4 for everyone
    put(ACT_DAYS=5.0)
    near(W.anchor_strength(w, [KS[0]], w.limit())[1], [(.1 * .1353352832366127 + .02) / .4])  # e^-2


def gain():
    put()
    for encode, share in ((0.0, 1.0), (.999, .125)):
        for args in ((), (None, KS)):
            w = planted(encode=encode)
            before = w.theta.copy()
            W.lessons(w, *args)
            near(w.theta[:, KS], THETA + share * GAIN)
            near(w.last_prac[:, KS], CAL)
            rest = np.setdiff1d(np.arange(W.K), KS)
            assert np.array_equal(w.theta[:, rest], before[:, rest]), "another component moved"
    put(G_UNANCHORED=.5)
    w = planted(encode=.999)
    W.lessons(w)
    near(w.theta[:, KS], THETA + .5 * GAIN)


def gate():
    put()
    for args in ((), (None, KS)):
        for shift, share in ((-EPS, 1.0), (EPS, .125)):
            w = planted(encode=column(CHANCE) + shift)
            W.lessons(w, *args)
            near(w.theta[:, KS], THETA + share * GAIN)
    put(ENC_FLOOR=.1, ENC_K=6.0, ENC_MID=.05)  # A .3 is .25 above the middle: .1 + .9 / (1 + e^-1.5) = .83581702857429
    for shift, share in ((-EPS, 1.0), (EPS, .125)):
        w = planted(encode=.83581702857429 + shift)
        W.lessons(w)
        near(w.theta[3, KS], THETA[3] + share * GAIN[3])


def half():
    for encode in (0.0, .999):
        for args in ((), (None, KS)):
            put()
            w = planted(encode=encode)
            W.lessons(w, *args)
            near(w.half[:, KS], np.tile(column(HALF_LIFE), 4), 1e-10)
    put(BETA_LAMBDA=2.0)
    for args in ((), (None, KS)):
        w = planted()
        W.lessons(w, *args)
        near(w.half[0, KS], 180.96748360719192, 1e-10)  # 200 e^-.1


def hybrid():
    """The fourth learner (A .3) on components with a wrong idea of strength .8: chance 1 / (1 + e^(-6 x .5)) = .95257412682243."""
    put()
    day, cal = 45, 63
    ks = [W.comp(d, 1) for d in W.TAUGHT]
    for args in ((), (None, ks)):
        for strength, u, share, after in ((.8, .95257412682243 - EPS, .5, .83), (.8, .95257412682243 + EPS, 1.0, .8),
                                          (.2, 0.0, 1.0, .2)):
            w = planted(ks, day, cal, hybrid=u)
            w.prim[:] = strength
            w.prim_peak[:] = strength
            W.lessons(w, *args)
            near(w.theta[3, ks], THETA[3] + share * GAIN[3])
            near(w.prim[3, w.prim_of[ks], 0], after)  # .8 + .15 x .2


def who():
    """Two of the four learners: the numbers are those of the whole cohort's lesson (the mean limit is still everyone's)."""
    put()
    taught, others = [1, 3], [0, 2]
    for present in (False, True):
        w = planted()
        start = w.half.copy(), w.last_prac.copy()
        if present:  # the scheduled lesson with the first and third learners absent; their lesson is kept for later
            W.ABSENT_DAYS = 1
            w.absent = np.zeros((N, DAY + 1), bool)
            w.absent[others, DAY] = True
            w.makeup = [[] for _ in ALL]
            W.lessons(w)
            assert w.makeup == [[tuple(KS)], [], [tuple(KS)], []]
        else:
            W.lessons(w, taught, KS)
        near(w.theta[np.ix_(taught, KS)], (THETA + GAIN)[taught])
        near(w.half[np.ix_(taught, KS)], np.tile(column(HALF_LIFE)[taught], 4), 1e-10)
        near(w.last_prac[np.ix_(taught, KS)], CAL)
        near(w.theta[np.ix_(others, KS)], THETA[others])
        assert np.array_equal(w.half[others], start[0][others]) and np.array_equal(w.last_prac[others], start[1][others])


HAND = (anchor, gain, gate, half, hybrid, who)


def holds(check):
    try:
        check()
    except AssertionError:
        return False
    finally:
        for k, v in BEFORE.items():
            setattr(W, k, v)
    return True


def test_hand():
    for check in HAND:
        try:
            check()
        finally:
            for k, v in BEFORE.items():
                setattr(W, k, v)


def test_shipped_form():
    """The options this file holds fixed are the shipped ones, so what is checked is the rule the model runs."""
    assert SHIPPED == OPTIONS, {k: (SHIPPED[k], v) for k, v in OPTIONS.items() if SHIPPED[k] != v}


def test_schedule():
    """No lesson on a day that does not start a component, and none after the eighth."""
    put()
    for day in (89, 91, 45 * 8):
        w = planted(day=day)
        W.lessons(w)
        near(w.theta[:, KS], THETA)
        near(w.half[:, KS], BASE.half[:, KS])


def test_wrapped():
    put()
    w = planted()
    W._r56_mark(w, np.array([0]), np.array([KS[0]]), CAL)      # a failed try today
    W._r56_mark(w, np.array([1]), np.array([KS[0]]), CAL - 1)  # yesterday's does not count
    W.lessons(w)
    near(w.theta[[0, 1], KS[0]], [.34, .74])  # .25 + .06 x 1.5; .5 + .24
    near(w.g9_G[:, KS[1:]], GAIN[:, 1:])
    near(w.g9_G[0, KS[0]], .09)
    near(w.g9_ret[:, KS], 1.0)


def test_fading():
    """The fourth learner's first component: from .75 up .03 (the floor is .75, where it started), then left alone."""
    for g9, days, left in ((0, 6, .5), (0, 3, 2 / 3), (5, 3, .36787944117144 * 2 / 3)):
        put(G9=g9, KC_HALF=6.0)  # A .3 is ENC_MID, so the half-life is 6 days: 1 / (1 + 3/6) = 2/3
        W.G9_T1, W.G9_R102_AS = 2.0, .5  # a first lesson sets the trace's S to 2 (1 + .5) = 3 days
        w = planted()
        w.decay_cal = CAL
        W.lessons(w)
        W.decay_to(w, CAL + days)
        near(w.theta[3, KS[0]], .75 + .03 * left)


def test_switched_off():
    put()
    try:
        clean_switches.install("no_lesson_attachment", W)
        w = planted(encode=.999999999)
        W.lessons(w)
        near(w.theta[:, KS], THETA + GAIN)
        near(w.half[:, KS], 200.0)
        W.LESSON_PREP = 0  # the registry's null: L / mean L is 1 as well
        w = planted(encode=.999999999)
        W.lessons(w)
        near(w.theta[:, KS[0]], [.34, .68, 1.5, .78])  # .12 x 3/4; .12 x 2 x 3/4; 0; .12 x 1/2 x 1/2
    finally:
        W.LESSON_PREP = 1.0


# ------------------------------------------------------------------------------------------------------ planted faults
BOTH = ("_lessons_direct", "_lesson_targeted")
ALL_THREE = (*BOTH, "_lesson_present")
GATE = "ENC_FLOOR + (1 - ENC_FLOOR) / (1 + np.exp(-ENC_K * (A - ENC_MID)))"
FAULTS = {  # name: (functions, text, replacement); the text must be found once in each function
    "gain without L / mean L": (BOTH, " * prep * np.maximum", " * np.maximum"),
    "gain read against the mean rate": (BOTH, "* prep * np.maximum(0, 1", "* prep / rate(w).mean() * np.maximum(0, 1"),
    "gain grows with theta": (BOTH, "prep * np.maximum(0, 1 - ", "prep * np.maximum(0, 1 + "),
    "a loss above the limit": (BOTH, "prep * np.maximum(0, 1 - ", "prep * np.add(0, 1 - "),
    "gate swapped": (BOTH, "np.where(encoded, gain, G_UNANCHORED * gain)", "np.where(encoded, G_UNANCHORED * gain, gain)"),
    "gate dropped": (BOTH, "np.where(encoded, gain, G_UNANCHORED * gain)", "gain"),
    "gate falls with A": (BOTH, "-ENC_K * (A - ENC_MID)", "ENC_K * (A - ENC_MID)"),
    "floor added on top": (BOTH, GATE, GATE.replace("(1 - ENC_FLOOR)", "1")),
    "no floor": (BOTH, GATE, GATE.replace("ENC_FLOOR + (1 - ENC_FLOOR)", "1")),
    "half-life falls with A": (ALL_THREE, "np.exp(BETA_LAMBDA * (A", "np.exp(-BETA_LAMBDA * (A"),
    "half-life without BETA_LAMBDA": (BOTH, "np.exp(BETA_LAMBDA * (A", "np.exp((A"),
    "half-life flat": (ALL_THREE, "KC_HALF * np.exp(BETA_LAMBDA * (A - ENC_MID))", "KC_HALF"),
    "mean limit of those taught only": (("_lesson_targeted",), "/ L[:, ks].mean(0))[idx]", "/ L[np.ix_(idx, ks)].mean(0))[idx]"),
    "a wrong idea costs nothing": (BOTH, "np.where(hybrid, 0.5 * gain, gain)", "gain"),
    "a wrong idea at any strength": (BOTH, "(mu > A) & ", "(mu > 0) & "),
    "recency ignored": (("anchor_strength",), "if organiser:", "if True:"),
    "organiser ignored": (("anchor_strength",), "if organiser:", "if False:"),
    "older anchors count more": (("anchor_strength",), "np.exp(-(cal", "np.exp((cal"),
    "an unused anchor counts": (("anchor_strength",), "/ ACT_DAYS), 0.0)", "/ ACT_DAYS), 1.0)"),
    "share of the anchors in use only": (("anchor_strength",), "np.maximum(L @", "np.maximum((L * act) @"),
    "knowledge not weighed by M": (("anchor_strength",), "@ Mk.T / ", "@ (Mk.T > 0) / "),
}


def plant(name, old="", new=""):
    """world's function `name` with old replaced by new, run in world's own namespace."""
    src = inspect.getsource(BEFORE[name])
    if old and src.count(old) != 1:  # not an AssertionError: a stale fault must not pass as a caught one
        raise ValueError(f"{name}: {src.count(old)} times: {old!r}")
    made = {}
    exec(compile(src.replace(old, new) if old else src, f"<{name}>", "exec"), W.__dict__, made)
    setattr(W, name, *made.values())


def test_faults():
    for name, (where, old, new) in FAULTS.items():
        for function in where:  # one copy of the rule at a time
            by = []
            for check in HAND:
                plant(function, old, new)
                if not holds(check):
                    by.append(check.__name__.upper())
            assert by, f"nothing catches: {name} in {function}"
            print(f"  {name} ({function}): {', '.join(by)}")
    for check in HAND:
        for function in (*ALL_THREE, "anchor_strength"):
            plant(function)
        assert holds(check), f"{check.__name__} fails with no fault planted"


if __name__ == "__main__":
    test_shipped_form()
    test_hand()
    for test in (test_schedule, test_wrapped, test_fading, test_switched_off):
        try:
            test()
        finally:
            for k_, v_ in BEFORE.items():
                setattr(W, k_, v_)
    test_faults()
    print("LESSON RULE: PASS (hand-worked anchors, gain, gate, half-life, wrong idea, who; wrappers, fading, switch off; faults caught)")
