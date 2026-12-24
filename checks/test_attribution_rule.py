"""How a learner explains an answer, and what a failure then changes, worked by hand: attribute(), quit_chance() and the day's decay.

THE RULE  Each cause has a score: ability     AB0 + style - MS_W mindset + STAB_W s + [right] (AB_SUCC + SSB)
                                  effort      EF0 + MS_W mindset / 2 + CLIM_W class climate
                                  external    EX0 + SSB on a failure, - SSB on a success, + TASK_W (.5 - p)
          with s = confidence - .5 on a success and .5 - confidence on a failure. A cause's chance is e^score over the three's sum.
          A failure put down to ability: self-concept - AB_BETA, avoidance goal + AB_PAV, helplessness + HELP_TAU. To effort:
          helplessness - EFF_TAU. To something external: nothing (value - EXT_VAL only in the older value rule, V8E2 0).
          A success changes none of these. It sets the error run to 0. At a day's end helplessness is multiplied by HELP_DECAY.
          Stopping after a failure: logit = Q0 + run + Q_AB [last cause was ability] - Q_PI pi - GOAL_SCALE Q_MAP mastery goal
          - Q_CLIM climate - V8E5_QV value / SD - V8E5_QS self-concept / SD + QC_GAMMA log2(max(t, QC_T0) / QC_T0), where
          t = slot + 1 and run = Q_RUN [k >= 1] + QC_KSTEP [k >= 2] for an error run of k (QUIT_CURVE 2, the default). So the log-odds
          of stopping rise by QC_GAMMA each time the position doubles past QC_T0, the sixth attempt.

The cases are read in science for learners 2, 5 and 7, one class each. Every other learner, subject and class holds other numbers, so a
rule that reads the wrong one gives a wrong answer.

CAUSES    the three chances at planted inputs. The uniform draw is planted just under and just over each boundary between causes, so
          a chance is pinned to 2e-7 without sampling.
FAILURE   what each cause of a failure changes, and that no other array in the world does.
SUCCESS   a success changes only the error run, the last cause and the tally, whichever cause is drawn.
QUIT      quit_chance at planted inputs, at QUIT_CURVE 2, 1 and 0.
DECAY     .3 of helplessness becomes .21 after school_day and after end_of_day; one effort read falls by the helplessness.
CALLS     attempt() explains an answer with confidence 1 / (1 + e^-self-concept), once per learner who answered alone, and not where
          help was imposed or the learner was gaming; its p is high for those near their limit and low for those who know nothing. school_day asks quit_chance about those who failed, with the slot counted from 0, and one who stops
          answers no more in that subject that day and starts the next subject like everyone else.
SWITCH    under clean_switches' no_attribution a failure changes nothing but the run, the last cause and the tally, and the last cause
          no longer moves quitting.
FAULTS    each fault planted in the functions' own source fails at least one of these; the same source with no fault passes all.

Not covered: the exact p in attempt's call (its line is matched as text); copied and composite attempts, which also go unexplained, so
their failures reach quit_chance with an older last cause; the size of any constant.

    python3 checks/test_attribution_rule.py
"""
import inspect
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
import clean_switches  # noqa: E402
import world as W  # noqa: E402

SETTINGS = dict(AB0=-1.0, EF0=0.0, EX0=-.5, SSB=.5, AB_SUCC=.5, MS_W=.6, STAB_W=2.0, TASK_W=2.0, CLIM_W=.5, AB_BETA=.02, AB_PAV=.05,
                HELP_TAU=.3, EFF_TAU=.15, EXT_VAL=.01, HELP_DECAY=.7, HELP_DAY=0, EXT_TRANSIENT=0, V8E2=1, V8E5=1, Q0=-4.0, Q_RUN=.74,
                Q_AB=1.0, Q_PI=.5, Q_MAP=.5, Q_CLIM=.5, GOAL_SCALE=.3, GOAL_SCALE_Q=1.0, V8E5_QV=.17, V8E5_QS=.17, QUIT_CURVE=2,
                QC_GAMMA=.433, QC_KSTEP=.181, QC_T0=6, QUIT_SUCC=0.0)
