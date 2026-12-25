"""The rest of what goals and identity do, worked by hand: the parts the goal and belonging checks leave out, and the two off states of 25 Dec.

world.weekly_beliefs, world.weekly_adolescence, world.peer_weight, world.puberty, world.goal_shock, world.weekly_belonging,
world._explain_draw and the peer branch of world.attempt, world.skip_form_terms, world.effort and world.build.

ADOLESCENCE  the weekly change of goals once adolescence has started. P = sigmoid((age - onset) / P_WIDTH). The pull of the class's work
             avoidance is multiplied by (1 + P) x (1 - RESIST_SLOPE x years past 14); the mastery state falls by FIT_G x the gap
             max(0, AUT_NEED0 + AUT_P P - what the class offers), in the taught subjects only. At 13 and at 16, P 3/4, 1/2 and 0, two classes.
SHOCK        GOAL_SHOCK .2: the week's states are those without it plus .2 (sqrt(.8) x a draw common to the subjects, with the goals'
             correlations, + sqrt(.2) x a draw of the subject's own), on planted draws. With GOAL_SHOCK_SHARE 0, .2 x the subject's own draw.
ENGAGE       engagement = half the mastery goal + half logit(belonging), means over the taught subjects, the goal's weekly state included.
             The rival forms: AE_GOAL_SCALE s gives half (m + s (g - m)), m the cohort's mean; AE_SRC gives m / 2 + AE_SD_REF AE_MAP_W
             (g - m) / SD; AE_PAP adds AE_SD_REF s AE_PAP_W x the performance goal in SDs. With no_goals every learner has m / 2.
EXPLAIN      which able friend explains. As shipped: the friend's mastery goal above 0, and no draw. EXPLAIN_GOAL_SCALE s: with chance
             s (goal above 0) + (1 - s) EXPLAIN_RATE. EXPLAIN_PROB 1: with chance sigmoid(logit(EXPLAIN_RATE) - s EXPLAIN_PAP_W z), z the
             friend's performance goal in SDs of the cohort; the mastery goal is not read. A friend without the component automatic never.
             The goals are those of the question's subject (shown in maths and in science); the draws come from a stream of the world's own seed.
SKIP2        SKIP_FORM 2: the skip logit is the goal-only logit, less belonging's and value's terms, plus
             s SKIP_PAV (2 (V (1 - p) - P p) - V) + SKIP_K (-z of value - z of day state) / sqrt 2, p yesterday's accuracy in the subject.
CLIMATE      the pull of the class climate on M, P and V is GOAL_CLIMATE (2 sigmoid(2 identity) - 1/2) of the distance: identities that
             give -1/2 (away from the climate), 0, 1/2, 1 and 3/2 of GOAL_CLIMATE, by learner and by subject, in two classes.
IDENTITY     effort gains IDC x (identity - the cohort's mean) x (yesterday's share wrong - the cohort's mean) (V8E4, as shipped), and
             IDC x identity x yesterday's share wrong in the older form (V8E4 0). The means are the cohort's when only some learners practise.
CUT          the off states. ABL_GOALS_CUT 1: every able friend explains whatever any goal is, on no draw, unless they pass on a wrong
             idea, and engagement is half logit(belonging). ABL_BELONGING_CUT 1: identity is built at 0 and stays, engagement is half the goal, and the pull is
             GOAL_CLIMATE for every learner whatever the identity array holds.
FAULTS       each fault planted in world.py's source fails at least one of the above; an unchanged copy passes them all.

Chances are tested by planted uniforms a hair on either side of the hand value; nothing is estimated by sampling.
Not covered: AE_INT, AE_EFF and AE_AUT (other mechanisms' rivals), what adolescence does to value and self-concept, GOAL_SHOCK's
spread over many draws (checks/test_goal_shock.py), whether any constant is the right size, and whether learners work this way.

    python3 checks/test_goal_identity_rest.py
"""
import os
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
for p in (MODEL / "lab", MODEL / "emulator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from checks import source_variant  # noqa: E402

SRC = (MODEL / "world.py").read_text()
N, LN3 = 12, 1.09861228867
ALL = np.arange(N)
SETTINGS = dict(N_LEARNERS=N, CLASS_SIZE=6, GOAL_SCALE=.3, GOAL_SCALE_GB=1.0, GOAL_FAIL=.08, GOAL_DECAY=.10, GOAL_CLIMATE=.05, WA_SPREAD=.05,
                GOAL_SHOCK=0.0, GOAL_SHOCK_SHARE=.8, P_WIDTH=.5, RESIST_SLOPE=.15, AUT_NEED0=0.0, AUT_P=1.0, FIT_G=.01, NO_AGE_INPUT=0,
                AE_GOAL_SCALE=1.0, AE_SRC=0, AE_MAP_W=.107, AE_PAP=0, AE_PAP_W=.21, AE_INT=0, AE_EFF=0, AE_AUT=0, AE_SD_REF=.79,
                EXPLAIN_GOAL_SCALE=1.0, EXPLAIN_PROB=0, EXPLAIN_RATE=.516, EXPLAIN_PAP_W=.438, EXPLAIN_LOG=0, EXPLAIN_EACH=0,
                AUTOMATED=.75, ROLE_AUTO_BEHAV=1.0, WHO_KNOWS=0.0, HELP_PROP=.5, PEER_SHARE=.4, RG0=-3.0, V8_ADOL=0, FRAG=0, PRAC_SEL=0,
                SKIP_FORM=1, SKIP_K=2.0, SKIP_BASE=-5.36, SKIP_WA=.8, SKIP_PAV=.53, SKIP_MAP=.5, BEL_SKIP=.8, V8E2=1, V8E2_SKIP=.15,
                IDC=.4, V8E4=1, ABL_GOALS=0, ABL_BELONGING=0, ABL_PEERS=0, ABL_GOALS_CUT=0, ABL_BELONGING_CUT=0, RELATIONAL=True,
                BS_TEACH=.5, BS_PEER=.3, BS_REC=.3, BS_STEREO=.5, RHO_APP=.15, RHO_ID=.03)
KEEP = {}


def near(got, want, tol=1e-9):
    return np.shape(got) == np.shape(want) and bool(np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol))


