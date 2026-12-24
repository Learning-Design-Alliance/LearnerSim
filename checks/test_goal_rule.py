"""How a learner's four goals move what they do, worked by hand: effort, skipping, optional practice, careless and answer-hunting tries.

THE RULE  goal = the learner's lasting level + this week's state. With s = GOAL_SCALE x GOAL_SCALE_GB = .3, and the goals mastery M,
          performance P, avoidance V and work avoidance A:
              effort             + s (.2 M + .1 P - .15 A - .05 V)
              skipping, logit    SKIP_BASE + s (SKIP_WA A + SKIP_PAV V - SKIP_MAP M) - BEL_SKIP (belonging - .5) - V8E2_SKIP value / SD
                                 - SKIP_K (z of day state + z of value + z of pi) / sqrt 3        (SKIP_FORM 1, the default)
              optional practice  rate x e^(s (.4 M - .4 A))
              careless, chance   CARELESS e^(s CARELESS_PAP P), once the skill is automatic
              harvesting, logit  HARV_BASE + the learner's own leaning + s (HARV_WA A + HARV_PAP P - HARV_MAP M)

The functions run as they are. A chance worked out inside attempt() or school_day() is read where the code compares it with its uniform
draw, or hands it to the binomial or Poisson draw, so no chance is estimated by sampling.

EFFORT    one unit of each goal, and a mixture, held half as a lasting level and half as a weekly state.
SKIP      the whole skip logit at planted inputs, and what each goal adds to it, in every taught subject.
OPTIONAL  the optional rate's ratio to the same learner's with no goals.
CARELESS  the chance for each goal: only performance moves it, and it is not used where the skill is not automatic.
HARVEST   the logit for each goal, a mixture, and with a leaning of .7.
OUTCOME   a learner who harvests is marked as harvesting and scored wrong; one given help from outside does none of these.
SPREAD    the logit's correlation with M is -.190 and with A +.253, by hand from the variances; a built world of 2,000 agrees within .06.
SWITCH    clean_switches' no_goals (GOAL_SCALE_GB 0): each of the five reads the same whatever the goals. Help-seeking keeps its own.
FAULTS    each fault planted in the functions' own source fails at least one of these; the same source with no fault passes all.

Not covered: how goals change from week to week (failure, decay, class climate, the spread of work avoidance), goals in who explains and
in engagement, SKIP_FORM 2, and the size of any constant. The goal terms in asking for help, gaming and stopping belong to other mechanisms.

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
                HARV_MAP=.8, HARV_DISP_SD=1.5, GOAL_DOMAIN_SD=.5, GAME_BASE=-5.5, PROT_BASE=-8.0, HELP_PROP=.5)
FUNCS = ("effort", "school_day", "_attempt_direct", "goals")
REAL = {k: getattr(W, k) for k in (*SETTINGS, *FUNCS, "N_LEARNERS")}
N, D = 12, W.MATHS
ALL = np.arange(N)
NONE = (0, 0, 0, 0)
M, P, V, A = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
MIX = (.5, -1, 2, 1.5)  # mastery, performance, avoidance, work avoidance

W.N_LEARNERS = N
WORLD = W.build(0)
W.lessons(WORLD)  # the memory rule makes its arrays at the first lesson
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
        self.binom.append(np.array(p))
        return self.rng.binomial(n, p)

    def poisson(self, lam):
        self.poiss.append(np.array(lam))
        return self.rng.poisson(lam)

    def __getattr__(self, k):
        return getattr(self.rng, k)


def planted(goal, zero=False):
    w = W.branch(WORLD)
    w.goal_trait[:], w.goal_state[:] = .5 * np.array(goal, float), .5 * np.array(goal, float)
    w.harv_disp[:] = 0
    w.rng = Draws(w.rng, zero)
    return w


def near(got, want, tol=1e-9):
    assert np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol), (got, want)


def logit(p):
    return np.log(p / (1 - p))


def effort():
    def tau(goal):
        return W.effort(planted(goal, zero=True), ALL, D)
    base = tau(NONE)
    #   .3 x .2 = .06, .3 x .1, .3 x -.05, .3 x -.15; mixture .3 (.1 - .1 - .1 - .225) = -.0975
    for goal, add in ((M, .06), (P, .03), (V, -.015), (A, -.045), (MIX, -.0975)):
        near(tau(goal) - base, add)


def day(goal):
    """The skip logits and optional rates of one school day, a row per taught subject."""
    w = planted(goal)
    high = ALL % 2 == 1
    w.value[:] = np.where(high, 1.5, .5)[:, None]                        # SD .5: 3 and 1 SDs above 0; z +1 and -1
    w.state[:], w.pi[:] = .5, .5                                         # no spread: z 0
    w.afford[:], w.app_trait[:], w.app_state[:] = 1.5, 0, 0              # belonging 1.5 x 1/2 = .75
    r = w.rng
    W.school_day(w)
    assert len(r.binom) == len(r.poiss) == len(W.TAUGHT)
    return logit(np.array(r.binom)), np.array(r.poiss)


def skip():
    base, _ = day(NONE)
    # -5.36 - .8 x .25 - .15 x 1 + 2 / 1.7320508 = -4.5552995; -5.36 - .2 - .15 x 3 - 1.1547005 = -7.1647005
    near(base, np.where(ALL % 2 == 1, -7.1647005, -4.5552995), 1e-7)
    #   .3 x -.5 = -.15; performance none; .3 x .53 = .159; .3 x .8 = .24; mixture .3 (1.2 + 1.06 - .25) = .603
    for goal, add in ((M, -.15), (P, 0), (V, .159), (A, .24), (MIX, .603)):
        near(day(goal)[0] - base, add)


def optional():
    _, base = day(NONE)
    assert (base > 0).all()
    #   e^(.3 x .4) = e^.12; e^-.12; mixture .12 (.5 - 1.5) = -.12
    for goal, ratio in ((M, 1.127496852), (P, 1), (V, 1), (A, .886920437), (MIX, .886920437)):
        near(day(goal)[1] / base, ratio, 1e-8)


def tries(goal, lean=0.0, share=.99, **kw):
    """One attempt each on the first component: the chances of a careless and of a harvesting try, and what happened."""
    w = planted(goal)
    w.harv_disp[:] = lean
    k = W.comp(D, 0)
    w.theta[:, k] = share * w.limit()[:, k]
    Uniform.seen = []
    y = W.attempt(w, ALL, D, np.full(N, k), np.full(N, -1), **kw)
    got = {name: [p for line, p in Uniform.seen if line.startswith(name + " =")] for name in ("careless", "harvest")}
    assert len(got["careless"]) == len(got["harvest"]) == 1, "attempt no longer draws these on lines of their own"
    return got["careless"][0], got["harvest"][0], y, w.log["behav"][-1]


def careless():
    #   .03; .03 e^(.3 x .3) = .03 x 1.094174284; mixture .03 e^-.09 = .03 x .913931185
    for goal, p in ((NONE, .03), (M, .03), (P, .03282522851), (V, .03), (A, .03), (MIX, .02741793556)):
        near(tries(goal)[0], p, 1e-10)
    W.CARELESS, W.HARV_BASE, W.PROT_BASE, W.GAME_BASE = 5.0, -50.0, -50.0, -50.0
    free = np.full(N, W.HINT)
    free[::2] = -1
    assert (tries(NONE, support=free)[3] == np.where(ALL % 2 == 0, 2, 0)).all() and (tries(NONE, share=.5)[3] == 0).all()


def harvest():
    #   -6 - .3 x .8 = -6.24; -6 + .3 x .6 = -5.82; avoidance none; -6 + .3 = -5.7; mixture -6 + .3 (1.5 - .6 - .4) = -5.85
    for goal, l in ((NONE, -6), (M, -6.24), (P, -5.82), (V, -6), (A, -5.7), (MIX, -5.85)):
        near(logit(tries(goal)[1]), l)
        near(logit(tries(goal, lean=.7)[1]), l + .7)


def outcome():
    W.HARV_BASE, W.CARELESS, W.GAME_BASE, W.HELP_PROP = 50.0, 0.0, -50.0, 0.0
    free = np.full(N, W.HINT)
    free[::2] = -1
    _, _, y, did = tries(NONE, support=free)
    assert (did == np.where(ALL % 2 == 0, 3, 0)).all() and not y[::2].any() and y[1::2].any()


def spread():
    """A goal in one subject is a general part (variance 1; mastery with work avoidance -.3, with performance .3, performance with work
    avoidance 0) plus a part of its own (variance .25). For x = A + .6 P - .8 M:
        with M:  -.3 + .18 - .8 x 1.25 = -1.12        with A:  1.25 + 0 + .24 = 1.49
        var x:   1.25 (1 + .36 + .64) + 2 (.24 - .144) = 2.692
        var of the logit .09 x 2.692 + 1.5^2 = 2.49228, SD 1.578696; the goal's SD 1.118034
        r with M  .3 x -1.12 / (1.118034 x 1.578696) = -.1904        with A  .3 x 1.49 / 1.765036 = .2533"""
    W.N_LEARNERS = 2000
    w = W.build(0)
    w.rng = Draws(w.rng)
    Uniform.seen = []
    everyone = np.arange(2000)
    r = []
    for d in W.TAUGHT:
        W.attempt(w, everyone, d, np.full(2000, W.comp(d, 0)), np.full(2000, -1))
        l = logit([p for line, p in Uniform.seen if line.startswith("harvest =")][-1])
        r.append([np.corrcoef(l, W.goals(w, everyone, d)[:, g])[0, 1] for g in (W.MAP, W.WA)])
    near(np.mean(r, 0), (-.1904, .2533), .06)


def switch():
    for k, v in clean_switches.SWITCHES["no_goals"]["set"].items():
        setattr(W, k, v)
    a, b = (W.effort(planted(g, zero=True), ALL, D) for g in (NONE, MIX))
    assert np.array_equal(a, b)
    (s0, o0), (s1, o1) = day(NONE), day(MIX)
    assert np.array_equal(s0, s1) and np.array_equal(o0, o1)
    near(tries(MIX)[0], .03)
    near(logit(tries(MIX)[1]), -6)
    asked = []
    for goal in (NONE, M):
        tries(goal, share=.2)
        asked.append(next(p for line, p in Uniform.seen if line.startswith("ask =")))
    assert (asked[1] > asked[0]).all(), "help-seeking's goal term went too"


CHECKS = (effort, skip, optional, careless, harvest, outcome, spread, switch)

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