FUNCS = ("attribute", "quit_chance", "school_day", "end_of_day", "effort", "_attempt_direct")
REAL = {k: getattr(W, k) for k in (*SETTINGS, *FUNCS, "attempt", "N_LEARNERS")}
N, D = 12, W.SCIENCE
WHO = np.array([2, 5, 7])
ABILITY, EFFORT, EXTERNAL = 0, 1, 2
ALL = np.arange(N)

W.N_LEARNERS = N
WORLD = W.build(0)
W.N_LEARNERS = REAL["N_LEARNERS"]


class Draws:
    """The world's generator with random() or normal() replaced by planted numbers."""
    def __init__(self, rng, u=None, normal=None):
        self.rng, self.u, self.z = rng, u, normal

    def random(self, *a):
        return self.rng.random(*a) if self.u is None else np.broadcast_to(self.u, a[0]).copy()

    def normal(self, *a, **k):
        return self.rng.normal(*a, **k) if self.z is None else np.full(k["size"], self.z)

    def __getattr__(self, k):
        return getattr(self.rng, k)


def fresh(own_class=True, **planted):
    """A world where WHO, in subject D, hold the planted values (one, or one each), and everything else holds other numbers.
    own_class: a class each, so that a class's climate is one learner's; not for a whole day, which needs classmates."""
    w = W.branch(WORLD)
    if own_class:
        w.cls, w.errclim = ALL.copy(), np.zeros(N)
    other = np.random.default_rng(3)
    for k in ("style", "mindset", "errclim", "pi", "helpless"):
        x = getattr(w, k)
        x[...] = other.uniform(.6, 1.4, x.shape) * other.choice([-1, 1], x.shape)
    w.err_run[:], w.last_attr[:] = 7, 1 + ALL % 3
    for k, v in ({"style": 0, "mindset": 0, "errclim": 0} | planted).items():
        x = getattr(w, k)
        x[w.cls[WHO] if k == "errclim" else (WHO, D) if x.ndim == 2 else WHO] = v
    return w


def arrays(w):
    return {k: v.copy() for k, v in vars(w).items() if isinstance(v, np.ndarray)}


def changed(w, before):
    return {k for k, v in before.items() if v.tobytes() != getattr(w, k).tobytes()}


def near(got, want, tol=1e-12):
    assert np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol), (got, want)


# ------------------------------------------------------------------------------------------------------------ the cases
# right, confidence, p, mindset, style, climate -> chance of ability, effort, external. The scores behind them are on the right.
CHANCES = [
    (0, .5, .5, 0., 0., 0., (.155362403, .422318798, .422318798)),    # -1; 0; -.5 + .5 = 0
    (0, .5, .5, -1., 0., 0., (.278009791, .307248336, .414741873)),   # -1 + .6 = -.4; -.3; 0
    (0, .5, .5, 1., 0., 0., (.079120641, .528992256, .391887102)),    # -1 - .6 = -1.6; +.3; 0
    (0, .9, .2, .5, .4, .5, (.052245642, .426646791, .521107567)),    # -1 + .4 - .3 - .8 = -1.7; .15 + .25 = .4; 0 + .6 = .6
    (0, .5, .9, 0., 0., 0., (.202442075, .550294615, .247263309)),    # -1; 0; 0 - .8 = -.8
    (1, .5, .5, 0., 0., 0., (.422318798, .422318798, .155362403)),    # -1 + .5 + .5 = 0; 0; -.5 - .5 = -1
    (1, .9, .2, .5, .4, .5, (.532180289, .322783662, .145036049)),    # -1 + .4 - .3 + .8 + 1 = .9; .4; -1 + .6 = -.4
]


