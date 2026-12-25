"""Taking one kind of problem for a similar one, worked by hand: how likely it is, and when the learner gets better at telling them apart.

world.attempt (practice), world.test_score (tests), world.build (the similarities) and world.d2_dissim, d2_eta and d2_eta_grid, in the
release form IL_D1 1, IL_D2 1.

THE RULE  Components next to each other in a subject make a pair, with a similarity s in [0, D1_SIM_MAX] and, for each learner, a
          discrimination d that starts at 0. An item that does not announce its component is taken for a neighbour with chance
              P = 1 - (1 - s_l sigmoid(D1_C0 - d_l)) (1 - s_r sigmoid(D1_C0 - d_r)),   l and r the pairs on its two sides,
          and then nothing the learner knows helps. d grows by D1_G, or by D1_G (1 + DISC_ERR) when the item was mistaken, on both
          pairs, and only when the learner's attempt just before, on the same day, was on another component.

MISTAKE   s .6 and .8, d 0 and ln 3: the pairs give .3 and .2, so P = 1 - .7 x .8 = .44. Then a component at the start of the subject, one
          at the end of what may be chosen, and D1_C0 at ln 3. A mistaken constructed answer is wrong, and a mistaken multiple-choice answer is a guess among four.
ON_TEST   the same chances on a test of three neighbouring components, where a neighbour that is not on the test cannot be chosen, at
          D1_C0 0 and ln 3.
GROW      .092 after another component, .276 when mistaken. None after the same component, on the day's first attempt, after a task that
          combines components, on an announced item, on an answer handed over, on a rapid guess, on a gamed attempt, or without learning.
RUN       A A B B A in one day: only the first B and the last A grow. The next day starts again. A test changes nothing.
DRAW      similarities scale with D1_SIM_MAX and do not depend on SIM_MAX; no pair crosses from one subject to the next.
OFF       SIM_MAX 0 (the no_discrimination arm): every similarity is 0 and no item is mistaken.

THE SECOND RULE (IL_D2, sequential attention)  Each learner has, for each component, a commonality r that starts at 0. It moves D2_G of
          the way to 1 on every attempt at the component whose previous attempt that day was on the same component, and never falls.
          Answers on the component gain D2_B x r x (1 - s / the top of the similarity scale) logits, s the larger of the similarities
          of its two pairs: practice in a run helps most where the neighbours are unlike.
COMMON    0, .1, .19, .271 over a run of four; .5 becomes .55. None after another component, on the day's first attempt, after or on a
          task that combines components, or without learning. It grows whatever the attempt was like: announced, handed over, guessed
          or gamed. Only that learner's r for that component moves. Forgetting and a test leave it as it is.
BOTH      A A B B A in one day: r grows on the second A and the second B, discrimination on the first B and the last A, never both.
UNLIKE    1 - s: pairs .6 and .8 give .2; the first component of a subject has one pair; the last has none on its right, whatever is
          stored there; with D1_SIM_MAX 2 the same pairs give 1 - .8 / 2 = .6.
GAIN      on an announced item, r and the pairs chosen so that the gain is .05, .1 or .15 logits: the chance of a right answer (found
          as the code compares it with its draw) is the chance at r 0 with that much added to the answer's logit (ATT_ETA0, and C4_ETA0 for the
          diagnostic reading of the same answer). Another learner's r,
          another component's r and a task that combines components change nothing; nor does any r at IL_D2 0.
GAIN_TEST the same on a test: .05 logits on every question equals the test with every question .05 easier, cell by cell; one learner's
          r moves that learner's row only.
FAULTS    each fault planted in world.py's source fails at least one of the above; an unchanged copy passes them all.

Not covered: the forms IL_D1 0, R101 and R231; r at the start of a new two-grade cycle (new_cycle sets d to 0 and, as the code
reads, leaves r; not run here); and whether D1_G, D2_G, D2_B or either rule is right about learners. Neither d nor r fades with
time, and no check here says it should or should not.

    python3 checks/test_discrimination_rule.py
"""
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
from checks import source_variant  # noqa: E402

SRC = (MODEL / "world.py").read_text()
N, LN3 = 30, 1.09861228867
SETTINGS = dict(N_LEARNERS=N, IL_D1=1, IL_D2=1, R101=0, R231=0, D1_C0=0.0, D1_G=.092, DISC_ERR=2.0, D1_SIM_MAX=1.0, SIM_MAX=.6,
                D2_G=.1, D2_B=.5, ATT_ETA0=3.40044, ATT_ETA0_OBS=0, C4S_DIAG=1, C4_ETA0=1.34405, OBS_2PL=0,
                GUESS_NO_RETRIEVAL=1, PRAC_SEL=0)
HANDED = W.ANSWER_AI
KEEP = {}


