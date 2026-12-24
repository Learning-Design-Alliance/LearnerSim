"""What a lesson does, worked by hand: its gain, the chance that it is encoded, the half-life it sets, and the strength of its anchors.

world.lessons (the scheduled lesson, the targeted lesson and the lesson for those present) and world.anchor_strength.

THE RULE  A     = sum_j M_kj theta_j e^(-days since j was used / ACT_DAYS) / sum_j M_kj L_j; an anchor never used counts 0, and with an
                  organiser every anchor counts in full
          gain  = G_LESSON rate (L_k / mean L_k) max(0, 1 - theta / L_k), the mean over the cohort
          chance encoded = ENC_FLOOR + (1 - ENC_FLOOR) / (1 + e^(-ENC_K (A - ENC_MID))); not encoded, the gain is G_UNANCHORED of it
          half-life = KC_HALF e^(BETA_LAMBDA (A - ENC_MID)), encoded or not

ANCHOR    A at four histories of two anchors, with and without the organiser.
GAIN      four learners by four subjects, encoded and not; at the limit and above it the gain is 0. Every learner and subject has its
          own numbers.
GATE      the chance itself: the lesson is given a uniform draw 1e-9 below the hand-worked chance, and one 1e-9 above it.
HALF      the half-life at each A, at two values of BETA_LAMBDA, the same whether or not the lesson was encoded.
HYBRID    a wrong idea stronger than A halves the gain, encoded or not, with its own hand-worked chance, and grows by MIS_GROW of the
          way to 1; for everyone, for the targeted and for those present.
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
import functools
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
                          KC_HALF=200.0, MIS_GROW=.4, SPILL=.3, R56_POT=.5)
N, TOL, EPS = 4, 1e-12, 1e-9
SETTINGS["N_LEARNERS"] = N
BEFORE = {k: getattr(W, k) for k in (*SETTINGS, "G9_T1", "G9_R102_AS", "_lessons_direct", "_lesson_targeted", "_lesson_present",
                                     "anchor_strength")}
W.N_LEARNERS = N
BASE = W.build(0)
W.N_LEARNERS = BEFORE["N_LEARNERS"]
ALL = np.arange(N)
A1, A2 = W.comp(0, 4), W.comp(0, 6)  # the two anchors
DAY, CAL = 90, 126                   # the third lesson of the year: 90 school days are 18 weeks, 126 calendar days
KS = [W.comp(d, 2) for d in W.TAUGHT]

# Four learners (rows) by four components, one in each subject (columns). Every row and every column has its own numbers, so that a read
# of the wrong learner or the wrong subject shows.
# The two anchors: what each learner knows of them (their limits are 1.5 and 1), what they weigh for each component, when each was used.
KNOWN = np.array([[.5, .2], [.6, .3], [.4, .1], [.45, .3]])
WEIGHT = np.array([[.2, .1], [.1, .2], [.2, .2], [.1, 0]])  # the bottom of A: .2 x 1.5 + .1 = .4;  .35;  .5;  .15
HISTORY = np.array([[CAL, -1], [CAL - 10, CAL], [-1, -1], [CAL, CAL]])
STRENGTH = np.array([
    [.25, .14285714285714, .2, .33333333333333],                      # .1 / .4;  .05 / .35;  .1 / .5;  .05 / .15
    [.18536383235143, .23449361848653, .20829106588114, .14715177646857],  # (.12 e^-1 + .03) / .4;  (.06 e^-1 + .06) / .35; ...
    [0, 0, 0, 0],                                                     # neither anchor was ever used
    [.3, .3, .3, .3]])                                                # (.09 + .03) / .4;  (.045 + .06) / .35;  .15 / .5;  .045 / .15
CHANCE = np.array([                                                   # .3 + .7 / (1 + e^(-8 (A - .3)))
    [.58091863792128, .45502628787398, .51701786321067, .69639207593681],
    [.49988593248159, .56033381582608, .52707269592146, .45921260263003],
    [.35822088754575, .35822088754575, .35822088754575, .35822088754575],
    [.65, .65, .65, .65]])
HALF_LIFE = np.array([                                                # 200 e^(A - .3)
    [190.24588490014, 170.91639339178, 180.96748360719, 206.77902270271],
    [178.33810215019, 187.31861397185, 182.47413417487, 171.65199511893],
    [148.16364413634, 148.16364413634, 148.16364413634, 148.16364413634],
    [200, 200, 200, 200]])
HALF_LIFE_2 = np.array([180.96748360719, 146.06206765027, 163.74615061560, 213.78782114945])  # the first learner's, 200 e^(2 (A - .3))
RATE = (1.0, 2.0, 3.0, .5)
LIMIT = np.array([[1, 1, 1, 1], [2, 1, 2, 1], [1.5, 1, 2, 1], [1.5, 1, 3, 1]])  # means 1.5, 1, 2, 1
THETA = np.array([[.25, .5, 0, .25], [.5, .25, 1, .5], [1.5, .75, .5, .6], [.75, 1.2, .6, .1]])
GAIN = np.array([[.06, .06, .06, .09],     # .12 x 1 x 2/3 x 3/4;  .12 x 1/2;      .12 x 1/2;              .12 x 3/4
                 [.24, .18, .12, .12],     # .12 x 2 x 4/3 x 3/4;  .12 x 2 x 3/4;  .12 x 2 x 1/2;          .12 x 2 x 1/2
                 [0.0, .09, .27, .144],    # at the limit;         .12 x 3 x 1/4;  .12 x 3 x 3/4;          .12 x 3 x .4
                 [.03, 0.0, .072, .054]])  # .12 x 1/2 x 1/2;      above it;       .12 x 1/2 x 3/2 x .8;   .12 x 1/2 x .9


class Draws:
    """The world's random stream, replaced: random(shape) gives the planted arrays in turn, the rows of the learners who draw."""
    def __init__(self, *planted):
        self.planted = [np.broadcast_to(np.asarray(u, float), (N, 4)) for u in planted]
        self.rows = ALL

    def random(self, shape):
        u = self.planted.pop(0)[self.rows]
        assert u.shape == tuple(shape), "a draw this file did not plan"
        return u


