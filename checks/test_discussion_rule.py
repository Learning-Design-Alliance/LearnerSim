"""Discussion, worked by hand: the reason a learner can give, which answer a pair ends on, a bare answer met alone, and what is learned.

world.reason, world.discuss_pairs, world.revise and world._discussion_learning. No school day calls them: the harnesses do.

THE RULE  A learner's reason for an answer to a question on one component is worth
              their share of the limit on that component, if the answer is right
              MIS_ARG x the strength of their misconception in the question's wording, if it is wrong and the question is a trap
              0 otherwise.
          Two partners a and b who disagree end on one answer. a takes b's with chance
              sigmoid(SWITCH_K x (b's confidence - a's) + ARG x the pair's mean share x (b's reason - a's reason))
          and otherwise b takes a's. Partners who were both wrong reach the right answer together with chance CO_CONSTRUCT x their mean
          share. A learner who meets a bare answer held with confidence c' takes it with chance
              sigmoid(SWITCH_K x (c' - own confidence) - ARG x own share x own reason).
          Going from wrong to right adds G_PRACTICE x ROLE_GAIN_SOCIAL x (1 - share) to the component and multiplies the misconception
          by 1 - REFUTE x REFUTE_DISC x share (the share before the gain). Going from right to wrong on a trap question moves the
          misconception MIS_PASS of the way to 1. The misconception's other wording follows by SPILL of the change.

REASON    shares .8 and .4 on the same amount known (limits 2 and 4); a wrong answer: 0, or on a trap half the misconception as worded.
PAIRS     four pairs on a plain question, draws on either side of each pair's own chance (.2650274 and .8429045): who takes whose
          answer; a pair that agrees keeps its answer; two who were wrong get it right together below .15 x .4 = .06, and a pair
          that ends wrong after disagreeing does not. Every level and misconception afterwards, by hand.
TRAP      two pairs on a trap question worded the second way: a strong misconception (.8) is a reason worth .4 against .6; one
          confident wrong answer against a better reason (chance .6177479). Taking the wrong answer strengthens the misconception.
BARE      a bare answer: chances .1406381, .7407749 and .5324543 (a trap); an answer that agrees changes nothing.
EDGES     a component's first and last question; two wrong answers on a trap; a level above its limit gains nothing; the three shared
          constants (ROLE_GAIN_SOCIAL, REFUTE_DISC, MIS_PASS_DISC) each at another value; nothing but levels and misconceptions moves.
NO NULL   with SWITCH_K 0 and ARG 0 a pair that disagrees still ends on one answer, a's or b's at even odds: no setting of the
          constants gives "discussion changes no answer". The switch ABL_DISCUSS does.
OFF       ABL_DISCUSS 1: with draws that would move every answer, pairs and a learner who meets a bare answer keep their first
          answers; every planned draw is still made; no level and no misconception changes, also when the learning step is
          called by itself. A bare answer's reply is a copy of the first answers.
OFF RUN   a short whole run (40 learners, half of them fluent; 6 school days; two questions discussed in pairs, one bare answer met
          by all, and the learning step called by itself for twenty learners; 3 more days). ABL_DISCUSS 1 (clean_switches
          no_discussion) equals, byte for byte, the code without discussion: its three draws kept, the first answers returned,
          the learning step empty. Without the draws it does not. At ABL_DISCUSS 0 the run is that of the code before the switch.
          ARG 0, the confidence-only rival, equals the code with the reason terms cut. CO_CONSTRUCT 0 equals
          the code without the joint answer only if its draw is still made. REFUTE_DISC 0 with MIS_PASS_DISC 0 equals the code with
          the misconception lines cut. What a right answer taken adds to the component has no constant of its own.
FAULTS    each fault planted in world.py's source fails at least one of the above; an unchanged copy passes them all.
HARNESS   the harnesses that hold discussions (patterns.py m1_m2_discussion and m3_central, pair_keep.py) with ABL_DISCUSS 1 equal
          those on the code without discussion, in every statistic and every branch's state. No answer changes. Pairs that
          disagree then do not settle, so M3_qw, M1_prevail_ratio, M1_asymmetry and M2_ratio read 0 because nothing is counted, not
          because the right answer won; M1_prevail_share, M3_qw_settled and the keep-right rows are empty (NaN).

Not covered: KNOWN_REF; other seeds and cohort sizes; the size of any constant (all four are judgement); how first answers and confidence arise (answer_short,
judged); the harnesses' pairings (patterns.py, pair_keep.py); the isolation rig; whether children argue like this.

    python3 checks/test_discussion_rule.py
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
N = 32
DEFAULTS = dict(SWITCH_K=3.0, ARG=4.0, MIS_ARG=.5, CO_CONSTRUCT=.15, ROLE_GAIN_SOCIAL=1.0, REFUTE=.2, REFUTE_DISC=1.0, MIS_PASS=.10,
                MIS_PASS_DISC=-1.0, SPILL=.3, KNOWN_REF=0, ABL_DISCUSS=0, ABL_MIS=0, ABL_GROWTH_COUP=0, ITEMS_PER_COMP=20)
SETTINGS = DEFAULTS | dict(N_LEARNERS=N, G_PRACTICE=.04)
T, F = True, False
KEEP = {}
#          share  limit  confidence  misconception as worded the first and the second way
ROWS = {10: (.8, 2, .6, .3, .2), 20: (.4, 4, .9, .3, .5),   # the same amount known, 1.6
        11: (.5, 2, .5, .3, .2), 21: (.7, 4, .5, .3, .2),
        12: (.6, 2, .7, .3, .1), 22: (.2, 4, .7, .3, .8),
        13: (.9, 2, .4, .3, .2), 23: (.3, 4, .8, .3, .2),
        14: (.6, 2, .5, .3, .2), 24: (.2, 4, .5, .3, .2),
        15: (.5, 2, .8, .3, .6), 25: (.9, 4, .4, .3, .2)}


def near(got, want, tol=1e-9):
    return np.shape(got) == np.shape(want) and bool(np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol))


class Draws:
    """The main stream's stand-in: each call for n uniforms gets the next planted list."""

    def __init__(self, *lists):
        self.left = [np.array(x, float) for x in lists]

    def random(self, size=None):
        assert self.left, "a draw that was not planned"
        out = self.left.pop(0)
        assert out.shape == (size,), f"{size} uniforms asked for where {out.shape} were planned"
        return out


