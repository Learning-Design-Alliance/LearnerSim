"""What always holds when discouragement reaches other subjects (contributing/parts/discouragement_reaches_other_subjects.py).

A learner has one number for each subject, h: above 0 the discouragement left there, below 0 the extra effort. The model's own part takes
h[here] off today's effort. This part takes off h[here] + size x (the other h that are above 0, added up). From that it follows, for sizes
from -1 to 1:

  OFF       at size 0 it is the model's own part, bit for bit.
  STOPS     extra effort elsewhere changes nothing: what is carried stops at 0, subject by subject.
  NIGHT     every h fades by the same share overnight. Fading and then reading is reading and then fading.
  OWN MOST  from 0 to 1 a subject with more discouragement of its own never suffers less than one with less.
  SIGN      above 0, discouragement elsewhere lowers effort; below 0 it raises it.
  and only where no subject holds extra effort, since what stops at 0 doesn't add up across it:
  ADDS      two lots of discouragement weigh as much together as one by one, so their order doesn't matter.
  TWO WAYS  carrying a share at the moment of the failure, or only when effort is asked for, is the same.
  ALL       at size 1 every subject suffers alike, whichever one the failures were in.

Each is tried with Hypothesis on the part itself, and each must fail for at least one wrong formula (WRONG), or it shows nothing.
What is assumed: numbers in the ranges the sheet gives, and one rate of fading for all subjects, as in the model.
Sums are compared up to 64 roundings of the largest number in them; OFF and STOPS are compared bit for bit.

  OPTION    EXTRA_EFFORT_TOO is off, and when it is on extra effort crosses by the same share.
  SHARES    half of five equal discouragements weighs 2.5 times one; and with extra effort somewhere, size 1 no longer makes all subjects alike.
  WHO ASKS  whole tests never ask the part; single questions outside practice do.
  PLUG      in the simulator every learner, with numbers of their own in every subject, is handed their own, and effort moves by the share.

    python3 checks/test_discouragement_reach.py
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import numpy as np  # noqa: E402
import part_plugs as P  # noqa: E402
import try_part as T  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

W = T.simulator()
M, SHEET = T.load(ROOT / "contributing/parts/discouragement_reaches_other_subjects.py")
SUBJECTS = 4
QUIET = settings(max_examples=300, deadline=None, derandomize=True, database=None, suppress_health_check=list(HealthCheck))
numbers = lambda low: st.lists(st.floats(low, 10), min_size=SUBJECTS, max_size=SUBJECTS).map(np.array)  # noqa: E731
left, only_discouraged = numbers(-10), numbers(0)
sizes, efforts = st.floats(-1, 1), st.floats(-2, 2)
subject = st.integers(0, SUBJECTS - 1)


def weighs(part, base, h, size):
    """Today's effort in every subject, for a learner whose effort would be `base` had nothing gone wrong."""
    out = []
    for d in range(SUBJECTS):
        o = np.delete(h, d)
        out.append(float(part(*(np.array([v]) for v in (base - h[d], h[d], np.maximum(o, 0).sum(), np.maximum(-o, 0).sum())), size)[0]))
    return np.array(out)


def near(a, b, *parts):
    big = max(1.0, *(float(np.abs(p).max()) for p in parts))
    return bool(np.all(np.abs(np.asarray(a) - np.asarray(b)) <= 64 * np.finfo(float).eps * SUBJECTS * big))


def one(part, present, here, elsewhere, extra, size):
    return part(*(np.array([v]) for v in (present, here, elsewhere, extra)), size)


def off(part):
    @QUIET
    @given(st.floats(-12, 12), st.floats(-10, 10), st.floats(0, 40), st.floats(0, 40))
    def t(present, here, elsewhere, extra):
        assert one(part, present, here, elsewhere, extra, float(M.OFF)).tobytes() == np.array([present]).tobytes()
    t()