def put(**const):
    for k, v in (SETTINGS | const).items():
        setattr(W, k, v)


def restoring(test):
    """Whatever the test does to world's globals is undone when it ends."""
    @functools.wraps(test)
    def run():
        try:
            test()
        finally:
            for k, v in BEFORE.items():
                setattr(W, k, v)
    return run


def planted(ks=KS, day=DAY, cal=CAL, encode=0.0, hybrid=.999):
    w = copy.deepcopy(BASE)
    w.day = day
    w.b = np.log(np.array(RATE)) / .5  # rate = e^(RATE_B b), RATE_B .5
    w.engage, w.drift = np.zeros(N), np.zeros(N)
    w.M = np.zeros_like(w.M)
    w.M[np.ix_(ks, [A1, A2])] = WEIGHT
    w.theta[:, [A1, A2]] = KNOWN
    w.k_tilde[:, A1], w.k_tilde[:, A2] = 1.5, 1.0
    w.k_tilde[:, ks] = LIMIT - KNOWN @ WEIGHT.T  # the limit is k_tilde and what the anchors add
    w.theta[:, ks] = THETA
    w.theta0, w.peak = w.theta.copy(), w.theta.copy()
    w.last_prac[:] = -1
    w.last_prac[:, [A1, A2]] = HISTORY + (cal - CAL) * (HISTORY >= 0)
    w.rng = Draws(encode, hybrid)
    return w


def give(w, how, who=ALL, ks=KS):
    """The lesson: "scheduled" for everyone; "targeted" at the learners who; or "present", scheduled with everyone else away."""
    if how == "targeted":
        w.rng.rows = np.asarray(who)
        W.lessons(w, who, ks)
    elif how == "scheduled":
        W.lessons(w)
    else:
        W.ABSENT_DAYS = 1
        away = np.setdiff1d(ALL, who)
        w.absent = np.zeros((N, w.day + 1), bool)
        w.absent[away, w.day] = True
        w.makeup = [[] for _ in ALL]
        W.lessons(w)
        W.ABSENT_DAYS = 0
        assert w.makeup == [[tuple(ks)] if i in away else [] for i in ALL]  # kept for the day they are back


def near(got, want, tol=TOL):
    got, want = np.asarray(got, float), np.asarray(want, float)
    assert got.shape == want.shape or want.ndim == 0, (got.shape, want.shape)
    assert np.all(np.abs(got - want) <= tol), f"got {got}, want {want}"