def world(M):
    """Everyone at half of a limit of 2 with misconception .3 / .2; twelve learners planted. Returns the world, the component, a
    plain question and a trap question on it, the confidences and the misconception's number."""
    if id(M) not in KEEP:
        KEEP[id(M)] = (M, M.build(0))  # M is kept so that its id stays its own
    w = M.branch(KEEP[id(M)][1])
    k = M.comp(M.MATHS, 1)
    j = int(w.prim_of[k])
    assert j >= 0 and M.K > 40, "the component has no misconception behind it"
    w.M[:], w.k_tilde[:], w.theta[:] = 0, 1.5, 1.0
    w.M[k, 40] = .5  # component 40, at 1, raises the limit by .5: the limit is not the learner's own alone
    w.prim[:] = 0
    w.prim[:, j] = (.3, .2)
    c = np.full(N, .5)
    for i, (share, limit, conf, m0, m1) in ROWS.items():
        w.k_tilde[i, k], w.theta[i, k], c[i], w.prim[i, j] = limit - .5, share * limit, conf, (m0, m1)
    w.prim_peak = w.prim.copy()
    plain, trap = k * 20 + 5, k * 20 + 7
    w.item_trap[[plain, trap]], w.item_ctx[[plain, trap]] = (F, T), (0, 1)
    return w, k, plain, trap, c, j


def answers(pairs):
    y = np.zeros(N, bool)
    for i, right in pairs.items():
        y[i] = right
    return y


def reason(M):
    w, k, plain, trap, c, j = world(M)
    who = np.array([20, 10, 22, 12, 15])
    assert near(M.reason(w, who, plain, np.array([T, T, T, T, T])), [.4, .8, .2, .6, .5])
    assert near(M.reason(w, who, plain, np.array([F, F, F, T, F])), [0, 0, 0, .6, 0])
    assert near(M.reason(w, who, trap, np.array([F, T, F, F, F])), [.25, .8, .4, .05, .3])  # half of .5, .8, .1 and .6: the second wording
    w.item_ctx[trap] = 0
    assert near(M.reason(w, who, trap, np.array([F, F, F, F, F])), [.15] * 5)  # half of .3: the first wording


def changed(w, k, j, theta, prim):
    """Exactly these levels on the component and these misconception strengths have changed; nothing else has."""
    want_t, want_p = np.full(N, 1.0), np.tile([.3, .2], (N, 1))
    for i, (share, limit, _, m0, m1) in ROWS.items():
        want_t[i], want_p[i] = share * limit, (m0, m1)
    for i, v in theta.items():
        want_t[i] = v
    for i, v in prim.items():
        want_p[i] = v
    untouched = (np.delete(w.theta, k, 1) == 1.0).all() and not np.delete(w.prim, j, 1).any()
    return near(w.theta[:, k], want_t) and near(w.prim[:, j], want_p) and bool(untouched)


def pairs(M):
    a, b = np.array([10, 11, 13, 14]), np.array([20, 21, 23, 24])
    y = answers({10: T, 20: F, 11: F, 21: T, 13: T, 23: T, 14: F, 24: F})
    # 10 and 20: 3 x (.9 - .6) + 4 x .6 x (0 - .8) = -1.02, chance .2650274 that 10 takes the wrong answer
    # 11 and 21: 0 + 4 x .6 x (.7 - 0) = 1.68, chance .8429045 that 11 takes the right one
    w, k, plain, trap, c, j = world(M)
    w.rng = Draws([.2651, .8429, 0, 0], [0, 0, 0, .0599])
    na, nb = M.discuss_pairs(w, a, b, plain, y, c)
    assert na.tolist() == nb.tolist() == [T, T, T, T] and not w.rng.left
    # wrong to right: 20 (share .4): 1.6 + .04 x .6, misconception x (1 - .2 x .4); 11 (.5): 1 + .04 x .5, x .9
    #                 14 (.6): 1.2 + .04 x .4, x .88; 24 (.2): .8 + .04 x .8, x .96. The other wording follows by .3 of the change.
    assert changed(w, k, j, {20: 1.624, 11: 1.02, 14: 1.216, 24: .832},
                   {20: (.276, .4928), 11: (.27, .191), 14: (.264, .1892), 24: (.288, .1964)})
    w, k, plain, trap, c, j = world(M)
    w.rng = Draws([.2650, .8430, .9, .9], [0, 0, 0, .0601])
    na, nb = M.discuss_pairs(w, a, b, plain, y, c)
    assert na.tolist() == nb.tolist() == [F, F, T, F]  # both pairs end wrong, and neither then gets it right together
    assert changed(w, k, j, {}, {})  # right to wrong on a plain question: nothing is learned or unlearned
    y = answers({10: F, 20: T, 11: T, 21: F, 13: F, 23: F, 14: T, 24: T})  # the answers exchanged: the chances are the others' share
    # 10 and 20: .9 + 4 x .6 x .4 = 1.86, chance .8652969; 11 and 21: 4 x .6 x -.5 = -1.2, chance .2314752
    # 13 and 23, both wrong: mean share .6, chance of getting it right together .09
    w, k, plain, trap, c, j = world(M)
    w.rng = Draws([.8652, .2315, 0, 0], [0, 0, .0899, 0])
    na, nb = M.discuss_pairs(w, a, b, plain, y, c)
    assert na.tolist() == nb.tolist() == [T, T, T, T]
    assert changed(w, k, j, {10: 1.608, 21: 2.812, 13: 1.804, 23: 1.228},  # 1.6 + .04 x .2, 2.8 + .04 x .3, 1.8 + .04 x .1, 1.2 + .04 x .7
                   {10: (.252, .1856), 21: (.258, .1874), 13: (.246, .1838), 23: (.282, .1946)})  # x .84, .86, .82, .94
    w, k, plain, trap, c, j = world(M)
    w.rng = Draws([.8653, .2314, 0, 0], [0, 0, .0901, 0])
    na, nb = M.discuss_pairs(w, a, b, plain, y, c)
    assert na.tolist() == nb.tolist() == [F, F, F, T]


