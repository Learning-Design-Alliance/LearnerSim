"""A rich task's score, worked by hand: its elements, task-class knowledge, overload, the setting, and the wrong turn.

world.rich_score and world.weekly_task.

THE RULE  A task reads several components. A learner who has chunked a group of them that lies wholly inside the task holds each of
          those at the group's mean. level = half the lowest + half the mean. A component above AUTOMATED of its limit is one
          automated element; any other poses 1 + E_INNER x (1 - its share of the limit) elements. With a task class, the unautomated
          elements are multiplied by 2 / (1 + exp(psi)), psi the learner's knowledge of that class; with support, 2 are then taken off.
              overload = max(0, unautomated + .3 automated - capacity)
              tau      = half the learner's value (cohort units, mean over the task's subjects) + .4 pi + state + the day's draw
              score    = 1.6 ln(level / .6) - GAMMA_R overload + ZETA tau + CONTEXT_SD x(setting) + SUPPORT (if given)
                         + OCC_PT_SD z(learner, setting, calendar day) - CASCADE (a wrong turn, with a task class only) + rater error
          A wrong turn has chance 1 / (1 + exp(score before it)). weekly_task adds G_TASK x rate to one class a week.

PLAIN     five learners, read in the order 9, 4, 20, 13, 27, every number worked out beside it. One is exactly at AUTOMATED (not
          automated), one has a chunk inside the task, one a chunk that is not inside it, one limit is raised by a linked component.
CLASS     the same with task class 5: psi 0, ln 3, -ln 3, 2 and ln 7 give factors 1, .5, 1.5, (nothing to scale) and .25.
TURN      draws on either side of each learner's own chance of a wrong turn; no task class, no draw.
SUPPORT   2 elements off, never below 0, after the task-class factor; SUPPORT added.
OCCASION  the per-sitting term is OCC_PT_SD x a standard normal from the stream [seed, 9977, calendar day, setting], one per learner
          number; another day or setting gives other draws, another task in the same setting the same ones.
ALSO      task class 0 is a class; the per-sitting term is in the score that sets the wrong turn's chance, and is whole with support; the
          stream's first number is the world's seed; the second chunk of the list; scoring leaves the learner's levels alone.
WEEKLY    in week 7 class 7 alone moves, by G_TASK x each learner's rate; at G_TASK 0 nothing moves.
ABLATED   ABL_TASK_CLASS 1: the elements are not scaled; the wrong turn is still drawn and still costs CASCADE.
OFF RUN   a short whole run (40 learners, 6 school days, then six rated tasks) with ABL_TASK_CLASS 1 equals, byte for byte, one on
          the code with the scaling line cut, and differs from one with the wrong turn cut as well. G_TASK 0, the default, equals
          the code without the weekly_task call.
FAULTS    each fault planted in world.py's source fails at least one of the above; an unchanged copy passes them all.

The value units divide by the cohort's SD + 1e-9, so the scores allow 1e-7.
Not covered: CHUNK_1104 (rich_contract), KNOWN_REF, COND_LEVEL, the size of any constant, psi's draw at the build (it stays in the
main stream whatever the switch), the harness that reads rich tasks (patterns.py), and whether rated tasks behave like this.

    python3 checks/test_rich_task_rule.py
"""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = ""
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from checks import source_variant  # noqa: E402  (model/checks.py)

SRC = (MODEL / "world.py").read_text()
N, LN3, LN7 = 32, 1.09861228867, 1.94591014906
SETTINGS = dict(N_LEARNERS=N, AUTOMATED=.75, ROLE_AUTO_LOAD=1.0, E_INNER=3.0, GAMMA_R=.7, ZETA=.4, CONTEXT_SD=.6, SUPPORT=.8,
                CASCADE=1.0, DAILY_SD=.45, OCC_PT_SD=0.0, G_TASK=0.0, ABL_TASK_CLASS=0, VALUE_UNITS=1, V8E2=1, VU_MU=-.42, VU_SD=1.05,
                CHUNK_1104=0, KNOWN_REF=0, COND_LEVEL=0.0, CARRY_KAPPA=0.0, ABL_GROWTH_COUP=0, N_TASK_CLASSES=12, SUMMER_AT=180)
