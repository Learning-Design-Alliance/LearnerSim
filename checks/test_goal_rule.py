"""How a learner's four goals move what they do, worked by hand: effort, skipping, optional practice, careless and answer-hunting tries.

THE RULE  goal = the learner's lasting level + this week's state. With s = GOAL_SCALE x GOAL_SCALE_GB = .3, and the goals mastery M,
          performance P, avoidance V and work avoidance A:
              effort             + s (.2 M + .1 P - .15 A - .05 V)
              skipping, logit    SKIP_BASE + s (SKIP_WA A + SKIP_PAV V - SKIP_MAP M) - BEL_SKIP (belonging - .5) - V8E2_SKIP value / SD
                                 - SKIP_K (z of day state + z of value + z of pi) / sqrt 3        (SKIP_FORM 1, the default)
              optional practice  rate x e^(s (.4 M - .4 A))
              careless, chance   CARELESS e^(s CARELESS_PAP P), once the skill is automatic
              harvesting, logit  HARV_BASE + the learner's own leaning + s (HARV_WA A + HARV_PAP P - HARV_MAP M)
          Once a week the week's state moves, in this order. With z the week's accuracy against the class and f = max(0, -z):
              M - GOAL_FAIL f,  V + GOAL_FAIL f;   then every state x (1 - GOAL_DECAY)
              M toward the class's mastery climate, P and V toward its performance climate, each by GOAL_CLIMATE (2 / (1 + e^(-2 identity)) - .5)
              of the distance from the whole goal;   A toward the class's mean A by WA_SPREAD of the distance.

Goals, leanings and the other inputs differ by learner and by subject, so a rule that reads the wrong one gives a wrong answer.
The functions run as they are. A chance worked out inside attempt() or school_day() is read where the code compares it with its uniform
draw, or hands it to the binomial or Poisson draw, so no chance is estimated by sampling.

EFFORT    one unit of each goal, and a mixture, held half as a lasting level and half as a weekly state.
SKIP      the whole skip logit at planted inputs, what each goal adds to it, and the number of questions it is drawn for, in every
          taught subject.
OPTIONAL  the whole optional rate, and the ratio each goal gives.
CARELESS  the chance for each goal: only performance moves it. A careless try is scored wrong; none is made where the skill is not automatic.
HARVEST   the logit for each goal and a mixture, at three leanings.
OUTCOME   a learner who harvests is marked as harvesting, scored wrong and taught nothing; one given help from outside does none of these.
WEEKLY    each goal's state after one week, for learners who did well, badly or no work, at two identities, in two classes; and that
          school_day does this every fifth day.
SPREAD    the logit's correlation with M is -.190 and with A +.253, by hand from the variances. Ten built worlds of 2,000 agree within .02
          (their means have standard errors of .002 to .008), and hold the variances the hand sum starts from. HARVEST ties the logit to
          the code; here it is worked out from the built goals and leanings.
SWITCH    clean_switches' no_goals (GOAL_SCALE_GB 0): each of the five reads the same whatever the goals. Help-seeking keeps its own.
FAULTS    each fault planted in the functions' own source fails at least one of these; the same source with no fault passes all.

Not covered: weekly goal change in adolescence and under GOAL_SHOCK, goals in who explains and in engagement, SKIP_FORM 2, and the size of
any constant. The goal terms in asking for help, gaming and stopping belong to other mechanisms.

    python3 checks/test_goal_rule.py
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

SETTINGS = dict(GOAL_SCALE=.3, GOAL_SCALE_GB=1.0, GOAL_SCALE_HSG=1.0, SKIP_BASE=-5.36, SKIP_WA=.8, SKIP_PAV=.53, SKIP_MAP=.5, SKIP_FORM=1,
                SKIP_K=2.0, BEL_SKIP=.8, V8E2=1, V8E2_SKIP=.15, CARELESS=.03, CARELESS_PAP=.3, HARV_BASE=-6.0, HARV_WA=1.0, HARV_PAP=.6,
                HARV_MAP=.8, HARV_DISP_SD=1.5, GOAL_DOMAIN_SD=.5, GAME_BASE=-5.5, PROT_BASE=-8.0, HELP_PROP=.5,
                GOAL_FAIL=.08, GOAL_DECAY=.10, GOAL_CLIMATE=.05, WA_SPREAD=.05, GOAL_SHOCK=0.0, V8E5=1, V8E5_OV=.12, V8E5_OS=0.0, V8E5_CPI=-1.0)
FUNCS = ("effort", "school_day", "_attempt_direct", "goals", "skip_form_terms", "weekly_beliefs")
REAL = {k: getattr(W, k) for k in (*SETTINGS, *FUNCS, "N_LEARNERS")}
N, D = 12, W.SCIENCE
ALL = np.arange(N)
WHO = np.array([2, 5, 7])
NONE = (0, 0, 0, 0)
M, P, V, A = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
MIX = (.5, -1, 2, 1.5)  # mastery, performance, avoidance, work avoidance
CASES = np.array([NONE, M, P, V, A, MIX], float)
TURN = (ALL[:, None] + np.arange(W.N_DOMAINS)) % 6  # which case each learner has in each subject, for a whole day
TAUGHT = list(W.TAUGHT)

W.N_LEARNERS = N
WORLD = W.build(0)
W.lessons(WORLD)  # the memory rule makes its arrays at the first lesson
size, W.CLASS_SIZE = W.CLASS_SIZE, 6
TWO = W.build(0)  # the same learners in two classes of six
W.N_LEARNERS, W.CLASS_SIZE = REAL["N_LEARNERS"], size
TEXT = {}  # a function's code object -> its source lines


class Uniform(np.ndarray):
    """Uniform draws that note what they are compared with, beside the line of source that compares them."""
    seen: list = []

    def __lt__(self, other):
        f = sys._getframe(1)
        lines = TEXT.get(f.f_code)
        if lines:
            Uniform.seen.append((lines[f.f_lineno - f.f_code.co_firstlineno].strip(), np.array(other, float)))
        return np.asarray(self) < np.asarray(other)


class Draws:
    """The world's generator, keeping what it is asked for; zero=True makes every normal draw 0."""
    def __init__(self, rng, zero=False):
        self.rng, self.zero, self.binom, self.poiss = rng, zero, [], []

    def random(self, *a):
        return np.asarray(self.rng.random(*a)).view(Uniform)

    def normal(self, *a, **k):
        return np.zeros(k["size"]) if self.zero else self.rng.normal(*a, **k)

    def binomial(self, n, p):
        self.binom.append((np.array(n), np.array(p)))
        return self.rng.binomial(n, p)

    def poisson(self, lam):
        self.poiss.append(np.array(lam))
        return self.rng.poisson(lam)

    def __getattr__(self, k):
        return getattr(self.rng, k)