def stops(part):
    @QUIET
    @given(st.floats(-12, 12), st.floats(-10, 10), st.floats(0, 40), st.floats(0, 40), sizes)
    def t(present, here, elsewhere, extra, size):
        assert one(part, present, here, elsewhere, extra, size).tobytes() == one(part, present, here, elsewhere, 0.0, size).tobytes()
        assert one(part, present, here, 0.0, extra, size)[0] == present
    t()


def night(part):
    @QUIET
    @given(left, sizes, st.floats(0, 1))
    def t(h, size, kept):
        assert near(weighs(part, 0.0, kept * h, size), kept * weighs(part, 0.0, h, size), h)
    t()


def adds(part):
    @QUIET
    @given(only_discouraged, only_discouraged, sizes)
    def t(h, g, size):
        assert near(weighs(part, 0.0, h + g, size), weighs(part, 0.0, h, size) + weighs(part, 0.0, g, size), h, g)
    t()


def two_ways(part):
    @QUIET
    @given(only_discouraged, efforts, sizes)
    def t(h, base, size):
        carried = np.array([h[d] + size * np.delete(h, d).sum() for d in range(SUBJECTS)])  # a share written into each subject at once
        assert near(weighs(part, base, h, size), base - carried, h, base)
    t()


def all_alike(part):
    @QUIET
    @given(only_discouraged, efforts, st.permutations(range(SUBJECTS)))
    def t(h, base, order):
        a = weighs(part, base, h, 1.0)
        assert near(a, a[0], h, base) and near(a, weighs(part, base, h[list(order)], 1.0), h, base)
    t()


def own_most(part):
    @QUIET
    @given(left, efforts, st.floats(0, 1), subject, subject)
    def t(h, base, size, d, e):
        d, e = (d, e) if h[d] >= h[e] else (e, d)  # d has at least as much of its own
        a = weighs(part, base, h, size)
        assert a[d] <= a[e] or near(a[d], a[e], h, base)
    t()


def sign(part):
    @QUIET
    @given(efforts, st.floats(.01, 40), st.floats(.01, 1))
    def t(present, elsewhere, size):
        assert one(part, present, 0.0, elsewhere, 0.0, size)[0] < present < one(part, present, 0.0, elsewhere, 0.0, -size)[0]
    t()


HOLDS = {"OFF": off, "STOPS": stops, "NIGHT": night, "OWN MOST": own_most, "SIGN": sign, "ADDS": adds, "TWO WAYS": two_ways, "ALL": all_alike}
WRONG = {  # wrong formulas somebody could write, and the statements that must catch each
    "extra effort crosses too": (lambda p, h, e, x, s: p - s * (e - x), {"STOPS"}),
    "extra effort takes away from what is carried": (lambda p, h, e, x, s: p - s * np.maximum(e - x, 0), {"STOPS"}),
    "takes this subject off twice": (lambda p, h, e, x, s: p - s * (h + e), {"TWO WAYS", "ALL"}),
    "a limit on what gets across": (lambda p, h, e, x, s: p - s * np.tanh(e), {"NIGHT", "ADDS", "TWO WAYS", "ALL"}),
    "the wrong way round": (lambda p, h, e, x, s: p + s * e, {"TWO WAYS", "ALL", "SIGN"}),
    "the mean and not the sum": (lambda p, h, e, x, s: p - s * e / (SUBJECTS - 1), {"TWO WAYS", "ALL"}),
    "a little even at 0": (lambda p, h, e, x, s: p - (s + 1e-9) * e, {"OFF"}),
    "more than all of it": (lambda p, h, e, x, s: p - 2 * s * e, {"TWO WAYS", "ALL", "OWN MOST"}),
}


def breaks(statement, part):
    try:
        statement(part)
    except AssertionError:
        return True
    return False


def test_what_always_holds():
    for statement in HOLDS.values():
        statement(M.part)


def test_a_wrong_formula_is_caught():
    caught = set()
    for name, (part, by) in WRONG.items():
        found = {k for k, statement in HOLDS.items() if breaks(statement, part)}
        assert by <= found, (name, "not caught by", by - found)
        caught |= found
    assert caught == set(HOLDS), ("never seen to fail", set(HOLDS) - caught)