def causes():
    for at in range(len(CHANCES)):                                       # three neighbouring cases at once, one a learner
        y, conf, p, ms, style, clim, chance = zip(*(CHANCES[(at + i) % len(CHANCES)] for i in range(3)))
        ab, ef, ex = np.array(chance).T
        assert (np.abs(ab + ef + ex - 1) < 5e-9).all()
        for u, cause in ((0 * ab, 0), (ab - 1e-7, 0), (ab + 1e-7, 1), (ab + ef - 1e-7, 1), (ab + ef + 1e-7, 2), (1 - 0 * ab - 1e-9, 2)):
            w = fresh(mindset=ms, style=style, errclim=clim)
            w.rng = Draws(w.rng, u=u)
            got = W.attribute(w, WHO, D, np.array(y, bool), np.array(conf), np.array(p))
            assert (got == cause).all(), (at, u, got)


def explain(right, u):
    """Learners 2, 5 and 7 answer; at equal inputs a failure is ability below .155, effort to .578, then external."""
    w = fresh(helpless=.4, err_run=2.0, last_attr=3)
    before, who = arrays(w), WHO
    w.rng = Draws(w.rng, u=np.array(u))
    got = W.attribute(w, who, D, np.full(3, right), np.full(3, .5), np.full(3, .5))
    return w, before, who, got


def only_there(w, before, *names):
    """No other learner and no other subject moved."""
    for k in names:
        x = getattr(w, k).copy()
        x[WHO, D] = before[k][WHO, D]
        assert x.tobytes() == before[k].tobytes(), k


def failure():
    w, b, who, got = explain(False, [.1, .3, .9])
    assert got.tolist() == [ABILITY, EFFORT, EXTERNAL]
    near(w.helpless[who, D], (.7, .25, .4))                              # .4 + .3; .4 - .15; .4
    near(w.beta[who, D] - b["beta"][who, D], (-.02, 0, 0))
    near(w.goal_state[who, D] - b["goal_state"][who, D], [[0, 0, .05, 0], [0] * 4, [0] * 4])   # mastery, performance, avoidance, work avoidance
    assert w.err_run[who, D].tolist() == [3, 3, 3] and w.last_attr[who].tolist() == [1, 2, 3]
    for i, c in zip(who, got):
        assert w.attr_counts[i, D, 0, c] == b["attr_counts"][i, D, 0, c] + 1
    assert w.attr_counts.sum() == b["attr_counts"].sum() + 3
    assert changed(w, b) == {"helpless", "beta", "goal_state", "err_run", "last_attr", "attr_counts"}
    only_there(w, b, "helpless", "beta", "goal_state", "err_run")
    W.V8E2 = 0                                                           # the older value rule
    w, b, who, _ = explain(False, [.1, .3, .9])
    near(w.value[who, D] - b["value"][who, D], (0, 0, -.01))


def success():
    w, b, who, got = explain(True, [.1, .6, .9])
    assert got.tolist() == [ABILITY, EFFORT, EXTERNAL]
    assert w.err_run[who, D].tolist() == [0, 0, 0] and w.last_attr[who].tolist() == [0, 0, 0]
    assert w.attr_counts[who, D, 1, got].tolist() == (b["attr_counts"][who, D, 1, got] + 1).tolist()
    assert changed(w, b) == {"err_run", "last_attr", "attr_counts"}
    assert w.attr_counts.sum() == b["attr_counts"].sum() + 3
    only_there(w, b, "err_run")
    x = w.last_attr.copy()
    x[who] = b["last_attr"][who]
    assert np.array_equal(x, b["last_attr"])