class Same(np.random.Generator):
    """Every call for uniforms of this shape returns the same planted ones; every other draw is numpy's."""
    u = None

    def random(self, size=None, *a, **k):
        return self.u.copy() if size in (len(self.u), self.u.shape) else super().random(size, *a, **k)


def stream(u):
    g = Same(np.random.PCG64(1))
    g.u = np.array(u, float)
    return g


def world(M, left=.6, right=.8, d_left=0.0, d_right=LN3):
    """Able learners on plain items; the pairs (1, 2) and (2, 3) of the first subject as given, every other similarity 0."""
    if id(M) not in KEEP:
        KEEP[id(M)] = (M, M.build(0))
    w = M.branch(KEEP[id(M)][1])
    M._g9_init(w)  # the memory arrays the first lesson makes
    for _ in range(2):  # twice, because a component's limit depends on the others
        w.theta[:] = .97 * w.limit()
    w.item_trap[:], w.item_dist[:], w.span[:] = False, 0.0, 1.0
    w.sim[:], w.discrim[:] = 0.0, 0.0
    w.sim[1], w.sim[2] = left, right
    w.discrim[:, 1], w.discrim[:, 2] = d_left, d_right
    w.day = 6 * M.DAYS_PER_COMP  # the seventh component is being taught, so the first few are not announced
    return w


def after(M, w, k, days_ago=0):
    """The learners' last attempt was on component k (-1: a task that combines components), this many days ago."""
    w.il_prev_k[:], w.il_prev_cal[:] = k, M.calendar(w.day) - days_ago


def one(M, w, k, u, **kw):
    """One constructed answer each on component k with these uniforms."""
    n = len(u)
    w.rng = stream(u)
    kw = dict(k_short=np.full(n, k), e_comp=np.full(n, -1), tau=np.zeros(n), help_ok=False, fmt="cr", sel_hi=7) | kw
    return M.attempt(w, np.arange(n), M.MATHS, **kw)


def near(got, want, tol=1e-9):
    return bool(np.all(np.abs(np.asarray(got) - np.asarray(want)) <= tol))


# ------------------------------------------------------------------------------------------------------ worked by hand
def mistake(M):
    #  world, component, last that may be chosen, D1_C0, P
    cases = [({}, 2, 7, 0, .44),                              # .6 x 1/2 = .3 and .8 x 1/4 = .2: 1 - .7 x .8
             ({}, 1, 7, 0, .30),                              # the pair (0, 1) has similarity 0
             ({}, 3, 7, 0, .20),
             ({}, 2, 2, 0, .30),                              # nothing after component 2 may be chosen
             (dict(d_left=LN3, d_right=0.0), 2, 7, 0, .49),   # .6 x 1/4 = .15 and .8 x 1/2 = .4: 1 - .85 x .6
             ({}, 2, 7, LN3, .67)]                            # .6 x 3/4 = .45 and .8 x 1/2 = .4: 1 - .55 x .6
    for at, k, hi, c0, p in cases:
        M.D1_C0 = c0
        w = world(M, **at)
        after(M, w, 5)
        d0 = w.discrim.copy()
        y = one(M, w, k, [0, p - 1e-6, p + 1e-6, .8], sel_hi=hi)
        assert y.tolist() == [False, False, True, True], (at, k, hi, c0, y)
        grew = (w.discrim - d0)[:4].max(1)
        assert near(grew, [.276, .276, .092, .092]), (at, k, hi, c0, grew)
    M.D1_C0 = 0.0
    w = world(M)
    w.sim[0], w.sim[1] = .8, 0.0  # the first component of the subject has a pair on its right only: .8 / 2
    after(M, w, 5)
    assert one(M, w, 0, [.399999, .400001]).tolist() == [False, True]
    w = world(M)
    w.sim[7] = 1.0                # the subject's last component: no pair on its right, whatever is stored there
    after(M, w, 5)
    assert one(M, w, 7, [.000001, .5]).all()
    w = world(M)                  # multiple choice: mistaken below .44, and then right one time in four
    after(M, w, 5)
    assert one(M, w, 2, [.2499, .2501, .4399, .4401], fmt="mc").tolist() == [True, False, False, True]


def on_test(M):
    """Components 1, 2 and 3 on a test. At D1_C0 0, P = .3 (its left neighbour is not on it), .44 and .2; at ln 3, .6 x 3/4 = .45,
    1 - .55 x .6 = .67 and .8 x 1/2 = .4."""
    for c0, p in ((0.0, (.3, .44, .2)), (LN3, (.45, .67, .4))):
        M.D1_C0 = c0
        at_test(M, p)