def world(M):
    """Twelve learners in two classes of six, nothing practised this week."""
    if id(M) not in KEEP:
        KEEP[id(M)] = (M, M.build(0))  # M is kept so that its id stays its own
    w = M.branch(KEEP[id(M)][1])
    M._g9_init(w)  # the memory arrays the first lesson makes
    w.cls = ALL // 6
    w.week_n[:], w.week_correct[:] = 0, 0
    return w


# ------------------------------------------------------------------------------------------------------------ the week
def goals_at(w):
    """Lasting goals M .5, P .4, V .3, A 0 and states .2, .1, -.1, .2: after the decay the states are .18, .09, -.09 and .18, and the
    whole goals .68, .49, .21 and .18."""
    w.goal_trait[:], w.goal_state[:] = (.5, .4, .3, 0), (.2, .1, -.1, .2)


def adolescence(M):
    """Identity ln 3 / 2 gives the full pull .05, to a climate of 0: M .18 - .05 x .68 = .146, P .09 - .05 x .49 = .0655, V -.09 - .05 x .21
    = -.1005. One learner in each class has a lasting work avoidance of 1.2, so the class's mean is .2 above the others and 1 below
    that learner: A = .18 + .05 pw x .2 or .18 - .05 pw x 1, pw the peer weight."""
    M.V8_ADOL = 1  # the release's value rule refuses an adolescent cohort without it; it changes value, not goals
    for cycle, day, age, resist in ((2, 90, 13, 1.0), (3, 270, 16, .7)):  # 8.5 + 2 x 2 + 90 / 180; 8.5 + 6 + 1.5, two years past 14
        w = world(M)
        M.start_adolescence(w, 0)
        w.cycle, w.day = cycle, day
        assert M.age(w) == age
        P = np.array([.75, .5, 0])[ALL % 3]
        w.onset = np.array([age - .5 * LN3, age, age + 50.0])[ALL % 3]  # (age - onset) / .5 = ln 3, 0 and far below
        w.aut_offer = np.array([.5, -.5])
        gap = np.where(ALL < 6, np.array([.25, 0, 0])[ALL % 3], P + .5)  # P - .5 where above it; P + .5
        goals_at(w)
        avoider = np.isin(ALL, (1, 8))
        w.goal_trait[avoider, :, M.WA] = 1.2
        w.climate[:], w.ident[:] = 0, LN3 / 2
        M.weekly_beliefs(w)
        pw = (1 + P) * resist
        want = np.zeros((N, 6, 4))
        want[:, :, M.MAP], want[:, :, M.PAP], want[:, :, M.PAV] = .146, .0655, -.1005
        want[:, :4, M.MAP] -= .01 * gap[:, None]
        want[:, :, M.WA] = np.where(avoider, .18 - .05 * pw, .18 + .01 * pw)[:, None]
        assert near(w.goal_state, want), (age, np.abs(w.goal_state - want).max())


class Planted:
    """A stream that hands out planted normal draws by shape."""

    def __init__(self, *arrays):
        self.by_shape = {a.shape: a for a in arrays}

    def normal(self, size):
        return self.by_shape[tuple(size)].copy()


def shock(M):
    """sqrt(.8) x .2 = .178885438 and sqrt(.2) x .2 = .089442719. A common draw of 1 on mastery alone gives every goal its correlation with
    mastery: 1, .3, 0, -.3. One on the second independent part gives sqrt(.91) = .953939201 to performance, .4 / that = .419313935 to
    avoidance and .09 / that = .094345635 to work avoidance."""
    common, own = np.zeros((N, 4)), np.zeros((N, 6, 4))
    common[0, 0] = common[3, 0] = common[1, 1] = 1
    own[2, 3, M.PAV], own[3, 0, M.MAP] = 1, -2
    want = np.zeros((N, 6, 4))
    want[0] = want[3] = .178885438, .053665631, 0, -.053665631
    want[1] = 0, .170645832, .075009157, .016877060
    want[2, 3, M.PAV] = .089442719
    want[3, 0, M.MAP] -= .178885438  # -2 x .089442719: the two parts cancel
    after = {}
    for size, share in ((0.0, .8), (.2, .8), (.2, 0.0)):
        M.GOAL_SHOCK, M.GOAL_SHOCK_SHARE = size, share
        w = world(M)
        goals_at(w)
        w.goal_rng = Planted(common, own)
        M.weekly_beliefs(w)
        after[size, share] = w.goal_state.copy()
    assert near(after[.2, .8] - after[0.0, .8], want)
    assert near(after[.2, 0.0] - after[0.0, .8], .2 * own)