# curve, error run, last cause, pi, mastery goal, climate, slot, chance for a learner at value 1 SD and self-concept -1 SD, and at 3 and 1
QUITS = [
    (2, 1, 2, 0., 0., 0., None, (.036969209, .019077197)),   # -4 + .74 = -3.26; then -.17 + .17 = 0, or -.51 - .17 = -.68
    (2, 1, 1, 0., 0., 0., 0, (.094490369, .050211273)),      # ability adds 1: -2.26, -2.94
    (2, 0, 2, 0., 0., 0., 0, (.017986210, .009193705)),      # no error run: -4, -4.68
    (2, 2, 2, 0., 0., 0., 5, (.043981844, .022776190)),      # -4 + .74 + .181 = -3.079, -3.759; the sixth attempt adds nothing
    (2, 5, 2, 0., 0., 0., 5, (.043981844, .022776190)),      # a run of five counts as one of two
    (2, 2, 2, 0., 0., 0., 11, (.066235976, .034689927)),     # the 12th is one doubling, + .433: -2.646, -3.326
    (2, 3, 1, .4, .8, -.5, 23, (.217039990, .123142745)),    # -3.079 + 1 - .2 - .3 x .5 x .8 + .25 + 2 x .433 = -1.283; -1.963
    (1, 3, 2, 0., 0., 0., 11, (.206361268, .116397114)),     # -4 + 3 x .74 + .433 = -1.347, -2.027
    (0, 3, 2, 0., 0., 0., 11, (.144303134, .078710337)),     # -4 + 2.22 = -1.78, -2.46; no position term
]


def stopping(goal, **planted):
    """Learner 2's value is 1 SD and self-concept -1 SD; learners 5 and 7 have 3 and 1. The goal is part lasting, part this week's."""
    w = fresh(**planted)
    w.goal_trait[WHO, D, W.MAP], w.goal_state[WHO, D, W.MAP] = np.array(goal) + .5, -.5
    w.value[:, D] = np.where(ALL % 2 == 0, .5, 1.5)                      # SD .5
    w.beta[:, D] = np.where(ALL % 2 == 0, -.2, .2)                       # SD .2
    return w


def quitting():
    for curve, k, cause, pi, goal, clim, slot, (q_low, q_high) in QUITS:
        W.QUIT_CURVE = curve
        w = stopping(goal, err_run=k, last_attr=cause, pi=pi, errclim=clim)
        near(W.quit_chance(w, WHO, D, slot=slot), (q_low, q_high, q_high), 1e-8)
    W.QUIT_CURVE = 2                                                     # and one learner unlike the next
    w = stopping([0, .8, -.4], err_run=[1, 2, 0], last_attr=[2, 1, 3], pi=[.4, 0, .2], errclim=[0, 0, -.5])
    q = W.quit_chance(w, WHO, D, slot=5)
    # -4 + .74 - .2 = -3.46; -4 + .921 + 1 - .12 - .68 = -2.879; -4 - .1 + .06 + .25 - .68 = -4.47
    near(np.log(q / (1 - q)), (-3.46, -2.879, -4.47))


def decay():
    # .3 and -.15 in turn over learners and subjects; a day leaves .21 and -.105, a second .147 and -.0735
    turn = (ALL[:, None] + np.arange(W.N_DOMAINS)) % 2 == 0
    w = fresh(False)
    w.helpless[:] = np.where(turn, .3, -.15)
    W.end_of_day(w)
    near(w.helpless, np.where(turn, .21, -.105))
    W.end_of_day(w)
    near(w.helpless, np.where(turn, .147, -.0735))
    w = fresh(False)
    W.school_day(w, extra=lambda w: w.helpless.__setitem__(slice(None), np.where(turn, .3, -.15)))
    near(w.helpless, np.where(turn, .21, -.105))
    tau = []
    for h in (0.0, (.3, -.15, .6)):
        w = fresh(False, helpless=h)
        w.rng = Draws(w.rng, normal=0.0)
        tau.append(W.effort(w, WHO, D))
    near(tau[0] - tau[1], (.3, -.15, .6))