def at_test(M, p):
    w = world(M)
    w.sim[0] = w.sim[3] = .9  # pairs with components 0 and 4, which are not on the test
    w.f_m[:] = 9.0  # everyone tries: a test answered without effort is a guess
    d0 = w.discrim.copy()
    u = np.tile(sorted([x - 1e-4 for x in p] + [x + 1e-4 for x in p]), (N, 6))
    w.rng = stream(u)
    y, k = M.test_score(w, M.MATHS, n_items=36, comps=[1, 2, 3], fmt="cr", raw=True)
    assert min((k == j).sum() for j in (1, 2, 3)) > 200
    assert (y == (u > np.array([np.nan, *p])[k])).all()
    w.rng = stream(u)
    y, _ = M.test_score(w, M.MATHS, n_items=36, comps=[1, 2, 3], fmt="cr", raw=True, select=False)
    assert y.all(), "an announced item was mistaken"
    assert w.discrim.tobytes() == d0.tobytes(), "a test trained discrimination"


def grow(M):
    #  last attempt, days ago, uniform, keywords, growth
    right, wrong = .5, .1  # P is .44
    n = np.ones(1)
    cases = [(5, 0, right, {}, .092), (5, 0, wrong, {}, .276),        # .092 x (1 + 2)
             (1, 0, right, {}, .092), (1, 0, wrong, {}, .276),
             (2, 0, right, {}, 0), (2, 0, wrong, {}, 0),              # a blocked run
             (5, 1, right, {}, 0), (5, 1, wrong, {}, 0),              # the day's first attempt
             (-1, 0, right, {}, 0),                                   # a task that combines components
             (5, 0, right, dict(cued=n > 0), 0), (5, 0, wrong, dict(cued=n > 0), 0),
             (5, 0, wrong, dict(support=HANDED * n), 0),
             (5, 0, wrong, dict(tau=-9 * n), 0),                      # a rapid guess
             (5, 0, wrong, dict(learn=False), 0)]
    for last, ago, u, kw, want in cases:
        w = world(M)
        after(M, w, last, ago)
        expect = w.discrim.copy()
        expect[0, [1, 2]] += want  # both pairs of component 2, this learner only
        y = one(M, w, 2, [u], **kw)
        assert near(w.discrim, expect), (last, ago, u, kw, w.discrim[0, :4])
        if "cued" in kw:
            assert y[0], "an announced item was mistaken"
        assert w.il_prev_k[0] == (last if "learn" in kw else 2)
    w = world(M)  # gamed: the learner clicks through and pays the choice no attention
    after(M, w, 5)
    w.gaming[:] = 50
    d0 = w.discrim.copy()
    one(M, w, 2, [right], help_ok=True)
    assert w.log["behav"][-1].tolist() == [1] and w.log["guess"][-1].all() and near(w.discrim, d0)
    w = world(M)  # a combined task is kept as -1, so that the item after it does not follow another component
    after(M, w, 5)
    one(M, w, 2, [right], k_short=np.array([-1]), e_comp=np.array([0]))
    assert w.il_prev_k[0] == -1 and w.il_prev_cal[0] == M.calendar(w.day) and near(w.discrim, d0)
    one(M, w, 2, [right])
    assert near(w.discrim, d0)


def run(M):
    w = world(M, d_right=0.0)
    after(M, w, 3, days_ago=1)
    a, b = 2, 1
    seen = []
    for day in range(2):
        for k in (a, a, b, b, a):
            d = w.discrim[0].copy()
            one(M, w, k, [.99 if day else .001])
            seen.append(np.round((w.discrim[0] - d)[:4], 9).tolist())
        w.day += 1
    none = [0, 0, 0, 0]
    assert seen[:5] == [none, none, [.276, .276, 0, 0], none, [0, .276, .276, 0]]
    assert seen[5:] == [none, none, [.092, .092, 0, 0], none, [0, .092, .092, 0]]
    for d, u, right in ((0, .499999, 0), (0, .500001, 1), (.276, .431434, 0), (.276, .431436, 1)):
        w = world(M, left=0.0, right=1.0, d_right=d)  # one mistake later the chance is sigmoid(-.276) = .431435, not .5
        assert one(M, w, 2, [u])[0] == right


def draw(M):
    s = M.build(4).sim
    M.D1_SIM_MAX = .5
    assert near(M.build(4).sim, s / 2)
    M.D1_SIM_MAX, M.SIM_MAX = 1.0, .3
    assert near(M.build(4).sim, s)
    last = np.arange(len(s)) % 8 == 7
    assert (s[last] == 0).all() and (s[~last] > 0).all() and .6 < s.max() <= 1 and .35 < s[~last].mean() < .65
    assert (M.build(4).discrim == 0).all()


def off(M):
    M.SIM_MAX = 0.0
    assert (M.build(4).sim == 0).all()
    w = world(M, left=0.0, right=0.0)
    after(M, w, 5)
    assert one(M, w, 2, [0.0, .3]).all()