def trap(M):
    a, b = np.array([12, 15]), np.array([22, 25])
    y = answers({12: T, 22: F, 15: F, 25: T})
    # 12 and 22: 0 + 4 x .4 x (.5 x .8 - .6) = -.32, chance .4206757 that 12 takes the wrong answer
    # 15 and 25: 3 x (.4 - .8) + 4 x .7 x (.9 - .5 x .6) = .48, chance .6177479 that 15 takes the right one
    w, k, plain, trap_q, c, j = world(M)
    w.rng = Draws([.4206, .6178], [0, 0])
    na, nb = M.discuss_pairs(w, a, b, trap_q, y, c)
    assert na.tolist() == nb.tolist() == [F, F]
    # right to wrong on a trap: 12's misconception .1 + .1 x .9 in the second wording, + .3 x .09 in the first
    #                           25's .2 + .1 x .8, and + .3 x .08
    assert changed(w, k, j, {}, {12: (.327, .19), 25: (.324, .28)})
    w, k, plain, trap_q, c, j = world(M)
    w.rng = Draws([.4207, .6177], [0, 0])
    na, nb = M.discuss_pairs(w, a, b, trap_q, y, c)
    assert na.tolist() == nb.tolist() == [T, T]
    # wrong to right: 22 (share .2): .8 + .04 x .8, misconception .8 x .96, the first wording .3 - .3 x .032
    #                 15 (share .5): 1 + .04 x .5, .6 x .9, .3 - .3 x .06
    assert changed(w, k, j, {22: .832, 15: 1.02}, {22: (.2904, .768), 15: (.282, .54)})


def bare(M):
    who = np.array([10, 11, 13])
    # 10 (right, share .8, sure .6) meets a wrong answer held at .85: 3 x .25 - 4 x .8 x .8 = -1.81, chance .1406381
    # 11 (wrong, share .5, sure .5) meets a right one: 1.05 - 0, chance .7407749. 13 meets its own answer.
    for draws, new in (([.1406, .7407, 0], [F, T, T]), ([.1407, .7408, 0], [T, F, T])):
        w, k, plain, trap_q, c, j = world(M)
        w.rng = Draws(draws)
        got = M.revise(w, who, plain, np.array([T, F, T]), c[who], np.array([F, T, T]), np.array([.85, .85, .99]))
        assert got.tolist() == new and not w.rng.left
        assert changed(w, k, j, {11: 1.02} if new[1] else {}, {11: (.27, .191)} if new[1] else {})
    # on the trap, 22 (wrong, share .2, misconception .8, sure .7) meets a right answer: .45 - 4 x .2 x .4 = .13, chance .5324543
    # and 12 (right, share .6) a wrong one at .9: .6 - 4 x .6 x .6 = -.84, chance .3015348
    who = np.array([22, 12])
    for draws, new in (([.5324, .3015], [T, F]), ([.5325, .3016], [F, T])):
        w, k, plain, trap_q, c, j = world(M)
        w.rng = Draws(draws)
        got = M.revise(w, who, trap_q, np.array([F, T]), c[who], np.array([T, F]), np.array([.85, .9]))
        assert got.tolist() == new
        assert changed(w, k, j, {22: .832} if new[0] else {}, {22: (.2904, .768), 12: (.327, .19)} if new[0] else {})


def edges(M):
    w, k, plain, trap_q, c, j = world(M)
    for q in (k * 20, k * 20 + 19):
        w.item_trap[q] = F
        assert near(M.reason(w, np.array([20, 10]), q, np.array([T, T])), [.4, .8])
        w.item_ctx[q] = 0
        w.rng = Draws([0], [0], [0])
        M.discuss_pairs(w, np.array([11]), np.array([21]), q, answers({11: F, 21: T}), c)  # 11 takes 21's right answer
        M.revise(w, np.array([20]), q, np.array([F]), c[[20]], np.array([T]), np.array([.85]))
        assert changed(w, k, j, {11: 1.02, 20: 1.624}, {11: (.27, .191), 20: (.276, .4928)})
        w, k, plain, trap_q, c, j = world(M)
    # 13 and 23 both wrong on the trap: mean share .6, chance .09; 13's misconception x .82, 23's x .94, in the second wording
    a, b, y = np.array([13]), np.array([23]), answers({13: F, 23: F})
    for draw, right in ((.0899, T), (.0901, F)):
        w, k, plain, trap_q, c, j = world(M)
        was = state(w)
        w.rng = Draws([0], [draw])
        na, nb = M.discuss_pairs(w, a, b, trap_q, y, c)
        assert na.tolist() == nb.tolist() == [right]
        assert changed(w, k, j, {13: 1.804, 23: 1.228} if right else {}, {13: (.2892, .164), 23: (.2964, .188)} if right else {})
        now = state(w)
        assert {q for q in now if now[q] != was.get(q)} <= {"theta", "prim"}
    w, k, plain, trap_q, c, j = world(M)
    w.theta[11, k] = 2.2  # 1.1 of the limit: no gain and no loss; the misconception x (1 - .2 x 1.1)
    w.rng = Draws([0])
    M.revise(w, np.array([11]), plain, np.array([F]), c[[11]], np.array([T]), np.array([.85]))
    assert changed(w, k, j, {11: 2.2}, {11: (.234, .1802)})
    M.ROLE_GAIN_SOCIAL, M.REFUTE_DISC, M.MIS_PASS_DISC = .5, .5, .3
    w, k, plain, trap_q, c, j = world(M)
    w.rng = Draws([0], [0])
    M.revise(w, np.array([11]), plain, np.array([F]), c[[11]], np.array([T]), np.array([.85]))
    M.revise(w, np.array([12]), trap_q, np.array([T]), c[[12]], np.array([F]), np.array([.85]))
    # 11: 1 + .04 x .5 x .5, .3 x (1 - .2 x .5 x .5); 12: .1 + .3 x .9, and .3 + .3 x .27
    assert changed(w, k, j, {11: 1.01}, {11: (.285, .1955), 12: (.381, .37)})


