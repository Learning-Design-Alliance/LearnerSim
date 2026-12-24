"""Which wrong option a learner picks, worked by hand: the more they know, the more often it is the one the misconception offers.

response.lure_pick, and its draws in world.attempt (practice) and world.answer_kind (single answers).

THE RULE  On a multiple-choice question that a misconception has an option for, a learner who answers wrong, and whose own misconception did not
          answer for them, lands on that option with chance
              lures / n + (n - lures) / n x share of the limit,   n the options that are not right (3, and 1 lure, in practice).
          At a share of 0 that is an even pick among the wrong options; at the limit it is certain.

PICK      4 options: 1/3 at 0, 1/2 at a quarter, 3/4 at five eighths, 1 at the limit. 5 options, 2 right and 2 lures: 2/3 and 3/4.
IN_PRACTICE  the same numbers in an attempt, for learners who cannot do the item and miss it.
SINGLE    the same in answer_kind, and with the options of a given instrument.
NO_PICK   no such pick on a right answer, a constructed answer, an item no misconception has an option for, or a rapid guess. An answer the
          learner's own misconception gave is logged apart from these (miserr_elim), and in answer_kind stands over a right answer too.
OFF       USE_ELIM 0 (the no_elimination arm): only the learner's own misconception lands there.
FAULTS    each planted fault fails at least one of the above; an unchanged copy passes them all.

Two settings are not the release's. USE_KNOWN is 0: at 1 a learner at the limit nearly always answers right, and too few would be wrong.
PSTATE is 0: at 1 a single answer's uniform comes from its own stream, which cannot be planted. Neither is read in the draw checked here.

Not covered: fragmentary attempts (FRAG) and which of several misconceptions (MISVAR), which model/checks.py has; a wrong answer handed over
by someone else, which today is drawn like the learner's own; and whether pupils' wrong answers follow the rule.

    python3 checks/test_option_elimination_rule.py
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
import response as R  # noqa: E402
import world as W  # noqa: E402
from checks import source_variant  # noqa: E402

SRC = (MODEL / "world.py").read_text()
SETTINGS = dict(N_LEARNERS=30, USE_ELIM=1, USE_KNOWN=0, FRAG=0, MISVAR=0, ABL_MIS=0, OBS_2PL=0, PRAC_SEL=0, PSTATE=0, SPARSE_ITEMS=0)
#        share of the limit, chance of the misconception's option
SHARES = [(0, 1 / 3), (.25, .5), (.625, .75), (1.0, 1.0)]
KEEP = {}


class Same(np.random.Generator):
    """Every call for one uniform per learner returns the same planted ones; every other draw is numpy's."""
    u = None

    def random(self, size=None, *a, **k):
        return self.u.copy() if size == len(self.u) else super().random(size, *a, **k)


def world(M, share, u, trap=True):
    """Learners at this share of the limit on a component with a misconception, items far too hard and never seen: a right answer is
    a guess, chance 1/4. No learner's own misconception answers."""
    if id(M) not in KEEP:
        KEEP[id(M)] = (M, M.build(0))
    w = M.branch(KEEP[id(M)][1])
    k = int(w.mis_comps[0])
    w.k_tilde[:] = 3.0  # limits well above 1, so that an amount known is not mistaken for a share
    w.theta[:, k] = share * w.limit()[:, k]
    w.delta_item[:], w.fam[:], w.item_trap[:], w.readout_u[:] = 99.0, 0.0, trap, 1.0
    w.rng = Same(np.random.PCG64(1))
    w.rng.u = np.array(u, float)
    return w, k


def practice(M, w, k, **kw):
    n = len(w.rng.u)
    y = M.attempt(w, np.arange(n), k // 8, np.full(n, k), np.full(n, -1),
                  **(dict(tau=np.zeros(n), help_ok=False, fmt="mc", learn=False) | kw))
    return y.tolist(), w.log["miserr"][-1].tolist(), w.log["miserr_elim"][-1].tolist()


# ------------------------------------------------------------------------------------------------------ worked by hand
def pick(M):
    f = M.RSP.lure_pick
    for share, want in SHARES:
        assert abs(f(share) - want) < 1e-12
    #    share, options, right, lures: 3 wrong, 2 of them lures; 4 wrong, 3 lures; every wrong option a lure
    for a, want in (((0, 5, 2, 2), 2 / 3), ((.25, 5, 2, 2), .75), ((0, 5, 1, 3), .75), ((.5, 5, 1, 3), .875), ((0, 5, 2, 3), 1.0)):
        assert abs(f(*a) - want) < 1e-12


def in_practice(M):
    for share, p in SHARES:
        w, k = world(M, share, [.2501, .3, p - 1e-6, p + 1e-6])  # all wrong, so that one draw is made for each
        y, on, elim = practice(M, w, k)
        assert y == [False] * 4
        assert on == elim == [True, True, True, False], (share, on)