def climate(M):
    """M .18 + f x .05 x (the class's mastery climate - .68), P .09 + f x .05 x (its performance climate - .49), V -.09 + f x .05 x (that
    - .21), with f = 2 sigmoid(2 identity) - 1/2: identity -ln 3 / 2 gives 2 x 1/4 - 1/2 = 0, 0 gives 1/2, ln 3 / 2 gives 1."""
    f = np.array([-.5, 0, .5, 1, 1.5])[(ALL[:, None] + 2 * np.arange(6)) % 5]  # no two learners and no two subjects alike
    ident = np.array([-99, -LN3 / 2, 0, LN3 / 2, 99])[(ALL[:, None] + 2 * np.arange(6)) % 5]
    clim = np.array([[.5, -.5], [0, 1.0]])
    for cut in (0, 1):
        M.ABL_BELONGING_CUT = cut
        w = world(M)
        goals_at(w)
        w.climate[:], w.ident[:] = clim, ident
        M.weekly_beliefs(w)
        pull = .05 * (np.ones_like(f) if cut else f)
        want = np.zeros((N, 6, 4))
        want[:, :, M.MAP] = .18 + pull * (clim[w.cls, 0][:, None] - .68)
        want[:, :, M.PAP] = .09 + pull * (clim[w.cls, 1][:, None] - .49)
        want[:, :, M.PAV] = -.09 + pull * (clim[w.cls, 1][:, None] - .21)
        want[:, :, M.WA] = .18
        assert near(w.goal_state, want), (cut, np.abs(w.goal_state - want).max())


# ---------------------------------------------------------------------------------------------------------- engagement
class Still:
    def normal(self, scale, size):
        assert (scale, size) == (.5, 4)
        return np.zeros(4)


LOGIT = .405465108108  # ln 1.5: belonging .6; belonging .4 has the opposite


def four(M, belong=False):
    """Four learners whose mastery goals over the four taught subjects average .6, -.2, 0 and .6: mean m = .25, SD .357071421. Their
    performance goals are 1, -1, 1 and -1: mean 0, SD 1. Nothing moves the appraisal. belong: belonging .6, .6, .4 and .6."""
    M.N_LEARNERS = 4
    trait, state = np.zeros((4, 6, 4)), np.zeros((4, 6, 4))
    trait[0, :4, M.MAP] = 1.0, .6, .2, -.2     # mean .4, and a state of .8 in one subject adds .2
    state[0, 1, M.MAP] = .8
    trait[1, :, M.MAP] = -.2
    trait[2, :, M.MAP], state[2, :, M.MAP] = .5, -.5
    trait[3, :, M.MAP] = .6
    trait[:, :, M.PAP], state[:, :, M.PAP] = np.array([3, -3, 0, 0])[:, None], np.array([-2, 2, 1, -1])[:, None]
    trait[:, 4:], state[:, 4:] = 50, -20        # the two subjects that are not taught are not read
    app = np.zeros((4, 6))
    if belong:
        app[:, :4], app[2, :4], app[:, 4:] = LN3, 0, 5.0  # .8 x 3/4, and .8 x 1/2 for the third
    return SimpleNamespace(
        cls=np.array([0, 0, 1, 1]), afford=np.full(2, .8 if belong else 1.0), friends=np.full((4, 12), 9), help_given=np.zeros((4, 6)),
        help_recv=np.zeros((4, 6)), help_given_year=np.zeros((4, 6)), help_recv_year=np.zeros((4, 6)), tsup=np.zeros(4),
        warmth=np.zeros(2), ae=np.zeros(4), stereo=np.zeros((4, 6), bool), app_trait=app, app_state=np.zeros((4, 6)),
        ident=np.full((4, 6), .3), goal_trait=trait, goal_state=state, rng=Still(), weekly_ae=[])


def engaged(M, belong=False, **const):
    for k, v in const.items():
        setattr(M, k, v)
    w = four(M, belong)
    M.weekly_belonging(w, np.zeros((4, 6)))
    for k in const:
        setattr(M, k, SETTINGS[k])
    return w.ae


BEL = np.array([1, 1, -1, 1]) * LOGIT / 2
PAP = np.array([1, -1, 1, -1]) * .1659          # .79 x .21 for each SD of the performance goal


def engage(M):
    half = np.array([.3, -.1, 0, .3])
    assert near(engaged(M), half)
    assert near(engaged(M, belong=True), half + BEL)
    scaled = np.array([.2125, .0125, .0625, .2125])                    # .125 + .25 (g - .25)
    assert near(engaged(M, AE_GOAL_SCALE=.5), scaled)
    assert near(engaged(M, GOAL_SCALE_GB=0.0), [.125] * 4)             # no_goals: half the cohort's mean
    #  .79 x .107 / .357071421 = .236731351 for each unit of the goal:  .125 + .236731351 x (.35, -.45, -.25, .35)
    assert near(engaged(M, AE_SRC=1), [.207855973, .018470892, .065817162, .207855973])
    assert near(engaged(M, AE_PAP=1), half + PAP)
    assert near(engaged(M, AE_PAP=1, AE_GOAL_SCALE=.5), scaled + PAP / 2)


# ----------------------------------------------------------------------------------------------------------- explaining
class Same(np.random.Generator):
    """Every call for one uniform per learner returns the same planted ones; every other draw is numpy's."""
    u = None

    def random(self, size=None, *a, **k):
        return self.u.copy() if size == len(self.u) else super().random(size, *a, **k)


class Own:
    """The stream who explains draws from: it hands out the planted uniforms and counts the calls."""

    def __init__(self, u):
        self.u, self.calls = np.array(u, float), 0

    def random(self, n):
        self.calls += 1
        assert n == len(self.u)
        return self.u.copy()


