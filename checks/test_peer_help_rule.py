"""Friends and peer help, worked by hand: who becomes friends, which friend is asked, and whether the friend explains.

world.build and world.make_friends (two copies of one rule) and the peer branch of world.attempt.

THE RULE  Each learner nominates m classmates, m Poisson with mean N_FRIENDS / 2 x exp(s - SOC_SD^2 / 2), s the learner's sociability,
          and never more than the class holds. A classmate's weight is exp(-|difference in level| / SD of level over the cohort).
          Friends are those nominated either way; a list holds F_MAX.
          A request goes to friend f with chance in proportion to exp(HELP_SEL x f's share of the limit on that component).
          The friend passes on a misconception if theirs answers this item; otherwise explains if their share is above AUTOMATED and
          their mastery goal is above 0; otherwise gives the answer. Explaining teaches the friend, an answer teaches neither.

NOMINATE  rates, weights and lists by hand, on a scripted random stream (make_friends).
BUILD     the same rule in build's own copy, recomputed from the nominations it drew. Level is there the mean of k_tilde, in make_friends
          the mean share of the limit: two different measures, and both are kept as they are.
CAP       (both copies) ties are mutual while nobody has more than F_MAX. Over it a list keeps the lowest learner numbers, so a tie can be one-sided.
CHOOSE    shares .5, 0 and .25 at HELP_SEL 4: chances e^2, 1 and e over their sum, .66524, .09003 and .24473. An empty place is never drawn.
GATE      nine friends on either side of .75 and of a goal of 0.
PASS      a friend whose misconception answers the item moves the asker's a tenth of the way to 1, and neither explains nor answers.
ALONE     a learner with no friends asks the teacher.
OFF       PEER_SHARE 0: no request reaches a classmate, and nobody is helped. ABL_PEERS 1 (the other half of the no_peers arm):
          friends and help given leave the weekly appraisal as it is.
FAULTS    each fault planted in world.py's source fails at least one of the above; an unchanged copy passes them all.

Not covered: how often learners ask (HELP_PROP), WHO_KNOWS (test_who_knows.py), the EXPLAIN_PROB and EXPLAIN_GOAL_SCALE rivals
(test_goal_identity_rest.py), the leaderboard, and whether the rule is true of classrooms.

    python3 checks/test_peer_help_rule.py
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
N = 60
SETTINGS = dict(N_LEARNERS=N, N_FRIENDS=4, SOC_SD=.5, F_MAX=12, HELP_SEL=4.0, PEER_SHARE=1.0, AUTOMATED=.75, ROLE_AUTO_BEHAV=1.0,
                EXPLAIN_GAIN=.3, G_PRACTICE=.04, ROLE_GAIN_SOCIAL=1.0, MIS_PASS=.10, MIS_PASS_HELP=-1.0, SPILL=.3, HELP_PROP=1e9,
                WHO_KNOWS=0.0, HELP_DISP_SD=0.0, EXPLAIN_GOAL_SCALE=1.0, GOAL_SCALE_GB=1.0, EXPLAIN_PROB=0, ABL_GOALS=0, ABL_PEERS=0,
                ABL_MIS=0, MIS_RISE=0, FRAG=0, RG0=-50.0, PRAC_SEL=0)


def near(got, want, tol=1e-9):
    return np.shape(got) == np.shape(want) and bool(np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol))


# ------------------------------------------------------------------------------------------------------------- friends
class Script:
    """A random stream that returns what it is told and keeps what it was asked."""

    def __init__(self, sociable, wanted, named):
        self.sociable, self.wanted, self.named = sociable, list(wanted), list(named)
        self.rates, self.weights = [], []

    def normal(self, scale, size):
        assert (scale, size) == (.5, len(self.sociable))
        return np.array(self.sociable)

    def poisson(self, rate):
        self.rates.append(rate)
        return self.wanted[len(self.rates) - 1]

    def choice(self, others, m, replace, p):
        self.weights.append((list(others), list(p)))
        out = self.named[len(self.weights) - 1]
        assert m == len(out) and not replace
        return np.array(out, int)


def eight(M):
    """Two classes of four. The levels' SD over the cohort is .2; the limits differ, so a level is a share and not an amount."""
    from types import SimpleNamespace
    level = np.array([.5, .9, .1, .5, .5, .5, .5, .5])
    L = np.column_stack([np.full(8, 2.0), np.arange(1.0, 9.0)])
    M.N_LEARNERS = 8
    rng = Script(sociable=[.125, .125 + .69314718056, .125 - .69314718056, 0, 0, 0, 0, 0],
                 wanted=[1, 99, 0, 0, 0, 2, 0, 1], named=[[1], [0, 2, 3], [], [], [], [4, 6], [], [6]])
    w = SimpleNamespace(cls=np.array([0, 0, 0, 0, 1, 1, 1, 1]), theta=level[:, None] * L, limit=lambda: L)
    M.make_friends(w, rng)
    return w, rng