def test_the_option():
    assert M.EXTRA_EFFORT_TOO is False, "without a source, extra effort does not cross unless somebody asks for it"
    M.EXTRA_EFFORT_TOO = True
    try:
        assert one(M.part, 1.0, 0.0, .5, 2.0, .5)[0] == 1.75
    finally:
        M.EXTRA_EFFORT_TOO = False


def test_shares_add_up():
    """What the part's page says of size .5, in units of one subject's own discouragement; and that extra effort undoes "which subject no longer matters"."""
    for others, weigh in ((1, .5), (3, 1.5), (5, 2.5)):
        assert one(M.part, 0.0, 0.0, float(others), 0.0, .5)[0] == -weigh
    a = weighs(M.part, 0.0, np.array([1.0, -1.0, 0.0, 0.0]), 1.0)
    assert not near(a, a[0], a), "with extra effort in one subject all subjects still suffer alike, and the page says that they need not"


def test_who_asks():
    """Whole tests never ask this part; single questions outside practice do, and discouragement elsewhere lowers their chance."""
    W.N_LEARNERS = 60
    w, asked = W.build(5), [0]
    d, who = W.MATHS, np.arange(60)
    other = next(e for e in W.TAUGHT if e != d)
    w.helpless[:] = 0
    w.helpless[:, other] = 1

    def ask(present, **x):
        asked[0] += 1
        return M.part(present, **x, size=.5)

    def probes(change):
        out = []
        for f in (W.answer_short, W.answer_kind):
            with P.plugged_in(W, {"carried-discouragement": ask} if change else {}):
                x = W.branch(w)
                x.rng = np.random.default_rng(1)
                out.append(f(x, who, d, W.comp(d, 0) * W.ITEMS_PER_COMP)[1])
        return out
    with P.plugged_in(W, {"carried-discouragement": ask}):
        W.test_score(W.branch(w), d, form=5)
    assert asked[0] == 0, "a whole test asked the part"
    alone, with_it = probes(False), probes(True)
    assert asked[0] == 2, asked
    assert (with_it[1] < alone[1]).all(), "a single question did not feel what was carried"  # answer_short gives the learner's own judgement, not the chance


def test_plug_in_the_simulator():
    """Different numbers for every learner and subject, some above 0 and some below, asked about a few learners out of order."""
    W.N_LEARNERS = 60
    who, planted = np.random.default_rng(8).permutation(60)[:25], None
    seen = {}

    def today(size, d, change=None):
        nonlocal planted
        w = W.build(5)
        planted = np.random.default_rng(9).uniform(-1, 1, w.helpless.shape)
        if change:
            change(planted)
        w.helpless[:] = planted

        def ask(present, **x):
            seen.clear()
            seen.update(x)
            return M.part(present, **x, size=size)
        with P.plugged_in(W, {"carried-discouragement": ask}):
            return W.effort(w, who, d)
    for d in W.TAUGHT[:3]:
        plain = today(0.0, d)
        others = [[planted[i, e] for e in range(planted.shape[1]) if e != d] for i in who]
        down, up = (np.array([sum(max(f * v, 0) for v in row) for row in others]) for f in (1, -1))
        assert np.array_equal(seen["from_here"], planted[who, d])
        assert near(seen["from_elsewhere"], down, down) and near(seen["extra_effort_elsewhere"], up, up)
        for size in (.5, 1.0, -.5):
            assert near(today(size, d), plain - size * down, plain, down), size

        def only_extra_effort(h):
            h[:, [e for e in range(h.shape[1]) if e != d]] *= -np.sign(h[:, [e for e in range(h.shape[1]) if e != d]])
        assert today(1.0, d, only_extra_effort).tobytes() == today(0.0, d, only_extra_effort).tobytes(), "extra effort got across"
    assert W.effort.__name__ == "effort", "a plug was left in"


if __name__ == "__main__":
    os.chdir(ROOT)
    for t in (test_what_always_holds, test_a_wrong_formula_is_caught, test_the_option, test_shares_add_up, test_who_asks, test_plug_in_the_simulator):
        t()
        print("PASS", t.__name__, flush=True)
