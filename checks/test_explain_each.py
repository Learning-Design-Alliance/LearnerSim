"""EXPLAIN_EACH, a friend who explains one skill to several askers in the same call of attempt: 0 (the default) is byte-identical to the
code before the switch, and with 1 the friend's gain is worked by hand.

THE RULE  Explaining a skill raises the friend's level by g (1 - level / limit). Asked by three, the friend explains three times, and
          each explanation starts at the level the one before it left.

off       worlds of 300 learners, twelve school days from day 0 and twelve from day 45, and twelve in which everyone asks classmates often,
          equal the earlier world.py's (read from git): every array, the log and the main random stream. With 1 the last differs, so
          the comparison can fail.
by_hand   two subjects, five friends with their own levels and limits, asked once, twice or three times, one of them for two skills in
          the same call. Off, each gains once: that is the fault, reproduced (the count of help given has them all).
in_turn   askers in one call leave the friends where the same askers one at a time do, bit for bit, off or on for the latter.
bounded   at a gain of .9 a friend at .8 of the limit ends below it (.998); equal gains for each would end at 1.16.
silent    nothing is gained when the call does not teach (learn=False) or the friends give answers instead of explaining.
faults    each planted fault fails at least one of these, and an unchanged copy passes them all.

Not covered: whether explaining again teaches the explainer as much as the first time, which is a claim about learners.

    python3 checks/test_explain_each.py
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

N = 14
# (friend, skill in the subject, level, limit, the learners who ask) and the level after, off and on. The gain g is .5 x .8 x .5 = .2.
MATHS = [((0, 0, .8, 1., (5, 6, 7)), .84, .8976),    # .8 + .2 x .2 = .84;  + .2 x .16 = .872;  + .2 x .128 = .8976
         ((0, 1, 1.8, 2., (8, 9)), 1.82, 1.838),     # 1.8 + .2 x .1 = 1.82;  + .2 x .09 = 1.838
         ((1, 0, 1.6, 2., (10,)), 1.64, 1.64),       # 1.6 + .2 x .2 = 1.64
         ((2, 1, 1.2, 1., (11, 12, 13)), 1.2, 1.2)]  # above the limit: no gain
OTHER = [((3, 1, 2.7, 3., (5, 12)), 2.72, 2.738666666666667),  # 2.7 + .2 x .1 = 2.72;  + .2 x .28 / 3 = 2.7386667
         ((4, 1, .9, 1., (6, 7, 8, 9)), .92, .95904),          # .9, .92, .936, .9488, .95904: a fifth less to go each time
         ((0, 1, .8, 1., (13,)), .84, .84)]
SETTINGS = dict(EXPLAIN_GAIN=.5, G_PRACTICE=.8, ROLE_GAIN_SOCIAL=.5, HELP_PROP=1e9, PEER_SHARE=1.0, WHO_KNOWS=0.0, HELP_DISP_SD=0.0,
                EXPLAIN_PROB=0, EXPLAIN_GOAL_SCALE=1.0, GOAL_SCALE_GB=1.0, ABL_GOALS=0, G9=0, XFER=0, MEM_SAV=0, MEM_INTF=0)
BASE = {}


def base(M):
    if M not in BASE:
        keep, M.N_LEARNERS = M.N_LEARNERS, N
        try:
            BASE[M] = M.build(0)
        finally:
            M.N_LEARNERS = keep
        BASE[M].item_trap[:] = False
    return BASE[M]


def ask(M, d, rows, on, together=True, learn=True, goal=1.0, **settings):
    """The friends' levels on their skills after everyone in rows has asked, and how often each friend helped."""
    w = copy.deepcopy(base(M))
    limit = np.ones_like(w.theta)
    w.friends[:] = -1
    who, skill = [], []
    for friend, c, level, top, askers in rows:
        w.theta[friend, M.comp(d, c)], limit[friend, M.comp(d, c)] = level, top
        for a in askers:
            w.friends[a, 0] = friend
            who.append(a)
            skill.append(M.comp(d, c))
    w.limit = lambda: limit
    order = np.argsort(who)[::-1]  # the askers of one friend need not stand side by side
    who, skill = np.array(who)[order], np.array(skill)[order]
    put = SETTINGS | dict(EXPLAIN_EACH=on, judged=lambda w_, idx, *a: np.zeros(len(idx)),
                          goals=lambda w_, idx, d_: np.full((len(idx), w.goal_trait.shape[-1]), goal)) | settings
    put = {k: v for k, v in put.items() if hasattr(M, k)}
    keep = {k: getattr(M, k) for k in put}
    vars(M).update(put)
    try:
        for part in [np.arange(len(who))] if together else [[i] for i in range(len(who))]:
            M.attempt(w, who[part], d, skill[part], np.full(len(part), -1), learn=learn)
    finally:
        vars(M).update(keep)
    return np.array([w.theta[r[0], M.comp(d, r[1])] for r in rows]), w.help_given[:, d].copy()