# ------------------------------------------------------------------------------------- the second rule (IL_D2), by hand
def common(M):
    a = 2
    w = world(M)
    after(M, w, 3, days_ago=1)
    seen = []
    for _ in range(4):
        one(M, w, a, [.5])
        seen.append(w.d2_r[0, a])
    assert near(seen, [0, .1, .19, .271]) and w.d2_r.sum() == seen[-1], "another learner or component moved"
    n = np.ones(1)
    #  last attempt, days ago, keywords, growth from .5
    cases = [(2, 0, {}, .05), (5, 0, {}, 0), (2, 1, {}, 0), (-1, 0, {}, 0), (2, 0, dict(learn=False), 0),
             (2, 0, dict(k_short=np.array([-1]), e_comp=np.array([0])), 0),          # a task that combines components
             (0, 0, dict(k_short=np.array([-1]), e_comp=np.array([0])), 0),          # the same, after the subject's first component
             (2, 0, dict(cued=n > 0), .05), (2, 0, dict(support=HANDED * n), .05), (2, 0, dict(tau=-9 * n), .05),
             (2, 0, dict(support=W.HINT * n), .05)]
    for last, ago, kw, want in cases:
        w = world(M)
        w.d2_r[:] = .5
        after(M, w, last, ago)
        expect = w.d2_r.copy()
        expect[0, a] += want
        one(M, w, a, [.5], **kw)
        assert near(w.d2_r, expect), (last, ago, kw, w.d2_r[0, :4])
    w = world(M)
    w.day = 3  # the first week of the first year
    after(M, w, a)
    one(M, w, a, [.5])
    assert near(w.d2_r[0, a], .1)
    w = world(M)  # gamed: the learner clicks through, and the run still counts
    after(M, w, a)
    w.gaming[:] = 50
    one(M, w, a, [.5], help_ok=True)
    assert w.log["behav"][-1].tolist() == [1] and near(w.d2_r[0, a], .1) and w.d2_r.sum() == w.d2_r[0, a]
    w.d2_r[:] = np.arange(N)[:, None] / 100
    kept = w.d2_r.tobytes()
    M.decay_to(w, M.calendar(w.day) + 300)
    w.f_m[:] = 9.0
    M.test_score(w, M.MATHS, n_items=12, comps=[1, 2, 3], fmt="cr")
    assert w.d2_r.tobytes() == kept, "forgetting or a test moved commonality"


def both(M):
    w = world(M, d_right=0.0)
    after(M, w, 3, days_ago=1)
    a, b = 2, 1
    seen = []
    for k in (a, a, b, b, a):
        d, r = w.discrim[0].copy(), w.d2_r[0].copy()
        one(M, w, k, [.99])
        seen.append((bool((w.discrim[0] != d).any()), np.round((w.d2_r[0] - r)[:4], 9).tolist()))
    none = [0, 0, 0, 0]
    assert seen == [(False, none), (False, [0, 0, .1, 0]), (True, none), (False, [0, .1, 0, 0]), (True, none)]


def unlike(M):
    w = world(M)
    w.sim[0], w.sim[6], w.sim[7], w.sim[8] = .75, .5, .9, .3  # the pair stored at 7 would join two subjects, and is not one
    #        component:  0 (one pair, .75)  1 (.75, .6)  2 (.6, .8)  3 (.8, 0)  6 (0, .5)  7 (.5, none)  8 (none, .3)
    assert near(M.d2_dissim(w, np.array([0, 1, 2, 3, 6, 7, 8])), [.25, .25, .2, .2, .5, .5, .7])
    M.D1_SIM_MAX = 2.0
    assert near(M.d2_dissim(w, np.array([2, 0])), [.6, .625])
    M.D1_SIM_MAX, M.IL_D1 = 1.0, 0
    assert near(M.d2_dissim(w, np.array([1, 6])), [-.25, 1 / 6])  # the older form's scale tops at SIM_MAX .6: 1 - .75 / .6, 1 - .5 / .6
    M.IL_D1 = 1
    w.d2_r[4, 2], w.d2_r[4, 3], w.d2_r[5, 2] = .5, .9, .7
    assert near(M.d2_eta(w, np.array([4, 4, 5, 6]), np.array([2, 3, 2, 2])), [.05, .09, .07, 0])  # .5 x r x .2
    assert near(M.d2_eta_grid(w, np.array([[2, 3]] * 4 + [[2, 3], [3, 2]] + [[2, 2]] * (N - 6)))[3:7], [[0, 0], [.05, .09], [0, .07], [0, 0]])


class Shown(np.ndarray):
    """Uniform draws that keep what they are compared with."""
    seen: list = []

    def __lt__(self, other):
        Shown.seen.append(np.array(other, float))
        return np.asarray(self) < np.asarray(other)