def calls():
    seen, rule = [], W.attribute
    W.attribute = lambda w, idx, d, y, conf, p: (seen.append((idx.copy(), d, y.copy(), conf.copy(), p.copy())), rule(w, idx, d, y, conf, p))[1]
    knobs = {k: getattr(W, k) for k in ("HELP_PROP", "GAME_BASE", "HARV_BASE", "PROT_BASE", "CARELESS")}
    try:  # nobody asks for help, games or gives a careless answer
        W.HELP_PROP, W.GAME_BASE, W.HARV_BASE, W.PROT_BASE, W.CARELESS = 0.0, -50.0, -50.0, -50.0, 0.0
        w = fresh(False)
        w.beta[:, D] = np.where(ALL % 2 == 0, 0.0, 1.098612288668110)    # log 3: confidence 3 / 4
        k = W.comp(D, 0)
        w.theta[:, k] = np.where(ALL < 8, .99, .01) * w.limit()[:, k]
        w.delta_item[:], w.item_mc[:], w.span[:, k] = 1, False, 1        # hard-ish questions, all alike, none to guess at
        w.gaming[[4, 5], D] = 5                                          # in the middle of gaming the system
        helped = np.where(ALL < 4, W.HINT, -1)
        y = W.attempt(w, ALL, D, np.full(N, k), np.full(N, -1), support=helped, tau=np.full(N, 3.0))
    finally:
        W.attribute = rule
        for k, v in knobs.items():
            setattr(W, k, v)
    (idx, d, y2, conf, p), = seen
    assert idx.tolist() == list(range(6, N)) and d == D and np.array_equal(y2, y[6:])
    assert (p[:2] > .5).all() and (p[2:] < .5).all(), ("p is not the chance of being right", p)
    near(conf, np.where(idx % 2 == 0, .5, .75))
    answers, asked, at, qc = [], [], W.attempt, W.quit_chance

    def attempt(w, idx, d, *a, **k):
        y = at(w, idx, d, *a, **k)
        answers.append((d, idx.copy(), y.copy()))
        return y

    def stop(w, idx, d, slot=None):
        asked.append((d, idx.copy(), slot))
        return np.ones(len(idx))
    W.attempt, W.quit_chance, skip_base, W.SKIP_BASE = attempt, stop, W.SKIP_BASE, -50.0  # nobody skips
    try:
        W.school_day(fresh(False))
    finally:
        W.attempt, W.quit_chance, W.SKIP_BASE = at, qc, skip_base
    assert len(answers) == len(asked) and any(len(i) for _, i, _ in asked)
    for d in W.TAUGHT:
        out, rows = set(), [(i, y, a) for (dd, i, y), a in zip(answers, asked) if dd == d]
        assert np.array_equal(rows[0][0], ALL), "someone sat out a subject from its first question"
        for slot, (idx, y, (d2, failed, s)) in enumerate(rows):
            assert (d2, s) == (d, slot) and np.array_equal(failed, idx[~y]), "quit_chance is asked about someone else, or another slot"
            assert not out & set(idx.tolist()), "a learner who stopped answered again"
            out |= set(failed.tolist())


def switch():
    for k, v in clean_switches.SWITCHES["no_attribution"]["set"].items():
        setattr(W, k, v)
    w, b, who, got = explain(False, [.1, .3, .9])
    assert got.tolist() == [ABILITY, EFFORT, EXTERNAL]
    assert changed(w, b) == {"err_run", "last_attr", "attr_counts"}
    w = fresh(err_run=1)
    w.last_attr[:] = 2
    a = W.quit_chance(w, WHO, D, slot=0)
    w.last_attr[:] = 1
    assert np.array_equal(a, W.quit_chance(w, WHO, D, slot=0))
    w.err_run[:] = 2
    assert (W.quit_chance(w, WHO, D, slot=0) > a).all(), "the error run is not attribution and stays"


CHECKS = (causes, failure, success, quitting, decay, calls, switch)