def no_null(M):
    M.SWITCH_K, M.ARG, M.CO_CONSTRUCT = 0.0, 0.0, 0.0
    a, b = np.array([10, 11]), np.array([20, 21])
    y = answers({10: T, 20: F, 11: F, 21: T})
    w, k, plain, trap_q, c, j = world(M)
    w.rng = Draws([.4999, .5001], [0, 0])
    na, nb = M.discuss_pairs(w, a, b, plain, y, c)
    assert na.tolist() == nb.tolist() == [F, F]  # each time the one who was right gives way
    w.rng = Draws([.5001, .4999], [0, 0])
    na, nb = M.discuss_pairs(w, a, b, plain, y, c)
    assert na.tolist() == nb.tolist() == [T, T]


def off(M):
    M.ABL_DISCUSS = 1
    a, b = np.array([10, 11, 13, 14]), np.array([20, 21, 23, 24])
    y = answers({10: T, 20: F, 11: F, 21: T, 13: T, 23: T, 14: F, 24: F})
    for item in ("plain", "trap"):
        w, k, plain, trap_q, c, j = world(M)
        was = state(w)
        w.rng = Draws([0, 0, 0, 0], [0, 0, 0, 0])  # at these draws a takes b's answer in every pair, and 14 and 24 get it right together
        na, nb = M.discuss_pairs(w, a, b, plain if item == "plain" else trap_q, y, c)
        assert na.tolist() == y[a].tolist() and nb.tolist() == y[b].tolist() and na.dtype == nb.dtype == bool
        assert not w.rng.left, "a draw was not made"
        now = state(w)
        assert not [q for q in now if q != "rng" and now[q] != was.get(q)]
    who, first = np.array([10, 11, 22, 12]), np.array([T, F, F, T])
    for item in ("plain", "trap"):
        w, k, plain, trap_q, c, j = world(M)
        w.rng = Draws([0, 0, 0, 0])  # at these draws each would take the other answer
        got = M.revise(w, who, plain if item == "plain" else trap_q, first, c[who], ~first, np.full(4, .85))
        assert got.tolist() == first.tolist() and got.dtype == bool and got is not first and not w.rng.left
        assert changed(w, k, j, {}, {})
        M._discussion_learning(w, who, k, plain if item == "plain" else trap_q, first, ~first)  # called by itself, as two diagnostic scripts do
        assert changed(w, k, j, {}, {})
    M.ABL_DISCUSS = 0
    M._discussion_learning(w, who, k, trap_q, first, ~first)
    assert not changed(w, k, j, {}, {}), "the learning step called by itself does nothing with the switch off either"


CHECKS = (reason, pairs, trap, bare, edges, no_null, off)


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