def nominate(M):
    w, rng = eight(M)
    #  2 exp(s - .125): sociability at .125 gives 2 nominations, ln 2 more doubles it; at 0, 2 x .8824969026
    assert near(rng.rates, [2, 4, 1] + [1.7649938052] * 5)
    # learner 0 (.5) is 2 SD from 1 and 2 and level with 3: e^-2, e^-2, 1 over 1.2706705665
    assert rng.weights[0][0] == [1, 2, 3] and near(rng.weights[0][1], [.1065069789, .1065069789, .7869860421])
    # learner 1 (.9) is 2, 4 and 2 SD away: e^-2, e^-4, e^-2 over .2889862054
    assert rng.weights[1][0] == [0, 2, 3] and near(rng.weights[1][1], [.4683105308, .0633789384, .4683105308])
    assert rng.weights[5][0] == [4, 6, 7] and near(rng.weights[5][1], [1 / 3] * 3)
    lists = [[1], [0, 2, 3], [1], [1], [5], [4, 6], [5, 7], [6]]  # 2 and 3 named nobody, and are 1's friends
    assert w.friends.shape == (8, 12) and w.friends.tolist() == [f + [-1] * (12 - len(f)) for f in lists]


def cap(M):
    M.F_MAX = 2
    w, _ = eight(M)
    assert w.friends.tolist() == [[1, -1], [0, 2], [1, -1], [1, -1], [5, -1], [4, 6], [5, 7], [6, -1]]  # 3 has 1; 1 has lost 3
    M.N_LEARNERS = N
    short = M.build(3).friends
    M.F_MAX = 12
    long = M.build(3).friends  # lists in order of learner number, as BUILD shows
    assert short.tolist() == long[:, :2].tolist() and (long[:, 2] >= 0).sum() > 10, "too few lists are cut to say anything"


class Record(np.random.Generator):
    """numpy's own stream, with the last normal draw, the rates and the nominations kept."""

    def normal(self, loc=0.0, scale=1.0, size=None):
        out = super().normal(loc, scale, size)
        if np.size(out) == N and scale == .5:
            self.kept.setdefault("normal", []).append(out)
        return out

    def poisson(self, lam=1.0, size=None):
        out = super().poisson(lam, size)
        self.kept.setdefault("rate", []).append((lam, out))
        return out

    def choice(self, a, size=None, replace=True, p=None, **kw):
        out = super().choice(a, size, replace, p, **kw)
        if not replace:
            self.kept.setdefault("named", []).append((np.array(a), np.array(p), np.array(out)))
        return out


def build(M):
    kept, plain = {}, np.random.default_rng

    def recorded(seed=None):
        if seed != 3:
            return plain(seed)
        g = Record(np.random.PCG64(3))
        g.kept = kept
        return g
    np.random.default_rng = recorded
    try:
        w = M.build(3)
    finally:
        np.random.default_rng = plain
    level = w.k_tilde.mean(1)
    sd = np.sqrt(((level - level.mean()) ** 2).mean())
    named = {i: set() for i in range(N)}
    asked = [i for c in range(3) for i in range(N) if w.cls[i] == c]  # class by class, as they are asked
    assert len(kept["named"]) == len(kept["rate"]) == N
    rates = np.array([r for r, _ in kept["rate"]])
    assert any(near(rates, [2 * np.exp(s[i] - .125) for i in asked]) for s in kept["normal"])
    for i, (others, p, out), (_, wanted) in zip(asked, kept["named"], kept["rate"]):
        assert others.tolist() == [j for j in range(N) if w.cls[j] == w.cls[i] and j != i]
        x = [np.exp(-abs(level[j] - level[i]) / sd) for j in others]
        assert near(p, np.array(x) / sum(x)) and len(out) == min(wanted, len(others))
        named[i] = set(out.tolist())
    for i in range(N):
        ties = sorted(j for j in range(N) if j in named[i] or i in named[j])
        assert len(ties) <= 12 and w.friends[i].tolist() == ties + [-1] * (12 - len(ties))
        assert all(i in w.friends[j] for j in ties)
    assert sum(map(len, named.values())) > N, "too few nominations to say anything"


