"""ELIM_OWN_ONLY, whose error a wrong handed answer is: 0 (the default) is byte-identical to the code before the switch, and with 1 the
errors logged are worked by hand.

THE RULE  A learner who cannot answer a multiple-choice trap question rules out options, and lands on the lure with chance
          1/3 + 2/3 x (level / limit). A wrong answer that a friend or the system handed over was not reached that way.

off       worlds of 300 learners, twelve school days from day 0 and twelve from day 45 (the first trap questions), equal the earlier
          world.py's (read from git): every array, the log and the main random stream.
only_log  with 1, only the two error columns of the log differ, and only by losing errors: every other array, every other column
          and the main random stream keep their bytes. So the comparison above can fail.
by_hand   two subjects, six learners each at a level of their own, answering alone, with a hint, or handed the answer, all wrong: the
          draw is put just below and just above the hand value of the chance. Off, the handed answers count too: the fault, reproduced.
a_friend  the same when the answer comes from a friend the learner asked in the call.
learns    under ELIM_NO_CORRECT 0 a logged error also moves the right idea's cue. On, a handed one does not; the others move as before.
draws     one call uses the same random numbers on and off.
faults    each planted fault fails at least one of these, and an unchanged copy passes them all.

Not covered: answers copied from a person or the web (COPY), which were left out already; the test's own answers (answer_kind), where
nobody hands over an answer.

    python3 checks/test_elim_own_only.py
"""
import copy
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault("OVERRIDE", "")
for p in (ROOT / "checks", ROOT / "model"):
    sys.path.insert(0, str(p))
os.chdir(ROOT / "model")
import numpy as np  # noqa: E402
import switch_tools as T  # noqa: E402
import world as W  # noqa: E402

N = 6
IDX = np.arange(N)
HOW = ("NONE", "ANSWER_AI", "HINT", "ANSWER_AI", "HINT_AI", "ANSWER_AI")
OWN = np.array([True, False, True, False, True, False])
# (level, limit) of each learner and the chance of landing on the lure, 1/3 + 2/3 x level / limit
FIRST = [((0., 1.), 1 / 3), ((.5, 1.), 2 / 3), ((.5, 2.), .5), ((.9, 1.2), 5 / 6), ((.1, 1.), .4), ((.3, 1.), 8 / 15)]
SECOND = [((.6, 1.), 11 / 15), ((.4, 2.), 7 / 15), ((1.5, 2.), 5 / 6), ((0., 1.), 1 / 3), ((.2, 1.), 7 / 15), ((.9, 1.), 14 / 15)]
SETTINGS = dict(ANSWER_AI_P=0.0, ANSWER_P_AI=-1.0, ANSWER_P_FRIEND=-1.0, ANSWER_P_PARENT=-1.0, USE_ELIM=1, FRAG=0, G9=0, XFER=0, MEM_SAV=0,
                MEM_INTF=0, HELP_PROP=1e9, PEER_SHARE=1.0, WHO_KNOWS=0.0, HELP_DISP_SD=0.0, EXPLAIN_PROB=0, USE_KNOWN=0)
BASE = {}


def base(M):
    if M not in BASE:
        keep, M.N_LEARNERS = M.N_LEARNERS, 2 * N
        try:
            BASE[M] = M.build(0)
        finally:
            M.N_LEARNERS = keep
        BASE[M].item_trap[:], BASE[M].item_mc[:] = True, True
        BASE[M].prim_of[:] = np.maximum(BASE[M].prim_of, 0)
    return BASE[M]


def ask(M, d, rows, rng, on=1, support=HOW, friend=False, wrong=True, **settings):
    """The world after six wrong answers to trap questions. friend: each learner asks a friend, who gives the answer."""
    w = copy.deepcopy(base(M))
    k = M.comp(d, 2)
    level, limit = np.array([r[0] for r in rows]).T
    limits = np.ones_like(w.theta)
    w.theta[IDX, k], limits[IDX, k] = level, limit
    w.friends[:] = -1
    w.friends[IDX, 0] = IDX + N
    w.limit = lambda: limits
    w.rng = rng
    put = SETTINGS | dict(ELIM_OWN_ONLY=on, logistic_resp=lambda eta: np.full(len(eta), .1),
                          short_item=lambda w_, ks, i=None: ks * M.ITEMS_PER_COMP + np.arange(len(ks)),
                          fires=lambda w_, i, *a: np.zeros(len(i), bool), judged=lambda w_, i, *a: np.full(len(i), .5),
                          goals=lambda w_, i, d_: np.full((len(i), w.goal_trait.shape[-1]), -1.)) | settings
    put = {a: b for a, b in put.items() if hasattr(M, a)}
    keep = {a: getattr(M, a) for a in put}
    vars(M).update(put)
    kw = dict(help_ok=True) if friend else dict(help_ok=False, support=np.array([getattr(M, s) for s in support]))
    try:
        y = M.attempt(w, IDX, d, np.full(N, k), np.full(N, -1), tau=np.full(N, 3.), cued=np.ones(N, bool), **kw)
    finally:
        vars(M).update(keep)
    assert not (wrong and y.any()), "every answer was to be wrong"
    w.errors = w.log["miserr"][-1]
    assert np.array_equal(w.errors, w.log["miserr_elim"][-1]), "an error that is not elimination's"
    return w