WRONG = "    wrong = MIS_ARG * mis_get(w, idx, k, w.item_ctx[item]) if w.item_trap[item] else 0.0\n"
PULL = "    pull = SWITCH_K * (c[b] - c[a]) + ARG * follow * (reason(w, b, item, yb) - reason(w, a, item, ya))\n"
FOLLOW = "    follow = 0.5 * (w.theta[a, k] / w.limit()[a, k] + w.theta[b, k] / w.limit()[b, k])  # the pair settles on one answer\n"
NA = "    na = np.where(ya != yb, np.where(a_takes, yb, ya), ya)\n"
NB = "    nb = np.where(ya != yb, np.where(a_takes, yb, ya), yb)\n"
SHARE = "    share = 0.5 * (w.theta[a, k] / L[a, k] + w.theta[b, k] / L[b, k])\n"
TOGETHER = "    together = both_wrong & (w.rng.random(len(a)) < CO_CONSTRUCT * share)\n"
BOTH = "    na, nb = na | together, nb | together\n"
LEARN_A, LEARN_B = "    _discussion_learning(w, a, k, item, ya, na)\n", "    _discussion_learning(w, b, k, item, yb, nb)\n"
RPULL = "    pull = SWITCH_K * (other_c - c) - ARG * own * reason(w, idx, item, y)\n"
GAIN = "    w.theta[up, k] += G_PRACTICE * ROLE_GAIN_SOCIAL * np.maximum(0, 1 - frac)\n"
WEAKEN = "    mis_set(w, up, k, c, mis_get(w, up, k, c) * (1 - REFUTE * REFUTE_DISC * frac))\n"
PASS = "        mis_set(w, down, k, c, cur + _part(MIS_PASS_DISC, MIS_PASS) * (1 - cur))\n"
UPDOWN = "    up, down = idx[~before & after], idx[before & ~after]\n"
OFF_P = "    if ABL_DISCUSS:  # ablation: no discussion (both draws above are still made)\n        return np.array(ya), np.array(yb)\n"
OFF_R = "    if ABL_DISCUSS:  # ablation: no discussion (the draw above is still made)\n        return np.array(y)\n"
OFF_L = "    if ABL_DISCUSS:  # ablation: nothing is learned from a discussion, whoever calls this\n        return\n"
TAKE = "    take = differ & (w.rng.random(len(idx)) < 1 / (1 + np.exp(-pull)))\n"
FAULTS = {
    "off, pairs go round the switch": ("discuss_pairs", [(OFF_P, "")]),
    "off, a bare answer goes round the switch": ("revise", [(OFF_R, "")]),
    "off, the learning step goes round the switch": ("_discussion_learning", [(OFF_L, "")]),
    "off, pairs do not make the joint answer's draw": ("discuss_pairs", [(OFF_P, ""), (TOGETHER, OFF_P + TOGETHER)]),
    "off, a bare answer's draw not made": ("revise", [(OFF_R, ""), (TAKE, OFF_R + TAKE)]),
    "off, pairs return the answers after discussion": ("discuss_pairs", [(OFF_P, ""), (BOTH, BOTH + OFF_P.replace("np.array(ya), np.array(yb)", "na, nb"))]),
    "off, b gets a's first answer": ("discuss_pairs", [(OFF_P, OFF_P.replace("np.array(ya), np.array(yb)", "np.array(ya), np.array(ya)"))]),
    "off, a bare answer returns the answer met": ("revise", [(OFF_R, OFF_R.replace("np.array(y)", "np.array(other_y)"))]),
    "off, a bare answer returns the first answers themselves": ("revise", [(OFF_R, OFF_R.replace("np.array(y)", "y"))]),
    "off, on when the switch is 0": ("discuss_pairs", [(OFF_P, OFF_P.replace("if ABL_DISCUSS:", "if not ABL_DISCUSS:"))]),
    "reason, amount known, not share": ("reason", [("    frac = w.theta[idx, k] / w.limit()[idx, k]\n", "    frac = w.theta[idx, k]\n")]),
    "reason, own limit without the links": ("reason", [("    frac = w.theta[idx, k] / w.limit()[idx, k]\n", "    frac = w.theta[idx, k] / w.k_tilde[idx, k]\n")]),
    "reason, the first learners' shares": ("reason", [("    frac = w.theta[idx, k] / w.limit()[idx, k]\n", "    frac = (w.theta[:, k] / w.limit()[:, k])[:len(idx)]\n")]),
    "reason, the question's number read as the component": ("reason", [("    k = item // ITEMS_PER_COMP\n", "    k = item % ITEMS_PER_COMP\n")]),
    "reason, a misconception argues on any question": ("reason", [(WRONG, WRONG.replace(" if w.item_trap[item] else 0.0", ""))]),
    "reason, a misconception never argues": ("reason", [(WRONG, "    wrong = 0.0\n")]),
    "reason, a misconception at full weight": ("reason", [(WRONG, WRONG.replace("MIS_ARG * ", ""))]),
    "reason, the first wording always": ("reason", [(WRONG, WRONG.replace("w.item_ctx[item]", "0"))]),
    "reason, the other wording": ("reason", [(WRONG, WRONG.replace("w.item_ctx[item]", "1 - w.item_ctx[item]"))]),
    "reason, right and wrong exchanged": ("reason", [("    return np.where(y, frac, wrong)\n", "    return np.where(y, wrong, frac)\n")]),
    "reason, a wrong answer argues like a right one": ("reason", [("    return np.where(y, frac, wrong)\n", "    return frac + 0 * wrong\n")]),
    "pairs, the less sure prevails": ("discuss_pairs", [(PULL, PULL.replace("(c[b] - c[a])", "(c[a] - c[b])"))]),
    "pairs, the worse reason prevails": ("discuss_pairs", [(PULL, PULL.replace("+ ARG * follow", "- ARG * follow"))]),
    "pairs, confidence not read": ("discuss_pairs", [(PULL, PULL.replace("SWITCH_K * (c[b] - c[a])", "0 * (c[b] - c[a])"))]),
    "pairs, reasons not read": ("discuss_pairs", [(PULL, PULL.replace("ARG * follow", "0 * follow"))]),
    "pairs, reasons at full weight whatever the pair can follow": ("discuss_pairs", [(PULL, PULL.replace("ARG * follow *", "ARG *"))]),
    "pairs, the listener's share alone": ("discuss_pairs", [(FOLLOW, "    follow = w.theta[a, k] / w.limit()[a, k]\n")]),
    "pairs, the two shares added": ("discuss_pairs", [(FOLLOW, FOLLOW.replace("follow = 0.5 * (", "follow = ("))]),
    "pairs, amount known, not share": ("discuss_pairs", [(FOLLOW, "    follow = 0.5 * (w.theta[a, k] + w.theta[b, k])\n")]),
    "pairs, confidence by place in the list": ("discuss_pairs", [(PULL, PULL.replace("(c[b] - c[a])", "(c[np.arange(len(b)) + len(a)] - c[np.arange(len(a))])"))]),
    "pairs, each reason for the other's answer": ("discuss_pairs", [(PULL, PULL.replace("(reason(w, b, item, yb) - reason(w, a, item, ya))", "(reason(w, b, item, ya) - reason(w, a, item, yb))"))]),
    "pairs, a's reason twice": ("discuss_pairs", [(PULL, PULL.replace("reason(w, b, item, yb) - reason", "reason(w, a, item, yb) - reason"))]),
    "pairs, the chance is 1 - sigmoid": ("discuss_pairs", [("a_takes = w.rng.random(len(a)) < 1 / (1 + np.exp(-pull))", "a_takes = w.rng.random(len(a)) < 1 / (1 + np.exp(pull))")]),
    "pairs, a takes b's when the draw is high": ("discuss_pairs", [("a_takes = w.rng.random(len(a)) < 1 / (1 + np.exp(-pull))", "a_takes = w.rng.random(len(a)) > 1 / (1 + np.exp(-pull))")]),
    "pairs, each keeps their own answer": ("discuss_pairs", [(NB, "    nb = yb\n"), (NA, "    na = ya\n")]),
    "pairs, b never gives way": ("discuss_pairs", [(NB, "    nb = yb\n")]),
    "pairs, a never gives way": ("discuss_pairs", [(NA, "    na = ya\n")]),
    "pairs, they exchange answers": ("discuss_pairs", [(NA, NA.replace("np.where(a_takes, yb, ya), ya)", "np.where(a_takes, yb, ya), ya)")), (NB, NB.replace("np.where(a_takes, yb, ya), yb)", "np.where(a_takes, ya, yb), yb)"))]),
    "pairs, an agreed answer can change": ("discuss_pairs", [(NA, "    na = np.where(a_takes, yb, ~ya)\n")]),
    "pairs, right together after ending wrong": ("discuss_pairs", [("    both_wrong = ~ya & ~yb\n", "    both_wrong = ~na & ~nb\n")]),
    "pairs, right together when one was wrong": ("discuss_pairs", [("    both_wrong = ~ya & ~yb\n", "    both_wrong = ~ya | ~yb\n")]),
    "pairs, right together whatever the share": ("discuss_pairs", [(TOGETHER, TOGETHER.replace("CO_CONSTRUCT * share", "CO_CONSTRUCT"))]),
    "pairs, right together less often the more they know": ("discuss_pairs", [(TOGETHER, TOGETHER.replace("CO_CONSTRUCT * share", "CO_CONSTRUCT * (1 - share)"))]),
    "pairs, right together by the higher share": ("discuss_pairs", [(SHARE, "    share = np.maximum(w.theta[a, k] / L[a, k], w.theta[b, k] / L[b, k])\n")]),
    "pairs, only a gets it right together": ("discuss_pairs", [(BOTH, "    na = na | together\n")]),
    "pairs, the joint answer drawn first": ("discuss_pairs", [(TOGETHER, ""), (FOLLOW, FOLLOW + "    L, both_wrong, share = w.limit(), ~ya & ~yb, follow\n" + TOGETHER)]),
    "pairs, a learns nothing": ("discuss_pairs", [(LEARN_A, "")]),
    "pairs, b learns nothing": ("discuss_pairs", [(LEARN_B, "")]),
    "pairs, b learns from a's change": ("discuss_pairs", [(LEARN_B, "    _discussion_learning(w, b, k, item, ya, na)\n")]),
    "pairs, learning before the joint answer": ("discuss_pairs", [(LEARN_A + LEARN_B, ""), (TOGETHER, LEARN_A + LEARN_B + TOGETHER)]),
    "pairs, no joint answer on a trap": ("discuss_pairs", [("both_wrong = ~ya & ~yb", "both_wrong = ~ya & ~yb & (not w.item_trap[item])")]),
    "pairs, a component's last question counted with the next": ("discuss_pairs", [("k = item // ITEMS_PER_COMP", "k = (item + 1) // ITEMS_PER_COMP")]),
    "reason, a component's first question counted with the one before": ("reason", [("k = item // ITEMS_PER_COMP", "k = (item - 1) // ITEMS_PER_COMP")]),
    "learning, a level above its limit falls": ("_discussion_learning", [(GAIN, GAIN.replace("np.maximum(0, 1 - frac)", "(1 - frac)"))]),
    "learning, ROLE_GAIN_SOCIAL not read": ("_discussion_learning", [(GAIN, GAIN.replace(" * ROLE_GAIN_SOCIAL", ""))]),
    "learning, REFUTE_DISC not read": ("_discussion_learning", [(WEAKEN, WEAKEN.replace(" * REFUTE_DISC", ""))]),
    "learning, MIS_PASS_DISC not read": ("_discussion_learning", [(PASS, PASS.replace("_part(MIS_PASS_DISC, MIS_PASS)", "MIS_PASS"))]),
    "learning, counted as practice": ("_discussion_learning", [(GAIN, GAIN + "    w.prac_n[up, k] += 1\n")]),
    "learning, the peak raised": ("_discussion_learning", [(GAIN, GAIN + "    w.peak[up, k] = w.theta[up, k]\n")]),
    "bare, the less sure answer is taken": ("revise", [(RPULL, RPULL.replace("(other_c - c)", "(c - other_c)"))]),
    "bare, a good reason gives way": ("revise", [(RPULL, RPULL.replace("- ARG * own", "+ ARG * own"))]),
    "bare, own reason not read": ("revise", [(RPULL, RPULL.replace(" - ARG * own * reason(w, idx, item, y)", ""))]),
    "bare, own share counted once": ("revise", [(RPULL, RPULL.replace("ARG * own * reason", "ARG * reason"))]),
    "bare, the reason for the other answer": ("revise", [(RPULL, RPULL.replace("reason(w, idx, item, y)", "reason(w, idx, item, other_y)"))]),
    "bare, the answer met is not taken": ("revise", [("    new = np.where(take, other_y, y)\n", "    new = np.where(take, y, other_y)\n")]),
    "bare, nothing is learned": ("revise", [("    _discussion_learning(w, idx, k, item, y, new)\n", "")]),
    "bare, learning from the answer met": ("revise", [("    _discussion_learning(w, idx, k, item, y, new)\n", "    _discussion_learning(w, idx, k, item, y, other_y)\n")]),
    "bare, amount known, not share": ("revise", [("    own = w.theta[idx, k] / w.limit()[idx, k]\n", "    own = w.theta[idx, k]\n")]),
    "learning, going wrong teaches": ("_discussion_learning", [(UPDOWN, "    down, up = idx[~before & after], idx[before & ~after]\n")]),
    "learning, everyone who ends right learns": ("_discussion_learning", [(UPDOWN, UPDOWN.replace("idx[~before & after]", "idx[after]"))]),
    "learning, the first learners learn": ("_discussion_learning", [(UPDOWN, UPDOWN.replace("idx[~before & after]", "np.flatnonzero(~before & after)"))]),
    "learning, the same gain for all": ("_discussion_learning", [(GAIN, GAIN.replace(" * np.maximum(0, 1 - frac)", ""))]),
    "learning, more the more is known": ("_discussion_learning", [(GAIN, GAIN.replace("np.maximum(0, 1 - frac)", "frac"))]),
    "learning, the level falls": ("_discussion_learning", [(GAIN, GAIN.replace("+=", "-="))]),
    "learning, the misconception read after the gain": ("_discussion_learning", [(WEAKEN, "    frac = w.theta[up, k] / L[up, k]\n" + WEAKEN)]),
    "learning, the misconception strengthened by a right answer": ("_discussion_learning", [(WEAKEN, WEAKEN.replace("(1 - REFUTE", "(1 + REFUTE"))]),
    "learning, the misconception weakened whatever is known": ("_discussion_learning", [(WEAKEN, WEAKEN.replace(" * frac))", "))"))]),
    "learning, the misconception left alone": ("_discussion_learning", [(WEAKEN, "")]),
    "learning, the other wording weakened": ("_discussion_learning", [("    c = w.item_ctx[item]\n", "    c = 1 - w.item_ctx[item]\n")]),
    "learning, a wrong answer taken on any question passes it on": ("_discussion_learning", [("    if w.item_trap[item]:\n", "    if True:\n")]),
    "learning, a wrong answer taken never passes it on": ("_discussion_learning", [("    if w.item_trap[item]:\n", "    if False:\n")]),
    "learning, passed on by a fixed amount": ("_discussion_learning", [(PASS, PASS.replace(" * (1 - cur))", ")"))]),
    "learning, passing on weakens": ("_discussion_learning", [(PASS, PASS.replace("cur + _part", "cur - _part"))]),
    "learning, passed on to those who went right": ("_discussion_learning", [(PASS, PASS.replace("mis_set(w, down,", "mis_set(w, up,")), ("        cur = mis_get(w, down, k, c)\n", "        cur = mis_get(w, up, k, c)\n")]),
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
    for k, v in DEFAULTS.items():
        assert getattr(W, k) == v, f"{k} is now {getattr(W, k)}: the numbers above were worked out at {v}"
    for c in CHECKS:
        assert holds(c, W), f"{c.__name__.upper()} fails"


def test_faults():
    for name, (fn, edits) in FAULTS.items():
        M = planted(fn, *edits)
        by = [c.__name__.upper() for c in CHECKS if not holds(c, M)]
        KEEP.clear()
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")
    M = planted("reason")
    assert all(holds(c, M) for c in CHECKS), "an unchanged copy of world.py fails"


# ------------------------------------------------------------------------------------------------ the off states, a run
NO_ARG = ((PULL, "    pull = SWITCH_K * (c[b] - c[a])\n"), (RPULL, "    pull = SWITCH_K * (other_c - c)\n"))
ALONE_DRAW = ((TOGETHER + BOTH, "    w.rng.random(len(a))\n"),)
ALONE = ((TOGETHER + BOTH, ""),)
NO_MIS = ((WEAKEN, ""), ("    if w.item_trap[item]:\n        cur = mis_get(w, down, k, c)\n" + PASS, ""))
NO_GAIN = ((GAIN, ""),)
# the code without discussion: the pull, the choice, the joint answer and the learning cut; the first answers returned
P_BODY = SRC[SRC.index(PULL):SRC.index("    return na, nb\n") + len("    return na, nb\n")]
R_BODY = SRC[SRC.index(RPULL):SRC.index("    return new\n", SRC.index(RPULL)) + len("    return new\n")]
L_BODY = SRC[SRC.index(OFF_L):SRC.index("\n\n\ndef ", SRC.index(OFF_L)) + 1]
assert PULL in P_BODY and LEARN_B in P_BODY and TAKE in R_BODY and GAIN in L_BODY and PASS in L_BODY and "\ndef " not in P_BODY + R_BODY + L_BODY
P_FIRST, R_FIRST = "    return np.array(ya), np.array(yb)\n", "    return np.array(y)\n"
NO_DISC = ((P_BODY, "    w.rng.random(len(a))\n    w.rng.random(len(a))\n" + P_FIRST), (R_BODY, "    w.rng.random(len(idx))\n" + R_FIRST),
           (L_BODY, "    return\n"))
NO_DISC_NO_DRAWS = ((P_BODY, P_FIRST), (R_BODY, R_FIRST), (L_BODY, "    return\n"))
BEFORE = ((OFF_P, ""), (OFF_R, ""), (OFF_L, ""))  # the code before the switch: its three branches taken out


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
    """40 learners, every second one fluent in everything; 6 school days; a trap question and a plain one discussed in pairs (learner
    i with 39 - i), then a bare answer met by all; 3 more days. Every array, stream position, log column and answer."""
    M = source_variant("world", tuple(edits), "discrun")
    for k, v in const.items():
        assert hasattr(M, k), k
        setattr(M, k, v)
    M.N_LEARNERS = 40
    w = M.build(0)
    for _ in range(500):  # every second learner starts fluent (.9 of the limit, which rises with the level: repeated until it holds)
        new = np.maximum(w.theta[::2], .9 * w.limit()[::2])
        if (new == w.theta[::2]).all():
            break
        w.theta[::2] = new
    else:
        raise AssertionError("the planted level did not settle")
    w.theta0, w.peak = w.theta.copy(), w.theta.copy()  # held as prior knowledge
    M.init_stores(w)
    for _ in range(6):
        M.school_day(w)
    every, a, b = np.arange(40), np.arange(20), 39 - np.arange(20)  # each pair has one fluent learner
    trap = int(np.flatnonzero(w.item_trap[:M.PER_DOMAIN * M.ITEMS_PER_COMP])[0])  # the first trap question in maths
    plain = int(np.flatnonzero(~w.item_trap[:M.PER_DOMAIN * M.ITEMS_PER_COMP])[0])
    reads = []
    for item in (trap, plain):
        y, c = M.answer_short(w, every, M.MATHS, item)
        reads += [y, c, *M.discuss_pairs(w, a, b, item, y, c)]
    y, c = M.answer_short(w, every, M.MATHS, trap)
    reads += [y, c, M.revise(w, every, trap, y, c, np.ones(40, bool), np.full(40, .85)), M.revise(w, every, trap, y, c, np.zeros(40, bool), np.full(40, .85))]
    k = trap // M.ITEMS_PER_COMP  # the learning step called by itself (as diag/h1_memory.py and diag/h4_ablation_arms.py do)
    M._discussion_learning(w, every[:10], k, trap, np.zeros(10, bool), np.ones(10, bool))
    M._discussion_learning(w, every[10:20], k, trap, np.ones(10, bool), np.zeros(10, bool))
    for _ in range(3):
        M.school_day(w)
    out = state(w)
    out.update({f"read {i}": np.asarray(r).tobytes() for i, r in enumerate(reads)})
    return out


def differ(a, b):
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def test_off_run():
    import clean_switches as CS
    named = {k: v["set"] for k, v in CS.SWITCHES.items() if v["mechanism"] == "discussion-persuasion"}
    assert named == {"no_discussion": {"ABL_DISCUSS": 1}}, "another off state has a name: compare it here"
    base = run()
    assert not differ(run(BEFORE), base), "ABL_DISCUSS 0 is not the code before the switch"
    off = run(ABL_DISCUSS=1)
    gap = differ(off, run(NO_DISC))
    assert not gap, f"ABL_DISCUSS 1 is not the code without discussion; they differ in {gap}"
    gap = differ(off, base)
    assert "theta" in gap, "switching discussion off changed no level in this run: the comparison is empty"
    for i, j in ((0, 2), (0, 3), (4, 6), (4, 7)):  # first answers y, then what a and b end on (y[a], y[b]: learner i with 39 - i)
        y = np.frombuffer(off[f"read {i}"], bool)
        assert off[f"read {j}"] == (y[:20] if j in (2, 6) else y[39:19:-1]).tobytes() != base[f"read {j}"]
    assert off["read 10"] == off["read 11"] == off["read 8"] and base["read 10"] != base["read 8"] != base["read 11"]
    print(f"  ABL_DISCUSS 1: equal to the code without discussion, its draws kept; every answer is the first answer; against the default "
          f"{len(gap)} of {len(base)} entries differ. ABL_DISCUSS 0: equal to the code before the switch")
    gap = differ(off, run(NO_DISC_NO_DRAWS))
    assert "rng" in gap, "the run is the same without discussion's draws"
    print(f"  ABL_DISCUSS 1 keeps the three draws: without them {len(gap)} entries differ")
    for what, edits in (("pairs go round the switch", ((OFF_P, ""),)), ("a bare answer goes round it", ((OFF_R, ""),)),
                        ("the learning step goes round it", ((OFF_L, ""),))):
        assert differ(run(edits, ABL_DISCUSS=1), off), f"not caught in the run: {what}"
    for what, const, cut in (("ARG 0 (confidence only)", dict(ARG=0.0), NO_ARG), ("CO_CONSTRUCT 0, its draw kept", dict(CO_CONSTRUCT=0.0), ALONE_DRAW),
                             ("REFUTE_DISC 0 and MIS_PASS_DISC 0 (no change to a misconception)", dict(REFUTE_DISC=0.0, MIS_PASS_DISC=0.0), NO_MIS)):
        off = run(**const)
        gap = differ(off, run(cut))
        assert not gap, f"{what} is not the code without the term; they differ in {gap}"
        gap = differ(off, base)
        assert gap, f"{what} changed nothing in this run: the comparison is empty"
        print(f"  {what}: equal to the code without the term; against the default {len(gap)} of {len(base)} entries differ")
    gap = differ(run(CO_CONSTRUCT=0.0), run(ALONE))
    assert gap, "the run is the same without the draw for the joint answer"
    print(f"  CO_CONSTRUCT 0 keeps the draw: without it {len(gap)} entries differ")
    gap = differ(base, run(NO_GAIN))
    assert "theta" in gap
    print(f"  the gain from a right answer taken has no constant of its own (G_PRACTICE and ROLE_GAIN_SOCIAL are shared): cut, {len(gap)} entries differ")
    none = run(SWITCH_K=0.0, ARG=0.0, CO_CONSTRUCT=0.0)
    changed_ = sum(none[f"read {i}"] != none[f"read {j}"] for i, j in ((0, 2), (4, 6)))
    assert changed_ == 2, "with every constant at 0 no answer changed"
    print("  SWITCH_K 0, ARG 0, CO_CONSTRUCT 0: answers still change in discussion (no null state)")
    assert differ(run(((RPULL, RPULL.replace("ARG * own", "4.0 * own")),), ARG=0.0), run(NO_ARG)), "a place round ARG is not caught"


def harness(edits=(), **const):
    """The pattern harness's discussion readings (patterns.py m1_m2_discussion and m3_central, pair_keep.py keep_stats) on 100
    learners after 20 school days: every statistic, and every array and stream position of every branch the harness made."""
    M = source_variant("world", tuple(edits), "discharness")
    for k, v in const.items():
        setattr(M, k, v)
    M.N_LEARNERS = 100
    before = {k: sys.modules.get(k) for k in ("world", "patterns", "pair_keep")}
    try:
        sys.modules["world"] = M  # the harnesses import world by name
        P = sys.modules["patterns"] = source_variant("patterns", (), "discharness")
        K = source_variant("pair_keep", (), "discharness")
    finally:
        for k, v in before.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
    w = M.build(5)
    for _ in range(20):
        M.school_day(w)
    branch, made = M.branch, []
    M.branch = lambda x: (made.append(branch(x)), made[-1])[1]
    out = {f"stat {k}": v for k, v in (P.m1_m2_discussion(w) | P.m3_central(w) | K.keep_stats(w)).items()}
    assert len(made) == 6
    for i, b in enumerate(made):
        out |= {f"branch {i} {k}": v for k, v in state(b).items()}
    return {k: repr(v) if k.startswith("stat ") else v for k, v in out.items()}


def test_harness():
    off, base = harness(ABL_DISCUSS=1), harness()
    gap = differ(off, harness(NO_DISC))
    assert not gap, f"in the harnesses ABL_DISCUSS 1 is not the code without discussion; they differ in {gap}"
    assert not differ(base, harness(BEFORE)), "in the harnesses ABL_DISCUSS 0 is not the code before the switch"
    still = ("M1_switch_rw", "M1_switch_wr", "M3_pairs", "M3_wrong_hub", "M3_right_hub", "M3_coconstruct", "M3_qw", "M1_prevail_ratio", "M2_ratio")
    for k in still:  # nobody changes an answer
        assert float(off[f"stat {k}"].removeprefix("np.float64(").rstrip(")")) == 0, k
    assert sum(off[f"stat {k}"] != base[f"stat {k}"] for k in still) >= 7, "discussion did nothing in the harnesses: the comparison is empty"
    for k in ("M1_prevail_share", "M3_qw_settled", "M3_keep_right"):  # no mixed pair settles: these are empty
        assert "nan" in off[f"stat {k}"] and "nan" not in base[f"stat {k}"], k
    print(f"  the harnesses (M1, M2, M3, pair_keep) with ABL_DISCUSS 1: equal to the code without discussion; no answer changes; "
          f"against the default {len(differ(off, base))} of {len(base)} entries differ")


if __name__ == "__main__":
    test_rules()
    test_faults()
    test_off_run()
    test_harness()
    print(f"DISCUSSION RULE: PASS ({', '.join(c.__name__.upper() for c in CHECKS)}; {len(FAULTS)} faults, each caught; the off state runs)")