ASKERS, FRIENDS = np.arange(6), np.arange(6, 12)


def asked(M, u, d=None, trap=False, **const):
    """Six learners each ask their one friend about the first maths component. Friends 6 to 10 have it automatic (.8 of the limit), friend
    11 has not (.7). Mastery goals: +.3 for friends 6, 7, 10 and 11, -.3 for 8 and 9, each as a lasting part and a state of opposite
    sign; every asker has the opposite of their friend's. Performance goals are 3 and -1 by turns over the cohort: mean 1, SD 2.
    d: another subject in place of maths, whose goals then say the opposite. trap: friends 6 and 8 hold the item's wrong idea and pass it on.
    Returns who explained, and how many times the stream of its own was drawn from."""
    for k, v in dict(HELP_PROP=1e9, PEER_SHARE=1.0, RG0=-50.0, **const).items():
        setattr(M, k, v)
    judged, M.judged = M.judged, lambda w_, i, d, p: np.zeros(len(i))  # everyone thinks they will fail, and asks
    try:
        w = world(M)
        d = M.MATHS if d is None else d
        k = M.comp(d, 0)
        w.friends[:] = -1
        w.friends[ASKERS, 0] = FRIENDS
        w.theta[:, k] = .5 * w.limit()[:, k]
        w.theta[FRIENDS, k] = np.array([.8, .8, .8, .8, .8, .7]) * w.limit()[FRIENDS, k]
        w.goal_trait[:], w.goal_state[:] = 0, 0
        if d != M.MATHS:
            w.goal_trait[FRIENDS, M.MATHS, M.MAP] = -np.array([.3, .3, -.3, -.3, .3, .3])
            w.goal_trait[:, M.MATHS, M.PAP] = np.where(ALL % 2 == 0, -7, 5)
        mastery = np.array([.3, .3, -.3, -.3, .3, .3])
        for who, sign in ((FRIENDS, 1), (ASKERS, -1)):
            w.goal_trait[who, d, M.MAP], w.goal_state[who, d, M.MAP] = -.2 * sign * mastery / .3, .5 * sign * mastery / .3
        w.goal_trait[:, d, M.PAP], w.goal_state[:, d, M.PAP] = np.where(ALL % 2 == 0, 4, -2), np.where(ALL % 2 == 0, -1, 1)
        w.game_disp[:], w.harv_disp[:] = -99, -99
        w.item_trap[:] = trap
        w.readout_u[:] = 1.0
        if trap:
            w.prim_of = np.where(np.arange(len(w.prim_of)) == k, 0, w.prim_of)  # a wrong idea about this component
            w.prim[:] = 0.0
            w.prim[[6, 8]], w.readout_u[[6, 8]] = .5, 0.0
        w.day = M.SUMMER_AT
        w.rng = Same(np.random.PCG64(1))
        w.rng.u = np.full(6, .5)
        w._explain_rng = own = Own(u)
        M.attempt(w, ASKERS, d, np.full(6, k), np.full(6, -1), tau=np.zeros(6))
        assert (w.log["ask"][-1] == 2).all(), "a request did not reach a friend"
        return (w.log["help"][-1] == 1).tolist(), own.calls  # an explanation is logged as a hint; an answer handed over is not
    finally:
        M.judged = judged
        for k in ("HELP_PROP", "PEER_SHARE", "RG0", *const):
            setattr(M, k, SETTINGS[k])


T, F = True, False


def explain(M):
    assert asked(M, [0] * 6) == ([T, T, F, F, T, F], 0)                                    # as shipped: the goal decides, on no draw
    # s .5: .5 + .5 x .516 = .758 with a mastery goal above 0, .258 without
    assert asked(M, [.757, .759, .257, .259, 0, 0], EXPLAIN_GOAL_SCALE=.5) == ([T, F, T, F, T, F], 1)
    assert asked(M, [.515, .517, .515, .517, .5, 0], GOAL_SCALE_GB=0.0) == ([T, F, T, F, T, F], 1)   # no_goals: .516 whatever the goal
    # logit(.516) = ln (.516 / .484) = .064021859; less .438 for a friend one SD above: sigmoid(-.373978141) = .407580113;
    # plus .438 for one an SD below: sigmoid(.502021859) = .622934358. Friends 6, 8 and 10 are above, 7, 9 and 11 below
    assert asked(M, [.4075, .6230, .4077, .6228, .4075, 0], EXPLAIN_PROB=1) == ([T, F, F, T, T, F], 1)
    # at s .5 the step is .219: sigmoid(-.154978141) = .461332827 and sigmoid(.283021859) = .570286917
    assert asked(M, [.4612, .5704, .4614, .5702, .4612, 0], EXPLAIN_PROB=1, EXPLAIN_GOAL_SCALE=.5) == ([T, F, F, T, T, F], 1)
    assert asked(M, [0] * 6, d=M.SCIENCE) == ([T, T, F, F, T, F], 0)                       # the subject's own goals, not those in maths
    assert asked(M, [.4075, .6230, .4077, .6228, .4075, 0], d=M.SCIENCE, EXPLAIN_PROB=1) == ([T, F, F, T, T, F], 1)
    w = world(M)
    w.seed = 3
    M._explain_draw(w, FRIENDS, M.MATHS, np.ones(6, bool), M.goals(w, FRIENDS, M.MATHS), .5)
    want = np.random.default_rng([3, 7412])
    want.random(6)
    assert w._explain_rng.bit_generator.state == want.bit_generator.state, "not one uniform a friend from the stream [seed, 7412]"