def subjects(M):
    return (M.TAUGHT[0], MATHS), (M.TAUGHT[2], OTHER)


def by_hand(M):
    for d, cases in subjects(M):
        rows, once, each = zip(*cases)
        helped = np.zeros(N)
        for r in rows:
            helped[r[0]] += len(r[4])
        for on, want in ((0, once), (1, each)):
            got, given = ask(M, d, rows, on)
            assert np.allclose(got, want, rtol=1e-12), f"switch {on}: {got}, by hand {want}"
            assert (given - base(M).help_given[:, d] == helped).all(), f"help given {given}"


def in_turn(M):
    for d, cases in subjects(M):
        rows = [c[0] for c in cases]
        one, alone, alone_on = ask(M, d, rows, 1)[0], ask(M, d, rows, 0, together=False)[0], ask(M, d, rows, 1, together=False)[0]
        assert one.tobytes() == alone.tobytes() == alone_on.tobytes(), f"together {one}, one at a time {alone}"


def bounded(M):
    got = ask(M, M.TAUGHT[1], [(0, 0, .8, 1., (5, 6)), (1, 0, .8, 1., (7, 8, 9))], 1, EXPLAIN_GAIN=2.25)[0]  # 2.25 x .8 x .5 = .9
    assert np.allclose(got, [.998, .9998], rtol=1e-12), got  # .2 short of the limit, then .02, .002, .0002


def silent(M):
    for kw in (dict(learn=False), dict(goal=-1.0)):
        for d, cases in subjects(M):
            rows = [c[0] for c in cases]
            got, given = ask(M, d, rows, 1, **kw)
            assert (got == [r[2] for r in rows]).all() and given.sum() > 0, f"{kw}: {got}"


TESTS = [by_hand, in_turn, bounded, silent]
LOOP = "for t in range(2, times.max(initial=0) + 1):"
AGAIN = "        w.theta[b, k] += EXPLAIN_GAIN * G_PRACTICE * ROLE_GAIN_SOCIAL * np.maximum(0, 1 - w.theta[b, k] / L[b, k])\n"
FIRST = "                w.theta[eb, ek] += EXPLAIN_GAIN * G_PRACTICE * ROLE_GAIN_SOCIAL * np.maximum(0, 1 - w.theta[eb, ek] / L[eb, ek])\n"
CALL = "                if EXPLAIN_EACH:\n                    explain_again(w, eb, ek, L)\n"
FAULTS = {
    "equal gains (np.add.at)": [(FIRST + CALL, FIRST.replace("w.theta[eb, ek] +=", "np.add.at(w.theta, (eb, ek),", 1).rstrip("\n") + ")\n",
                                 1)],
    "one explanation too many": [(LOOP, LOOP.replace("(2,", "(1,"), 1)],
    "the last one dropped": [(LOOP, LOOP.replace(" + 1)", ")"), 1)],
    "one extra at most": [(LOOP, "for t in [2]:", 1)],
    "only those asked exactly so often": [("pairs[times >= t]", "pairs[times == t]", 1)],
    "the skill forgotten": [("np.column_stack([eb, ek]), axis=0, return_counts=True)\n    for", "np.column_stack([eb, ek[:1].repeat(len(ek))]), "
                             "axis=0, return_counts=True)\n    for", 1)],
    "half the gain": [(AGAIN, AGAIN.replace("+= ", "+= .5 * "), 1)],
    "no limit": [(AGAIN, AGAIN.split(" * np.maximum")[0] + "\n", 1)],
    "the first learner's limit": [(AGAIN, AGAIN.replace("L[b, k]", "L[0, k]"), 1)],
    "a loss above the limit": [(AGAIN, AGAIN.replace("np.maximum(0, 1 - w.theta[b, k] / L[b, k])", "(1 - w.theta[b, k] / L[b, k])"), 1)],
    "the switch ignored": [(CALL, "", 1)],
    "also when nothing is learned": [("            if learn:\n                eb, ek", "            if True:\n                eb, ek", 1)],
}


def off():
    old = T.before("EXPLAIN_EACH")
    often = dict(HELP_PROP=5.0, PEER_SHARE=.9, ROLE_AUTO_BEHAV=.5)  # and friends explain from half the usual level
    for kw in (dict(), dict(start=45), often):
        assert T.days(W, **kw) == T.days(old, **kw), f"{kw}: off differs from the code before the switch"
    assert T.days(W, EXPLAIN_EACH=1, **often) != T.days(old, **often), "on changed nothing: the comparison cannot fail"


if __name__ == "__main__":
    assert W.EXPLAIN_EACH == 0, "EXPLAIN_EACH is not off by default"
    off()
    print("  off: byte-identical")
    for t in TESTS:
        t(W)
        print(f"  {t.__name__}: pass")
    T.faults_caught(TESTS, FAULTS)
    print(f"EXPLAIN EACH: PASS (off byte-identical; {', '.join(t.__name__ for t in TESTS)}; {len(FAULTS)} faults caught)")