# ----------------------------------------------------------------------------------------------------------- the faults
# name -> (function, its text, the text put in its place)
FAULTS = {
    "mindset's sign on ability": ("attribute", "- MS_W * ms", "+ MS_W * ms"),
    "mindset's half on effort made whole": ("attribute", "0.5 * MS_W * ms", "MS_W * ms"),
    "style left out": ("attribute", "+ w.style[idx, d]", ""),
    "confidence read the same way after a failure": ("attribute", "0.5 - conf)", "conf - 0.5)"),
    "external bias on the wrong outcome": ("attribute", "np.where(y, -SSB, SSB)", "np.where(y, SSB, -SSB)"),
    "an easy task blamed": ("attribute", "TASK_W * (0.5 - p)", "TASK_W * (p - 0.5)"),
    "class climate left out": ("attribute", " + CLIM_W * w.errclim[w.cls[idx]]", ""),
    "a success moves helplessness too": ("attribute", "fail = ~y", "fail = np.ones_like(y)"),
    "ability and effort swapped": ("attribute", "ab, ef, ex = idx[fail & (cat == 0)], idx[fail & (cat == 1)]",
                                   "ab, ef, ex = idx[fail & (cat == 1)], idx[fail & (cat == 0)]"),
    "effort raises helplessness": ("attribute", "w.helpless[ef, d] -= EFF_TAU", "w.helpless[ef, d] += EFF_TAU"),
    "helplessness in every subject": ("attribute", "w.helpless[ab, d] += HELP_TAU", "w.helpless[ab] += HELP_TAU"),
    "self-concept rises": ("attribute", "w.beta[ab, d] -= AB_BETA", "w.beta[ab, d] += AB_BETA"),
    "the wrong goal": ("attribute", "w.goal_state[ab, d, PAV]", "w.goal_state[ab, d, PAP]"),
    "the value gate dropped": ("attribute", "if not V8E2:", "if True:"),
    "the error run never reset": ("attribute", "np.where(y, 0, w.err_run[idx, d] + 1)", "w.err_run[idx, d] + 1"),
    "the run not flattened": ("quit_chance", "np.minimum(k, 1)", "k"),
    "the second failure's step at the first": ("quit_chance", "(k >= 2)", "(k >= 1)"),
    "any cause counts as ability": ("quit_chance", "w.last_attr[idx] == 1", "w.last_attr[idx] >= 1"),
    "pi's sign": ("quit_chance", "- Q_PI * w.pi[idx]", "+ Q_PI * w.pi[idx]"),
    "the goal term without its scale": ("quit_chance", "GOAL_SCALE * GOAL_SCALE_Q * Q_MAP", "Q_MAP"),
    "climate's sign": ("quit_chance", "- Q_CLIM", "+ Q_CLIM"),
    "value not per SD": ("quit_chance", "V8E5_QV * w.value[idx, d] / w.value[:, d].std()", "V8E5_QV * w.value[idx, d]"),
    "self-concept's sign": ("quit_chance", "- V8E5_QS", "+ V8E5_QS"),
    "slot read as the position": ("quit_chance", "np.asarray(slot) + 1", "np.asarray(slot)"),
    "the log's base": ("quit_chance", "np.log2(", "np.log("),
    "position below the sixth counted": ("quit_chance", "np.maximum(np.asarray(slot) + 1, QC_T0)", "(np.asarray(slot) + 1)"),
    "school_day's decay dropped": ("school_day", "w.helpless *= HELP_DECAY", "pass"),
    "end_of_day's decay the lost share": ("end_of_day", "w.helpless *= HELP_DECAY", "w.helpless *= 1 - HELP_DECAY"),
    "helplessness raises effort": ("effort", "- w.helpless[idx, d]", "+ w.helpless[idx, d]"),
    "helped answers explained": ("_attempt_direct", "own = free & is_short & (behav == 0)", "own = is_short & (behav == 0)"),
    "confidence from a flipped self-concept": ("_attempt_direct", "1 / (1 + np.exp(-w.beta[idx[own], d]))", "1 / (1 + np.exp(w.beta[idx[own], d]))"),
    "those who were right asked to stop": ("school_day", "failed = idx[~y]", "failed = idx[y]"),
    "climate of the first learners' classes": ("attribute", "w.errclim[w.cls[idx]]", "w.errclim[w.cls[:len(idx)]]"),
    "style read from maths": ("attribute", "w.style[idx, d]", "w.style[idx, MATHS]"),
    "mindset of the first learners": ("attribute", "w.mindset[idx]", "w.mindset[:len(idx)]"),
    "a success clears the run in every subject": ("attribute", "    return cat", "    w.err_run[idx[y]] = 0\n    return cat"),
    "stopping: the error run read from maths": ("quit_chance", "k = w.err_run[idx, d]", "k = w.err_run[idx, MATHS]"),
    "stopping: pi of the first learners": ("quit_chance", "w.pi[idx]", "w.pi[:len(idx)]"),
    "stopping: climate of the first learners' classes": ("quit_chance", "w.errclim[w.cls[idx]]", "w.errclim[w.cls[:len(idx)]]"),
    "effort: helplessness read from maths": ("effort", "- w.helpless[idx, d]", "- w.helpless[idx, MATHS]"),
    "gamed answers explained": ("_attempt_direct", "own = free & is_short & (behav == 0)", "own = free & is_short"),
    "p the chance of being wrong": ("_attempt_direct", "d])), p[own])", "d])), 1 - p[own])"),
    "stopping carries into the next subject": ("school_day", "stopped = np.zeros(n, bool)",
                                               "stopped = np.zeros(n, bool) if d == TAUGHT[0] else stopped"),
    "the slot not passed": ("school_day", "quit_chance(w, failed, d, slot=slot)", "quit_chance(w, failed, d)"),
}