WHO = [9, 4, 20, 13, 27]  # the order they are read in
TASK = [1, 3, 21]         # two components of subject 0 and one of subject 2
DAILY, RATER = [.2, -.3, .1, .4, -.2], [.05, -.02, .01, .03, -.04]
KEEP = {}


def near(got, want, tol=1e-7):
    return np.shape(got) == np.shape(want) and bool(np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol))


class Draws:
    """The main stream's stand-in: the day's draw, the wrong-turn draw and the rater's, in the order they are asked for."""

    def __init__(self, turn=None):
        self.turn, self.asked = turn, []

    def normal(self, loc=0.0, scale=1.0, size=None):
        assert loc == 0.0 and size == 5 and scale in (.45, .3)
        self.asked.append("day" if scale == .45 else "rater")
        return np.array(DAILY if scale == .45 else RATER)

    def random(self, size=None):
        assert size == 5 and self.turn is not None, "a wrong-turn draw where none was planned"
        self.asked.append("turn")
        return np.array(self.turn)


def world(M):
    """32 learners at half of a limit of 1 everywhere; five of them planted, each with numbers of their own."""
    if id(M) not in KEEP:
        KEEP[id(M)] = (M, M.build(0))  # M is kept so that its id stays its own
    w = M.branch(KEEP[id(M)][1])
    w.M[:], w.k_tilde[:], w.theta[:] = 0, 1.0, .5
    w.M[21, 40] = .5  # component 40 raises the limit of 21 by half its own level
    w.hyper = [(0, (1, 3)), (0, (3, 21, 30))] + [(3, (30, 31))] * (len(w.hyper) - 2)  # the second is not inside the task
    w.chunked[:], w.b[:], w.pi[:], w.state[:], w.psi[:], w.x[:] = False, 0, 0, 0, 0, 0
    w.day, w.cycle = 36, 0  # capacity 3.05 + .8 b
    #            theta on 1, 3, 21     own limit      40     b     pi  state   x(7)  psi(5)
    rows = {9:  ((1.2, .6, 1.5),  (2.0, 2.0, 1.5),  1.0,   .5,   .5,  -.1,   1.5,  0.0),   # shares .6, .3, .75: none automated
            4:  ((1.8, .9, 2.4),  (2.0, 3.0, 2.5),  1.0, -1.25, -1.0,  .3,  -1.0,  LN3),   # .9, .3, .8: two automated
            20: ((1.0, .4, .5),   (.8, 1.4, 1.75),   .5,   0.0,  .25, 0.0,    .5, -LN3),   # chunked (1, 3): .7, .7, .5
            13: ((1.9, 1.9, 1.9), (2.0, 2.0, 2.0),  0.0,  -3.0,  0.0, -.5,   2.0,  2.0),   # all automated
            27: ((.3, 2.0, .6),   (3.0, 2.5, 1.0),   .4,   1.0,  1.5,  .2,   -.5,  LN7)}   # .1, .8, .5
    for i, (th, lim, link, b, pi, state, x, psi) in rows.items():
        w.theta[i, TASK], w.k_tilde[i, TASK], w.theta[i, 40] = th, lim, link
        w.b[i], w.pi[i], w.state[i], w.x[i, 7], w.psi[i, 5] = b, pi, state, x, psi
    w.x[:, 5], w.psi[:, 7] = 9.0, 5.0  # what a setting read for a class, or a class for a setting, would find
    w.chunked[20, 0] = w.chunked[13, 1] = True
    # value: in each subject four learners 2 SD up, four 2 SD down and the rest at the mean, so the cohort's SD is the step
    z = np.zeros((N, W.N_DOMAINS))
    z[[9, 13, 1, 2], 0], z[[4, 20, 27, 3], 0] = 2, -2
    z[[9, 20, 5, 6], 2], z[[27, 7, 8, 10], 2] = 2, -2
    z[:, 1] = z[:, 0][::-1]
    w.value[:] = np.array([.3, 5.0, -1.0, 0, 0, 0]) + np.array([1.0, 3.0, 2.0, 0, 0, 0]) * z
    return w