def drawn(land):
    return T.Script(.999, .9999999, land)  # no confusion, a wrong answer, then the elimination draw


def subjects(M):
    return (M.TAUGHT[0], FIRST), (M.TAUGHT[3], SECOND)


def by_hand(M):
    for d, rows in subjects(M):
        chance = np.array([r[1] for r in rows])
        for on, who in ((0, np.ones(N, bool)), (1, OWN)):
            got = ask(M, d, rows, drawn(chance - 1e-9), on).errors
            assert np.array_equal(got, who), f"just below the chance, switch {on}: {got}"
            assert not ask(M, d, rows, drawn(chance + 1e-9), on).errors.any(), f"just above the chance, switch {on}"


def a_friend(M):
    for d, rows in subjects(M):
        ends = []
        for on in (0, 1):
            w = ask(M, d, rows, np.random.default_rng(0), on, friend=True)
            assert (w.log["ask"][-1] == 2).all() and (w.help_given - base(M).help_given)[N:, d].sum() == N, "a friend was to answer each"
            ends.append((w.errors.sum(), repr(w.rng.bit_generator.state)))
        assert ends[0][0] > 0 and ends[1][0] == 0, f"errors off and on: {ends[0][0]}, {ends[1][0]}"
        assert ends[0][1] == ends[1][1], "the draws moved"


def learns(M):
    for d, rows in subjects(M):
        moved = {}
        for on in (0, 1):
            w = ask(M, d, rows, drawn(0.), on, ELIM_NO_CORRECT=0)
            moved[on] = (w.sc != base(M).sc).any((1, 2))[:N]
        assert moved[0].all() and np.array_equal(moved[1], OWN), f"cues moved off and on: {moved}"


def draws(M):
    d, rows = subjects(M)[0]
    ends = {repr(ask(M, d, rows, np.random.default_rng(5), on, wrong=False).rng.bit_generator.state) for on in (0, 1)}
    assert len(ends) == 1, "the number of draws depends on the switch"


TESTS = [by_hand, a_friend, learns, draws]
LINE = "        miserr[pick & (support == ANSWER_AI)] = False\n"
PICK = "    pick = is_short & mc & w.item_trap[item] & ~(u_y < p_y) & ~fired & ~guess & bool(USE_ELIM)\n"
FAULTS = {
    "the switch ignored": [(LINE, "        pass\n", 1)],
    "every error dropped": [(LINE, "        miserr[pick] = False\n", 1)],
    "the learner's own dropped instead": [(LINE, LINE.replace("==", "!="), 1)],
    "hints dropped too": [(LINE, LINE.replace("support == ANSWER_AI", "support != NONE"), 1)],
    "a friend's explanation dropped too": [(LINE, LINE.replace("support == ANSWER_AI", "np.isin(support, (ANSWER_AI, HINT_AI))"), 1)],
    "only the system's answers": [(LINE, LINE.replace("support == ANSWER_AI", "(support == ANSWER_AI) & ~self_help"), 1)],
    "handed answers left out of the draw": [(PICK, PICK + "    pick = pick & ~(bool(ELIM_OWN_ONLY) & (support == ANSWER_AI))\n", 1)],
    "always on": [("    if ELIM_OWN_ONLY:", "    if True:", 1)],
}


def off():
    old = T.before("ELIM_OWN_ONLY")
    for start in (0, 45):
        assert T.days(W, start=start) == T.days(old, start=start), f"from day {start}: off differs from the code before the switch"


def only_log():
    a, b = (T.days(W, start=45, count=20, ELIM_OWN_ONLY=on) for on in (0, 1))
    assert {k for k in a if a[k] != b[k]} == {"log miserr", "log miserr_elim"}, f"on moves {[k for k in a if a[k] != b[k]]}"
    for k in ("log miserr", "log miserr_elim"):
        x, y = (np.frombuffer(s[k], bool) for s in (a, b))
        assert not (y & ~x).any() and x.sum() > y.sum() > 0


if __name__ == "__main__":
    assert W.ELIM_OWN_ONLY == 0, "ELIM_OWN_ONLY is not off by default"
    off()
    print("  off: byte-identical")
    only_log()
    print("  only_log: pass")
    for t in TESTS:
        t(W)
        print(f"  {t.__name__}: pass")
    T.faults_caught(TESTS, FAULTS)
    print(f"ELIM OWN ONLY: PASS (off byte-identical; only_log, {', '.join(t.__name__ for t in TESTS)}; {len(FAULTS)} faults caught)")