def single(M):
    for inst, floor, cases in ((None, .25, SHARES), (R.Instrument(True, 5, 2, 2), .4, [(0, 2 / 3), (.25, .75)]),
                               (R.Instrument(True, 5, 1, 3), .2, [(0, .75), (.5, .875)])):
        for share, p in cases:
            w, k = world(M, share, [floor - 1e-6, floor + 1e-6, p - 1e-6, p + 1e-6])
            w.item_mc[:] = True
            kind, q = M.answer_kind(w, np.arange(4), k // 8, k * M.ITEMS_PER_COMP, inst)
            assert np.allclose(q, floor) and kind.tolist() == [0, 1, 1, 2], (inst, share, kind)


def no_pick(M):
    u = [.26, .30]  # wrong, and under 1/3, so each would land there
    for kw, trap in ((dict(fmt="cr"), True), ({}, False), (dict(tau=np.full(2, -9.0)), True)):
        w, k = world(M, .5, u, trap)
        assert practice(M, w, k, **kw) == ([False] * 2, [False] * 2, [False] * 2), (kw, trap)
    w, k = world(M, .5, [.1, .2])  # right answers
    assert practice(M, w, k) == ([True] * 2, [False] * 2, [False] * 2)
    w, k = world(M, .5, [.9, .95])  # each learner's own misconception answers; a pick, at 2/3, would undo it
    w.readout_u[:] = 0.0
    w.prim[:, w.prim_of[k]] = 1.0
    assert practice(M, w, k) == ([False] * 2, [True] * 2, [False] * 2)
    w, k = world(M, .5, [.1, .9])  # the same in answer_kind: one who would be right, and one the pick would pass by
    w.readout_u[:], w.sc[:, k], w.item_mc[:] = 0.0, 0.0, True
    w.prim[:, w.prim_of[k]] = 1.0
    assert M.answer_kind(w, np.arange(2), k // 8, k * M.ITEMS_PER_COMP)[0].tolist() == [1, 1]
    w, k = world(M, .5, u, trap=False)
    w.item_mc[:] = True
    assert M.answer_kind(w, np.arange(2), k // 8, k * M.ITEMS_PER_COMP)[0].tolist() == [2, 2]
    w, k = world(M, .5, u)
    assert M.answer_kind(w, np.arange(2), k // 8, k * M.ITEMS_PER_COMP, R.CR)[0].tolist() == [2, 2]


def off(M):
    M.USE_ELIM = 0
    for share, _ in SHARES:
        w, k = world(M, share, [.26, .30])
        w.readout_u[1] = 0.0
        w.prim[1, w.prim_of[k]] = 1.0
        w.sc[1, k] = 0.0
        w.item_mc[:] = True
        assert M.answer_kind(w, np.arange(2), k // 8, k * M.ITEMS_PER_COMP)[0].tolist() == [2, 1]
        assert practice(M, w, k) == ([False, False], [False, True], [False, False])


CHECKS = (pick, in_practice, single, no_pick, off)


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
    return source_variant("world", ((SRC[a:b], body),), "elim")


FORMULA = "return lures / n + (n - lures) / n * frac"
RULES = {"an even pick whatever the share": "return lures / n + 0 * frac",
         "the share turned round": "return lures / n + (n - lures) / n * (1 - frac)",
         "the share alone": "return frac",
         "1/n more, not the rest": "return lures / n + lures / n * frac",
         "one lure whatever the instrument": "return 1 / n + (n - 1) / n * frac",
         "the right option counted among the wrong": "n = n + 1; return lures / n + (n - lures) / n * frac"}
MASK = "pick = is_short & mc & w.item_trap[item] & ~(u_y < p_y) & ~fired & ~guess & bool(USE_ELIM)"
FAULTS = {
    "attempt": {
        "constructed answers too": [(MASK, MASK.replace("mc & ", ""))],
        "items without the misconception's option too": [(MASK, MASK.replace(" & w.item_trap[item]", ""))],
        "right answers too": [(MASK, MASK.replace(" & ~(u_y < p_y)", ""))],
        "the learner's own misconception drawn again": [(MASK, MASK.replace(" & ~fired", ""))],
        "rapid guesses too": [(MASK, MASK.replace(" & ~guess", "")), ("        miserr = miserr & ~guess\n", "")],  # stopped twice
        "USE_ELIM not read": [(MASK, MASK.replace(" & bool(USE_ELIM)", ""))],
        "the amount known, not the share": [("np.clip(w.theta[idx[pick], k_c[pick]] / L[idx[pick], k_c[pick]], 0, 1)", "np.clip(w.theta[idx[pick], k_c[pick]], 0, 1)")]},
    "answer_kind": {
        "constructed answers too": [("w.item_trap[item] and mc and USE_ELIM", "w.item_trap[item] and USE_ELIM")],
        "items without the misconception's option too": [("w.item_trap[item] and mc and USE_ELIM", "mc and USE_ELIM")],
        "USE_ELIM not read": [("w.item_trap[item] and mc and USE_ELIM", "w.item_trap[item] and mc")],
        "right answers too": [("fired |= ~right & (", "fired |= (")],
        "the learner's own misconception lost": [("fired |= ~right & (", "fired = ~right & (")],
        "a right answer stands over the misconception": [("np.where(fired, 1, np.where(right, 0, 2))", "np.where(right, 0, np.where(fired, 1, 2))")],
        "the instrument's lures not passed": [("dict(opt, lures=inst.lures)", "opt")],
        "the instrument's options not passed": [("dict(opt, lures=inst.lures)", "dict(lures=inst.lures)")]},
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
    rule, src = R.lure_pick, (MODEL / "response.py").read_text()
    assert src.count(FORMULA) == 1
    for name, line in {"nothing": FORMULA, **RULES}.items():
        space = {}
        exec("def f(frac, options=4, keyed=1, lures=1):\n    n = options - keyed\n    " + line, space)
        R.lure_pick = space["f"]
        try:
            by = [c.__name__.upper() for c in CHECKS if not holds(c, W)]
        finally:
            R.lure_pick = rule
        assert bool(by) == (name != "nothing"), f"lure_pick, {name}: caught by {by}"
        print(f"  lure_pick, {name}: {', '.join(by) or 'passes'}")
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
    print(f"OPTION ELIMINATION RULE: PASS ({', '.join(c.__name__.upper() for c in CHECKS)}; {len(RULES) + sum(map(len, FAULTS.values()))} faults, each caught)")