def score(M, turn=None, w=None, **how):
    w = world(M) if w is None else w
    w.rng = Draws(turn)
    out = M.rich_score(w, np.array(WHO), TASK, 7, **how)
    return out, w.rng.asked


# level           .85, 1.3, 1.7 / 3, 1.9, 1.9 / 3                          1.6 ln(level / .6):
ABILITY = np.array([.5572907108, 1.2371038212, -.0914534621, 1.8442872159, .0865075540])
# value in cohort units, -.42 + 1.05 z, mean of subjects 0 and 2: 1.68, (-2.52 - .42) / 2, (-2.52 + 1.68) / 2, (1.68 - .42) / 2, -2.52
# tau = half of that + .4 pi + state + the day's draw: .84 + .2 - .1 + .2, -.735 - .4 + .3 - .3, -.21 + .1 + 0 + .1,
#       .315 + 0 - .5 + .4, -1.26 + .6 + .2 - .2
TAU = np.array([1.14, -1.135, -.01, .215, -.66])
REST = ABILITY + .4 * TAU + np.array([.9, -.6, .3, 1.2, -.3]) + np.array(RATER)  # everything but overload, support and the wrong turn


def plain(M):
    # unautomated: 2.2 + 3.1 + 1.75; 3.1; 2.5 + 3.25 (the chunk makes 1 automated at .875 and 3 half known); 0; 3.7 + 2.5
    # automated 0, 2, 1, 3, 1; capacity 3.45, 2.05, 3.05, .65, 3.85
    # overload 7.05 - 3.45, 3.1 + .6 - 2.05, 5.75 + .3 - 3.05, .9 - .65, 6.2 + .3 - 3.85
    got, asked = score(M)
    assert near(got, REST - .7 * np.array([3.6, 1.65, 3.0, .25, 2.65])) and asked == ["day", "rater"]
    assert near(got, [-.5567092892, -.9918961788, -1.8854534621, 2.9852872159, -2.3724924460])  # the same, added up


def with_class(M):
    # unautomated x 1, .5, 1.5, -, .25: 7.05, 1.55, 8.625, 0, 1.55; overload 3.6, 1.55 + .6 - 2.05, 8.625 + .3 - 3.05, .25, 0
    got, asked = score(M, turn=[.999] * 5, task_class=5)
    assert near(got, REST - .7 * np.array([3.6, .1, 5.875, .25, 0])) and asked == ["day", "turn", "rater"]


BEFORE = np.array([-.6067092892, .1131038212, -3.9079534621, 2.9552872159, -.4774924460])  # CLASS without the rater's error


def turn(M):
    # the chance of a wrong turn, 1 / (1 + exp(the score before it)): .6471898, .4717541, .9803138, .0494872, .6171556
    for draws, wrong in (([.6471, .4718, .9804, .0494, .6172], [1, 0, 0, 1, 0]), ([.6472, .4717, .9803, .0495, .6171], [0, 1, 1, 0, 1])):
        got, _ = score(M, turn=draws, task_class=5)
        assert near(got, BEFORE - np.array(wrong) + np.array(RATER))
    got, asked = score(M)  # no task class: no draw is made, and nothing is taken off
    assert asked == ["day", "rater"]


def support(M):
    # 2 off: 5.05, 1.1, 3.75, 0, 4.2; overload 5.05 - 3.45, 1.1 + .6 - 2.05 < 0, 3.75 + .3 - 3.05, .25, 4.2 + .3 - 3.85
    got, _ = score(M, support=True)
    assert near(got, REST + .8 - .7 * np.array([1.6, 0, 1.0, .25, .65]))
    # with the class: 7.05 - 2, 1.55 - 2 < 0, 8.625 - 2 (not (5.75 - 2) x 1.5), 0, 1.55 - 2 < 0
    got, _ = score(M, turn=[.999] * 5, support=True, task_class=5)
    assert near(got, REST + .8 - .7 * np.array([1.6, 0, 3.875, .25, 0]))