# ---------------------------------------------------------------------------------------------------------- peer help
class Same(np.random.Generator):
    """Every call for one uniform per learner returns the same planted ones; every other draw is numpy's."""
    u = None

    def random(self, size=None, *a, **k):
        return self.u.copy() if size == len(self.u) else super().random(size, *a, **k)


KEEP = {}


def world(M, trap=False, q=0):
    """Nobody has friends, a misconception that answers, or a mastery goal, and everybody is half way to the limit."""
    if id(M) not in KEEP:
        KEEP[id(M)] = (M, M.build(0))  # M is kept so that its id stays its own
    w = M.branch(KEEP[id(M)][1])
    M._g9_init(w)  # the memory arrays the first lesson makes
    k = M.comp(M.MATHS, q)
    w.friends[:] = -1
    w.theta[:, k] = .5 * w.limit()[:, k]
    w.goal_trait[:], w.goal_state[:] = 0, 0
    w.game_disp[:], w.harv_disp[:] = -99, -99  # nobody games or harvests, which would hide the help in the log
    w.item_trap[:] = trap
    w.readout_u[:] = 1.0  # above every chance: no misconception answers
    w.help_recv[:], w.help_given[:] = 0, 0
    w.day = M.SUMMER_AT
    return w, k


def ask(M, w, k, idx, u=None, learn=True):
    """These learners each make one attempt on component k and all ask. Returns (helper, asker) pairs and the log's last rows."""
    M.judged = lambda w_, i, d, p: np.zeros(len(i))  # everyone thinks they will fail
    u = np.full(len(idx), .5) if u is None else np.array(u)
    w.rng = Same(np.random.PCG64(1))
    w.rng.u = u
    M.attempt(w, np.array(idx), M.MATHS, np.full(len(idx), k), np.full(len(idx), -1), tau=np.zeros(len(idx)), learn=learn)
    pairs = np.concatenate(w.help_edges) if w.help_edges else np.empty((0, 2), int)
    return pairs, {key: w.log[key][-1] for key in ("ask", "help")}


def choose(M):
    w, k = world(M)
    L = w.limit()[:, k]
    askers, (a, b, c) = [10, 11, 12, 13, 14, 15], (20, 21, 22)
    w.friends[askers, :3] = a, b, c
    w.theta[[a, b, c], k] = np.array([.5, 0, .25]) * L[[a, b, c]]
    w.theta[0, k] = .9 * L[0]  # the most able classmate, on nobody's list; an empty place must not reach them
    # e^2, 1 and e over 11.1073379: .6652410, .0900306, .2447285, so the draws part at .6652410 and .7552715
    pairs, log = ask(M, w, k, askers, [0, .66523, .66525, .75526, .75528, .99999])
    assert pairs.tolist() == [[a, 10], [a, 11], [b, 12], [b, 13], [c, 14], [c, 15]]
    assert (log["ask"] == 2).all()


def gate(M):
    #        share, trait, state, explains
    cases = [(.80, .5, 0, True), (.80, -.5, 0, False), (.70, .5, 0, False), (.70, -.5, 0, False), (.76, .01, 0, True), (.74, .01, 0, False),
             (.80, 0, 0, False), (.80, -.5, .8, True), (.80, .5, -.8, False)]
    askers, friends = np.arange(1, 10), np.arange(20, 29)
    w, k = world(M)
    L = w.limit()[:, k]
    w.friends[askers, 0] = friends
    share, trait, state = (np.array(x) for x in list(zip(*cases))[:3])
    w.goal_trait[:, :, M.MAP] = -trait.mean() - 1  # the asker, and everyone's other subjects, say the opposite
    w.goal_trait[askers, M.MATHS, M.MAP] = -trait
    w.theta[friends, k] = share * L[friends]
    w.goal_trait[friends, M.MATHS, M.MAP], w.goal_state[friends, M.MATHS, M.MAP] = trait, state
    before = w.theta.copy()
    pairs, log = ask(M, w, k, askers)
    explains = np.array([c[3] for c in cases])
    assert pairs.tolist() == [[f, i] for f, i in zip(friends, askers)] and (log["ask"] == 2).all()
    assert (log["help"] == explains).all()  # an explanation counts as a hint; an answer given does not
    gain = np.array([.0024, 0, 0, 0, .00288, 0, 0, .0024, 0])  # .3 x .04 x the distance left, .2 or .24
    assert near((w.theta - before)[friends, k], gain)
    assert ((w.theta - before)[askers, k] > 0).tolist() == explains.tolist()  # an answer given teaches the asker nothing
    rest = np.setdiff1d(np.arange(N), askers)
    moved = w.theta != before
    assert moved[rest].sum() == 3 and moved[friends, k].sum() == 3, "another learner or another component moved"
    for tally, who in ((w.help_given, friends), (w.help_recv, askers)):
        want = np.zeros_like(tally)
        want[who, M.MATHS] = 1
        assert (tally == want).all()