# ------------------------------------------------------------------------------------------------------------ skipping
class Told(np.random.Generator):
    """numpy's stream; the skipping chances it is asked for are kept."""
    kept = None

    def binomial(self, n, p, size=None):
        self.kept.append(np.array(p))
        return super().binomial(n, p, size)


NONE, MAS, PER, AVO, WAV, MIX = (0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (.5, -1, 2, 1.5)
CASES = np.array([NONE, MAS, PER, AVO, WAV, MIX], float)  # mastery, performance, avoidance, work avoidance
TURN = (ALL[:, None] + 3 * np.arange(6)) % 6               # which case a learner has in a subject


def skip_logit(M, goal):
    """One school day: the logit of skipping, a row a learner and a column a taught subject. Value is 3 or 1 SDs above 0 and so 1 SD
    above or below the cohort's mean; the day state and pi are 1 SD above or below theirs; belonging is 3/4 in odd subjects and 1/2 in
    even ones; yesterday's accuracy is .5 or .9."""
    w = world(M)
    n, d = ALL[:, None], np.arange(6)
    w.goal_trait[:], w.goal_state[:] = .25 * goal, .75 * goal
    w.value[:] = np.where((n + d) % 2 == 1, 1.5, .5)
    w.state[:], w.pi[:] = np.where(ALL // 2 % 2, .75, .25), np.where(ALL // 6, .75, .25)
    w.afford[:], w.app_state[:] = 1, 0
    w.app_trait[:] = np.where(d % 2, LN3, 0)
    w.yesterday_acc[:] = np.where((n + d) % 3 == 0, .5, .9)
    w.rng = Told(np.random.PCG64(1))
    w.rng.kept = []
    M.school_day(w)
    p = np.column_stack(w.rng.kept)
    assert p.shape == (N, 4)
    return np.log(p / (1 - p))


def skip2(M):
    M.SKIP_FORM = 2
    i, d = ALL[:, None], np.arange(4)
    high_v, high_s, p = (i + d) % 2 == 1, (i // 2 % 2 == 1) & (d >= 0), np.where((i + d) % 3 == 0, .5, .9)
    # -5.36, less .8 x .25 where belonging is 3/4, less .15 x 3 or 1 for value, and 2 / 1.414213562 = 1.414213562 for each of value and
    # state that is low, minus it for each that is high
    base = -5.36 - .2 * (d % 2) - np.where(high_v, .45, .15) + 1.414213562 * (2 - 2 * high_v - 2 * high_s)
    got = skip_logit(M, np.zeros((N, 6, 4)))
    assert near(got, base, 1e-7)
    # with s = .3 and s SKIP_PAV = .159, at p .5 and at p .9:
    #   mastery -.15; performance .159 x -2p = -.159, -.2862; avoidance .159 + .159 (1 - 2p) = .159, .0318; work avoidance .24;
    #   the mixture .3 (1.2 + 1.06 - .25) = .603, plus .159 (2 (2 (1 - p) + p) - 2) = .159 (2 - 2p): .762, .6348
    add = np.array([[0, -.15, -.159, .159, .24, .762], [0, -.15, -.2862, .0318, .24, .6348]])
    case = TURN[:, :4]
    assert all((p[case == c] == q).any() for c in (2, 3, 5) for q in (.5, .9)), "a case is met at one accuracy only"
    assert near(skip_logit(M, CASES[TURN]) - got, add[(p == .9).astype(int), case])
    M.GOAL_SCALE_GB = 0.0
    assert near(skip_logit(M, CASES[TURN]), got)  # no_goals: the same whatever the goals


# ------------------------------------------------------------------------------------------------------------- identity
class Quiet:
    """The world's stream with every normal draw 0."""

    def __init__(self, rng):
        self.rng = rng

    def normal(self, *a, **k):
        return np.zeros(k["size"])

    def __getattr__(self, k):
        return getattr(self.rng, k)


def tau(M, ident, who=ALL):
    d = M.SCIENCE
    w = world(M)
    w.ident[:] = 3 * (ALL % 2 == 1)[:, None]  # the other subjects say the opposite, and more
    w.ident[:, d] = ident
    w.yesterday_acc[:] = .2
    w.yesterday_acc[:, d] = np.where(ALL < 6, .9, .5)  # .1 and .5 wrong: mean .3
    w.rng = Quiet(w.rng)
    return M.effort(w, who, d)


def identity(M):
    even, first = ALL % 2 == 0, ALL < 6
    # identity 1 or 0, mean .5: .4 x (+.5 or -.5) x (-.2 or +.2)
    assert near(tau(M, even * 1.0) - tau(M, .5), np.where(even == first, -.04, .04))
    assert near(tau(M, 7.0), tau(M, .5))                                # the same identity for everyone moves nobody
    some = np.array([0, 2, 7])                                          # the first two have identity 1, all three are compared with everyone
    assert near(tau(M, even * 1.0, some) - tau(M, .5, some), [-.04, -.04, -.04])
    M.V8E4 = 0
    assert near(tau(M, even * 1.0) - tau(M, 0.0), np.where(even, np.where(first, .04, .2), 0))  # .4 x 1 x .1 or .5


# ------------------------------------------------------------------------------------------------------- the off states
def cut(M):
    M.ABL_GOALS_CUT = 1
    for const in ({}, dict(GOAL_SCALE_GB=0.0), dict(EXPLAIN_PROB=1), dict(EXPLAIN_GOAL_SCALE=.5), dict(ABL_GOALS=1)):
        assert asked(M, [.999] * 6, **const) == ([T, T, T, T, T, F], 0), const         # every able friend, on no draw
    assert asked(M, [.999] * 6, trap=True) == ([F, T, F, T, T, F], 0)                  # but not one who passes on a wrong idea
    for const in ({}, dict(GOAL_SCALE_GB=0.0), dict(AE_SRC=1), dict(AE_PAP=1), dict(ABL_GOALS=1)):
        assert near(engaged(M, belong=True, **const), BEL), const                      # half logit(belonging) and nothing of the goal
    M.ABL_GOALS_CUT, M.ABL_BELONGING_CUT = 0, 1
    assert near(engaged(M, belong=True), [.3, -.1, 0, .3])                             # half the goal and nothing of belonging
    w = four(M, belong=True)
    M.weekly_belonging(w, np.ones((4, 6)))
    assert (w.ident == .3).all(), "identity moved"
    M.N_LEARNERS = N
    w = M.build(5)
    M.ABL_BELONGING_CUT = 0
    v = M.build(5)
    assert (w.ident == 0).all() and v.ident.std() > .1 and w.app_trait.tobytes() == v.app_trait.tobytes()
    assert w.rng.bit_generator.state == v.rng.bit_generator.state, "the switch moved the build's draws"
    M.ABL_GOALS_CUT = M.ABL_BELONGING_CUT = 1                                          # both together
    assert near(engaged(M, belong=True), [0] * 4)


CHECKS = (adolescence, shock, climate, engage, explain, skip2, identity, cut)

# ------------------------------------------------------------------------------------------------------------- faults
PULL = "pull = GOAL_CLIMATE * (2 / (1 + np.exp(-2 * w.ident)) - 0.5)"
GAP = "gap = np.maximum(0, AUT_NEED0 + AUT_P * puberty(w) - w.aut_offer[w.cls])"
FIT = "w.goal_state[:, T, MAP] -= FIT_G * gap[:, None]"
G_MAP = "g_map = (w.goal_trait + w.goal_state)[:, list(TAUGHT), MAP].mean(1)"
G_TERM = "g_term = 0.5 * m + s_ae * slope * (g_map - m)"
PAP_TERM = "ae_now + AE_SD_REF * s_ae * AE_PAP_W * zs((w.goal_trait + w.goal_state)[:, T, PAP].mean(1))"
MIXED = "p = s * (g_best[:, MAP] > 0) + (1 - s) * EXPLAIN_RATE"
ZP = "zp = (g_best[:, PAP] - pap.mean()) / (pap.std() + 1e-9)"
FORM2 = "s * (2 * (g[:, PAV] * (1 - p) - g[:, PAP] * p) - g[:, PAV]) + SKIP_K * (-z(w.value[:, d]) - z(w.state)) / np.sqrt(2)"
CENTRED = "+ IDC * (ident[idx] - ident.mean()) * (diff[idx] - diff.mean()))"
FAULTS = {
    "the peer weight left out of work avoidance's pull": [("WA_SPREAD * peer_weight(w)[:, None] * ", "WA_SPREAD * ")],
    "the peer weight: puberty not added to 1": [("return (1 + puberty(w)) * max(", "return puberty(w) * max(")],
    "the peer weight: no resistance after 14": [(" * max(0.0, 1 - RESIST_SLOPE * max(0.0, age(w) - 14))", "")],
    "the peer weight: resistance from 13": [("max(0.0, age(w) - 14)", "max(0.0, age(w) - 13)")],
    "puberty: the width left out": [("-(age(w) - w.onset) / P_WIDTH)", "-(age(w) - w.onset))")],
    "puberty: late onset counts as early": [("-(age(w) - w.onset) / P_WIDTH)", "(age(w) - w.onset) / P_WIDTH)")],
    "fit: mastery rises": [(FIT, FIT.replace("-=", "+="))],
    "fit: in every subject": [(FIT, FIT.replace("[:, T, MAP]", "[:, :, MAP]"))],
    "fit: a class that offers more than is needed raises mastery": [(GAP, GAP.replace("np.maximum(0, ", "("))],
    "fit: every class offers what the first does": [(GAP, GAP.replace("w.aut_offer[w.cls]", "w.aut_offer[0 * w.cls]"))],
    "fit: the need does not grow with puberty": [(GAP, GAP.replace(" + AUT_P * puberty(w)", ""))],
    "shock: taken away": [("        gs += goal_shock(w)\n", "        gs -= goal_shock(w)\n")],
    "shock: the share not under a root": [("np.sqrt(GOAL_SHOCK_SHARE) * common[:, None, :]", "GOAL_SHOCK_SHARE * common[:, None, :]")],
    "shock: the common part's goals unrelated": [("common = w.goal_rng.normal(size=(n, g)) @ np.linalg.cholesky(GOAL_CORR).T", "common = w.goal_rng.normal(size=(n, g))")],
    "shock: the correlations applied the wrong way round": [("@ np.linalg.cholesky(GOAL_CORR).T\n    own", "@ np.linalg.cholesky(GOAL_CORR)\n    own")],
    "shock: the subject's own part left out": [(" + np.sqrt(1 - GOAL_SHOCK_SHARE) * own)", ")")],
    "shock: decays in the week it arrives": [("    gs *= 1 - GOAL_DECAY\n", ""), ("        gs += goal_shock(w)\n", "        gs += goal_shock(w)\n    gs *= 1 - GOAL_DECAY\n")],
    "climate: low identity pulls harder": [(PULL, PULL.replace("np.exp(-2 * w.ident)", "np.exp(2 * w.ident)"))],
    "climate: nobody is pushed away": [(PULL, PULL.replace(" - 0.5)", ")"))],
    "climate: identity counted once, not twice": [(PULL, PULL.replace("-2 * w.ident", "-w.ident"))],
    "climate: identity from the next subject": [(PULL, PULL.replace("w.ident)", "np.roll(w.ident, 1, 1))"))],
    "climate: identity of the next learner": [(PULL, PULL.replace("w.ident)", "np.roll(w.ident, 1, 0))"))],
    "climate: the cohort's mean identity": [(PULL, PULL.replace("w.ident)", "w.ident.mean())"))],
    "climate: the off state still reads identity": [("    if ABL_BELONGING_CUT:  # ablation: no identity, so one pull for everyone\n", "    if False:\n")],
    "climate: the off state gives half the pull": [("        pull = GOAL_CLIMATE\n", "        pull = GOAL_CLIMATE * 0.5\n")],
    "engagement: the goal's weekly state left out": [(G_MAP, G_MAP.replace("(w.goal_trait + w.goal_state)", "w.goal_trait"))],
    "engagement: the performance goal read": [(G_MAP, G_MAP.replace("MAP", "PAP"))],
    "engagement: every subject's goal": [(G_MAP, G_MAP.replace("[:, list(TAUGHT), MAP]", "[:, :, MAP]"))],
    "engagement: the goal weighs double": [("ae_now = 0.5 * g_map + 0.5 * bel_ae + w.rng", "ae_now = g_map + 0.5 * bel_ae + w.rng")],
    "engagement: the scaled form loses the mean": [(G_TERM, G_TERM.replace("0.5 * m + ", ""))],
    "engagement: the scale on the mean too": [(G_TERM, "g_term = s_ae * (0.5 * m + slope * (g_map - m))")],
    "engagement: the sourced slope not per SD": [("AE_SD_REF * AE_MAP_W / (g_map.std() + 1e-9)", "AE_SD_REF * AE_MAP_W")],
    "engagement: the sourced slope without the reference SD": [("AE_SD_REF * AE_MAP_W / (g_map.std() + 1e-9)", "AE_MAP_W / (g_map.std() + 1e-9)")],
    "engagement: performance lowers it": [(PAP_TERM, PAP_TERM.replace("ae_now + ", "ae_now - "))],
    "engagement: performance not scaled with the goal": [(PAP_TERM, PAP_TERM.replace("AE_SD_REF * s_ae * ", "AE_SD_REF * "))],
    "engagement: performance not in SDs": [(PAP_TERM, PAP_TERM.replace("zs((w.goal_trait + w.goal_state)[:, T, PAP].mean(1))",
                                                                           "(2 * (w.goal_trait + w.goal_state)[:, T, PAP].mean(1))"))],
    "engagement: the off state keeps the goal": [("    if ABL_GOALS_CUT:  # ablation: no goal term in engagement\n", "    if False:\n")],
    "engagement: the off state keeps the performance goal": [("        s_ae = 0.0\n", "")],
    "engagement: the off state keeps the cohort's mean goal": [("        s_ae = 0.0\n        ae_now = 0.5 * bel_ae + w.rng", "        s_ae = 0.0\n        ae_now = 0.5 * g_map.mean() + 0.5 * bel_ae + w.rng")],
    "engagement: the off state keeps belonging": [("    if ABL_BELONGING_CUT:  # ablation: no belonging term in engagement\n", "    if False:\n")],
    "engagement: the off state keeps the cohort's mean belonging": [("        bel_ae = np.zeros_like(bel_ae)\n", "        bel_ae = np.full_like(bel_ae, bel_ae.mean())\n")],
    "identity: the off state lets it move": [(" and not ABL_BELONGING_CUT:", ":")],
    "identity: the off state builds it as usual": [("    if ABL_BELONGING_CUT:  # ablation: no identity (0 for everyone, never updated)\n", "    if False:\n")],
    "explaining: the shares of goal and rate swapped": [(MIXED, "p = (1 - s) * (g_best[:, MAP] > 0) + s * EXPLAIN_RATE")],
    "explaining: a goal a little below 0 counts": [(MIXED, MIXED.replace("> 0", "> -0.5"))],
    "explaining: the rate not mixed in": [(MIXED, "p = s * (g_best[:, MAP] > 0)")],
    "explaining: performance raises it": [("- s * EXPLAIN_PAP_W * zp", "+ s * EXPLAIN_PAP_W * zp")],
    "explaining: performance not in SDs": [(ZP, "zp = g_best[:, PAP] - pap.mean()")],
    "explaining: performance not from the mean": [(ZP, "zp = g_best[:, PAP] / (pap.std() + 1e-9)")],
    "explaining: performance not scaled with the goal": [("- s * EXPLAIN_PAP_W * zp", "- EXPLAIN_PAP_W * zp")],
    "explaining: a friend who cannot explain may": [("    return elig & (u < p)\n", "    return u < p\n")],
    "explaining: the draw turned": [("    return elig & (u < p)\n", "    return elig & (u > p)\n")],
    "explaining: the asker's goal": [("if ABL_GOALS else best, d)", "if ABL_GOALS else ai, d)")],
    "explaining: as shipped, a draw at the rate": [("(s_ex == 1 and not EXPLAIN_PROB):", "False:")],
    "explaining: the off state keeps the goal": [("            if ABL_GOALS_CUT:  # ablation: no goal decides who explains\n", "            if False:\n")],
    "explaining: the off state lets anyone explain": [("                explains = ~passes & (frac_h > auto_at(ROLE_AUTO_BEHAV))\n            elif", "                explains = ~passes\n            elif")],
    "explaining: the off state lets a friend who passes on a wrong idea explain": [("                explains = ~passes & (frac_h > auto_at(ROLE_AUTO_BEHAV))\n            elif", "                explains = frac_h > auto_at(ROLE_AUTO_BEHAV)\n            elif")],
    "explaining: the friend's goal in maths, whatever the subject": [("if ABL_GOALS else best, d)", "if ABL_GOALS else best, MATHS)")],
    "explaining: performance compared with the cohort's in maths": [("d)[:, PAP]\n        zp", "MATHS)[:, PAP]\n        zp")],
    "explaining: one stream for every world": [("np.random.default_rng([int(w.seed), 7412])", "np.random.default_rng([0, 7412])")],
    "skipping, form 2: avoidance and performance swapped": [(FORM2, FORM2.replace("g[:, PAV] * (1 - p) - g[:, PAP] * p", "g[:, PAP] * (1 - p) - g[:, PAV] * p"))],
    "skipping, form 2: performance raises it": [(FORM2, FORM2.replace("- g[:, PAP] * p", "+ g[:, PAP] * p"))],
    "skipping, form 2: avoidance not taken off again": [(FORM2, FORM2.replace(" - g[:, PAV]) + SKIP_K", ") + SKIP_K"))],
    "skipping, form 2: yesterday's accuracy read from maths": [("        p = w.yesterday_acc[:, d]\n        s = GOAL", "        p = w.yesterday_acc[:, MATHS]\n        s = GOAL")],
    "skipping, form 2: not switched off with the goals": [("s = GOAL_SCALE * GOAL_SCALE_GB * SKIP_PAV", "s = GOAL_SCALE * SKIP_PAV")],
    "skipping, form 2: the day state's sign": [(FORM2, FORM2.replace("- z(w.state))", "+ z(w.state))"))],
    "skipping, form 2: pi kept": [(FORM2, FORM2.replace("- z(w.state))", "- z(w.state) - z(w.pi))"))],
    "skipping, form 2: over root 3": [(FORM2, FORM2.replace("np.sqrt(2)", "np.sqrt(3)"))],
    "effort: identity not from the cohort's mean": [(CENTRED, CENTRED.replace("(ident[idx] - ident.mean())", "ident[idx]"))],
    "effort: difficulty not from the cohort's mean": [(CENTRED, CENTRED.replace("(diff[idx] - diff.mean())", "diff[idx]"))],
    "effort: identity from the mean of those practising": [(CENTRED, CENTRED.replace("ident.mean()", "ident[idx].mean()"))],
    "effort: difficulty from the mean of those practising": [(CENTRED, CENTRED.replace("diff.mean()", "diff[idx].mean()"))],
    "effort: the identity term's sign turned": [(CENTRED, CENTRED.replace("+ IDC", "- IDC"))],
    "effort: identity from maths": [("ident, diff = w.ident[:, d], 1 - w.yesterday_acc[:, d]", "ident, diff = w.ident[:, MATHS], 1 - w.yesterday_acc[:, d]")],
    "effort: yesterday's share right": [("ident, diff = w.ident[:, d], 1 - w.yesterday_acc[:, d]", "ident, diff = w.ident[:, d], w.yesterday_acc[:, d]")],
    "effort: the older form reads another learner": [("+ IDC * w.ident[idx, d] * (1 - w.yesterday_acc[idx, d]) - w.helpless[idx, d]",
                                                      "+ IDC * w.ident[idx[::-1], d] * (1 - w.yesterday_acc[idx, d]) - w.helpless[idx, d]")],
}


def holds(check, M):
    saved = {k: getattr(M, k) for k in SETTINGS}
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


def test_defaults():
    """The settings the cases are worked at are the ones that ship."""
    assert {k: getattr(W, k) for k in SETTINGS if k not in ("N_LEARNERS", "CLASS_SIZE")} == {k: v for k, v in SETTINGS.items()
                                                                                             if k not in ("N_LEARNERS", "CLASS_SIZE")}
    assert W.GOAL_CORR.tolist() == [[1, .3, 0, -.3], [.3, 1, .4, 0], [0, .4, 1, .2], [-.3, 0, .2, 1]]
    assert list(W.TAUGHT) == [0, 1, 2, 3]


def test_rules():
    for c in CHECKS:
        assert holds(c, W), f"{c.__name__.upper()} fails"
    import clean_switches
    assert clean_switches.SWITCHES["no_goal_reads"]["set"] == dict(GOAL_SCALE_GB=0.0, ABL_GOALS_CUT=1)
    assert clean_switches.SWITCHES["no_belonging_reads"]["set"]["ABL_BELONGING_CUT"] == 1


def test_faults():
    for name, edits in FAULTS.items():
        M = source_variant("world", tuple(edits), "rest")
        by = [c.__name__.upper() for c in CHECKS if not holds(c, M)]
        KEEP.clear()
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")
    M = source_variant("world", (), "rest")
    assert all(holds(c, M) for c in CHECKS), "an unchanged copy of world.py fails"


if __name__ == "__main__":
    test_defaults()
    test_rules()
    test_faults()
    print(f"GOALS AND IDENTITY, THE REST: PASS ({', '.join(c.__name__.upper() for c in CHECKS)}; {len(FAULTS)} faults, each caught)")