def variant(fn, old=None, new=None):
    """The function rebuilt from its own source with one edit; it reads world's constants live."""
    src = inspect.getsource(REAL[fn])
    if old is not None:
        if src.count(old) != 1:  # not an AssertionError: a stale edit must not pass as a caught fault
            raise ValueError(f"{fn}: {src.count(old)} matches of {old!r}")
        src = src.replace(old, new)
    out = {}
    exec(compile("from __future__ import annotations\n" + src, f"<{fn}>", "exec"), vars(W), out)
    return out[REAL[fn].__name__]


def holds(check, **functions):
    try:
        for k, v in (SETTINGS | functions).items():
            setattr(W, k, v)
        W.N_LEARNERS = N
        check()
    except AssertionError:
        return False
    finally:
        for k, v in REAL.items():
            setattr(W, k, v)
    return True


def test_defaults():
    """The settings the cases are worked at are the ones that ship."""
    assert {k: REAL[k] for k in SETTINGS} == SETTINGS


def test_rule():
    for c in CHECKS:
        assert holds(c), f"{c.__name__.upper()} fails"


def test_call_text():
    src = " ".join(inspect.getsource(REAL["_attempt_direct"]).split())
    assert "attribute(w, idx[own], d, y[own], 1 / (1 + np.exp(-w.beta[idx[own], d])), p[own])" in src


def test_faults():
    same = {f: variant(f) for f in FUNCS}
    assert all(holds(c, **same) for c in CHECKS), "the rebuilt functions fail with no fault planted"
    for name, (fn, old, new) in FAULTS.items():
        f = variant(fn, old, new)
        by = [c.__name__.upper() for c in CHECKS if not holds(c, **{fn: f})]
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")


if __name__ == "__main__":
    test_defaults()
    test_rule()
    test_call_text()
    test_faults()
    print(f"ATTRIBUTION RULE: PASS (hand-worked causes, consequences, stopping, decay, calls and switch; {len(FAULTS)} faults caught)")