def passes(M):
    """The same able friend with a mastery goal, whose misconception answers the item (asker 1) or does not (asker 2)."""
    for trap in (True, False):
        w, k = world(M, trap, q=1)
        j = w.prim_of[k]
        w.friends[[1, 2], 0] = 20, 21
        w.theta[[20, 21], k] = .8 * w.limit()[[20, 21], k]
        w.goal_trait[[20, 21], M.MATHS, M.MAP] = .5
        w.prim[:, j] = (.5, .2)
        w.readout_u[20, j] = 0.0
        before, known = w.prim.copy(), w.theta.copy()
        _, log = ask(M, w, k, [1, 2], learn=False)  # no lesson from the item itself, which would move the misconception too
        assert log["ask"].tolist() == [2, 2]
        assert log["help"].tolist() == [not trap, 1]
        assert w.help_given[[20, 21], M.MATHS].tolist() == [not trap, 1] == w.help_recv[[1, 2], M.MATHS].tolist()
        here = int(w.item_ctx[w.practice_items[k, 0]])
        assert here == 0, "practice items are worded as at school"
        want = before.copy()
        if trap:
            want[1, j] = .55, .215  # .5 + .1 x .5; the other wording follows by .3 of that .05
        assert near(w.prim, want)
        assert (w.theta == known).all(), "explaining taught the friend on a call where nobody learns"


def alone(M):
    w, k = world(M)
    w.friends[2, 0] = 20
    pairs, log = ask(M, w, k, [1, 2])
    assert log["ask"].tolist() == [1, 2] and log["help"][0] > 0 and pairs.tolist() == [[20, 2]]
    assert w.help_given.sum() == w.help_recv.sum() == 1


def off(M):
    w, k = world(M)
    w.friends[1:10, 0] = np.arange(20, 29)
    base = M.branch(w)
    pairs, log = ask(M, base, k, np.arange(1, 10))
    assert len(pairs) == 9 and base.help_given.sum() == 9
    M.PEER_SHARE = 0.0
    pairs, log = ask(M, w, k, np.arange(1, 10))
    assert len(pairs) == 0 and (log["ask"] == 1).all() and w.help_given.sum() == w.help_recv.sum() == 0
    z = np.zeros((N, M.N_DOMAINS))
    out = {}
    for ablate in (0, 1):
        for more in (None, "friends", "help"):
            M.ABL_PEERS = ablate
            v = M.branch(base)
            if more == "friends":
                v.friends[30:40, :5] = np.arange(40, 45)
            if more == "help":
                v.help_given[30:40] = 9
            M.weekly_belonging(v, z)
            out[ablate, more] = v.app_state.copy()
    for more in ("friends", "help"):
        assert (out[1, None] == out[1, more]).all() and (out[0, more][30:40] > out[0, None][30:40]).all()


CHECKS = (nominate, cap, build, choose, gate, passes, alone, off)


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
    return source_variant("world", ((SRC[a:b], body),), "peers")


FRIENDS = {"only those a learner named": [("    tie |= tie.T\n", "")],
           "unlike classmates preferred": [("np.exp(-np.abs(lvl[", "np.exp(np.abs(lvl[")],
           "difference not over the SD": [(" / lvl.std())\n            m =", ")\n            m =")],
           "every tie named from both sides": [("N_FRIENDS / 2 *", "N_FRIENDS *")],
           "sociability's mean not taken off": [(" - SOC_SD ** 2 / 2)", ")")],
           "a full list keeps the highest numbers": [("np.flatnonzero(tie[i_])[:F_MAX]", "np.flatnonzero(tie[i_])[-F_MAX:]")]}