def planted(goal, zero=False):
    """WHO's goals in subject D (one row each), or every learner's in every subject; whatever is not given holds other numbers."""
    w = W.branch(WORLD)
    other = np.random.default_rng(4)
    goal, g = np.asarray(goal, float), other.uniform(-2, 2, w.goal_trait.shape)
    if goal.ndim == 3:
        g[:] = goal
    else:
        g[WHO, D] = goal
    w.goal_trait[:], w.goal_state[:] = .5 * g, .5 * g
    w.harv_disp[:] = other.uniform(-2, 2, N)
    w.rng = Draws(w.rng, zero)
    return w


def near(got, want, tol=1e-9):
    assert np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol), (got, want)


def logit(p):
    return np.log(p / (1 - p))


def threes():
    """The six cases in threes, each learner of WHO with another one."""
    for at in range(6):
        yield [(at + i) % 6 for i in range(3)]


def effort():
    def tau(goal):
        return W.effort(planted(goal, zero=True), WHO, D)
    #               none; .3 x .2; .3 x .1; .3 x -.05; .3 x -.15; mixture .3 (.1 - .1 - .1 - .225)
    add = np.array([0, .06, .03, -.015, -.045, -.0975])
    for c in threes():
        near(tau(CASES[c]) - tau(NONE), add[c])