def occasion(M):
    def z(day, setting):  # day 36 is in week 7: calendar day 36 + 14 = 50
        return np.random.default_rng([0, 9977, day, setting]).standard_normal(N)[WHO]
    base, _ = score(M)
    M.OCC_PT_SD = 4.79
    got, asked = score(M)
    assert near(got - base, 4.79 * z(50, 7)) and asked == ["day", "rater"]
    assert not near(z(50, 7), z(36, 7), .01) and not near(z(50, 7), z(50, 5), .01)
    w = world(M)
    w.rng = Draws()
    other = M.rich_score(w, np.array(WHO), [2, 3], 7)  # another task in the same setting on the same day: the same draws
    M.OCC_PT_SD = 0.0
    w.rng = Draws()
    assert near(other - M.rich_score(w, np.array(WHO), [2, 3], 7), 4.79 * z(50, 7))
    for day, setting, key in ((37, 7, (51, 7)), (36, 3, (50, 3)), (40, 7, (56, 7))):  # day 40 opens week 8: 40 + 16
        w = world(M)
        w.day = day
        w.x[:, 3] = w.x[:, 7]
        w.rng = Draws()
        off = M.rich_score(w, np.array(WHO), TASK, setting)
        M.OCC_PT_SD = 4.79
        on = M.rich_score(w, np.array(WHO), TASK, setting)
        M.OCC_PT_SD = 0.0
        assert near(on - off, 4.79 * z(*key))


def also(M):
    w = world(M)
    w.psi[:, 0], w.psi[:, 5] = w.psi[:, 5].copy(), 9.0
    was = w.theta.copy()
    got, asked = score(M, turn=[.999] * 5, w=w, task_class=0)
    assert near(got, BEFORE + np.array(RATER)) and asked == ["day", "turn", "rater"] and near(w.theta, was, 0)
    w = world(M)
    w.hyper = [w.hyper[1], w.hyper[0]] + w.hyper[2:]
    w.chunked[20], w.chunked[13] = w.chunked[20][[1, 0, *range(2, w.chunked.shape[1])]], w.chunked[13][[1, 0, *range(2, w.chunked.shape[1])]]
    assert near(score(M, w=w)[0], score(M)[0])
    M.OCC_PT_SD = 4.79
    z = np.random.default_rng([3, 9977, 50, 7]).standard_normal(N)[WHO]
    w = world(M)
    w.seed = 3
    before = BEFORE + 4.79 * z
    assert ((before < 0) != (BEFORE < 0)).any()  # at a draw of .5 a turn is wrong where the score before it is below 0
    assert near(score(M, turn=[.5] * 5, w=w, task_class=5)[0], before - (before < 0) + np.array(RATER))
    w = world(M)
    w.seed = 3
    got, _ = score(M, turn=[1.0] * 5, w=w, support=True, task_class=5)
    assert near(got, REST + .8 - .7 * np.array([1.6, 0, 3.875, .25, 0]) + 4.79 * z)


def weekly(M):
    rate = np.linspace(.5, 2.05, N)  # .5, .55, ... : learner i learns at .5 + .05 i
    M.rate = lambda w, idx=None: rate.copy()
    for g, step in ((.1, .05 + .005 * np.arange(N)), (0.0, np.zeros(N))):
        M.G_TASK = g
        w = world(M)
        was = w.psi.copy()
        M.weekly_task(w)  # day 36: week 7, class 7
        want = was.copy()
        want[:, 7] += step
        assert near(w.psi, want, 1e-12)
    w = world(M)
    M.G_TASK, w.day, w.psi[:, 7] = .1, 39, np.arange(N) / 10  # the week's last day, on which the weekly update runs; levels that differ
    M.weekly_task(w)
    assert near(w.psi[:, 7], np.arange(N) / 10 + .05 + .005 * np.arange(N), 1e-12)
    w = world(M)
    w.day = 62  # week 12: the classes start again at 0
    M.G_TASK = .1
    M.weekly_task(w)
    assert near(w.psi[:, 0], .05 + .005 * np.arange(N), 1e-12) and (w.psi[:, 1:] == was[:, 1:]).all()