def chance(M, w, k, **kw):
    """Every chance learner 0's one draw is compared with in an attempt at an announced item on component k: the chance of a right
    answer among them. The draw is .5 each time, so the item is the same one."""
    w.rng = stream([.5])
    w.rng.u = w.rng.u.view(Shown)
    Shown.seen = []
    kw = dict(k_short=np.full(1, k), e_comp=np.full(1, -1), tau=np.zeros(1), help_ok=False, fmt="cr", sel_hi=7, cued=np.ones(1, bool),
              learn=False) | kw
    M.attempt(w, np.arange(1), M.MATHS, **kw)
    return np.concatenate([np.ravel(x) for x in Shown.seen])


def gain(M):
    def at(k, r=0.0, more=0.0, sim=(), who=0, comp=None, **kw):
        w = world(M)
        for j, s in sim:
            w.sim[j] = s
        w.d2_r[who, k if comp is None else comp] = r
        w.theta[0, k] = .4 * w.limit()[0, k]  # not so able that the chance is near 1
        M.ATT_ETA0, M.C4_ETA0 = 3.40044 + more, 1.34405 + more  # the answer's logit, and the same answer read as a diagnostic question
        try:
            return chance(M, w, k, **kw)
        finally:
            M.ATT_ETA0, M.C4_ETA0 = 3.40044, 1.34405

    def same(a, b):
        return a.shape == b.shape and bool((a == b).all())
    plain = at(2)
    moved = np.abs(at(2, more=.05) - plain)
    assert moved.max() > 1e-4, "the chance of a right answer is too near 0 or 1 to show a gain"
    assert near(at(2, r=.5), at(2, more=.05), 1e-10)                                      # .5 x .5 x .2
    assert near(at(1, r=.5), at(1, more=.1), 1e-10)                                       # .5 x .5 x .4
    assert near(at(0, r=.8, sim=[(0, .75)]), at(0, more=.1, sim=[(0, .75)]), 1e-10)       # .5 x .8 x .25
    assert near(at(7, r=.4, sim=[(6, .5), (7, .9)]), at(7, more=.1, sim=[(6, .5), (7, .9)]), 1e-10)   # .5 x .4 x .5
    for kw in (dict(fmt="mc"), dict(cued=None), dict(cued=np.zeros(1, bool)), dict(help_ok=True)):  # multiple choice, not announced, help at hand
        assert np.abs(at(2, more=.05, **kw) - at(2, **kw)).max() > 1e-4 and near(at(2, r=.5, **kw), at(2, more=.05, **kw), 1e-10), kw
    M.D1_SIM_MAX = 2.0
    assert near(at(2, r=.5), at(2, more=.15), 1e-10)                                      # .5 x .5 x .6
    M.D1_SIM_MAX = 1.0
    assert same(at(2, r=.9, who=1), plain) and same(at(2, r=.9, comp=3), plain)
    task = dict(k_short=np.array([-1]), e_comp=np.array([0]))
    w, v = world(M), world(M)
    assert np.abs(at(2, more=.05, **task) - at(2, **task)).max() > 1e-4
    v.d2_r[:] = .9
    assert same(chance(M, w, 2, **task), chance(M, v, 2, **task)), "a task that combines components gained"
    M.IL_D2 = 0
    assert same(at(2, r=.9), at(2))


class Watched(np.random.Generator):
    def random(self, size=None, *a, **k):
        out = super().random(size, *a, **k)
        return out.view(Shown) if np.shape(out) == (N, 36) else out


def gain_test(M):
    def chances(r, offset=0.0, d=M.MATHS, fmt="cr"):
        w = world(M)
        w.f_m[:] = 9.0
        w.d2_r[:] = r
        if d != M.MATHS:  # the same pairs in the other subject
            w.sim[M.comp(d, 1)], w.sim[M.comp(d, 2)] = w.sim[1], w.sim[2]
        w.rng = Watched(np.random.PCG64(1))
        Shown.seen = []
        _, k = M.test_score(w, d, n_items=36, comps=[M.comp(d, j) for j in (1, 2, 3)], fmt=fmt, raw=True, select=False, offset=offset)
        assert len(Shown.seen) == 1, "the test no longer compares one draw a question with its chance"
        return Shown.seen[0], k
    none = np.zeros((N, W.K))
    plain, k = chances(none)
    assert (k == chances(none, -.05)[1]).all() and min((k == j).sum() for j in (1, 2, 3)) > 200
    r = none.copy()
    r[:, 1], r[:, 2], r[:, 3], r[:, 4] = .25, .5, .5, .9      # .5 x .25 x .4 and .5 x .5 x .2: .05 logits on each of the three
    easier = chances(none, -.05)[0]
    assert np.abs(easier - plain).min() > 1e-5 and near(chances(r)[0], easier, 1e-10)
    there = np.roll(r, M.comp(M.SCIENCE, 0), 1)                 # the same in science, and in multiple choice
    for grown, kw in ((there, dict(d=M.SCIENCE)), (r, dict(fmt="mc"))):
        more = chances(none, -.05, **kw)[0]
        assert np.abs(more - chances(none, **kw)[0]).max() > 1e-4 and near(chances(grown, **kw)[0], more, 1e-10), kw
    one_row = none.copy()
    one_row[3] = r[3]
    got = chances(one_row)[0]
    assert near(got[3], easier[3], 1e-10) and (np.delete(got, 3, 0) == np.delete(plain, 3, 0)).all()
    M.IL_D2 = 0
    assert (chances(r)[0] == plain).all()