def day(goal):
    """One school day: the skip logits, the questions they are drawn for and the optional rates, a row per taught subject."""
    w = planted(goal)
    n, d = ALL[:, None], np.arange(W.N_DOMAINS)
    w.value[:] = np.where((n + d) % 2 == 1, 1.5, .5)                     # SD .5: 3 and 1 SDs above 0; z +1 and -1
    w.state[:], w.pi[:] = np.where(ALL // 2 % 2, .75, .25), np.where(ALL // 6, .75, .25)   # z +1 and -1
    w.afford[:], w.app_state[:] = 1, 0
    w.app_trait[:] = np.where(d % 2, 1.098612288668110, 0)               # belonging 3 / 4 in odd subjects, else 1 / 2
    w.yesterday_acc[:] = np.where((n + d) % 3 == 0, .5, .9)
    r = w.rng
    W.school_day(w)
    assert len(r.binom) == len(r.poiss) == len(TAUGHT)
    return logit(np.array([p for _, p in r.binom])), np.array([k for k, _ in r.binom]), np.array(r.poiss)


def by_subject(x):
    """A learners x subjects table as day() gives it: a row per taught subject."""
    return x[:, TAUGHT].T


NO_GOALS = np.zeros((N, W.N_DOMAINS, 4))


def skip():
    base, asked, _ = day(NO_GOALS)
    for row, d in enumerate(TAUGHT):
        for i in ALL:
            ups = (i + d) % 2 + i // 2 % 2 + i // 6                      # how many of value, day state and pi are high
            # -5.36, - .8 x .25 where belonging is 3 / 4, - .15 x 1 or 3, and 2 / 1.7320508 for each low one, minus it for each high one
            want = -5.36 - .2 * (d % 2) - (.45 if (i + d) % 2 else .15) + (3.464101615, 1.154700538, -1.154700538, -3.464101615)[ups]
            near(base[row, i], want, 1e-7)
            assert asked[row, i] == (4 if (i + d) % 3 == 0 else 2), "two questions, four after a day under .55"
    #               none; .3 x -.5; performance none; .3 x .53; .3 x .8; mixture .3 (1.2 + 1.06 - .25)
    add = np.array([0, -.15, 0, .159, .24, .603])
    near(day(CASES[TURN])[0] - base, by_subject(add[TURN]))


def optional():
    base = day(NO_GOALS)[2]
    # .6 pi + .3 = .45 or .75, times e^(.12 x 1) = 1.127496852 or e^(.12 x 3) = 1.433329415 for value
    high = (ALL[:, None] + np.arange(W.N_DOMAINS)) % 2 == 1
    near(base, by_subject(np.where(ALL // 6, .75, .45)[:, None] * np.where(high, 1.433329415, 1.127496852)), 1e-8)
    #                 none; e^(.3 x .4) = e^.12; 1; 1; e^-.12; mixture .12 (.5 - 1.5) = -.12
    ratio = np.array([1, 1.127496852, 1, 1, .886920437, .886920437])
    near(day(CASES[TURN])[2] / base, by_subject(ratio[TURN]), 1e-8)


def tries(goal, lean=0.0, share=.99, idx=WHO, support=None):
    """One attempt each on the subject's first component: the chances of a careless and of a harvesting try, and what happened."""
    w = planted(goal)
    w.harv_disp[WHO] = lean
    k = W.comp(D, 0)
    w.theta[:, k] = share * w.limit()[:, k]
    before = w.theta[idx, k].copy()
    Uniform.seen = []
    y = W.attempt(w, idx, D, np.full(len(idx), k), np.full(len(idx), -1), support=support)
    got = {name: [p for line, p in Uniform.seen if line.startswith(name + " =")] for name in ("careless", "harvest")}
    assert len(got["careless"]) == len(got["harvest"]) == 1, "attempt no longer draws these on lines of their own"
    return got["careless"][0], got["harvest"][0], y, w.log["behav"][-1], w.theta[idx, k] - before


HELPED = np.where(ALL % 2 == 0, -1, W.HINT)  # every second learner is given a hint from outside


def careless():
    #             .03 whatever the goal, but .03 e^(.3 x .3) = .03 x 1.094174284 for performance; mixture .03 e^-.09 = .03 x .913931185
    p = np.array([.03, .03, .03282522851, .03, .03, .02741793556])
    for c in threes():
        near(tries(CASES[c])[0], p[c], 1e-10)
    W.CARELESS, W.HARV_BASE, W.PROT_BASE, W.GAME_BASE = 5.0, -50.0, -50.0, -50.0
    _, _, y, did, _ = tries(NO_GOALS, idx=ALL, support=HELPED)
    assert (did == np.where(ALL % 2 == 0, 2, 0)).all() and not y[::2].any() and y[1::2].any()
    assert (tries(NO_GOALS, idx=ALL, share=.5)[3] == 0).all()
    W.HARV_BASE = 50.0                                                   # careless comes first: such a try is no harvest and still teaches
    _, _, _, did, gain = tries(NO_GOALS, idx=ALL)
    assert (did == 2).all() and (gain > 0).all()


def harvest():
    #             none; -6 - .3 x .8; -6 + .3 x .6; avoidance none; -6 + .3; mixture -6 + .3 (1.5 - .6 - .4)
    l = np.array([-6, -6.24, -5.82, -6, -5.7, -5.85])
    lean = np.array([.7, 0, -.4])
    for c in threes():
        near(logit(tries(CASES[c], lean)[1]), l[c] + lean)


def outcome():
    W.HARV_BASE, W.CARELESS, W.GAME_BASE, W.HELP_PROP = 50.0, 0.0, -50.0, 0.0
    _, _, y, did, gain = tries(NO_GOALS, idx=ALL, share=.5, support=HELPED)
    assert (did == np.where(ALL % 2 == 0, 3, 0)).all() and not y[::2].any()
    assert (gain[::2] == 0).all() and (gain[1::2] > 0).any()
    assert tries(NO_GOALS, idx=ALL, support=HELPED)[2][1::2].any(), "nobody was right, so being wrong shows nothing"


def weekly():
    """Lasting goals: M .5, P .4, V .3, and A 1 or 0 (class 0), 2 or 0 (class 1). States: .2, .1, -.1, .2. Climates (mastery, performance):
    .5 and -.5 in class 0, 0 and 1 in class 1. Four of each six have worked, two right on 8 of 10 and two on 4 of 10, so z = 1 and -1.
    Identity log(3) / 2 gives a pull of .05 (2 x .75 - .5) = .05, and 0 gives .05 (1 - .5) = .025.
        M  after a bad week .9 (.2 - .08) = .108, whole goal .608;  otherwise .18, whole .68
        V  after a bad week .9 (-.1 + .08) = -.018, whole .282;     otherwise -.09, whole .21
        P  .09, whole .49 whatever the week
        A  .18; whole 1.18 and .18, mean .68, so - and + .025 in class 0; 2.18 and .18, mean 1.18, so - and + .05 in class 1"""
    #         class, bad week, full pull: M, V            the pulls
    states = {(0, 1, 1): (.1026, -.0571),              # .05 x -.108; .05 x -.782
              (0, 1, 0): (.1053, -.03755),             # half those
              (0, 0, 1): (.171, -.1255),               # .05 x -.18; .05 x -.71
              (0, 0, 0): (.1755, -.10775),
              (1, 1, 1): (.0776, .0179),               # .05 x -.608; .05 x .718
              (1, 1, 0): (.0928, -.00005),
              (1, 0, 1): (.146, -.0505),               # .05 x -.68; .05 x .79
              (1, 0, 0): (.163, -.07025)}
    perf = {(0, 1): .0405, (0, 0): .06525, (1, 1): .1155, (1, 0): .10275}   # P: .09 + .05 x -.99, half that; .09 + .05 x .51, half that
    w = W.branch(TWO)
    want = np.zeros((N, W.N_DOMAINS, 4))
    w.goal_trait[:], w.goal_state[:] = (.5, .4, .3, 0), (.2, .1, -.1, .2)
    w.climate[:] = (.5, -.5), (0, 1)
    for c in (0, 1):
        members = np.flatnonzero(w.cls == c)
        assert len(members) == 6
        for rank, i in enumerate(members):
            for d in range(W.N_DOMAINS):
                worked, bad, full, avoids = rank < 4, rank < 4 and (rank + d) % 2, (rank // 2 + d) % 2, (rank < 3) != d % 2
                w.week_n[i, d], w.week_correct[i, d] = (10, 4 if bad else 8) if worked else (0, 0)
                w.ident[i, d] = .549306144334055 if full else 0
                w.goal_trait[i, d, W.WA] = (1, 2)[c] if avoids else 0
                m, v = states[c, int(bad), full]
                want[i, d] = m, perf[c, full], v, ((.155, .205), (.13, .23))[c][not avoids]
    W.weekly_beliefs(w)
    near(w.goal_state, want, 1e-6)                                       # z is 1 / (1 + 5e-6)
    days, rule = [], W.weekly_beliefs
    W.weekly_beliefs = lambda w: (days.append(int(w.day)), rule(w))[1]
    try:
        w = W.branch(WORLD)
        for _ in range(11):
            W.school_day(w)
    finally:
        W.weekly_beliefs = rule
    assert days == [4, 9], days


def spread():
    """A goal in one subject is a general part (variance 1; mastery with work avoidance -.3, with performance .3, performance with work
    avoidance 0) plus a part of its own (variance .25). For x = A + .6 P - .8 M:
        with M:  -.3 + .18 - .8 x 1.25 = -1.12        with A:  1.25 + 0 + .24 = 1.49
        var x:   1.25 (1 + .36 + .64) + 2 (.24 - .144) = 2.692
        var of the logit .09 x 2.692 + 1.5^2 = 2.49228, SD 1.578696; the goal's SD 1.118034
        r with M  .3 x -1.12 / (1.118034 x 1.578696) = -.1904        with A  .3 x 1.49 / 1.765036 = .2533"""
    W.N_LEARNERS = 2000
    r = []
    for seed in range(10):
        w = W.build(seed)
        g = w.goal_trait
        for d in TAUGHT:
            l = W.GOAL_SCALE * (W.HARV_WA * g[:, d, W.WA] + W.HARV_PAP * g[:, d, W.PAP] - W.HARV_MAP * g[:, d, W.MAP]) + w.harv_disp
            r.append([np.corrcoef(l, g[:, d, W.MAP])[0, 1], np.corrcoef(l, g[:, d, W.WA])[0, 1], g[:, d].std(), w.harv_disp.std(),
                      np.corrcoef(g[:, d, W.MAP], g[:, (d + 1) % 4, W.MAP])[0, 1]])
    near(np.mean(r, 0), (-.1904, .2533, 1.1180, 1.5, .8), .02)           # the last: 1 / 1.25, one goal in two subjects


def switch():
    for k, v in clean_switches.SWITCHES["no_goals"]["set"].items():
        setattr(W, k, v)
    a, b = (W.effort(planted(g, zero=True), WHO, D) for g in (NONE, MIX))
    assert np.array_equal(a, b)
    assert all(np.array_equal(a, b) for a, b in zip(day(NO_GOALS), day(CASES[TURN])))
    near(tries(MIX)[0], .03)
    near(logit(tries(MIX)[1]), -6)
    asked = []
    for goal in (NONE, M):
        tries(goal, share=.2)
        asked.append(next(p for line, p in Uniform.seen if line.startswith("ask =")))
    assert (asked[1] > asked[0]).all(), "help-seeking's goal term went too"


CHECKS = (effort, skip, optional, careless, harvest, outcome, weekly, spread, switch)

# ----------------------------------------------------------------------------------------------------------- the faults
GB = "GOAL_SCALE * GOAL_SCALE_GB * "
FAULTS = {
    "the weekly state left out": ("goals", " + w.goal_state[idx, d]", ""),
    "effort: mastery's sign": ("effort", "(0.2 * g[:, MAP]", "(-0.2 * g[:, MAP]"),
    "effort: performance and avoidance swapped": ("effort", "0.1 * g[:, PAP] - 0.15 * g[:, WA] - 0.05 * g[:, PAV]",
                                                  "0.1 * g[:, PAV] - 0.15 * g[:, WA] - 0.05 * g[:, PAP]"),
    "effort: not scaled": ("effort", GB, ""),
    "effort: the switch dropped": ("effort", GB, "GOAL_SCALE * "),
    "skip: not scaled": ("school_day", GB + "(SKIP_WA", "(SKIP_WA"),
    "skip: mastery's sign": ("school_day", "- SKIP_MAP * g[:, MAP]", "+ SKIP_MAP * g[:, MAP]"),
    "skip: avoidance reads performance": ("school_day", "SKIP_PAV * g[:, PAV]", "SKIP_PAV * g[:, PAP]"),
    "skip: belonging's sign": ("school_day", "- BEL_SKIP", "+ BEL_SKIP"),
    "skip: value's term counted in the wrong direction": ("school_day", "skip_logit - V8E2_SKIP", "skip_logit + V8E2_SKIP"),
    "skip: the other causes dropped": ("school_day", "skip_logit = skip_logit + skip_form_terms(w, d, g)", "pass"),
    "optional: work avoidance's sign": ("school_day", "- 0.4 * g[:, WA]", "+ 0.4 * g[:, WA]"),
    "careless: reads mastery": ("_attempt_direct", "CARELESS_PAP * g[:, PAP]", "CARELESS_PAP * g[:, MAP]"),
    "careless: the automatic gate dropped": ("_attempt_direct", "careless = ~on & automated &", "careless = ~on &"),
    "harvest: mastery's sign": ("_attempt_direct", "- HARV_MAP * g[:, MAP]", "+ HARV_MAP * g[:, MAP]"),
    "harvest: work avoidance and performance swapped": ("_attempt_direct", "HARV_WA * g[:, WA]", "HARV_WA * g[:, PAP]"),
    "harvest: not scaled": ("_attempt_direct", GB + "(HARV_WA", "(HARV_WA"),
    "harvest: the scale over the learner's leaning too": ("_attempt_direct", "w.harv_disp[idx] + " + GB + "(HARV_WA",
                                                         GB + "(w.harv_disp[idx] + HARV_WA"),
    "harvest: helped learners too": ("_attempt_direct", "harvest & free", "harvest"),
    "goals read from maths in every subject": ("goals", "w.goal_trait[idx, d] + w.goal_state[idx, d]",
                                              "w.goal_trait[idx, MATHS] + w.goal_state[idx, MATHS]"),
    "effort: another learner's goals": ("effort", "goals(w, idx, d)", "goals(w, idx[::-1], d)"),
    "skip: the day state's sign": ("skip_form_terms", "SKIP_K * (-z(w.state) - z(w.value[:, d]) - z(w.pi))",
                                   "SKIP_K * (z(w.state) - z(w.value[:, d]) - z(w.pi))"),
    "skip: pi dropped": ("skip_form_terms", " - z(w.pi))", ")"),
    "skip: belonging read from maths": ("school_day", "belonging(w)[:, d]", "belonging(w)[:, MATHS]"),
    "skip: a question too many": ("school_day", "w.rng.binomial(base, p_skip)", "w.rng.binomial(base + 1, p_skip)"),
    "optional: value's sign": ("school_day", "opt_logit + (V8E5_OV", "opt_logit - (V8E5_OV"),
    "careless: scored as answered": ("_attempt_direct", "y = y & (behav == 0)", "y = y & (behav != 1) & (behav != 3) & (behav != 4)"),
    "harvest: another learner's leaning": ("_attempt_direct", "w.harv_disp[idx]", "w.harv_disp[::-1][idx]"),
    "harvest: a careless try too": ("_attempt_direct", "harvest = ~on & ~careless & (", "harvest = ("),
    "harvest: teaches": ("_attempt_direct", "guess = guess | on | harvest | protest", "guess = guess | on | protest"),
    "weekly: failure raises mastery": ("weekly_beliefs", "gs[:, :, MAP] -= GOAL_FAIL * fail", "gs[:, :, MAP] += GOAL_FAIL * fail"),
    "weekly: success moves it too": ("weekly_beliefs", "fail = np.maximum(0, -zz)", "fail = -zz"),
    "weekly: only the share lost is kept": ("weekly_beliefs", "gs *= 1 - GOAL_DECAY", "gs *= GOAL_DECAY"),
    "weekly: the lasting goal decays too": ("weekly_beliefs", "total = w.goal_trait + gs", "total = (1 - GOAL_DECAY) * w.goal_trait + gs"),
    "weekly: identity ignored": ("weekly_beliefs", "np.exp(-2 * w.ident)", "np.exp(-2 * 0 * w.ident)"),
    "weekly: the climates swapped": ("weekly_beliefs", "clim[:, None, 0] - total[:, :, MAP]", "clim[:, None, 1] - total[:, :, MAP]"),
    "weekly: the climate of the first class": ("weekly_beliefs", "clim = w.climate[w.cls]", "clim = w.climate[0 * w.cls]"),
    "weekly: work avoidance away from the class": ("weekly_beliefs", "(class_wa[w.cls] - wa)", "(wa - class_wa[w.cls])"),
    "weekly: every class's mean": ("weekly_beliefs", "(class_wa[w.cls] - wa)", "(class_wa.mean(0) - wa)"),
    "weekly: a day early": ("school_day", "if w.day % 5 == 4:", "if w.day % 5 == 3:"),
    "harvest: scored as answered": ("_attempt_direct", "y = y & (behav == 0)", "y = y & (behav != 1)"),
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
    f = out[REAL[fn].__name__]
    TEXT[f.__code__] = src.split("\n")
    return f


TEXT[REAL["_attempt_direct"].__code__] = inspect.getsource(REAL["_attempt_direct"]).split("\n")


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
    assert W.GOAL_CORR.tolist() == [[1, .3, 0, -.3], [.3, 1, .4, 0], [0, .4, 1, .2], [-.3, 0, .2, 1]]


def test_rule():
    for c in CHECKS:
        assert holds(c), f"{c.__name__.upper()} fails"


def test_faults():
    same = {f: variant(f) for f in FUNCS}
    quick = [c for c in CHECKS if c is not spread]
    assert all(holds(c, **same) for c in CHECKS), "the rebuilt functions fail with no fault planted"
    for name, (fn, old, new) in FAULTS.items():
        f = variant(fn, old, new)
        by = [c.__name__.upper() for c in quick if not holds(c, **{fn: f})]
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")


if __name__ == "__main__":
    test_defaults()
    test_rule()
    test_faults()
    print(f"GOAL RULE: PASS (hand-worked effort, skipping, optional practice, careless and harvesting tries, switch; {len(FAULTS)} faults caught)")