def ablated(M):
    M.ABL_TASK_CLASS = 1
    got, asked = score(M, turn=[.999] * 5, task_class=5)
    assert near(got, REST - .7 * np.array([3.6, 1.65, 3.0, .25, 2.65])) and asked == ["day", "turn", "rater"]
    # chances of a wrong turn .6471898, .7254973, .8693761, .0494872, .9115325: the first, third and fourth turn wrong
    got, _ = score(M, turn=[.6471, .7256, .8693, .0494, .9116], task_class=5)
    assert near(got, REST - .7 * np.array([3.6, 1.65, 3.0, .25, 2.65]) - np.array([1, 0, 1, 1, 0]))


CHECKS = (plain, with_class, turn, support, occasion, also, weekly, ablated)


# ------------------------------------------------------------------------------------------------------------- faults
def planted(fn, *edits):
    """world.py with these edits, each made once inside function fn."""
    a = SRC.index(f"\ndef {fn}(")
    b = SRC.index("\ndef ", a + 1)
    body = SRC[a:b]
    for old, new in edits:
        if body.count(old) != 1:
            raise ValueError(f"{fn}: the edit matches {body.count(old)} times: {old!r}")
        body = body.replace(old, new)
    return source_variant("world", ((SRC[a:b], body),), "rich")