# ------------------------------------------------------------------------------------------------------ worked by hand
@restoring
def anchor():
    put()
    w = planted()
    near(w.limit()[:, KS], LIMIT)
    near(W.anchor_strength(w, KS, w.limit()), STRENGTH)
    #  with an organiser: (.1 + .02) / .4, (.05 + .04) / .35, (.1 + .04) / .5, .05 / .15, and so on
    near(W.anchor_strength(w, KS, w.limit(), organiser=True),
         [[.3, 9 / 35, .28, 1 / 3], [.375, 12 / 35, .36, .4], [.225, 6 / 35, .2, 4 / 15], [.3, .3, .3, .3]])
    put(ACT_DAYS=5.0)
    near(W.anchor_strength(w, [KS[0]], w.limit())[1], .11560058497098)  # (.12 e^-2 + .03) / .4
    put()
    w.day, w.last_prac[0, A1] = 0, 0  # used on the first day of the year, read that day
    near(W.anchor_strength(w, KS, w.limit())[0], STRENGTH[0])


@restoring
def gain():
    for encode, share in ((0.0, 1.0), (.999, .125)):
        for how in ("scheduled", "targeted"):
            put()
            w = planted(encode=encode)
            before = w.theta.copy()
            give(w, how)
            near(w.theta[:, KS], THETA + share * GAIN)
            near(w.last_prac[:, KS], np.full((N, 4), CAL))
            rest = np.setdiff1d(np.arange(W.K), KS)
            assert np.array_equal(w.theta[:, rest], before[:, rest]), "another component moved"
    put(G_UNANCHORED=.5)
    w = planted(encode=.999)
    W.lessons(w)
    near(w.theta[:, KS], THETA + .5 * GAIN)


@restoring
def gate():
    for how in ("scheduled", "targeted"):
        for shift, share in ((-EPS, 1.0), (EPS, .125)):
            put()
            w = planted(encode=CHANCE + shift)
            give(w, how)
            near(w.theta[:, KS], THETA + share * GAIN)
            put(ENC_FLOOR=.1, ENC_K=6.0, ENC_MID=.05)  # A .3 is .25 above the middle: .1 + .9 / (1 + e^-1.5) = .83581702857429
            w = planted(encode=.83581702857429 + shift)
            give(w, how)
            near(w.theta[3, KS], THETA[3] + share * GAIN[3])


@restoring
def half():
    for how in ("scheduled", "targeted"):
        for encode in (0.0, .999):
            put()
            w = planted(encode=encode)
            give(w, how)
            near(w.half[:, KS], HALF_LIFE, 1e-10)
        put(BETA_LAMBDA=2.0)
        w = planted()
        give(w, how)
        near(w.half[0, KS], HALF_LIFE_2, 1e-10)


#  how strong each learner's wrong idea is on each component, and the chance that it bends the lesson, 1 / (1 + e^(-6 (strength - A)))
WRONG = np.array([[.5, 0, 0, .1], [0, 0, 0, 0], [.05, 0, 0, .4], [.8, .7, .2, .9]])
BENDS = np.array([[.81757447619364, 0, 0, 0],                  # e^-1.5; the last one is weaker than its A, a third
                  [0, 0, 0, 0],
                  [.57444251681166, 0, 0, .91682730350608],    # e^-.3, e^-2.4; strength 0 against an A of 0 is not stronger
                  [.95257412682243, .91682730350608, 0, .97340300642313]])  # e^-3, e^-2.4; .2 is weaker than .3; e^-3.6
AFTER = np.array([[.7, 0, 0, .1], [0, 0, 0, 0], [.43, 0, 0, .64], [.88, .82, .2, .94]])  # .5 + .4 x .5; .05 + .4 x .95; ...


@restoring
def hybrid():
    day, cal = 45, 63
    ks = [W.comp(d, 1) for d in W.TAUGHT]
    for how, taught in (("scheduled", ALL), ("targeted", ALL), ("targeted", [0, 3]), ("present", [0, 3]), ("present", [2, 3])):
        for encode, share in ((0.0, 1.0), (.999, .125)):
            for shift in (-EPS, EPS):
                put()
                w = planted(ks, day, cal, encode, np.maximum(0, BENDS + shift))
                w.prim[:] = 0
                w.prim[:, w.prim_of[ks]] = WRONG[:, :, None]
                w.prim_peak = w.prim.copy()
                bent = (BENDS > 0) & (shift < 0)
                give(w, how, taught, ks)
                theta, wrong = THETA.copy(), WRONG.copy()
                theta[taught] += (share * np.where(bent, .5, 1) * GAIN)[taught]
                wrong[taught] = np.where(bent, AFTER, WRONG)[taught]
                near(w.theta[:, ks], theta)
                near(w.prim[:, w.prim_of[ks], 0], wrong)