ATTEMPT = {
    "the least able friend preferred": [("np.exp(HELP_SEL * w.theta[fr0", "np.exp(-HELP_SEL * w.theta[fr0")],
    "friends drawn evenly": [("np.exp(HELP_SEL * w.theta[fr0", "np.exp(0 * w.theta[fr0")],
    "amount known, not share of the limit": [("w.theta[fr0, ak[:, None]] / L[fr0, ak[:, None]])", "w.theta[fr0, ak[:, None]])")],
    "empty places drawn": [("L[fr0, ak[:, None]]), 0.0)", "L[fr0, ak[:, None]]), 1.0)")],
    "the asker's skill in the choice": [("w.theta[fr0, ak[:, None]] / L[fr0, ak[:, None]])", "w.theta[ai[:, None], ak[:, None]] / L[ai[:, None], ak[:, None]])")],
    "no goal needed to explain": [("(frac_h > auto_at(ROLE_AUTO_BEHAV)) & (g_best[:, MAP] > 0)", "(frac_h > auto_at(ROLE_AUTO_BEHAV))")],
    "no skill needed to explain": [("explains = ~passes & (frac_h > auto_at(ROLE_AUTO_BEHAV)) & (g_best", "explains = ~passes & (g_best")],
    "a low goal explains": [("& (g_best[:, MAP] > 0)", "& (g_best[:, MAP] < 0)")],
    "a goal of 0 explains": [("& (g_best[:, MAP] > 0)", "& (g_best[:, MAP] >= 0)")],
    "another goal read": [("& (g_best[:, MAP] > 0)", "& (g_best[:, PAP] > 0)")],
    "the asker's goal read": [("if ABL_GOALS else best, d)", "if ABL_GOALS else ai, d)")],
    "the asker learns by explaining": [("eb, ek = best[explains]", "eb, ek = ai[explains]")],
    "explaining always teaches the same": [("ROLE_GAIN_SOCIAL * np.maximum(0, 1 - w.theta[eb, ek] / L[eb, ek])", "ROLE_GAIN_SOCIAL")],
    "answering teaches the friend": [("eb, ek = best[explains], ak[explains]", "eb, ek = best[~passes], ak[~passes]")],
    "the friend learns where nobody does": [("            if learn:\n                eb, ek", "            if True:\n                eb, ek")],
    "explained and answered swapped": [("support[sub[explains]] = HINT_AI ", "support[sub[explains]] = ANSWER_AI "),
                                       ("support[sub[answers]] = ANSWER_AI ", "support[sub[answers]] = HINT_AI ")],
    "help given and received swapped": [("np.add.at(w.help_recv, (ai[", "np.add.at(w.help_recv, (best["),
                                        ("np.add.at(w.help_given, (best[", "np.add.at(w.help_given, (ai[")],
    "PEER_SHARE not read": [("(w.rng.random(n) < PEER_SHARE)", "(w.rng.random(n) < 1)")],
    "a misconception never passed on": [("passes = on_trap & fires(", "passes = False & fires(")],
    "passed on by any item": [("passes = on_trap & fires(", "passes = fires(")],
    "passed on by a fixed amount": [("_part(MIS_PASS_HELP, MIS_PASS) * (1 - cur))", "_part(MIS_PASS_HELP, MIS_PASS))")],
    "the friendless ask nobody": [("            support[to_peer & alone & (who < 0)] = HINT", "            support[to_peer & alone & (who < 0)] = NONE")],
}
FAULTS = {}
FAULTS |= {f"make_friends, {k}": ("make_friends", e) for k, e in FRIENDS.items()}
FAULTS |= {f"build, {k}": ("build", e) for k, e in FRIENDS.items()}
FAULTS |= {f"attempt, {k}": ("attempt", e) for k, e in ATTEMPT.items()}
FAULTS["weekly_belonging, ABL_PEERS does nothing"] = ("weekly_belonging", [("    if ABL_PEERS:", "    if False:")])


def holds(check, M):
    saved = {k: getattr(M, k) for k in (*SETTINGS, "judged")}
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
    for name, (fn, edits) in FAULTS.items():
        M = planted(fn, *edits)
        by = [c.__name__.upper() for c in CHECKS if not holds(c, M)]
        KEEP.clear()
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")
    M = planted("attempt")
    assert all(holds(c, M) for c in CHECKS), "an unchanged copy of world.py fails"


if __name__ == "__main__":
    test_rules()
    test_faults()
    print(f"PEER HELP RULE: PASS ({', '.join(c.__name__.upper() for c in CHECKS)}; {len(FAULTS)} faults, each caught)")