SCALE = "            n_un = n_un * 2 / (1 + np.exp(w.psi[idx, task_class]))\n"
OCC = "[int(w.seed), 9977, int(calendar(w.day)), int(context)]).standard_normal(N_LEARNERS)[idx]"
SITTING = SRC[SRC.index("    if OCC_PT_SD:  # row 263: this sitting"):SRC.index("    if task_class is not None:\n        wrong_turn")]
COST = "        eta = eta - CASCADE * wrong_turn\n"
RICH = {
    "the lowest component alone sets the level": [("level = 0.5 * th.min(1) + 0.5 * th.mean(1)\n        frac", "level = th.min(1)\n        frac")],
    "the mean alone sets the level": [("level = 0.5 * th.min(1) + 0.5 * th.mean(1)\n        frac", "level = th.mean(1)\n        frac")],
    "a chunk outside the task counts": [("            if set(comps) <= set(task_comps):\n                pos", "            if set(comps) >= set(task_comps):\n                pos")],
    "a chunk does nothing": [("].mean(1, keepdims=True)", "]")],
    "another learner's chunk": [("ch = w.chunked[idx, e]", "ch = w.chunked[np.sort(idx), e]")],
    "a chunk takes its lowest component": [("].mean(1, keepdims=True)", "].min(1, keepdims=True)")],
    "automated at the threshold": [("automated = frac > auto_at(ROLE_AUTO_LOAD)", "automated = frac >= auto_at(ROLE_AUTO_LOAD)")],
    "own limit without the links": [("        frac = th / L[np.ix_(idx, task_comps)]\n", "        frac = th / w.k_tilde[np.ix_(idx, task_comps)]\n")],
    "the limits of the first learners": [("        frac = th / L[np.ix_(idx, task_comps)]\n", "        frac = th / L[np.ix_(np.arange(len(idx)), task_comps)]\n")],
    "every unautomated component is 1 element": [("1 + E_INNER * np.maximum(0, 1 - frac)).sum(1)", "1 + 0 * np.maximum(0, 1 - frac)).sum(1)")],
    "more elements the better known": [("1 + E_INNER * np.maximum(0, 1 - frac)).sum(1)", "1 + E_INNER * np.maximum(0, frac)).sum(1)")],
    "an automated component poses elements too": [("n_un = np.where(automated, 0, 1 +", "n_un = np.where(automated, 1, 1 +")],
    "class knowledge adds elements": [(SCALE, SCALE.replace("np.exp(w.psi", "np.exp(-w.psi"))],
    "the factor is 1 / (1 + exp(psi))": [(SCALE, SCALE.replace("n_un * 2 /", "n_un /"))],
    "the setting's number read as the class": [(SCALE, SCALE.replace("w.psi[idx, task_class]", "w.psi[idx, context]"))],
    "the first learners' class knowledge": [(SCALE, SCALE.replace("w.psi[idx, task_class]", "w.psi[:len(idx), task_class]"))],
    "the automated elements scaled too": [(SCALE, SCALE + "            n_auto = n_auto * 2 / (1 + np.exp(w.psi[idx, task_class]))\n")],
    "ABL_TASK_CLASS not read": [("        if not ABL_TASK_CLASS:", "        if True:")],
    "support before the class factor": [("    un_eff = np.maximum(0, n_un - 2) if support else n_un\n", "    un_eff = n_un\n"),
                                        ("    if task_class is not None:\n        # Knowing", "    if support:\n        n_un = np.maximum(0, n_un - 2)\n    if task_class is not None:\n        # Knowing")],
    "support can leave fewer than no elements": [("un_eff = np.maximum(0, n_un - 2) if support", "un_eff = n_un - 2 if support")],
    "support takes 1 element off": [("un_eff = np.maximum(0, n_un - 2) if support", "un_eff = np.maximum(0, n_un - 1) if support")],
    "support takes elements off unasked": [("un_eff = np.maximum(0, n_un - 2) if support else n_un", "un_eff = np.maximum(0, n_un - 2)")],
    "automated elements cost nothing": [("un_eff + 0.3 * n_auto - w.capacity()[idx]", "un_eff - w.capacity()[idx]")],
    "automated elements cost as much": [("un_eff + 0.3 * n_auto - w.capacity()[idx]", "un_eff + n_auto - w.capacity()[idx]")],
    "the first learners' capacity": [("- w.capacity()[idx])", "- w.capacity()[:len(idx)])")],
    "capacity added": [("un_eff + 0.3 * n_auto - w.capacity()[idx]", "un_eff + 0.3 * n_auto + w.capacity()[idx]")],
    "spare capacity helps": [("overload = np.maximum(0.0, un_eff", "overload = (un_eff"), ("- w.capacity()[idx])\n", "- w.capacity()[idx])\n    overload = overload + 0.0\n")],
    "overload helps": [("- GAMMA_R * overload + ZETA * tau", "+ GAMMA_R * overload + ZETA * tau")],
    "overload not read": [("- GAMMA_R * overload + ZETA * tau", "+ ZETA * tau")],
    "value by component, not by subject": [("list({c // PER_DOMAIN for c in task_comps})", "[c // PER_DOMAIN for c in task_comps]")],
    "value of the first subject only": [("list({c // PER_DOMAIN for c in task_comps})", "[task_comps[0] // PER_DOMAIN]")],
    "value at full weight": [("tau = (0.5 * value_units(", "tau = (1.0 * value_units(")],
    "raw value": [("value_units(w, idx, list({c // PER_DOMAIN for c in task_comps}))", "w.value[idx][:, list({c // PER_DOMAIN for c in task_comps})]")],
    "pi and state swapped": [("0.4 * w.pi[idx] + w.state[idx]", "0.4 * w.state[idx] + w.pi[idx]")],
    "state left out": [("0.4 * w.pi[idx] + w.state[idx]", "0.4 * w.pi[idx]")],
    "the day's draw left out of the score": [("           + w.rng.normal(scale=DAILY_SD, size=len(idx)))", "           + 0 * w.rng.normal(scale=DAILY_SD, size=len(idx)))")],
    "tau at full weight": [("+ ZETA * tau + CONTEXT_SD", "+ tau + CONTEXT_SD")],
    "a familiar setting hurts": [("+ CONTEXT_SD * w.x[idx, context]", "- CONTEXT_SD * w.x[idx, context]")],
    "the class's number read as the setting": [("CONTEXT_SD * w.x[idx, context]", "CONTEXT_SD * w.x[idx, context if task_class is None else task_class]")],
    "the first learners' settings": [("CONTEXT_SD * w.x[idx, context]", "CONTEXT_SD * w.x[:len(idx), context]")],
    "SUPPORT added unasked": [("           + SUPPORT * support)", "           + SUPPORT)")],
    "SUPPORT taken off": [("           + SUPPORT * support)", "           - SUPPORT * support)")],
    "the sitting's draw by place in the list": [(OCC, OCC.replace("[idx]", "[:len(idx)]"))],
    "the sitting's draw by school day": [(OCC, OCC.replace("int(calendar(w.day))", "int(w.day)"))],
    "one draw for every setting": [(OCC, OCC.replace(", int(context)]", "]"))],
    "one draw for every day": [(OCC, OCC.replace(" int(calendar(w.day)),", ""))],
    "the sitting's draw taken off": [("eta = eta + OCC_PT_SD * np.random", "eta = eta - OCC_PT_SD * np.random")],
    "a wrong turn more likely the better the score": [("< 1 / (1 + np.exp(eta))", "< 1 / (1 + np.exp(-eta))")],
    "a wrong turn helps": [("eta = eta - CASCADE * wrong_turn", "eta = eta + CASCADE * wrong_turn")],
    "a wrong turn costs nothing": [("eta = eta - CASCADE * wrong_turn", "eta = eta - 0 * wrong_turn")],
    "a wrong turn on any task": [("    if task_class is not None:\n        wrong_turn", "    if True:\n        wrong_turn")],
    "the rater's error before the wrong turn": [("    if task_class is not None:\n        wrong_turn", "    eta = eta + w.rng.normal(scale=0.3, size=len(idx))\n    if task_class is not None:\n        wrong_turn"),
                                                ("    return eta + w.rng.normal(scale=0.3, size=len(idx))", "    return eta")],
    "class 0 read as no class": [("    if task_class is not None:\n        # Knowing", "    if task_class:\n        # Knowing")],
    "no wrong turn in class 0": [("    if task_class is not None:\n        wrong_turn", "    if task_class:\n        wrong_turn")],
    "the sitting's term after the wrong turn": [(SITTING, ""), (COST, COST + SITTING)],
    "the sitting's term only without a class": [("    if OCC_PT_SD:", "    if OCC_PT_SD and task_class is None:")],
    "the sitting's term halved by support": [("eta = eta + OCC_PT_SD *", "eta = eta + (0.5 if support else 1) * OCC_PT_SD *")],
    "the sitting's draw without the seed": [(OCC, OCC.replace("[int(w.seed), ", "[0, "))],
    "the first chunk of the list only": [("in enumerate(w.hyper):", "in enumerate(w.hyper[:1]):")],
    "every chunk read as the first": [("ch = w.chunked[idx, e]", "ch = w.chunked[idx, 0]")],
    "scoring changes the levels": [("        n_auto = automated.sum(1)\n", "        n_auto = automated.sum(1)\n        w.theta[np.ix_(idx, task_comps)] = th\n")],
    "no rater error": [("    return eta + w.rng.normal(scale=0.3, size=len(idx))", "    return eta + 0 * w.rng.normal(scale=0.3, size=len(idx))")],
}
TASKS = {"the week starts a day early": [("(w.day // 5)", "((w.day + 1) // 5)")],
         "everyone set to the class's mean": [("w.psi[:, r] += G_TASK * rate(w)", "w.psi[:, r] = w.psi[:, r].mean() + G_TASK * rate(w)")],
         "every class moves": [("w.psi[:, r] += G_TASK * rate(w)", "w.psi += (G_TASK * rate(w))[:, None]")],
         "the class of the day, not the week": [("r = (w.day // 5) % N_TASK_CLASSES", "r = w.day % N_TASK_CLASSES")],
         "the same step for everyone": [("w.psi[:, r] += G_TASK * rate(w)", "w.psi[:, r] += G_TASK")],
         "class knowledge falls": [("w.psi[:, r] += G_TASK * rate(w)", "w.psi[:, r] -= G_TASK * rate(w)")]}