CHECKS = (mistake, on_test, grow, run, draw, off, common, both, unlike, gain, gain_test)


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
    return source_variant("world", ((SRC[a:b], body),), "disc")


LEFT, RIGHT = "w.sim[kl] / (1 + np.exp(w.discrim[idx, kl] - D1_C0))", "w.sim[k_c] / (1 + np.exp(w.discrim[idx, k_c] - D1_C0))"
T_LEFT = "w.sim[kl] / (1 + np.exp(np.take_along_axis(w.discrim, kl, 1) - D1_C0))"
T_RIGHT = "w.sim[k] / (1 + np.exp(np.take_along_axis(w.discrim, k, 1) - D1_C0))"
INC = "inc = D1_G * (1 + DISC_ERR * confused) * (prev_today & (prev_k >= 0) & (prev_k != k_c))"
EITHER = "< 1 - (1 - p_l) * (1 - p_r)"
RUN_ = "run_ = is_short & prev_today & (prev_k == k_c)"
STEP = "w.d2_r[idx[run_], k_c[run_]] = r0 + D2_G * (1 - r0)"
GROW_L, GROW_R = "np.add.at(w.discrim, (idx[dl], kl[dl]), inc[dl])", "np.add.at(w.discrim, (idx[dr], k_c[dr]), inc[dr])"
FAULTS = {
    "attempt": {
        "the two chances added": [(EITHER, "< p_l + p_r")],
        "both neighbours needed": [(EITHER, "< p_l * p_r")],
        "discrimination raises the chance": [(LEFT, LEFT.replace("np.exp(", "np.exp(-")), (RIGHT, RIGHT.replace("np.exp(", "np.exp(-"))],
        "the threshold's sign turned": [(LEFT, LEFT.replace("- D1_C0", "+ D1_C0"))],
        "the pairs' discrimination swapped": [(LEFT, LEFT.replace("[idx, kl]", "[idx, k_c]")), (RIGHT, RIGHT.replace("[idx, k_c]", "[idx, kl]"))],
        "similarity left out": [(LEFT, LEFT.replace("w.sim[kl]", "1.0"))],
        "a component not yet open is chosen": [("choose_it & (pos < hi)", "choose_it & (pos < PER_DOMAIN - 1)")],
        "a mistaken item answered as usual": [("p = np.where(confused, RSP.floor(mc), p)", "p = p")],
        "a mistaken choice among options always wrong": [("p = np.where(confused, RSP.floor(mc), p)", "p = np.where(confused, 0.0, p)")],
        "grows on a gamed attempt": [("dl, dr = has_l & ~guess, has_r & ~guess", "dl, dr = has_l, has_r")],
        "a combined task kept as a component": [("np.where(is_short, k_c, -1)", "k_c")],
        "a mistake teaches no more": [(INC, INC.replace("(1 + DISC_ERR * confused)", "1"))],
        "DISC_ERR in place of 1 + DISC_ERR": [(INC, INC.replace("(1 + DISC_ERR * confused)", "np.where(confused, DISC_ERR, 1)"))],
        "the bonus on the choices that were right": [(INC, INC.replace("* confused)", "* ~confused)"))],
        "grows in a blocked run": [(INC, INC.replace(" & (prev_k != k_c)", ""))],
        "grows only in a blocked run": [(INC, INC.replace("prev_k != k_c", "prev_k == k_c"))],
        "yesterday's attempt counts": [(INC, INC.replace("prev_today & ", ""))],
        "a combined task counts as another component": [(INC, INC.replace("(prev_k >= 0) & ", ""))],
        "grows on announced items": [("choose_it = is_short & ~np.asarray(cued) &", "choose_it = is_short &")],
        "grows on an answer handed over": [("~np.asarray(cued) & (support != ANSWER_AI)", "~np.asarray(cued)")],
        "grows on a guess": [("(support != ANSWER_AI) & ~guess\n    has_l", "(support != ANSWER_AI)\n    has_l"),
                             ("dl, dr = has_l & ~guess, has_r & ~guess", "dl, dr = has_l, has_r")],
        "grows without learning": [("        elif learn:\n            dl, dr", "        else:\n            dl, dr")],
        "both sides credited to one pair": [(GROW_L, GROW_L.replace("kl[dl]", "k_c[dl]"))],
        "the left pair does not grow": [(GROW_L, "pass")],
        "the right pair does not grow": [(GROW_R, "pass")],
        "the last attempt not kept": [("            w.il_prev_k[idx] = np.where(is_short, k_c, -1)\n", "")],
        "commonality grows after another component": [(RUN_, RUN_.replace("prev_k == k_c", "prev_k != k_c"))],
        "commonality grows on the day's first attempt": [(RUN_, RUN_.replace("prev_today & ", ""))],
        "commonality grows on every attempt": [(RUN_, "run_ = is_short")],
        "commonality: a task that combines components counts": [(RUN_, RUN_.replace("is_short & ", ""))],
        "commonality grows by D2_G each time": [(STEP, STEP.replace("D2_G * (1 - r0)", "D2_G"))],
        "commonality set to D2_G": [(STEP, STEP.replace("r0 + D2_G * (1 - r0)", "D2_G"))],
        "commonality falls": [(STEP, STEP.replace("r0 + D2_G", "r0 - D2_G"))],
        "commonality credited to the component before": [(STEP, STEP.replace("w.d2_r[idx[run_], k_c[run_]] =", "w.d2_r[idx[run_], k_c[run_] - 1] ="))],
        "commonality grows without learning": [("        if IL_D2 and learn:", "        if IL_D2:")],
        "commonality not on a guess": [(RUN_, RUN_.replace("is_short & ", "is_short & ~guess & "))],
        "commonality not on an announced item": [(RUN_, RUN_.replace("is_short & ", "is_short & ~np.asarray(cued) & "))],
        "commonality not after a hint": [(RUN_, RUN_ + " & (support != HINT)")],
        "commonality not in the first year": [(RUN_, RUN_ + " & (w.day >= SUMMER_AT)")],
        "the gain on constructed answers only": [("np.where(is_short, d2_eta(w, idx, k_c), 0.0) if IL_D2", "np.where(is_short & ~mc, d2_eta(w, idx, k_c), 0.0) if IL_D2")],
        "the gain on announced items only": [("np.where(is_short, d2_eta(w, idx, k_c), 0.0) if IL_D2", "np.where(is_short & (cued is not None), d2_eta(w, idx, k_c), 0.0) if IL_D2")],
        "the gain only where no help is at hand": [("np.where(is_short, d2_eta(w, idx, k_c), 0.0) if IL_D2", "np.where(is_short & (not help_ok), d2_eta(w, idx, k_c), 0.0) if IL_D2")],
        "the gain left out of practice": [("            eta = eta + eta_d2\n", "            pass\n")],
        "the gain taken away in practice": [("            eta = eta + eta_d2\n", "            eta = eta - eta_d2\n")],
        "the gain on tasks that combine components": [("np.where(is_short, d2_eta(w, idx, k_c), 0.0) if IL_D2", "d2_eta(w, idx, np.maximum(k_c, 2)) if IL_D2")],
        "the gain outside the chance": [("            eta = eta + eta_d2\n", "            pass\n"),
                                         ("        return RSP.observed(q, mc, fam_f), over, q", "        return RSP.observed(q, mc, fam_f) + (eta_d2 if IL_D2 else 0), over, q")],
    },
    "test_score": {
        "the two chances added": [(EITHER, "< p_l + p_r")],
        "discrimination raises the chance": [(T_LEFT, T_LEFT.replace("np.exp(", "np.exp(-")), (T_RIGHT, T_RIGHT.replace("np.exp(", "np.exp(-"))],
        "the pairs swapped": [(T_LEFT, T_LEFT.replace("w.discrim, kl", "w.discrim, k")), (T_RIGHT, T_RIGHT.replace("w.discrim, k,", "w.discrim, kl,"))],
        "the threshold's sign turned": [(T_LEFT, T_LEFT.replace("- D1_C0", "+ D1_C0"))],
        "the threshold left out": [(T_RIGHT, T_RIGHT.replace(" - D1_C0", ""))],
        "a component not on the test is chosen": [(f"p_l = np.where((pos > 0) & in_pool[kl],\n                           {T_LEFT}", f"p_l = np.where(pos > 0,\n                           {T_LEFT}")],
        "announced items mistaken": [("    if select:\n", "    if True:\n")],
        "a test trains discrimination": [("        confused = w.rng", "        w.discrim += D1_G\n        confused = w.rng")],
        "a test builds commonality": [("        eta = eta + d2_eta_grid(w, k)\n", "        eta = eta + d2_eta_grid(w, k)\n        w.d2_r += D2_G * (1 - w.d2_r)\n")],
        "the gain in tests on constructed answers only": [("    if IL_D2:\n        eta = eta + d2_eta_grid", "    if IL_D2 and fmt == \"cr\":\n        eta = eta + d2_eta_grid")],
        "the gain in tests in maths only": [("    if IL_D2:\n        eta = eta + d2_eta_grid", "    if IL_D2 and d == MATHS:\n        eta = eta + d2_eta_grid")],
        "the gain left out of tests": [("        eta = eta + d2_eta_grid(w, k)\n", "        pass\n")],
        "the gain taken away in tests": [("        eta = eta + d2_eta_grid(w, k)\n", "        eta = eta - d2_eta_grid(w, k)\n")],
        "the gain in tests after the answer's curve": [("        eta = eta + d2_eta_grid(w, k)\n", "        pass\n"),
                                                       ("    lure = (np.random.default_rng(form)", "    q = q + (d2_eta_grid(w, k) if IL_D2 else 0)\n    lure = (np.random.default_rng(form)")],
    },
    "d2_dissim": {
        "the smaller of the two similarities": [("np.maximum(s_l, s_r)", "np.minimum(s_l, s_r)")],
        "the two similarities added": [("np.maximum(s_l, s_r)", "(s_l + s_r)")],
        "similarity not over the top of its scale": [(" / top", "")],
        "the older form on the newer scale": [("top = D1_SIM_MAX if IL_D1 else (R101_SIM_MAX if R101 else SIM_MAX)", "top = D1_SIM_MAX")],
        "likeness, not unlikeness": [("return 1 - np.maximum(s_l, s_r) / top", "return np.maximum(s_l, s_r) / top")],
        "the pair on the left ignored": [("s_l = np.where(pos > 0, w.sim[np.maximum(k - 1, 0)], 0.0)", "s_l = 0.0")],
        "the pair on the right ignored": [("s_r = np.where(pos < PER_DOMAIN - 1, w.sim[np.minimum(k, K - 1)], 0.0)", "s_r = 0.0")],
        "a pair across two subjects, on the right": [("np.where(pos < PER_DOMAIN - 1, w.sim[np.minimum(k, K - 1)], 0.0)", "w.sim[np.minimum(k, K - 1)]")],
        "a pair across two subjects, on the left": [("np.where(pos > 0, w.sim[np.maximum(k - 1, 0)], 0.0)", "w.sim[np.maximum(k - 1, 0)]")],
    },
    "d2_eta": {
        "practice: unlikeness left out": [(" * d2_dissim(w, k)", "")],
        "practice: commonality left out": [("D2_B * w.d2_r[idx, k] * ", "D2_B * ")],
        "practice: D2_B left out": [("return D2_B * ", "return ")],
        "practice: the component before": [("w.d2_r[idx, k]", "w.d2_r[idx, k - 1]")],
    },
    "d2_eta_grid": {
        "tests: unlikeness left out": [(" * d2_dissim(w, k)", "")],
        "tests: D2_B left out": [("return D2_B * ", "return ")],
        "tests: the first learner's commonality": [("np.take_along_axis(w.d2_r, k, 1)", "w.d2_r[0][k]")],
    },
    "decay_to": {
        "commonality fades": [("    if cal <= w.decay_cal:\n        return\n", "    if cal <= w.decay_cal:\n        return\n    w.d2_r *= 0.9\n")],
    },
    "build": {
        "commonality starts above 0": [("w.d2_r = np.zeros((n, K))", "w.d2_r = np.full((n, K), 0.05)")],
        "similarity left on the older scale": [("w.sim = w.sim * (D1_SIM_MAX / SIM_MAX)", "pass")],
        "a pair across two subjects": [("    w.sim[PER_DOMAIN - 1::PER_DOMAIN] = 0.0\n", "")],
    },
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


def test_rules():
    for c in CHECKS:
        assert holds(c, W), f"{c.__name__.upper()} fails"


def test_faults():
    for fn, faults in FAULTS.items():
        for name, edits in faults.items():
            M = planted(fn, *edits)
            by = [c.__name__.upper() for c in CHECKS if not holds(c, M)]
            KEEP.clear()
            assert by, f"nothing catches: {fn}, {name}"
            print(f"  {fn}, {name}: {', '.join(by)}")
    M = planted("attempt")
    assert all(holds(c, M) for c in CHECKS), "an unchanged copy of world.py fails"


if __name__ == "__main__":
    test_rules()
    test_faults()
    print(f"DISCRIMINATION RULE: PASS ({', '.join(c.__name__.upper() for c in CHECKS)}; {sum(map(len, FAULTS.values()))} faults, each caught)")