@restoring
def who():
    """Two of the four learners: the numbers are those of the whole cohort's lesson (the mean limit is still everyone's)."""
    for how in ("targeted", "present"):
        for taught in ([1, 3], [0, 2], [2]):
            put()
            w = planted()
            others = np.setdiff1d(ALL, taught)
            start = w.half.copy(), w.last_prac.copy()
            give(w, how, taught)
            near(w.theta[np.ix_(taught, KS)], (THETA + GAIN)[taught])
            near(w.half[np.ix_(taught, KS)], HALF_LIFE[taught], 1e-10)
            near(w.last_prac[np.ix_(taught, KS)], np.full((len(taught), 4), CAL))
            near(w.theta[np.ix_(others, KS)], THETA[others])
            assert np.array_equal(w.half[others], start[0][others]) and np.array_equal(w.last_prac[others], start[1][others])


HAND = (anchor, gain, gate, half, hybrid, who)


def holds(check):
    try:
        check()
    except AssertionError:
        return False
    return True


def test_hand():
    for check in HAND:
        check()


def test_shipped_form():
    """The options this file holds fixed are the shipped ones, so what is checked is the rule the model runs."""
    assert SHIPPED == OPTIONS, {k: (SHIPPED[k], v) for k, v in OPTIONS.items() if SHIPPED[k] != v}


@restoring
def test_schedule():
    """No lesson on a day that does not start a component, and none after the eighth: nothing in the world changes."""
    put()
    arrays = lambda w: {k: v.copy() for k, v in vars(w).items() if isinstance(v, np.ndarray)}  # noqa: E731
    for day, teaches in ((89, False), (91, False), (45 * 7, True), (45 * 8, False), (45 * 9, False)):
        w = planted(day=day)
        before = arrays(w)
        W.lessons(w)
        after = arrays(w)
        moved = {k for k in before if not np.array_equal(before[k], after[k], equal_nan=before[k].dtype.kind == "f")}
        assert {"theta", "half", "last_prac"} <= moved if teaches else not moved and set(after) == set(before), (day, moved)


@restoring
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


@restoring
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


@restoring
def test_switched_off():
    put()
    clean_switches.install("no_lesson_attachment", W)
    w = planted(encode=.999999999)
    W.lessons(w)
    near(w.theta[:, KS], THETA + GAIN)
    near(w.half[:, KS], np.full((N, 4), 200.0))
    W.LESSON_PREP = 0  # the registry's null: L / mean L is 1 as well
    w = planted(encode=.999999999)
    W.lessons(w)
    near(w.theta[:, KS[0]], [.34, .68, 1.5, .78])  # .12 x 3/4; .12 x 2 x 3/4; 0; .12 x 1/2 x 1/2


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
    "a wrong idea costs nothing": (ALL_THREE, "np.where(hybrid, 0.5 * gain, gain)", "gain"),
    "a wrong idea at any strength": (BOTH, "(mu > A) & ", "(mu > 0) & "),
    "a wrong idea as strong as A": (BOTH, "(mu > A) & ", "(mu >= A) & "),
    "a wrong idea grows by a fixed share": (ALL_THREE, "MIS_GROW * (1", "0.15 * (1"),
    "a wrong idea bends only an encoded lesson": (("_lessons_direct",), "np.where(hybrid, 0.5", "np.where(hybrid & encoded, 0.5"),
    "the first learners' rates": (("_lesson_targeted",), "rate(w)[idx]", "rate(w)[:len(idx)]"),
    "an anchor used on day 0 is unused": (("anchor_strength",), "w.last_prac >= 0, np", "w.last_prac > 0, np"),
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


@restoring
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
    test_schedule()
    test_wrapped()
    test_fading()
    test_switched_off()
    test_faults()
    print("LESSON RULE: PASS (hand-worked anchors, gain, gate, half-life, wrong idea, who; wrappers, fading, switch off; faults caught)")