FAULTS = {f"rich_score, {k}": ("rich_score", e) for k, e in RICH.items()} | {f"weekly_task, {k}": ("weekly_task", e) for k, e in TASKS.items()}


def holds(check, M):
    saved = {k: getattr(M, k) for k in (*SETTINGS, "rate")}
    try:
        for k, v in SETTINGS.items():
            setattr(M, k, v)
        check(M)
    except AssertionError:
        return False
    finally:
        for k, v in saved.items():
            setattr(M, k, v)
    return True


def test_rules():
    for k, v in SETTINGS.items():
        if k not in ("N_LEARNERS", "OCC_PT_SD"):
            assert getattr(W, k) == v, f"{k} is now {getattr(W, k)}: the numbers above were worked out at {v}"
    assert W.OCC_PT_SD == 4.79
    for c in CHECKS:
        assert holds(c, W), f"{c.__name__.upper()} fails"


def test_faults():
    for name, (fn, edits) in FAULTS.items():
        M = planted(fn, *edits)
        by = [c.__name__.upper() for c in CHECKS if not holds(c, M)]
        KEEP.clear()
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")
    M = planted("rich_score")
    assert all(holds(c, M) for c in CHECKS), "an unchanged copy of world.py fails"


# ------------------------------------------------------------------------------------------------- the off state, a run
GATE = "        if not ABL_TASK_CLASS:  # ablation: no task-class scaling (as psi 0)\n" + SCALE
TURN = ("    if task_class is not None:\n        wrong_turn = w.rng.random(len(idx)) < 1 / (1 + np.exp(eta))\n"
        "        eta = eta - CASCADE * wrong_turn\n")
CALL = "        weekly_task(w)\n"
NO_SCALE, NO_TURN, NO_WEEKLY = ((GATE, "            pass\n"),), ((GATE, "            pass\n"), (TURN, "")), ((CALL, ""),)


def state(w):
    out = {}
    for k, v in vars(w).items():
        if isinstance(v, np.random.Generator):
            out[k] = repr(v.bit_generator.state)
        elif isinstance(v, np.ndarray):
            out[k] = v.tobytes() if v.dtype != object else repr(v)
    out.update({"log " + k: np.concatenate([np.ravel(x) for x in v]).tobytes() for k, v in w.log.items() if len(v)})
    return out


def run(edits=(), **const):
    """40 learners, 6 school days (one weekly update), then six rated tasks. Every array, stream position, log column and score."""
    M = source_variant("world", tuple(edits), "richrun")
    for k, v in const.items():
        assert hasattr(M, k), k
        setattr(M, k, v)
    M.N_LEARNERS = 40
    w = M.build(0)
    for _ in range(6):
        M.school_day(w)
    idx = np.arange(40)
    tasks = [list(w.hyper[0][1]), [M.comp(0, 1), M.comp(1, 2), M.comp(2, 0)], [M.comp(3, 4), M.comp(3, 5), M.comp(0, 6), M.comp(0, 7)]]
    reads = [M.rich_score(w, idx, t, c, support=s, task_class=c % M.N_TASK_CLASSES) for c, t in enumerate(tasks) for s in (False, True)]
    reads.append(M.rich_score(w, idx[::3], tasks[1], 13))
    out = state(w)
    out.update({f"read {i}": np.asarray(r).tobytes() for i, r in enumerate(reads)})
    return out


def differ(a, b):
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def test_off_run():
    import clean_switches as CS
    assert CS.SWITCHES["no_task_class"]["mechanism"] == "task-class-rich-tasks" and CS.SWITCHES["no_task_class"]["set"] == {"ABL_TASK_CLASS": 1}
    base, off = run(), run(ABL_TASK_CLASS=1)
    assert not differ(off, run(NO_SCALE)), "ABL_TASK_CLASS 1 is not the code without the scaling line"
    gap = differ(off, base)
    assert gap and all(k.startswith("read") for k in gap), gap  # the scores alone: nothing in the world reads psi
    print(f"  ABL_TASK_CLASS 1: equal to the code without the scaling line; against the default {len(gap)} of the 7 readings differ")
    gap = differ(off, run(NO_TURN))
    assert gap, "the run is the same without the wrong turn"
    print(f"  keeps the wrong turn (its draw and CASCADE): without it {len(gap)} of {len(off)} entries differ")
    assert not differ(base, run(NO_WEEKLY)), "G_TASK 0 is not the code without weekly_task"
    assert differ(run(G_TASK=.1), base) == ["psi", "read 0", "read 1"]  # in the first week class 0 grew: the first task's two readings
    print("  G_TASK 0 (the default): equal to the code without the weekly_task call; at .1 psi and the two readings of class 0 differ")
    assert differ(run(((GATE.splitlines(True)[0], "        if True:\n"),), ABL_TASK_CLASS=1), run(NO_SCALE)), "a place round the switch is not caught"


if __name__ == "__main__":
    test_rules()
    test_faults()
    test_off_run()
    print(f"RICH TASK RULE: PASS ({', '.join(c.__name__.upper() for c in CHECKS)}; {len(FAULTS)} faults, each caught; the off state run)")
